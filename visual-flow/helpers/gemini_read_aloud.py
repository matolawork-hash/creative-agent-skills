#!/usr/bin/env python3
"""
Gemini Web App "Read Aloud" / "Dengarkan" Audio Extractor (Google AI Plus Session).
visual-flow Tier 2: browser automation via profile ~/.cache/ms-playwright/google-ai-profile.

Flow (verified against live gemini.google.com/app):
  1. Open chat, send echo prompt. Assistant echoes text verbatim.
  2. Open the response's "Tampilkan lebih banyak opsi" menu.
  3. Click "Dengarkan" -> Google opens an s3web streaming channel
     (speechs3proto2-pa.clients6.google.com/.../streaming/channel) with TTS audio.
  4. Capture chunks page-side via ReadableStream, base64-export, ffmpeg -> mp3.
Fallback: callers must fall back to edge-tts when this returns False.
"""
from __future__ import annotations

import argparse
import base64
import os
import re
import subprocess
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

PROFILE = os.path.expanduser("~/.cache/ms-playwright/google-ai-profile")
CHROME_DEBUG_PORT = 9222


def launch_and_connect():
    subprocess.run(["pkill", "-f", "user-data-dir=" + PROFILE], capture_output=True)
    time.sleep(2)
    chrome = subprocess.Popen(
        ["google-chrome",
         f"--user-data-dir={PROFILE}",
         f"--remote-debugging-port={CHROME_DEBUG_PORT}",
         "--no-first-run", "--no-default-browser-check",
         "https://gemini.google.com/app"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return chrome


HOOK_JS = r"""
(() => {
  window.__ttsDecoded = [];   // decoded AudioBuffers (WebAudio path)
  window.__ttsRawDecode = [];  // raw encoded chunks passed to decodeAudioData
  window.__ttsAppended = [];  // SourceBuffer.appendBuffer chunks (MSE path)
  const AC = window.AudioContext || window.webkitAudioContext;
  if (AC) {
    const origDecode = AC.prototype.decodeAudioData;
    AC.prototype.decodeAudioData = function(buffer) {
      try {
        if (buffer instanceof ArrayBuffer) {
          window.__ttsRawDecode.push(new Uint8Array(buffer.slice(0)));
        } else if (buffer && buffer.buffer) {
          window.__ttsRawDecode.push(new Uint8Array(
            buffer.buffer.slice(buffer.byteOffset, buffer.byteOffset + buffer.byteLength)));
        }
      } catch (e) {}
      const args = Array.from(arguments);
      return new Promise((resolve, reject) => {
        const p = origDecode.apply(this, args);
        p.then(ab => {
          try { window.__ttsDecoded.push(ab); } catch (e) {}
          resolve(ab);
        }, err => reject(err));
      });
    };
  }
  if (window.SourceBuffer) {
    const origAppend = SourceBuffer.prototype.appendBuffer;
    SourceBuffer.prototype.appendBuffer = function(data) {
      try {
        window.__ttsAppended.push(new Uint8Array(data.slice ? data.slice(0) : data));
      } catch (e) {}
      return origAppend.apply(this, arguments);
    };
  }
})();
"""


def collect_audio(page, max_wait_s: float = 40.0) -> bytes:
    """Wait while TTS audio plays, then export best-available capture as bytes.

    Preference: decoded PCM (WAV) > raw decodeAudioData chunks (MP3 stream) >
    SourceBuffer appended chunks. Returns raw file bytes to be written and
    converted by ffmpeg.
    """
    import base64 as b64mod

    def counts():
        try:
            return page.evaluate(
                "() => [window.__ttsDecoded.length, window.__ttsRawDecode.length,"
                " window.__ttsAppended.length]")
        except Exception:
            return [0, 0, 0]

    # let playback stream in; stop when all three counters stall
    deadline = time.time() + max_wait_s
    prev, stall = (-1, -1, -1), 0
    while time.time() < deadline:
        c = tuple(counts())
        if c != prev:
            prev, stall = c, 0
        else:
            stall += 1
        total = sum(c)
        if total > 0 and stall >= 14:
            break
        page.wait_for_timeout(1000)

    # 1) decoded PCM -> WAV (dedupe: pages often decode the same audio twice)
    wav = page.evaluate("""() => {
        const raw = window.__ttsDecoded || [];
        if (!raw.length) return null;
        const fp = (b) => b.length + ':' + Array.from(b.getChannelData(0).slice(0, 64))
            .map(x => Math.round(x * 1000)).join(',');
        const seen = new Set();
        const bufs = [];
        for (const b of raw) {
            const k = fp(b);
            if (!seen.has(k)) { seen.add(k); bufs.push(b); }
        }
        const rate = bufs[0].sampleRate;
        let total = 0;
        for (const b of bufs) total += b.length;
        const out = new Float32Array(total);
        let off = 0;
        for (const b of bufs) {
            const d = b.getChannelData(0);
            out.set(d, off);
            off += d.length;
        }
        const pcm = new Int16Array(out.length);
        for (let i = 0; i < out.length; i++) {
            const s = Math.max(-1, Math.min(1, out[i]));
            pcm[i] = s < 0 ? s * 0x8000 : s * 0x7FFF;
        }
        const buf = new ArrayBuffer(44 + pcm.length * 2);
        const v = new DataView(buf);
        const ws = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
        ws(0, 'RIFF'); v.setUint32(4, 36 + pcm.length * 2, true); ws(8, 'WAVE');
        ws(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true);
        v.setUint16(22, 1, true); v.setUint32(24, rate, true);
        v.setUint32(28, rate * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true);
        ws(36, 'data'); v.setUint32(40, pcm.length * 2, true);
        new Int16Array(buf, 44).set(pcm);
        const bytes = new Uint8Array(buf);
        let bin = '';
        const CH = 0x8000;
        for (let i = 0; i < bytes.length; i += CH) {
            bin += String.fromCharCode.apply(null, bytes.subarray(i, i + CH));
        }
        return {kind: 'wav', b64: btoa(bin), n: bufs.length, rate};
    }""")
    if wav and wav.get("b64"):
        return b64mod.b64decode(wav["b64"])

    # 2) raw decodeAudioData chunks concatenated
    raw = page.evaluate("""() => {
        const chunks = window.__ttsRawDecode || [];
        if (!chunks.length) return null;
        let total = 0;
        for (const c of chunks) total += c.length;
        const out = new Uint8Array(total);
        let off = 0;
        for (const c of chunks) { out.set(c, off); off += c.length; }
        let bin = '';
        const CH = 0x8000;
        for (let i = 0; i < out.length; i += CH) {
            bin += String.fromCharCode.apply(null, out.subarray(i, i + CH));
        }
        return {kind: 'rawdecode', b64: btoa(bin), n: chunks.length};
    }""")
    if raw and raw.get("b64"):
        return b64mod.b64decode(raw["b64"])

    # 3) MSE appended chunks
    mse = page.evaluate("""() => {
        const chunks = window.__ttsAppended || [];
        if (!chunks.length) return null;
        let total = 0;
        for (const c of chunks) total += c.length;
        const out = new Uint8Array(total);
        let off = 0;
        for (const c of chunks) { out.set(c, off); off += c.length; }
        let bin = '';
        const CH = 0x8000;
        for (let i = 0; i < out.length; i += CH) {
            bin += String.fromCharCode.apply(null, out.subarray(i, i + CH));
        }
        return {kind: 'mse', b64: btoa(bin), n: chunks.length};
    }""")
    if mse and mse.get("b64"):
        return b64mod.b64decode(mse["b64"])
    return b""


def extract_audio_from_bytes(raw: bytes) -> bytes:
    """From the channel stream, extract SSE 'data:' base64 audio frames."""
    if not raw or len(raw) < 1000:
        return b""
    txt = raw.decode("utf-8", errors="ignore")
    found = b""
    for m in re.finditer(r"data:\s*([A-Za-z0-9+/=]{40,})", txt):
        try:
            found += base64.b64decode(m.group(1), validate=False)
        except Exception:
            pass
    if not found:
        found = raw
    return found if len(found) >= 1000 else b""


def open_new_chat(page) -> bool:
    for label in ("Percakapan baru", "New chat"):
        try:
            page.get_by_text(label, exact=False).first.click(timeout=4000)
            page.wait_for_timeout(1500)
            return True
        except Exception:
            pass
    return False


def send_prompt(page, text: str) -> bool:
    editor = page.locator("div[contenteditable='true']").first
    editor.click(timeout=10000)
    page.wait_for_timeout(500)
    page.keyboard.type(text, delay=15)
    page.wait_for_timeout(300)
    page.keyboard.press("Enter")
    return True


def wait_for_response(page, echoed_text: str, timeout_s: float = 30.0) -> bool:
    marker = echoed_text.split(".")[0][:40]
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            found = page.evaluate(
                """(m) => !!Array.from(document.querySelectorAll('p, span'))
                  .some(n => n.textContent && n.textContent.includes(m))""",
                marker,
            )
        except Exception:
            found = False
        if found:
            page.wait_for_timeout(1500)
            return True
        page.wait_for_timeout(1000)
    return False


def click_listen(page) -> bool:
    """Open the response's 'More options' menu and click Dengarkan/Listen."""
    opened = page.evaluate("""() => {
        const buttons = Array.from(document.querySelectorAll('button'));
        const cands = buttons.filter(b => {
            const al = (b.getAttribute('aria-label') || '').toLowerCase();
            const t = (b.textContent || '').toLowerCase();
            return al.includes('lainnya') || al.includes('more') ||
                   al.includes('opsi') || t.includes('opsi lainnya');
        });
        for (const b of cands.reverse()) {
            const r = b.getBoundingClientRect();
            if (r.width > 0 && r.height > 0 && r.x > 0 && r.y > 0) {
                b.click();
                return true;
            }
        }
        return false;
    }""")
    if not opened:
        return False
    page.wait_for_timeout(1200)
    clicked = page.evaluate("""() => {
        const all = Array.from(document.querySelectorAll('button, [role="menuitem"], div[role="menuitem"]'));
        const cands = all.filter(b => {
            const t = (b.textContent || '').toLowerCase();
            const al = (b.getAttribute('aria-label') || '').toLowerCase();
            return t.includes('dengarkan') || al.includes('dengarkan') || \
                   t.includes('listen') || al.includes('listen');
        });
        for (const b of cands) {
            const r = b.getBoundingClientRect();
            if (r.width > 0 && r.height > 0 && r.x > 0 && r.y > 0) {
                b.click();
                return true;
            }
        }
        return false;
    }""")
    return bool(clicked)

def synthesize(text: str, out_path: Path) -> bool:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    chrome = launch_and_connect()
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp(f"http://localhost:{CHROME_DEBUG_PORT}")
            ctx = browser.contexts[0]
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            # Inject the audio-capture hook BEFORE the app loads
            page.add_init_script(HOOK_JS)
            page.goto("https://gemini.google.com/app", wait_until="domcontentloaded")
            page.wait_for_timeout(8000)

            open_new_chat(page)
            prompt = (
                "Tuliskan ulang kalimat berikut secara persis tanpa tambahan kata pembuka "
                "atau penutup apa pun:\n\n" + text
            )
            send_prompt(page, prompt)
            if not wait_for_response(page, text[:40]):
                return False
            if not click_listen(page):
                return False
            raw = collect_audio(page)
            if not raw:
                return False
            raw_file = out_path.with_suffix(".raw_audio")
            raw_file.write_bytes(raw)
            subprocess.run(
                ["ffmpeg", "-y", "-i", str(raw_file), "-ar", "44100", "-ac", "1",
                 "-b:a", "192k", str(out_path)],
                capture_output=True,
            )
            raw_file.unlink(missing_ok=True)
            return out_path.exists() and out_path.stat().st_size > 2000
    finally:
        chrome.terminate()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    ok = synthesize(args.text, Path(args.out))
    print("READ_ALOUD_OK" if ok else "READ_ALOUD_FAILED")
    raise SystemExit(0 if ok else 1)
