#!/usr/bin/env python3
"""Extract and normalize Unit 1-8 review packets from docs/八上过关卷/*.docx."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

UNIT_FILES_DIR = Path("docs/八上过关卷")
OUTPUT_JSON = Path("data/review-packets.json")

# Known typos / source glitches in the original .docx files to auto-correct cleanly.
LINE_FIXES: list[tuple[str, str]] = [
    ("4. 惊奇的v. surprised", "4. 惊奇的adj. surprised"),
    ("3. 大的；大量的 adj. Large4. 攀爬 v. climb", "3. 大的；大量的 adj. large 4. 攀爬 v. climb"),
    ("奶油 n. cream6. 吹 v. blow", "5. 奶油 n. cream 6. 吹 v. blow"),
    ("16. 非洲的 n. African", "16. 非洲的；非洲人 adj.&n. African"),
    ("7. 生动的；有活力的 adj. Lively8. 豌豆 n. pea", "7. 生动的；有活力的 adj. lively 8. 豌豆 n. pea"),
    (
        "You may not realize it but fogs play an important role in our planet’s ecosystem.",
        "You may not realize it, but frogs play an important role in our planet’s ecosystem.",
    ),
    ("13. 琬；盆 n. bowl", "13. 碗；盆 n. bowl"),
    ("8. 面粉n. four", "8. 面粉n. flour"),
    ("3. 将番茄切成小块cut potatoes into pieces4. 处理 do with", "3. 将番茄切成小块cut tomatoes into pieces 4. 处理 do with"),
    (
        "l love to try new food and new recipes from other countries and cultures.",
        "I love to try new food and new recipes from other countries and cultures.",
    ),
    ("5. wise adj. --- wisely n. 智慧地", "5. wise adj. --- wisely adv. 智慧地"),
    ("7. 留出时间来帮助spare time to helpIII. Sentences", "7. 留出时间来帮助spare time to help\nIII. Sentences"),
    ("As the year draws to close,", "As the year draws to a close,"),
    ("2. possible adj. --- impossilble adj. 不可能的", "2. possible adj. --- impossible adj. 不可能的"),
    ("3. introduce n. --- introduction n. 介绍；引入", "3. introduce v. --- introduction n. 介绍；引入"),
    ("-Will climate change be worse in the future.  -I’m afraid so.", "-Will climate change be worse in the future?  -I’m afraid so."),
    ("3. 较喜欢v. prefer.", "3. 较喜欢v. prefer"),
    ("4. 从...获益 benefit...from...", "4. 从...获益 benefit from..."),
    ("11. 懊悔；遗憾 v.&n regret", "11. 懊悔；遗憾 v.&n. regret"),
    ("13. 结尾的adj./n.关闭closing", "13. 结尾的adj./关闭n. closing"),
    ("AI（= artificial intelligence）", "AI"),
    ("（= artificial intelligence）", ""),
]


def read_docx_lines(path: Path) -> list[str]:
    """Read paragraphs and table rows from a .docx file, applying known source fixes."""
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    raw_lines: list[str] = []
    body = root.find("w:body", NS)
    assert body is not None
    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            txt = "".join(t.text or "" for t in child.findall(".//w:t", NS)).strip()
            if txt:
                raw_lines.append(txt)
        elif tag == "tbl":
            for tr in child.findall(".//w:tr", NS):
                cells = ["".join(t.text or "" for t in tc.findall(".//w:t", NS)).strip() for tc in tr.findall("./w:tc", NS)]
                if any(cells):
                    raw_lines.append(" | ".join(cells))

    lines: list[str] = []
    for line in raw_lines:
        fixed = line
        for src, dst in LINE_FIXES:
            fixed = fixed.replace(src, dst)
        for sub in fixed.splitlines():
            sub = sub.strip()
            if sub:
                lines.append(sub)
    return lines


def split_numbered_chunks(text: str) -> list[str]:
    """Split inline numbered items like '1. foo bar2. baz qux' cleanly."""
    # Insert boundary before '<num>.' when preceded by whitespace or English/CJK punctuation.
    normalized = re.sub(r"(?<=[^\d.\s])\s*(?=\d+\.\s*)", "\n", text)
    # Also handle cases like '1. foo 2. bar' already separated by spaces
    normalized = re.sub(r"\s+(?=\d+\.\s*)", "\n", normalized)
    chunks = [re.sub(r"^\d+\.\s*", "", c).strip() for c in normalized.splitlines()]
    return [c for c in chunks if c]


def parse_word_item(chunk: str) -> dict[str, str]:
    """Parse '<zh/pos> <english_term>' from a word item."""
    # Separate trailing English term (letters, spaces, hyphens, apostrophes).
    m = re.match(r"^(.*?)([A-Za-z][A-Za-z0-9\x27\- ]*)$", chunk.strip())
    if not m:
        raise ValueError(f"Cannot parse word item: {chunk!r}")
    zh_pos = m.group(1).strip()
    term = m.group(2).strip()
    return {"term": term, "zh_pos": zh_pos, "raw": chunk}


def parse_phrase_items(lines: list[str]) -> list[dict[str, str]]:
    """Parse II. Phrases lines into {zh, en} items."""
    joined = "\n".join(lines)
    chunks = split_numbered_chunks(joined)
    results: list[dict[str, str]] = []
    i = 0
    while i < len(chunks):
        chunk = chunks[i]
        # Handle split lines where Chinese is on one line and English on the next
        if not re.search(r"[A-Za-z]", chunk) and i + 1 < len(chunks) and re.match(r"^[A-Za-z]", chunks[i + 1]):
            results.append({"zh": chunk.strip(), "en": chunks[i + 1].strip()})
            i += 2
            continue
        m = re.match(r"^(.*?)([A-Za-z][A-Za-z0-9\s\x27’\-\.\,\(\)/…]*)$", chunk)
        if not m:
            raise ValueError(f"Cannot parse phrase item: {chunk!r}")
        zh = m.group(1).strip()
        en = m.group(2).strip()
        results.append({"zh": zh, "en": en})
        i += 1
    return results


def parse_sentence_items(lines: list[str]) -> list[dict[str, str]]:
    """Parse III. Sentences into {zh, en} pairs."""
    # Remove leading '1. ' etc. and pair Chinese prompt with English sentence(s)
    cleaned = [re.sub(r"^\d+\.\s*", "", l).strip() for l in lines if l.strip()]
    pairs: list[dict[str, str]] = []
    i = 0
    while i < len(cleaned):
        cur = cleaned[i]
        # Check if cur starts with Chinese or is a Chinese dialogue line
        if re.search(r"[\u4e00-\u9fff]", cur):
            zh = cur
            en_parts: list[str] = []
            j = i + 1
            while j < len(cleaned) and not re.search(r"[\u4e00-\u9fff]", cleaned[j]):
                en_parts.append(cleaned[j])
                j += 1
            if en_parts:
                # Merge wrapped single sentence vs multi-line dialogue
                if len(en_parts) > 1 and not en_parts[0].startswith("--") and not en_parts[0].endswith((".", "?", "!")):
                    en = " ".join(en_parts)
                else:
                    en = " ".join(en_parts) if not any(p.startswith("--") for p in en_parts) else " ".join(en_parts)
                pairs.append({"zh": zh, "en": en})
                i = j
                continue
        i += 1
    return pairs


def parse_word_power_items(lines: list[str]) -> list[str]:
    """Parse IV. Word Power lines into clean transformation strings."""
    results: list[str] = []
    for line in lines:
        for chunk in split_numbered_chunks(line):
            # Attach continuation fragments starting with '--' or '---' to previous item
            if chunk.startswith("--") and results:
                results[-1] = f"{results[-1]} {chunk}"
            else:
                results.append(chunk)
    return results


def extract_unit(path: Path) -> dict[str, Any]:
    """Extract all 5 sections of one Unit .docx file."""
    unit_id = int(re.search(r"Unit\s*(\d+)", path.name).group(1))
    lines = read_docx_lines(path)
    blocks: list[dict[str, Any]] = []
    current_block: dict[str, Any] | None = None
    current_mod: str | None = None
    mod_buffers: dict[str, list[str]] = {}

    def flush_block() -> None:
        nonlocal current_block, mod_buffers
        if current_block is None:
            return
        words_joined = "\n".join(mod_buffers.get("words", []))
        word_items = [parse_word_item(c) for c in split_numbered_chunks(words_joined)] if words_joined else []
        current_block["words"] = word_items
        current_block["phrases"] = parse_phrase_items(mod_buffers.get("phrases", []))
        current_block["sentences"] = parse_sentence_items(mod_buffers.get("sentences", []))
        current_block["word_power"] = parse_word_power_items(mod_buffers.get("word_power", []))
        blocks.append(current_block)
        mod_buffers = {}

    for line in lines:
        if re.match(r"^Unit\s+\d+\b", line, re.IGNORECASE):
            continue
        if re.match(r"^(Section\s+[AB]\s+Part\s+[12]|Project\s*&\s*Reading\s+Plus)$", line, re.IGNORECASE):
            flush_block()
            sec_name = re.sub(r"\s+", " ", line).strip()
            current_block = {"section": sec_name}
            current_mod = None
            continue
        if line == "I. Words":
            current_mod = "words"
            mod_buffers.setdefault("words", [])
            continue
        if line == "II. Phrases":
            current_mod = "phrases"
            mod_buffers.setdefault("phrases", [])
            continue
        if line == "III. Sentences":
            current_mod = "sentences"
            mod_buffers.setdefault("sentences", [])
            continue
        if re.match(r"^IV\.\s*Word\s*Power$", line, re.IGNORECASE):
            current_mod = "word_power"
            mod_buffers.setdefault("word_power", [])
            continue
        if current_block is not None and current_mod is not None:
            mod_buffers.setdefault(current_mod, []).append(line)

    flush_block()
    return {"unit_id": unit_id, "source_file": path.name, "sections": blocks}


def main() -> int:
    files = sorted(UNIT_FILES_DIR.glob("*.docx"), key=lambda p: int(re.search(r"Unit\s*(\d+)", p.name).group(1)))
    units = [extract_unit(f) for f in files]
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps({"units": units}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    total_w = sum(len(s["words"]) for u in units for s in u["sections"])
    total_p = sum(len(s["phrases"]) for u in units for s in u["sections"])
    total_s = sum(len(s["sentences"]) for u in units for s in u["sections"])
    total_wp = sum(len(s["word_power"]) for u in units for s in u["sections"])
    print(f"Wrote {OUTPUT_JSON}: {len(units)} units, {total_w} words, {total_p} phrases, {total_s} sentences, {total_wp} word_power items.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
