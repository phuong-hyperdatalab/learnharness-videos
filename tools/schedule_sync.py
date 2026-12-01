"""Đồng bộ lịch đăng đặt trên web (fl-studio, tab "Lịch đăng") sang YouTube.

Web ghi lịch vào tracker: due (ngày) và meta.schedule.publish_at ("2027-01-13T20:00:00+07:00").
Script này tìm các video kênh harness-vn đã tải lên YouTube (meta.youtube.id) mà giờ hẹn trên YouTube
(meta.youtube.publishAt) khác giờ trên web, rồi dời giờ công khai trên YouTube (videos.update, 50 quota/video),
ghi lại meta.youtube.publishAt và data/uploads.json.

  python tools/schedule_sync.py            # đồng bộ
  python tools/schedule_sync.py --dry-run  # chỉ in ra việc sẽ làm

Nên chạy sau `python tools/youtube.py daily`, vì youtube.py hẹn giờ theo data/plan.json.
Video đã công khai hoặc giờ mới đã qua thì bỏ qua (YouTube chỉ nhận publishAt ở tương lai, khi video còn private).
"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tracker  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CHANNEL = "harness-vn"


def parse(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def pending():
    for v in tracker._call("GET", f"/videos?channel={CHANNEL}"):
        meta = v.get("meta") or {}
        yt, want = meta.get("youtube") or {}, (meta.get("schedule") or {}).get("publish_at")
        if not yt.get("id") or not want:
            continue
        w, cur = parse(want), parse(yt.get("publishAt"))
        if w and w != cur:
            yield v, yt, want, w


def main(dry):
    jobs = list(pending())
    if not jobs:
        print("Lịch web và YouTube đã khớp.")
        return
    import youtube  # chỉ cần OAuth khi có việc
    tok = None if dry else youtube.access_token()
    uf = ROOT / "data" / "uploads.json"
    up = json.loads(uf.read_text(encoding="utf-8")) if uf.exists() else {}
    done = 0
    for v, yt, want, w in jobs:
        code = v["code"]
        line = f"{code} {yt['id']}: {yt.get('publishAt') or 'không hẹn'} -> {want}"
        if yt.get("privacy") == "public":
            print(line, "| bỏ qua: video đã công khai")
            continue
        if w <= datetime.now(timezone.utc):
            print(line, "| bỏ qua: giờ mới đã qua, sửa lại trên web")
            continue
        if dry:
            print(line, "| sẽ dời")
            continue
        try:
            youtube.api("PUT", "https://www.googleapis.com/youtube/v3/videos?part=status", tok, {
                "id": yt["id"], "status": {"privacyStatus": "private", "publishAt": want,
                                           "selfDeclaredMadeForKids": False, "embeddable": True}})
        except youtube.ApiError as e:
            print(line, "| LỖI", str(e)[:300])
            continue
        tracker._call("PATCH", f"/videos/{tracker.q(CHANNEL + ':' + code)}", {"meta": {"youtube": {**yt, "publishAt": want}}})
        tracker.step(f"{CHANNEL}:{code}", "Thumbnail và SEO", "done", f"Dời giờ công khai YouTube sang {want} theo lịch web")
        if code in up:
            up[code]["publishAt"] = want
        done += 1
        print(line, "| đã dời")
    if done:
        uf.write_text(json.dumps(up, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã dời {done}/{len(jobs)} video.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main("--dry-run" in sys.argv)
