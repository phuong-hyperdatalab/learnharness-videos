# P0-04 · Vì sao một file hướng dẫn khổng lồ thất bại

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-04-vi-sao-file-huong-dan-khong-lo-that-bai/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F3 (Debug một lỗi thật), mở H3 (lỗi trên màn hình), kết E5 (cây quyết định). Độ dài mục tiêu khoảng 6 phút (khoảng 850 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. File AGENTS.md phình từ 300 lên 600 dòng và quy tắc bảo mật ở dòng 300 là tình huống bài giảng dựng để minh họa, nên lời đọc nói rõ là ví dụ giả định; dòng code ghép chuỗi SQL ở cảnh mở và ba giả thuyết ở s03 là phần dàn dựng của kênh cho tình huống đó, không phải sự kiện có thật. Ba nghiên cứu ở s09 (OpenAI, ETH Zurich, Lulla et al.) chỉ nhắc đúng phạm vi bài giảng nêu, kể cả các giới hạn. Mô tả video ghi nguồn "Learn Harness Engineering, Bài 04: Chia hướng dẫn ra thành nhiều tệp" (tiêu đề bài ở HEAD).

Nguồn: L04 (lhe@fe2c4eb) — docs/vi/lectures/lecture-04-why-one-giant-instruction-file-fails/index.md.

## s01-truy-van-ghep-chuoi
> [Manim · Cảnh 1] Terminal title "agent" chiếm giữa khung, các dòng hiện lần lượt: `$ agent "sửa lỗi nút Đăng nhập"`, `# đã đọc AGENTS.md (600 dòng)`, `+ sql = "SELECT * FROM users WHERE id=" + uid` (dòng đỏ, nhấp nháy viền đỏ), `# Xong.` (cyan). Không chú thích gì thêm. Góc dưới trái: "ví dụ giả định, L04".
Agent báo xong. Nhưng nhìn dòng code nó vừa thêm: câu truy vấn ghép thẳng giá trị người dùng gửi lên vào chuỗi SQL. Trong file AGENTS chấm md của repo, ở dòng ba trăm, có quy tắc ghi rõ mọi truy vấn phải dùng tham số. Agent đã đọc file đó. Vậy vì sao nó vẫn làm ngược lại?

## s02-file-sau-tram-dong
> [Manim · Cảnh 2] `icon_doc` "AGENTS.md" cao dần theo ba nhãn: "1 tháng · 300 dòng", "2 tháng · 450 dòng", "3 tháng · 600 dòng". Bên phải ba thẻ đỏ hiện lần lượt: "đọc cả hướng dẫn triển khai", "dòng 300 bị bỏ qua", "quy tắc phong cách mâu thuẫn". Góc dưới trái: "ví dụ giả định, L04".
Đây là tình huống giả định mà bài giảng số bốn dựng lên, nhưng triệu chứng rất quen. File hướng dẫn được thêm dần: một tháng ba trăm dòng, hai tháng bốn trăm năm mươi, ba tháng sáu trăm. Để sửa một lỗi nhỏ, agent đọc cả phần hướng dẫn triển khai chẳng liên quan. Quy tắc bảo mật nằm giữa file thì bị lướt qua. Vài quy tắc phong cách code mâu thuẫn nhau, và lần nào agent cũng chọn đại một cái.

## s03-ba-gia-thuyet
> [Manim · Cảnh 3] Ba thẻ tint dựng lần lượt: "Mô hình chưa đủ giỏi", "Quy tắc viết chưa đủ mạnh", "File hướng dẫn quá tải". Thẻ 1 rồi thẻ 2 bị dấu X đỏ; thẻ 3 giữ viền cyan. Dưới thẻ 2 hiện `icon_loop` nhỏ: "agent mắc lỗi → thêm quy tắc → tạm ổn → lỗi khác".
Có ba giả thuyết. Một, mô hình chưa đủ giỏi. Nói vậy dễ, nhưng không chỉ ra được chỗ nào để sửa. Hai, quy tắc viết chưa đủ mạnh, nên thêm một dòng nhấn mạnh nữa. Đây chính là phản xạ đã đẻ ra file sáu trăm dòng: agent mắc lỗi, ta thêm quy tắc, tạm ổn, rồi lỗi khác xuất hiện. Mỗi lần thêm đều hợp lý, cộng dồn lại thì hại. Còn giả thuyết thứ ba: chính file hướng dẫn đang quá tải. Ta lần theo nó.

## s04-ngan-sach-ngu-canh
> [Manim · Cảnh 4] Thanh ngang lớn "cửa sổ ngữ cảnh 200K token". Khối vàng "AGENTS.md · 10–20K" chiếm đầu thanh, rồi lần lượt các khối "file nguồn", "kết quả công cụ", "lịch sử hội thoại" lấp dần. Ô cuối nhỏ xíu, nhãn đỏ "đọc code thật". Dòng nguồn nhỏ: "L04, Learn Harness Engineering".
Dấu vết đầu tiên là ngân sách ngữ cảnh. Bài giảng lấy ví dụ một cửa sổ hai trăm nghìn token. Một file hướng dẫn phình to có thể ăn mất mười đến hai mươi nghìn token ngay từ đầu. Nghe vẫn còn dư. Nhưng tác vụ phức tạp phải đọc hàng chục file nguồn, kết quả công cụ cũng chiếm chỗ, hội thoại cứ dài thêm. Mỗi dòng hướng dẫn thừa là một dòng code agent không còn chỗ để đọc.

## s05-lac-giua-chung
> [Manim · Cảnh 5] `icon_doc` dài chia ba vùng: "đầu" và "cuối" sáng cyan nhãn "dễ được dùng", vùng "giữa" mờ, nhãn đỏ "dòng 300: truy vấn tham số hóa". Đường cong chữ U nhỏ bên phải. Dòng nguồn nhỏ: "Liu et al., 2023, Lost in the Middle".
Dấu vết thứ hai là vị trí. Nghiên cứu Lost in the Middle của Liu và cộng sự năm hai nghìn không trăm hai mươi ba cho thấy mô hình ngôn ngữ dùng thông tin ở giữa văn bản dài kém hơn hẳn phần đầu và phần cuối. Hiện tượng này gọi là lạc giữa chừng. Quy tắc tham số hóa truy vấn là ràng buộc bảo mật cứng, vậy mà nằm ở dòng ba trăm của file sáu trăm dòng, đúng vùng dễ bị bỏ qua nhất.

## s06-moi-dong-trong-nhu-nhau
> [Manim · Cảnh 6] Ba thẻ trắng giống hệt nhau: "không bao giờ dùng eval()", "ưu tiên phong cách hàm", "tuần trước sửa rò rỉ WebSocket". Rồi từng thẻ đổi màu: đỏ "vạch đỏ", tím "hướng dẫn thiết kế", vàng "bài học cũ". Dưới cùng thanh "tín hiệu / nhiễu" tụt dần, nhãn "thêm thì rẻ, xóa thì sợ". Cuối cảnh khung cyan bao cả cảnh: "nguyên nhân gốc: một file ôm mọi thứ".
Dấu vết thứ ba là gốc rễ. Cùng một file trộn ràng buộc tuyệt đối như không bao giờ dùng eval, hướng dẫn thiết kế như ưu tiên phong cách hàm, và bài học cũ như vụ rò rỉ bộ nhớ WebSocket tuần trước. Trên file, ba thứ trông y hệt nhau, nên agent không biết đâu là vạch đỏ. Thêm quy tắc thì có vẻ rẻ, xóa thì sợ hỏng thứ khác, nên tỷ lệ tín hiệu trên nhiễu cứ tụt, giống nợ kỹ thuật.

## s07-file-dau-vao-dinh-tuyen
> [Manim · Cảnh 7] Terminal title "AGENTS.md · 50–200 dòng", các dòng hiện lần lượt: `# Tổng quan: FastAPI, PostgreSQL 15`, `$ make setup && make test`, `# Ràng buộc cứng (tối đa 15)`, `# docs/api-patterns.md: khi thêm endpoint`, `# docs/database-rules.md: khi sửa DB`. Mũi tên trắng nhãn "khi cần" tỏa sang ba `icon_doc` "docs/api-patterns.md", "docs/database-rules.md", "docs/testing-standards.md", mỗi cái nhãn nhỏ "50–150 dòng".
Vậy sửa ở lớp hướng dẫn của harness, đừng vá triệu chứng. Tệp đầu vào, tức entry file, nên là bộ định tuyến chứ không ôm cả bách khoa toàn thư. Bài giảng đề xuất năm mươi đến hai trăm dòng, gồm tổng quan dự án, lệnh chạy lần đầu, tối đa mười lăm ràng buộc cứng toàn cục, và liên kết tới tài liệu chủ đề kèm điều kiện đọc. Mỗi tài liệu chủ đề dài năm mươi đến một trăm năm mươi dòng, agent chỉ mở khi cần.

## s08-quy-tac-co-han-dung
> [Manim · Cảnh 8] Một thẻ quy tắc có ba ô nhỏ bên dưới: "vì sao ra đời", "khi nào áp dụng", "khi nào bỏ". Bên phải `icon_doc` dài với hai mũi tên cyan chỉ vào "đầu" và "cuối", vùng giữa có dấu X đỏ. Hai thẻ tint nhỏ: "OpenAI: ngắn, thiên về định tuyến", "Anthropic: súc tích, ưu tiên cao".
Để lỗi không tái phát, mỗi quy tắc ghi kèm ba điều: vì sao nó ra đời, khi nào cần áp dụng, và khi nào có thể bỏ. Định kỳ rà lại, xóa mục lỗi thời, trùng lặp hay mâu thuẫn, như gỡ một dependency không còn dùng. OpenAI khuyên tệp đầu vào ngắn và thiên về định tuyến, Anthropic khuyên thông tin điều khiển agent súc tích và ưu tiên cao. Hai bên ngầm cùng một ý: đừng nhồi hết vào một file.

## s09-bang-chung-con-mong
> [Manim · Cảnh 9] Ba thẻ dựng lần lượt. "OpenAI": `icon_doc` "~100 dòng → docs/ (lint + CI)", chú thích xám "không báo cáo tỷ lệ thành công". "ETH Zurich": "thành công: không cải thiện chung", "chi phí suy luận: tăng hơn 20%" (đỏ). "Lulla et al.": "gpt-5.2-codex · 124 nhiệm vụ · 10 repo", "thời gian trung vị 98,57 → 70,34 giây (−28,64%)", "token đầu ra trung vị 2.925 → 2.440 (−16,58%)", chú thích "đo hiệu suất, chưa đánh giá đủ tính đúng" và "không đo việc chia file". Dòng nguồn nhỏ: "theo L04".
Có bằng chứng không? OpenAI thay file lớn bằng tệp đầu vào khoảng một trăm dòng, nhưng không công bố tỷ lệ thành công. ETH Zurich, trong các thiết lập họ thử, không thấy file ngữ cảnh cải thiện thành công nói chung, còn chi phí suy luận tăng hơn hai mươi phần trăm. Họ khuyên giữ phần yêu cầu do người viết ở mức tối thiểu. File ngắn hơn không tự bảo đảm tốt hơn, nên thử trên chính các nhiệm vụ của bạn. Lulla và cộng sự so cùng nhiệm vụ có và không có file AGENTS: thời gian trung vị giảm hai mươi tám phẩy sáu tư phần trăm. Nhưng đó là đo hiệu suất, không đo tác động của việc chia file, và chưa kiểm đủ code có đúng không.

## s10-dat-quy-tac-o-dau
> [Manim · Cảnh 10] Cây quyết định dựng từ trên xuống. Gốc: "Một quy tắc cần đặt". Nhánh 1 "Ràng buộc cứng cho mọi tác vụ?" → `icon_doc` "AGENTS.md · ở đầu hoặc cuối" (cyan). Nhánh 2 "Chỉ cần cho một loại tác vụ?" → `icon_doc` "docs/<chủ đề>.md + điều kiện đọc" (tím). Nhánh 3 "Gắn với code (kiểu, giao diện)?" → "đặt ngay trong code" (xanh lá). Lá xám dưới cùng: "không rõ vì sao tồn tại → cân nhắc xóa". Cuối cảnh thẻ nhỏ: "Tập sau: Cordis, vì sao trong dsh mọi thứ đều là plugin".
Lần tới định thêm một quy tắc, hỏi ba câu. Nó là ràng buộc cứng cho mọi tác vụ? Đặt trong tệp đầu vào, ở đầu hoặc cuối. Nó chỉ cần cho một loại tác vụ? Đưa vào tài liệu chủ đề, kèm điều kiện đọc. Nó gắn với code, như định nghĩa kiểu? Để ngay trong code. Không còn rõ vì sao nó tồn tại thì cân nhắc xóa. Tập sau mở mã nguồn dsh, xem vì sao với Cordis mọi thứ đều là plugin.
