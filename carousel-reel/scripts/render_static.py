#!/usr/bin/env python3
"""
carousel-reel Static PNG Renderer & DOM Overflow Detector
Prioritizes WSL2 Ubuntu / Linux system Chromium/Chrome before falling back to Edge or Playwright Chromium.
"""

import argparse
import asyncio
import json
import shutil
from pathlib import Path

JS_CHECK_OVERFLOW = """() => {
    const canvas = document.getElementById('slide-canvas');
    const safeArea = document.getElementById('safe-area');
    if (!canvas || !safeArea) return { overflow: false, issues: [] };

    const safeRect = safeArea.getBoundingClientRect();
    const issues = [];
    const selectors = ['.slide-header', '.kicker', '.headline', '.body-copy', '.slide-footer'];

    for (const sel of selectors) {
        const el = document.querySelector(sel);
        if (!el) continue;
        const r = el.getBoundingClientRect();
        if (r.bottom > safeRect.bottom + 2 || r.right > safeRect.right + 2 || r.top < safeRect.top - 2) {
            issues.push({
                selector: sel,
                elementBottom: Math.round(r.bottom),
                safeBottom: Math.round(safeRect.bottom)
            });
        }
        if (el.scrollHeight > el.clientHeight + 2) {
            issues.push({
                selector: sel,
                reason: 'internal_vertical_clipping',
                scrollHeight: el.scrollHeight,
                clientHeight: el.clientHeight
            });
        }
    }

    const cs = getComputedStyle(document.body);
    return {
        width: parseInt(cs.width, 10) || 1080,
        height: parseInt(cs.height, 10) || 1350,
        overflow: issues.length > 0,
        issues
    };
}"""


async def launch_smart_browser(playwright_instance):
    for binary in ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]:
        exe_path = shutil.which(binary)
        if exe_path:
            return await playwright_instance.chromium.launch(
                executable_path=exe_path,
                args=["--no-sandbox", "--disable-dev-shm-usage"]
            )

    for channel in ["chrome", "msedge"]:
        try:
            return await playwright_instance.chromium.launch(channel=channel)
        except Exception:
            continue

    return await playwright_instance.chromium.launch(
        args=["--no-sandbox", "--disable-dev-shm-usage"]
    )


async def render_all(html_dir: Path, out_dir: Path):
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("[ERROR] Playwright not installed. Run: pip3 install playwright pillow")
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    html_files = sorted(html_dir.glob("slide-*.html"))
    if not html_files:
        print(f"[ERROR] No slide-*.html files found in {html_dir}")
        return

    manifest = []
    async with async_playwright() as p:
        browser = await launch_smart_browser(p)
        page = await browser.new_page()

        for html_file in html_files:
            await page.goto(html_file.resolve().as_uri(), wait_until="networkidle")
            await page.wait_for_function("window.__ANIM_READY__ === true", timeout=8000)

            meta = await page.evaluate(JS_CHECK_OVERFLOW)
            await page.set_viewport_size({"width": meta["width"], "height": meta["height"]})
            await page.wait_for_timeout(100)

            png_path = out_dir / f"{html_file.stem}.png"
            await page.screenshot(path=str(png_path), type="png")

            status = "OVERFLOW_WARNING" if meta["overflow"] else "OK"
            print(f"[{status}] {html_file.name} -> {png_path.name} ({meta['width']}x{meta['height']})")
            if meta["overflow"]:
                print(f"   Details: {meta['issues']}")

            manifest.append({
                "slide": html_file.stem,
                "png": str(png_path),
                "width": meta["width"],
                "height": meta["height"],
                "overflow": meta["overflow"],
                "issues": meta["issues"]
            })

        await browser.close()

    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render static PNG slides for carousel-reel")
    parser.add_argument("--html-dir", default="project/html", help="Directory containing slide-*.html")
    parser.add_argument("--out-dir", default="project/output/static", help="Output directory for PNGs")
    args = parser.parse_args()
    asyncio.run(render_all(Path(args.html_dir), Path(args.out_dir)))
