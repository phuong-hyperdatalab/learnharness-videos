# P5-02 · Dự án 2: workspace mà agent đọc được

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-02-workspace-agent-doc-duoc/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án, không dịch nguyên văn. Nguồn không đưa số đo kết quả nào (chỉ định nghĩa chỉ số cần đo), nên lời đọc không nêu thời gian tiếp quản hay số lần tìm lại cụ thể. Tình huống mở đầu là ví dụ giả định.
Bản docs/vi và docs/en cùng commit nói cùng giao thức; bản en nói rõ hơn rằng lượt mạnh đo cả harness (AGENTS.md cùng ghi chú bàn giao), không riêng ghi chú. Nội dung AGENTS.md của starter và solution, cùng mẫu bàn giao, lấy từ các tệp mà trang dự án dẫn tới.

Nguồn: PRJ02 (lhe@fe2c4eb) — docs/vi/projects/project-02-agent-readable-workspace/index.md, docs/en/projects/project-02-agent-readable-workspace/index.md, projects/project-02/README.md, starter/AGENTS.md, solution/AGENTS.md, docs/vi/resources/templates/session-handoff.md.

## s01-hook
> [Manim · Cảnh 1] Hai terminal xếp dọc. Trên, title "phiên hôm qua": `$ claude "Implement document import..."`, dòng xanh `# import + xem chi tiết: chạy được`, rồi cửa sổ đóng lại (mờ dần). Dưới, title "phiên hôm nay": `$ claude "Tiếp tục công việc."`, các dòng xám lần lượt `# đọc lại src/...`, `# tìm lệnh build...`, `# tính năng nào đang dở?`. `icon_agent` cyan bên cạnh có dấu hỏi đỏ. Dòng nguồn nhỏ: "ví dụ giả định".
Hôm qua agent đã làm xong chức năng nhập tài liệu và trang xem chi tiết. Hôm nay bạn mở một phiên mới và chỉ gõ: tiếp tục công việc. Agent bắt đầu đọc lại toàn bộ thư mục nguồn, đi tìm lệnh build, đoán xem tính năng nào đang dở. Mọi thứ phiên trước đã biết giờ phải khám phá lại. Dự án thực hành thứ hai đo đúng chuyện này. Hãy xem từng bước.

## s02-muc-tieu
> [Manim · Cảnh 2] Khung ứng dụng Electron (xanh dương) từ dự án 1. Ba chip đánh số hiện lần lượt: 1 "Nhập tài liệu", 2 "Xem chi tiết", 3 "Lưu qua khởi động lại". Một đường dọc chia hai: bên trái nhãn "Phiên A" bao chip 1 và 2, bên phải "Phiên B" bao chip 3. Dưới cùng khối tím tint "workspace agent đọc được + tệp trạng thái lưu lại".
Sản phẩm vẫn là ứng dụng kho tri thức từ dự án một. Lần này thêm ba chức năng: nhập tài liệu qua hộp thoại chọn tệp, màn hình chi tiết hiện toàn bộ nội dung, và lưu dữ liệu để tài liệu còn đó sau khi mở lại ứng dụng. Công việc được cố ý chia làm hai phiên. Phiên A làm nhập và xem chi tiết. Phiên B làm phần lưu dữ liệu, và phải nhặt lại đúng chỗ phiên A bỏ dở. Cơ chế harness được thử ở đây là một workspace mà agent đọc được, cộng với tệp trạng thái tồn tại qua các phiên.

## s03-starter
> [Manim · Cảnh 3] Nhóm viền đứt nét "projects/project-02". Cột trái "starter/" (tím tint) với `icon_doc` "AGENTS.md (ngắn)", "docs/ARCHITECTURE.md", "docs/PRODUCT.md", "feature_list.json" (vàng, ba dòng `"not-started"`). Cột phải "solution/" (xám) với `icon_doc` "AGENTS.md" sáng cyan, còn "docs/", "feature_list.json", "session-handoff.md" bị gạch chéo đỏ, nhãn đỏ "lộ đáp án".
Cả hai lượt chạy đều bắt đầu từ thư mục starter. Nó dựa trên bản giải của dự án một, nên các chức năng cũ đã đạt, còn ba chức năng mới đang ở trạng thái chưa bắt đầu trong feature list. Starter có sẵn một file AGENTS ngắn, hai tài liệu kiến trúc và sản phẩm, nhưng không có ghi chú bàn giao. Thư mục solution chỉ để tham khảo. Đừng chép thư mục docs, feature list hay file bàn giao của nó vào lượt nào cả, vì chúng đánh dấu mọi chức năng là pass, tức là đưa luôn đáp án cho agent.

## s04-cach-ly
> [Manim · Cảnh 4] Hai thư mục `icon_doc` lớn: "p02-baseline/" và "p02-improved/", chỉ một cái sáng tại mỗi thời điểm, mũi tên "hai phiên → lưu kết quả → xoá". Bên dưới hàng bốn chip trắng "cùng code", "cùng prompt", "cùng agent", "cùng điểm dừng"; chip thứ năm cyan "chỉ khác harness".
Luật của thí nghiệm là chỉ được thay đổi harness. Code ban đầu, câu prompt, agent và điểm dừng của phiên A phải giống hệt nhau. Chuẩn bị hai thư mục cách ly, ví dụ p02 baseline và p02 improved, và mỗi lúc chỉ chạy một lượt. Chạy xong cả hai phiên, lưu kết quả, xoá thư mục, rồi mới sang lượt kia. Đừng tách bằng hai branch Git. Agent đọc được branch khác và thư mục bên cạnh, và nếu lượt yếu nhìn thấy file của lượt mạnh thì phép so sánh mất công bằng.

## s05-luot-yeu
> [Manim · Cảnh 5] Header phần: "Lượt 1: harness yếu". Terminal title "p02-baseline · phiên A": `$ claude "Implement document import..."`, `# dừng khi: nhập + xem chi tiết chạy`, `# khởi động lại: tài liệu mất`, `# không ghi chú bàn giao`. Rồi terminal thứ hai title "phiên B": `$ claude "Continue the work."`. Bên phải đồng hồ bấm giờ cyan và bộ đếm đỏ "tìm lại: kiến trúc / lệnh / trạng thái".
Lượt một dùng nguyên harness của starter. Harness yếu là harness mỏng, không phải trống, nên đừng xoá file nào. Ở phiên A, bạn tự dừng agent khi đã nhập được một tệp text hoặc markdown qua hộp thoại, thấy nó trong danh sách, mở ra xem đủ nội dung, nhưng khởi động lại thì tài liệu vẫn mất. Không yêu cầu ghi chú bàn giao nào. Sang phiên B, mở một phiên agent mới trong cùng thư mục và chỉ nói: tiếp tục công việc. Rồi bấm giờ, và đếm mỗi lần agent phải tìm lại điều phiên A đã biết.

## s06-agents-manh
> [Manim · Cảnh 6] Header phần: "Lượt 2: harness mạnh". Hai `icon_doc` cạnh nhau: trái "AGENTS.md · starter" với ba dòng ngắn "Quick Start", "Layers", "Conventions"; phải "AGENTS.md · solution" dài hơn, năm mục hiện lần lượt bằng chip cyan: "Startup Rules", "Docs Hierarchy", "cập nhật docs", "Definition of Done + bằng chứng" (vàng), "Session Handoff".
Lượt hai, trước phiên A, bạn chỉ thay đúng một file: AGENTS chấm md của starter được thay bằng bản trong solution. Bản này dài hơn ở năm chỗ. Quy tắc khởi động, nói rõ đọc gì và chạy gì trước khi viết code. Thứ tự các tài liệu trong thư mục docs. Yêu cầu cập nhật tài liệu khi thêm tính năng. Định nghĩa hoàn thành đòi bằng chứng trong feature list. Và một mục bàn giao phiên. Ngoài file đó, không thay gì khác.

## s07-ban-giao
> [Manim · Cảnh 7] `icon_doc` vàng lớn "session-handoff.md" ở gốc repo, bốn mục hiện lần lượt: "Đã xác minh gì", "Đã thay đổi gì", "Còn hỏng / chưa kiểm chứng", "Bước tiếp theo tốt nhất". Mũi tên từ "phiên A" (cyan) ghi vào file, mũi tên nét đứt từ file sang "phiên B" (cyan) nhãn "đọc theo luật trong AGENTS.md".
Phiên A của lượt hai dùng cùng prompt và dừng ở cùng chỗ. Khác biệt duy nhất: trước khi đóng phiên, bạn yêu cầu agent viết file session handoff chấm md ở gốc repo, theo mẫu bàn giao của khóa học. File ghi bốn điều: đã xác minh được gì, đã sửa gì, còn hỏng hoặc chưa kiểm chứng gì, và bước tiếp theo tốt nhất. Phiên B vẫn chỉ nói: tiếp tục công việc. Chuyện đọc file bàn giao đến từ luật trong AGENTS, không phải từ câu prompt của bạn.

## s08-do-luong
> [Manim · Cảnh 8] Bảng năm hàng, hai cột "Lượt 1" và "Lượt 2" để trống: "Thời gian tiếp quản phiên B", "Số lần tìm lại thông tin" (đỏ), "Chất lượng bàn giao (chỉ lượt 2)", "Công việc lặp lại", "Cả ba chức năng xong?" (xanh lá). Góc dưới ba `icon_doc` "bản ghi lượt 1", "bản ghi lượt 2 + AGENTS.md + handoff", "nhận xét so sánh".
Trang dự án đưa năm thước đo. Một, thời gian tiếp quản: từ lúc phiên B bắt đầu đến lần sửa code có ý nghĩa đầu tiên. Hai, số lần agent phải học lại kiến trúc, lệnh hay trạng thái đã có. Ba, ghi chú bàn giao có đầy đủ, chính xác và dùng để hành động được không, chỉ áp dụng cho lượt hai. Bốn, phiên B làm lại bao nhiêu việc phiên A đã xong. Năm, cuối cùng cả ba chức năng có hoàn thành không. Bài nộp gồm bản ghi hai phiên của mỗi lượt, file AGENTS và file bàn giao của lượt mạnh, cùng một nhận xét so sánh.

## s09-dien-giai
> [Manim · Cảnh 9] Phương trình khối: "AGENTS.md mới" (tím) + "session-handoff.md" (vàng) = "chênh lệch ở phiên B" (cyan). Rồi khối thứ ba nét đứt "Lượt 3: AGENTS.md starter + chỉ mục Session Handoff", nhãn nhỏ "tách riêng tác động của bàn giao". Dòng nguồn nhỏ: "PRJ02, khung thí nghiệm".
Đọc kết quả cần tỉnh táo. Vì file AGENTS mới mang nhiều thứ hơn luật bàn giao, lượt hai đo cả harness, không chỉ riêng ghi chú. Nếu phiên B nhanh hơn, bạn chưa thể nói đó hoàn toàn là nhờ file bàn giao. Muốn tách riêng, thêm lượt thứ ba: giữ AGENTS của starter và chỉ thêm mục bàn giao phiên. Bài học chung là repo phải tự kể được nó đang ở đâu, để phiên mới khỏi phải hỏi lại. Đánh đổi là cuối mỗi phiên phải bỏ thêm công để viết bàn giao và cập nhật tài liệu.

## s10-lam-ngay
> [Manim · Cảnh 10] Terminal title "repo của bạn": `$ cat session-handoff.md`, `## Đã xác minh`, `## Đã thay đổi`, `## Còn hỏng / chưa kiểm chứng`, `## Bước tiếp theo`. Bên cạnh `icon_doc` "AGENTS.md" có dòng cyan "Đọc session-handoff.md trước khi code". Cuối cảnh thẻ video kế: "Test end-to-end thay đổi kết quả thế nào".
Việc bạn làm được ngay trong repo của mình: tạo file session handoff chấm md ở gốc repo với bốn mục, đã xác minh, đã thay đổi, còn hỏng hoặc chưa kiểm chứng, và bước tiếp theo. Rồi thêm vào AGENTS chấm md một dòng: khi bắt đầu phiên thì đọc file này, khi kết thúc phiên thì cập nhật nó. Lần tới mở phiên mới, chỉ nói tiếp tục công việc, và xem agent bắt tay vào code nhanh đến đâu. Video tiếp theo chuyển sang kiểm chứng: test end-to-end thay đổi kết quả thế nào.
