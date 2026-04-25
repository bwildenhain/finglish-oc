"""Optional Persian G2P backend integration."""

from __future__ import annotations

from dataclasses import dataclass
import importlib.util
import os
from pathlib import Path
from typing import Any

from .phonemes import phonemes_to_finglish


class G2PUnavailableError(RuntimeError):
    """Raised when the configured G2P backend cannot be used."""


@dataclass
class HomoGE2PEBackend:
    """Thin wrapper around the external Homo-GE2PE Persian model."""

    model_path: str | None = None
    module_path: str | None = None
    use_gpu: bool = False
    _engine: Any | None = None

    def available(self) -> bool:
        try:
            self._load_engine()
        except G2PUnavailableError:
            return False
        return True

    def to_finglish(self, text: str) -> str:
        engine = self._load_engine()
        generated = engine.generate([text], use_rules=True)
        if not generated:
            return text
        return phonemes_to_finglish(generated[0])

    def _load_engine(self) -> Any:
        if self._engine is not None:
            return self._engine

        module_path = self.module_path or os.environ.get("FENGLISH_G2P_MODULE_PATH")
        model_path = self.model_path or os.environ.get("FENGLISH_G2P_MODEL_PATH")

        if not module_path or not model_path:
            raise G2PUnavailableError("Missing G2P module or model path.")

        module_file = Path(module_path)
        if not module_file.exists():
            raise G2PUnavailableError(f"G2P module not found: {module_file}")

        model_dir = Path(model_path)
        if not model_dir.exists():
            raise G2PUnavailableError(f"G2P model not found: {model_dir}")

        try:
            spec = importlib.util.spec_from_file_location("fenglish_external_ge2pe", module_file)
            if spec is None or spec.loader is None:
                raise G2PUnavailableError("Unable to load G2P module specification.")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            ge2pe = getattr(module, "GE2PE")
            self._engine = ge2pe(model_path=str(model_dir), GPU=self.use_gpu)
            return self._engine
        except ModuleNotFoundError as exc:
            raise G2PUnavailableError(f"Missing G2P dependency: {exc}") from exc
        except Exception as exc:
            raise G2PUnavailableError(f"Unable to initialize G2P backend: {exc}") from exc
