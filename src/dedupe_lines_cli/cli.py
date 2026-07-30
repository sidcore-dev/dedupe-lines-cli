"""Command-line entry point for dedupe-lines-cli."""
from __future__ import annotations

import argparse
import sys
from typing import TextIO

from .core import dedupe, read_lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dedupe-lines-cli",
        description="Remove duplicate lines from a file or stdin, preserving first-occurrence order.",
    )
    parser.add_argument("file", nargs="?", default=None, help="File to read (default: stdin)")
    parser.add_argument(
        "--case-insensitive", action="store_true", help="Treat lines as equal regardless of case"
    )
    parser.add_argument(
        "--count", action="store_true", help="Prefix each kept line with how many times it appeared"
    )
    return parser


def _read_input(path: "str | None", stdin: TextIO) -> str:
    if path is None:
        return stdin.read()
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def main(argv: "list[str] | None" = None, stdin: "TextIO | None" = None, out: "TextIO | None" = None) -> int:
    stdin = stdin if stdin is not None else sys.stdin
    out = out if out is not None else sys.stdout

    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        text = _read_input(args.file, stdin)
    except OSError as exc:
        print(f"dedupe-lines-cli: error: {exc}", file=sys.stderr)
        return 1

    lines = read_lines(text)
    result = dedupe(lines, case_insensitive=args.case_insensitive)

    for line, count in result:
        if args.count:
            print(f"{count}\t{line}", file=out)
        else:
            print(line, file=out)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
