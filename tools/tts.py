"""Gọi ElevenLabs với giọng cố định của kênh (voice.json), lưu WAV/MP3 theo đoạn.
Dùng: python tools/tts.py episodes/p0-01-vi-sao-can-harness/audio/s01-hook.mp3 "Câu cần đọc"
      python tools/tts.py --script episodes/.../script.md   (mỗi đoạn '## id' thành audio/<id>.mp3)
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


if __name__ == "__main__":
    if sys.argv[1] == "--script":
        md = Path(sys.argv[2]).read_text(encoding="utf-8")
        for sid, txt in re.findall(r"^## (\S+)\n(.*?)(?=^## |\Z)", md, re.S | re.M):
            spoken = "\n".join(l for l in txt.splitlines() if not l.startswith(">")).strip()
            if spoken:
                tts(spoken, Path(sys.argv[2]).parent / "audio" / f"{sid}.mp3")
    else:
        tts(sys.argv[2], sys.argv[1])
