#!/usr/bin/env python3
"""
carousel-reel Copywriting & Hook Linter
Validates word counts per slide, first-line caption length (<125 chars),
and flags banned AI cliches before rendering.
"""

import json
import re
import sys
from pathlib import Path

BANNED_PHRASES = [
    "di era digital",
    "serba cepat",
    "bukan sekadar",
    "bukan hanya",
    "mari kita selami",
    "rahasia yang jarang diketahui",
    "kesimpulannya",
    "in today's fast-paced",
    "not just x, but y",
    "let's dive in",
]


def count_words(text: str) -> int:
    clean = re.sub(r"<[^>]+>", "", text or "")
    return len([w for w in clean.strip().split() if w])


def lint_plan(plan_path: Path) -> int:
    if not plan_path.exists():
        print(f"[ERROR] File not found: {plan_path}")
        return 1

    data = json.loads(plan_path.read_text(encoding="utf-8"))
    slides = data.get("slides", [])
    caption = data.get("caption", "")
    platform = data.get("platform", "instagram")

    errors = []
    warnings = []

    if platform.lower() == "tiktok" and len(slides) < 4:
        errors.append(f"TikTok Photo Mode requires at least 4 slides (found {len(slides)}).")
    elif len(slides) < 2:
        errors.append("Carousel must contain at least 2 slides.")

    first_line = caption.splitlines()[0] if caption.strip() else ""
    if len(first_line) > 125:
        errors.append(f"Caption first line exceeds 125 chars ({len(first_line)} chars).")

    for idx, slide in enumerate(slides, start=1):
        headline = slide.get("headline", "")
        body = slide.get("body", "")
        h_words = count_words(headline)
        b_words = count_words(body)

        if idx == 1 and h_words > 12:
            warnings.append(f"Slide 1 headline is {h_words} words (target: <=10 words for punchy hook).")
        if b_words > 30:
            errors.append(f"Slide {idx} body exceeds 30 words ({b_words} words).")

        combined = f"{headline} {body}".lower()
        for phrase in BANNED_PHRASES:
            if phrase in combined:
                errors.append(f"Slide {idx} contains banned AI cliche: '{phrase}'.")

    for phrase in BANNED_PHRASES:
        if phrase in caption.lower():
            errors.append(f"Caption contains banned AI cliche: '{phrase}'.")

    print(f"=== carousel-reel Copy Lint Report ({len(slides)} slides | {platform}) ===")
    for w in warnings:
        print(f"[WARN]  {w}")
    for e in errors:
        print(f"[FAIL]  {e}")

    if not errors:
        print("[PASS]  All copywriting, hook, and caption rules passed.")
        return 0
    return 1


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("project/plan.json")
    sys.exit(lint_plan(target))
