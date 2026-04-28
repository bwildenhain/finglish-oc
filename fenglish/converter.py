# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Core conversion logic reusable by CLI or GUI layers."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import re

from .g2p import G2PUnavailableError, HomoGE2PEBackend
from .lexicon import get_override_maps
from .mappings import (
    FARSI_NORMALIZATION_MAP,
    FARSI_TO_FINGLISH_SINGLE_CHAR,
    FINGLISH_MULTI_CHAR,
    FINGLISH_SINGLE_CHAR,
)
from .postprocess import postprocess_readable_finglish


class Direction(str, Enum):
    TO_FARSI = "to-farsi"
    TO_FINGLISH = "to-finglish"
    AUTO = "auto"


LATIN_TOKEN_RE = re.compile(r"[A-Za-zĀāĪīŪū'’]+|[^A-Za-zĀāĪīŪū'’]+")
FARSI_TOKEN_RE = re.compile(r"[آ-ی‌ء]+|[^آ-ی‌ء]+")
DIGIT_TRANSLATION = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
DIGIT_SPLIT_RE = re.compile(r"(\d+)")
FINGLISH_INPUT_NORMALIZATION = str.maketrans({
    "ā": "aa",
    "Ā": "Aa",
    "ī": "ee",
    "Ī": "Ee",
    "ū": "oo",
    "Ū": "Oo",
    "’": "'",
})


def detect_direction(text: str) -> Direction:
    has_farsi = any("\u0600" <= ch <= "\u06FF" for ch in text)
    has_latin = any("a" <= ch.lower() <= "z" for ch in text)
    if has_farsi and not has_latin:
        return Direction.TO_FINGLISH
    return Direction.TO_FARSI


def convert(text: str, direction: Direction | str = Direction.AUTO) -> str:
    return Converter().convert(text, direction)


@dataclass
class Converter:
    """Best-effort transliterator for Farsi and Finglish text."""

    prefer_g2p: bool = True
    g2p_model_path: str | None = None
    g2p_module_path: str | None = None
    use_gpu: bool = False
    last_warning: str | None = field(init=False, default=None)

    def __post_init__(self) -> None:
        self._g2p_backend = HomoGE2PEBackend(
            model_path=self.g2p_model_path,
            module_path=self.g2p_module_path,
            use_gpu=self.use_gpu,
        )

    def resolve_direction(self, text: str, direction: Direction | str) -> Direction:
        if isinstance(direction, str):
            direction = Direction(direction)
        if direction is Direction.AUTO:
            return detect_direction(text)
        return direction

    def convert(self, text: str, direction: Direction | str = Direction.AUTO) -> str:
        self.last_warning = None
        resolved = self.resolve_direction(text, direction)
        if resolved is Direction.TO_FARSI:
            return self.to_farsi(text)
        if resolved is Direction.TO_FINGLISH:
            return self.to_finglish(text)
        raise ValueError(f"Unsupported direction: {direction}")

    def to_farsi(self, text: str) -> str:
        text = self._normalize_finglish_input(text)
        parts = []
        for token in LATIN_TOKEN_RE.findall(text):
            if token and token[0].isalpha():
                parts.append(self._latin_word_to_farsi(token))
            else:
                parts.append(token)
        return "".join(parts)

    def to_finglish(self, text: str) -> str:
        normalized = "".join(FARSI_NORMALIZATION_MAP.get(ch, ch) for ch in text).translate(DIGIT_TRANSLATION)
        if self.prefer_g2p:
            try:
                return self._to_finglish_preserving_digits(normalized)
            except G2PUnavailableError as exc:
                self.last_warning = self._build_g2p_warning(str(exc), use_gpu=self.use_gpu)

        return self._heuristic_to_finglish(normalized)

    def _to_finglish_preserving_digits(self, normalized: str) -> str:
        parts = []
        for chunk in DIGIT_SPLIT_RE.split(normalized):
            if not chunk:
                continue
            if chunk.isdigit():
                parts.append(chunk)
            elif self._contains_farsi(chunk):
                parts.append(self._convert_farsi_chunk(chunk))
            else:
                parts.append(chunk)
        return postprocess_readable_finglish("".join(parts))

    def _convert_farsi_chunk(self, chunk: str) -> str:
        leading = len(chunk) - len(chunk.lstrip())
        trailing = len(chunk) - len(chunk.rstrip())
        prefix = chunk[:leading]
        suffix = chunk[len(chunk) - trailing :] if trailing else ""
        core = chunk[leading : len(chunk) - trailing if trailing else len(chunk)]
        if not core:
            return chunk
        converted = self._g2p_backend.to_finglish(core)
        return f"{prefix}{converted}{suffix}"

    @staticmethod
    def _build_g2p_warning(reason: str, use_gpu: bool) -> str:
        message = f"Warning: G2P backend unavailable, falling back to heuristic transliteration ({reason})."
        if reason.startswith("Missing G2P dependency:"):
            install_hint = "`./scripts/setup_venv.sh --gpu`" if use_gpu else "`./scripts/setup_venv.sh --cpu`"
            return (
                f"{message} Activate your venv and install the optional model stack with "
                f"{install_hint}."
            )
        if reason == "GPU mode requested but no supported GPU backend is available in PyTorch.":
            return f"{message} Reinstall the environment with `./scripts/setup_venv.sh --gpu` or run without `--gpu`."
        return message

    def _heuristic_to_finglish(self, normalized: str) -> str:
        parts = []
        for token in FARSI_TOKEN_RE.findall(normalized):
            if token and all("\u0600" <= ch <= "\u06FF" or ch == "‌" for ch in token):
                parts.append(self._farsi_word_to_latin(token))
            else:
                parts.append(token)
        return "".join(parts)

    def _latin_word_to_farsi(self, word: str) -> str:
        lowered = word.lower()
        _, finglish_to_farsi = get_override_maps()
        simplified = self._simplify_finglish_lookup(lowered)
        if simplified in finglish_to_farsi:
            return finglish_to_farsi[simplified]
        if lowered in finglish_to_farsi:
            return finglish_to_farsi[lowered]

        out: list[str] = []
        i = 0
        while i < len(lowered):
            matched = False
            for size in (3, 2):
                chunk = lowered[i : i + size]
                if chunk in FINGLISH_MULTI_CHAR:
                    out.append(FINGLISH_MULTI_CHAR[chunk])
                    i += size
                    matched = True
                    break
            if matched:
                continue
            out.append(FINGLISH_SINGLE_CHAR.get(lowered[i], lowered[i]))
            i += 1
        return self._cleanup_farsi("".join(out))

    def _farsi_word_to_latin(self, word: str) -> str:
        farsi_to_finglish, _ = get_override_maps()
        if word in farsi_to_finglish:
            return farsi_to_finglish[word]

        out: list[str] = []
        chars = list(word)
        for index, ch in enumerate(chars):
            if ch == "و":
                prev = chars[index - 1] if index > 0 else ""
                nxt = chars[index + 1] if index + 1 < len(chars) else ""
                if prev in {"خ", "ق", "غ"}:
                    out.append("o")
                elif nxt in {"", "ه"}:
                    out.append("o")
                else:
                    out.append("oo")
                continue
            if ch == "ی" and index == len(chars) - 1:
                out.append("i")
                continue
            out.append(FARSI_TO_FINGLISH_SINGLE_CHAR.get(ch, ch))

        return self._cleanup_finglish("".join(out))

    @staticmethod
    def _cleanup_farsi(text: str) -> str:
        text = text.replace("اا", "آ")
        text = text.replace("  ", " ")
        return text.strip()

    @staticmethod
    def _cleanup_finglish(text: str) -> str:
        text = text.replace("aaa", "aa")
        text = text.replace("\u200c", "")
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    @staticmethod
    def _normalize_finglish_input(text: str) -> str:
        return text.translate(FINGLISH_INPUT_NORMALIZATION)

    @staticmethod
    def _simplify_finglish_lookup(text: str) -> str:
        return text.replace("aa", "a").replace("ee", "i").replace("oo", "u")

    @staticmethod
    def _contains_farsi(text: str) -> bool:
        return any("\u0600" <= ch <= "\u06FF" for ch in text)
