import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from dedupe_lines_cli.cli import main


class TestCli(unittest.TestCase):
    def test_dedupes_from_file(self) -> None:
        with TemporaryDirectory() as tmp:
            path = str(Path(tmp) / "in.txt")
            Path(path).write_text("a\nb\na\nc\nb\n")
            out = io.StringIO()
            code = main([path], out=out)
            self.assertEqual(code, 0)
            self.assertEqual(out.getvalue(), "a\nb\nc\n")

    def test_dedupes_from_stdin_when_no_file_given(self) -> None:
        stdin = io.StringIO("x\ny\nx\n")
        out = io.StringIO()
        code = main([], stdin=stdin, out=out)
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "x\ny\n")

    def test_count_flag_prefixes_counts(self) -> None:
        stdin = io.StringIO("a\na\nb\n")
        out = io.StringIO()
        code = main(["--count"], stdin=stdin, out=out)
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "2\ta\n1\tb\n")

    def test_case_insensitive_flag(self) -> None:
        stdin = io.StringIO("Foo\nfoo\nFOO\n")
        out = io.StringIO()
        code = main(["--case-insensitive"], stdin=stdin, out=out)
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "Foo\n")

    def test_case_insensitive_with_count(self) -> None:
        stdin = io.StringIO("Foo\nfoo\nbar\n")
        out = io.StringIO()
        code = main(["--case-insensitive", "--count"], stdin=stdin, out=out)
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "2\tFoo\n1\tbar\n")

    def test_missing_file_returns_error(self) -> None:
        import contextlib

        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = main(["/no/such/file.txt"])
        self.assertEqual(code, 1)
        self.assertIn("error", err.getvalue())


if __name__ == "__main__":
    unittest.main()
