import unittest

from dedupe_lines_cli.core import dedupe, read_lines


class TestReadLines(unittest.TestCase):
    def test_splits_on_newlines(self) -> None:
        self.assertEqual(read_lines("a\nb\nc\n"), ["a", "b", "c"])

    def test_no_trailing_newline(self) -> None:
        self.assertEqual(read_lines("a\nb"), ["a", "b"])

    def test_empty_text(self) -> None:
        self.assertEqual(read_lines(""), [])


class TestDedupe(unittest.TestCase):
    def test_preserves_first_occurrence_order(self) -> None:
        lines = ["banana", "apple", "banana", "cherry", "apple"]
        result = dedupe(lines)
        self.assertEqual([line for line, _ in result], ["banana", "apple", "cherry"])

    def test_counts_are_correct(self) -> None:
        lines = ["a", "b", "a", "a", "b"]
        result = dedupe(lines)
        self.assertEqual(result, [("a", 3), ("b", 2)])

    def test_no_duplicates_returns_all(self) -> None:
        lines = ["x", "y", "z"]
        result = dedupe(lines)
        self.assertEqual(result, [("x", 1), ("y", 1), ("z", 1)])

    def test_empty_input(self) -> None:
        self.assertEqual(dedupe([]), [])

    def test_case_sensitive_by_default(self) -> None:
        result = dedupe(["Apple", "apple"])
        self.assertEqual(result, [("Apple", 1), ("apple", 1)])

    def test_case_insensitive_merges_and_counts(self) -> None:
        result = dedupe(["Apple", "apple", "APPLE"], case_insensitive=True)
        self.assertEqual(result, [("Apple", 3)])

    def test_case_insensitive_keeps_first_casing(self) -> None:
        result = dedupe(["banana", "Banana", "BANANA"], case_insensitive=True)
        self.assertEqual(result[0][0], "banana")


if __name__ == "__main__":
    unittest.main()
