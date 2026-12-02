# Kho flow kịch bản

Mỗi tập chọn một flow (cấu trúc cảnh), một kiểu mở và một kiểu kết **trước** khi viết kịch bản. Lựa chọn ghi ở `data/flows.json` (`code, flow, hook, ending, why`), do trạm "Chọn flow" của `workflows/harness-pipeline.js` lập và `tools/script_lint.py` kiểm.

## Luật

- Không trùng flow với 2 tập đăng liền trước (theo `data/schedule.json`); không trùng kiểu mở và kiểu kết với tập liền trước.
- Mỗi phần P0–P5 dùng ít nhất 3 flow khác nhau.
- "Bạn giao cho agent…" mở đầu tối đa 1 trong 5 tập liên tiếp.
- Mỗi tập tối đa 1 lần cho mỗi cụm: "không phải… mà…", "đánh đổi", "hãy xem từng bước", "quay lại", "theo bài giảng".
- Hình: tối đa 3 cảnh có terminal, tối đa 4 chip mỗi tập.
- Độ dài 750–1.000 từ đọc; mỗi cảnh 40–90 từ; 5–12 cảnh.
- Tên cảnh theo nội dung tập, không dùng tên chung (hook, do-it-now, tradeoff).

## Flow

| Mã | Tên | Hợp với | File |
|---|---|---|---|
| F1 | Phản biện hiểu lầm | Tập khái niệm có một niềm tin sai phổ biến (P0, P1, P2, P3). | `flows/F1-phan-bien.md` |
| F2 | Trước/Sau | Có một thay đổi harness rõ ràng mà chạy cùng tác vụ hai lần thấy khác biệt (P0, P5). | `flows/F2-truoc-sau.md` |
| F3 | Debug một lỗi thật | Có một triệu chứng cụ thể lần ra được nguyên nhân gốc (P0, P2, P5). | `flows/F3-debug.md` |
| F4 | Thí nghiệm có đo | Nguồn có số liệu hoặc dự án cho phép so sánh định lượng (P1, P2, P5). | `flows/F4-thi-nghiem.md` |
| F5 | Mổ xẻ một file | Khái niệm gắn với một file cụ thể (feature_list.json, AGENTS.md, session-handoff.md). | `flows/F5-mo-xe-file.md` |
| F6 | Demo trực tiếp | Thực hành dsh hoặc dự án có lệnh chạy được (P4, P5). | `flows/F6-demo.md` |
| F7 | Tour mã nguồn theo một luồng | Kiến trúc dsh hoặc harness: đi theo một lời gọi hay sự kiện (P3, P4). | `flows/F7-tour-ma.md` |
| F8 | Phóng sự/case study | Có câu chuyện thật của một nhóm (OpenAI, Anthropic, cộng đồng) theo thời gian. | `flows/F8-phong-su.md` |
| F9 | So sánh kiến trúc | Có 2-3 lựa chọn cạnh tranh (subagent/team, chuỗi/vòng/đồ thị, Claude Code/Codex). | `flows/F9-so-sanh.md` |
| F10 | Nhật ký dự án | Dự án nhiều phiên hoặc chủ đề trạng thái theo thời gian (P1, P5). | `flows/F10-nhat-ky.md` |
| F11 | Mô phỏng từng vòng | Một cơ chế động chạy theo bước (cửa sổ ngữ cảnh, vòng maker/checker, WIP). | `flows/F11-mo-phong.md` |
| F12 | Hỏi đáp | Công cụ hoặc khái niệm có nhiều câu hỏi rời (thường dùng cho tập cuối một phần). | `flows/F12-hoi-dap.md` |

Kiểu mở: `flows/hooks.md` (H1 Con số bất ngờ, H2 Trích dẫn, H3 Lỗi thật trên màn hình, H4 Câu hỏi có đáp án, H5 Kết quả trước rồi tua lại, H6 Niềm tin phổ biến, H7 Ngày 1).
Kiểu kết: `flows/endings.md` (E1 Thử thách, E2 Câu hỏi mở, E3 Checklist 3 dòng, E4 Mẫu file/lệnh, E5 Cây quyết định, E6 Nối tập sau theo nội dung).

## Bảng chọn cho 32 tập (theo lịch đăng)

| Mã | Flow | Mở | Kết | Lõi nội dung và lý do |
|---|---|---|---|---|
| P0-01 | legacy |  |  | Đã đăng, khuôn cũ |
| P0-02 | legacy |  |  | Đã đăng, khuôn cũ |
| P4-01 | legacy |  |  | Đã đăng, khuôn cũ |
| P0-03 | F2 | H5 | E4 | Khái niệm repo-as-spec + bằng chứng OpenAI; trước/sau: tri thức trên Slack so với trong repo. |
| P0-04 | F3 | H3 | E5 | Khái niệm ngân sách ngữ cảnh, lost-in-middle, router; debug: vì sao agent phớt lờ quy tắc ở dòng 412. |
| P4-02 | F7 | H4 | E1 | dsh Cordis; viết plugin đầu tiên rồi đi theo nó qua service, effect, waterfall. |
| P1-01 | F11 | H1 | E3 | Khái niệm + dsh compaction; mô phỏng cửa sổ đầy dần, ngưỡng 80%, tóm tắt, giữ 16% của W − O. |
| P1-02 | F1 | H6 | E6 | Khái niệm pha khởi tạo; phản biện "cứ để agent vừa dựng môi trường vừa code". |
| P5-01 | F4 | H7 | E2 | Dự án 1; thí nghiệm agent trần vs harness tối giản, đo số tính năng pass. |
| P1-03 | F5 | H2 | E4 | Feature list; mổ xẻ feature_list.json từng trường và máy trạng thái. |
| P1-04 | F10 | H4 | E1 | Trạng thái sạch, entropy, OpenAI dọn ngày thứ Sáu; nhật ký một tuần của repo. |
| P4-03 | F6 | H3 | E3 | dsh capability seam; demo --dump-config, đổi provider mà tool không đổi. |
| P2-01 | F11 | H1 | E5 | Giới hạn WIP; mô phỏng agent mở 5 việc so với WIP = 1. |
| P2-02 | F1 | H6 | E2 | Tuyên bố xong quá sớm + dsh /goal; phản biện "unit test xanh là xong". |
| P5-02 | F2 | H5 | E4 | Dự án 2; starter so với AGENTS.md mạnh trên cùng các lượt yếu. |
| P2-03 | F4 | H4 | E1 | Test end-to-end; năm lỗi cài sẵn, tầng test nào bắt được lỗi nào. |
| P2-04 | F3 | H3 | E6 | Quan sát trong harness + case DAW; đoán mò vs đọc log runtime trên cùng một lỗi. |
| P4-04 | F7 | H2 | E3 | dsh pipeline sự kiện; đi theo một lời gọi tool tới dòng trong session log. |
| P5-03 | F10 | H7 | E2 | Dự án 3; phiên bị ngắt giữa chừng, phiên sau nhặt lại. |
| P3-01 | F11 | H1 | E5 | Loop engineering + autoresearch; mô phỏng từng vòng maker/checker. |
| P5-07 | F6 | H3 | E1 | Dự án 7; dựng vòng lặp đầu tiên và chạy thật. |
| P3-02 | F1 | H4 | E5 | Graph engineering; phản biện "thêm agent và nối thành đồ thị là tốt hơn", rồi khi nào đồ thị thật sự cần. |
| P5-08 | F10 | H7 | E3 | Dự án 8; nhật ký dựng đồ thị qua nhiều phiên. |
| P3-03 | F9 | H2 | E2 | Mổ xẻ harness Claude Code và Codex; bảng so sánh thành phần. |
| P3-04 | F7 | H5 | E4 | Mổ xẻ dsh: harness tách khỏi mô hình; tour mã nguồn. |
| P4-05 | F6 | H3 | E1 | Skills trong dsh; tạo skill đầu tiên và gọi nó. |
| P4-06 | F9 | H6 | E6 | Subagent và agent team; chọn khi nào. |
| P5-04 | F3 | H7 | E3 | Dự án 4 đánh chỉ mục tăng dần; chỉ mục cũ khi file đổi, lần ra và sửa. |
| P5-05 | F4 | H1 | E2 | Dự án 5 hỏi đáp có căn cứ; đo trả lời có/không trích dẫn. |
| P5-06 | F8 | H2 | E5 | Dự án 6 quan sát khi chạy; kể một sự cố như phóng sự. |
| P4-07 | F6 | H7 | E4 | Harness Flow 6 nhóm; demo chạy một flow từ đầu tới cuối. |
| P4-08 | F12 | H4 | E1 | Harness Map; 5 câu hỏi về agent mà Map trả lời được. |
