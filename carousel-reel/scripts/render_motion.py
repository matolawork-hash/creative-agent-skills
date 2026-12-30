import argparse, asyncio, glob, os, shutil, subprocess, tempfile
from playwright.async_api import async_playwright

async def launch_smart_browser(p):
    for b in ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]:
        bp = shutil.which(b)
        if bp:
            return await p.chromium.launch(executable_path=bp, args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
    for ch in ["chrome", "msedge"]:
        try: return await p.chromium.launch(channel=ch)
        except Exception: continue
    return await p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"])

def attach_audio(v_in, v_out, audio_path, volume=0.25):
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", v_in], capture_output=True, text=True, check=True)
    dur = float(probe.stdout.strip())
    fade_st = max(0.0, dur - 1.2)
    subprocess.run(["ffmpeg", "-y", "-i", v_in, "-stream_loop", "-1", "-i", audio_path, "-filter_complex", f"[1:a]volume={volume},afade=t=out:st={fade_st:.2f}:d=1.2[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-shortest", v_out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

async def render_slide_mp4(page, html_path, out_mp4, fps=30):
    await page.goto("file://" + os.path.abspath(html_path), wait_until="networkidle")
    await page.wait_for_function("window.__GSAP_READY__ === true", timeout=15000)
    dims = await page.evaluate("() => ({ w: document.body.offsetWidth, h: document.body.offsetHeight })")
    await page.set_viewport_size({"width": dims["w"], "height": dims["h"]})
    mode = await page.evaluate("() => document.body.getAttribute('data-motion') || 'animated'")
    dur = await page.evaluate("() => window.__GET_SLIDE_DURATION__()")
    with tempfile.TemporaryDirectory() as tmp:
        if mode == "static":
            png = os.path.join(tmp, "still.png")
            await page.screenshot(path=png)
            subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", png, "-c:v", "libx264", "-t", f"{dur:.3f}", "-r", str(fps), "-pix_fmt", "yuv420p", out_mp4], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            frames = max(1, int(round(dur * fps)))
            for i in range(frames):
                await page.evaluate(f"void(window.__TL__.seek({i / fps:.4f}))")
                await page.screenshot(path=os.path.join(tmp, f"f_{i:05d}.png"))
            subprocess.run(["ffmpeg", "-y", "-framerate", str(fps), "-i", os.path.join(tmp, "f_%05d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", out_mp4], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return dur, mode

async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--audio", default="")
    ap.add_argument("--volume", type=float, default=0.25)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    htmls = sorted(glob.glob(os.path.join(args.html_dir, "slide-*.html")))
    if not htmls:
        print(f"[ERROR] No slide-*.html in {args.html_dir}")
        return
    clips = []
    async with async_playwright() as p:
        br = await launch_smart_browser(p)
        pg = await br.new_page()
        for hf in htmls:
            nm = os.path.splitext(os.path.basename(hf))[0]
            mp4 = os.path.join(args.out_dir, f"{nm}.mp4")
            dur, md = await render_slide_mp4(pg, hf, mp4, fps=args.fps)
            clips.append(mp4)
            print(f"[OK] {nm}.mp4 ({dur:.2f}s | mode={md})")
        await br.close()
    clist = os.path.join(args.out_dir, "concat.txt")
    with open(clist, "w", encoding="utf-8") as f:
        for c in clips: f.write(f"file '{os.path.abspath(c)}'\n")
    raw = os.path.join(args.out_dir, "full-raw.mp4")
    final = os.path.join(args.out_dir, "full-carousel-reel.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", clist, "-c", "copy", raw], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(clist)
    if args.audio and os.path.exists(args.audio):
        attach_audio(raw, final, args.audio, volume=args.volume)
        os.remove(raw)
        print(f"[DONE] Mixed-media reel + audio -> {final}")
    else:
        os.replace(raw, final)
        print(f"[DONE] Mixed-media reel -> {final}")

if __name__ == "__main__":
    asyncio.run(main())
