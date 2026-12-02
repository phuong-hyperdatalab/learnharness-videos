"""Gọi ElevenLabs với giọng cố định của kênh (voice.json), lưu WAV/MP3 theo đoạn.
Dùng: python tools/tts.py episodes/p0-01-vi-sao-can-harness/audio/s01-hook.mp3 "Câu cần đọc"
      python tools/tts.py --script episodes/.../script.md [--force]  (mỗi đoạn '## id' thành audio/<id>.mp3, bỏ qua đoạn đã có)
      python tools/tts.py --chars episodes/*/script.md          (số ký tự còn phải lồng, so với hạn mức chu kỳ)
      python tools/tts.py --budget                              (chu kỳ hiện tại: đã dùng, còn lại)
Hạn mức ký tự mỗi chu kỳ ElevenLabs ở voice.json["budget"] (key dùng chung với SWD/FL). Sổ ghi: data/tts_usage.json.
Vượt hạn mức thì dừng (exit 3) trước khi gọi API; đặt TTS_BUDGET_OVERRIDE=1 để vẫn chạy (vẫn ghi sổ).
"""
import json, os, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sq  # hàng đợi chung của máy

ROOT = Path(__file__).resolve().parents[1]
# .env của repo này trước, rồi dùng chung .env của fl-pilot (cùng ElevenLabs key, cùng tracker).
for _env in (ROOT / ".env", ROOT.parent / "fl-pilot" / ".env", ROOT.parent / "fl-studio" / ".env"):
  if not _env.exists():
    continue
  for line in _env.read_text(encoding="utf-8").splitlines():
    m = re.match(r"^(\w+)=(.*)$", line)
    if m:
      os.environ.setdefault(m[1], m[2])
VOICE = json.loads((ROOT / "voice.json").read_text(encoding="utf-8"))


def apply_lexicon(text):
    for k, v in VOICE.get("lexicon", {}).items():
        text = re.sub(rf"\b{re.escape(k)}\b", v, text)
    return text


USAGE = ROOT / "data" / "tts_usage.json"


def cycle_id(now=None):
    """Ngày bắt đầu chu kỳ ElevenLabs gần nhất (reset_day, reset_time, tz trong voice.json["budget"])."""
    b = VOICE.get("budget", {})
    hh, mm = map(int, b.get("reset_time", "00:00").split(":"))
    sign = -1 if b.get("tz", "+07:00").startswith("-") else 1
    th, tm = map(int, b.get("tz", "+07:00")[1:].split(":"))
    tz = timezone(sign * timedelta(hours=th, minutes=tm))
    now = (now or datetime.now(timezone.utc)).astimezone(tz)
    day = int(b.get("reset_day", 1))
    y, m = now.year, now.month
    for _ in range(2):
        start = datetime(y, m, min(day, 28), hh, mm, tzinfo=tz)
        if start <= now:
            return start.date().isoformat()
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return start.date().isoformat()


def load_usage():
    return json.loads(USAGE.read_text(encoding="utf-8")) if USAGE.exists() else {}


def used_chars(cyc=None):
    return load_usage().get(cyc or cycle_id(), {}).get("chars", 0)


def code_of(out):
    m = re.search(r"episodes/([a-z]\d-\d+)-", str(out).replace("\\", "/"))
    return m[1].upper() if m else str(out)


def check_budget(n, out):
    limit = VOICE.get("budget", {}).get("chars_per_cycle")
    if not limit:
        return
    cyc, used = cycle_id(), used_chars()
    if used + n > limit and os.environ.get("TTS_BUDGET_OVERRIDE") != "1":
        sys.stderr.write(f"DỪNG: vượt hạn mức ElevenLabs của kênh Harness. Chu kỳ {cyc}: đã dùng {used}, cần thêm {n} cho {out}, "
                         f"hạn mức {limit}. Chờ chu kỳ sau, hoặc đặt TTS_BUDGET_OVERRIDE=1 nếu Lam đồng ý.\n")
        sys.exit(3)


def record_usage(n, out):
    u = load_usage()
    c = u.setdefault(cycle_id(), {"chars": 0, "by_code": {}, "log": []})
    c["chars"] += n
    code = code_of(out)
    c["by_code"][code] = c["by_code"].get(code, 0) + n
    c["log"].append([datetime.now(timezone.utc).isoformat(timespec="seconds"), code, n])
    USAGE.parent.mkdir(exist_ok=True)
    tmp = USAGE.with_suffix(".tmp")
    tmp.write_text(json.dumps(u, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, USAGE)
    limit = VOICE.get("budget", {}).get("chars_per_cycle")
    if limit and c["chars"] >= 0.8 * limit:
        sys.stderr.write(f"Cảnh báo: đã dùng {c['chars']}/{limit} ký tự trong chu kỳ {cycle_id()}.\n")


def tts(text, out):
    sent = apply_lexicon(text)
    check_budget(len(sent), out)
    body = {"text": sent, "model_id": VOICE["model_id"], "voice_settings": VOICE["voice_settings"], "language_code": "vi"}
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE['voice_id']}?output_format={VOICE['output_format']}",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "content-type": "application/json", "accept": "audio/mpeg"})
    with sq.slot("tts", "harness", eta=120, what=Path(out).name), urllib.request.urlopen(req, timeout=120) as r:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_bytes(r.read())
    record_usage(len(sent), out)
    print("wrote", out)


def script_segments(script):
    md = Path(script).read_text(encoding="utf-8")
    for sid, txt in re.findall(r"^## (\S+)\n(.*?)(?=^## |\Z)", md, re.S | re.M):
        spoken = "\n".join(l for l in txt.splitlines() if not l.startswith(">")).strip()
        if spoken:
            yield sid, spoken


if __name__ == "__main__":
    if sys.argv[1] == "--script":
        # Bỏ qua đoạn đã có mp3 và lời không đổi (băm lưu ở audio/.tts.json); --force để lồng lại tất cả.
        import hashlib
        force = "--force" in sys.argv
        adir = Path(sys.argv[2]).parent / "audio"
        adir.mkdir(exist_ok=True)
        mf = adir / ".tts.json"
        done = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}
        for sid, spoken in script_segments(sys.argv[2]):
            h = hashlib.sha256(spoken.encode("utf-8")).hexdigest()[:16]
            out = adir / f"{sid}.mp3"
            if not force and out.exists() and out.stat().st_size > 0 and done.get(sid, h) == h:
                print("bỏ qua (đã có)", out)
            else:
                tts(spoken, out)
            done[sid] = h
            mf.write_text(json.dumps(done, indent=1), encoding="utf-8")
    elif sys.argv[1] == "--chars":
        # Số ký tự còn phải lồng cho các script (để ước lượng credit ElevenLabs)
        tot = 0
        for sc in sys.argv[2:]:
            adir = Path(sc).parent / "audio"
            n = sum(len(t) for sid, t in script_segments(sc) if not (adir / f"{sid}.mp3").exists())
            print(sc, n); tot += n
        print("tổng", tot)
        limit = VOICE.get("budget", {}).get("chars_per_cycle")
        if limit:
            used = used_chars()
            print(f"chu kỳ {cycle_id()}: đã dùng {used}/{limit}, còn {limit - used}; " + ("đủ" if tot <= limit - used else f"THIẾU {tot - (limit - used)}"))
    elif sys.argv[1] == "--budget":
        cyc, limit = cycle_id(), VOICE.get("budget", {}).get("chars_per_cycle")
        c = load_usage().get(cyc, {"chars": 0, "by_code": {}})
        print(f"chu kỳ {cyc}: đã dùng {c['chars']}/{limit}, còn {limit - c['chars'] if limit else '-'}")
        for k, v in sorted(c["by_code"].items(), key=lambda x: -x[1])[:10]:
            print(" ", k, v)
    else:
        tts(sys.argv[2], sys.argv[1])
