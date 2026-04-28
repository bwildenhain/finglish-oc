# SPDX-License-Identifier: EUPL-1.2 OR MIT
# SPDX-AI-Notice: Created with assistance from GPT-5.4
import unittest
from pathlib import Path

from fenglish import Converter, convert, detect_direction
from fenglish.converter import Direction
from fenglish.phonemes import phonemes_to_finglish
from fenglish.postprocess import postprocess_readable_finglish


class ConverterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.converter = Converter()

    def test_finglish_to_farsi_phrase(self) -> None:
        self.assertEqual(self.converter.to_farsi("aseman abi"), "آسمان آبی")

    def test_farsi_to_finglish_phrase(self) -> None:
        self.assertEqual(self.converter.to_finglish("سلام"), "salam")

    def test_to_farsi_normalizes_extended_latin_vowels(self) -> None:
        self.assertEqual(self.converter.to_farsi("āb"), "آب")
        self.assertEqual(self.converter.to_farsi("tehrān"), "تهران")
        self.assertEqual(self.converter.to_farsi("Khayyām"), "خیام")
        self.assertEqual(self.converter.to_farsi("mūsīqī"), "موسیقی")
        self.assertEqual(self.converter.to_farsi("shīr"), "شیر")
        self.assertEqual(self.converter.to_farsi("nūr"), "نور")

    def test_to_farsi_normalizes_extended_latin_vowels_in_sentences(self) -> None:
        self.assertEqual(self.converter.to_farsi("salam mūsīqī"), "سلام موسیقی")

    def test_to_farsi_common_name_overrides(self) -> None:
        self.assertEqual(self.converter.to_farsi("Hafez Sa'di Rumi Ferdowsi Molavi"), "حافظ سعدی رومی فردوسی مولوی")

    def test_source_lexicon_word_pair(self) -> None:
        self.assertEqual(self.converter.to_farsi("brand"), "برند")
        self.assertEqual(self.converter.to_finglish("برند"), "berand")

    def test_extended_benchmark_word_pair(self) -> None:
        self.assertEqual(self.converter.to_finglish("معاون"), "moaven")

    def test_upstream_testset_word_pair(self) -> None:
        self.assertEqual(self.converter.to_farsi("pajoohesh"), "پژوهش")
        self.assertEqual(self.converter.to_finglish("پژوهش"), "pazhohesh")

    def test_auto_direction_detects_farsi(self) -> None:
        self.assertEqual(detect_direction("سلام"), Direction.TO_FINGLISH)
        self.assertEqual(convert("سلام"), "salam")

    def test_phoneme_renderer_normalizes_model_output(self) -> None:
        self.assertEqual(phonemes_to_finglish("@/st"), "ast")
        self.assertEqual(phonemes_to_finglish("pajoohesh1"), "pajoohesh")
        self.assertEqual(phonemes_to_finglish("xub"), "khub")
        self.assertEqual(phonemes_to_finglish("$ahr"), "shahr")
        self.assertEqual(phonemes_to_finglish("ketabe ali ast"), "ketab-e ali ast")

    def test_farsi_digits_are_preserved_as_western_digits(self) -> None:
        result = self.converter.to_finglish("سال ۱۴۰۳")
        self.assertIn("1403", result)
        self.assertNotIn("۱۴۰۳", result)

    def test_firdousi_postprocess_matches_fixed_review(self) -> None:
        original = Path("tests/data/review/firdousi.finglish.txt").read_text(encoding="utf-8").strip()
        fixed = Path("tests/data/review/firdousi.finglish.fixed.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(postprocess_readable_finglish(original), fixed)

    def test_ibn_sina_postprocess_matches_fixed_review(self) -> None:
        original = Path("tests/data/review/ibn_sina.finglish.txt").read_text(encoding="utf-8").strip()
        fixed = Path("tests/data/review/ibn_sina.finglish.fixed.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(postprocess_readable_finglish(original), fixed)

    def test_tehran_postprocess_matches_fixed_review(self) -> None:
        original = Path("tests/data/review/tehran.finglish.txt").read_text(encoding="utf-8").strip()
        fixed = Path("tests/data/review/tehran.finglish.fixed.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(postprocess_readable_finglish(original), fixed)

    def test_shahname_postprocess_matches_fixed_review(self) -> None:
        original = Path("tests/data/review/shahname.finglish.txt").read_text(encoding="utf-8").strip()
        fixed = Path("tests/data/review/shahname.finglish.fixed.txt").read_text(encoding="utf-8").strip()
        self.assertEqual(postprocess_readable_finglish(original), fixed)


if __name__ == "__main__":
    unittest.main()
