#!/usr/bin/env python3
"""
carousel-reel Visual QA Generator
Builds a contact-sheet.png (highlighting any overflow slide in red)
and grid-preview.png (simulating 1:1 and 3:4 profile grid crops on Slide 1).
"""

import argparse
import json
import math
from pathlib import Path


def build_qa(static_dir: Path):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("[ERROR] Pillow not installed. Run: pip3 install pillow")
        return

    pngs = sorted(static_dir.glob("slide-*.png"))
    if not pngs:
        print(f"[ERROR] No PNG slides found in {static_dir}")
        return

    manifest_file = static_dir / "manifest.json"
    overflow_map = {}
    if manifest_file.exists():
        for entry in json.loads(manifest_file.read_text(encoding="utf-8")):
            overflow_map[entry["slide"]] = entry.get("overflow", False)

    thumb_w = 360
    sample = Image.open(pngs[0])
    scale = thumb_w / sample.width
    thumb_h = int(sample.height * scale)

    cols = min(4, len(pngs))
    rows = math.ceil(len(pngs) / cols)
    gap = 24

    sheet_w = cols * thumb_w + (cols + 1) * gap
    sheet_h = rows * thumb_h + (rows + 1) * gap
    sheet = Image.new("RGB", (sheet_w, sheet_h), (20, 22, 28))
    draw = ImageDraw.Draw(sheet)

    for idx, p in enumerate(pngs):
        img = Image.open(p).resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        r = idx // cols
        c = idx % cols
        x = gap + c * (thumb_w + gap)
        y = gap + r * (thumb_h + gap)
        sheet.paste(img, (x, y))

        if overflow_map.get(p.stem, False):
            draw.rectangle([x - 4, y - 4, x + thumb_w + 4, y + thumb_h + 4], outline=(239, 68, 68), width=6)

    sheet_path = static_dir / "contact-sheet.png"
    sheet.save(sheet_path)
    print(f"[QA] Contact sheet saved -> {sheet_path}")

    # Profile Grid Crop Preview (Slide 1)
    cover = Image.open(pngs[0])
    w, h = cover.size
    crop_11_top = max(0, (h - w) // 2)
    crop_11 = cover.crop((0, crop_11_top, w, min(h, crop_11_top + w))).resize((400, 400), Image.Resampling.LANCZOS)

    h_34 = int(w * 4 / 3)
    crop_34_top = max(0, (h - h_34) // 2)
    crop_34 = cover.crop((0, crop_34_top, w, min(h, crop_34_top + h_34))).resize((400, 533), Image.Resampling.LANCZOS)

    grid_img = Image.new("RGB", (880, 580), (20, 22, 28))
    grid_img.paste(crop_11, (24, 24))
    grid_img.paste(crop_34, (456, 24))
    grid_path = static_dir / "grid-preview.png"
    grid_img.save(grid_path)
    print(f"[QA] Profile grid crop preview saved -> {grid_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate QA contact sheet and grid crop preview")
    parser.add_argument("--static-dir", default="project/output/static", help="Directory containing rendered PNGs")
    args = parser.parse_args()
    build_qa(Path(args.static_dir))
