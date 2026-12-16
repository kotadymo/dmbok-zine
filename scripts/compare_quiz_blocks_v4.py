#!/usr/bin/env python3
"""Strictly compare quiz blocks with an explicit, hash-verified change manifest."""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"
DEFAULT_BASELINE = "2895ca44f11ebe50575810c9dfb76012a9965276"


def baseline_html(commit: str, path: Path) -> str:
    relative = path.relative_to(ROOT).as_posix()
    result = subprocess.run(
        ["git", "show", f"{commit}:{relative}"], cwd=ROOT, check=True, capture_output=True
    )
    return result.stdout.decode("utf-8")


def bounds(source: str, start_text: str, end_text: str, label: str) -> tuple[int, int]:
    start = source.find(start_text)
    end = source.find(end_text, start + len(start_text)) if start >= 0 else -1
    if start < 0 or end < 0 or end <= start:
        raise ValueError(f"{label}: section boundary missing or out of order")
    return start, end


def fragments(source: str, episode: int) -> tuple[dict[str, str], int, int]:
    parts: dict[str, str] = {}
    if episode == 69:
        q_start, q_end = bounds(source, "<h2>独自英語模擬試験（100問）</h2>", "<h2>解答・日本語解説</h2>", "069 questions")
        a_start, a_end = bounds(source, "<h2>解答・日本語解説</h2>", "<h2>採点と復習</h2>", "069 explanations")
        question_section = source[q_start:q_end]
        question_matches = list(re.finditer(r"<section><h3>Question\s+(\d{3})</h3>.*?</section>", question_section, re.S))
        if len(question_matches) != 100:
            raise ValueError(f"069: expected 100 question sections, got {len(question_matches)}")
        parts["question_prefix"] = question_section[: question_matches[0].start()]
        parts["question_suffix"] = question_section[question_matches[-1].end() :]
        for match in question_matches:
            parts[f"Q{match.group(1)}.question"] = match.group(0)

        answer_section = source[a_start:a_end]
        answer_matches = list(re.finditer(r"<h3>Question\s+(\d{3})[：:]\s*([ABCD])</h3>", answer_section))
        if len(answer_matches) != 100:
            raise ValueError(f"069: expected 100 answer headings, got {len(answer_matches)}")
        parts["answer_prefix"] = answer_section[: answer_matches[0].start()]
        for index, match in enumerate(answer_matches):
            end = answer_matches[index + 1].start() if index + 1 < len(answer_matches) else len(answer_section)
            parts[f"Q{match.group(1)}.explanation"] = answer_section[match.start() : end]
        keys = Counter(match.group(2) for match in answer_matches)
        if keys != Counter({"A": 25, "B": 25, "C": 25, "D": 25}):
            raise ValueError(f"069: answer distribution is not A-D 25 each: {dict(keys)}")
        return parts, 100, 100

    q_start = source.find("<h2>理解度チェック</h2>")
    if q_start < 0:
        raise ValueError(f"{episode:03d}: quiz heading missing")
    ends = [index for index in (source.find("<h2>参考資料</h2>", q_start), source.find("<h2>まとめ", q_start)) if index >= 0]
    if not ends:
        raise ValueError(f"{episode:03d}: quiz end missing")
    q_end = min(ends)
    section = source[q_start:q_end]
    matches = list(re.finditer(r"<h3>問題\s*([1-3])</h3>", section))
    if len(matches) != 3:
        raise ValueError(f"{episode:03d}: expected 3 question headings, got {len(matches)}")
    parts["quiz_prefix"] = section[: matches[0].start()]
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(section)
        parts[f"Q{match.group(1)}.block"] = section[match.start() : end]
    return parts, 3, 0


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_manifest(path: Path) -> dict[tuple[int, str, str], tuple[str, str]]:
    if not path.exists():
        return {}
    result: dict[tuple[int, str, str], tuple[str, str]] = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if not row.get("episode") or not row.get("question") or not row.get("component"):
                raise ValueError("manifest row is missing episode, question, or component")
            episode = int(row["episode"])
            question = row["question"].strip()
            component = row["component"].strip()
            if component == "question+explanation":
                for subcomponent in ("question", "explanation"):
                    key = (episode, question, subcomponent)
                    old = row.get(f"{subcomponent}_before_sha256", "").strip().lower()
                    new = row.get(f"{subcomponent}_after_sha256", "").strip().lower()
                    if not old or not new or key in result:
                        raise ValueError(f"manifest must contain unique before/after hashes for {key}")
                    result[key] = (old, new)
            else:
                key = (episode, question, component)
                if key in result:
                    raise ValueError(f"duplicate manifest entry: {key}")
                result[key] = (row["before_sha256"].strip().lower(), row["after_sha256"].strip().lower())
    return result


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--baseline", default=DEFAULT_BASELINE, help="Git commit with the v3 quiz blocks")
    cli.add_argument("--manifest", type=Path, default=ROOT / "docs/review/v4/question-change-log.csv")
    args = cli.parse_args()
    articles = sorted(POSTS.glob("[0-9][0-9][0-9]-dmbok-*.html"))
    if len(articles) != 70:
        raise SystemExit(f"expected 70 articles, found {len(articles)}")
    approved = load_manifest(args.manifest)
    actual_differences: set[tuple[int, str, str]] = set()
    questions = mock_answers = 0
    failures: list[str] = []

    for path in articles:
        episode = int(path.name[:3])
        try:
            before, before_questions, before_answers = fragments(baseline_html(args.baseline, path), episode)
            after, after_questions, after_answers = fragments(path.read_text(encoding="utf-8"), episode)
        except (subprocess.CalledProcessError, ValueError) as error:
            failures.append(f"{episode:03d}: {error}")
            continue
        questions += after_questions
        mock_answers += after_answers
        for key in sorted(set(before) | set(after)):
            old, new = before.get(key), after.get(key)
            if old == new:
                continue
            if old is None or new is None:
                failures.append(f"{episode:03d} {key}: component added or removed")
                continue
            component_name = key.rsplit(".", 1) if "." in key else (key, "")
            if key.startswith("Q") and "." in key:
                qid, component = component_name
            elif key.startswith("Q") and "." not in key:
                qid, component = key, "block"
            else:
                failures.append(f"{episode:03d} {key}: non-question quiz markup changed")
                continue
            manifest_key = (episode, qid, component)
            actual_differences.add(manifest_key)
            expected = approved.get(manifest_key)
            if expected is None:
                failures.append(f"{episode:03d} {qid} {component}: unapproved quiz change")
                continue
            if expected != (sha(old), sha(new)):
                failures.append(f"{episode:03d} {qid} {component}: manifest hashes do not match the actual before/after blocks")
            if episode == 69 and component == "explanation":
                old_category = re.search(r"<p><small>(.*?)</small></p>", old)
                new_category = re.search(r"<p><small>(.*?)</small></p>", new)
                if (old_category.group(1) if old_category else None) != (new_category.group(1) if new_category else None):
                    failures.append(f"069 {qid}: subject area label changed")
    for entry in approved.keys() - actual_differences:
        failures.append(f"{entry}: manifest approves a change that did not occur")
    if questions != 307:
        failures.append(f"expected 307 quiz questions, got {questions}")
    if mock_answers != 100:
        failures.append(f"expected 100 mock answer blocks, got {mock_answers}")
    print(
        f"baseline={args.baseline}; articles={len(articles)}; questions={questions}; mock_answers={mock_answers}; "
        f"approved_changes={len(approved)}; actual_changes={len(actual_differences)}; failures={len(failures)}"
    )
    for failure in failures:
        print("FAIL", failure)
    if not failures:
        print("PASS: all quiz blocks match the baseline except hash-verified, documented question changes")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
