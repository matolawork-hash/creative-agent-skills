# @visual-flow

Cross-platform AI video production skill supporting 2D (SVG), 2.5D (parallax), and 3D/4D workflows, automated transcription, jump-cut assembly, color grading, and mobile-legible colored box subtitles (9:16 & 16:9).

## Platform & Agent Compatibility
- **Standard Environment:** Linux (Ubuntu / Debian / WSL2) with Python 3.10+ and FFmpeg
- **Also Supported:** macOS (Homebrew) & Windows (FFmpeg in PATH / WSL2)
- **Compatible Agents:** Antigravity, Cline, Claude Code, OpenAI Codex, Hermes, OpenClaw, and any agent supporting the open `SKILL.md` standard.

## Prerequisites (Linux Standard)
```bash
sudo apt update && sudo apt install -y ffmpeg python3-pip
pip install -r requirements.txt
```

## Installation
Copy this folder into your agent's skills directory:
```bash
mkdir -p ~/.claude/skills && cp -r visual-flow ~/.claude/skills/
```

## License
MIT
