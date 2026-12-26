"""Regression checks for release decisions, CLI wiring and editing plans."""
from pathlib import Path
import json
import sys
import subprocess
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "core"))
import motion_pipeline as pipeline
import job_queue
from prompt_expander import expand_prompt
from quality_gate import check_html_rules
from subtitle_sync import compute_scene_timings, group_captions, build_sync_payload


@pytest.mark.parametrize("mode", pipeline.MODE_TEMPLATES)
def test_template_structure(mode):
    result = check_html_rules(pipeline.MODE_TEMPLATES[mode])
    assert len(result["scenes"]) == 3
    assert result["html_ok"], result["issues"]


def test_nested_headline_and_missing_scenes(tmp_path):
    html = tmp_path / "example.html"
    html.write_text("<div>Empty</div>")
    assert "NO_SCENES" in check_html_rules(html)["issues"]
    html.write_text('<div class="clip"><div><div><div></div></div></div>'
                    '<h1>One two three four <span>five six seven eight nine</span></h1></div>')
    assert any(x.startswith("TOO_MANY_WORDS") for x in check_html_rules(html)["issues"])
    assert subprocess.run([sys.executable, ROOT / "core/quality_gate.py", html]).returncode == 1


@pytest.mark.parametrize("passed, preview", [(False,False),(True,False),(True,True)])
def test_delivery(tmp_path, monkeypatch, passed, preview):
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(job_queue, "QUEUE_DIR", tmp_path / "render_jobs")
    def render(**kw):
        kw["output_mp4"].write_bytes(b"candidate")
        return dict(qc_frames=[], overflow_warnings=[])
    def gate(html, mp4, w, h, seconds, fps, report, warnings):
        assert (w, h, seconds, fps) == (360, 640, 6, 12)
        return dict(passed=passed, issues=[] if passed else ["test failure"])
    monkeypatch.setattr(pipeline, "render_html_video", render)
    monkeypatch.setattr(pipeline, "run_quality_gate", gate)
    args = ["motion_pipeline", "--mode", "dark-tech", "--project-id", "test", "--format",
            "9:16-360p", "--fps", "12", "--duration", "6"]
    if preview:
        args.append("--preview")
    monkeypatch.setattr(sys, "argv", args)
    with pytest.raises(SystemExit) as outcome:
        pipeline.main()
    assert outcome.value.code == (0 if passed else 1)
    for base in ("exports", "cloud/drive_mirror/final_ads"):
        assert (tmp_path / base / "test.mp4").exists() == (passed and not preview)
    assert (tmp_path / "previews/test.mp4").exists() == (passed and preview)
    assert (tmp_path / "projects/test/test.mp4").exists() == (not passed)


def test_live_job_and_interrupted_worker(tmp_path, monkeypatch):
    monkeypatch.setattr(job_queue, "QUEUE_DIR", tmp_path)
    args = ("one", "demo", "mode", "scene", "projects/demo", [360,640])
    job_queue.create_job(*args)
    assert job_queue.claim_job("one")
    with pytest.raises(RuntimeError):
        job_queue.create_job(*args)
    assert job_queue.claim_job("one") is None
    monkeypatch.setattr(job_queue.psutil, "pid_exists", lambda pid: False)
    assert job_queue.create_job(*args)["status"] == "pending"


def test_caption_breaks_and_invalid_input(tmp_path):
    words = [dict(word="এখন",start=0,end=.3),dict(word="দেখুন",start=1,end=2)]
    assert len(group_captions(words)) == 2
    file = tmp_path / "words.json"
    file.write_text(json.dumps({"words":words[::-1]}))
    with pytest.raises(ValueError):
        build_sync_payload(5,transcript_path=file)
    with pytest.raises(ValueError):
        build_sync_payload(5,audio_path=tmp_path/"missing.wav")
    scenes = compute_scene_timings(9,3,{"segments":[{"start":n} for n in [0,6,8]]})
    assert all(s["duration"] > 0 for s in scenes)


def test_prompt_language_topic_and_format():
    plan = expand_prompt("Bangla rain reel")
    assert plan["detected"]["language"] == "bn"
    assert "জল" in plan["storyboard"][0]["on_screen_words"]
    unknown = expand_prompt("history of trains")
    assert unknown["detected"]["format"] == "16:9"
    assert unknown["requires_custom_script"]
    assert "TaskFlow" not in unknown["script"]
