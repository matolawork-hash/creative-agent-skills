# External Platform Portability & Deployment Standards

## 1. CMS & Page Builder Portability (WordPress, Blogger, Scalev)
When targeting CMS custom HTML blocks or funnel builders:
- **CSS & Token Isolation:** Wrap all markup in `<div class="wd-root">...</div>`. Declare all CSS custom properties inside `.wd-root { --bg-canvas: ...; }` (**never `:root`**) and prefix all selectors with `.wd-root` so styles never leak into or get overridden by host themes.
- **Self-Contained Single-File Mode:** Output clean HTML5 with inlined `<style>` + `.wd-root` markup + deferred vanilla `<script>`. **Never use relative `./assets/` paths or guessed external image URLs in single-file HTML** (which break on Scalev, WordPress, or single-file Netlify drops); embed small optimized assets as Base64 data URIs or use verified public CDN/MCP Canva URLs. Translate all styling to standard CSS (no uncompiled Tailwind classes). If CSP headers are configured for single-file embeds, use SHA-256 style/script hashes or nonces rather than unrestricted `'unsafe-inline'`.
- **XML/Parser Safety:** Strictly close all HTML tags, escape `&` as `&amp;` in URLs/text, and load external assets asynchronously so Blogger XML parsers and page builders render cleanly.

## 2. App Sandboxes, Static & Edge Platforms (Google AI Studio, GitHub Pages, Cloudflare, Vercel, Netlify)
- **Google AI Studio:** Treat as an interactive client app sandbox (self-contained React/HTML preview without server lock-in).
- **Static & Edge:** Keep builds compatible with standard static/SSR outputs (`dist/` or `.next/`) and relative/env-driven asset paths.

## 3. Cloud Containers & PaaS (Render, Railway, Fly.io)
For Tier B (Web-App) and Tier C (SaaS) container deployments:
- **Hardened Multi-Stage Dockerfile:** Pin specific base image tags (e.g., `node:20.18-alpine` or `python:3.12.8-slim`), set `NODE_ENV=production` / `PYTHONUNBUFFERED=1`, run as a **non-root `USER`**, and exclude `.git`, `node_modules`, `.env`, `.tmp`, and `.design-dna` in `.dockerignore`.
- **Runtime-Specific Network Binding:**
  - **Node.js:** Bind to `0.0.0.0` using `Number(process.env.PORT) || 3000`.
  - **Python:** Bind to `0.0.0.0` using `int(os.environ.get("PORT") or 3000)`.
- **Graceful Shutdown & Health Probes:** Handle `SIGTERM` to drain active connections cleanly. Expose `GET /health` (liveness) and `GET /ready` (readiness checking DB connectivity) **outside** authentication/tenant middleware.
- **Production Operations:** Document database migration commands on deploy, warn against storing persistent uploads on ephemeral container filesystems (use S3/R2/Supabase Storage), and configure connection pooling (e.g., PgBouncer) for serverless/container Postgres.

## 4. GitHub Repository Hygiene
Include `.gitignore` (blocking `.env*` except `.env.example`, `.tmp/`, `.design-dna/`, dependencies), `.env.example`, and `README.md`.
