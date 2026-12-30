#!/usr/bin/env python3
import argparse
from pathlib import Path
from PIL import Image, ImageOps

def process_image(src: Path, dst: Path, width: int, height: int, quality: int = 90):
    with Image.open(src) as img:
        rgb = img.convert("RGB")
        fitted = ImageOps.fit(rgb, (width, height), method=Image.Resampling.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        fitted.save(dst, format="WEBP", quality=quality, method=6)
    print(f"[OK] {src.name} -> {dst} ({width}x{height}, {dst.stat().st_size // 1024} KB)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch crop & encode studio visuals to uniform WebP")
    parser.add_argument("--input", required=True, help="Input PNG/JPG file or directory")
    parser.add_argument("--output", required=True, help="Output WebP file or directory")
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--height", type=int, default=1000)
    parser.add_argument("--quality", type=int, default=90)
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    if in_path.is_dir():
        for f in sorted(in_path.iterdir()):
            if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                process_image(f, out_path / f"{f.stem}.webp", args.width, args.height, args.quality)
    else:
        process_image(in_path, out_path, args.width, args.height, args.quality)
