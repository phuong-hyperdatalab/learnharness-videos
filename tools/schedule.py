"""Lịch đăng của kênh: data/plan.json["schedule"] -> data/schedule.json (mã video -> giờ công khai).

  python tools/schedule.py          # tính lại và in lịch
Quy tắc (plan.json):
  "schedule": {"start": "2026-12-05", "time": "20:00:00+07:00", "weekdays": [0,1,2,3,4,5,6], "launch": 3}
  - launch: số video công khai cùng lúc ngày ra mắt (gói khởi đầu); launch_time: giờ của gói này (mặc định = time).
  - same_day_after_launch: true thì video đầu tiên sau gói ra mắt đăng ngay tối ngày ra mắt (giờ "time").
  - resume: {"from": "P0-03", "date": "2026-12-25"} thì từ video đó trở đi đăng lại bắt đầu ngày này (các video trước giữ ngày cũ); thêm "step_days": 2 để đăng cách ngày.
  - extra_days: {"P5-03": 1} thì từ video đó trở đi lùi thêm 1 ngày (ví dụ tránh ngày reset credit).
  - weekdays: thứ trong tuần được đăng (0 = thứ Hai ... 6 = Chủ nhật). Mỗi ngày tối đa 1 video sau gói ra mắt.
youtube.py và seed_channel.mjs đọc data/schedule.json, nên đổi nhịp chỉ cần sửa plan.json rồi chạy lại lệnh này.
"""
import json, sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build():
    plan = json.loads((ROOT / "data" / "plan.json").read_text(encoding="utf-8"))
    s = plan["schedule"]
    d, days, out = date.fromisoformat(s["start"]), set(s["weekdays"]), {}
    codes = [v[0] for v in plan["videos"]]
    for c in codes[: s.get("launch", 1)]:
        out[c] = f"{d.isoformat()}T{s.get('launch_time', s['time'])}"
    step = 1
    for i, c in enumerate(codes[s.get("launch", 1):]):
        rs = s.get("resume") or {}
        if c == rs.get("from"):
            d = date.fromisoformat(rs["date"])  # tạm dừng rồi đăng lại từ ngày này
            step = int(rs.get("step_days", 1))  # từ đây trở đi: cách step_days ngày một video
        elif not (i == 0 and s.get("same_day_after_launch")):
            d += timedelta(days=step)
        d += timedelta(days=int(s.get("extra_days", {}).get(c, 0)))  # lùi thêm từ video này trở đi
        while d.weekday() not in days:
            d += timedelta(days=1)
        out[c] = f"{d.isoformat()}T{s['time']}"
    (ROOT / "data" / "schedule.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sch = build()
    for c, t in sch.items():
        print(c, t)
    print(f"{len(sch)} video, từ {min(sch.values())[:10]} đến {max(sch.values())[:10]}")
