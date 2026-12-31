---
name: carousel-reel
description: End-to-end social media carousel and vertical reel studio (static PNG/JPG and GSAP animated MP4) for Instagram, TikTok, and Facebook with niche locking, layered hooks, adaptive themes, mixed-media support, and automated UI safe-zone QA.
---

# Carousel-Reel Studio Workflow

Execute these phases strictly in order from **Phase 0 to Phase 5**. Always prefer `python3` on Linux/WSL2/macOS (falling back to `python` on Windows).

## Phase 0: Environment Verification (First Run Only)
Run `python3 scripts/check_setup.py` if dependencies have not been verified yet.

## Phase 1: Niche Lock & Adaptive Visual Direction
1. Read `references/01-brand-niche.md`.
2. Lock target audience, pain point, and tactical mechanism. Strip all banned AI cliches.
3. **Adaptive Theme & Typography:** Match color palette and font pairing to niche psychology:
   - **Tech / AI / Dev:** `theme-dark` (obsidian slate, monospace accents, geometric grid).
   - **Editorial / Strategy / Finance:** `theme-editorial` (warm cream, serif display + clean sans).
   - **Lifestyle / Wellness / Education:** `theme-warm` (sand/sage, rounded sans).
   - **Product Promo / High-Energy Offer:** `theme-promo` (high-contrast dark/amber, bold display).
   - **Minimalist / Universal:** `theme-light` (crisp white, subtle dot-grid).

## Phase 2: Layered Hook & Copy Architecture
1. Read `references/02-hook-copy-guide.md`.
2. Draft 4-10 slides (min 4 slides for TikTok):
   - **Slide 1 (Cover Hook):** Max 8-10 words using a proven hook mechanism.
   - **Slide 2 (Bridge / Re-Hook):** Must stand alone without relying on Slide 1.
   - **Slides 3 to N-1:** One idea per slide, max **30 words**, highlight 1 key phrase with `<mark>`.
   - **Final Slide (CTA):** Single clear action (`Save`, `Share`, or keyword comment).
   - **Caption:** First line strictly under **125 characters**.
3. Save draft to `project/plan.json` and validate with `python3 scripts/lint_copy.py project/plan.json`.

## Phase 3: Platform Canvas & UI Safe-Zone
1. Read `references/03-platform-zones.md`.
2. Apply canvas class on `<body id="slide-canvas">`: `format-ig-45` (`1080x1350`), `format-ig-34` (`1080x1440`), `format-tiktok-916` (`1080x1920`, bottom `680px` & right `140px` clear), or `format-fb-11` (`1080x1080`).

## Phase 4: Build Visuals & Render (Static, Motion, or Mixed-Media)
Build HTML slides from `templates/base-slide.html` + `templates/themes.css`:
- **Static Mode (`render_static.py`):** Renders crisp PNG slides and checks text overflow.
- **Motion & Mixed-Media Mode (`render_motion.py`):**
  - Supports **mixed-media reels** in one MP4: set `data-motion="animated"` on dynamic slides and `data-motion="static"` on still slides (renders from 1 frame for 3x faster speed).
  - **Comfortable Reading Duration:** Set `data-duration="auto"` so duration scales automatically with word count (`3.5s` to `8.5s` per slide) so viewers never need to pause.
  - **Multi-Directional Motion:** Use `data-anim` presets (`slide-down`, `slide-up`, `slide-right`, `slide-left`, `word-reveal`, `zoom-in`, `highlight-pop`, `ken-burns`). Never use `ScrollTrigger`.
  - **Optional Background Audio:** Only pass `--audio path/to/music.mp3` when explicitly requested by the user.

## Phase 5: Quality Assurance (QA)
Run `python3 scripts/qa_preview.py <static_output_dir>` to generate `contact-sheet.png` and `grid-preview.png`, ensuring zero red overflow boxes and safe cover framing.

---

## Global Typography Floor & Adaptive Copy Compression (MANDATORY)
To guarantee that every carousel slide and vertical motion reel is effortless to read on mobile screens without tiny or cramped text:

### 1. Static Carousel (4:5 — 1080×1350 px) Minimum Font Scale
- **Zero Sub-24px Text:** NEVER use `font-size` smaller than `24px` anywhere on the `1080x1350` canvas (including headers, footers, pill badges, diagram sub-labels, and micro-copy).
- **H1 Main Headline:** `68px – 76px` (bold, max 6 words, max 2 lines).
- **Primary Body Copy:** `36px – 38px` (`line-height: 1.35`, max 2 sentences).
- **Card, Diagram, Prompt & List Item Copy:** `28px – 32px` (never `16px–22px`).
- **Terminal Commands & Repository URLs:** `26px – 29px` (widen panel up to `920px` so commands stay on a single unbroken line).
- **UI Labels, Header, Footer & Micro-copy:** `24px – 26px`.

### 2. Motion Reel (9:16 — 1080×1920 px) Minimum Font Scale
- **Zero Sub-30px Text:** NEVER render any text smaller than `30px` on a `1080x1920` canvas.
- **Main Hook / Scene Title:** `72px – 86px` (bold, max 5–7 words, max 2 lines).
- **Primary On-Screen Copy / Card Text:** `40px – 46px` (`line-height: 1.3`).
- **Dynamic Subtitles / Captions:** `52px – 64px` (high-contrast pill/box background, max 3–5 words per line).
- **UI Labels & Progress Indicators:** `30px – 34px`.

### 3. Adaptive Copy Compression & Zero Overflow
- **Compress Text to Fit Large Fonts:** Whenever using `28px+` typography inside cards, diagrams, or comparison panels, automatically keep supporting phrases concise (**3–6 punchy words**, and diagram sub-labels **2–4 words**) and expand container padding so whitespace stays balanced with **zero overflow or clipping**.

---

## Studio-Grade Product & Mockup Visuals (Optional Enhancement)
When showcasing digital products, UI screens, or physical items inside carousel slides or motion reels:
- **Digital Products & UI Mockups (Zero-Cost Path A):** Render crisp HTML/CSS studio cards (warm/dark directional key-light backdrop, soft layered elevation shadows, minimum `24px` internal typography) directly inside the Playwright canvas so text stays razor-sharp.
- **Physical Products & 3D Objects (Path B):** If `GEMINI_API_KEY` is active, generate clean studio product renders (`gemini-2.5-flash-image`, directional studio lighting, zero watermarks/random text) and uniform-crop them using `<website-delight-skill-dir>/scripts/generate_studio.py` (or Pillow) before embedding into slides.

---

## Optional Module: Curiosity Slide Arc (Non-Breaking, Full-Auto)
Aktif otomatis saat user membuat carousel/reel edukasi-promosi atau soft-selling. **Dilarang mengubah pengaturan ukuran kanvas, safe zone, atau pipeline ekspor inti.**
- **Eksekusi Satu Kali Jalan:** Langsung pilih hook pertanyaan paling kuat sesuai topik tanpa meminta konfirmasi draf naskah terlebih dahulu, lalu selesaikan seluruh slide dalam satu kali proses.
- **Alur Slide 3 Babak:**
  1. **Slide 1 (Curiosity Hook):** Pertanyaan pemicu rasa penasaran yang dekat dengan masalah audiens.
  2. **Slide Tengah (Visual Proof):** Penjelasan mekanisme, anatomi, atau perbandingan visual yang mudah dipahami.
  3. **Slide Terakhir (Natural Reveal):** Kemunculan produk atau ajakan bertindak sebagai jawaban alami.
