"""AR-ISP v2.0 Acceptance & Smoke Tests (2D Motion Graphics Architecture)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path("C:/ar-isp")
sys.path.insert(0, str(ROOT / "engines" / "hyperframes"))
sys.path.insert(0, str(ROOT / "scripts"))

from render_html_video import validate_contract  # noqa: E402
from system_health import check_health  # noqa: E402


def test_v2_directories() -> None:
    for d in [
        ".agents/skills/ar-isp",
        "engines/hyperframes",
        "engines/remotion",
        "templates/saas-ui",
        "templates/dark-tech",
        "templates/vector-documentary",
        "templates/bangla-explainer",
        "assets/fonts",
        "assets/vendor",
        "colab",
        "exports",
        "backups/pre_2d_migration_20261222",
    ]:
        assert (ROOT / d).is_dir(), f"Missing directory: {d}"


def test_health_and_bangla_fonts() -> None:
    h = check_health()
    assert h["checks"]["master_skill_ok"] is True
    assert h["checks"]["cs_skill_ok"] is True
    assert h["checks"]["hyperframes_runner_ok"] is True
    assert h["checks"]["bangla_fonts_ok"] is True
    assert h["checks"]["no_blender_installed_policy"] is True


def test_all_4_hyperframes_contracts() -> None:
    for mode in ("saas-ui", "dark-tech", "vector-documentary", "bangla-explainer"):
        c = validate_contract(ROOT / "templates" / mode / "index.html")
        assert c["valid"] is True, f"Invalid contract for {mode}: {c}"
        assert c["clip_count"] >= 3
        if mode == "bangla-explainer":
            assert c["declares_bengali_font"] is True


def test_colab_motion_notebook() -> None:
    nb = json.loads((ROOT / "colab/ar_isp_motion_graphics.ipynb").read_text(encoding="utf-8"))
    assert nb["nbformat"] == 4
    text = json.dumps(nb)
    assert "faster-whisper" in text


def test_all_4_acceptance_mp4s_passed_qa() -> None:
    for pid in ("demo_saas_ui", "demo_dark_tech", "demo_vector_doc", "demo_bangla_explainer"):
        mp4 = ROOT / "exports" / f"{pid}.mp4"
        qa = json.loads((ROOT / "projects" / pid / "quality_report.json").read_text(encoding="utf-8"))
        assert mp4.exists() and mp4.stat().st_size > 100_000
        assert qa["passed"] is True, f"QA failed for {pid}: {qa['checks']}"
