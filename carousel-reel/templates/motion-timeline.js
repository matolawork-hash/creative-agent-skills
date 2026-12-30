window.__GSAP_READY__ = false;
window.__ANIM_READY__ = false;
window.__TL__ = null;

function computeReadingDuration() {
  const rawAttr = document.body.getAttribute("data-duration");
  if (rawAttr && rawAttr !== "auto") {
    const parsed = parseFloat(rawAttr);
    if (!isNaN(parsed) && parsed > 0) return parsed;
  }
  const safeArea = document.getElementById("safe-area");
  const text = safeArea ? safeArea.innerText.trim() : "";
  const words = text ? text.split(/\s+/).length : 10;
  return Math.min(8.5, Math.max(3.5, +(words * 0.22 + 1.5).toFixed(2)));
}
window.__GET_SLIDE_DURATION__ = computeReadingDuration;

async function initCarouselMotion() {
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  const images = Array.from(document.querySelectorAll("img"));
  await Promise.all(images.map((img) => img.complete ? Promise.resolve() : new Promise((r) => { img.onload = r; img.onerror = r; })));
  await new Promise((r) => requestAnimationFrame(r));

  const duration = computeReadingDuration();
  const motionMode = document.body.getAttribute("data-motion") || "animated";
  const tl = gsap.timeline({ paused: true });

  if (motionMode === "static") {
    tl.to({}, { duration: duration });
    window.__TL__ = tl; window.__GSAP_READY__ = true;
  window.__ANIM_READY__ = true; return;
  }

  const bgImg = document.querySelector('[data-anim="ken-burns"]');
  if (bgImg) tl.fromTo(bgImg, { scale: 1.0 }, { scale: 1.08, duration: duration, ease: "none" }, 0);

  const decorShape = document.querySelector(".decor-shape");
  if (decorShape) tl.fromTo(decorShape, { rotation: 0, scale: 0.92 }, { rotation: 18, scale: 1.04, duration: duration, ease: "sine.inOut" }, 0);

  let cursor = 0.08;
  document.querySelectorAll("[data-anim]").forEach((el) => {
    const type = el.getAttribute("data-anim");
    if (type === "ken-burns") return;
    if (type === "slide-down") { tl.from(el, { y: -36, opacity: 0, duration: 0.55, ease: "power3.out" }, cursor); cursor += 0.14; }
    else if (type === "slide-up") { tl.from(el, { y: 42, opacity: 0, duration: 0.6, ease: "power3.out" }, cursor); cursor += 0.16; }
    else if (type === "slide-right") { tl.from(el, { x: -55, opacity: 0, duration: 0.55, ease: "power3.out" }, cursor); cursor += 0.15; }
    else if (type === "slide-left") { tl.from(el, { x: 55, opacity: 0, duration: 0.55, ease: "power3.out" }, cursor); cursor += 0.15; }
    else if (type === "zoom-in") { tl.from(el, { scale: 0.85, opacity: 0, duration: 0.55, ease: "back.out(1.4)" }, cursor); cursor += 0.15; }
    else if (type === "highlight-pop") { tl.from(el, { scale: 0.9, opacity: 0.3, duration: 0.45, ease: "back.out(1.7)" }, cursor + 0.1); }
    else if (type === "word-reveal") {
      el.innerHTML = el.innerHTML.replace(/(<[^>]+>)|([^<\s]+)/g, (m, tag, word) => tag ? tag : `<span class="word-span">${word}</span>`);
      const spans = el.querySelectorAll(".word-span");
      tl.from(spans, { y: 32, opacity: 0, duration: 0.45, stagger: 0.045, ease: "power3.out" }, cursor);
      cursor += Math.min(0.85, spans.length * 0.045 + 0.2);
    }
  });

  if (tl.duration() < duration) tl.to({}, { duration: duration - tl.duration() });
  window.__TL__ = tl; window.__GSAP_READY__ = true;
  window.__ANIM_READY__ = true;
}
window.addEventListener("DOMContentLoaded", initCarouselMotion);
