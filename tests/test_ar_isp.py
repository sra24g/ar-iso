"""AR-ISP v3.0.1 Integration & Rule Enforcement Tests."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "scripts"))

from prompt_expander import expand_prompt  # noqa: E402
from quality_gate import NEON_PATTERNS, check_html_rules, check_palettes_json  # noqa: E402
from render_html_video import validate_contract  # noqa: E402
from system_health import check_health  # noqa: E402


def test_no_neon_or_glow_in_existing_templates() -> None:
    for mode in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer"):
        txt = (ROOT / "templates" / mode / "index.html").read_text(encoding="utf-8").lower()
        for pat in NEON_PATTERNS:
            assert not re.search(pat, txt), f"Forbidden neon/glow '{pat}' found in {mode}"


def test_all_9_palettes_are_neon_free() -> None:
    res = check_palettes_json()
    assert res["palettes_ok"] is True, f"Neon hex found: {res['neon_hits']}"
    assert res["palette_count"] == 9
    data = json.loads((ROOT / "assets" / "vendor" / "arisp_palettes.json").read_text(encoding="utf-8"))
    for p_name in ("dark_editorial_listicle", "cream_neobrutalist", "soft_glass_explainer", "keynote_ice_white"):
        assert p_name in data["palettes"]


def test_prompt_expander_on_proof_prompts_and_archetypes() -> None:
    p1 = expand_prompt("rain video")
    assert p1["detected"]["topic"] == "rain_water_cycle"
    assert p1["detected"]["format"] == "16:9"
    assert p1["detected"]["neon_colors_allowed"] is False

    p2 = expand_prompt("টাকা জমানো নিয়ে reel")
    assert p2["detected"]["language"] == "bn"
    assert p2["detected"]["format"] == "9:16"
    assert p2["detected"]["archetype"] == "cream_neobrutalist"
    assert p2["detected"]["caption_style"] == "dock_pill"

    p3 = expand_prompt("app er ad")
    assert p3["detected"]["topic"] == "saas_app_promo"
    assert all(len(s["on_screen_words"].split()) <= 8 for s in p3["storyboard"])

    p4 = expand_prompt("AI tools short")
    assert p4["detected"]["archetype"] == "deep_navy_browser"
    assert p4["detected"]["caption_style"] == "clean_inline"


def test_quality_gate_rejects_neon_and_text_only(tmp_path: Path) -> None:
    bad = tmp_path / "bad.html"
    bad.write_text(
        '<div class="clip"><h1>Way too many words inside this single text only scene here</h1>'
        '<style>h1{color:#00e5ff;text-shadow:0 0 10px #00e5ff;}</style></div>',
        encoding="utf-8",
    )
    res = check_html_rules(bad)
    assert res["html_ok"] is False
    assert any("NEON_OR_GLOW_FORBIDDEN" in i for i in res["issues"])
    assert any("TEXT_ONLY_SCENE" in i for i in res["issues"])


def test_v301_assets_docs_and_js_syntax() -> None:
    anim_js = ROOT / "assets" / "vendor" / "arisp_anim_lib.js"
    runtime_js = ROOT / "assets" / "vendor" / "arisp_runtime.js"
    assert anim_js.exists()
    assert runtime_js.exists()
    assert (ROOT / ".agents" / "skills" / "ar-isp" / "references" / "reference_style_library.md").exists()
    assert (ROOT / ".agents" / "skills" / "ar-isp" / "workflows" / "prompt_expansion.md").exists()

    # Check JavaScript syntax cleanly via Node
    for js_file in (anim_js, runtime_js):
        chk = subprocess.run(["node", "--check", str(js_file)], capture_output=True, text=True, check=False)
        assert chk.returncode == 0, f"JS syntax error in {js_file.name}: {chk.stderr}"

    # Verify v3.0.1 primitives & caption modes exported
    anim_txt = anim_js.read_text(encoding="utf-8")
    for fn in (
        "toBanglaDigits", "countUp", "typewriterPrompt", "kineticBlurWords",
        "slashMythPill", "replacementSlashGrid", "workflowCardPair",
        "horizontalBarChart", "chatBubbleSequence", "typingDots",
        "waveformBars", "verticalTimeline", "hubSpokeNetwork",
        "createProgressHUD", "injectNeoBrutalistCSS",
    ):
        assert fn in anim_txt, f"Missing primitive {fn} in arisp_anim_lib.js"

    rt_txt = runtime_js.read_text(encoding="utf-8")
    for marker in ("blur_fade", "focus_pop", "dock_pill", "seam_pill", "clean_inline", "kinetic_replace", "setupSplitStage"):
        assert marker in rt_txt, f"Missing runtime feature {marker}"

    presets = json.loads((ROOT / ".agents" / "skills" / "ar-isp" / "presets" / "export_presets.json").read_text(encoding="utf-8"))
    assert "vertical_1080x1920_60fps" in presets["presets"]
    assert presets["presets"]["vertical_1080x1920_60fps"]["default_fps"] == 60


def test_v301_micro_sfx_and_existing_contracts() -> None:
    for mode in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer"):
        c = validate_contract(ROOT / "templates" / mode / "index.html")
        assert c["valid"] is True
    assert check_health()["checks"]["master_skill_ok"] is True

    # Ensure README no longer falsely says neon cyan
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8").lower()
    assert "neon cyan" not in readme_txt
