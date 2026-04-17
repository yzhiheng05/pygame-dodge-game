import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from score_store import DEFAULT_HIGH_SCORE, load_high_score, save_high_score


class ScoreStoreTests(unittest.TestCase):
    def test_load_high_score_creates_default_file_when_missing(self) -> None:
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "highscore.txt"
            high_score = load_high_score(str(file_path))
            self.assertEqual(DEFAULT_HIGH_SCORE, high_score)
            self.assertTrue(file_path.exists())

    def test_save_then_load_high_score_returns_expected_value(self) -> None:
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "highscore.txt"
            save_high_score(str(file_path), 19)
            high_score = load_high_score(str(file_path))
            self.assertEqual(19, high_score)

    def test_load_high_score_raises_for_invalid_content(self) -> None:
        with TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "highscore.txt"
            file_path.write_text("invalid-number", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_high_score(str(file_path))


if __name__ == "__main__":
    unittest.main()
