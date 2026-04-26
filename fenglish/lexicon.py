# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
"""Merged override dictionaries used by the converter."""

from __future__ import annotations

from functools import lru_cache

from .mappings import FARSI_TO_FINGLISH_OVERRIDES, FINGLISH_TO_FARSI_OVERRIDES
from .source_lexicon import load_source_lexicons


@lru_cache(maxsize=1)
def get_override_maps() -> tuple[dict[str, str], dict[str, str]]:
    source_farsi_to_finglish, source_finglish_to_farsi = load_source_lexicons()

    farsi_to_finglish = dict(source_farsi_to_finglish)
    farsi_to_finglish.update(FARSI_TO_FINGLISH_OVERRIDES)

    finglish_to_farsi = dict(source_finglish_to_farsi)
    finglish_to_farsi.update(FINGLISH_TO_FARSI_OVERRIDES)

    return farsi_to_finglish, finglish_to_farsi
