#!/usr/bin/env python3
"""
Gemini Web App 'Read Aloud' Audio Extractor (Google AI Plus Session)
Uses persistent profile at ~/.cache/ms-playwright/google-ai-profile via CDP 9222.
Usage: python3 gemini_read_aloud.py --text "Naskah narasi" --out output.mp3
"""
import argparse, base64, json, os, re, subprocess, time
from pathlib import Path
from playwright.sync_api import sync_playwright

PROFILE = os.path.expanduser("~/.cache/ms-playwright/google-ai-profile")

def extract_audio_from_payload(raw_bytes: bytes) -> bytes | None:
    # Check direct MP3 / OGG / WAV headers
    if raw_bytes[:3] == b"ID3" or raw_bytes[:2] in (b"\xff\xfb", b"\xff\xf3", b"\xff\xf2"):
        return raw_bytes
    if raw_bytes[:4] in (b"OggS", b"RIFF"):
        return raw_bytes
    # Check Google batchexecute / JSON base64 audio payloads
    txt = raw_bytes.decode("utf-8", errors="ignore")
    for m in re.finditer(r'"([A-Za-z0-9+/=]{8000,})"', txt):
        try:
            decoded = base64.b64decode(m.group(1))
            if decoded[:3] == b"ID3" or decoded[:2] in (b"\xff\xfb", b"\xff\xf3") or decoded[:4] in (b"OggS", b"RIFF"):
                return decoded
        except Exception:
            pass
    return None

def synthesize(text: str, out_path: Path) -> bool:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pkill", "-f", "user-data-dir=" + PROFILE], capture_output=True)
    time.sleep(2)
    chrome = subprocess.Popen(
        ["google-chrome", f"--user-data-dir={PROFILE}", "--remote-debugging-port=9222",
         "--no-first-run", "--no-default-browser-check", "https://google.com"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    time.sleep(10)
    captured_audio = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            ctx = browser.contexts[0]
            page = ctx.pages[0] if ctx.pages else ctx.new_page()

            def on_response(resp):
                try:
                    ctype = resp.headers.get("content-type", "").lower()
                    url = resp.url.lower()
                    if any(k in ctype for k in ("audio/", "octet-stream")) or any(k in url for k in ("tts", "speech", "batchexecute", "readaloud")):
                        body = resp.body()
                        if len(body) > 4000:
                            audio = extract_audio_from_payload(body)
                            if audio:
                                captured_audio.append(audio)
                except Exception:
                    pass

            page.on("response", on_response)

            # Start fresh chat
            for label in ("Percakapan baru", "New chat"):
                try:
                    page.get_by_text(label, exact=False).first.click(timeout=3000)
                    page.wait_for_timeout(1500)
                    break
                except Exception:
                    pass

            # Ask Gemini to echo exact text verbatim
            prompt = f"Tuliskan ulang kalimat berikut secara persis tanpa tambahan kata pembuka atau penutup apa pun:\n\n{text}"
            box = page.locator("div[contenteditable='true'], textarea").first
            box.click()
            box.fill(prompt)
            page.keyboard.press("Enter")
            page.wait_for_timeout(8000)

            # Click Listen / Dengarkan button on the latest response
            clicked = False
            for sel in [
                "button[aria-label*='Dengarkan' i]",
                "button[aria-label*='Listen' i]",
                "button[mattooltip*='Dengarkan' i]",
                "button[mattooltip*='Listen' i]"
            ]:
                btns = page.locator(sel)
                if btns.count() > 0:
                    btns.last.click(timeout=5000)
                    clicked = True
                    break

            if not clicked:
                # Try opening 'More' (Lainnya) menu if Listen button is nested
                for more_sel in ["button[aria-label*='Lainnya' i]", "button[aria-label*='More' i]"]:
                    mbtns = page.locator(more_sel)
                    if mbtns.count() > 0:
                        mbtns.last.click(timeout=3000)
                        page.wait_for_timeout(800)
                        for item in ("Dengarkan", "Listen"):
                            try:
                                page.get_by_text(item, exact=False).last.click(timeout=2000)
                                clicked = True
                                break
                            except Exception:
                                pass
                    if clicked:
                        break

            # Wait for audio stream capture
            for _ in range(25):
                if captured_audio:
                    break
                page.wait_for_timeout(1000)

            if captured_audio:
                raw_file = out_path.with_suffix(".raw_audio")
                raw_file.write_bytes(max(captured_audio, key=len))
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(raw_file), "-ar", "44100", "-ac", "1", "-b:a", "192k", str(out_path)],
                    capture_output=True
                )
                raw_file.unlink(missing_ok=True)
                return out_path.exists() and out_path.stat().st_size > 1000
            return False
    finally:
        chrome.terminate()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    ok = synthesize(args.text, Path(args.out))
    print("READ_ALOUD_OK" if ok else "READ_ALOUD_FAILED")
    exit(0 if ok else 1)
