# dedupe-lines-cli

A small, dependency-free tool that removes duplicate lines from a file or
stdin while preserving first-occurrence order — unlike `sort -u`, which
reorders everything alphabetically.

## Why

`sort -u` is the usual reach for deduping, but it destroys the original
ordering. Sometimes you want the duplicates gone *and* the file to still
read top-to-bottom the way it did before — a chronological log, an ordered
list of URLs, a history file. This does that in one pass.

## Install

```bash
pip install .
```

This installs a `dedupe-lines-cli` command on your PATH.

## Usage

```bash
dedupe-lines-cli file.txt              # dedupe a file, print to stdout
cat file.txt | dedupe-lines-cli        # dedupe stdin
dedupe-lines-cli --case-insensitive file.txt
dedupe-lines-cli --count file.txt
```

Example:

```
$ cat visits.txt
/home
/about
/home
/contact
/about
$ dedupe-lines-cli visits.txt
/home
/about
/contact
$ dedupe-lines-cli --count visits.txt
2	/home
2	/about
1	/contact
```

### Options

| Flag                  | Description                                                  |
|-----------------------|----------------------------------------------------------------|
| `--case-insensitive`  | Treat lines as equal regardless of case (keeps the first casing seen) |
| `--count`             | Prefix each kept line with a tab and how many times it appeared |

## Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## License

All rights reserved. This code is public for viewing and reference only —
no license is granted to use, copy, modify, or redistribute it. See
[LICENSE](LICENSE) for details.
