---
name: visual-flow
description: Unified visual & video production skill with Quality-First Waterfall Routing (Paid APIs like Kling/Hailuo/WaveSpeed/fal.ai -> Google AI Plus web subscription -> Programmatic 12 animation styles & FFmpeg), preserving compact camera tokens and zero-conflict style loading.
---

# Visual Flow — Quality-First Media, Storyboard & Motion Engine

Use this skill for all image generation, UGC video clips, ads, YouTube long-form/Shorts, and programmatic explainer/motion graphics.

## 1. Quality-First Waterfall Routing (Best Available -> Zero-Cost Fallback)
Always attempt the highest-quality active engine for the task first, and automatically cascade down when API keys are absent or paid credits/quotas are exhausted (`402` / `insufficient balance` / `quota exceeded`):

1. **Tier 1 — Paid High-Precision APIs (When Keys & Balance Exist in `.env`):**
   - **Video (Kling AI / Hailuo MiniMax / Veo API):** Check `WAVESPEED_API_KEY`, `FAL_KEY`, `KLING_API_KEY`, or `GEMINI_API_KEY` in environment/workspace `.env`. Use **Kling** or **Hailuo** for realistic human motion, product ads, and complex physics.
   - **Images (FLUX Pro / Nano Banana API):** Use configured paid image APIs for crisp commercial product renders.
   - **Auto-Fallback Trigger:** On any billing, balance, or rate-limit error, log a brief notice and immediately fall back to **Tier 2** without halting the task.

2. **Tier 2 — Google AI Plus Web Subscription (`Rp 0` Extra API Cost):**
   - **Video / UGC (Veo 3.1 / Gemini Omni Flash):** Automate `https://labs.google` (`9:16` for Shorts/Reels/UGC, `16:9` for YouTube/Web) via Playwright persistent profile (`channel="chrome"`, `--user-data-dir="$HOME/.cache/ms-playwright/google-ai-profile"`).
   - **Images (Nano Banana):** Automate `https://google.com` using the same persistent profile.

   - **Hardware Guardrail:** NEVER install or run heavy local local PyTorch AI video/image inference on the user's CPU-only i3-1215U laptop.

4. **Tier 4 — Programmatic Animation Styles & Stock Fallback (Always Available):**
   - Render educational explainers, maps, and motion graphics deterministically via code (**Remotion**, **HTML5 Canvas**, **Three.js**, or **SVG + FFmpeg**), or source royalty-free clips/photos (Pexels/Mixkit/Unsplash) processed via **FFmpeg**.

## 2. Token-Saving Style & Camera Conflict Rules (CRITICAL)
- **Compact Camera Lock (`visual-kit` Default):** For all AI video generation (Kling, Hailuo, Veo/Flow) and standard UGC/ad storyboards, strictly use the compact `camera_angle` and `camera_motion` presets from `references/motion-and-storyboard.md` and `references/long-form-and-styles.md`. **DO NOT** read `styles/*.md` for general AI video or UGC tasks.
- **Single-File Style Loading (`styles/*.md`):** Load **AT MOST ONE** file from `styles/` and **ONLY** when the user explicitly requests a programmatic explainer/animation style:
  - `styles/vox-style-explainer.md` | `styles/cgp-grey-style.md` | `styles/zelva-parallax-story.md`
  - `styles/3d-map-explainer.md` | `styles/fern-3d-documentary.md` | `styles/engineered-within-3d.md`
  - `styles/paint-explainer.md` | `styles/minutephysics-explainer.md` | `styles/all-answers-science.md`
  - `styles/rick-clips-3d-explainer.md` | `styles/zackd-films-explainer.md` | `styles/roblox-style-3d.md`
- **Multi-Scene & Audio Sync:** Load `references/motion-and-storyboard.md`, `references/long-form-and-styles.md`, and `references/tool-routing-fallback.md` whenever building multi-scene scripts, long-form videos, or mixing TTS voiceovers, Whisper SRT subtitles, and Pydub/FFmpeg audio tracks.

## 3. Quality & Post-Processing Guardrails
- **Image Prompts:** Specify camera lens (`35mm`/`50mm`), natural/studio lighting, authentic textures, and **strictly zero baked-in text/watermarks**.
- **Video Delivery (`FFmpeg`):** Normalize social/UGC clips to `1080x1920` (`9:16`) or `1920x1080` (`16:9`), `30fps`, `H.264` (`-crf 20 -pix_fmt yuv420p`). Compress web hero video loops to `< 600KB` (`-crf 23 -movflags +faststart`) and web images to `.webp` (`< 180KB`).

## Mode Opsional: Rekaman Suara Sendiri & Smart Cut/Grade
Jangan ubah alur standar di atas kecuali pengguna meminta rekaman suara sendiri, pemotongan otomatis, atau color grading video realistis. Panduan lengkap tersedia di `references/smart-cut-and-grade.md` dan skrip di `helpers/`:
- **Rekaman Suara Sendiri (Custom Voiceover):** Jika pengguna memberikan rekaman suara/video sendiri, lewati langkah TTS dan transkripsikan langsung via `python3 <visual-flow-skill-dir>/helpers/transcribe.py` (memakai `GROQ_API_KEY`, tanpa ElevenLabs).
- **Auto-Jumpcut & Anti-Pop Fade (30 ms):** Gunakan `helpers/render.py` untuk memangkas jeda hening, gumaman (*umm, uh, salah mulai*), dan ekor akhir kosong dengan transisi audio fade `30 ms` di FFmpeg.
- **Auto Color Grading:** Gunakan `helpers/grade.py` untuk menerapkan preset warna FFmpeg pada klip video realistis/UGC.

## Prinsip Eksekusi Otomatis (Smart Defaults & User Override)
Secara **default**, pilih dan jalankan kombinasi paling optimal, ringan di CPU `i3-1215U`, dan hemat kuota — **kecuali jika prompt pengguna memerintahkan hal yang berbeda**:

1. **Pemilihan Visual 3D & Karakter Otomatis:**
   - **Karakter 2D (Doodle / Flat Vector):** Render langsung via SVG/HTML + CSS/Playwright (0 biaya API).
   - **Karakter 2.5D (Parallax):** Pisahkan layer karakter & latar (Nano Banana/SVG) lalu beri efek kedalaman kamera di HTML/Playwright.
   - **Karakter 3D / 4D:** Wajib buat *anchor image* di **Nano Banana** lebih dulu untuk mengunci tokoh, lalu animasikan via **Google Flow (Image-to-Video)**.
   - **Peta 3D Ringan / Edukasi Wilayah:** Gunakan gaya **3D Isometrik / Vox** bawaan agar render cepat.
   - **Dokumenter Vertikal 3D / Investigasi / Rekonstruksi Peristiwa (`references/dokumenter-3d/`):** Gunakan otomatis saat topik membahas kronologi kejadian, bencana, sejarah, atau simulasi fisika/partikel (`fx.js` & `words_to_script.py`). Baca `references/dokumenter-3d/SKILL.md` sebelum mengeksekusi mode ini.

2. **Pemilihan Gaya Subtitle Kotak Berwarna Otomatis:**
   - **Video Vertikal 9:16 (Reels / Shorts / TikTok / UGC / Dokumenter):** Gunakan **kotak berwarna membulat + sorotan per kata (*karaoke highlight*)** (maksimal 4–5 kata per baris) via **Groq Whisper API** (fallback otomatis: **mutagen/pydub**).
   - **Video Horizontal 16:9 (Edukasi / Tutorial / Presentasi):** Gunakan **kotak kalimat utuh statis (*clean phrase box*)**.

3. **Routing Suara, Generator Video, & Finishing Otomatis:**
   - **Suara (TTS):** Jika ada rekaman sendiri, langsung pakai `helpers/transcribe.py` (`GROQ_API_KEY`). Jika TTS: gunakan **Gemini TTS** (gaya emosional/UGC) atau **Chirp 3 HD** (narator edukasi/sejarah bila kredensial GCP aktif), dengan fallback otomatis ke **edge-tts** (gratis).
   - **Generator Video AI (jika MCP/API tersedia):** **Hailuo** (ekspresi wajah/close-up/UGC), **Kling AI** (fisika/gerakan cepat), **Wan / HappyWan** (klip panjang 15–45 dtk/lip-sync ekonomis), atau **Google Flow**.
   - **Audio & Finishing:** Terapkan `helpers/render.py` (*auto-jumpcut* jeda/gumaman + *audio fade* `30 ms` anti-pop), *loudnorm -14 LUFS*, dan `helpers/grade.py` (*color grading* FFmpeg untuk klip realistis/UGC).

4. **Penulisan Naskah, Niche, & Pemantik Hook Antar-Adegan:**
   - Saat menyusun naskah video dari nol (3 detik pembuka, pola masalah-solusi, dan transisi pemantik rasa ingin tahu antar-adegan), rujuk panduan penentuan niche dan formula hook di `<carousel-reel-skill-dir>/references/01-brand-niche.md` serta `02-hook-copy-guide.md` agar ritme narasi tajam dan tidak bertele-tele.


---

## Static Studio Product Export Mode (Optional Add-On — Non-Destructive)
This section applies **ONLY** when the user explicitly requests static studio product images (`.webp` / `.png`) instead of a video. All existing 2D/2.5D/3D video workflows remain unchanged:
- **Path A (Zero-Cost Retina Studio Render):** Build a single HTML/CSS studio scene (directional warm/dark key light, soft layered shadows, crisp typography `>= 24px`), capture via Playwright at `2x` scale, and convert/crop to uniform `.webp` using `<website-delight-skill-dir>/scripts/generate_studio.py` (skip audio TTS and FFmpeg video assembly).
- **Path B (Commercial Studio Photography):** When `GEMINI_API_KEY` is available for physical/3D products, generate via `gemini-2.5-flash-image` and uniform-crop to `.webp` using `<website-delight-skill-dir>/scripts/generate_studio.py`.

---

## Optional Module: Curiosity Script & Visual Flow (Non-Breaking, Full-Auto)
Berjalan otomatis pada tahap penyusunan naskah dan alur adegan untuk video/visual promosi. **Dilarang memodifikasi skrip rendering gambar, video, maupun pipeline normalisasi FFmpeg yang sudah ada.**
- **Eksekusi Satu Kali Jalan:** Langsung tentukan sudut pandang pertanyaan pembuka terkuat, susun naskah 3 babak (*Pertanyaan Penasaran -> Penjelasan Visual Konkret -> Produk Muncul di Akhir*), dan segera eksekusi pipeline visual hingga tuntas tanpa jeda konfirmasi.

## Post-Render QC Gate (Lightweight)
Before concluding any video task, verify via `timeline_view.py` and `ffprobe`:
1. Exact target resolution (`1920x1080` or `1080x1920`) and `30fps` CFR with non-zero audio stream.
2. Zero overlapping text/captions and full compliance with 9:16 safe-zones.
3. No unintended black frames at head/tail and clean audio sync at sentence boundaries.

## Engine Selection & Render Guardrails
1. **Explicit Prompt Override First:** If the user prompt explicitly specifies a tool or engine (e.g., "render visuals with Kling", "use Gemini TTS", "use Three.js"), strictly honor that exact engine first; only fall back if it fails or is unavailable, and report it clearly.
2. **Default Tiered Fallback (Best -> Free):** When no specific engine is mandated in the prompt, autonomously select and test the best available chain down to free fallbacks (visuals matched to film genre; VO via Gemini TTS -> edge-tts; captions via Groq Whisper -> VTT -> HTML).
3. **Single Active Subtitle Channel (No Double Captions):** Whichever subtitle tier is chosen, ensure **only one** caption renderer is active per render—never render HTML captions simultaneously on top of burned-in ASS/SRT subtitles.
4. **Header Bounds & Visual QC:** Keep top header text on `1080x1920` at `font-size >= 48px` with `max-width: 80%` centered (`overflow-wrap: break-word`), and visually inspect the `helpers/timeline_view.py` contact sheet before completing the task.
5. **Background Process & Render Monitoring (Anti-Loop Guardrail):** When running long background tasks (Playwright capture, FFmpeg encoding, or `yt-dlp` downloads), **NEVER** execute identical status-check commands (`tail`, `ps`, `ls`) consecutively without a substantial delay. Cline blocks after 5 identical calls. NEVER reuse the exact same `sleep` number twice (e.g. never repeat `sleep 240` consecutively). ALWAYS append a unique incremental comment or random offset to every check command (e.g. `sleep 121 # check-1`, `sleep 122 # check-2`, `sleep 123 # check-3`) so Cline never flags two commands as identical.

6. **Strict Quality-First Exhaustion Rule (CRITICAL — NO PREMATURE FALLBACKS):**
   - **Mandatory Execution Proof:** You are **STRICTLY FORBIDDEN** from assuming a higher-tier tool is unavailable without actually executing an attempt first. Never jump straight to plain geometric HTML5 Canvas/PIL shapes or raw `edge-tts`.
   - **Visual Pipeline Hierarchy:** Always attempt Paid Image/Video APIs (`Nano Banana Pro` / `Kling` / `Hailuo` / `Veo`) -> MUST attempt browser automation via logged-in Google AI Plus/Pro account (**Gemini Web App for Nano Banana** & **Google Flow for motion**) -> only fall back to procedural canvas graphics if both API and browser automation demonstrably fail after retry.
   - **Audio Pipeline Hierarchy:** Always attempt `Gemini TTS` / `Chirp 3 HD` -> MUST attempt **Gemini Web App Read Aloud** / expressive voice routes -> only fall back to `edge-tts` as a last resort (with `rate=-8%`, **ZERO echo/reverb**, and balanced BGM at `-14 LUFS`).
   - **Pre-Render Artifact Gate (NON-NEGOTIABLE):** Before running final FFmpeg assembly, verify via disk check that generated visual assets exist (`ls assets/img/`) and word-level subtitle timings exist. Skipping karaoke subtitles or chapter header synchronization is strictly prohibited across all tiers.

7. **Visual Framing, Motion & Audio Pacing Standards (QUALITY CALIBRATION):**
   - **Title Safe Margin:** Chapter headers at the top MUST fit strictly within a 920px safe width (minimum 80px padding on left/right) with automatic multi-line wrapping so text is NEVER clipped at screen edges.
   - **Visible Keyframe Motion:** When animating still images (Nano Banana) without AI video generation, apply clear, dynamic camera motion (minimum `1.18x–1.25x` zoom/pan range per clip, subtle ambient particles, and smooth cross-dissolves) so visuals never look static.
   - **Rhythmic TTS Pacing:** Structure TTS pauses naturally—use `~0.20s` for clause/comma breaths, `~0.35s` between sentences, and `~0.60s` at chapter transitions—and phonetically spell foreign/Latin terms for Indonesian TTS (`Julius Kaisar`, `Inter Grafisimas`, etc.) to avoid awkward pronunciation.

8. **Best-Available Interactive Animation Estafet (`Nano Banana -> Best Video Engine -> Layered Canvas/Remotion`):**
   - Never leave Nano Banana illustrations as static slides. Always chain every generated keyframe through a 3-stage interactive pipeline:
     1. **Base Art (`Nano Banana`):** Generate rich scene illustrations via Paid API or Gemini Web App.
     2. **Best-Available Video Motion (Paid or Free):** Feed the Nano Banana keyframes into the highest-quality video generation engine available—first checking active Paid Image-to-Video APIs (`Kling AI`, `Hailuo`, `Veo`), then exhausting free/included browser automation via **Google Flow** (using the user's Google AI Plus account)—so characters, environments, fire, and skies genuinely move.
     3. **Interactive Layer (`HTML5 Canvas / Remotion`):** Composite those moving video clips (or multi-layer 2.5D parallax + reactive particles only if all video engines fail) inside an interactive Canvas/Remotion scene with dynamic narrative graphics (animated numbers, jumping dates, orbiting diagrams), safe-margin chapter headers, and word-highlighted karaoke subtitles.

9. **AI Video Camera Framing & 2D Vector Routing:**
   - **Avoid Distant Static Crowds:** When generating keyframes for Image-to-Video engines (Google Flow / Kling / Hailuo), NEVER use distant wide crowd shots (where background people freeze). Always compose **Medium Shots focusing on 1–3 main subjects** in the foreground with shallow depth-of-field, paired with large movable environmental elements (blazing torches, bursting fireworks, waving banners, drifting smoke) and explicit camera movement tokens (`slow crane shot`, `tracking forward`).
   - **2D Vector Routing:** If the visual style is flat 2D vector art (like Kurzgesagt), bypass Image-to-Video AI and animate multi-layered foreground/midground/background elements directly in HTML5 Canvas / Remotion so motion stays crisp and distortion-free.

10. **Proven Production Formula (Clause-by-Clause Prosody, Clean WordBoundary Subtitles & Shorts Ceiling):**
    - **Clause-by-Clause `edge-tts` Synthesis (`id-ID-ArdiNeural`, `rate=-3%`):** NEVER synthesize an entire paragraph or script in one single TTS call (which causes flat, robotic intonation). Split the narration into short individual clauses (splitting at commas, periods, question marks, and dashes) and synthesize each clause separately so `id-ID-ArdiNeural` produces fresh, natural pitch contours on every phrase.
    - **Rhythmic Pause Padding & `30ms` Anti-Pop Fades:** Apply a `30ms` micro fade-in/fade-out to every synthesized clause clip, then stitch them with calibrated silence gaps (`0.20s` after commas/clauses, `0.35s` after periods/question marks, `0.60s` between chapters) and phonetic respellings for foreign terms (`Julius Kaisar`, `Inter Grafisimas`).
    - **Native `WordBoundary` Sync & Clean Wide Subtitles:** Always pass `--write-subtitles` to `edge-tts` per clause to capture exact native `.vtt` word timings, and render static 1–2 line phrase chunks (max 7 words) across a `960px` wide transparent container (`background: transparent`) with bold black text-outline (`text-shadow`), highlighting ONLY the active spoken word in a solid gold pill (`#F5C542` with `#140E02` text). Never wrap the sentence in a dark box or use sliding single-word windows.
    - **Strict YouTube Shorts Ceiling (`<= 178s`):** For vertical `9:16` Shorts projects, keep total runtime strictly at or below **`178.0 seconds` (`2:58`)** so YouTube automatically classifies it as a Short rather than a regular long-form video (`> 180s`).
    - **Adaptive Vocal Onset Snap:** After capturing native `edge-tts` `.vtt` cues, analyze the synthesized `.wav` amplitude envelope (`15ms` RMS window) for words longer than `0.28s` and snap `word.start` forward (up to `+0.11s`, clamped to neighbor bounds) to the actual first vocal energy burst (`38%` peak amplitude) so long/prefixed words align tightly with spoken rhythm without advancing short words.
    - **Strict 2-Line Zero-Orphan Phrase Chunking:** Merge standalone punctuation tokens (`—`, `–`, `-`) into the preceding word, clamp phrase chunks to **8–9 words max** so subtitles NEVER overflow into 3+ lines, and apply a 1-word punctuation lookahead (`!nextEndsPunct`) plus compound-number protection (`satu–sembilan`, `puluh`, `belas`, `ratus`, `ribu`, `awal`, `akhir`, `sebelum`, `sesudah`) so a single final word (e.g. `"Masehi,"`) is never stranded alone in the next cue.

---

## Strict Quality Guardrails (TTS, Subtitles & Visual Fallback)

### 1. Clause Segmentation for TTS (No Mid-Phrase Breaks)
- When splitting narration scripts into clauses for `edge-tts`, NEVER split in the middle of proper nouns, geographical names, titles, or compound noun phrases (e.g., keep "Amerika Tengah", "Sungai Nil", "Kaisar Yu", "penangkal petir" intact inside a single clause).
- Split clauses ONLY at natural punctuation boundaries (periods, commas, colons, em-dashes) or complete logical sub-clauses so there are no unnatural breathing pauses mid-phrase.

### 2. Sentence-Boundary Subtitle Chunking
- When grouping `WordBoundary` timestamps into subtitle cues (max 7–8 words), EVERY cue MUST terminate at sentence-ending punctuation (`.`, `!`, `?`).
- NEVER merge the trailing words of a finished sentence with the opening words of the next sentence in the same on-screen cue, even if the word count is below the maximum limit. A new sentence must only appear on screen at the exact timestamp its first word is spoken.

### 3. Atmospheric Brightness & Contrast in Local Visual Fallback
- When using the local procedural fallback (HTML5 Canvas / Remotion / PIL-NumPy), NEVER use pure black (`#000000` or luminance < 15%) as the primary sky or background color for night/storm scenes.
- Always render multi-layered atmospheric gradients (minimum 20%–35% luminance for storm/night skies, moonlight/lightning glow, rim-lighting on characters/structures, and distinct foreground/midground contrast) so silhouettes, architecture, and characters remain crisp and clearly visible throughout the entire video, not only during lightning flashes.

---

## Built-in Google Flow Automation Helper (`helpers/gen_flow_videos.py`)
- **Mandatory Priority Before Local 2.5D Fallback**: When paid API keys (Kling, Hailuo, fal.ai) are absent, DO NOT skip straight to local HTML5 Canvas / PIL procedural rendering. Instead, generate keyframe images via Gemini / Nano Banana (`GEMINI_API_KEY`) and animate them using the bundled Playwright helper at `helpers/gen_flow_videos.py` (which uses the pre-authenticated profile `~/.cache/ms-playwright/google-ai-profile` and already supports Indonesian UI `Opsi lainnya` -> `Unduh`).
- **Adapt to Target Project**: Copy `helpers/gen_flow_videos.py` into the active project's `tools/` directory and update its segment/timeline input paths to match the current project.
