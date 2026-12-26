# Edit for understanding

## Before animating

Write one sentence describing what the viewer should understand or do after watching. Keep the user's language, audience, duration and aspect ratio. When a reference is supplied, examine its shot lengths, contrast, text density and sound cues. Describe which choices fit this brief. Build original artwork and wording.

Read the expanded plan. Check that every line answers the actual prompt. Replace example brands, placeholder claims and unrelated demo copy. For an unfamiliar topic write a new script and storyboard. The planner is a draft. Rendering a bundled template does not apply the plan. For a custom video create a project composition in projects/<id>/index.html, resolve its local assets and use --template with that file. The stock runtime maps three timed scenes. Map additional beats inside those scenes or implement and test the extra timing logic.

## Build a shot list

For every beat record start, end, spoken phrase, focal object, change the viewer will see, cut motivation and sound cue. Mark sources for numbers and label illustrative data. Read the narration aloud before locking timings. Leave enough time to follow the action without sound.

- Start with the result, a specific question or a visible problem in the first second. Show the subject immediately. Skip generic logo holds and empty fades.
- Demonstrate one change per beat. For example, show a cursor selecting a row, the chart responding and the relevant value settling. Preserve the object's position across the cut so viewers can follow it.
- Alternate overview, close detail and result when scale matters. Use a straight cut for a new idea, a match cut for continuity or a short wipe for a comparison. Use zoom only to clarify a detail. Avoid a repeated camera push, bounce or blur on every shot.
- Stagger related entrances by roughly 60–120 ms. Give essential information a stable reading hold after motion. Use smooth acceleration and deceleration. Keep peripheral motion quieter than the subject.
- End on the demonstrated result. Hold the last readable frame for about a second. Use a CTA only when the brief needs one. Never cut a spoken word or end on a half-drawn object.

## Bengali and mobile typography

Use natural spoken Bangla. Prefer “কথার তালে ছবি বদলান” over abstract labels. Use Hind Siliguri or Noto Sans Bengali, preserve conjuncts and vowel marks and animate whole words. Keep product versions and commands intact. Match the user's numeral convention. Check line breaks, diacritics and spacing in the actual render.

At 1080×1920 reserve about 200 px at the top and 350 px at the bottom for platform controls. Leave side margins and extra space near right-side buttons. Keep the subject, labels and subtitles separate. Use one dominant headline, at most two lines of captions and one emphasis color. Test at phone size. Shorten text before shrinking it.

Time captions against the supplied word timestamps. Keep phrases together across short pauses. Highlight the spoken word without moving its neighbors. When only segment timings exist, disclose approximate sync. If no voice is supplied, never claim narration or lip sync. Keep music and cues below speech, listen for clicks and leave headroom. Use sound only when it reinforces an action.

## Before delivery

1. Render --preview at 360p or 540p with the intended aspect. Inspect the opening, each settled shot, both sides of cuts and the final frame. Scrub for flash frames, overlaps, layout shifts and clipped edges. Check once muted for comprehension and once with sound for timing.
2. Compare the result against the shot list. Check real data, labels, Bengali spelling, subtitle timing and readability. Fix specific problems and render again. Avoid retries with identical inputs.
3. Use a distinct final ID, requested resolution and source-appropriate fps. For crisp text use CRF 18 by default. Review projects/<id>/quality_gate.json, render_meta.json and actual exported frames. Markers describe structure and cannot prove effective motion. Automated checks alone cannot judge storytelling.
4. Deliver only the approved version. State dimensions, duration, fps, audio status and unverified items. If a check fails, keep the diagnostic render separate and explain the issue. Never present a stock demo as a custom edit.
