/* AR-ISO v3.0.1 Reusable GSAP + SVG + DOM Visual-First Animation Library
 * Zero neon / zero glow. Soft muted editorial palettes only.
 * Provides v3.0 core + v3.0.1 reference-backed short-form primitives:
 *   v3.0:
 *     - mulberry32, svgEl, createRiggedCharacter, pathDraw, morphShape,
 *       spawnParticles, barChart, uiClick
 *   v3.0.1 (extracted from 6 analyzed YouTube Shorts):
 *     - toBanglaDigits, countUp, typewriterPrompt, kineticBlurWords,
 *       workflowCardPair, slashMythPill, replacementSlashGrid,
 *       horizontalBarChart, chatBubbleSequence, typingDots, waveformBars,
 *       verticalTimeline, hubSpokeNetwork, createProgressHUD, injectNeoBrutalistCSS
 */
(function () {
  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function svgEl(tag, attrs = {}) {
    const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    return el;
  }

  const BN_DIGITS = ["০", "১", "২", "৩", "৪", "৫", "৬", "৭", "৮", "৯"];
  function toBanglaDigits(value) {
    return String(value).replace(/\d/g, (d) => BN_DIGITS[Number(d)]);
  }

  // 1. Rigged Character (supports walk, point, talk, blink, emotions)
  function createRiggedCharacter(containerSvg, opts = {}) {
    const x = opts.x ?? 0;
    const y = opts.y ?? 0;
    const scale = opts.scale ?? 1;
    const shirt = opts.shirt ?? "#b85d43";
    const pants = opts.pants ?? "#1d2d44";
    const skin = opts.skin ?? "#e4b28f";
    const hair = opts.hair ?? "#2b231e";
    const id = opts.id ?? "rig";

    const g = svgEl("g", { id, transform: `translate(${x},${y}) scale(${scale})` });

    const legL = svgEl("rect", { id: `${id}-legL`, x: 58, y: 176, width: 22, height: 64, rx: 10, fill: pants });
    const legR = svgEl("rect", { id: `${id}-legR`, x: 92, y: 176, width: 22, height: 64, rx: 10, fill: pants });
    const body = svgEl("rect", { x: 46, y: 98, width: 80, height: 88, rx: 22, fill: shirt });
    const armL = svgEl("g", { id: `${id}-armL` });
    armL.appendChild(svgEl("path", { d: "M48 116 Q20 144 26 176", fill: "none", stroke: shirt, "stroke-width": 18, "stroke-linecap": "round" }));
    armL.appendChild(svgEl("circle", { cx: 26, cy: 178, r: 10, fill: skin }));
    const armR = svgEl("g", { id: `${id}-armR` });
    armR.appendChild(svgEl("path", { d: "M124 116 Q158 104 176 74", fill: "none", stroke: shirt, "stroke-width": 18, "stroke-linecap": "round" }));
    armR.appendChild(svgEl("circle", { cx: 178, cy: 70, r: 10, fill: skin }));
    const head = svgEl("g", { id: `${id}-head` });
    head.appendChild(svgEl("rect", { x: 74, y: 80, width: 24, height: 24, rx: 6, fill: "#d49e7c" }));
    head.appendChild(svgEl("circle", { cx: 86, cy: 50, r: 38, fill: skin }));
    head.appendChild(svgEl("path", { d: "M48 48 Q50 10 86 10 Q124 10 124 46 Q106 28 82 28 Q60 28 48 48Z", fill: hair }));
    const browL = svgEl("line", { id: `${id}-browL`, x1: 66, y1: 36, x2: 79, y2: 36, stroke: hair, "stroke-width": 3, "stroke-linecap": "round" });
    const browR = svgEl("line", { id: `${id}-browR`, x1: 93, y1: 36, x2: 106, y2: 36, stroke: hair, "stroke-width": 3, "stroke-linecap": "round" });
    const eyeL = svgEl("circle", { class: `${id}-eye`, cx: 73, cy: 48, r: 4, fill: "#232528" });
    const eyeR = svgEl("circle", { class: `${id}-eye`, cx: 99, cy: 48, r: 4, fill: "#232528" });
    const smile = svgEl("path", { id: opts.mouthSmileId || "char-mouth-smile", d: "M72 66 Q86 77 100 66", fill: "none", stroke: "#232528", "stroke-width": 3.5, "stroke-linecap": "round" });
    const openMouth = svgEl("ellipse", { id: opts.mouthOpenId || "char-mouth-open", cx: 86, cy: 69, rx: 10, ry: 0, fill: "#5e2520", opacity: 0 });
    head.append(browL, browR, eyeL, eyeR, smile, openMouth);

    g.append(legL, legR, armL, body, armR, head);
    containerSvg.appendChild(g);

    return {
      group: g,
      walk(tl, start, dur) {
        const reps = Math.max(1, Math.floor(dur / 0.35));
        tl.to(legL, { rotation: 18, svgOrigin: "69 178", duration: 0.35, yoyo: true, repeat: reps, ease: "sine.inOut" }, start);
        tl.to(legR, { rotation: -18, svgOrigin: "103 178", duration: 0.35, yoyo: true, repeat: reps, ease: "sine.inOut" }, start);
        tl.to(g, { y: y - 6, duration: 0.18, yoyo: true, repeat: reps, ease: "sine.inOut" }, start);
      },
      point(tl, start, angle = -18, dur = 0.55) {
        tl.to(armR, { rotation: 10, svgOrigin: "124 116", duration: 0.14, ease: "power2.in" }, start)
          .to(armR, { rotation: angle, svgOrigin: "124 116", duration: dur, ease: "back.out(1.7)" }, start + 0.14)
          .to(armR, { rotation: angle + 8, svgOrigin: "124 116", duration: 0.45, yoyo: true, repeat: 2, ease: "sine.inOut" }, start + 0.14 + dur);
      },
      setEmotion(tl, start, mood) {
        if (mood === "curious") {
          tl.to(browL, { y: -4, rotation: -10, svgOrigin: "72 36", duration: 0.2 }, start);
          tl.to(browR, { y: 1, rotation: 8, svgOrigin: "99 36", duration: 0.2 }, start);
        } else if (mood === "excited") {
          tl.to([browL, browR], { y: -5, duration: 0.2 }, start);
          tl.to(head, { y: -4, duration: 0.18, yoyo: true, repeat: 1, ease: "back.out(2)" }, start);
        } else {
          tl.to([browL, browR], { y: 0, rotation: 0, duration: 0.2 }, start);
        }
      },
      blinkAndNod(tl, duration) {
        for (let bt = 1.6; bt < duration - 0.5; bt += 3.2) {
          tl.to(`.${id}-eye`, { scaleY: 0.08, svgOrigin: "86 48", duration: 0.07 }, bt)
            .to(`.${id}-eye`, { scaleY: 1, svgOrigin: "86 48", duration: 0.09 }, bt + 0.08);
        }
        tl.to(head, { rotation: 3.5, svgOrigin: "86 88", duration: 1.1, yoyo: true, repeat: Math.max(1, Math.floor(duration / 1.1)), ease: "sine.inOut" }, 0);
      },
    };
  }

  // 2. Core v3.0 Motion Primitives
  function pathDraw(tl, selector, start, dur = 0.9) {
    document.querySelectorAll(selector).forEach((el) => {
      const len = el.getTotalLength ? el.getTotalLength() : 500;
      el.style.strokeDasharray = String(len);
      el.style.strokeDashoffset = String(len);
    });
    tl.to(selector, { strokeDashoffset: 0, duration: dur, stagger: 0.15, ease: "power2.out" }, start);
  }

  function morphShape(tl, selector, start, targetScaleX, targetScaleY, fill, dur = 0.8) {
    tl.to(selector, { scaleX: targetScaleX, scaleY: targetScaleY, fill, transformOrigin: "center", duration: dur, ease: "back.out(1.3)" }, start);
  }

  function spawnParticles(svg, opts = {}) {
    const rand = mulberry32(opts.seed ?? 42);
    const count = opts.count ?? 18;
    const color = opts.color ?? "#4a647d";
    const x0 = opts.x ?? 100, w = opts.width ?? 400, y0 = opts.y ?? 100, r = opts.r ?? 6;
    const nodes = [];
    for (let i = 0; i < count; i++) {
      const c = svgEl(opts.shape === "drop" ? "ellipse" : "circle", opts.shape === "drop"
        ? { cx: x0 + rand() * w, cy: y0 + rand() * 35, rx: r * 0.55, ry: r * 1.4, fill: color, opacity: 0.82 }
        : { cx: x0 + rand() * w, cy: y0 + rand() * 60, r: r * (0.6 + rand() * 0.8), fill: color, opacity: 0.55 });
      svg.appendChild(c);
      nodes.push(c);
    }
    return nodes;
  }

  function barChart(tl, containerEl, data, opts = {}) {
    const fill = opts.fill ?? "#5f7145";
    const accent = opts.accent ?? "#b85d43";
    const maxVal = Math.max(...data.map((d) => d.value), 1);
    const wrap = document.createElement("div");
    wrap.style.cssText = "display:flex;align-items:flex-end;gap:18px;height:210px;padding:8px 4px 0;border-bottom:3px solid #232528;";
    const bars = [];
    data.forEach((d, idx) => {
      const col = document.createElement("div");
      col.style.cssText = "flex:1;display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;";
      const val = document.createElement("div");
      val.style.cssText = "font-size:20px;font-weight:800;margin-bottom:6px;color:#232528;";
      val.textContent = d.display ?? String(d.value);
      const bar = document.createElement("div");
      const hPct = Math.round((d.value / maxVal) * 84);
      bar.style.cssText = `width:100%;height:${hPct}%;background:${idx === data.length - 1 ? accent : fill};border-radius:10px 10px 0 0;transform-origin:bottom center;`;
      const lbl = document.createElement("div");
      lbl.style.cssText = "font-size:18px;font-weight:700;margin-top:8px;color:#4a647d;";
      lbl.textContent = d.label;
      col.append(val, bar, lbl);
      wrap.appendChild(col);
      bars.push(bar);
    });
    containerEl.appendChild(wrap);
    tl.from(bars, { scaleY: 0, duration: 0.65, stagger: 0.14, ease: "back.out(1.4)" }, opts.start ?? 0.2);
  }

  function uiClick(tl, cursorSel, targetSel, start, dx, dy) {
    tl.to(cursorSel, { x: dx, y: dy, duration: 0.85, ease: "power3.out" }, start)
      .to(targetSel, { scale: 0.90, duration: 0.12, ease: "power2.in" }, start + 0.86)
      .to(targetSel, { scale: 1.04, duration: 0.18, ease: "back.out(2)" }, start + 0.98)
      .to(targetSel, { scale: 1.0, duration: 0.14 }, start + 1.16);
  }

  // 3. v3.0.1 Short-Form Reference Primitives (Shorts #1-#6)

  // Live odometer / numeric count-up hook (e.g. $898 -> $1,000, supports Bangla digits)
  function countUp(tl, el, start, fromVal, toVal, opts = {}) {
    const dur = opts.dur ?? 1.1;
    const prefix = opts.prefix ?? "";
    const suffix = opts.suffix ?? "";
    const decimals = opts.decimals ?? 0;
    const bn = Boolean(opts.banglaDigits);
    const state = { v: fromVal };
    const fmt = (n) => {
      const s = decimals > 0 ? n.toFixed(decimals) : Math.round(n).toLocaleString("en-US");
      return prefix + (bn ? toBanglaDigits(s) : s) + suffix;
    };
    el.textContent = fmt(fromVal);
    tl.to(state, {
      v: toVal,
      duration: dur,
      ease: opts.ease ?? "power3.out",
      onUpdate() { el.textContent = fmt(state.v); },
    }, start);
  }

  // Deterministic typewriter prompt bar with blinking caret + optional submit pulse
  function typewriterPrompt(tl, textEl, fullText, start, opts = {}) {
    const dur = opts.dur ?? Math.max(0.6, Math.min(2.2, fullText.length * 0.045));
    const chars = Array.from(fullText);
    const state = { idx: 0 };
    textEl.textContent = "";
    tl.to(state, {
      idx: chars.length,
      duration: dur,
      ease: "none",
      onUpdate() {
        const k = Math.max(0, Math.min(chars.length, Math.round(state.idx)));
        textEl.textContent = chars.slice(0, k).join("");
      },
    }, start);
    if (opts.submitSel) {
      const tClick = start + dur + 0.14;
      tl.to(opts.submitSel, { scale: 0.88, duration: 0.10, ease: "power2.in" }, tClick)
        .to(opts.submitSel, { scale: 1.08, duration: 0.18, ease: "back.out(2)" }, tClick + 0.10)
        .to(opts.submitSel, { scale: 1.0, duration: 0.14 }, tClick + 0.28);
    }
  }

  // Focus-blur kinetic typography word-by-word (safe for Bengali conjuncts!)
  function kineticBlurWords(tl, el, start, opts = {}) {
    if (!el) return [];
    const spans = window.ARISO?.splitWordsInNode ? window.ARISO.splitWordsInNode(el) : [el];
    const stagger = opts.stagger ?? 0.11;
    const dur = opts.dur ?? 0.42;
    const blurPx = opts.blurPx ?? 8;
    const yOffset = opts.y ?? 12;
    const timings = opts.wordTimings || null;

    if (timings && timings.length === spans.length) {
      spans.forEach((sp, i) => {
        tl.fromTo(sp,
          { opacity: 0.12, filter: `blur(${blurPx}px)`, y: yOffset, scale: 0.96 },
          { opacity: 1, filter: "blur(0px)", y: 0, scale: 1, duration: dur, ease: "power3.out" },
          Math.max(0, timings[i])
        );
      });
    } else {
      tl.fromTo(spans,
        { opacity: 0.12, filter: `blur(${blurPx}px)`, y: yOffset, scale: 0.96 },
        { opacity: 1, filter: "blur(0px)", y: 0, scale: 1, duration: dur, stagger, ease: "power3.out" },
        start
      );
    }
    return spans;
  }

  // Animated red-X strikethrough myth pill (Short #1: "X DESIGNING", "X CODING")
  function slashMythPill(tl, pillEl, start, opts = {}) {
    const color = opts.color ?? "#c44536";
    pillEl.style.position = "relative";
    const line = document.createElement("div");
    line.style.cssText = `position:absolute;left:12px;right:12px;top:50%;height:3.5px;background:${color};border-radius:3px;transform-origin:left center;transform:scaleX(0);`;
    pillEl.appendChild(line);
    tl.from(pillEl, { y: 14, opacity: 0, scale: 0.94, duration: 0.34, ease: "back.out(1.5)" }, start)
      .to(line, { scaleX: 1, duration: 0.28, ease: "power3.out" }, start + 0.28)
      .to(pillEl, { opacity: 0.62, duration: 0.24 }, start + 0.56);
  }

  // Paid-tool replacement grid stamped with animated X slashes (Short #6)
  function replacementSlashGrid(tl, tileEls, start, opts = {}) {
    const color = opts.color ?? "#c44536";
    const stagger = opts.stagger ?? 0.20;
    Array.from(tileEls).forEach((tile, idx) => {
      tile.style.position = "relative";
      const s1 = document.createElement("div");
      const s2 = document.createElement("div");
      const base = `position:absolute;left:14%;right:14%;top:48%;height:4px;background:${color};border-radius:4px;transform-origin:center;`;
      s1.style.cssText = base + "transform:rotate(45deg) scaleX(0);";
      s2.style.cssText = base + "transform:rotate(-45deg) scaleX(0);";
      tile.append(s1, s2);
      const t = start + idx * stagger;
      tl.from(tile, { scale: 0.85, opacity: 0, duration: 0.32, ease: "back.out(1.6)" }, t)
        .to([s1, s2], { scaleX: 1, duration: 0.22, stagger: 0.06, ease: "power3.out" }, t + 0.22)
        .to(tile, { opacity: 0.72, duration: 0.20 }, t + 0.48);
    });
  }

  // Dual CREATE -> MARKETPLACE card workflow + cursor click state-flip (Short #1)
  function workflowCardPair(tl, leftCard, arrowEl, rightCard, btnEl, start, opts = {}) {
    const doneText = opts.doneText ?? "LISTED ✓";
    const doneBg = opts.doneBg ?? "#3b7d54";
    tl.from(leftCard, { x: -26, opacity: 0, scale: 0.94, duration: 0.44, ease: "power3.out" }, start)
      .from(arrowEl, { scale: 0, opacity: 0, duration: 0.26, ease: "back.out(2)" }, start + 0.28)
      .from(rightCard, { x: 26, opacity: 0, scale: 0.94, duration: 0.44, ease: "power3.out" }, start + 0.40);
    if (btnEl) {
      const clickT = start + 1.05;
      tl.to(btnEl, { scale: 0.91, duration: 0.11, ease: "power2.in" }, clickT)
        .call(() => {
          btnEl.textContent = doneText;
          btnEl.style.background = doneBg;
          btnEl.style.color = "#ffffff";
        }, null, clickT + 0.11)
        .to(btnEl, { scale: 1.05, duration: 0.18, ease: "back.out(2)" }, clickT + 0.12)
        .to(btnEl, { scale: 1.0, duration: 0.14 }, clickT + 0.30);
    }
  }

  // Horizontal benchmark/score bars with animated fill (Short #2)
  function horizontalBarChart(tl, containerEl, rows, opts = {}) {
    const ink = opts.ink ?? "#1f1a16";
    const track = opts.track ?? "#e6dfd2";
    const maxVal = Math.max(...rows.map((r) => r.value), 1);
    const wrap = document.createElement("div");
    wrap.style.cssText = "display:flex;flex-direction:column;gap:18px;width:100%;";
    const fills = [];
    rows.forEach((r, idx) => {
      const row = document.createElement("div");
      row.style.cssText = "display:flex;flex-direction:column;gap:7px;";
      const hdr = document.createElement("div");
      hdr.style.cssText = `display:flex;justify-content:space-between;font-weight:800;font-size:20px;color:${ink};`;
      const name = document.createElement("span");
      name.textContent = r.label;
      const val = document.createElement("span");
      val.style.color = r.color ?? (idx === 0 ? "#c95d32" : "#2f6b70");
      val.textContent = r.display ?? String(r.value);
      hdr.append(name, val);
      const barBg = document.createElement("div");
      barBg.style.cssText = `height:18px;border-radius:10px;background:${track};border:2px solid ${ink};overflow:hidden;`;
      const fill = document.createElement("div");
      const pct = Math.max(4, Math.min(100, (r.value / maxVal) * 100));
      fill.style.cssText = `height:100%;width:${pct}%;background:${r.color ?? (idx === 0 ? "#c95d32" : "#2f6b70")};transform-origin:left center;`;
      barBg.appendChild(fill);
      row.append(hdr, barBg);
      wrap.appendChild(row);
      fills.push(fill);
    });
    containerEl.appendChild(wrap);
    tl.from(fills, { scaleX: 0, duration: 0.72, stagger: 0.16, ease: "power3.out" }, opts.start ?? 0.25);
  }

  // Deterministic typing indicator dots inside chat mockup (Short #2)
  function typingDots(tl, containerEl, start, dur = 1.2, opts = {}) {
    const color = opts.color ?? "#ffffff";
    const wrap = document.createElement("span");
    wrap.style.cssText = "display:inline-flex;gap:6px;align-items:center;padding:4px 2px;";
    const dots = [0, 1, 2].map(() => {
      const d = document.createElement("span");
      d.style.cssText = `width:8px;height:8px;border-radius:50%;background:${color};opacity:0.35;display:inline-block;`;
      wrap.appendChild(d);
      return d;
    });
    containerEl.appendChild(wrap);
    const cycles = Math.max(1, Math.floor(dur / 0.45));
    dots.forEach((d, idx) => {
      tl.to(d, { opacity: 1, y: -4, duration: 0.22, yoyo: true, repeat: cycles * 2 - 1, ease: "sine.inOut" }, start + idx * 0.11);
    });
    return wrap;
  }

  // Chat bubble sequence inside browser/app window (Short #2 & #5)
  function chatBubbleSequence(tl, containerEl, messages, start, opts = {}) {
    const gap = opts.gap ?? 0.55;
    const bubbles = [];
    messages.forEach((m, idx) => {
      const b = document.createElement("div");
      const isRight = m.side === "right";
      b.style.cssText = `max-width:82%;padding:12px 18px;border-radius:16px;font-weight:700;font-size:20px;align-self:${isRight ? "flex-end" : "flex-start"};background:${m.bg ?? (isRight ? "#2f6b70" : "#f5efe2")};color:${m.color ?? (isRight ? "#ffffff" : "#1f1a16")};border:${opts.border ?? "2px solid #1f1a16"};`;
      b.textContent = m.text;
      containerEl.appendChild(b);
      bubbles.push(b);
      tl.from(b, { y: 14, opacity: 0, scale: 0.94, duration: 0.36, ease: "back.out(1.5)" }, start + idx * gap);
    });
    return bubbles;
  }

  // Seeded deterministic audio waveform bars (Short #1 & #5)
  function waveformBars(tl, containerEl, start, dur, opts = {}) {
    const rand = mulberry32(opts.seed ?? 99);
    const count = opts.count ?? 22;
    const color = opts.color ?? "#d9532f";
    const maxH = opts.maxHeight ?? 48;
    const wrap = document.createElement("div");
    wrap.style.cssText = `display:flex;align-items:center;gap:5px;height:${maxH}px;`;
    const bars = [];
    for (let i = 0; i < count; i++) {
      const b = document.createElement("div");
      const h = Math.round(10 + rand() * (maxH - 12));
      b.style.cssText = `width:6px;height:${h}px;border-radius:4px;background:${i % 3 === 0 ? (opts.accent ?? color) : color};transform-origin:center;`;
      wrap.appendChild(b);
      bars.push(b);
    }
    containerEl.appendChild(wrap);
    const step = 0.22;
    const reps = Math.max(1, Math.floor(dur / step));
    bars.forEach((b, idx) => {
      const targetScale = 0.32 + rand() * 0.88;
      tl.to(b, { scaleY: targetScale, duration: step, yoyo: true, repeat: reps, ease: "sine.inOut" }, start + (idx % 5) * 0.04);
    });
    return bars;
  }

  // Vertical commit / version timeline (Short #4)
  function verticalTimeline(tl, containerEl, items, start, opts = {}) {
    const lineColor = opts.lineColor ?? "#4f5d95";
    const cardBg = opts.cardBg ?? "#ffffff";
    const wrap = document.createElement("div");
    wrap.style.cssText = "position:relative;display:flex;flex-direction:column;gap:16px;padding-left:34px;width:100%;";
    const rail = document.createElement("div");
    rail.style.cssText = `position:absolute;left:10px;top:14px;bottom:14px;width:3px;background:${lineColor};opacity:0.4;transform-origin:top center;`;
    wrap.appendChild(rail);
    tl.from(rail, { scaleY: 0, duration: Math.max(0.5, items.length * 0.28), ease: "power2.out" }, start);

    items.forEach((it, idx) => {
      const row = document.createElement("div");
      row.style.cssText = `position:relative;background:${cardBg};border-radius:18px;padding:14px 18px;box-shadow:0 8px 24px rgba(27,26,38,0.07);display:flex;justify-content:space-between;align-items:center;`;
      const dot = document.createElement("span");
      dot.style.cssText = `position:absolute;left:-30px;top:50%;transform:translateY(-50%);width:14px;height:14px;border-radius:50%;background:${lineColor};border:3px solid #f3eefb;`;
      const left = document.createElement("div");
      left.innerHTML = `<div style="font-size:13px;font-weight:700;color:${lineColor};">${it.tag ?? ""}</div><div style="font-size:20px;font-weight:800;color:#1b1a26;">${it.title}</div>`;
      row.append(dot, left);
      if (it.badge) {
        const badge = document.createElement("span");
        badge.style.cssText = `font-size:13px;font-weight:800;padding:4px 10px;border-radius:999px;background:${lineColor};color:#ffffff;`;
        badge.textContent = it.badge;
        row.appendChild(badge);
      }
      wrap.appendChild(row);
      tl.from(row, { x: 20, opacity: 0, duration: 0.36, ease: "power3.out" }, start + idx * 0.26);
    });
    containerEl.appendChild(wrap);
  }

  // Hub-and-spoke collaboration network (Short #4)
  function hubSpokeNetwork(tl, svg, opts = {}) {
    const cx = opts.cx ?? 220, cy = opts.cy ?? 180, radius = opts.radius ?? 125;
    const nodeColors = opts.nodeColors ?? ["#c97e38", "#4f5d95", "#a8647c", "#4d7c66"];
    const lineColor = opts.lineColor ?? "#8c92ac";
    const angles = opts.angles ?? [-135, -45, 135, 45];
    const hubColor = opts.hubColor ?? "#2f539b";

    const lines = [];
    const nodes = [];
    angles.forEach((deg, idx) => {
      const rad = (deg * Math.PI) / 180;
      const nx = cx + Math.cos(rad) * radius;
      const ny = cy + Math.sin(rad) * radius;
      const ln = svgEl("line", { x1: cx, y1: cy, x2: nx, y2: ny, stroke: lineColor, "stroke-width": 2.5, "stroke-dasharray": "6 6", opacity: 0.8 });
      svg.appendChild(ln);
      lines.push(ln);

      const ng = svgEl("g");
      ng.appendChild(svgEl("rect", { x: nx - 28, y: ny - 28, width: 56, height: 56, rx: 16, fill: nodeColors[idx % nodeColors.length] }));
      ng.appendChild(svgEl("circle", { cx: nx, cy: ny - 7, r: 9, fill: "#ffffff" }));
      ng.appendChild(svgEl("path", { d: `M${nx - 14} ${ny + 16} Q${nx} ${ny + 3} ${nx + 14} ${ny + 16}`, fill: "none", stroke: "#ffffff", "stroke-width": 3.5, "stroke-linecap": "round" }));
      svg.appendChild(ng);
      nodes.push(ng);
    });

    const hub = svgEl("g");
    hub.appendChild(svgEl("rect", { x: cx - 38, y: cy - 38, width: 76, height: 76, rx: 20, fill: hubColor }));
    hub.appendChild(svgEl("circle", { cx: cx, cy: cy, r: 19, fill: "none", stroke: "#ffffff", "stroke-width": 3 }));
    hub.appendChild(svgEl("ellipse", { cx: cx, cy: cy, rx: 9, ry: 19, fill: "none", stroke: "#ffffff", "stroke-width": 2.5 }));
    hub.appendChild(svgEl("line", { x1: cx - 19, y1: cy, x2: cx + 19, y2: cy, stroke: "#ffffff", "stroke-width": 2.5 }));
    svg.appendChild(hub);

    const start = opts.start ?? 0.2;
    tl.from(hub, { scale: 0, transformOrigin: `${cx}px ${cy}px`, duration: 0.42, ease: "back.out(1.7)" }, start)
      .from(lines, { opacity: 0, duration: 0.4, stagger: 0.10 }, start + 0.22)
      .from(nodes, { scale: 0, opacity: 0, stagger: 0.12, duration: 0.36, ease: "back.out(1.8)" }, start + 0.34);
  }

  // Persistent micro-chrome HUD (kicker, segmented progress bar OR 1/N pill, handle, honesty footer)
  function createProgressHUD(stageEl, opts = {}) {
    const total = Math.max(1, opts.totalSteps ?? 5);
    const current = Math.max(1, Math.min(total, opts.currentStep ?? 1));
    const accent = opts.accent ?? "#d9532f";
    const textCol = opts.textColor ?? "#f4f1ec";
    const topY = opts.top ?? 28;
    const padX = opts.padX ?? 34;

    const hud = document.createElement("div");
    hud.className = "ariso-hud";
    hud.style.cssText = `position:absolute;left:0;right:0;top:${topY}px;padding:0 ${padX}px;display:flex;justify-content:space-between;align-items:center;pointer-events:none;z-index:40;`;

    const left = document.createElement("div");
    left.style.cssText = `display:flex;align-items:center;gap:10px;font-size:15px;font-weight:800;letter-spacing:0.08em;color:${textCol};opacity:0.9;`;
    if (opts.mode === "counter_badge") {
      left.innerHTML = `<span style="background:${accent};color:#fff;padding:4px 12px;border-radius:999px;font-size:14px;">${current}/${total}</span><span>${opts.kicker ?? ""}</span>`;
    } else {
      left.textContent = opts.kicker ?? "";
    }
    hud.appendChild(left);

    if (opts.mode !== "counter_badge") {
      const segs = document.createElement("div");
      segs.style.cssText = "display:flex;gap:6px;align-items:center;";
      for (let i = 1; i <= total; i++) {
        const pill = document.createElement("span");
        const isActive = i === current;
        const isDone = i < current;
        pill.style.cssText = `width:${isActive ? 28 : 16}px;height:6px;border-radius:999px;background:${isActive ? accent : (isDone ? accent : "rgba(255,255,255,0.28)")};opacity:${isDone ? 0.55 : 1};`;
        segs.appendChild(pill);
      }
      hud.appendChild(segs);
    } else if (opts.topicPill) {
      const tp = document.createElement("span");
      tp.style.cssText = `background:${opts.pillBg ?? "#1f1a16"};color:#fff;padding:6px 14px;border-radius:999px;font-size:13px;font-weight:800;`;
      tp.textContent = opts.topicPill;
      hud.appendChild(tp);
    }

    stageEl.appendChild(hud);

    if (opts.watermark || opts.disclaimer) {
      const foot = document.createElement("div");
      foot.style.cssText = `position:absolute;left:0;right:0;bottom:${opts.footerBottom ?? 22}px;text-align:center;font-size:13px;font-weight:700;letter-spacing:0.06em;color:${textCol};opacity:0.48;pointer-events:none;z-index:40;`;
      foot.textContent = opts.disclaimer || opts.watermark;
      stageEl.appendChild(foot);
    }
    return hud;
  }

  // Inject crisp hard-shadow Neo-Brutalist CSS (ZERO neon, ZERO fuzzy glow!)
  function injectNeoBrutalistCSS() {
    if (document.getElementById("ariso-nb-css")) return;
    const style = document.createElement("style");
    style.id = "ariso-nb-css";
    style.textContent = `
      .nb-card { background:#fffdf8; border:3px solid #1f1a16; border-radius:20px; box-shadow:6px 6px 0 #1f1a16; }
      .nb-pill { border:2.5px solid #1f1a16; border-radius:999px; box-shadow:4px 4px 0 #1f1a16; font-weight:800; }
      .nb-ticket { position:relative; background:#fffdf8; border:3px solid #1f1a16; border-radius:18px; box-shadow:6px 6px 0 #1f1a16; }
      .nb-ticket::before { content:""; position:absolute; top:16px; left:16px; width:14px; height:14px; border-radius:50%; border:2.5px solid #1f1a16; background:#fdf6e7; }
      .nb-burst { background:#d8a33a; color:#1f1a16; border:3px solid #1f1a16; box-shadow:4px 4px 0 #1f1a16; font-weight:900; transform:rotate(-6deg); }
      .ariso-dots-bg { background-image: radial-gradient(rgba(31,26,22,0.14) 2px, transparent 2px); background-size: 26px 26px; }
    `;
    document.head.appendChild(style);
  }

  window.ARISOLib = {
    // v3.0 core
    mulberry32,
    svgEl,
    createRiggedCharacter,
    pathDraw,
    morphShape,
    spawnParticles,
    barChart,
    uiClick,
    // v3.0.1 short-form reference primitives
    toBanglaDigits,
    countUp,
    typewriterPrompt,
    kineticBlurWords,
    slashMythPill,
    replacementSlashGrid,
    workflowCardPair,
    horizontalBarChart,
    typingDots,
    chatBubbleSequence,
    waveformBars,
    verticalTimeline,
    hubSpokeNetwork,
    createProgressHUD,
    injectNeoBrutalistCSS,
  };
})();
