#!/usr/bin/env python3
"""Check that all quiz HTML blocks match the selected baseline commit."""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"
DEFAULT_BASELINE = "09ceb2ed4d21919a63ea6fb66fe8ea3a41849b73"


def baseline_html(commit: str, path: Path) -> str:
    relative = path.relative_to(ROOT).as_posix()
    result = subprocess.run(
        ["git", "show", f"{commit}:{relative}"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    return result.stdout.decode("utf-8")


def quiz_fragments(source: str, episode: int) -> list[str]:
    if episode == 69:
        question = source.find("<h2>独自英語模擬試験（100問）</h2>")
        answers = source.find("<h2>解答・日本語解説</h2>")
        end = source.find("<h2>採点と復習</h2>")
        if min(question, answers, end) < 0 or not question < answers < end:
            raise ValueError("069 headings missing or out of order")
        return [source[question:answers], source[answers:end]]

    start = source.find("<h2>理解度チェック</h2>")
    ends = [
        index
        for index in (source.find("<h2>参考資料</h2>", start), source.find("<h2>まとめ", start))
        if index >= 0
    ]
    if start < 0 or not ends:
        raise ValueError(f"{episode:03d} quiz boundary missing")
    return [source[start : min(ends)]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", default=DEFAULT_BASELINE, help="Git commit containing the baseline articles")
    args = parser.parse_args()

    articles = sorted(POSTS.glob("[0-9][0-9][0-9]-dmbok-*.html"))
    if len(articles) != 70:
        raise SystemExit(f"expected 70 articles, found {len(articles)}")

    failures: list[str] = []
    question_count = 0
    answer_count = 0
    byte_identical = 0
    for path in articles:
        episode = int(path.name[:3])
        try:
            current = quiz_fragments(path.read_text(encoding="utf-8"), episode)
            original = quiz_fragments(baseline_html(args.baseline, path), episode)
        except (subprocess.CalledProcessError, ValueError) as error:
            failures.append(f"{episode:03d}: {error}")
            continue
        if current == original:
            byte_identical += 1
        else:
            failures.append(f"{episode:03d}: quiz HTML differs from {args.baseline}")
        if episode == 69:
            question_count += len(re.findall(r"<h3>Question\s+\d{3}</h3>", current[0]))
            answer_count += len(re.findall(r"<h3>Question\s+\d{3}[:：]\s*[ABCD]</h3>", current[1]))
        else:
            question_count += len(re.findall(r"<h3>問題\s*[1-3]</h3>", current[0]))

    if question_count != 307:
        failures.append(f"expected 307 questions, got {question_count}")
    if answer_count != 100:
        failures.append(f"expected 100 mock-exam answer/explanation blocks, got {answer_count}")

    print(
        f"baseline={args.baseline}; articles={len(articles)}; question_blocks={question_count}; "
        f"mock_answers={answer_count}; byte_identical_sections={byte_identical}; failures={len(failures)}"
    )
    for failure in failures:
        print("FAIL", failure)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
