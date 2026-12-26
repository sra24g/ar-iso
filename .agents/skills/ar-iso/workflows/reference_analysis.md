# Workflow: Reference Video Style Analysis

Convert a local reference video or remote YouTube URL into an original AR-ISO 2D motion-graphics specification without copying copyrighted assets, characters, footage, or music.

## Command

```powershell
# Local video file (full FFprobe metadata + scene-cut rhythm)
python core/reference_analyzer.py path/to/reference.mp4 --out projects/<project_id>/reference_spec.json

# Remote URL (honest metadata-only inspection via yt-dlp)
python core/reference_analyzer.py "https://www.youtube.com/watch?v=VIDEO_ID" --out projects/<project_id>/reference_spec.json
```

## What It Extracts

1. **Local Video (`full_visual_access: true`):**
   - Duration, resolution, frame rate, and codec via `ffprobe`.
   - Scene-cut rhythm via FFmpeg `select='gt(scene,0.32)'` filter.
   - Optional representative keyframes extracted for manual/agent visual review:
     ```powershell
     ffmpeg -y -i path/to/reference.mp4 -vf "fps=0.5,scale=640:-1" renders/ref_frames/ref_%03d.jpg
     ```
2. **Remote URL (`full_visual_access: false`):**
   - Title, channel, duration, and description excerpt via `yt-dlp --dump-single-json --skip-download`.
   - Never claims to have inspected video frames or audio when only metadata is retrieved.

## Mapping to AR-ISO Production Modes

| Detected Style Cue | AR-ISO Mode | Suggested Transitions |
| --- | --- | --- |
| SaaS, product launch, UI cards, dashboard | `saas-ui` | `slide` + `wipe` |
| AI, tech, cyber, neural, dark HUD | `dark-tech` | `zoom` + `wipe` |
| Documentary, history, editorial, cartoon | `vector-documentary` | `wipe` + `slide` |
| Bangla, Bengali, `বাংলা`, educational lesson | `bangla-explainer` | `slide` + `zoom` |

## Safety & Originality Rules

- Do not reuse copyrighted characters, logos, music, or footage directly.
- Rebuild high-level pacing, palette mood, typography hierarchy, and transition grammar with original AR-ISO templates.
- Verify font shaping for Bangla before finalizing (`Hind Siliguri` / `Noto Sans Bengali` via Chromium HarfBuzz).
