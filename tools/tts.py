"""Gọi ElevenLabs với giọng cố định của kênh (voice.json), lưu WAV/MP3 theo đoạn.
Dùng: python tools/tts.py episodes/p0-01-vi-sao-can-harness/audio/s01-hook.mp3 "Câu cần đọc"
      python tools/tts.py --script episodes/.../script.md [--force]  (mỗi đoạn '## id' thành audio/<id>.mp3, bỏ qua đoạn đã có)
      python tools/tts.py --chars episodes/*/script.md          (số ký tự còn phải lồng)
"""
import json, os, re, sys, urllib.request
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


def tts(text, out):
    body = {"text": apply_lexicon(text), "model_id": VOICE["model_id"], "voice_settings": VOICE["voice_settings"], "language_code": "vi"}
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE['voice_id']}?output_format={VOICE['output_format']}",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "content-type": "application/json", "accept": "audio/mpeg"})
    with sq.slot("tts", "harness", eta=120, what=Path(out).name), urllib.request.urlopen(req, timeout=120) as r:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_bytes(r.read())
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
    else:
        tts(sys.argv[2], sys.argv[1])
