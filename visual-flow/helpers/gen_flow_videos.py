#!/usr/bin/env python3
"""Google Flow (Veo) image-to-video generation via browser automation.

visual-flow Tier 2 (SKILL.md §1/§8): Google AI Plus web subscription at
labs.google/flow with persistent profile ~/.cache/ms-playwright/google-ai-profile.
Feeds each Nano Banana keyframe into Google Flow so characters, environments,
fire, and skies genuinely move (compact camera tokens only, per
references/motion-and-storyboard.md — no styles/*.md loading).

Per segment:
  1. Create/open a project, set 9:16 if offered.
  2. Upload the Nano Banana keyframe as the initial frame.
  3. Type a compact motion prompt.
  4. Generate, wait for render, download the MP4 blob page-side.
  5. Save to clips/flow/{seg}.mp4.
Failed segments fall back automatically to layered parallax in
render_canvas.py (bg missing check) — no premature aborts.
"""
from __future__ import annotations

import base64
import json
import subprocess
import time
from pathlib import Path

from playwright.sync_api import sync_playwright, Locator

ROOT = Path(__file__).resolve().parents[1]
PROFILE = Path.home() / ".cache/ms-playwright/google-ai-profile"
IMG_DIR = ROOT / "assets" / "img"
OUT_DIR = ROOT / "clips" / "flow"
DBG = Path("/tmp/vfcheck/flow")
DBG.mkdir(parents=True, exist_ok=True)

download_holder: dict = {"path": None, "done": False}


def _capture_download(download):
    download_holder["path"] = download
    download_holder["done"] = True

MOTION_PROMPTS = {
    "slow_push_in": "very slow cinematic push-in, ambient particles drifting, fire glow flickering",
    "pan_right": "gentle smooth tracking pan to the right, people and nature alive, subtle wind",
    "pan_left": "gentle smooth tracking pan to the left, crowds moving softly, light rays shifting",
    "slow_pull_out": "slow majestic pull-back reveal, sky clouds drifting, warm light breathing",
    "zoom_drift": "subtle slow drift with slight parallax, embers floating, atmosphere alive",
}

GEN_TIMEOUT_S = 600  # Veo render can take minutes per clip


def log(*a):
    print(*a, flush=True)


def dump(page, label) -> None:
    """Screenshot + clickable inventory for offline UI iteration."""
    try:
        page.screenshot(path=str(DBG / f"{label}.png"), full_page=False)
    except Exception as e:
        log(f"  dump {label} err: {e}")
    try:
        info = page.evaluate("""() => {
            const els = Array.from(document.querySelectorAll(
                'button, [role=button], [role=menuitem], a[href], input[type=file], textarea'));
            const out = [];
            for (const e of els) {
                const r = e.getBoundingClientRect();
                if (r.width <= 0 || r.height <= 0) continue;
                out.push({
                    tag: e.tagName.toLowerCase(),
                    aria: (e.getAttribute('aria-label') || '').slice(0, 70),
                    text: (e.textContent || '').trim().replace(/\\s+/g, ' ').slice(0, 70),
                    x: Math.round(r.x), y: Math.round(r.y),
                });
            }
            return out.slice(0, 90);
        }""")
        with (DBG / f"{label}.txt").open("w") as f:
            for e in info:
                f.write(f"{e['tag']} | {e['aria']!r} | {e['text']!r} | {e['x']},{e['y']}\n")
    except Exception as e:
        log(f"  dumpinfo {label} err: {e}")


def find_and_click(page, candidates, timeout=4000):
    """Click the first element whose aria-label or text matches candidates."""
    for sel_text in candidates:
        try:
            loc = page.get_by_text(sel_text, exact=False)
            if loc.count() > 0:
                loc.first.click(timeout=timeout)
                page.wait_for_timeout(1200)
                return True
        except Exception:
            pass
        try:
            aria = f"[aria-label*='{sel_text}' i]"
            loc = page.locator(aria)
            if loc.count() > 0:
                loc.first.click(timeout=timeout)
                page.wait_for_timeout(1200)
                return True
        except Exception:
            pass
    return False

# __PART2__

def save_video_blob(page, out_path: Path) -> bool:
    """Fetch the last rendered video blob page-side and save it."""
    b64 = page.evaluate("""async () => {
        const vids = Array.from(document.querySelectorAll('video'))
            .filter(v => v.src && v.src.startsWith('blob:') && v.readyState >= 2);
        if (!vids.length) return null;
        const v = vids[vids.length - 1];
        const buf = await (await fetch(v.src)).arrayBuffer();
        const bytes = new Uint8Array(buf);
        let bin = '';
        const CH = 0x8000;
        for (let i = 0; i < bytes.length; i += CH) {
            bin += String.fromCharCode.apply(null, bytes.subarray(i, i + CH));
        }
        return {b64: btoa(bin), size: bytes.length};
    }""")
    if not b64 or not b64.get("b64"):
        return False
    data = base64.b64decode(b64["b64"])
    if len(data) < 100_000:
        return False
    out_path.write_bytes(data)
    log(f"  [saved] {out_path.name} ({len(data)//1024} KB)")
    return True


def dismiss_modals(page) -> None:
    """Dismiss onboarding / cookie / dialog overlays."""
    for label in ("Lewati", "Skip", "Nanti", "Later", "Got it", "Mengerti",
                  "Tutup", "Close", "Selesai", "Done"):
        try:
            btn = page.get_by_text(label, exact=False).first
            if btn.is_visible(timeout=800):
                btn.click(timeout=1500)
                page.wait_for_timeout(700)
        except Exception:
            pass


def create_project(page, name: str) -> bool:
    if not find_and_click(page, ("Proyek baru", "New project", "Buat proyek",
                                 "Create project", "New Project")):
        log("  [warn] no 'New project' button found")
        return False
    page.wait_for_timeout(2500)
    # optional naming dialog
    for sel in ("textarea", "input[type='text']"):
        try:
            box = page.locator(sel).first
            if box.is_visible(timeout=1500):
                box.click()
                box.fill(name)
                page.wait_for_timeout(400)
                break
        except Exception:
            pass
    # confirm (Buat/Create/Mulai/Start)
    find_and_click(page, ("Buat", "Create", "Mulai", "Start", "Simpan", "Save",
                          "Next", "Berikutnya"))
    page.wait_for_timeout(3000)
    return True


def generate_segment_clip(page, seg: dict, idx: int) -> bool:
    sid = seg["id"]
    out_path = OUT_DIR / f"{sid}.mp4"
    motion = seg.get("motion", "slow_push_in")
    prompt = (
        "Animate this illustration. Motion: "
        + MOTION_PROMPTS.get(motion, MOTION_PROMPTS["slow_push_in"])
        + ". Keep the painterly style, characters, lighting and composition "
        "exactly the same as the image. Cinematic, seamless, no text, "
        "no watermark, vertical 9:16."
    )
    img_path = IMG_DIR / f"{sid}.png"

    log(f"[gen ] {sid} ({motion})")

    # 0) return to Flow home for a fresh quick-action each segment
    page.goto("https://labs.google/flow/")
    page.wait_for_timeout(3500)
    find_and_click(page, ("Dismiss Meet the new image editor banner",
                          "Dismiss Layers and SVGs in Flow Tools banner"))
    page.wait_for_timeout(600)

    # 1) open the image-to-video quick action
    if not find_and_click(page, ("Animasikan Gambar", "Buat Video",
                                 "Turn your idea or image into a video clip")):
        log(f"  [FAIL] {sid}: quick action not found")
        dump(page, f"seg{idx}_a_no_action")
        return False
    page.wait_for_timeout(2000)
    dump(page, f"seg{idx}_a_dialog")

    # 2) upload the keyframe via the dialog's image picker
    uploaded = False
    labels = ("Tambahkan gambar Anda", "Add your image", "Tambahkan referensi",
              "Add reference", "add image", "Unggah", "Upload")
    # first attempt: click and catch a native file chooser
    try:
        with page.expect_file_chooser(timeout=8000) as fc:
            find_and_click(page, labels)
        fc.value.set_files(str(img_path))
        page.wait_for_timeout(4000)
        uploaded = True
    except Exception:
        pass
    # second attempt: DOM file input revealed by the dialog
    if not uploaded:
        page.wait_for_timeout(1200)
        try:
            fin = page.locator("input[type='file']").first
            if fin.count() > 0:
                fin.set_input_files(str(img_path))
                page.wait_for_timeout(4000)
                uploaded = True
        except Exception as e:
            log(f"  [warn] upload via input failed: {e}")
    if not uploaded:
        log(f"  [FAIL] {sid}: could not upload keyframe")
        dump(page, f"seg{idx}_b_no_upload")
        return False
    dump(page, f"seg{idx}_b_uploaded")

    # 3) type the motion prompt
    typed = False
    for sel in ("textarea", "div[contenteditable='true']"):
        try:
            box = page.locator(sel).first
            if box.is_visible(timeout=2500):
                box.click()
                box.fill("")
                page.keyboard.type(prompt, delay=6)
                page.wait_for_timeout(400)
                typed = True
                break
        except Exception:
            pass
    if not typed:
        log(f"  [FAIL] {sid}: no prompt box in dialog")
        dump(page, f"seg{idx}_c_no_promptbox")
        return False
    dump(page, f"seg{idx}_c_prompt")

    # 4) submit -> enters editor and starts generation
    find_and_click(page, ("Mulai pembuatan", "Start creating", "Buat", "Create",
                          "Generate"))
    page.wait_for_timeout(6000)
    dump(page, f"seg{idx}_d_generating")

    # 4b) approve the agent confirmation dialog (Agen Flow asks before spending credits)
    approved = False
    approve_deadline = time.time() + 45
    while time.time() < approve_deadline and not approved:
        approved = find_and_click(
            page,
            ("Selalu setujui di project", "Always approve in this project",
             "Setujui", "Approve", "Coba lagi", "Try again"),
            timeout=2500)
        page.wait_for_timeout(2000)
    log(f"  [approve] {'clicked' if approved else 'no dialog found'}")
    page.wait_for_timeout(3000)
    dump(page, f"seg{idx}_e_approved")

    log(f"  [wait] rendering {sid} (up to {GEN_TIMEOUT_S}s)...")

    # 5) wait for the rendered clip: completion marker = generated-video
    #    thumbnail ('Thumbnail video yang dihasilkan') appears in media grid
    page.on("download", _capture_download)
    download_holder["path"] = None
    download_holder["done"] = False

    def generation_done() -> bool:
        try:
            return page.evaluate("""() => {
                const btns = Array.from(document.querySelectorAll('button'));
                return btns.some(b => {
                    const t = (b.textContent || '').toLowerCase();
                    return t.includes('download') || t.includes('unduh') || t.includes('play_circle');
                });
            }""")
        except Exception:
            return False

    def is_video_file(p: Path) -> bool:
        try:
            r = subprocess.run(
                ["ffprobe", "-v", "quiet", "-show_entries",
                 "stream=codec_type:format=format_name", "-of", "json", str(p)],
                capture_output=True, text=True)
            info = json.loads(r.stdout)
            streams = [s.get("codec_type") for s in info.get("streams", [])]
            return "video" in streams and p.stat().st_size > 100_000
        except Exception:
            return False

    deadline = time.time() + GEN_TIMEOUT_S
    last_dump = 0
    while time.time() < deadline:
        # is generation done? Download buttons appear only after completion
        if generation_done():
            # generation finished -> support direct Download/Unduh OR 'Opsi lainnya' (more_vert) menu
            dwn_btns = page.locator("button:has-text('Download'), button:has-text('Unduh'), [role='menuitem']:has-text('Download'), [role='menuitem']:has-text('Unduh')")
            if dwn_btns.count() == 0:
                more_btns = page.locator("button:has-text('Opsi lainnya'), button:has-text('More options'), button:has-text('more_vert')")
                for mi in range(min(more_btns.count(), 4)):
                    try:
                        box = more_btns.nth(mi).bounding_box()
                        # Lewati tombol 'Opsi lainnya' di header atas (y < 80)
                        if box and box["y"] > 80:
                            more_btns.nth(mi).click(timeout=2000)
                            page.wait_for_timeout(800)
                            dwn_btns = page.locator("button:has-text('Download'), button:has-text('Unduh'), [role='menuitem']:has-text('Download'), [role='menuitem']:has-text('Unduh')")
                            if dwn_btns.count() > 0:
                                break
                    except Exception:
                        continue
            nb = min(dwn_btns.count(), 3)
            for bi in range(nb):
                download_holder["path"] = None
                download_holder["done"] = False
                try:
                    dwn_btns.nth(bi).click(timeout=3000)
                except Exception:
                    continue
                log(f"  [dl] download button #{bi} clicked")
                waited = 0
                while waited < 60 and not download_holder["done"]:
                    page.wait_for_timeout(2000); waited += 2
                if download_holder["done"]:
                    tmp = out_path.with_suffix(".dl")
                    try:
                        download_holder["path"].save_as(str(tmp))
                    except Exception as e:
                        log(f"  [warn] save_as error: {e}")
                        continue
                    if is_video_file(tmp):
                        tmp.replace(out_path)
                        log(f"  [saved] {out_path.name} ({out_path.stat().st_size//1024} KB)")
                        return True
                    log(f"  [warn] button #{bi} gave non-video file, trying next")
        if time.time() - last_dump > 90:
            last_dump = time.time()
            dump(page, f"seg{idx}_e_waiting")
            log(f"  [poll] {sid} still rendering...")
        page.wait_for_timeout(8000)

    dump(page, f"seg{idx}_f_timeout")
    log(f"  [FAIL] {sid}: generation timeout")
    return False

def open_editor(page) -> bool:
    """From the Flow landing page, enter the video editor."""
    dismissed = find_and_click(page, ("Dismiss Meet the new image editor banner",
                                      "Dismiss Layers and SVGs in Flow Tools banner",
                                      "Skip to main content", "Skip"))
    if dismissed:
        page.wait_for_timeout(800)
    # primary entry: turn image/idea into video
    if find_and_click(page, ("Buat Video", "Turn your idea or image into a video clip",
                             "Create video")):
        page.wait_for_timeout(4000)
        return True
    return False


def main() -> None:
    story = json.loads((ROOT / "script" / "story.json").read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    todo = [s for s in story["segments"]
            if not (OUT_DIR / f"{s['id']}.mp4").exists()]
    if not todo:
        log("FLOW_DONE (all clips exist)")
        return

    subprocess.run(["pkill", "-f", "user-data-dir=" + str(PROFILE)],
                   capture_output=True)
    time.sleep(2)
    chrome = subprocess.Popen(
        ["google-chrome", f"--user-data-dir={PROFILE}",
         "--remote-debugging-port=9222", "--no-first-run",
         "--no-default-browser-check", "https://labs.google/flow/"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(14)

    ok_count = 0
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            ctx = browser.contexts[0]
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.wait_for_timeout(8000)
            dismiss_modals(page)
            dump(page, "00_landing")

            if open_editor(page):
                dump(page, "01_editor")
            else:
                dump(page, "01_no_editor")
                log("[warn] could not enter editor; trying project route")
                if not create_project(page, "Sejarah Tahun Baru Masehi"):
                    dump(page, "01_no_project")
                    log("[warn] could not create project; trying in-place anyway")

            page.wait_for_timeout(4000)
            dump(page, "02_editor_ready")

            for idx, seg in enumerate(todo):
                try:
                    if generate_segment_clip(page, seg, idx):
                        ok_count += 1
                except Exception as e:
                    log(f"  [FAIL] {seg['id']}: {e}")
                    dump(page, f"seg{idx}_05_exception")
    finally:
        chrome.terminate()

    log(f"FLOW_DONE generated={ok_count}/{len(todo)}")


if __name__ == "__main__":
    main()


