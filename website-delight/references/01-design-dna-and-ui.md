# Design DNA, Aesthetics & Anti-Slop Rules

## 1. Standard `DESIGN.md` Blueprint
Define these sections in `DESIGN.md` (use concise 10–15 line Lightweight Mode for single-page sites):
1. **Metadata & Mood:** `TIER: A|B|C`, `LOCALE: id|en`, target audience, emotional tone, and core value proposition.
2. **Color Tokens & WCAG Contrast Thresholds:**
   - Semantic variables: `--bg-canvas`, `--bg-surface`, `--text-primary`, `--text-secondary`, `--brand-primary`, `--brand-accent`, `--border-subtle`.
   - **Contrast Rules:** Body text vs background **>= 4.5:1**; text/icons placed ON `--brand-primary` fill **>= 4.5:1 against that fill**; non-text UI borders/controls **>= 3:1**.
3. **Typography Scale:** Intentional pairing (e.g., Editorial Serif `Fraunces`/`Lora` + Sans `Plus Jakarta Sans`/`Inter`, or `Space Grotesk` + `JetBrains Mono` for metrics). Keep body measure to `60–75ch`, enforce strict minimum `14px` (`0.875rem`) for ALL sentences, footnotes, disclaimers, and captions (allow `12px` ONLY for 1–3 word uppercase eyebrow tags), and avoid placing multi-word text inside inline `<svg>` illustrations (use responsive HTML overlays instead).
4. **Spatial & Shape System:** Consistent border-radius scale and alternating section density. *(Note: When using Tailwind v4, define reusable custom classes with `@utility` instead of `@layer components` if referenced via `@apply`. In plain HTML/CMS mode, write explicit CSS properties like `border-radius: 0.75rem;` — never leave uncompiled Tailwind utility class names).*
5. **Component & Motion Rules:** 1 primary CTA per viewport and subtle transitions (`150ms–250ms ease-out`).

## 2. Anti-AI-Slop Directives
- **No Stock Credit Clutter & Clean Typography:** Keep stock media attributions in `README.md` only—never print stock source labels/credits on customer-facing UI or footers. Avoid decorative serif fonts with extreme descender hooks (like `Fraunces` for Indonesian copy); prefer clean, high-legibility display fonts (`Plus Jakarta Sans`, `DM Sans`, `Instrument Serif`, or `Lora`).
- **Authentic Photography over Empty Gradient Boxes:** Never replace editorial/product photography slots with plain CSS gradient quote boxes; use real project images, MCP Canva assets, or properly styled `<img>` containers.
- **Banned Clichés:** No generic purple-blue AI gradients, overused stock-photo tropes, purposeless 3D blobs, or placeholder text ("Lorem ipsum", "Solusi Terbaik Anda").
- **Locale Consistency:** Keep all UI labels, badges, and microcopy strictly in the declared `LOCALE` (`id` or `en`).
- **Section-by-Section Discipline:** Hero → Trust Strip → Core Offering/Signature Widget → Proof/Case Study → FAQ → Final CTA.
