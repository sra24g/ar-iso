# Verified Engines, Skills & Licensing

| Project | Version / Source | License | Role in AR-ISO | Verification Notes |
| --- | --- | --- | --- | --- |
| HyperFrames | `0.10.62` (`heygen-com/hyperframes`) | Apache-2.0 | Primary 2D HTML/CSS/SVG/GSAP engine | Verified via `npx --yes hyperframes@0.10.62 --version`. Built-in skills: `hyperframes`, `hyperframes-registry`, `media-use`, `reverse-any-video` (Pro/cloud features require HeyGen account). |
| Remotion Antigravity Plugin | `remotion-dev/antigravity-plugin` | Free `<=3` team; paid `4+` | Secondary React/TS video engine | Cached 14 official Remotion reference modules under `remotion-video/references/`. `agy plugin install` hit a Windows directory rename lock; retry when unlocked. |
| Motion Design Skill | `haidrrrry/claude-remotion-skill` | MIT | Motion craft rules | Adapted into `references/motion_design_rules.md` for Antigravity/HyperFrames/Remotion. |
| FFmpeg / FFprobe | `9.0.2-full_build` | LGPL/GPL | Assembly, audio, `-14 LUFS`, QA | Installed via WinGet (`Gyan.FFmpeg`). |
| CS Computer Skill | `2.2.0` | Existing plugin | Desktop & GUI automation | Verified via `cs_get_status(compact=true)`. |
