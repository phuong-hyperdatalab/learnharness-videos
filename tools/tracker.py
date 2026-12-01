"""Cập nhật tracker fl-studio, kênh harness-vn (https://fl-studio.hyperdatalab.workers.dev) từ pipeline.
Dùng trong code:   from tracker import step, stage, upload
Dòng lệnh:
  python tools/tracker.py step  harness-vn:P0-01 "Hoạt hình Manim" doing "Cảnh 1/3 xong"
  python tools/tracker.py stage harness-vn:P0-01 next "xong kịch bản"
  python tools/tracker.py upload harness-vn:P0-01 episodes/p0-01-vi-sao-can-harness/p0-01-final.mp4 scene
  python tools/tracker.py meta harness-vn:P0-01 '{"pilot": true}'
"""
import json, mimetypes, os, re, sys, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# .env của repo này trước, rồi dùng chung .env của fl-pilot (cùng ElevenLabs key, cùng tracker).
for _env in (ROOT / ".env", ROOT.parent / "fl-pilot" / ".env", ROOT.parent / "fl-studio" / ".env"):
  if not _env.exists():
    continue
  for line in _env.read_text(encoding="utf-8").splitlines():
    m = re.match(r"^(\w+)=(.*)$", line)
    if m:
      os.environ.setdefault(m[1], m[2])
API = os.environ["STUDIO_API_URL"].rstrip("/") + "/api"
HDR = {"user-agent": "learnharness-videos/1.0", "authorization": "Bearer " + os.environ["STUDIO_API_TOKEN"], "x-actor": os.environ.get("STUDIO_ACTOR", "learnharness-videos")}


def _call(method, path, body=None, ctype="application/json"):
    data = body if isinstance(body, (bytes, bytearray)) else (json.dumps(body).encode() if body is not None else None)
    req = urllib.request.Request(API + path, data=data, method=method, headers={**HDR, **({"content-type": ctype} if data else {})})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


q = lambda s: urllib.parse.quote(str(s), safe=":")


def step(video, stage_, status, note=""):
    return _call("PUT", f"/videos/{q(video)}/steps/{q(stage_)}", {"status": status, "note": note})


def stage(video, to, note=""):
    return _call("POST", f"/videos/{q(video)}/stage", {"stage": int(to) if str(to).isdigit() else to, "note": note})


def meta(video, obj):
    return _call("PATCH", f"/videos/{q(video)}", {"meta": obj})


def upload(video, path, kind="other", note=""):
    p = Path(path)
    ct = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return _call("PUT", f"/videos/{q(video)}/assets/{q(p.name)}?kind={kind}&note={q(note)}", p.read_bytes(), ct)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, video, *rest = sys.argv[1:]
    fn = {"step": step, "stage": stage, "upload": upload, "meta": lambda v, s: meta(v, json.loads(s))}[cmd]
    out = fn(video, *rest)
    print(json.dumps({k: out.get(k) for k in ("code", "stage", "stage_name", "status", "r2_key", "size") if k in out}, ensure_ascii=False))
