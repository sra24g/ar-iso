"""AR-ISO v3.0.1 Mandatory Prompt Expansion Engine.

Turns a short or vague prompt (e.g., "rain video", "টাকা জমানো নিয়ে reel", "app er ad")
into a structured visual-first production brief:
  - Auto-detected topic, audience, language (bn/en), format (16:9 / 9:16), archetype, palette, caption style, fps, voice
  - Complete narration script (numbers/years shown as digits)
  - Storyboard & shot list (every scene has <= 8 on-screen headline words, zero text-only scenes, >= 3 moving layers)
  - Micro-SFX & recap/CTA end-card plan
  - Sensible defaults stated explicitly; asks at most 1 optional question
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def _detect_language(prompt: str) -> str:
    if re.search(r"\b(?:english|ingreji|inglish)\b|ইংরেজি|ইংরেজী|ইংলিশ", prompt, re.I):
        return "en"
    return "bn"


def _script_brief(prompt: str, lang: str) -> dict[str, Any]:
    numbers = prompt.translate(str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789"))
    length = re.search(r"(?<![\d.])(\d+)\s*[- ]?(?:seconds?\b|secs?\b|s\b|সেকেন্ড|minutes?\b|mins?\b|মিনিট)", numbers, re.I)
    seconds = 30
    if length:
        seconds = int(length[1]) * (60 if re.search("min|মিনিট", length[0], re.I) else 1)
    targets = {"bn": {15:[28,32],30:[55,65],45:[85,95],60:[115,130]},
               "en": {15:[35,40],30:[65,75],45:[100,110],60:[135,150]}}
    return {"guide":"script_writing_pro.md", "language":lang, "duration_seconds":seconds,
            "target_words":targets[lang].get(seconds), "review_before_tts":True,
            "beats":["hook", "stakes", "turn", "action", "question"]}


def _detect_format(prompt: str) -> str:
    low = prompt.lower()
    if "16:9" in low or "landscape" in low or "horizontal" in low:
        return "16:9"
    if re.search(r"\b(script|hooks?|voice[- ]?over)\b|স্ক্রিপ্ট|হুক|ভয়েসওভার", low):
        return "9:16"
    if re.search(r"\b(reels?|shorts?|vertical|tiktok|9:16|story)\b|রিল|শর্টস", low):
        return "9:16"
    return "16:9"


def _detect_topic(prompt: str) -> str:
    low = prompt.lower()
    if re.search(r"\b(rain|water cycle|rainfall|brishti)\b|বৃষ্টি|জলচক্র", low):
        return "rain_water_cycle"
    if any(k in low for k in ("টাকা", "জমানো", "সঞ্চয়", "money", "save", "saving", "budget", "taka")):
        return "money_saving_habits"
    if re.search(r"\b(apps?|saas|software|launch|workspace|product)\b|অ্যাপ", low):
        return "saas_app_promo"
    if re.search(r"\b(ai|tech|neural|data|code)\b|এআই", low):
        return "tech_explainer"
    return "general_explainer"


def expand_prompt(prompt: str, out_json: Path | None = None) -> dict[str, Any]:
    """Expand a vague user request into a visual-first AR-ISO v3.0 production plan."""
    lang = _detect_language(prompt)
    fmt = _detect_format(prompt)
    topic = _detect_topic(prompt)
    res = [1080, 1920] if fmt == "9:16" else [1920, 1080]

    presets = {
        "rain_water_cycle": {
            "audience": "Students & curious general viewers",
            "archetype": "soft_glass_explainer" if fmt == "9:16" else "editorial_rain",
            "palette": "soft_glass_explainer" if fmt == "9:16" else "editorial_rain",
            "caption_style": "kinetic_replace" if fmt == "9:16" else "clean_inline",
            "fps": 30,
            "voice": "auto",
            "cta_pattern": "recap_loop_card",
            "sfx_plan": ["blur_fade", "pop", "chime"],
            "script": (
                "সূর্যের তাপে সাগরের পানি বাষ্প হয়ে ওঠে। সেই বাষ্প ঠান্ডা হয়ে মেঘ তৈরি করে। মেঘ ভারী হলে বৃষ্টি ঝরে মাটিতে পড়ে। এভাবেই প্রকৃতির জলচক্র চলে।"
                if lang == "bn"
                else "Sunlight warms the ocean and lifts water vapor into the sky. Cool air gathers that vapor into drifting clouds. Heavy droplets fall as rain to feed rivers and hills. The water cycle keeps running every day."
            ),
            "scenes": [
                {"id": "s1", "title": "Sun heats ocean", "on_screen_words": "Sun heats water", "visual": "Animated sun rays, rippling ocean waves, rising vapor arrows", "transition": "none", "layers": ["bg:sky_hills", "subject:ocean_sun", "detail:vapor_particles"]},
                {"id": "s2", "title": "Evaporation rises", "on_screen_words": "Vapor rises upward", "visual": "Vapor ribbons climbing along curved SVG path toward cool sky", "transition": "slide", "layers": ["bg:sky_gradient", "subject:vapor_ribbons", "detail:floating_droplets"]},
                {"id": "s3", "title": "Clouds condense", "on_screen_words": "Clouds form above", "visual": "Puffing cloud morphing bigger and darker with drifting mist", "transition": "blur_fade", "layers": ["bg:sky_hills", "subject:morphing_cloud", "detail:wind_streaks"]},
                {"id": "s4", "title": "Rain falls", "on_screen_words": "Rain feeds earth", "visual": "Falling raindrop particles, puddle ripples, cycle loop arrow", "transition": "zoom", "layers": ["bg:sky_hills", "subject:rain_cloud_ground", "detail:splash_ripples"]},
            ],
        },
        "money_saving_habits": {
            "audience": "Young adults & earners on social media",
            "archetype": "cream_neobrutalist",
            "palette": "cream_neobrutalist",
            "caption_style": "dock_pill",
            "fps": 30,
            "voice": "auto",
            "cta_pattern": "recap_thumbnail_frame",
            "sfx_plan": ["pop", "tick", "chime", "whoosh_soft"],
            "script": (
                "প্রতি মাসে টাকা জমানোর ৩টি সহজ নিয়ম। ১, আয় থেকে কিছু টাকা আলাদা রাখুন। ২, প্রতিদিনের ছোট খরচ লিখে রাখুন। ৩, অপ্রয়োজনীয় কেনার আগে ১ দিন ভাবুন। আজই শুরু করুন সঞ্চয়।"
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
            "archetype": "dark_editorial_listicle" if fmt == "9:16" else "slate_app",
            "palette": "dark_editorial_listicle" if fmt == "9:16" else "slate_app",
            "caption_style": "clean_inline",
            "fps": 60 if fmt == "9:16" else 30,
            "voice": "auto",
            "cta_pattern": "comment_keyword_post",
            "sfx_plan": ["tick", "pop", "slash", "chime", "whoosh_soft"],
            "script": "Too many apps slow your team down. Meet TaskFlow, a sample workspace app. Click once to sort every project card. Watch progress bars jump with live sample stats. Try the sample demo today.",
            "scenes": [
                {"id": "s1", "title": "Clutter hook", "on_screen_words": "5 apps slow teams", "visual": "Five messy floating app windows wobbling around stressed character", "transition": "none", "layers": ["bg:muted_grid", "subject:messy_windows", "detail:alert_dots"]},
                {"id": "s2", "title": "Single workspace click", "on_screen_words": "1 workspace · TaskFlow", "visual": "Animated cursor glides onto Sort button, clicks with overshoot ripple", "transition": "slide", "layers": ["bg:muted_grid", "subject:app_ui_cursor", "detail:click_ripple"]},
                {"id": "s3", "title": "Sample stats chart", "on_screen_words": "Sample data · 38% faster", "visual": "Labeled bar chart (Sample Data) rising cleanly as character points", "transition": "wipe", "layers": ["bg:muted_grid", "subject:chart_character", "detail:data_ticks"]},
                {"id": "s4", "title": "CTA mockup", "on_screen_words": "Try TaskFlow sample", "visual": "Phone & laptop mockups slide together with pulsing button", "transition": "focus_pop", "layers": ["bg:muted_grid", "subject:device_mockups", "detail:floating_shapes"]},
            ],
        },
        "tech_explainer": {
            "audience": "Developers, AI learners & tech enthusiasts",
            "archetype": "deep_navy_browser" if fmt == "9:16" else "split_diagram_explainer",
            "palette": "muted_tech",
            "caption_style": "clean_inline" if fmt == "9:16" else "seam_pill",
            "fps": 30,
            "voice": "auto",
            "cta_pattern": "comment_keyword_post",
            "sfx_plan": ["tick", "pop", "focus_pop", "chime"],
            "script": (
                "AI টুল দিয়ে দ্রুত কাজ করার ৩টি ধাপ। ১, সঠিক প্রশ্ন লিখুন। ২, আউটপুট যাচাই করুন। ৩, নিজের কাজে ব্যবহার করুন।"
                if lang == "bn"
                else "3 practical steps to work faster with AI tools. 1, write a clear prompt. 2, verify every output carefully. 3, ship your clean workflow."
            ),
            "scenes": [
                {"id": "s1", "title": "Hook browser search", "on_screen_words": "3 AI steps" if lang == "en" else "৩টি AI ধাপ", "visual": "Browser address bar typing + animated search suggestion card", "transition": "none", "layers": ["bg:navy_grid", "subject:browser_frame", "detail:waveform_bars"]},
                {"id": "s2", "title": "Prompt comparison", "on_screen_words": "Weak vs clear prompt", "visual": "Dual prompt card comparing vague vs structured input with red-X slash", "transition": "blur_fade", "layers": ["bg:navy_grid", "subject:prompt_cards", "detail:check_ticks"]},
                {"id": "s3", "title": "Verify output", "on_screen_words": "Always verify output", "visual": "Code/table check animation + honesty disclaimer micro-footer", "transition": "focus_pop", "layers": ["bg:navy_grid", "subject:diagram_flow", "detail:pulse_nodes"]},
            ],
        },
    }

    chosen = presets.get(topic, presets["saas_app_promo"])
    if topic == "general_explainer":
        chosen = dict(chosen, audience="General viewers", script="", scenes=[],
                      archetype="soft_glass_explainer", palette="soft_glass_explainer",
                      cta_pattern="show_result", caption_style="dock_pill")
    elif lang == "bn":
        labels = {
            "rain_water_cycle": ["সূর্যের তাপে জল গরম হয়","জলীয় বাষ্প ওপরে ওঠে","ঠান্ডা হয়ে মেঘ জমে","বৃষ্টি নামে"],
            "money_saving_habits": ["সঞ্চয়ের ৩টি অভ্যাস","১. কিছু টাকা আলাদা রাখুন","২. খরচ লিখে রাখুন","৩. কেনার আগে ১ দিন ভাবুন"],
            "saas_app_promo": ["অনেক অ্যাপে কাজ ছড়িয়ে আছে","এক জায়গায় সব কাজ","উদাহরণ • ৩৮% দ্রুত","ডেমো দেখুন"],
            "tech_explainer": ["AI ব্যবহারের ৩টি ধাপ","অস্পষ্ট ও স্পষ্ট নির্দেশনা","ফলাফল যাচাই করুন"],
        }
        for shot, label in zip(chosen["scenes"], labels[topic], strict=True):
            shot["on_screen_words"] = label
        if topic == "saas_app_promo":
            chosen["script"] = "কাজ কি অনেক অ্যাপে ছড়িয়ে আছে? এই ডেমোতে দেখুন কীভাবে এক ক্লিকে সব কাজ সাজানো যায়। চার্টের সংখ্যাগুলো উদাহরণ।"
    plan = {
        "script_brief": _script_brief(prompt, lang),
        "requires_custom_script": topic == "general_explainer",
        "editing_guide": ".agents/skills/ar-iso/references/editing_review.md",
        "review_steps": ["Check opening and payoff", "Inspect cuts and caption timing", "Review phone-size frames", "Pass full quality gate"],
        "version": "3.0.1",
        "prompt": prompt,
        "detected": {
            "topic": topic,
            "audience": chosen["audience"],
            "language": lang,
            "format": fmt,
            "resolution": res,
            "fps": chosen.get("fps", 30),
            "archetype": chosen["archetype"],
            "palette": chosen["palette"],
            "caption_style": chosen["caption_style"],
            "cta_pattern": chosen["cta_pattern"],
            "sfx_plan": chosen["sfx_plan"],
            "voice": chosen["voice"],
            "voice_priority": ["ElevenLabs", "Gemini", "Local"],
            "sample_data_labeled": True,
            "neon_colors_allowed": False,
        },
        "defaults_stated": [
            f"Language defaulted to '{lang}' based on prompt text.",
            f"Format defaulted to '{fmt}' ({res[0]}x{res[1]} @ {chosen.get('fps', 30)}fps).",
            f"Archetype set to '{chosen['archetype']}' with caption_style '{chosen['caption_style']}'.",
            f"Palette set to muted editorial '{chosen['palette']}' (zero neon/glow).",
            "Max 8 on-screen headline words per scene (subtitles excluded), 3+ moving layers per scene.",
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
    p = argparse.ArgumentParser(description="AR-ISO v3.0 Prompt Expander")
    p.add_argument("prompt")
    p.add_argument("--out", default=None)
    args = p.parse_args()
    print(json.dumps(expand_prompt(args.prompt, Path(args.out) if args.out else None), indent=2, ensure_ascii=False))
