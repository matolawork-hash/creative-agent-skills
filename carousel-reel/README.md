# carousel-reel

A universal, cross-agent AI skill for producing high-retention social media **static carousels (PNG)** and **GSAP motion reels (MP4)** tailored for **Instagram**, **TikTok**, and **Facebook**—complete with niche locking, multi-layer hook scoring, custom background support, audio mixing, and automated UI safe-zone QA.

Compatible with **Google Antigravity**, **Claude Code**, **Cursor**, **Gemini CLI**, and **OpenAI Codex**.

---

## Features

- **Single Source of Truth (HTML/CSS + GSAP):** One unified template renders both static PNG slides and 30/60fps MP4 motion videos without layout drift.
- **Zero-Blank Deterministic GSAP Rendering:** Uses fixed-duration `gsap.timeline({ paused: true })` with frame-by-frame seeking (`tl.seek(t)`) and `document.fonts.ready` guards—eliminating blank frames caused by `ScrollTrigger`.
- **Platform-Aware UI Safe-Zones:** Built-in margin guardrails for Instagram (`4:5` & `3:4`), TikTok (`9:16` with `660px` bottom and `120px` right UI clearance), and Facebook (`1:1`).
- **Custom Backgrounds & Audio Mixer:** Supports custom product/editorial background photos with subtle *Ken Burns* zoom motion and automatic FFmpeg background music looping + smooth fade-out.
- **Automated Visual QA:** Detects DOM text overflow, generates a full `contact-sheet.png`, and simulates `1:1` / `3:4` profile grid crops (`grid-preview.png`).

---

## Installation

### 1. Install the Skill into Your AI Agent
Clone this repository or copy the `carousel-reel/` directory into your agent's skills folder:

```bash
# Example for Claude Code / Universal Agent Skills directory
git clone https://github.com/YOUR_USERNAME/carousel-reel.git
cp -r carousel-reel ~/.claude/skills/carousel-reel
```
*(For **Google Antigravity** or **Cursor**, place the `carousel-reel/` folder inside your workspace or global skills directory).*

### 2. Install Local Dependencies (WSL2 Ubuntu / Linux Standard)
`carousel-reel` prioritizes **WSL2 Ubuntu / Linux** conventions (`python3` and system Chromium/Chrome) before falling back to macOS/Windows alternatives:

```bash
# 1. Install Python packages
pip3 install -r requirements.txt

# 2. Install system Chromium & FFmpeg (Ubuntu / Debian / WSL2)
sudo apt update && sudo apt install -y chromium-browser ffmpeg

# 3. Verify setup
python3 scripts/check_setup.py
```

*(Note: If `chromium-browser` is not used, the renderer automatically falls back to Google Chrome, Microsoft Edge, or `playwright install chromium`).*

---

## Usage Example

Ask your AI Agent to invoke the `carousel-reel` skill:

> *"Use the `carousel-reel` skill to create a 6-slide carousel about **[Your Topic or Product]**. Render static PNGs for **Instagram (4:5)** and a 30fps motion MP4 reel for **TikTok (9:16)** using `assets/bg.jpg` as background and `assets/music.mp3` as background audio."*

---

## Repository Structure

```text
carousel-reel/
├── SKILL.md                     # Core 5-phase cross-agent workflow
├── README.md                    # Documentation & setup guide
├── requirements.txt             # Python dependencies (playwright, pillow)
├── LICENSE                      # MIT License
├── references/
│   ├── 01-brand-niche.md        # Niche locking & anti-AI-cliché rules
│   ├── 02-hook-copy-guide.md    # Hook formulas, Slide 2 re-hook, & copy rules
│   └── 03-platform-zones.md     # Canvas sizes & UI safe-zone specs
├── templates/
│   ├── base-slide.html          # Unified layered HTML slide template
│   ├── themes.css               # Dark, Light, Editorial themes & safe-zones
│   └── motion-timeline.js       # Deterministic GSAP timeline + Ken Burns
└── scripts/
    ├── check_setup.py           # Environment checker (Linux/WSL2 first)
    ├── lint_copy.py             # Word count, 125-char caption, & AI cliché linter
    ├── render_static.py         # Static PNG renderer + DOM overflow check
    ├── render_motion.py         # GSAP MP4 renderer + FFmpeg audio mixer
    └── qa_preview.py            # Contact sheet & profile grid crop simulator
```

## License

MIT License — see [LICENSE](LICENSE) for details.
