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
    s = s.replace("  ", " ")
    return s.strip()
