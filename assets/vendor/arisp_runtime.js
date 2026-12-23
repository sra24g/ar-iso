/* AR-ISP v2.2 Shared Deterministic Runtime
 * - Canonical scaling: 16:9 (1280x720 -> 1920x1080 @ 1.5x), 9:16 (720x1280 -> 1080x1920 @ 1.5x)
 * - Visible camera push-in (100% -> 108%) on every scene
 * - Slide / wipe / zoom transitions (0.4-0.6s, default 0.50s)
 * - Voice-synced active-word subtitles (max 2 lines) + SVG character mouth lip-sync driver
 */
(function () {
  const qs = new URLSearchParams(window.location.search);
  const cfg = window.__AR_ISP_CONFIG__ || {};
  const targetW = Number(cfg.width || qs.get("w") || 1920);
  const targetH = Number(cfg.height || qs.get("h") || 1080);
  const isVertical = (cfg.aspect || qs.get("aspect")) === "9:16" || targetH > targetW;
  const baseW = isVertical ? 720 : 1280;
  const baseH = isVertical ? 1280 : 720;
  const duration = Number(cfg.duration || qs.get("duration") || document.getElementById("stage")?.getAttribute("data-duration") || 11);

  const defaultScenes = [
    { index: 0, start: 0, end: duration * 0.34, duration: duration * 0.34, transition: "none" },
    { index: 1, start: duration * 0.34, end: duration * 0.68, duration: duration * 0.34, transition: "slide" },
    { index: 2, start: duration * 0.68, end: duration, duration: duration * 0.32, transition: "wipe" },
  ];
  const scenes = (cfg.scenes && cfg.scenes.length >= 3) ? cfg.scenes : defaultScenes;

  function applyStageScale() {
    const stage = document.getElementById("stage");
    if (!stage) return;
    document.documentElement.classList.toggle("is-vertical", isVertical);
    document.body.classList.toggle("is-vertical", isVertical);
    document.body.style.width = targetW + "px";
    document.body.style.height = targetH + "px";
    document.body.style.margin = "0";
    document.body.style.overflow = "hidden";

    stage.style.width = baseW + "px";
    stage.style.height = baseH + "px";
    stage.style.transformOrigin = "top left";
    const scale = Math.min(targetW / baseW, targetH / baseH);
    const offsetX = (targetW - baseW * scale) / 2;
    const offsetY = (targetH - baseH * scale) / 2;
    stage.style.position = "absolute";
    stage.style.left = offsetX + "px";
    stage.style.top = offsetY + "px";
    stage.style.transform = `scale(${scale})`;
    stage.setAttribute("data-duration", String(duration));
  }

  // Safe Unicode word-by-word splitter (never breaks Bengali conjuncts!)
  function splitWordsInNode(el) {
    if (!el || el.dataset.arispSplit === "1") return [];
    const created = [];
    function walk(node) {
      if (node.nodeType === Node.TEXT_NODE) {
        const text = node.textContent;
        if (!text || !text.trim()) return;
        const frag = document.createDocumentFragment();
        for (const tok of text.split(/(\s+)/)) {
          if (!tok) continue;
          if (/^\s+$/.test(tok)) {
            frag.appendChild(document.createTextNode(tok));
          } else {
            const span = document.createElement("span");
            span.className = "ar-w";
            span.style.display = "inline-block";
            span.textContent = tok;
            frag.appendChild(span);
            created.push(span);
          }
        }
        node.replaceWith(frag);
      } else if (node.nodeType === Node.ELEMENT_NODE && node.tagName !== "BR" && !node.classList.contains("hl-bg")) {
        Array.from(node.childNodes).forEach(walk);
      }
    }
    walk(el);
    el.dataset.arispSplit = "1";
    return created;
  }

  // Transitions: 0.4-0.6s (default 0.50s)
  function sceneIn(tl, sel, startT, kind, dur = 0.50) {
    if (kind === "slide") {
      tl.fromTo(sel, { x: baseW, opacity: 1, clipPath: "inset(0% 0% 0% 0%)", scale: 1 }, { x: 0, duration: dur, ease: "power3.out" }, startT);
    } else if (kind === "wipe") {
      tl.fromTo(sel, { clipPath: "inset(0% 100% 0% 0%)", opacity: 1, x: 0, scale: 1 }, { clipPath: "inset(0% 0% 0% 0%)", duration: dur, ease: "power3.inOut" }, startT);
    } else if (kind === "zoom") {
      tl.fromTo(sel, { scale: 1.24, opacity: 0, x: 0, clipPath: "inset(0% 0% 0% 0%)" }, { scale: 1, opacity: 1, duration: dur, ease: "power3.out" }, startT);
    } else {
      tl.set(sel, { opacity: 1, x: 0, scale: 1, clipPath: "inset(0% 0% 0% 0%)" }, startT);
    }
  }

  function sceneOut(tl, sel, endT, kind, dur = 0.42) {
    if (kind === "slide") {
      tl.to(sel, { x: -baseW * 0.28, opacity: 0, duration: dur, ease: "power2.in" }, Math.max(0, endT - dur));
    } else if (kind === "zoom") {
      tl.to(sel, { scale: 0.88, opacity: 0, duration: dur, ease: "power2.in" }, Math.max(0, endT - dur));
    } else {
      tl.to(sel, { opacity: 0, y: -22, duration: dur, ease: "power2.in" }, Math.max(0, endT - dur));
    }
  }

  // Visible 100% -> 108% camera push-in on EVERY scene
  function cameraPush(tl, sel, startT, endT, opts = {}) {
    const dur = Math.max(0.6, endT - startT);
    const z0 = opts.z0 ?? 1.0;
    const z1 = opts.z1 ?? 1.08;
    const x0 = opts.x0 ?? 0;
    const x1 = 0;
    const y0 = opts.y0 ?? 0;
    const y1 = -3;
    tl.fromTo(sel, { scale: z0, x: x0, y: y0, transformOrigin: "50% 48%" }, { scale: z1, x: x1, y: y1, duration: dur, ease: "sine.inOut" }, startT);
  }

  // Schedule deterministic eye blinks every 3.2-3.6 seconds across the entire video
  function scheduleBlinks(tl, eyeSelector, origin) {
    for (let bt = 1.9; bt < duration - 0.5; bt += 3.3) {
      tl.to(eyeSelector, { scaleY: 0.08, svgOrigin: origin, duration: 0.08, ease: "power2.in" }, bt)
        .to(eyeSelector, { scaleY: 1, svgOrigin: origin, duration: 0.10, ease: "power2.out" }, bt + 0.09);
    }
  }

  // Voice-driven captions (max 2 lines, single active word highlight) + character mouth sync
  let subBar = null;
  function setupAutoSubtitles() {
    if (!cfg.captions || !cfg.captions.length) return;
    document.querySelectorAll(".subtitle-strip[data-static='1']").forEach((el) => { el.style.display = "none"; });
    subBar = document.createElement("div");
    subBar.id = "arisp-live-sub";
    subBar.className = "subtitle-strip arisp-auto-sub";
    subBar.style.opacity = "0";
    document.getElementById("stage").appendChild(subBar);
  }

  window.__arispRenderCaption = function (t) {
    // 1. Update live subtitle bar (max 2 lines, single current word)
    let speaking = false;
    let wordPhase = 0;
    if (cfg.words && cfg.words.length) {
      for (const w of cfg.words) {
        if (t >= w.start && t <= w.end) {
          speaking = true;
          wordPhase = (t - w.start) / Math.max(0.08, w.end - w.start);
          break;
        }
      }
    }
    if (subBar && cfg.captions && cfg.captions.length) {
      const active = cfg.captions.find((g) => t >= g.start - 0.06 && t <= g.end + 0.16);
      if (!active) {
        subBar.style.opacity = "0";
      } else {
        subBar.style.opacity = "1";
        subBar.innerHTML = active.words.map((w) => {
          const isActive = t >= w.start - 0.01 && t < w.end + 0.02;
          const cls = isActive ? "sub-w active" : (t > w.end ? "sub-w past" : "sub-w");
          return `<span class="${cls}">${w.word}</span>`;
        }).join(" ");
      }
    }

    // 2. Drive SVG character mouth opening smoothly with the active spoken word!
    const mouth = document.getElementById("char-mouth-open");
    const smile = document.getElementById("char-mouth-smile");
    if (mouth) {
      if (speaking) {
        const openness = 0.35 + 0.65 * Math.abs(Math.sin(wordPhase * Math.PI * 2.0));
        mouth.setAttribute("ry", (3.5 + openness * 8.5).toFixed(2));
        mouth.setAttribute("opacity", "1");
        if (smile) smile.setAttribute("opacity", "0");
      } else {
        mouth.setAttribute("ry", "0");
        mouth.setAttribute("opacity", "0");
        if (smile) smile.setAttribute("opacity", "1");
      }
    }
  };

  window.ARISP = {
    isVertical,
    baseW,
    baseH,
    targetW,
    targetH,
    duration,
    scenes,
    hasTranscript: Boolean(cfg.captions && cfg.captions.length),
    applyStageScale,
    splitWordsInNode,
    sceneIn,
    sceneOut,
    cameraPush,
    cameraDrift: cameraPush,
    scheduleBlinks,
    setupAutoSubtitles,
  };

  applyStageScale();
})();
