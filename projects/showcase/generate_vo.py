"""AR-ISP Showcase Voiceover Generator (free edge-tts with WordBoundary sync + script comparison)."""
from __future__ import annotations

import asyncio
import json
import re
from pathlib import Path
from typing import Any

import edge_tts

SCRIPTS: dict[str, dict[str, Any]] = {
    "01_rain_16x9": {
        "lang": "bn",
        "voice": "bn-IN-TanishaaNeural",
        "rate": "+6%",
        "text": "আকাশ থেকে বৃষ্টি কীভাবে পড়ে? সূর্যের তাপে সাগরের পানি বাষ্প হয়ে উপরে ওঠে। ঠান্ডা বাতাসে সেই বাষ্প মেঘ তৈরি করে। মেঘ ভারী হলে জলকণা বৃষ্টি হয়ে ফিরে আসে। প্রকৃতির এই চক্রেই চলে আমাদের পৃথিবী।",
    },
    "02_money_9x16": {
        "lang": "bn",
        "voice": "bn-BD-PradeepNeural",
        "rate": "+8%",
        "text": "প্রতি মাসে টাকা জমানোর তিনটি সহজ অভ্যাস! এক, আয়ের আগেই সঞ্চয় আলাদা করুন। দুই, ছোট দৈনন্দিন খরচ লিখে রাখুন। তিন, অপ্রয়োজনীয় কেনাকাটায় একদিন অপেক্ষা করুন। আজই শুরু করুন নিজের সঞ্চয়।",
    },
    "03_saas_app_16x9": {
        "lang": "en",
        "voice": "en-US-AndrewNeural",
        "rate": "+6%",
        "text": "Tired of juggling five messy apps every morning? Meet FlowDesk, a sample workspace built for speed. Click once to organize tasks, track timelines, and launch campaigns. Preview live updates with smart zoom insights. Try the sample FlowDesk demo today.",
    },
    "04_ai_learns_16x9": {
        "lang": "en",
        "voice": "en-US-AriaNeural",
        "rate": "+6%",
        "text": "How does an AI actually learn from data? Information enters through input nodes and flows across weighted connections. The network predicts an answer, measures the error, and adjusts every weight. Repeat that cycle thousands of times, and patterns emerge. Explore how intelligence scales.",
    },
    "05_1952_doc_16x9": {
        "lang": "en",
        "voice": "en-US-AndrewNeural",
        "rate": "+18%",
        "text": "February nineteen fifty two, Dhaka. Section one forty four fell as students marched on February twenty first. Police firing killed Barkat, Rafiq, Jabbar, injured Salam, then Shafiur on February twenty second. Bengali gained state status in nineteen fifty six, UNESCO honored it in nineteen ninety nine.",
    },
    "06_food_promo_9x16": {
        "lang": "en",
        "voice": "en-US-AriaNeural",
        "rate": "+8%",
        "text": "Craving bold spices tonight? Welcome to Saffron Table, a sample kitchen concept. Savor smoky slow-cooked biryani, crisp artisan burgers, and hot spiced chai. Freshly illustrated dishes with sample pricing only. Order your sample combo this evening.",
    },
    "07_data_story_16x9": {
        "lang": "en",
        "voice": "en-US-AndrewNeural",
        "rate": "+5%",
        "text": "Numbers tell a clearer story when they move. Using sample data only, digital adoption rose across three key quarters. Bar metrics climb to ninety two, line trends curve upward, and mobile leads the donut share at fifty eight percent. Turn raw tables into clear visuals.",
    },
    "08_bangla_course_9x16": {
        "lang": "bn",
        "voice": "bn-IN-TanishaaNeural",
        "rate": "+8%",
        "text": "নতুন দক্ষতা শিখতে চান? এই নমুনা বাংলা কোর্সে পাচ্ছেন সহজ পাঠ, বাস্তব প্রজেক্ট, আর সরাসরি গাইডলাইন। তিন, দুই, এক, শুরু হচ্ছে নতুন ব্যাচ। আজই আসন নিশ্চিত করুন।",
    },
    "09_password_16x9": {
        "lang": "en",
        "voice": "en-US-AriaNeural",
        "rate": "+14%",
        "text": "One weak password risks everything. First, use twelve or more characters. Second, mix uppercase, lowercase, numbers, and symbols. Third, skip names and birthdays. Fourth, enable two factor authentication. Stay safe online today.",
    },
    "10_event_9x16": {
        "lang": "en",
        "voice": "en-US-AndrewNeural",
        "rate": "+12%",
        "text": "Ready for the brightest night of sound? PulseFest twenty twenty seven is a sample creative teaser. Lights flash, beats drop, creators unite across three stages. Save the date for this sample event and feel the energy live.",
    },
}


def _norm_tok(s: str) -> str:
    return re.sub(r"[^\w\u0980-\u09FF]+", "", s).lower()


def align_words_to_script(raw_words: list[dict[str, Any]], script_text: str) -> tuple[list[dict[str, Any]], int]:
    """Compare recognized/TTS boundary words against the authoritative script and correct mismatches."""
    script_toks = script_text.split()
    corrections = 0
    if len(raw_words) == len(script_toks):
        aligned = []
        for rw, st in zip(raw_words, script_toks):
            if _norm_tok(rw["word"]) != _norm_tok(st):
                corrections += 1
            aligned.append({"word": st, "start": rw["start"], "end": rw["end"]})
        return aligned, corrections
    # If lengths differ slightly (punctuation / Bengali splitting), keep timings & map proportionally
    if not raw_words:
        return [], 0
    t0, t1 = raw_words[0]["start"], raw_words[-1]["end"]
    step = (t1 - t0) / max(1, len(script_toks))
    aligned = []
    for i, st in enumerate(script_toks):
        if i < len(raw_words) and _norm_tok(raw_words[i]["word"]) == _norm_tok(st):
            aligned.append({"word": st, "start": raw_words[i]["start"], "end": raw_words[i]["end"]})
        else:
            corrections += 1
            aligned.append({"word": st, "start": round(t0 + i * step, 3), "end": round(t0 + (i + 1) * step, 3)})
    return aligned, corrections


async def synth_one(vid_id: str, cfg: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    mp3_path = out_dir / "vo.mp3"
    words_path = out_dir / "vo.words.json"

    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(cfg["text"], voice=cfg["voice"], rate=cfg["rate"], boundary="WordBoundary")
            raw_words = []
            with mp3_path.open("wb") as f:
                async for chunk in comm.stream():
                    ctype = chunk.get("type")
                    if ctype == "audio":
                        f.write(chunk["data"])
                    elif ctype == "WordBoundary":
                        start_s = round(chunk["offset"] / 10_000_000.0, 3)
                        dur_s = max(0.08, round(chunk["duration"] / 10_000_000.0, 3))
                        raw_words.append({"word": chunk["text"], "start": start_s, "end": round(start_s + dur_s, 3)})
            if raw_words and mp3_path.stat().st_size > 2000:
                break
        except Exception as e:
            if attempt == 2:
                raise
            print(f"RETRY {vid_id} attempt {attempt+1}: {e}", flush=True)
            await asyncio.sleep(1.5)
    await asyncio.sleep(0.4)

    aligned, corrections = align_words_to_script(raw_words, cfg["text"])
    payload = {
        "video_id": vid_id,
        "engine": "edge-tts (free neural TTS WordBoundary)",
        "voice": cfg["voice"],
        "language": cfg["lang"],
        "script": cfg["text"],
        "raw_word_count": len(raw_words),
        "aligned_word_count": len(aligned),
        "corrections_applied": corrections,
        "words": aligned,
        "segments": [{"start": aligned[0]["start"], "end": aligned[-1]["end"], "text": cfg["text"]}] if aligned else [],
    }
    words_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    dur = aligned[-1]["end"] if aligned else 0.0
    print(f"VO_OK {vid_id} | voice={cfg['voice']} | words={len(aligned)} | fixes={corrections} | last_s={dur:.2f}")
    return payload


async def main() -> None:
    root = Path(__file__).resolve().parent
    for vid_id, cfg in SCRIPTS.items():
        await synth_one(vid_id, cfg, root / vid_id)


if __name__ == "__main__":
    asyncio.run(main())
