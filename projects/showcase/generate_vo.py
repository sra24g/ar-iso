"""Generate demo narration through the shared provider chain."""
import asyncio
from pathlib import Path
import sys
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "core"))
from voiceover import synthesize

SCRIPTS: dict[str, dict[str, Any]] = {
    "01_rain_16x9": {
        "lang": "bn",
        "text": "আকাশ থেকে বৃষ্টি কীভাবে পড়ে? সূর্যের তাপে সাগরের পানি বাষ্প হয়ে উপরে ওঠে। ঠান্ডা বাতাসে সেই বাষ্প মেঘ তৈরি করে। মেঘ ভারী হলে জলকণা বৃষ্টি হয়ে ফিরে আসে। প্রকৃতির এই চক্রেই চলে আমাদের পৃথিবী।",
    },
    "02_money_9x16": {
        "lang": "bn",
        "text": "প্রতি মাসে টাকা জমানোর তিনটি সহজ অভ্যাস! এক, আয়ের আগেই সঞ্চয় আলাদা করুন। দুই, ছোট দৈনন্দিন খরচ লিখে রাখুন। তিন, অপ্রয়োজনীয় কেনাকাটায় একদিন অপেক্ষা করুন। আজই শুরু করুন নিজের সঞ্চয়।",
    },
    "03_saas_app_16x9": {
        "lang": "en",
        "text": "Tired of juggling five messy apps every morning? Meet FlowDesk, a sample workspace built for speed. Click once to organize tasks, track timelines, and launch campaigns. Preview live updates with smart zoom insights. Try the sample FlowDesk demo today.",
    },
    "04_ai_learns_16x9": {
        "lang": "en",
        "text": "How does an AI actually learn from data? Information enters through input nodes and flows across weighted connections. The network predicts an answer, measures the error, and adjusts every weight. Repeat that cycle thousands of times, and patterns emerge. Explore how intelligence scales.",
    },
    "05_1952_doc_16x9": {
        "lang": "en",
        "text": "February nineteen fifty two, Dhaka. Section one forty four fell as students marched on February twenty first. Police firing killed Barkat, Rafiq, Jabbar, injured Salam, then Shafiur on February twenty second. Bengali gained state status in nineteen fifty six, UNESCO honored it in nineteen ninety nine.",
    },
    "06_food_promo_9x16": {
        "lang": "en",
        "text": "Craving bold spices tonight? Welcome to Saffron Table, a sample kitchen concept. Savor smoky slow-cooked biryani, crisp artisan burgers, and hot spiced chai. Freshly illustrated dishes with sample pricing only. Order your sample combo this evening.",
    },
    "07_data_story_16x9": {
        "lang": "en",
        "text": "Numbers tell a clearer story when they move. Using sample data only, digital adoption rose across three key quarters. Bar metrics climb to ninety two, line trends curve upward, and mobile leads the donut share at fifty eight percent. Turn raw tables into clear visuals.",
    },
    "08_bangla_course_9x16": {
        "lang": "bn",
        "text": "নতুন দক্ষতা শিখতে চান? এই নমুনা বাংলা কোর্সে পাচ্ছেন সহজ পাঠ, বাস্তব প্রজেক্ট, আর সরাসরি গাইডলাইন। তিন, দুই, এক, শুরু হচ্ছে নতুন ব্যাচ। আজই আসন নিশ্চিত করুন।",
    },
    "09_password_16x9": {
        "lang": "en",
        "text": "One weak password risks everything. First, use twelve or more characters. Second, mix uppercase, lowercase, numbers, and symbols. Third, skip names and birthdays. Fourth, enable two factor authentication. Stay safe online today.",
    },
    "10_event_9x16": {
        "lang": "en",
        "text": "Ready for the brightest night of sound? PulseFest twenty twenty seven is a sample creative teaser. Lights flash, beats drop, creators unite across three stages. Save the date for this sample event and feel the energy live.",
    },
}


async def synth_one(vid_id: str, cfg: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    report = await asyncio.to_thread(synthesize, cfg["text"], out_dir, cfg["lang"])
    print(f"VO_OK {vid_id} | {report['engine']} | {report['timing']}")
    return report


async def main() -> None:
    root = Path(__file__).resolve().parent
    for vid_id, cfg in SCRIPTS.items():
        await synth_one(vid_id, cfg, root / vid_id)


if __name__ == "__main__":
    asyncio.run(main())
