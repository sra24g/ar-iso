/* AR-ISO v3.0.1 Shared Deterministic Runtime
 * - Canonical scaling: 16:9 (1280x720 -> 1920x1080 @ 1.5x), 9:16 (720x1280 -> 1080x1920 @ 1.5x)
 * - Visible camera push-in (100% -> 108%) on every scene
 * - Transitions: slide / wipe / zoom / blur_fade / focus_pop (0.4-0.6s, default 0.50s)
 * - 4 Voice-synced subtitle modes:
 *     - "dock_pill" (Short #2: dark pill + border + active amber highlight pill in angled footer dock)
 *     - "seam_pill" (Short #3: compact single-line pill anchored on 50/50 split seam)
 *     - "clean_inline" (Short #5: bare crisp text + single steel-blue active word)
 *     - "kinetic_replace" (Short #4/#6: hides bottom strip when kinetic blur headline drives VO)
 * - Optional 50/50 split-screen stage helper (setupSplitStage)
 * - SVG character mouth lip-sync driver
 */
(function () {
  const qs = new URLSearchParams(window.location.search);
  const cfg = window.__AR_ISO_CONFIG__ || {};
  const targetW = Number(cfg.width || qs.get("w") || 1920);
  const targetH = Number(cfg.height || qs.get("h") || 1080);
  const isVertical = (cfg.aspect || qs.get("aspect")) === "9:16" || targetH > targetW;
  const baseW = isVertical ? 720 : 1280;
  const baseH = isVertical ? 1280 : 720;
  const duration = Number(cfg.duration || qs.get("duration") || document.getElementById("stage")?.getAttribute("data-duration") || 11);
  const captionStyle = cfg.captionStyle || qs.get("captionStyle") || "default";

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
    if (!el || el.dataset.arisoSplit === "1") return [];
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
    el.dataset.arisoSplit = "1";
    return created;
  }

  // Transitions: 0.4-0.6s (default 0.50s), incl. v3.0.1 blur_fade & focus_pop
  function sceneIn(tl, sel, startT, kind, dur = 0.50) {
    if (kind === "slide") {
      tl.fromTo(sel, { x: baseW, opacity: 1, clipPath: "inset(0% 0% 0% 0%)", scale: 1, filter: "blur(0px)" }, { x: 0, duration: dur, ease: "power3.out" }, startT);
    } else if (kind === "wipe") {
      tl.fromTo(sel, { clipPath: "inset(0% 100% 0% 0%)", opacity: 1, x: 0, scale: 1, filter: "blur(0px)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: dur, ease: "power3.inOut" }, startT);
    } else if (kind === "zoom") {
      tl.fromTo(sel, { scale: 1.24, opacity: 0, x: 0, clipPath: "inset(0% 0% 0% 0%)", filter: "blur(0px)" }, { scale: 1, opacity: 1, duration: dur, ease: "power3.out" }, startT);
    } else if (kind === "blur_fade") {
      tl.fromTo(sel, { opacity: 0, filter: "blur(10px)", y: 14, scale: 0.98, x: 0, clipPath: "inset(0% 0% 0% 0%)" }, { opacity: 1, filter: "blur(0px)", y: 0, scale: 1, duration: dur, ease: "power3.out" }, startT);
    } else if (kind === "focus_pop") {
      tl.fromTo(sel, { opacity: 0, filter: "blur(6px)", scale: 0.92, y: 10, x: 0, clipPath: "inset(0% 0% 0% 0%)" }, { opacity: 1, filter: "blur(0px)", scale: 1, y: 0, duration: dur, ease: "back.out(1.5)" }, startT);
    } else {
      tl.set(sel, { opacity: 1, x: 0, scale: 1, filter: "blur(0px)", clipPath: "inset(0% 0% 0% 0%)" }, startT);
    }
  }

  function sceneOut(tl, sel, endT, kind, dur = 0.42) {
    const t0 = Math.max(0, endT - dur);
    if (kind === "slide") {
      tl.to(sel, { x: -baseW * 0.28, opacity: 0, duration: dur, ease: "power2.in" }, t0);
    } else if (kind === "zoom") {
      tl.to(sel, { scale: 0.88, opacity: 0, duration: dur, ease: "power2.in" }, t0);
    } else if (kind === "blur_fade" || kind === "focus_pop") {
      tl.to(sel, { opacity: 0, filter: "blur(8px)", y: -12, duration: dur, ease: "power2.in" }, t0);
    } else {
      tl.to(sel, { opacity: 0, y: -22, duration: dur, ease: "power2.in" }, t0);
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

  // Schedule deterministic eye blinks every 3.2-3.6 seconds
  function scheduleBlinks(tl, eyeSelector, origin) {
    for (let bt = 1.9; bt < duration - 0.5; bt += 3.3) {
      tl.to(eyeSelector, { scaleY: 0.08, svgOrigin: origin, duration: 0.08, ease: "power2.in" }, bt)
        .to(eyeSelector, { scaleY: 1, svgOrigin: origin, duration: 0.10, ease: "power2.out" }, bt + 0.09);
    }
  }

  // Optional 50/50 split-screen vertical stage helper (Short #3 layout, Zero-Neon palette!)
  function setupSplitStage(stageEl, opts = {}) {
    const topBg = opts.topBg ?? "#111210";
    const bottomBg = opts.bottomBg ?? "#232528";
    const dividerPct = opts.dividerPct ?? 49;
    const top = document.createElement("div");
    top.className = "ariso-split-top";
    top.dataset.layer = "subject";
    top.style.cssText = `position:absolute;left:0;right:0;top:0;height:${dividerPct}%;background:${topBg};overflow:hidden;`;

    const bottom = document.createElement("div");
    bottom.className = "ariso-split-bottom";
    bottom.dataset.layer = "detail";
    bottom.style.cssText = `position:absolute;left:20px;right:20px;top:${dividerPct + 3}%;bottom:24px;border-radius:28px;border:2px solid rgba(245,239,226,0.22);background:${bottomBg};overflow:hidden;`;

    stageEl.append(top, bottom);
    return { top, bottom, seamTopPct: dividerPct };
  }

  function injectCaptionModeCSS() {
    if (document.getElementById("ariso-cap-modes")) return;
    const st = document.createElement("style");
    st.id = "ariso-cap-modes";
    st.textContent = `
      .ariso-sub-dock_pill {
        position:absolute; left:50%; bottom:110px; transform:translateX(-50%);
        max-width:86%; padding:10px 20px; border-radius:18px;
        background:rgba(31,26,22,0.96); border:2.5px solid #c95d32;
        color:#fdf6e7; font-weight:800; text-align:center; z-index:50;
      }
      .ariso-sub-dock_pill .sub-w.active {
        background:#d8a33a; color:#1f1a16; border-radius:8px; padding:1px 7px;
      }
      .ariso-sub-seam_pill {
        position:absolute; left:50%; top:49%; transform:translate(-50%, -50%);
        max-width:90%; padding:8px 18px; border-radius:16px;
        background:rgba(20,22,25,0.95); border:1.5px solid rgba(245,239,226,0.25);
        color:#f5efe2; font-weight:800; text-align:center; z-index:55; white-space:nowrap;
      }
      .ariso-sub-seam_pill .sub-w.active {
        background:#6e9bb5; color:#111210; border-radius:6px; padding:1px 6px;
      }
      .ariso-sub-clean_inline {
        position:absolute; left:8%; right:8%; bottom:128px;
        color:#f3f5f8; font-weight:800; text-align:center; z-index:50;
        background:transparent; border:none;
      }
      .ariso-sub-clean_inline .sub-w.active { color:#6e9bb5; }
    `;
    st.textContent += `
      #ariso-live-sub { line-height:1.4; text-wrap:balance; box-sizing:border-box; overflow-wrap:anywhere; }
      #ariso-live-sub.ariso-sub-dock_pill, #ariso-live-sub.ariso-sub-seam_pill {
        left:50%; right:auto; width:max-content; max-width:86%; white-space:normal;
      }
      #ariso-live-sub.ariso-sub-seam_pill { bottom:auto; top:49%; }
      #ariso-live-sub.ariso-sub-dock_pill .sub-w { padding:1px 7px; }
      #ariso-live-sub.ariso-sub-clean_inline { background:#1b2029; color:white; }
    `;
    document.head.appendChild(st);
  }

  let subBar = null;
  function setupAutoSubtitles() {
    if (!cfg.captions || !cfg.captions.length) return;
    injectCaptionModeCSS();
    document.querySelectorAll(".subtitle-strip[data-static='1']").forEach((el) => { el.style.display = "none"; });
    subBar = document.createElement("div");
    subBar.id = "ariso-live-sub";
    const modeCls = ["dock_pill", "seam_pill", "clean_inline"].includes(captionStyle) ? `ariso-sub-${captionStyle}` : "";
    subBar.className = `subtitle-strip ariso-auto-sub ${modeCls}`.trim();
    subBar.style.opacity = "0";
    document.getElementById("stage").appendChild(subBar);
  }

  window.__arisoRenderCaption = function (t) {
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
      const active = cfg.captions.find((g) => t >= g.start && t < g.end) || cfg.captions.find((g) => t >= g.start - 0.06 && t <= g.end + 0.12);
      if (!active) {
        subBar.style.opacity = "0";
      } else {
        subBar.style.opacity = "1";
        const words = captionStyle === "kinetic_replace"
          ? [active.words.find(w => t >= w.start && t < w.end) || active.words.filter(w => w.start <= t).pop() || active.words[0]]
          : active.words;
        subBar.replaceChildren();
        words.forEach((w, i) => {
          const span = document.createElement("span");
          span.textContent = w.word;
          span.className = "sub-w" + (t >= w.start && t < w.end ? " active" : t >= w.end ? " past" : "");
          if (i) subBar.append(" ");
          subBar.append(span);
        });
      }
    }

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

  window.ARISO = {
    version: "3.0.1",
    isVertical,
    baseW,
    baseH,
    targetW,
    targetH,
    duration,
    scenes,
    captionStyle,
    hasTranscript: Boolean(cfg.captions && cfg.captions.length),
    applyStageScale,
    splitWordsInNode,
    sceneIn,
    sceneOut,
    cameraPush,
    cameraDrift: cameraPush,
    scheduleBlinks,
    setupSplitStage,
    setupAutoSubtitles,
  };

  applyStageScale();
})();
