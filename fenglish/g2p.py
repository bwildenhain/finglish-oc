# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Optional Persian G2P backend integration."""

from __future__ import annotations

from dataclasses import dataclass
import importlib.util
import os
from pathlib import Path
import sys
from typing import Any
import zipfile

from .phonemes import phonemes_to_finglish
from .postprocess import postprocess_readable_finglish


class G2PUnavailableError(RuntimeError):
    """Raised when the configured G2P backend cannot be used."""


@dataclass
class HomoGE2PEBackend:
    """Thin wrapper around the external Homo-GE2PE Persian model."""

    model_path: str | None = None
    module_path: str | None = None
    use_gpu: bool = False
    _engine: Any | None = None
    _device: Any | None = None

    @staticmethod
    def _project_root() -> Path:
        return Path(__file__).resolve().parent.parent

    @classmethod
    def _default_submodule_root(cls) -> Path:
        return cls._project_root() / "third_party" / "Homo-GE2PE-Persian"

    @classmethod
    def _runtime_root(cls) -> Path:
        return cls._project_root() / ".g2p_runtime"

    def available(self) -> bool:
        try:
            self._load_engine()
        except G2PUnavailableError:
            return False
        return True

    def to_finglish(self, text: str) -> str:
        engine = self._load_engine()
        generated = self._generate(engine, [text], use_rules=True)
        if not generated:
            return text
        return postprocess_readable_finglish(phonemes_to_finglish(generated[0]))

    def _load_engine(self) -> Any:
        if self._engine is not None:
            return self._engine

        module_path = self.module_path or os.environ.get("FENGLISH_G2P_MODULE_PATH")
        model_path = self.model_path or os.environ.get("FENGLISH_G2P_MODEL_PATH")

        if not module_path or not model_path:
            module_path, model_path = self._prepare_bundled_runtime(module_path, model_path)

        if not module_path or not model_path:
            raise G2PUnavailableError("Missing G2P module or model path.")

        module_file = Path(module_path)
        if not module_file.exists():
            raise G2PUnavailableError(f"G2P module not found: {module_file}")

        model_dir = Path(model_path)
        if not model_dir.exists():
            raise G2PUnavailableError(f"G2P model not found: {model_dir}")

        try:
            runtime_root = str(Path(module_path).resolve().parent)
            if runtime_root not in sys.path:
                sys.path.insert(0, runtime_root)
            spec = importlib.util.spec_from_file_location("fenglish_external_ge2pe", module_file)
            if spec is None or spec.loader is None:
                raise G2PUnavailableError("Unable to load G2P module specification.")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            ge2pe = getattr(module, "GE2PE")
            self._engine = self._build_engine(ge2pe, model_dir)
            return self._engine
        except ModuleNotFoundError as exc:
            raise G2PUnavailableError(f"Missing G2P dependency: {exc}") from exc
        except Exception as exc:
            raise G2PUnavailableError(f"Unable to initialize G2P backend: {exc}") from exc

    def _build_engine(self, ge2pe: Any, model_dir: Path) -> Any:
        torch = self._load_torch()
        self._device = self._select_device(torch)

        try:
            from transformers.utils import logging as hf_logging
        except ModuleNotFoundError:
            engine = ge2pe(model_path=str(model_dir), GPU=False)
            engine.model = engine.model.to(self._device)
            return engine

        previous_verbosity = hf_logging.get_verbosity()
        hf_logging.set_verbosity_error()
        try:
            engine = ge2pe(model_path=str(model_dir), GPU=False)
            engine.model = engine.model.to(self._device)
            return engine
        finally:
            hf_logging.set_verbosity(previous_verbosity)

    def _load_torch(self) -> Any:
        try:
            import torch
        except ModuleNotFoundError as exc:
            raise G2PUnavailableError(f"Missing G2P dependency: {exc}") from exc
        return torch

    def _select_device(self, torch: Any) -> Any:
        if not self.use_gpu:
            return torch.device("cpu")

        if torch.cuda.is_available():
            return torch.device("cuda")

        if hasattr(torch, "xpu") and torch.xpu.is_available():
            return torch.device("xpu")

        raise G2PUnavailableError("GPU mode requested but no supported GPU backend is available in PyTorch.")

    def _generate(self, engine: Any, input_list: list[str], batch_size: int = 10, use_rules: bool = False, use_dict: bool = False) -> list[str]:
        output_list: list[str] = [""] * len(input_list)
        normalized_inputs = [engine.norma.normalize(text).replace("ك", "ک") for text in input_list]
        raw_inputs = normalized_inputs
        normalized_inputs = [text.replace("ِ", "").replace("ُ", "").replace("َ", "") for text in normalized_inputs]

        indexed_inputs = [(index, text) for index, text in enumerate(normalized_inputs) if text]

        for start in range(0, len(indexed_inputs), batch_size):
            batch_items = indexed_inputs[start : start + batch_size]
            batch_indexes = [index for index, _ in batch_items]
            batch = [text for _, text in batch_items]
            in_ids = engine.tokenizer(
                batch,
                padding=True,
                add_special_tokens=False,
                return_attention_mask=True,
                return_tensors="pt",
            )
            input_ids = in_ids["input_ids"].to(self._device)
            attention_mask = in_ids["attention_mask"].to(self._device)
            out_ids = engine.model.generate(
                input_ids,
                attention_mask=attention_mask,
                num_beams=5,
                min_length=1,
                max_length=512,
                early_stopping=True,
            )
            decoded = engine.tokenizer.batch_decode(out_ids, skip_special_tokens=True)
            for index, item in zip(batch_indexes, decoded):
                output_list[index] = item

        for index, text in enumerate(normalized_inputs):
            if not text:
                output_list[index] = raw_inputs[index]

        if use_dict:
            for index in range(len(normalized_inputs)):
                output_list[index] = engine.lexicon(normalized_inputs[index], output_list[index])

        if use_rules:
            for index in range(len(normalized_inputs)):
                output_list[index] = engine.rules(raw_inputs[index], output_list[index])

        return [item.strip() for item in output_list]

    def _prepare_bundled_runtime(self, module_path: str | None, model_path: str | None) -> tuple[str | None, str | None]:
        submodule_root = self._default_submodule_root()
        if not submodule_root.exists():
            return module_path, model_path

        runtime_root = self._runtime_root()
        runtime_root.mkdir(parents=True, exist_ok=True)

        if not module_path:
            module_path = str(runtime_root / "GE2PE.py")
            self._ensure_file(runtime_root / "GE2PE.py", submodule_root / "assets" / "GE2PE.py")
        self._patch_ge2pe(runtime_root / "GE2PE.py")

        parsivar_root = runtime_root / "Parsivar"
        parsivar_marker = parsivar_root / "__init__.py"
        if not parsivar_marker.exists():
            self._extract_zip(submodule_root / "assets" / "Parsivar.zip", runtime_root)
        self._patch_parsivar(parsivar_root)

        if not model_path:
            model_dir = runtime_root / "homo-ge2pe"
            if not (model_dir / "config.json").exists():
                self._extract_zip(submodule_root / "model-weights" / "homo-ge2pe.zip", model_dir)
            model_path = str(model_dir)

        return module_path, model_path

    @staticmethod
    def _ensure_file(target: Path, source: Path) -> None:
        if target.exists():
            return
        if not source.exists():
            raise G2PUnavailableError(f"Bundled G2P asset not found: {source}")
        target.write_bytes(source.read_bytes())

    @staticmethod
    def _extract_zip(zip_path: Path, destination: Path) -> None:
        if not zip_path.exists():
            raise G2PUnavailableError(f"Bundled G2P archive not found: {zip_path}")
        destination.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path) as archive:
            archive.extractall(destination)

    @staticmethod
    def _patch_parsivar(parsivar_root: Path) -> None:
        token_merger_path = parsivar_root / "token_merger.py"
        if not token_merger_path.exists():
            return
        text = token_merger_path.read_text(encoding="utf-8")
        patched = text.replace("from collections import Iterable", "from collections.abc import Iterable")
        if patched != text:
            token_merger_path.write_text(patched, encoding="utf-8")

        normalizer_path = parsivar_root / "normalizer.py"
        if not normalizer_path.exists():
            return
        normalizer = normalizer_path.read_text(encoding="utf-8")
        resource_dir = parsivar_root / "resource" / "normalizer"
        g2p_resources_dir = parsivar_root.parent / "g2p_resources"
        replacements = {
            "'./Parsivar/resource/normalizer/N_cctt.txt'": repr(str(resource_dir / "N_cctt.txt")),
            "'./Parsivar/resource/normalizer/Normalizer_WrongCompound.txt'": repr(str(resource_dir / "Normalizer_WrongCompound.txt")),
            "'./g2p_resources/look_up_t_farsi_extra_of_ariana_b_punch_EN_extra_of_nevisa.pkl'": repr(str(g2p_resources_dir / "look_up_t_farsi_extra_of_ariana_b_punch_EN_extra_of_nevisa.pkl")),
            "'./g2p_resources/list_homograph.pkl'": repr(str(g2p_resources_dir / "list_homograph.pkl")),
            "'/home/shadbash/g2p/parsivar/resource/normalizer/N_cctt.txt'": repr(str(resource_dir / "N_cctt.txt")),
            "'/home/shadbash/g2p/parsivar/resource/normalizer/Normalizer_WrongCompound.txt'": repr(str(resource_dir / "Normalizer_WrongCompound.txt")),
        }
        patched_normalizer = normalizer
        for src, dst in replacements.items():
            patched_normalizer = patched_normalizer.replace(src, dst)
        if patched_normalizer != normalizer:
            normalizer_path.write_text(patched_normalizer, encoding="utf-8")

    @staticmethod
    def _patch_ge2pe(ge2pe_path: Path) -> None:
        if not ge2pe_path.exists():
            return
        text = ge2pe_path.read_text(encoding="utf-8")
        patched = text.replace(
            "Normalizer(pinglish_conversion_needed=True)",
            "Normalizer(pinglish_conversion_needed=True, number2text_needed=False)",
        )
        if patched != text:
            ge2pe_path.write_text(patched, encoding="utf-8")
