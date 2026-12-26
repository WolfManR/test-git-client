#!/usr/bin/env python3
"""CLI: insert a TOC into a Markdown file between <!-- toc --> markers."""
import argparse
import sys
from pathlib import Path

from toc import build_toc

BEGIN, END = "<!-- toc -->", "<!-- /toc -->"


def insert_toc(text: str, toc: str) -> str:
    block = f"{BEGIN}\n{toc}\n{END}"
    if BEGIN in text and END in text:
        head, rest = text.split(BEGIN, 1)
        _, tail = rest.split(END, 1)
        return head + block + tail
    return text.rstrip() + f"\n\n{block}\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if the TOC is missing or outdated")
    args = parser.parse_args()

    original = args.path.read_text(encoding="utf-8")
    updated = insert_toc(original, build_toc(original))
    if args.check:
        if updated != original:
            print(f"{args.path}: TOC is outdated", file=sys.stderr)
            return 1
        return 0
    args.path.write_text(updated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
