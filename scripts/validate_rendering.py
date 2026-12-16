#!/usr/bin/env python3
"""Render every Blogger article at mobile and desktop widths with Chromium."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError as error:  # pragma: no cover - environment dependent
    raise SystemExit("Install the Playwright Python package to run this check") from error


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog" / "posts"
CSS = ROOT / "blog" / "css" / "blogger-dialogue.css"
PLACEHOLDER_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\x0bIDATx\x9cc`\x00\x02\x00\x00\x05\x00\x01"
    b"\xa5\xf6E\x8d\x00\x00\x00\x00IEND\xaeB`\x82"
)
VIEWPORTS = [(375, 812), (1280, 900)]


def main() -> int:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=ROOT / "docs/review/v4/rendering-results.csv")
    cli.add_argument("--screenshots", type=Path, help="Optional directory for full-page review screenshots")
    args = cli.parse_args()
    paths = sorted(POSTS.glob("[0-9][0-9][0-9]-dmbok-*.html"))
    if len(paths) != 70:
        raise SystemExit(f"expected 70 articles, found {len(paths)}")

    results: list[dict[str, object]] = []
    failures = 0
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    css_text = CSS.read_text(encoding="utf-8")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            executable_path="/usr/bin/chromium",
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )
        page = browser.new_page()

        def replace_remote_images(route) -> None:
            if route.request.resource_type == "image" and route.request.url.startswith(("http://", "https://")):
                route.fulfill(status=200, content_type="image/png", body=PLACEHOLDER_PNG)
            else:
                route.continue_()

        page.route("**/*", replace_remote_images)
        for path in paths:
            article_html = path.read_text(encoding="utf-8")
            document = (
                '<!doctype html><html><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                f"<style>{css_text}</style></head><body>{article_html}</body></html>"
            )
            for width, height in VIEWPORTS:
                page.set_viewport_size({"width": width, "height": height})
                try:
                    page.set_content(document, wait_until="load", timeout=15000)
                    metrics = page.evaluate("""() => ({
                      viewport: document.documentElement.clientWidth,
                      document: document.documentElement.scrollWidth,
                      body: document.body.scrollWidth,
                      article: document.querySelectorAll('.dmbok-series-article').length,
                      images: document.querySelectorAll('img').length,
                      missingAlt: [...document.querySelectorAll('img')].filter((img) => !img.hasAttribute('alt') || !img.getAttribute('alt').trim()).length,
                      tables: document.querySelectorAll('table').length,
                    })""")
                    overflow = int(metrics["document"]) > width or int(metrics["body"]) > width
                    passed = int(metrics["article"]) == 1 and not overflow and int(metrics["missingAlt"]) == 0
                    if not passed:
                        failures += 1
                    results.append({
                        "episode": path.name[:3],
                        "filename": path.name,
                        "viewport": width,
                        "document_width": metrics["document"],
                        "body_width": metrics["body"],
                        "article_wrappers": metrics["article"],
                        "images": metrics["images"],
                        "missing_alt": metrics["missingAlt"],
                        "tables": metrics["tables"],
                        "result": "PASS" if passed else "FAIL",
                    })
                    if args.screenshots and path.name[:3] in {"025", "037", "041", "046", "068", "070"}:
                        page.screenshot(path=args.screenshots / f"{path.name[:3]}-{width}.png", full_page=True)
                except Exception as error:  # preserve all article failures in the report
                    failures += 1
                    results.append({
                        "episode": path.name[:3],
                        "filename": path.name,
                        "viewport": width,
                        "document_width": "",
                        "body_width": "",
                        "article_wrappers": "",
                        "images": "",
                        "missing_alt": "",
                        "tables": "",
                        "result": f"FAIL: {type(error).__name__}: {error}",
                    })
        browser.close()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = ["episode", "filename", "viewport", "document_width", "body_width", "article_wrappers", "images", "missing_alt", "tables", "result"]
    with args.output.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
    print(f"rendered={len(results)}; passed={len(results) - failures}; failed={failures}; csv={args.output}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
