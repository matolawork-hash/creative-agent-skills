# Creative Agent Skills

Production-ready, cross-platform AI agent skills built with **Linux as the standard environment** and full compatibility across **macOS, Windows (WSL2 / PowerShell)**, and major AI coding agents (**Antigravity, Cline, Claude Code, OpenAI Codex, Hermes, OpenClaw**).

## Included Skills

| Skill | Description |
| :--- | :--- |
| **`website-delight`** | Build high-craft, responsive web applications and landing pages with verified visual quality and clean deployment structure. |
| **`visual-flow`** | End-to-end AI video generation (2D SVG, 2.5D parallax, 3D/4D) with automated transcription, jump-cut assembly, color grading, and mobile-legible colored box subtitles (9:16 & 16:9). |
| **`carousel-reel`** | Generate high-contrast Instagram/TikTok static carousels (4:5) and vertical motion reels (9:16) with enforced mobile typography floors and zero overflow. |

## Quick Install (Linux & macOS Standard)

### Install All Skills
```bash
git clone https://github.com/matolawork-hash/creative-agent-skills.git
cd creative-agent-skills
./install.sh
```

### Install a Single Skill Only
```bash
# Option 1: Via install.sh argument
./install.sh carousel-reel

# Option 2: Via npx skills CLI
npx skills add matolawork-hash/creative-agent-skills --skill carousel-reel
```

### Windows (PowerShell)
Copy the desired skill folders (`website-delight`, `visual-flow`, `carousel-reel`) into `%USERPROFILE%\.claude\skills\` or `%USERPROFILE%\.antigravity\skills\`.

## Prerequisites
- **Linux / macOS / WSL2:** Python 3.10+, FFmpeg (`sudo apt install -y ffmpeg` on Ubuntu/Debian), and Node.js 18+.
- Install Python dependencies:
  ```bash
  pip install -r visual-flow/requirements.txt -r carousel-reel/requirements.txt
  ```

## License
MIT
