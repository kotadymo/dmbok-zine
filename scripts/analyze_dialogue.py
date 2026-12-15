#!/usr/bin/env python3
"""Extract comparable dialogue and story metrics from the 70 Blogger articles.

This reports mechanical counts and candidate near-duplicates. It does not score
dialogue naturalness, narrative quality, or learning outcomes.
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from difflib import SequenceMatcher
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"


class ArticleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.sections: list[dict[str, object]] = []
        self.current_section: dict[str, object] | None = None
        self.heading: list[str] | None = None
        self.in_heading = False
        self.groups: list[list[dict[str, str]]] = []
        self.group: list[dict[str, str]] | None = None
        self.group_depth: int | None = None
        self.line: dict[str, object] | None = None
        self.line_depth: int | None = None
        self.story_paragraph: list[str] = []
        self.capture_story_paragraph = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        classes = set((values.get("class") or "").split())
        depth = len(self.stack) + 1
        self.stack.append(tag)

        if tag == "h2":
            if self.current_section is not None:
                self.sections.append(self.current_section)
            self.heading = []
            self.in_heading = True
            self.current_section = None
        elif tag == "p" and not self.sections and self.current_section is not None:
            self.capture_story_paragraph = True
            self.story_paragraph = []

        if tag == "div" and "dialogue" in classes:
            self.group = []
            self.group_depth = depth
        if tag == "div":
            speaker_class = next((c for c in classes if c.startswith("dialogue-line--")), None)
            if speaker_class:
                self.line = {"speaker": speaker_class.split("--", 1)[1], "text": []}
                self.line_depth = depth

    def handle_endtag(self, tag: str) -> None:
        depth = len(self.stack)
        if tag == "h2" and self.in_heading and self.heading is not None:
            title = " ".join("".join(self.heading).split())
            self.current_section = {"title": title, "text": []}
            self.in_heading = False
            self.heading = None
        if tag == "p" and self.capture_story_paragraph:
            self.capture_story_paragraph = False
        if tag == "div" and self.line is not None and depth == self.line_depth:
            self.line["text"] = " ".join("".join(self.line["text"]).split())
            if self.group is not None:
                self.group.append(self.line)  # type: ignore[arg-type]
            self.line = None
            self.line_depth = None
        if tag == "div" and self.group is not None and depth == self.group_depth:
            self.groups.append(self.group)
            self.group = None
            self.group_depth = None

        if self.stack:
            if self.stack[-1] == tag:
                self.stack.pop()
            elif tag in self.stack:
                index = len(self.stack) - 1 - self.stack[::-1].index(tag)
                self.stack = self.stack[:index]

    def handle_data(self, data: str) -> None:
        if self.in_heading and self.heading is not None:
            self.heading.append(data)
        elif self.current_section is not None:
            self.current_section["text"].append(data)  # type: ignore[union-attr]
        if self.line is not None:
            self.line["text"].append(data)  # type: ignore[union-attr]
        if self.capture_story_paragraph:
            self.story_paragraph.append(data)

    def close(self) -> None:
        super().close()
        if self.current_section is not None:
            self.sections.append(self.current_section)


def article_metrics(path: Path) -> tuple[dict[str, object], list[tuple[int, int, str, str]]]:
    parser = ArticleParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    sections = parser.sections
    headings = [str(section["title"]) for section in sections]
    all_lines = [line for group in parser.groups for line in group]
    first_dialogue = next((i for i, title in enumerate(headings) if "会話" in title), None)
    quiz = next((i for i, title in enumerate(headings) if "理解度チェック" in title), len(sections))
    summary = next((i for i, title in enumerate(headings) if re.search("まとめ|振り返り", title)), len(sections))
    expert_start = (first_dialogue + 1) if first_dialogue is not None else 0
    expert_chars = sum(len("".join(sections[i]["text"])) for i in range(expert_start, min(quiz, summary)))
    main_dialogue = parser.groups[0] if parser.groups else []
    ending_dialogue = parser.groups[-1] if len(parser.groups) > 1 else []
    maki_main = [line for line in main_dialogue if line["speaker"] == "maki"]
    story_chars = len("".join(sections[0]["text"])) if sections else 0
    record: dict[str, object] = {
        "episode": path.name[:3],
        "filename": path.name,
        "h2_count": len(headings),
        "dialogue_blocks": len(parser.groups),
        "dialogue_turns": len(all_lines),
        "maki_turns": sum(line["speaker"] == "maki" for line in all_lines),
        "ai_turns": sum(line["speaker"] == "ai" for line in all_lines),
        "guest_turns": sum(line["speaker"] == "guest" for line in all_lines),
        "maki_share": round(sum(line["speaker"] == "maki" for line in all_lines) / len(all_lines), 3) if all_lines else 0,
        "opening_turns": len(main_dialogue),
        "opening_maki_turns": sum(line["speaker"] == "maki" for line in main_dialogue),
        "opening_ai_turns": sum(line["speaker"] == "ai" for line in main_dialogue),
        "closing_turns": len(ending_dialogue),
        "opening_speaker_sequence": "-".join(str(line["speaker"]) for line in main_dialogue),
        "closing_speaker_sequence": "-".join(str(line["speaker"]) for line in ending_dialogue),
        "closing_maki_turns": sum(line["speaker"] == "maki" for line in ending_dialogue),
        "closing_ai_turns": sum(line["speaker"] == "ai" for line in ending_dialogue),
        "opening_maki_question_candidates": sum(
            bool(re.search(r"[?？]|どう|なぜ|どちら|何を|誰が|どの", str(line["text"]))) for line in maki_main
        ),
        "opening_maki_proposal_candidates": sum(
            bool(re.search(r"提案|確認し|調べ|試し|作り|記録し|〜よう|ましょう|必要です", str(line["text"])))
            for line in maki_main
        ),
        "story_chars": story_chars,
        "expert_chars": expert_chars,
        "opening_story_heading": headings[0] if headings else "",
        "opening_story_paragraph": " ".join("".join(parser.story_paragraph).split()),
        "headings": " / ".join(headings),
    }
    lines = [
        (int(path.name[:3]), group_index, str(line["speaker"]), str(line["text"]))
        for group_index, group in enumerate(parser.groups)
        for line in group
        if str(line["text"]).strip()
    ]
    return record, lines


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=ROOT / "docs/review/v3/dialogue-metrics-v3.csv")
    cli.add_argument("--baseline", type=Path, default=ROOT / "docs/review/v3/dialogue-metrics-baseline.csv")
    args = cli.parse_args()

    paths = sorted(POSTS.glob("[0-9][0-9][0-9]-*.html"))
    records: list[dict[str, object]] = []
    lines: list[tuple[int, int, str, str]] = []
    for path in paths:
        metrics, article_lines = article_metrics(path)
        records.append(metrics)
        lines.extend(article_lines)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]) if records else [], lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

    exact = Counter(text for _, _, _, text in lines)
    repeated = sum(count - 1 for count in exact.values() if count > 1)
    near: list[dict[str, object]] = []
    for index, first in enumerate(lines):
        episode_a, block_a, speaker_a, text_a = first
        if len(text_a) < 24:
            continue
        for episode_b, block_b, speaker_b, text_b in lines[index + 1 :]:
            if episode_a == episode_b or speaker_a != speaker_b or len(text_b) < 24:
                continue
            ratio = SequenceMatcher(None, text_a, text_b).ratio()
            if ratio >= 0.82:
                near.append({
                    "similarity": round(ratio, 3),
                    "episode_a": f"{episode_a:03d}", "block_a": block_a, "speaker": speaker_a, "line_a": text_a,
                    "episode_b": f"{episode_b:03d}", "block_b": block_b, "line_b": text_b,
                })
    near.sort(key=lambda row: float(row["similarity"]), reverse=True)
    near_path = args.output.with_name("dialogue-near-duplicates.csv")
    with near_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["similarity", "episode_a", "block_a", "speaker", "line_a", "episode_b", "block_b", "line_b"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(near)
    # Group sequence patterns are computed directly from the extracted HTML.
    parser_patterns: Counter[tuple[str, ...]] = Counter()
    for path in paths:
        parser = ArticleParser()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        for group in parser.groups:
            parser_patterns[tuple(line["speaker"] for line in group)] += 1

    baseline = read_csv(args.baseline) if args.baseline.exists() else []
    print(f"articles={len(records)}; dialogue_blocks={sum(int(r['dialogue_blocks']) for r in records)}; dialogue_turns={len(lines)}")
    print(
        f"Maki={sum(int(r['maki_turns']) for r in records)}; "
        f"AI={sum(int(r['ai_turns']) for r in records)}; "
        f"guest={sum(int(r['guest_turns']) for r in records)}; "
        f"mean_turns/article={len(lines)/len(records):.2f}"
        if records else ""
    )
    print(f"exact_repeated_lines_after_first={repeated}")
    print(f"near_duplicate_candidates_similarity_ge_0.82={len(near)} (same speaker, different episode, >=24 chars; candidate review only)")
    print("dialogue block shapes:")
    for sequence, count in parser_patterns.most_common():
        print(f"  {count}: {len(sequence)} turns ({' '.join(sequence)})")

    if baseline:
        old = {row["episode"]: row for row in baseline}
        baseline_turns = sum(int(row["dialogue_turns"]) for row in baseline)
        baseline_blocks = sum(int(row["dialogue_blocks"]) for row in baseline)
        print(f"baseline comparison: turns {baseline_turns} -> {len(lines)} ({len(lines)-baseline_turns:+d}); blocks {baseline_blocks} -> {sum(int(r['dialogue_blocks']) for r in records)}")
        missing = sorted(set(old) - {str(row["episode"]) for row in records})
        if missing:
            print(f"missing baseline episodes: {', '.join(missing)}")
    print(f"CSV={args.output}")
    print(f"near_duplicates={near_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
