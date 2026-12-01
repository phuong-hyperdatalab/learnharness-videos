# Rà soát kiến thức learnharness.org (01/12/2026)

Tạo lại phần số liệu bằng `python tools/sources.py fetch` rồi `python tools/sources.py site` (kết quả máy đọc: `data/review/site-drift.json`).

## Kết luận

learnharness.org (repo `Learning-Harness/harness-landing-page`) chép phần Bài giảng, Dự án và Tài nguyên từ `walkinglabs/learn-harness-engineering` (thư mục `docs/vi`) **một lần, ngày 11/06/2026**, và chưa đồng bộ lại. Nguồn gốc đã có thêm khoảng 5 tháng sửa đổi (commit mới nhất 24/11/2026). Vì vậy kênh **không lấy kiến thức từ learnharness.org**, mà đọc thẳng nguồn gốc ở bản mới nhất, có mốc commit và review lại khi nguồn đổi.

| Nhóm | Số file | Ý nghĩa |
|---|---|---|
| Có ở nguồn, thiếu trên site | 14 | Bài 13, Bài 14, Dự án 07, Dự án 08, cả chuyên mục Mổ xẻ harness |
| Có trên cả hai nhưng site đã cũ | 27 | Cả 12 bài giảng, 6 dự án, trang Tài nguyên |
| Chỉ có trên site | 1 | Bài dịch `goonnguyen.substack.com_p_harness-engineering-la-gi.md` (không thuộc khóa học) |

## 1. Nội dung mới mà site chưa có

| Nội dung | Ngày vào nguồn | Video dùng |
|---|---|---|
| Bài 13 Loop engineering (kèm prompt maker/checker, mẫu goal và loop-state) | 09/07/2026 | P3-01 |
| Dự án 07 Vòng lặp đầu tiên | 09/07/2026 | P5-07 |
| Bài 14 Graph engineering | 04/08/2026 | P3-02 |
| Dự án 08 Đồ thị đầu tiên | 04/08/2026 | P5-08 |
| Chuyên mục Mổ xẻ harness: Claude Code, Codex, DeepSeek Harness, Pi | 19/08/2026 | P3-03, P3-04 |

## 2. Số liệu đã được nguồn sửa hoặc gỡ (site vẫn giữ bản cũ)

Nguồn đã rà bằng chứng hai đợt (30/09/2026 và 22/10/2026, PR #92 "correct cited course data"): sửa số không có nguồn, gắn link cho số có nguồn, và ghi rõ ví dụ nào là giả định. Một số chỗ tiêu biểu trong bản tiếng Việt:

| Bài | Site đang nói | Nguồn hiện nay |
|---|---|---|
| 01 | Agent mạnh nhất cuối 2025 đạt khoảng 50–60% trên SWE-bench Verified | Claude Sonnet 4.5 đạt 77,2% (Anthropic, 29/09/2025), có link |
| 01, 09 | Thí nghiệm Opus 4.5: harness đầy đủ cho ra "trò chơi chơi được hoàn toàn" | Gameplay cốt lõi chạy được; vật lý và màn chơi vẫn còn lỗi, ứng dụng chưa hoàn thành |
| 01 | 3 kỹ sư OpenAI mở 1.500 PR | Nhóm tăng lên 7 kỹ sư; khoảng 1.500 PR được hợp nhất, 3,5 PR mỗi kỹ sư mỗi ngày |
| 01 | Thêm AGENTS.md giúp "hiệu quả ngữ cảnh tốt hơn khoảng 60%" | Đã bỏ con số; chỉ nói agent tuân theo quy ước và tự kiểm tra được |
| 05 | Harness tốt rút thời gian dựng lại từ 15 phút còn 3 phút | Đã bỏ con số |
| 10 | Test end-to-end chỉ tăng từ 2 giây lên 15 giây | Đã bỏ con số |
| 11 | "Hiệu quả chênh nhau 3 lần" | Đã bỏ; thay bằng lập luận về hợp đồng và bằng chứng |
| 12 | Sau 12 tuần build pass chênh 29 điểm, test pass 34 điểm, khởi động phiên nhanh hơn 85% "là khác biệt được quan sát" | Ghi rõ là dự án **giả định**, bỏ các con số |
| 12 | Anthropic dùng sprint cho Sonnet 4.5 | Harness đầu tiên xây cho Opus 4.5; Opus 4.6 bỏ lớp sprint |

Ngoài ra bản tiếng Việt của cả 12 bài đã được biên tập lại câu chữ, thêm link sang bản tiếng Anh/Trung và thư mục `code/`, sửa link hỏng (HumanLayer, Goodreads, feature_list.json), và Dự án 02 có thêm giao thức chạy thí nghiệm, chỉ số và sản phẩm cần nộp.

## 3. Phần riêng của site cần lưu ý

- 13 Nguyên lý (`lib/principles/*`) và Spec Driven Development là nội dung viết riêng cho site, không có nguồn gốc để đối chiếu tự động. Video nào dùng phần này phải qua reviewer Sự thật như mọi nguồn khác. Plan hiện tại chưa dùng.
- SDD mới xong bài 01 trên 5; trang `/khai-niem` chưa có (đang chuyển hướng).

## 4. DeepSeek Harness thay đổi rất nhanh

- Bản hiện tại 0.2.3-alpha.3 (28/11/2026), vẫn là developer preview, README ghi rõ sẽ có thay đổi phá vỡ tương thích. Thư mục `docs/upgrade-guide/` có 19 bản hướng dẫn nâng cấp, từ 0.1.7 đến nay.
- Vì vậy nguồn `dsh` được đánh dấu `volatile` trong `data/sources.json`; mọi video phần P3/P4 có reviewer DeepSeek Harness riêng kiểm tra lệnh, tên gói và sự kiện ở bản mới nhất.

## 5. Việc nên làm cho chính learnharness.org (ngoài phạm vi kênh)

Đồng bộ `docs/vi` của site với nguồn gốc, thêm Bài 13–14, Dự án 07–08 và chuyên mục Mổ xẻ harness. `python tools/sources.py site` liệt kê chính xác file cần chép.
