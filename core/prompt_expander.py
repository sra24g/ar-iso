"""AR-ISP v3.0 Mandatory Prompt Expansion Engine.

Turns a short or vague prompt (e.g., "rain video", "টাকা জমানো নিয়ে reel", "app er ad")
into a structured visual-first production brief:
  - Auto-detected topic, audience, language (bn/en), format (16:9 / 9:16), palette, voice
  - Complete narration script (numbers/years shown as digits)
  - Storyboard & shot list (every scene has <= 8 on-screen words, zero text-only scenes, >= 3 moving layers)
  - Sensible defaults stated explicitly; asks at most 1 optional question
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def _detect_language(prompt: str) -> str:
    if re.search(r"[\u0980-\u09FF]", prompt):
        return "bn"
    banglish_hints = ("taka", "jomano", "kivabe", "bhasha", "brishti", "bangla", "shuru", "korbo", "niye", "er ")
    low = prompt.lower()
    if any(h in low for h in banglish_hints):
        # Keep English VO for pure Banglish unless Bangla script is used — document default clearly
        return "en"
    return "en"


def _detect_format(prompt: str) -> str:
    low = prompt.lower()
    if any(k in low for k in ("reel", "short", "shorts", "vertical", "tiktok", "9:16", "story")):
        return "9:16"
    return "16:9"


def _detect_topic(prompt: str) -> str:
    low = prompt.lower()
    if any(k in low for k in ("rain", "water", "cloud", "বৃষ্টি", "জলচক্র", "brishti")):
        return "rain_water_cycle"
    if any(k in low for k in ("টাকা", "জমানো", "সঞ্চয়", "money", "save", "saving", "budget", "taka")):
        return "money_saving_habits"
    if any(k in low for k in ("app", "saas", "software", "launch", "workspace", "product")):
        return "saas_app_promo"
    if any(k in low for k in ("ai", "tech", "neural", "data", "code")):
        return "tech_explainer"
    return "general_explainer"


def expand_prompt(prompt: str, out_json: Path | None = None) -> dict[str, Any]:
    """Expand a vague user request into a visual-first AR-ISP v3.0 production plan."""
    lang = _detect_language(prompt)
    fmt = _detect_format(prompt)
    topic = _detect_topic(prompt)
    res = [1080, 1920] if fmt == "9:16" else [1920, 1080]

    presets = {
        "rain_water_cycle": {
            "audience": "Students & curious general viewers",
            "palette": "editorial_rain",
            "voice": "bn-IN-TanishaaNeural" if lang == "bn" else "en-US-AriaNeural",
            "script": (
                "সূর্যের তাপে সাগরের পানি বাষ্প হয়ে ওঠে। সেই বাষ্প ঠান্ডা হয়ে মেঘ তৈরি করে। মেঘ ভারী হলে বৃষ্টি ঝরে মাটিতে পড়ে। এভাবেই প্রকৃতির জলচক্র চলে।"
                if lang == "bn"
                else "Sunlight warms the ocean and lifts water vapor into the sky. Cool air gathers that vapor into drifting clouds. Heavy droplets fall as rain to feed rivers and hills. The water cycle keeps running every day."
            ),
            "scenes": [
                {"id": "s1", "title": "Sun heats ocean", "on_screen_words": "Sun heats water", "visual": "Animated sun rays, rippling ocean waves, rising vapor arrows", "transition": "none", "layers": ["bg:sky_hills", "subject:ocean_sun", "detail:vapor_particles"]},
                {"id": "s2", "title": "Evaporation rises", "on_screen_words": "Vapor rises upward", "visual": "Vapor ribbons climbing along curved SVG path toward cool sky", "transition": "slide", "layers": ["bg:sky_gradient", "subject:vapor_ribbons", "detail:floating_droplets"]},
                {"id": "s3", "title": "Clouds condense", "on_screen_words": "Clouds form above", "visual": "Puffing cloud morphing bigger and darker with drifting mist", "transition": "wipe", "layers": ["bg:sky_hills", "subject:morphing_cloud", "detail:wind_streaks"]},
                {"id": "s4", "title": "Rain falls", "on_screen_words": "Rain feeds earth", "visual": "Falling raindrop particles, puddle ripples, cycle loop arrow", "transition": "zoom", "layers": ["bg:sky_hills", "subject:rain_cloud_ground", "detail:splash_ripples"]},
            ],
        },
        "money_saving_habits": {
            "audience": "Young adults & earners on social media",
            "palette": "warm_savings",
            "voice": "bn-BD-PradeepNeural" if lang == "bn" else "en-US-AndrewNeural",
            "script": (
                "প্রতি মাসে টাকা জমানোর ৩টি সহজ নিয়ম। ১, আয়ের আগেই ২০% আলাদা রাখুন। ২, প্রতিদিনের ছোট খরচ লিখে রাখুন। ৩, অপ্রয়োজনীয় কেনার আগে ১ দিন ভাবুন। আজই শুরু করুন সঞ্চয়।"
                if lang == "bn"
                else "3 simple rules to save money every month. 1, pay yourself first and set aside 20%. 2, track small daily expenses. 3, wait 24 hours before impulse buys. Start saving today."
            ),
            "scenes": [
                {"id": "s1", "title": "Hook with jar", "on_screen_words": "3 সঞ্চয় নিয়ম" if lang == "bn" else "3 saving habits", "visual": "Animated glass jar, bouncing gold coins, waving rigged character", "transition": "none", "layers": ["bg:warm_grid", "subject:coin_jar_char", "detail:falling_coins"]},
                {"id": "s2", "title": "Rule 1: 20% first", "on_screen_words": "1. ২০% আগেই রাখুন" if lang == "bn" else "1. Save 20% first", "visual": "Coins splitting from paycheck envelope straight into savings jar", "transition": "slide", "layers": ["bg:warm_grid", "subject:envelope_to_jar", "detail:coin_arcs"]},
                {"id": "s3", "title": "Rule 2: Track costs", "on_screen_words": "2. খরচ লিখে রাখুন" if lang == "bn" else "2. Track daily spend", "visual": "Notebook checklist + rising olive bar chart with axis labels (Sample Data)", "transition": "wipe", "layers": ["bg:warm_grid", "subject:ledger_chart", "detail:check_ticks"]},
                {"id": "s4", "title": "Rule 3: Wait 1 day", "on_screen_words": "3. ১ দিন অপেক্ষা" if lang == "bn" else "3. Wait 24 hours", "visual": "Clock hand sweeping 24h while shopping cart pauses, jar grows full", "transition": "zoom", "layers": ["bg:warm_grid", "subject:clock_jar_char", "detail:coin_sparkles"]},
            ],
        },
        "saas_app_promo": {
            "audience": "Founders, creators & busy teams",
            "palette": "slate_app",
            "voice": "en-US-AndrewNeural",
            "script": "Too many apps slow your team down. Meet TaskFlow, a sample workspace app. Click once to sort every project card. Watch progress bars jump with live sample stats. Try the sample demo today.",
            "scenes": [
                {"id": "s1", "title": "Clutter hook", "on_screen_words": "5 apps slow teams", "visual": "Five messy floating app windows wobbling around stressed character", "transition": "none", "layers": ["bg:muted_grid", "subject:messy_windows", "detail:alert_dots"]},
                {"id": "s2", "title": "Single workspace click", "on_screen_words": "1 workspace · TaskFlow", "visual": "Animated cursor glides onto Sort button, clicks with overshoot ripple", "transition": "slide", "layers": ["bg:muted_grid", "subject:app_ui_cursor", "detail:click_ripple"]},
                {"id": "s3", "title": "Sample stats chart", "on_screen_words": "Sample data · 38% faster", "visual": "Labeled bar chart (Sample Data) rising cleanly as character points", "transition": "wipe", "layers": ["bg:muted_grid", "subject:chart_character", "detail:data_ticks"]},
                {"id": "s4", "title": "CTA mockup", "on_screen_words": "Try TaskFlow sample", "visual": "Phone & laptop mockups slide together with pulsing button", "transition": "zoom", "layers": ["bg:muted_grid", "subject:device_mockups", "detail:floating_shapes"]},
            ],
        },
    }

    chosen = presets.get(topic, presets["saas_app_promo"])
    plan = {
        "prompt": prompt,
        "detected": {
            "topic": topic,
            "audience": chosen["audience"],
            "language": lang,
            "format": fmt,
            "resolution": res,
            "fps": 30,
            "palette": chosen["palette"],
            "voice": chosen["voice"],
            "sample_data_labeled": True,
            "neon_colors_allowed": False,
        },
        "defaults_stated": [
            f"Language defaulted to '{lang}' based on prompt text.",
            f"Format defaulted to '{fmt}' ({res[0]}x{res[1]} @ 30fps).",
            f"Palette set to muted editorial '{chosen['palette']}' (zero neon/glow).",
            "Max 8 on-screen words per scene (subtitles excluded), 3+ moving layers per scene.",
        ],
        "clarifying_question_if_needed": "Do you have a real brand name or custom voiceover file to replace the sample defaults?",
        "script": chosen["script"],
        "storyboard": chosen["scenes"],
    }

    # Verify visual-first word limit
    for sc in plan["storyboard"]:
        wc = len(sc["on_screen_words"].split())
        if wc > 8:
            raise ValueError(f"Scene {sc['id']} exceeds 8 on-screen words ({wc}): {sc['on_screen_words']}")

    if out_json:
        out_json.parent.mkdir(parents=True, exist_ok=True)
        out_json.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    return plan


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="AR-ISP v3.0 Prompt Expander")
    p.add_argument("prompt")
    p.add_argument("--out", default=None)
    args = p.parse_args()
    print(json.dumps(expand_prompt(args.prompt, Path(args.out) if args.out else None), indent=2, ensure_ascii=False))
