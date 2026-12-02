# Quy trình sản xuất một tập

## Dây chuyền nhiều agent

Sản xuất chạy theo `workflows/harness-pipeline.js`, Claude ở luồng chính làm điều phối. Mỗi trạm là một agent một nhiệm vụ, các video chạy gối nhau:

0. Chọn flow: flow (F1–F12), kiểu mở (H1–H7), kiểu kết (E1–E6) cho tập, ghi `data/flows.json` (FLOWS.md).
1. Kịch bản: fetch nguồn, đọc các ref của video ở HEAD, viết `script.md` theo flow; rồi lint chống lặp `python tools/script_lint.py <MÃ>` phải exit 0.
2. Review: 4 reviewer song song (độ mới nguồn, sự thật, DeepSeek Harness, sư phạm) + trọng tài; nếu `fix` thì sửa kịch bản và review lại một lần; không `pass` thì dừng. Chi tiết ở `REVIEW.md`.
3. Lồng tiếng: qua cổng `review_gate.py check`, rồi ElevenLabs giọng kênh, `durations.json`.
4. Hoạt hình: Manim + render 1080p60, model Fable.
5. Ghép: phụ đề, ghép video, thumbnail, SEO.
6. QA và kanban: kiểm tra lại cổng review, khung hình, thời lượng, đưa bản dựng lên R2 (qua tracker, có version). Pipeline dừng ở đây; không đăng YouTube.

Video hỏng ở trạm nào dừng ở đó, video khác vẫn chạy. Chạy lại cùng danh sách thì trạm đã xong được bỏ qua.

## Các bước

Mọi lệnh chạy từ thư mục gốc `D:/Project/LearnHarnessVideos`, mỗi lệnh một dòng riêng (không nối `&&`).

0. **Nguồn:** `python tools/sources.py fetch`, rồi `python tools/sources.py drift --video <MÃ>`. Đường dẫn tài liệu ở HEAD: `python tools/sources.py path <REF>`. Không dùng learnharness.org.
1. **Kịch bản** `episodes/<mã>-<slug>/script.md`, cấu trúc cảnh theo flow của tập (FLOWS.md, flows/<flow>.md, data/flows.json), mở/kết theo kiểu đã chọn, tên cảnh theo nội dung (không dùng hook/do-it-now); 5–12 đoạn, 750–1.000 từ; lint `python tools/script_lint.py <MÃ>` exit 0. Định dạng file:
   - Dòng 1: `# <MÃ> · <tiêu đề>`; ghi chú về kịch bản 2 cột; độ dài mục tiêu.
   - Dòng `Nguồn:` liệt kê ref và commit ngắn ở HEAD, ví dụ `L05 (lhe@fe2c4eb), DSH-COMPACTION (dsh@841f76d)`.
   - Các đoạn `## sNN-slug`; dòng bắt đầu bằng `>` là cột hình (không đọc), còn lại là lời đọc.
   - Lệnh, đường dẫn file, tên sự kiện dsh: lời đọc nói thành lời ("chạy lệnh dsh web"), dòng `>` ghi chính xác ký tự để làm khối terminal.
   - Số liệu: chỉ dùng số có trong nguồn ở HEAD. Nguồn ghi là giả định/minh họa thì lời đọc nói "ví dụ giả định".
2. **Review:** theo `REVIEW.md`. Kết quả ở `review/`, verdict ghi bằng `python tools/review_gate.py record ...`.
3. **Lồng tiếng** (tốn credit, chỉ sau khi `python tools/review_gate.py check episodes/<tập>` trả OK):
   `python tools/tts.py --script episodes/<tập>/script.md`, rồi `python tools/episode.py durations episodes/<tập>`.
   Hạn mức ElevenLabs (Lam chọn 02/12/2026): key dùng chung với SWD/FL, gói 131.000 ký tự/chu kỳ (reset ngày 24, 13:48); kênh Harness tối đa **65.000 ký tự/chu kỳ** (`voice.json["budget"]`). `tools/tts.py` ghi sổ `data/tts_usage.json` và dừng (exit 3) khi vượt; `python tools/tts.py --budget` xem còn bao nhiêu, `--chars <script...>` xem có đủ không. Chia theo lịch cách ngày: chu kỳ 24/12–24/01 lồng P0-03 → P4-04 (15 tập, ~63.000 ký tự, đăng 25/12 → 22/01); chu kỳ 24/01–24/02 lồng P5-03 → P4-08 (14 tập, ~58.000, đăng 25/01 → 20/02; lùi 1 ngày để có nửa ngày sau reset).
   Từ khó đọc (dsh, Cordis, harness...) thêm vào `lexicon` trong `voice.json` của repo này (không sửa voice.json của kênh khác).
4. **Hoạt hình:** `episodes/<tập>/scenes/<mã_gạch_dưới>.py`, `from harness import *`, mỗi đoạn `## sNN-...` là một class `SNN<Tên>(Scene)` dài đúng `durations.json`. Thêm `Thumbnail(Scene)`.
   - Nháp: `bash tools/render_all.sh episodes/<tập>/scenes/<file>.py -ql`, trích khung cuối từng cảnh, xem ảnh, sửa đến khi sạch.
   - Thật: `bash tools/render_all.sh episodes/<tập>/scenes/<file>.py -qh`
5. **Phụ đề:** `python tools/episode.py srt episodes/<tập>`
6. **Ghép:** `python tools/episode.py assemble episodes/<tập> <tên_file_manim_không_đuôi>`; thumbnail lấy từ `media/images/<file>/Thumbnail_ManimCE_v0.22.1.png`.
7. **SEO** `episodes/<tập>/seo.md`, cùng mẫu với SWD (`**Tiêu đề:**`, `**Mô tả:**` có mốc thời gian, `**Thẻ:**`, `**Shorts gợi ý:**`; `tools/youtube.py` đọc đúng các nhãn này). Mục Tham khảo: link GitHub của từng ref ở commit trong `review/verdict.json`, và dòng "Khóa học đầy đủ: learnharness.org".
8. **Tracker và R2** (mã `harness-vn:<MÃ>`): `stage ... "Thumbnail và SEO"`; `python tools/tracker.py upload harness-vn:<MÃ> <thư mục>/<mã>-final.mp4 render "<ghi chú>" new` tạo version N (khoá R2 `harness-vn/<MÃ>/v<N>/render/...`, bucket fl-studio-assets), rồi tải cùng version N: subs/vi.srt (subtitle), thumbnail.png (thumbnail), script.md (script), review/verdict.json (review), seo.md (other). Không đăng YouTube, không chuyển "Đã đăng".

Agent trong dây chuyền không commit, không sửa `templates/`, `tools/`, `data/sources.json` hay tập của agent khác; điều phối viên commit sau mỗi đợt.
