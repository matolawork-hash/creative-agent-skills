# Tool Routing & Fallback Matrix

Load **only** when handing off specifications to generation, TTS, captioning, design, or rendering tools.
Note: `visual-flow` enforces strict quality-first routing; ALWAYS exhaust paid APIs and Google AI Plus/Pro browser automation (Gemini Web App / Google Flow) before falling back to local procedural graphics or basic TTS.

## 1. AI Image & Video Generation
- **Primary Visual Assets (Illustrations / Keyframes):** Paid Image APIs (`Nano Banana Pro / Imagen`) -> **Browser Automation via Gemini Web App (`Nano Banana / gemini-2.5-flash-image`)** -> `MCP Canva` -> procedural canvas graphics (last resort only).
- **AI Video Clips (Expressive / Cinematic / Physics / Action):** Paid Video APIs (`Kling AI` -> `Hailuo` -> `Veo` -> `HappyWan`) -> **Browser Automation via Google Flow (`Veo / Flow`)** -> animated Nano Banana keyframes (`Remotion` / `Playwright` / `FFmpeg` Ken Burns & parallax).

## 2. Voice-Over (TTS)
- **All Genres (History / Education / Promo / Storytelling):** Paid/Free API (`Gemini TTS` -> `Chirp 3 HD`) -> **Browser Automation via `~/.antigravity/skills/visual-flow/helpers/gemini_read_aloud.py` (Google AI Plus profile `~/.cache/ms-playwright/google-ai-profile`)** -> `edge-tts` (`id-ID-ArdiNeural` or `id-ID-GadisNeural` with `rate=-8%`, **STRICTLY NO echo/reverb**).

## 3. Subtitles / Captions (NON-NEGOTIABLE)
- **Word-Level Karaoke & Sync:** `Groq Whisper API` -> local `whisper` / `mutagen`+`pydub` -> VTT/SRT timing parser. Word-highlighted karaoke subtitles MUST always be burned/rendered onto the final video.

## 4. Composition, Editing & Final Assembly
- **Programmable Motion Graphics:** `Remotion` -> `Playwright Canvas` -> `FFmpeg-AI` -> `FFmpeg`.
- **Final Cut / Sync / Audio-Subtitle Mux:** `FFmpeg` (mandatory final step with `loudnorm -14 LUFS` and clean BGM balance).
