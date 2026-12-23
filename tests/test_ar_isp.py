"""AR-ISP v3.0 Integration & Rule Enforcement Tests."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "core"))
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "scripts"))

from prompt_expander import expand_prompt  # noqa: E402
from quality_gate import NEON_PATTERNS, check_html_rules  # noqa: E402
from render_html_video import validate_contract  # noqa: E402
from system_health import check_health  # noqa: E402
import re  # noqa: E402


def test_no_neon_or_glow_in_existing_templates() -> None:
    for mode in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer"):
        txt = (ROOT / "templates" / mode / "index.html").read_text(encoding="utf-8").lower()
        for pat in NEON_PATTERNS:
            assert not re.search(pat, txt), f"Forbidden neon/glow '{pat}' found in {mode}"


def test_prompt_expander_on_3_proof_prompts() -> None:
    p1 = expand_prompt("rain video")
    assert p1["detected"]["topic"] == "rain_water_cycle"
    assert p1["detected"]["format"] == "16:9"
    assert p1["detected"]["neon_colors_allowed"] is False

    p2 = expand_prompt("টাকা জমানো নিয়ে reel")
    assert p2["detected"]["language"] == "bn"
    assert p2["detected"]["format"] == "9:16"

    p3 = expand_prompt("app er ad")
    assert p3["detected"]["topic"] == "saas_app_promo"
    assert all(len(s["on_screen_words"].split()) <= 8 for s in p3["storyboard"])


def test_quality_gate_rejects_neon_and_text_only(tmp_path: Path) -> None:
    bad = tmp_path / "bad.html"
    bad.write_text('<div class="clip"><h1>Way too many words inside this single text only scene here</h1><style>h1{color:#00e5ff;text-shadow:0 0 10px #00e5ff;}</style></div>', encoding="utf-8")
    res = check_html_rules(bad)
    assert res["html_ok"] is False
    assert any("NEON_OR_GLOW_FORBIDDEN" in i for i in res["issues"])
    assert any("TEXT_ONLY_SCENE" in i for i in res["issues"])


def test_anim_lib_and_palettes_present() -> None:
    assert (ROOT / "assets" / "vendor" / "arisp_anim_lib.js").exists()
    assert (ROOT / "assets" / "vendor" / "arisp_palettes.json").exists()
    assert (ROOT / ".agents" / "skills" / "ar-isp" / "workflows" / "prompt_expansion.md").exists()


def test_existing_templates_contracts_intact() -> None:
    for mode in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer"):
        c = validate_contract(ROOT / "templates" / mode / "index.html")
        assert c["valid"] is True
    assert check_health()["checks"]["master_skill_ok"] is True
