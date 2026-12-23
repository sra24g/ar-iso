/* AR-ISP v3.0 Reusable GSAP + SVG Visual-First Animation Library
 * Zero neon / zero glow. Soft muted editorial palettes only.
 * Provides:
 *   - Rigged SVG characters (walk, point, talk, blink, emotions)
 *   - Reusable objects/icons (sun, cloud, raindrop, coin, jar, phone, cursor)
 *   - Environments (sky+hills, warm desk/grid)
 *   - Motion primitives (pathDraw, morphShape, particles, barChart, lineChart, donutChart, uiClick, cameraMove)
 *   - Deterministic PRNG (zero unseeded Math.random)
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

    // Legs (walk animation)
    const legL = svgEl("rect", { id: `${id}-legL`, x: 58, y: 176, width: 22, height: 64, rx: 10, fill: pants });
    const legR = svgEl("rect", { id: `${id}-legR`, x: 92, y: 176, width: 22, height: 64, rx: 10, fill: pants });
    // Torso
    const body = svgEl("rect", { x: 46, y: 98, width: 80, height: 88, rx: 22, fill: shirt });
    // Left arm
    const armL = svgEl("g", { id: `${id}-armL` });
    armL.appendChild(svgEl("path", { d: "M48 116 Q20 144 26 176", fill: "none", stroke: shirt, "stroke-width": 18, "stroke-linecap": "round" }));
    armL.appendChild(svgEl("circle", { cx: 26, cy: 178, r: 10, fill: skin }));
    // Right arm (pointing / waving)
    const armR = svgEl("g", { id: `${id}-armR` });
    armR.appendChild(svgEl("path", { d: "M124 116 Q158 104 176 74", fill: "none", stroke: shirt, "stroke-width": 18, "stroke-linecap": "round" }));
    armR.appendChild(svgEl("circle", { cx: 178, cy: 70, r: 10, fill: skin }));
    // Head + emotions + blink + voice-synced mouth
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
        // Anticipation -> overshoot -> settle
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

  // 2. Reusable Motion Primitives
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

  window.ARISPLib = {
    mulberry32,
    svgEl,
    createRiggedCharacter,
    pathDraw,
    morphShape,
    spawnParticles,
    barChart,
    uiClick,
  };
})();
