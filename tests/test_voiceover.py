import base64
import json
from pathlib import Path
import sys
import urllib.error

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
import voiceover as vo


@pytest.fixture(autouse=True)
def clear_keys(monkeypatch):
    monkeypatch.setattr(vo, "dotenv_values", lambda *args, **kw: {})
    for key in ("ELEVENLABS_API_KEY","GEMINI_API_KEY"):
        monkeypatch.delenv(key, raising=False)


@pytest.mark.parametrize("error,expected", [(None,"ElevenLabs"), (401,"Gemini"), (429,"Gemini")])
def test_priority_and_timestamps(tmp_path, monkeypatch, error, expected):
    monkeypatch.setenv("ELEVENLABS_API_KEY","fake-first-key")
    monkeypatch.setenv("GEMINI_API_KEY","fake-second-key")
    calls = []
    data = base64.b64encode(b"recording").decode()
    def post(url, header, key, payload):
        calls.append(header)
        if header=="xi-api-key":
            if error:
                raise urllib.error.HTTPError(url,error,"test",{},None)
            return {"audio_base64":data,"alignment":{"characters":list("Hi"),
                    "character_start_times_seconds":[.1,.2],"character_end_times_seconds":[.2,.4]}}
        assert payload["input"][0]["content"][0]["text"]=="Hi"
        return {"steps":[{"type":"model_output","content":[{"type":"audio","data":data}]}]}
    def encode(src, dst):
        dst.write_bytes(src.read_bytes())
        return .6
    monkeypatch.setattr(vo,"post",post)
    monkeypatch.setattr(vo,"encode",encode)
    result = vo.synthesize("Hi",tmp_path)
    assert result["engine"] == expected
    assert calls == (["xi-api-key","x-goog-api-key"] if error else ["xi-api-key"])
    assert result["timing"] == ("estimated" if error else "provider")
    assert "fake-" not in json.dumps(result)


@pytest.mark.parametrize("lang,text", [("bn","বাংলা ভাষায় কথা বলুন।"),("en","A local narration test.")])
def test_offline(tmp_path,monkeypatch,lang,text):
    if lang=="en":
        monkeypatch.setenv("ELEVENLABS_API_KEY","mock")
        monkeypatch.setenv("GEMINI_API_KEY","mock")
    def fail(*args):
        raise TimeoutError()
    monkeypatch.setattr(vo,"post",fail)
    report = vo.synthesize(text,tmp_path)
    assert report["engine"]=="Local" and report["duration"] > .3
    assert report["language"] == lang
    assert [step["provider"] for step in report["attempts"]] == ["ElevenLabs","Gemini","Local"]
    assert (tmp_path/"vo.mp3").stat().st_size>1000
    assert report["attempts"][1]["status"] == ("TimeoutError" if lang=="en" else "missing_key")


def test_empty_script_not_sent(tmp_path):
    with pytest.raises(ValueError):
        vo.synthesize("   ",tmp_path)
