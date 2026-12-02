# LearnHarnessVideos: xưởng sản xuất kênh DeepSeek Harness Engineering

Kênh YouTube tiếng Việt đi kèm khóa học DeepSeek Harness Engineering trên learnharness.org: vì sao AI coding agent cần harness, cách giữ ngữ cảnh và trạng thái, cách kiểm chứng, các kỹ thuật mới (loop, graph), và thực hành trên DeepSeek Harness (`dsh`).

Đây là dự án video thứ ba trên **cùng một hệ thống** với kênh FL (`../fl-pilot`) và kênh Kiến trúc phần mềm hiện đại (`../SWD-Videos`):

| Phần dùng chung | Ở đâu |
|---|---|
| Tracker, kanban, lịch đăng | fl-studio (https://fl-studio.hyperdatalab.workers.dev), kênh `harness-vn` |
| Khoá API (tracker, ElevenLabs) | `.env` của repo này, nếu thiếu thì `../fl-pilot/.env`, `../fl-studio/.env` (không chép khoá sang) |
| Giọng đọc | ElevenLabs `Jm5cgWlt6F9yZdt6v8PC`, model `eleven_v3` (`voice.json`, giống hai kênh kia) |
| Ngữ pháp hình v2 | `templates/bbg.py` chép nguyên từ SWD-Videos; phần riêng kênh ở `templates/harness.py` |
| Manim qua Docker, ffmpeg | `tools/render.sh`, `tools/render_all.sh`, `tools/episode.py` (giống SWD) |
| Dây chuyền nhiều agent | `workflows/harness-pipeline.js` (cùng khung với `swd-pipeline.js`, thêm trạm Review) |
| Tải lên YouTube | `tools/youtube.py`, `tools/schedule_sync.py` (cần OAuth riêng cho kênh này trong `.youtube/`) |

Khác biệt chính so với SWD: nguồn kiến thức là các repo **đang thay đổi**, nên kênh có thêm lớp quản lý nguồn và hội đồng review nhiều agent (xem `REVIEW.md`).

## Cấu trúc

```
data/plan.json               kênh, brief, 6 phần, 32 video theo thứ tự đăng, ref nguồn của từng video
data/sources.json            repo nguồn + commit đã review (pin) + 48 ref (bài giảng, dự án, tài liệu dsh...)
data/knowledge-audit.md      rà soát learnharness.org: phần nào đã cũ so với nguồn gốc
data/review/                 drift.json, site-drift.json, báo cáo review theo ngày
templates/bbg.py             ngữ pháp hình v2 (chép từ SWD-Videos, không sửa ở đây)
templates/harness.py         tên kênh, terminal(), icon_agent/loop/plugin
tools/sources.py             fetch nguồn, đo độ lệch pin..HEAD, so site với nguồn, watch định kỳ
tools/review_gate.py         ghi verdict review, cổng chặn trước lồng tiếng, bảng trạng thái
tools/seed_channel.mjs       tạo/cập nhật kênh harness-vn + ref + 32 video trên tracker (chạy lại an toàn)
tools/tracker.py, tts.py, episode.py, render*.sh, youtube.py, schedule_sync.py   như SWD
workflows/harness-pipeline.js   kịch bản → review → lồng tiếng → hoạt hình → ghép → QA
workflows/harness-review.js     review định kỳ/theo yêu cầu, báo cáo cho Lam
episodes/<mã>-<slug>/        script.md, review/, audio/, scenes/, subs/, seo.md, thumbnail.png
```

## Lịch đăng

Nén tối đa trong giới hạn của YouTube: ra mắt P0-01 lúc 15h thứ Ba 01/12/2026, P0-02 20h cùng ngày, P4-01 20h 02/12; tạm dừng chờ credit lồng tiếng, từ 25/12/2026 cách ngày 1 video lúc 20h, từ P5-03 lùi thêm 1 ngày (25/01), video cuối P4-08 ngày 20/02/2027. Từ 02/12/2026 pipeline dừng ở bản dựng trên R2, không tự đăng YouTube. Lịch tính từ `plan.json["schedule"]` bằng `python tools/schedule.py` ra `data/schedule.json`; `youtube.py` và `seed_channel.mjs` đọc file này. Muốn thưa lại (ví dụ thứ Ba, Năm, Bảy) chỉ cần sửa `weekdays` rồi chạy lại lệnh.

Giới hạn cần nhớ: quota YouTube Data API mặc định 10.000 đơn vị/ngày, mỗi video tốn khoảng 2.050 (video 1.600, phụ đề 400, thumbnail 50), tức tối đa 4 video/ngày, nên cần tải lên trước theo lô và hẹn giờ công khai. Kênh phải xác minh số điện thoại để đặt thumbnail riêng và tải video dài hơn 15 phút.

## Lệnh thường dùng

```powershell
python tools/sources.py fetch                # tải bản mới nhất của mọi nguồn vào .cache/sources
python tools/sources.py drift                # video nào có nguồn đổi so với mốc đã review
python tools/sources.py site                 # learnharness.org lệch nguồn gốc bao nhiêu
python tools/review_gate.py status           # bảng 32 video: kịch bản, review còn hợp lệ không
node tools/seed_channel.mjs --dry-run        # xem trước rồi bỏ --dry-run để tạo kênh trên tracker
```

Sản xuất: gọi Workflow với `scriptPath` = `workflows/harness-pipeline.js`, `args` = danh sách mã, ví dụ `["P0-01","P0-02","P4-01"]`.
Review định kỳ: Workflow `workflows/harness-review.js` với `args` rỗng (hoặc đặt lịch `python tools/sources.py watch` hằng tuần).

Các bước kanban của kênh: Kế hoạch, Đối chiếu nguồn, Kịch bản, Review nội dung, Lồng tiếng, Sơ đồ và hoạt hình, Phụ đề, Dựng, Thumbnail và SEO, Đã đăng (bước 9), Đã phân tích.
