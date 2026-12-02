# Review nội dung nhiều agent

Kênh này giảng lại kiến thức từ các repo đang thay đổi: khóa Learn Harness Engineering được sửa số liệu và thêm bài mới hằng tháng, còn DeepSeek Harness đang ở developer preview nên lệnh và API đổi theo từng bản. Vì vậy mỗi kịch bản phải qua một hội đồng review trước khi lồng tiếng, và được review lại tự động khi nguồn của nó đổi.

## 1. Ba lớp kiểm tra

| Lớp | Ai làm | Khi nào |
|---|---|---|
| Đo độ lệch nguồn | `tools/sources.py` (không dùng model) | Mỗi lần chạy pipeline và định kỳ hằng tuần (`watch`) |
| Hội đồng review | 4 agent reviewer song song + 1 agent trọng tài | Sau khi viết kịch bản, và khi `watch` báo nguồn đổi |
| Cổng chặn | `tools/review_gate.py check` (không dùng model) | Trước trạm Lồng tiếng; trạm sau không chạy nếu cổng chặn |

Cổng chặn khi: chưa có `review/verdict.json`, verdict khác `pass`, `script.md` bị sửa sau review, hoặc một nguồn của video đã đổi sau commit được review.

## 2. Nguồn và mốc

`data/sources.json` liệt kê các repo nguồn (`sources`) và từng tài liệu được dùng (`refs`). Mỗi video trong `data/plan.json` gắn với danh sách ref. Mỗi nguồn có `pin`: commit gần nhất đã được đối chiếu.

- Kịch bản luôn viết từ bản mới nhất (`python tools/sources.py path <ref>` cho ra đường dẫn ở HEAD).
- **Không dùng learnharness.org làm nguồn.** Trang web là bản sao tháng 6/2026 của khóa học; `sources.py site` liệt kê những gì đã cũ (xem `data/knowledge-audit.md`).
- Sau một đợt review mà mọi video bị ảnh hưởng đã pass, điều phối viên chạy `python tools/sources.py pin <nguồn>` để dời mốc.

## 3. Bốn reviewer

Mỗi reviewer đọc `script.md` của tập, các ref của video ở HEAD, và chỉ ghi vào `episodes/<tập>/review/<vai>.json`:

```json
{"role": "su-that", "source_commits": {"lhe": "<sha>"},
 "findings": [{"severity": "cao|vua|thap", "segment": "s03-...", "claim": "câu trong kịch bản",
               "problem": "sai / thiếu nguồn / đã cũ / ...", "evidence": "ref + đường dẫn + dòng, hoặc URL đã mở",
               "fix": "đề xuất câu thay thế"}],
 "notes": "1-3 câu"}
```

Reviewer **không sửa** `script.md`.

| Vai | File | Kiểm tra |
|---|---|---|
| Độ mới nguồn | `nguon.json` | Chạy `python tools/sources.py drift --video <MÃ>` và `diff <ref>` cho ref bị đổi. Mỗi ý trong kịch bản phải còn đúng với bản HEAD: bài đã được viết lại, số liệu đã sửa, link đã đổi, phần bị xoá. Nêu cả ý mới quan trọng ở nguồn mà kịch bản bỏ sót. |
| Sự thật | `su-that.json` | Mọi con số, ngày tháng, tên người, trích dẫn, tên sản phẩm phải truy được về ref (ghi đường dẫn và dòng) hoặc URL mà nguồn dẫn và reviewer đã mở. Số liệu nguồn ghi là "minh họa" hoặc không có nguồn thì kịch bản phải nói rõ là minh họa hoặc bỏ. Không có bằng chứng thì là `cao`. |
| DeepSeek Harness | `dsh.json` | Chỉ áp dụng khi video có ref thuộc nguồn `dsh`, `installer`, `flow`, `map` (nếu không, ghi `findings: []` và `notes: "không áp dụng"`). Mọi lệnh, tên gói, sự kiện, khoá cấu hình, phiên bản nhắc trong kịch bản phải tồn tại ở HEAD (dùng `git grep` trong `.cache/sources/<nguồn>`). Đọc `docs/upgrade-guide/` của dsh từ commit pin đến HEAD để bắt thay đổi phá vỡ. Nhắc rằng dsh là developer preview nếu kịch bản hướng dẫn cài đặt. |
| Sư phạm và nhất quán | `su-pham.json` | Thuật ngữ thống nhất với các tập đã có và bản dịch docs/vi; không phóng đại ("chắc chắn", "luôn luôn") khi nguồn không nói vậy; kịch bản theo đúng flow, kiểu mở và kiểu kết ghi trong data/flows.json (FLOWS.md, flows/), không đòi khuôn chung (không yêu cầu câu đánh đổi cuối mỗi phần hay câu chuyển cố định); đọc data/review/<MÃ>-lint.json, lỗi lint là `vua`; tập này không mâu thuẫn tập trước/sau; nếu nhắc tập sau thì đúng tập đăng kế tiếp theo data/schedule.json. |

## 4. Trọng tài

Đọc 4 file, gộp trùng, rồi quyết định:

- `pass`: không còn phát hiện `cao`; phát hiện `vua` đã được chấp nhận có lý do ghi trong summary.
- `fix`: có phát hiện `cao` sửa được bằng cách viết lại câu. Pipeline giao lại cho agent viết kịch bản sửa đúng các mục đó, rồi chạy lại hội đồng một lần.
- `block`: nguồn mâu thuẫn nhau, hoặc nội dung video không còn đứng được (ví dụ tính năng dsh đã bị bỏ). Dừng, chờ Lam quyết định.

Ghi kết luận bằng `python tools/review_gate.py record episodes/<tập> <verdict> "<tóm tắt>"`, rồi cập nhật tracker bước "Review nội dung" (`done` khi pass, `doing` khi fix, `blocked` khi block). Trọng tài không sửa kịch bản.

## 5. Chạy

- Trong dây chuyền: trạm 2 của `workflows/harness-pipeline.js`, tự động.
- Review riêng hoặc định kỳ: gọi Workflow với `scriptPath` = `workflows/harness-review.js`. `args` là danh sách mã; để trống thì workflow tự chạy `sources.py watch` rồi review lại mọi tập có kịch bản đang bị cổng chặn.
- Chỉ đo, không dùng model (đặt lịch Windows Task Scheduler hằng tuần được): `python tools/sources.py watch`. Lệnh này ghi chú bước "Review nội dung" trên tracker cho video cần review lại.

Video **đã đăng** mà nguồn đổi: trọng tài ghi trong summary cần đính chính gì (bình luận ghim, sửa mô tả, hoặc làm video cập nhật). Không tự sửa video đã đăng.
