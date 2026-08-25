import tempfile
import unittest
from pathlib import Path

from surname_filter import get_matching_record_ids


class SurnameFilterTests(unittest.TestCase):
    def make_input(self, content: str) -> Path:
        handle = tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", delete=False, newline=""
        )
        self.addCleanup(lambda: Path(handle.name).unlink(missing_ok=True))
        with handle:
            handle.write(content)
        return Path(handle.name)

    def test_filters_case_insensitively_and_sorts_ids(self) -> None:
        source = self.make_input(
            "104, Taylor Reed\n102, Morgan King\n101, Jordan Smith\n"
        )
        self.assertEqual(get_matching_record_ids(source, "king"), ["101", "104"])

    def test_returns_empty_list_when_nothing_matches(self) -> None:
        source = self.make_input("101, Morgan Able\n")
        self.assertEqual(get_matching_record_ids(source, "Zulu"), [])

    def test_rejects_malformed_records(self) -> None:
        source = self.make_input("missing comma\n")
        with self.assertRaisesRegex(ValueError, "Line 1"):
            get_matching_record_ids(source, "Able")


if __name__ == "__main__":
    unittest.main()
