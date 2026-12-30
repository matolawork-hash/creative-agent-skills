#!/usr/bin/env python3
"""Transcribe audio/video with Groq Whisper (word-level timestamps, zero ElevenLabs)."""
import argparse, json, os, subprocess, sys, tempfile
from pathlib import Path
from urllib.request import Request, urlopen

def load_groq_key():
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if key:
        return key
    for p in [Path(".env"), Path.home() / "projects/visual-flow-studio/.env"]:
        if p.exists():
            for line in p.read_text(encoding="utf-8").splitlines():
                if line.startswith("GROQ_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("GROQ_API_KEY not found in environment or .env")

def main():
    ap = argparse.ArgumentParser(description="Transcribe audio/video with Groq Whisper")
    ap.add_argument("input", help="Path to audio or video file")
    ap.add_argument("-o", "--output", required=True, help="Output JSON path")
    ap.add_argument("--language", default="id", help="Language code (default: id)")
    args = ap.parse_args()

    api_key = load_groq_key()
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        tmp_mp3 = tmp.name
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-i", args.input, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", tmp_mp3],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        boundary = "----GroqWhisperBoundary7MA4YWxkTrZu0gW"
        mp3_bytes = Path(tmp_mp3).read_bytes()
        body = (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"model\"\r\n\r\nwhisper-large-v3-turbo\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"response_format\"\r\n\r\nverbose_json\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"timestamp_granularities[]\"\r\n\r\nword\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"language\"\r\n\r\n{args.language}\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"audio.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n"
        ).encode("utf-8") + mp3_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

        req = Request(
            "https://groq.com",
            data=body,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": f"multipart/form-data; boundary={boundary}",
                "User-Agent": "visual-flow/1.2"
            }
        )
        with urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        words = [
            {"text": w["word"].strip(), "start": w["start"], "end": w["end"], "type": "word"}
            for w in data.get("words", [])
        ]
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(
            json.dumps({"text": data.get("text", ""), "words": words}, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        print(f"Transcribed {len(words)} words -> {args.output}")
    finally:
        if os.path.exists(tmp_mp3):
            os.remove(tmp_mp3)

if __name__ == "__main__":
    main()
