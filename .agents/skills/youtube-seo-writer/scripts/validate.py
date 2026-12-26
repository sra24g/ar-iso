#!/usr/bin/env python3
"""Check limits and stiff or stock phrases in title, description, script and tags."""
import argparse, re, sys, unicodedata

STOCK = [
    "আজকের এই ভিডিওতে", "চলুন জেনে নে", "আপনি কি কখনো ভেবে", "পরিশেষে", "উপরন্তু",
    "প্রদান করে", "সাবস্ক্রাইব করতে ভুলবেন না", "বন্ধুরা কেমন আছেন",
    "in this video", "dive into", "unlock", "game-changer",
]
MAX_WORDS = 16

def norm(s):
    # same letter can be typed two ways in Bangla (e.g. য়), so normalise first
    return unicodedata.normalize("NFC", s).lower()

def read(path):
    if not path:
        return ""
    with open(path, encoding="utf-8") as f:
        return f.read()

def check(title, desc="", tags="", script="", long_form=False):
    errors, warnings = [], []
    if not title.strip():
        errors.append("title is empty")
    if len(title) > 100:
        errors.append(f"title {len(title)}/100 characters")
    elif len(title) > 60:
        warnings.append(f"title {len(title)} characters; may be cut off on phones")
    if any(c in title + desc for c in "<>"):
        errors.append("< and > are not allowed in title or description")
    if len(desc.encode("utf-8")) > 5000:
        errors.append("description over 5000 bytes")
    if not long_form and re.search(r"https?://|www\.", desc):
        warnings.append("links are not clickable in a Shorts description")
    hashtags = re.findall(r"#[^\s#]+", title + " " + desc)
    if len(hashtags) > 3:
        warnings.append(f"{len(hashtags)} hashtags; use 3")
    items = [t.strip() for t in tags.split(",") if t.strip()]
    # the API counts commas, and quotes around tags that contain spaces
    size = sum(len(t) + (2 if " " in t else 0) for t in items) + max(len(items) - 1, 0)
    if size > 500:
        errors.append(f"tags {size}/500 characters")
    text = norm(" ".join([title, desc, script]))
    warnings += [f"stock phrase: {p}" for p in STOCK if norm(p) in text]
    for s in re.split(r"[।?!\n]|\.\s", script):
        n = len(s.split())
        if n > MAX_WORDS:
            warnings.append(f"long sentence ({n} words): {s.strip()[:50]}...")
    return errors, warnings

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--description-file")
    ap.add_argument("--script-file", help="spoken lines only")
    ap.add_argument("--tags", default="")
    ap.add_argument("--long-form", action="store_true")
    a = ap.parse_args()
    errors, warnings = check(a.title, read(a.description_file), a.tags, read(a.script_file), a.long_form)
    for e in errors: print("ERROR:", e)
    for w in warnings: print("WARN:", w)
    if not errors: print("OK")
    sys.exit(1 if errors else 0)
