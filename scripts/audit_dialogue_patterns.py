#!/usr/bin/env python3
"""Extract candidate metatext and report-like dialogue for human review.

Counts are search aids only; they do not determine whether a line is natural.
"""

from __future__ import annotations

import argparse
import csv
import re
import subprocess
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"
META = re.compile(
    r"第\s*[0-9０-９]{1,3}\s*話|(?<![A-Z0-9\d])0[0-9０-９]{2}\s*(?:話|で|から|では|へ|の)|"
    r"次の記事|次話|次回(?:は|では|に|の話|の回|の記事)|この教材では|本シリーズでは|このシリーズでは"
)
REPORT = re.compile(
    r"(?:を実施します|を確認します|を整理します|として記録します|を記録します|"
    r"を管理します|を検証します|を明確にします|を案にします|分けて管理します|"
    r"を確認しておきます|を特定します|を比較します)"
)


class DialogueParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.group_depth: int | None = None
        self.line_depth: int | None = None
        self.group: list[tuple[str, str]] | None = None
        self.line: dict[str, object] | None = None
        self.groups: list[list[tuple[str, str]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        classes = set((values.get("class") or "").split())
        depth = len(self.stack) + 1
        self.stack.append(tag)
        if tag == "div" and "dialogue" in classes:
            self.group = []
            self.group_depth = depth
        if tag == "div":
            speaker = next((c.split("--", 1)[1] for c in classes if c.startswith("dialogue-line--")), None)
            if speaker:
                self.line = {"speaker": speaker, "text": []}
                self.line_depth = depth

    def handle_endtag(self, tag: str) -> None:
        depth = len(self.stack)
        if tag == "div" and self.line is not None and depth == self.line_depth:
            text = " ".join("".join(self.line["text"]).split())
            if self.group is not None:
                self.group.append((str(self.line["speaker"]), text))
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
        if self.line is not None:
            self.line["text"].append(data)  # type: ignore[union-attr]

    def close(self) -> None:
        super().close()


class ParagraphParser(HTMLParser):
    """Collect non-dialogue paragraph text to find prose metatext candidates."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool]] = []
        self.in_paragraph = False
        self.in_dialogue = False
        self.text: list[str] = []
        self.heading = ""
        self.heading_buffer: list[str] = []
        self.dialogue_heading_seen = False
        self.paragraphs: list[tuple[str, str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        classes = set((values.get("class") or "").split())
        dialogue = self.in_dialogue or any(c.startswith("dialogue-line--") for c in classes)
        self.stack.append((tag, dialogue))
        self.in_dialogue = dialogue
        if tag == "h2":
            self.heading_buffer = []
        if tag == "p":
            self.in_paragraph = True
            self.text = []

    def handle_endtag(self, tag: str) -> None:
        depth = len(self.stack)
        if tag == "p" and self.in_paragraph:
            value = " ".join("".join(self.text).split())
            if value and not self.in_dialogue:
                if re.search(r"まとめ|振り返り|これから", self.heading):
                    role = "ending"
                elif self.heading and not self.dialogue_heading_seen:
                    role = "opening_story"
                else:
                    role = "other"
                self.paragraphs.append((role, self.heading, value))
            self.in_paragraph = False
            self.text = []
        if tag == "h2":
            self.heading = " ".join("".join(self.heading_buffer).split())
            if "会話" in self.heading:
                self.dialogue_heading_seen = True
            self.heading_buffer = []
        if self.stack:
            if self.stack[-1][0] == tag:
                self.stack.pop()
            elif tag in [entry[0] for entry in self.stack]:
                index = len(self.stack) - 1 - [entry[0] for entry in self.stack][::-1].index(tag)
                self.stack = self.stack[:index]
        self.in_dialogue = self.stack[-1][1] if self.stack else False

    def handle_data(self, data: str) -> None:
        if self.in_paragraph:
            self.text.append(data)
        if self.stack and self.stack[-1][0] == "h2":
            self.heading_buffer.append(data)

    def close(self) -> None:
        super().close()


def load_source(path: Path, baseline: str | None) -> str:
    if baseline is None:
        return path.read_text(encoding="utf-8")
    relative = path.relative_to(ROOT).as_posix()
    result = subprocess.run(
        ["git", "show", f"{baseline}:{relative}"], cwd=ROOT, check=True, capture_output=True
    )
    return result.stdout.decode("utf-8")


def scan(paths: list[Path], baseline: str | None) -> tuple[list[dict[str, str]], dict[str, object]]:
    candidates: list[dict[str, str]] = []
    turn_counts: Counter[tuple[str, int]] = Counter()
    speakers: Counter[str] = Counter()
    total_blocks = total_turns = 0
    for path in paths:
        source = load_source(path, baseline)
        parser = DialogueParser()
        parser.feed(source)
        parser.close()
        total_blocks += len(parser.groups)
        for block_index, group in enumerate(parser.groups, 1):
            turn_counts[("opening" if block_index == 1 else "ending", len(group))] += 1
            for speaker, utterance in group:
                if not utterance:
                    continue
                total_turns += 1
                speakers[speaker] += 1
                categories = []
                if META.search(utterance):
                    categories.append("meta_candidate")
                if REPORT.search(utterance):
                    categories.append("report_ending_candidate")
                if categories:
                    candidates.append({
                        "episode": path.name[:3],
                        "filename": path.name,
                        "block": "opening" if block_index == 1 else "ending",
                        "speaker": speaker,
                        "categories": ";".join(categories),
                        "context": "dialogue",
                        "text": utterance,
                    })
        prose_parser = ParagraphParser()
        prose_parser.feed(source)
        prose_parser.close()
        for role, heading, paragraph in prose_parser.paragraphs:
            if role in {"opening_story", "ending"} and META.search(paragraph):
                candidates.append({
                    "episode": path.name[:3],
                    "filename": path.name,
                    "block": "prose",
                    "speaker": "",
                    "categories": "meta_candidate",
                    "context": f"{role}: {heading}",
                    "text": paragraph,
                })
    return candidates, {
        "articles": len(paths),
        "dialogue_blocks": total_blocks,
        "dialogue_turns": total_turns,
        "speakers": speakers,
        "turn_counts": turn_counts,
        "meta_candidates": sum("meta_candidate" in row["categories"] for row in candidates),
        "report_ending_candidates": sum("report_ending_candidate" in row["categories"] for row in candidates),
        "candidates": len(candidates),
    }


def show(label: str, metrics: dict[str, object]) -> None:
    speakers = metrics["speakers"]
    assert isinstance(speakers, Counter)
    shapes = metrics["turn_counts"]
    assert isinstance(shapes, Counter)
    print(
        f"{label}: articles={metrics['articles']}; blocks={metrics['dialogue_blocks']}; "
        f"turns={metrics['dialogue_turns']}; speakers="
        f"maki:{speakers['maki']},ai:{speakers['ai']},guest:{speakers['guest']}; "
        f"meta_candidates={metrics['meta_candidates']}; "
        f"report_ending_candidates={metrics['report_ending_candidates']}"
    )
    for kind in ("opening", "ending"):
        groups = [(turns, count) for (shape, turns), count in sorted(shapes.items()) if shape == kind]
        print(f"  {kind}_turn_distribution=" + ", ".join(f"{n}:{count}" for n, count in groups))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", default="2895ca44f11ebe50575810c9dfb76012a9965276")
    parser.add_argument("--no-baseline", action="store_true", help="scan only the working tree")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/review/v4/dialogue-pattern-candidates.csv")
    parser.add_argument("--baseline-output", type=Path, default=ROOT / "docs/review/v4/dialogue-pattern-candidates-v3.csv")
    args = parser.parse_args()
    paths = sorted(POSTS.glob("[0-9][0-9][0-9]-dmbok-*.html"))
    if len(paths) != 70:
        raise SystemExit(f"expected 70 articles, found {len(paths)}")
    candidates, current = scan(paths, None)
    show("current", current)
    prior_candidates: list[dict[str, str]] | None = None
    if not args.no_baseline:
        prior_candidates, prior = scan(paths, args.baseline)
        show(f"baseline:{args.baseline[:8]}", prior)
        print(f"  candidate_change={len(candidates) - len(prior_candidates):+d}")
    def write_candidates(path: Path, rows: list[dict[str, str]]) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8-sig", newline="") as stream:
            fields = ["episode", "filename", "block", "speaker", "categories", "context", "text"]
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    write_candidates(args.output, candidates)
    if prior_candidates is not None:
        write_candidates(args.baseline_output, prior_candidates)
    print(f"candidate_csv={args.output.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
