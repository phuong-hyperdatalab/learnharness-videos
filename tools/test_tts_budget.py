"""Kiểm hạn mức ký tự của tools/tts.py mà không gọi ElevenLabs: python tools/test_tts_budget.py"""
import contextlib, importlib.util, io, os, sys, tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path

spec = importlib.util.spec_from_file_location("tts", Path(__file__).with_name("tts.py"))
tts = importlib.util.module_from_spec(spec); spec.loader.exec_module(tts)
VN = timezone(timedelta(hours=7))
for now, want in [("2026-12-30T10:00", "2026-12-24"), ("2027-01-10T10:00", "2026-12-24"),
                  ("2027-01-24T14:00", "2027-01-24"), ("2026-12-24T10:00", "2026-11-24")]:
    got = tts.cycle_id(datetime.fromisoformat(now).replace(tzinfo=VN))
    assert got == want, (now, got, want)

calls = []
class FakeResp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): return False
tts.urllib.request.urlopen = lambda req, timeout=0: calls.append(req) or FakeResp(b"mp3")
tts.sq.slot = lambda *a, **k: contextlib.nullcontext()
os.environ.setdefault("ELEVENLABS_API_KEY", "test")
with tempfile.TemporaryDirectory() as d:
    tts.USAGE = Path(d) / "usage.json"
    tts.VOICE["budget"] = {"chars_per_cycle": 20, "reset_day": 24, "reset_time": "13:48", "tz": "+07:00"}
    out = Path(d) / "episodes" / "p0-03-x" / "audio" / "s01.mp3"
    tts.tts("a" * 15, out)
    assert tts.used_chars() == 15 and len(calls) == 1
    assert tts.code_of(out) == "P0-03", tts.code_of(out)
    try:
        tts.tts("b" * 10, out); raise AssertionError("phải dừng khi vượt hạn mức")
    except SystemExit as e:
        assert e.code == 3 and len(calls) == 1
    os.environ["TTS_BUDGET_OVERRIDE"] = "1"
    tts.tts("b" * 10, out)
    assert tts.used_chars() == 25 and len(calls) == 2
print("OK: chu kỳ, ghi sổ, dừng khi vượt hạn mức, override")
