import unittest

from fenglish import Converter, convert, detect_direction
from fenglish.converter import Direction
from fenglish.phonemes import phonemes_to_finglish


class ConverterTests(unittest.TestCase):
    def setUp(self) -> None:
        self.converter = Converter()

    def test_finglish_to_farsi_phrase(self) -> None:
        self.assertEqual(self.converter.to_farsi("aseman abi"), "آسمان آبی")

    def test_farsi_to_finglish_phrase(self) -> None:
        self.assertEqual(self.converter.to_finglish("سلام"), "salam")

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


if __name__ == "__main__":
    unittest.main()
