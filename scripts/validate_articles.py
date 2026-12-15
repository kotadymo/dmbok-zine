#!/usr/bin/env python3
"""Check the DMBOK Blogger article set and its recurring editorial structures.

This is a mechanical gate for file inventory, reader-facing length, quiz
structure, image alt text, tables, ending dialogue, and the shared CSS scope.
It does not establish subject-matter accuracy or substitute for editorial review.
"""

from html.parser import HTMLParser
from pathlib import Path
import csv
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"
EXPECTED = {
    1: "001-dmbok-introduction.html",
    2: "002-dmbok-data-assets.html",
    3: "003-dmbok-knowledge-areas.html",
    4: "004-dmbok-lifecycle.html",
    5: "005-dmbok-strategy.html",
    6: "006-dmbok-governance.html",
    7: "007-dmbok-roles.html",
    8: "008-dmbok-policies.html",
    9: "009-dmbok-decision-rights.html",
    10: "010-dmbok-operating-model.html",
    11: "011-dmbok-governance-kpi.html",
    12: "012-dmbok-governance-case.html",
    13: "013-dmbok-architecture.html",
    14: "014-dmbok-enterprise-model.html",
    15: "015-dmbok-data-flow.html",
    16: "016-dmbok-architecture-roadmap.html",
    17: "017-dmbok-model-levels.html",
    18: "018-dmbok-entities.html",
    19: "019-dmbok-keys.html",
    20: "020-dmbok-cardinality.html",
    21: "021-dmbok-normalization.html",
    22: "022-dmbok-denormalization.html",
    23: "023-dmbok-model-case.html",
    24: "024-dmbok-storage.html",
    25: "025-dmbok-operations.html",
    26: "026-dmbok-recovery.html",
    27: "027-dmbok-transactions.html",
    28: "028-dmbok-security.html",
    29: "029-dmbok-access-control.html",
    30: "030-dmbok-protection.html",
    31: "031-dmbok-audit.html",
    32: "032-dmbok-privacy.html",
    33: "033-dmbok-ethics.html",
    34: "034-dmbok-integration.html",
    35: "035-dmbok-etl-elt.html",
    36: "036-dmbok-streaming.html",
    37: "037-dmbok-interoperability.html",
    38: "038-dmbok-documents.html",
    39: "039-dmbok-records.html",
    40: "040-dmbok-content-management.html",
    41: "041-dmbok-master-reference.html",
    42: "042-dmbok-golden-record.html",
    43: "043-dmbok-matching.html",
    44: "044-dmbok-survivorship.html",
    45: "045-dmbok-reference-data.html",
    46: "046-dmbok-mdm.html",
    47: "047-dmbok-warehouse.html",
    48: "048-dmbok-dimensional-model.html",
    49: "049-dmbok-facts-grain.html",
    50: "050-dmbok-scd.html",
    51: "051-dmbok-bi.html",
    52: "052-dmbok-data-lake.html",
    53: "053-dmbok-metadata.html",
    54: "054-dmbok-glossary.html",
    55: "055-dmbok-catalog.html",
    56: "056-dmbok-lineage.html",
    57: "057-dmbok-impact-analysis.html",
    58: "058-dmbok-metadata-management.html",
    59: "059-dmbok-quality.html",
    60: "060-dmbok-profiling.html",
    61: "061-dmbok-quality-rules.html",
    62: "062-dmbok-cleansing.html",
    63: "063-dmbok-root-cause.html",
    64: "064-dmbok-quality-scorecard.html",
    65: "065-dmbok-big-data.html",
    66: "066-dmbok-ai-data.html",
    67: "067-dmbok-maturity.html",
    68: "068-dmbok-integrated-case.html",
    69: "069-dmbok-mock-exam.html",
    70: "070-dmbok-summary.html",
}


class ReaderText(HTMLParser):
    """Collect visible article text while excluding comments, SVG and styles."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.parts = []
        self.images_without_alt = 0
        self.tables = 0
        self.tables_with_caption = 0
        self.tables_with_header = 0
        self.table_depth = 0
        self.table_caption = False
        self.table_header = False
        self.pre_without_overflow = 0
        self.article_count = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag in {"script", "style", "svg"}:
            self.skip_depth += 1
        if not self.skip_depth:
            if tag == "article" and "dmbok-series-article" in values.get("class", "").split():
                self.article_count += 1
            if tag == "img" and not values.get("alt", "").strip():
                self.images_without_alt += 1
            if tag == "table":
                self.tables += 1
                self.table_depth += 1
                self.table_caption = False
                self.table_header = False
            elif tag == "caption" and self.table_depth:
                self.table_caption = True
            elif tag == "th" and self.table_depth:
                self.table_header = True
            elif tag == "pre" and not re.search(r"overflow-x\s*:\s*auto", values.get("style", ""), re.I):
                self.pre_without_overflow += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "svg"} and self.skip_depth:
            self.skip_depth -= 1
        if tag == "table" and self.table_depth:
            self.table_depth -= 1
            if self.table_caption:
                self.tables_with_caption += 1
            if self.table_header:
                self.tables_with_header += 1
            self.table_caption = False
            self.table_header = False

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)


def strip_tags(fragment):
    parser = ReaderText()
    parser.feed(fragment)
    return " ".join(parser.parts)


def quiz_questions(source):
    return re.findall(
        r"<h3>\s*問題\s*([1-3])\s*</h3>(.*?)(?=<h3>\s*問題\s*[1-3]\s*</h3>|<h2)",
        source,
        re.S,
    )


def quiz_findings(path, source):
    errors = []
    if path.name.startswith("069-"):
        start = source.find('<h2>独自英語模擬試験')
        answer = source.find('<h2>解答・日本語解説</h2>')
        end = source.find('<h2>採点と復習</h2>')
        if min(start, answer, end) < 0 or not start < answer < end:
            return ["模試・解答・採点見出しの順序が不正"]
        qs = re.findall(r"<h3>Question\s+(\d{3})</h3>", source[start:answer])
        ans = re.findall(r"<h3>Question\s+(\d{3})[:：]\s*([ABCD])</h3>(.*?)(?=<h3>Question\s+\d{3}[:：]|</details>)", source[answer:end], re.S)
        if qs != [f"{n:03}" for n in range(1, 101)]:
            errors.append(f"模試問題番号が100問連番でない（検出{len(qs)}問）")
        if [row[0] for row in ans] != [f"{n:03}" for n in range(1, 101)]:
            errors.append(f"解答番号が100問連番でない（検出{len(ans)}問）")
        for number, answer_key, body in ans:
            items = re.findall(
                r"<li>\s*<strong>\s*([ABCD])(?:[.．、:：)]\s*|\s+)(.*?)</strong>\s*[:：]\s*(.*?)</li>",
                body,
                re.S,
            )
            labels = [label for label, _, _ in items]
            if sorted(labels) != list("ABCD"):
                errors.append(f"Question {number}: 選択肢A〜Dすべての解説がない")
            correct_items = [label for label, _, explanation in items if "正解" in strip_tags(explanation)]
            if len(correct_items) != 1:
                errors.append(f"Question {number}: 正解選択肢の説明が一つに特定できない")
            elif correct_items[0] != answer_key:
                errors.append(f"Question {number}: 正解キーと選択肢解説が一致しない")
        return errors

    qs = quiz_questions(source)
    if len(qs) != 3 or [q[0] for q in qs] != ["1", "2", "3"]:
        errors.append(f"練習問題が1〜3の3問でない（検出{len(qs)}問）")
    for number, body in qs:
        answer = re.search(r"正解\s*[:：]\s*([ABCD])", body)
        if not answer:
            errors.append(f"問題{number}: 正解記号がない")
            continue
        items = re.findall(r"<li>\s*([ABCD])[:：](.*?)</li>", body, re.S)
        labels = [label for label, _ in items]
        if sorted(labels) != list("ABCD"):
            errors.append(f"問題{number}: 選択肢A〜Dすべての解説がない")
        correct_label = answer.group(1)
        correct_items = [label for label, explanation in items if "正解" in strip_tags(explanation)]
        if len(correct_items) != 1 or correct_items[0] != correct_label:
            errors.append(f"問題{number}: 正解選択肢の解説と正解キーが一致しない")
    return errors


def difficulty_findings():
    path = ROOT / "docs" / "review" / "mock-exam-difficulty.csv"
    if not path.exists():
        return ["第069話の難易度区分表mock-exam-difficulty.csvがない"]
    expected = {"basic": 30, "comparison_application": 40, "scenario": 30}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or not {"question_number", "category", "rationale"}.issubset(rows[0].keys()):
        return ["第069話の難易度区分CSVに必要列がない"]
    errors = []
    numbers = []
    counts = {category: 0 for category in expected}
    for row in rows:
        try:
            number = int(row["question_number"])
        except (TypeError, ValueError):
            errors.append("難易度区分CSVに整数でない問題番号がある")
            continue
        numbers.append(number)
        category = row["category"].strip()
        if category not in expected:
            errors.append(f"Question {number}: 未知の難易度区分 {category!r}")
        else:
            counts[category] += 1
        if not row["rationale"].strip():
            errors.append(f"Question {number}: 難易度区分の根拠が空")
    if numbers != list(range(1, 101)):
        errors.append("難易度区分CSVの問題番号が001〜100の連番でない")
    for category, count in expected.items():
        if counts[category] != count:
            errors.append(f"難易度区分 {category}: {counts[category]}問（目標{count}問）")
    return errors


def main():
    errors = []
    paths = sorted(POSTS.glob("*.html"))
    if len(paths) != 70:
        errors.append(f"記事ファイル数は70でない: {len(paths)}")
    if {p.name for p in paths} != set(EXPECTED.values()):
        errors.append("記事ファイル名が承認済み70話一覧と一致しない")

    counts = []
    question_count = 0
    for number, filename in EXPECTED.items():
        path = POSTS / filename
        if not path.exists():
            continue
        source = path.read_text(encoding="utf-8")
        parser = ReaderText()
        parser.feed(source)
        body_count = len(re.sub(r"\s+", "", "".join(parser.parts)))
        counts.append((number, body_count))
        if parser.article_count != 1:
            errors.append(f"{filename}: dmbok-series-articleのarticle要素が1つでない")
        if parser.images_without_alt:
            errors.append(f"{filename}: alt属性のない画像が{parser.images_without_alt}件")
        if parser.tables != parser.tables_with_caption:
            errors.append(f"{filename}: captionのないtableが{parser.tables-parser.tables_with_caption}件")
        if parser.tables != parser.tables_with_header:
            errors.append(f"{filename}: thのないtableが{parser.tables-parser.tables_with_header}件")
        if parser.pre_without_overflow:
            errors.append(f"{filename}: 横スクロール指定のないpreが{parser.pre_without_overflow}件")
        errors.extend(f"{filename}: {error}" for error in quiz_findings(path, source))
        if number == 69:
            question_count += 100
            if "まとめ・次回予告" not in source:
                errors.append(f"{filename}: まとめ・次回予告の見出しがない")
        else:
            question_count += 3
            if "まとめ・次回予告" not in source and "まとめ・これからの学び" not in source:
                errors.append(f"{filename}: 末尾のまとめ見出しがない")

    css = (ROOT / "blog" / "css" / "blogger-dialogue.css").read_text(encoding="utf-8")
    if ".dmbok-series-article" not in css:
        errors.append("共通CSSに記事ラッパーdmbok-series-articleのセレクターがない")
    if ".qc-series-article" in css:
        errors.append("共通CSSに旧スコープqc-series-articleが残っている")
    if question_count != 307:
        errors.append(f"練習問題数が307でない: {question_count}")
    errors.extend(difficulty_findings())

    if counts:
        regular_counts = [count for n, count in counts if n != 69]
        print(f"Articles: {len(paths)}; questions: {question_count}")
        print(f"Reader-facing characters excluding whitespace/SVG: {min(regular_counts)}–{max(regular_counts)} for episodes 001–068/070; episode 069: {dict(counts).get(69)}")
        short = [n for n, count in counts if n != 69 and count < 3000]
        long = [n for n, count in counts if n != 69 and count > 6000]
        if short:
            errors.append(f"通常記事3,000字未満: {short}")
        if long:
            errors.append(f"通常記事6,000字超: {long}")

    if errors:
        print("FAIL:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS: inventory, lengths, quiz structure, difficulty balance, image alt text, table captions/headers, code overflow, dialogue endings, CSS scope")
    return 0


if __name__ == "__main__":
    sys.exit(main())
