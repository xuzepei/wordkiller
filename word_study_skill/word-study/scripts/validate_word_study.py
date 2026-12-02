#!/usr/bin/env python3
"""Validate the stable Markdown conventions used by the word-study skill."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


TITLE_RE = re.compile(r"^##\s+(.+?)\s{2,}/.+?/\s+⭐{1,5}\s*$")
EXAMPLE_RE = re.compile(r"^- 例句：.*  /  .+$")
PHRASE_RE = re.compile(r"^####\s+\d+\.\s+`[^`]+`\s+\S")
DEFINITION_RE = re.compile(r"(?:^- 释义：|^#####\s+\d+\.\s+释义：).+\t\S+")


def split_entries(text: str) -> list[str]:
    return [part for part in re.split(r"(?=^##\s+)", text, flags=re.MULTILINE) if part.startswith("## ")]


def title_text(entry: str) -> str:
    first = entry.splitlines()[0]
    match = re.match(r"^##\s+(.+?)\s{2,}/", first)
    return match.group(1).strip() if match else first.removeprefix("## ").strip()


def validate(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors: list[str] = []
    entries = split_entries(text)

    titles = [title_text(entry) for entry in entries]
    normalized = [title.casefold() for title in titles]
    if normalized != sorted(normalized):
        errors.append("word headings are not alphabetically sorted")
    duplicates = [title for title, count in Counter(normalized).items() if count > 1]
    if duplicates:
        errors.append("duplicate word headings: " + ", ".join(duplicates))

    for number, entry in enumerate(entries, start=1):
        title = titles[number - 1]
        if not TITLE_RE.match(entry.splitlines()[0]):
            errors.append(f"entry {number} ({title}) has an invalid title/star format")
        if "#### 常用短语与考试搭配" not in entry:
            errors.append(f"entry {number} ({title}) has no phrase section")
        if "#### 词族与词根" not in entry:
            errors.append(f"entry {number} ({title}) has no word-family section")
        if "记忆方法：" not in entry:
            errors.append(f"entry {number} ({title}) has no memory method")

        for line_number, line in enumerate(entry.splitlines(), start=1):
            if line.startswith("- 例句：") and not EXAMPLE_RE.match(line):
                errors.append(f"entry {number}, line {line_number}: invalid example separator")
            if line.startswith("- 释义：") or re.match(r"^#####\s+\d+\.\s+释义：", line):
                if not DEFINITION_RE.match(line):
                    errors.append(f"entry {number}, line {line_number}: definition needs a tab-separated Chinese meaning")
            if line.startswith("#### ") and "常用短语与考试搭配" in entry:
                if re.match(r"^####\s+\d+\.", line) and not PHRASE_RE.match(line):
                    # Part-of-speech headings may also be numbered; only report numbered
                    # headings that look like phrase blocks by requiring a backtick.
                    if "`" in line:
                        errors.append(f"entry {number}, line {line_number}: invalid phrase heading")
            if "somebody" in line or "something" in line:
                errors.append(f"entry {number}, line {line_number}: use sb/sth in phrase labels")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a word-study Markdown document")
    parser.add_argument("document", type=Path)
    args = parser.parse_args()
    errors = validate(args.document)
    if errors:
        print("FAIL")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(f"OK: {len(split_entries(args.document.read_text(encoding='utf-8')))} entries validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
