# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Helpers for rendering Persian G2P output as pronunciation-faithful Finglish."""

from __future__ import annotations

import re


def phonemes_to_finglish(text: str) -> str:
    """Convert Homo-GE2PE-style phoneme strings into canonical Finglish."""

    s = text.strip()
    if not s:
        return s

    # The model uses markers like stress `1`, short-a `/`, and `@` for onset.
    s = s.replace("1", "")
    s = s.replace("/", "a")
    s = s.replace("@", "")
    s = s.replace("\u200c", "")

    # Normalize a few common model spellings to a stable Finglish style.
    replacements = {
        "$": "sh",
        ";": "zh",
        "x": "kh",
        "aa": "aa",
        "oo": "oo",
        "ou": "oo",
        "uu": "oo",
        "ee": "i",
        "ii": "i",
        "ph": "f",
        "'": "",
    }
    for src, dst in replacements.items():
        s = s.replace(src, dst)

    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"([^aeiou])vv", r"\1v", s)
    s = re.sub(r"([^aeiou])yy", r"\1y", s)
    s = _mark_ezafe(s)
    s = s.replace("  ", " ")
    return s.strip()


def _mark_ezafe(text: str) -> str:
    words = text.split()
    if len(words) < 2:
        return text

    out: list[str] = []
    for index, word in enumerate(words):
        if index < len(words) - 1 and _looks_like_ezafe(word):
            out.append(f"{word[:-1]}-e")
        else:
            out.append(word)
    return " ".join(out)


def _looks_like_ezafe(word: str) -> bool:
    if len(word) < 3 or not word.endswith("e"):
        return False
    if word.endswith(("ee", "ye", "-e")):
        return False
    return True
