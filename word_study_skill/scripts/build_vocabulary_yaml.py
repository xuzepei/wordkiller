#!/usr/bin/env python3
"""Convert word-study Markdown to the project's structured YAML vocabulary data."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ENTRY_RE = re.compile(r"^## (?!Unit\b)(.+?)  /(.+)/\s+(⭐+)(?:\s+(【必掌握】))?\s*$")
UNIT_RE = re.compile(r"^## Unit\s+(\d+)\s*$", re.IGNORECASE)
CROSS_UNIT_HEADER = "### 跨单元复现必掌握词汇索引"
CROSS_UNIT_ITEM_RE = re.compile(r"^- `(.+?)`（见 Unit (\d+)）\s+(.+?)\s+\[([^\]]+)\](?:\s+\[必掌握\])?\s*$")
PHRASE_RE = re.compile(r"^#### \d+\. `(.+?)`\s+(.+?)(?:\s+(\[必掌握\]))?\s*$")
POS_RE = re.compile(r"^#### (?!\d+\. `)(.+)$")
NUMBERED_SENSE_RE = re.compile(r"^##### \d+\. 释义：(.*?)\t(?:中文释义：)?(.*)$")
SENSE_RE = re.compile(r"^- 释义：(.*?)\t(?:中文释义：)?(.*)$")
EXAMPLE_RE = re.compile(r"^- 例句：(.*?)  /  (.*)$")
EXAM_FORM_EXAMPLE_RE = re.compile(r"^\s{2,}- 例句：(?:【([^】]+)】\s*)?(.*?)  /  (.*)$")
KEY_SENTENCE_RE = re.compile(r"^- 句型：(.*?)  /  (.*?)\s+\[([^\]]+)\]\s*$")
BULLET_RE = re.compile(r"^- (.+)$")
TYPE_RE = re.compile(
    r"\b(noun|verb|adjective|adverb|pronoun|preposition|conjunction|determiner|"
    r"interjection|modal verb|phrasal verb|phrase|proper noun)\b",
    re.IGNORECASE,
)


def clean(value: str) -> str:
    return re.sub(r"^[-\s]+", "", value).strip()


def heading_data(line: str) -> dict[str, Any] | None:
    match = ENTRY_RE.match(line)
    if not match:
        return None
    return {
        "term": match.group(1).strip(),
        "ipa_uk": f"/{match.group(2)}/",
        "priority": len(match.group(3)),
        "must_master": bool(match.group(4)),
    }


def pos_data(title: str) -> dict[str, Any]:
    label = re.sub(r"^\d+\.\s*", "", title).strip()
    result: dict[str, Any] = {"label": label}
    if word_type := TYPE_RE.search(label):
        result["type"] = word_type.group(1).lower()
    if countability := re.search(r"（(.+?)名词）", label):
        result["countability"] = f"{countability.group(1)}名词"
    return result


def add_note(target: dict[str, Any], text: str) -> None:
    target.setdefault("notes", []).append(text)


def parse_forms(text: str) -> dict[str, str]:
    main, separator, note = re.split(r"[，,]\s*", text, maxsplit=1)[0], "", ""
    split_result = re.split(r"[，,]\s*", text, maxsplit=1)
    if len(split_result) == 2:
        main, note = split_result
        separator = "found"
    forms = [item.strip() for item in main.split("—")]
    if len(forms) != 3:
        return {"text": text}
    result = {"base": forms[0], "past": forms[1], "past_participle": forms[2]}
    if separator and note:
        result["note"] = note
    return result


def dump_yaml(value: Any, indent: int = 0) -> list[str]:
    """Emit a conservative YAML subset using JSON string literals for safe scalars."""
    padding = " " * indent
    if isinstance(value, dict):
        lines: list[str] = []
        for key, child in value.items():
            if isinstance(child, (dict, list)):
                if child:
                    lines.append(f"{padding}{key}:")
                    lines.extend(dump_yaml(child, indent + 2))
                else:
                    lines.append(f"{padding}{key}: []" if isinstance(child, list) else f"{padding}{key}: {{}}")
            else:
                lines.append(f"{padding}{key}: {dump_scalar(child)}")
        return lines
    if isinstance(value, list):
        lines = []
        for child in value:
            if isinstance(child, dict):
                if not child:
                    lines.append(f"{padding}- {{}}")
                    continue
                first_key, first_value = next(iter(child.items()))
                if isinstance(first_value, (dict, list)):
                    lines.append(f"{padding}- {first_key}:")
                    lines.extend(dump_yaml(first_value, indent + 4))
                else:
                    lines.append(f"{padding}- {first_key}: {dump_scalar(first_value)}")
                remainder = dict(list(child.items())[1:])
                lines.extend(dump_yaml(remainder, indent + 2))
            elif isinstance(child, list):
                lines.append(f"{padding}-")
                lines.extend(dump_yaml(child, indent + 2))
            else:
                lines.append(f"{padding}- {dump_scalar(child)}")
        return lines
    return [f"{padding}{dump_scalar(value)}"]


def dump_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, (int, float)):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def build_document(source: Path) -> dict[str, Any]:
    document: dict[str, Any] = {
        "edition": "人教版",
        "grade": 8,
        "semester": "上册",
        "level": "初二",
        "mode": "基础版",
        "source_markdown": source.name,
        "units": [],
    }
    unit: dict[str, Any] | None = None
    entry: dict[str, Any] | None = None
    section: str | None = None
    pos: dict[str, Any] | None = None
    sense: dict[str, Any] | None = None
    phrase: dict[str, Any] | None = None

    def finish_entry() -> None:
        nonlocal entry
        if entry is None:
            return
        entry.setdefault("parts_of_speech", [])
        family = entry.setdefault(
            "word_family",
            {"stem": entry["term"], "related": [], "memory_tip": "按词形、词义和例句联想记忆。"},
        )
        family.setdefault("stem", entry["term"])
        family.setdefault("related", [])
        family.setdefault("recommended", family["related"][0] if family["related"] else entry["term"])
        family.setdefault("memory_tip", "按词形、词义和例句联想记忆。")
        assert unit is not None
        unit["entries"].append(entry)

    in_cross_unit_index = False
    for line in source.read_text(encoding="utf-8").splitlines():
        if match := UNIT_RE.match(line):
            finish_entry()
            unit = {"id": int(match.group(1)), "title": f"Unit {match.group(1)}", "cross_unit_reviews": [], "entries": []}
            document["units"].append(unit)
            entry = pos = sense = phrase = None
            section = None
            in_cross_unit_index = False
            continue

        if line.strip() == CROSS_UNIT_HEADER and unit is not None:
            in_cross_unit_index = True
            continue

        if data := heading_data(line):
            finish_entry()
            if unit is None:
                raise ValueError(f"Entry {data['term']} appears before a Unit heading")
            in_cross_unit_index = False
            entry, pos, sense, phrase, section = data, None, None, None, None
            continue

        if in_cross_unit_index and unit is not None:
            if match := CROSS_UNIT_ITEM_RE.match(line):
                unit["cross_unit_reviews"].append({
                    "term": match.group(1).strip(),
                    "home_unit": int(match.group(2)),
                    "zh_pos": match.group(3).strip(),
                    "section": match.group(4).strip(),
                    "must_master": True,
                })
            continue

        if entry is None:
            continue

        section_headers = {
            "#### 常用短语与考试搭配": "phrases",
            "#### 过关必背句型": "key_sentences",
            "#### 词族与词根": "word_family",
            "#### 易错点": "confusions",
            "#### 易混结构": "confusions",
            "#### 英美用法提示": "usage_note",
            "#### 常考变形": "exam_forms",
        }
        if line in section_headers:
            section = section_headers[line]
            phrase = None
            if section == "word_family":
                entry.setdefault("word_family", {"stem": entry["term"], "related": []})
            elif section == "key_sentences":
                entry.setdefault("key_sentences", [])
            elif section == "confusions":
                entry.setdefault("confusions", [])
            elif section == "usage_note":
                entry.setdefault("usage_notes", [])
            elif section == "exam_forms":
                entry.setdefault("exam_forms", [])
            continue

        if section == "phrases" and (match := PHRASE_RE.match(line)):
            phrase = {
                "text": match.group(1),
                "zh": match.group(2).strip(),
                "must_master": bool(match.group(3)),
            }
            entry.setdefault("phrases", []).append(phrase)
            continue

        if section == "key_sentences" and (match := KEY_SENTENCE_RE.match(line)):
            entry["key_sentences"].append({
                "en": match.group(1).strip(),
                "zh": match.group(2).strip(),
                "section": match.group(3).strip(),
                "must_master": True,
            })
            continue

        if match := POS_RE.match(line):
            section = "pos"
            pos = pos_data(match.group(1))
            entry.setdefault("parts_of_speech", []).append(pos)
            sense = phrase = None
            continue

        if match := NUMBERED_SENSE_RE.match(line):
            sense = {"en": match.group(1).strip(), "zh": match.group(2).strip()}
            assert pos is not None
            pos.setdefault("senses", []).append(sense)
            continue

        if match := SENSE_RE.match(line):
            sense = {"en": match.group(1).strip(), "zh": match.group(2).strip()}
            if section == "phrases" and phrase is not None:
                phrase["definition"] = sense
            elif pos is not None:
                pos.setdefault("senses", []).append(sense)
            continue

        if section == "exam_forms" and (match := EXAM_FORM_EXAMPLE_RE.match(line)) and entry.get("exam_forms"):
            item_example: dict[str, str] = {}
            if match.group(1):
                item_example["word"] = match.group(1).strip()
            item_example["en"] = match.group(2).strip()
            item_example["zh"] = match.group(3).strip()
            entry["exam_forms"][-1].setdefault("examples", []).append(item_example)
            continue

        if match := EXAMPLE_RE.match(line):
            example = {"en": match.group(1).strip(), "zh": match.group(2).strip()}
            if section == "phrases" and phrase is not None:
                phrase["example"] = example
            elif sense is not None:
                sense["example"] = example
            else:
                add_note(pos if pos is not None else entry, f"例句：{match.group(1)} / {match.group(2)}")
            continue

        bullet_match = BULLET_RE.match(line)
        if not bullet_match:
            continue
        bullet = bullet_match.group(1).strip()

        if section is None and bullet.startswith("过关模块："):
            sources = [item.strip() for item in clean(bullet.removeprefix("过关模块：")).split("；") if item.strip()]
            entry["review_sources"] = sources
            entry["must_master"] = True
            continue

        if section == "word_family":
            family = entry["word_family"]
            if bullet.startswith("词干："):
                family["stem"] = re.sub(r"（.*$", "", clean(bullet.removeprefix("词干：")))
            elif bullet.startswith("相关词："):
                family["related"] = [item.strip() for item in re.split(r"[；;]", clean(bullet.removeprefix("相关词："))) if item.strip()]
            elif bullet.startswith("推荐背诵："):
                family["recommended"] = clean(bullet.removeprefix("推荐背诵："))
            elif bullet.startswith("记忆方法："):
                family["memory_tip"] = clean(bullet.removeprefix("记忆方法："))
            else:
                related = [item.strip().rstrip("。.") for item in re.split(r"；(?=[A-Za-z][A-Za-z -]*(?:（|=))", bullet) if item.strip()]
                family.setdefault("related", []).extend(related)
        elif section == "confusions":
            entry["confusions"].append(bullet)
        elif section == "usage_note":
            entry["usage_notes"].append(bullet)
        elif section == "exam_forms":
            must_flag = bullet.endswith("[必掌握]")
            clean_bullet = re.sub(r"\s+\[必掌握\]\s*$", "", bullet).strip()
            form_match = re.match(r"`(.+?)`\s{2,}(.+)$", clean_bullet)
            if form_match:
                entry["exam_forms"].append({"form": form_match.group(1), "label": form_match.group(2), "must_master": must_flag})
            else:
                entry["exam_forms"].append({"form": clean_bullet, "label": "常考变形", "must_master": must_flag})
        elif section == "pos" and pos is not None:
            if bullet.startswith("可数性："):
                pos["countability"] = clean(bullet.removeprefix("可数性："))
            elif bullet.startswith("类型："):
                pos["verb_type"] = clean(bullet.removeprefix("类型："))
            elif bullet.startswith("变化："):
                pos["forms"] = parse_forms(clean(bullet.removeprefix("变化：")))
            elif bullet.startswith("比较级与最高级："):
                comparison = [item.strip() for item in re.split(r"[；;]", clean(bullet.removeprefix("比较级与最高级：")))]
                if comparison:
                    pos["comparative"] = comparison[0]
                if len(comparison) > 1:
                    pos["superlative"] = comparison[1]
            elif bullet.startswith("反义词："):
                pos["antonyms"] = [item.strip() for item in re.split(r"[；;,，]", clean(bullet.removeprefix("反义词："))) if item.strip()]
            else:
                add_note(pos, bullet)
        elif section == "phrases":
            add_note(phrase if phrase is not None else entry, bullet)

    finish_entry()
    return document


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Word-study Markdown source")
    parser.add_argument("output", type=Path, help="YAML or JSON output path")
    args = parser.parse_args()

    try:
        document = build_document(args.source)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.suffix.lower() == ".json":
            serialized = json.dumps(document, ensure_ascii=False, separators=(",", ":"))
        else:
            serialized = "\n".join(dump_yaml(document)) + "\n"
        args.output.write_text(serialized, encoding="utf-8")
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}")
        return 1

    count = sum(len(unit["entries"]) for unit in document["units"])
    print(f"Wrote {args.output} with {count} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
