#!/usr/bin/env python3
"""
carousel-reel Environment Diagnostic Tool
Prioritizes WSL2 Ubuntu / Linux standards before checking macOS/Windows fallbacks.
"""

import os
import platform
import shutil
import sys


def find_browser():
    linux_candidates = [
        "chromium",
        "chromium-browser",
        "google-chrome",
        "google-chrome-stable",
        "microsoft-edge",
    ]
    for cmd in linux_candidates:
        found = shutil.which(cmd)
        if found:
            return f"System Binary ({found})"

    win_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for p in win_paths:
        if os.path.exists(p):
            return f"Windows Binary ({p})"

    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            exe = p.chromium.executable_path
            if exe and os.path.exists(exe):
                return f"Playwright Bundled ({exe})"
    except Exception:
        pass

    return None


def main():
    os_name = platform.system()
    is_wsl = "microsoft" in platform.release().lower() if os_name == "Linux" else False
    env_label = "WSL2 Ubuntu / Linux" if is_wsl else os_name

    print(f"=== carousel-reel Environment Check ({env_label}) ===")
    print(f"[OK] Python: {sys.version.split()[0]} ({sys.executable})")

    missing = []

    try:
        import PIL
        print(f"[OK] Pillow: {PIL.__version__}")
    except ImportError:
        print("[MISSING] Pillow (PIL)")
        missing.append("pillow")

    try:
        import playwright
        print("[OK] Playwright Python package: installed")
    except ImportError:
        print("[MISSING] Playwright Python package")
        missing.append("playwright")

    browser = find_browser()
    if browser:
        print(f"[OK] Headless Browser: {browser}")
    else:
        print("[MISSING] Headless Browser (Chromium / Chrome / Edge)")
        missing.append("browser")

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        print(f"[OK] FFmpeg: {ffmpeg}")
    else:
        print("[MISSING] FFmpeg (required for MP4 motion rendering)")
        missing.append("ffmpeg")

    print("-" * 52)
    if not missing:
        print("READY! All dependencies for static PNG and motion MP4 rendering are installed.")
        sys.exit(0)

    print("ACTION REQUIRED — Run these commands (WSL2 Ubuntu / Linux standard first):")
    if "pillow" in missing or "playwright" in missing:
        pkgs = " ".join([p for p in ["pillow", "playwright"] if p in missing])
        print(f"  pip3 install {pkgs}")
    if "browser" in missing:
        print("  sudo apt update && sudo apt install -y chromium-browser   # (or: playwright install chromium)")
    if "ffmpeg" in missing:
        print("  sudo apt update && sudo apt install -y ffmpeg             # (macOS: brew install ffmpeg | Windows: winget install Gyan.FFmpeg)")
    sys.exit(1)


if __name__ == "__main__":
    main()
