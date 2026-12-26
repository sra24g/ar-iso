# Mandatory Workflow: Prompt Expansion (Short / Vague Requests)

Before writing any HTML/CSS/SVG/GSAP code for a short or vague prompt (e.g., `"rain video"`, `"টাকা জমানো নিয়ে reel"`, `"app er ad"`), ALWAYS expand it into a visual-first production brief using `core/prompt_expander.py`.

## Command

```powershell
python core/prompt_expander.py "rain video" --out projects/my_video/plan.json
```

## Script handoff

Read [Script Writing Pro](../script_writing_pro.md) for the narrative pass. Use the generated script brief and replace preset sample copy with a reviewed script before generating audio. Keep the first-frame text separate from the narration. Script-only requests use the writing guide directly.

## Required Steps

1. **Auto-detect:** topic, audience, language (`bn` / `en`), format (`reel`/`short` → `9:16`, default `16:9`), muted editorial palette, and TTS voice.
2. **State sensible defaults explicitly** and ask **at most one** optional clarifying question (do not block production).
3. **Write before coding:**
   - Narration script (use **digits** for years and numbers: `1952`, `3`, `20%`, `24`).
   - Storyboard & shot list where **every scene shows cause-and-effect animation**.
   - **Max 8 on-screen words per scene** (subtitles excluded).
   - **Zero text-only scenes** (including hook & ending).
   - **At least 3 moving layers** (`data-layer="bg"`, `data-layer="subject"`, `data-layer="detail"`).
4. **Enforce Color Rule:** Soft, muted editorial palettes ONLY (`cream`, `navy`, `terracotta`, `olive`, `mustard`, `charcoal`, `slate blue`). **Zero neon or glow effects.**
5. **Run Quality Gate** (`core/quality_gate.py`) before delivering — max 3 repair retries, then report remaining issues honestly.
