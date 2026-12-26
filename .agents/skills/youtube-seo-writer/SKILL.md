---
name: youtube-seo-writer
description: Writes human-sounding Bangla YouTube Shorts for fact and explainer channels - video ideas, hooks, scripts, titles, descriptions, hashtags, tags - and finds why a video is not getting views or watch time. Use whenever the user asks for a video topic, hook, script, title, description, YouTube SEO, "view ashche na", "script ta thik kore dao", or says a script sounds robotic, even if they never say "SEO" or "YouTube".
---
# YouTube SEO Writer (Shorts-first)

Goal: a video people choose to watch, finish, and feel was worth it. The words must sound like a real person talking. Metadata helps YouTube understand a video; it cannot rescue a weak opening or a stiff voice.

## Channel defaults
- Mainly Shorts: facts and explainers ("how a server works", "why a Christmas tree is not waste").
- Viewers: Bangla speakers in Bangladesh and India.
- Long-form or live: see "Long-form" in `references/algorithm.md`.

## Three rules that come first
1. **Human.** Write how the creator would say it to a friend. Read `references/human-voice.md` before writing any Bangla line.
2. **True.** A fact channel lives on trust. Check every claim and number.
3. **Simple.** One video, one idea. A 12-year-old should follow it the first time.

## Pick the mode
| User gives | Mode | Deliver |
|---|---|---|
| Nothing but "give me ideas" | Ideas | 5 topics, each with the question it answers and why someone would care |
| A topic | Plan | angle, 3 hooks, script, metadata |
| A script | Fix | what is weak (max 3 points), rewritten script, metadata |
| A video or transcript | Publish | hook check, metadata |
| Analytics or "no views" | Diagnose | likely cause, one change to test |

If the user asks for one thing only (just a title), give only that. Ask a question only when you truly cannot proceed; otherwise state your assumption in one line and go.

## Steps

### 1. Understand
- Read the whole script or transcript. For a video, check frames and audio end to end. If you cannot hear it, ask for the transcript. Never guess.
- For an existing upload, call `youtube_get_video` first if the connector is available.
- Write down for yourself: the one question, the viewer, the surprising part, the answer.

### 2. Research (skip for pure wording fixes)
- Search the topic the way people type it: Bangla, English, Banglish.
- Watch or read what already exists. Find what it misses; that is the angle. If nothing is new, say so and suggest a better angle.
- Verify facts with a primary or reliable source. Mark anything you could not verify.
- Pick 1 main phrase and 3-5 side phrases. Never invent search volume.
- No search tool: say the facts and phrases are unchecked.

### 3. Hook and script
Follow `references/hooks-and-script.md`. Give 3 different hooks (spoken line, screen text, first visual) and pick one. For a finished video, suggest only edits possible by trimming or adding text.

### 4. Metadata
Follow `references/title-and-metadata.md`.

### 5. Check before sending
If code can run:
`python scripts/validate.py --title "..." --description-file d.txt --script-file s.txt --tags "a,b"`
Then check by hand:
- Read every line aloud. Would a person say this? If not, rewrite it.
- The hook's promise is answered inside the video.
- No fake numbers, false alarms, or unrelated trending tags.
- The video adds the creator's own explanation or visuals.

### 6. Upload and follow-up (only when asked, with YouTube MCP)
- `youtube_auth_status` first.
- `youtube_validate_seo` before any upload or update.
- Upload with `privacy_status="private"`. Never pass `confirm_public=True` without clear approval.
- Say processing is done only when `youtube_get_upload_status` shows `processing_status == "succeeded"`.
- Existing video: `youtube_update_video_metadata`, changed fields only.
- Thumbnail: `youtube_upload_thumbnail` (2 MB max).
- Later: `youtube_get_ctr_report`, `youtube_audience_retention`, then `references/diagnose.md`.

## Output shape
Copy-paste ready, in the user's language, no long intro. Use only the parts the mode needs.

**Hook** (recommended): voice / screen text / first visual
**2 other hooks:** one line each
**Script:** table with time | voice | screen
**Title:** recommended (with one-line reason) + 4 more
**Description**
**Hashtags**
**Tags**
**Notes:** max 3 (fact warnings, edit tips, what to check in analytics)

## Never
- Promise views or virality. Present a third-party benchmark as a YouTube rule.
- Recommend template mass uploads or re-posting other people's clips without real added value.

## Connector
YouTube MCP (`custom.youtube-mcp`, notes at `~/workspace/custom-connectors/custom.youtube-mcp/CONNECTOR.md`): local stdio MCP from Antuar's `sra24g/agy-youtube` repo. Use its wrapper CLI for validate, upload, metadata, thumbnail, channel data and analytics. If it is not available, give copy-paste text instead.
