# P0-04 · Vì sao một file hướng dẫn khổng lồ thất bại

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-04-vi-sao-file-huong-dan-khong-lo-that-bai/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 7 phút (khoảng 990 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Chuyện file AGENTS.md phình từ 300 lên 600 dòng và quy tắc bảo mật ở dòng 300 là tình huống bài giảng dựng để minh họa, nên lời đọc nói rõ là ví dụ giả định. Ba nghiên cứu ở s09 (OpenAI, ETH Zurich, Lulla et al.) chỉ nhắc đúng phạm vi bài giảng nêu, kể cả các giới hạn.

Nguồn: L04 (lhe@fe2c4eb) — docs/vi/lectures/lecture-04-why-one-giant-instruction-file-fails/index.md, code/AGENTS-short.md, code/anti-patterns.md.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ sửa lỗi nút Đăng nhập`, `# đọc AGENTS.md (600 dòng)...`, `# đọc: quy trình deploy, ghi chú cũ...`. Bên phải `icon_doc` "AGENTS.md" cao vút, dòng 300 "truy vấn phải tham số hóa" mờ dần, dấu X đỏ. Hai thẻ "strict mode" và "được dùng any" chồng nhau, `icon_agent` (cyan) chọn đại một thẻ. Góc dưới: "ví dụ giả định, L04".
Bạn nhờ agent sửa một lỗi nhỏ ở nút đăng nhập. Nó mở file AGENTS chấm md dài sáu trăm dòng, đọc hết cả quy trình deploy chẳng liên quan. Một quy tắc bảo mật nằm ở dòng ba trăm thì bị lướt qua. Hai quy tắc phong cách code mâu thuẫn nhau, và nó chọn đại một cái. Đây là ví dụ giả định trong bài giảng, nhưng ai dùng agent lâu đều thấy quen. Hãy xem từng bước.

## s02-spiral
> [Manim · Cảnh 2] Vòng lặp bốn bước (`icon_loop`): "agent mắc lỗi" (đỏ) → "thêm một quy tắc" → "AGENTS.md" (vàng) → "tạm ổn" (xanh lá) → quay lại. Bên phải `icon_doc` cao dần theo nhãn "300 → 450 → 600 dòng". Góc dưới: "ví dụ giả định, L04".
File phình to theo một vòng xoáy rất tự nhiên. Agent mắc lỗi, bạn thêm một quy tắc để chặn lỗi đó, và nó có tác dụng ngay. Tạm thời. Rồi agent mắc lỗi khác, bạn lại thêm quy tắc khác. Trong ví dụ của bài giảng, một tháng sau file dài ba trăm dòng, ba tháng sau là sáu trăm dòng. Mỗi lần thêm thì hợp lý, nhưng cộng dồn lại thì hại.

## s03-context-budget
> [Manim · Cảnh 3] Thanh ngang lớn "cửa sổ ngữ cảnh 200K token". Khối vàng "AGENTS.md 10–20K" chiếm đầu thanh, rồi lần lượt các khối "file nguồn", "kết quả công cụ", "lịch sử hội thoại" lấp đầy. Ô cuối nhỏ xíu, nhãn đỏ "đọc code thật". Dòng nguồn nhỏ: "L04, Learn Harness Engineering".
Vấn đề thứ nhất là ngân sách ngữ cảnh. Bài giảng lấy ví dụ một cửa sổ hai trăm nghìn token, mức tiêu chuẩn của Claude. Một file hướng dẫn phình to có thể ăn mất mười đến hai mươi nghìn token. Nghe thì còn dư. Nhưng tác vụ phức tạp phải đọc hàng chục file nguồn, kết quả công cụ cũng chiếm chỗ, hội thoại cứ dài thêm. Đến lúc agent thật sự cần hiểu code thì ngân sách đã gần cạn.

## s04-lost-middle
> [Manim · Cảnh 4] `icon_doc` dài chia ba vùng: "đầu" và "cuối" sáng cyan nhãn "dễ được dùng", vùng "giữa" mờ, nhãn đỏ "dòng 300: truy vấn tham số hóa". Đường cong chữ U nhỏ bên phải. Dòng nguồn nhỏ: "Liu et al., 2023 — Lost in the Middle".
Vấn đề thứ hai có tên hẳn hoi: lạc giữa chừng, hay lost in the middle. Nghiên cứu của Liu và cộng sự năm hai nghìn không trăm hai mươi ba cho thấy mô hình ngôn ngữ dùng thông tin ở giữa văn bản dài kém hơn hẳn phần đầu và phần cuối. Quy tắc truy vấn cơ sở dữ liệu phải dùng tham số là ràng buộc bảo mật cứng. Đặt nó ở dòng ba trăm của file sáu trăm dòng là đặt vào đúng vùng dễ bị bỏ qua nhất.

## s05-priority-conflict
> [Manim · Cảnh 5] Ba thẻ cùng một kiểu, cùng màu trắng: "không bao giờ dùng eval()", "ưu tiên phong cách hàm", "tuần trước sửa rò rỉ WebSocket". Sau đó từng thẻ đổi màu: đỏ "vạch đỏ", tím "hướng dẫn thiết kế", vàng "bài học cũ". Dưới cùng hai thẻ "TypeScript strict mode" và "file cũ được dùng any" va vào nhau, dấu chấm hỏi.
Vấn đề thứ ba là không phân biệt được cái gì quan trọng. Cùng một file trộn lẫn một ràng buộc tuyệt đối như không bao giờ dùng eval, một hướng dẫn thiết kế như ưu tiên phong cách hàm, và một bài học cụ thể như vụ rò rỉ bộ nhớ WebSocket tuần trước. Ba thứ nặng nhẹ rất khác nhau, nhưng trên file trông y hệt. Tệ hơn, quy tắc thêm vào ở những lúc khác nhau bắt đầu cãi nhau: một dòng bảo bật strict mode, dòng khác cho file cũ dùng any. Agent không có tín hiệu nào để biết đâu là vạch đỏ.

## s06-signal-noise
> [Manim · Cảnh 6] Thanh "tín hiệu / nhiễu": tác vụ "sửa lỗi" làm sáng vài dòng cyan, 50 dòng "hướng dẫn triển khai" xám đậm nhãn "nhiễu". Bên dưới biểu đồ đường "số dòng" chỉ đi lên, nhãn "chỉ thêm, không bao giờ xóa". Thẻ cam: "giống nợ kỹ thuật".
Bài giảng dùng một khái niệm để đo chuyện này: tỷ lệ tín hiệu trên nhiễu của hướng dẫn. Tức là bao nhiêu phần trong file thật sự liên quan đến việc đang làm. Đang sửa lỗi mà phải đọc năm mươi dòng về triển khai, đó là tỷ lệ thấp. Và tỷ lệ này chỉ đi xuống, vì thêm một quy tắc thì có vẻ chẳng tốn gì, còn xóa một quy tắc thì sợ có thứ khác đang phụ thuộc. File chỉ dài thêm, giống hệt nợ kỹ thuật.

## s07-router
> [Manim · Cảnh 7] Bên trái `icon_doc` "AGENTS.md · 50–200 dòng" (khối đặc cyan) với bốn mục: "tổng quan", "lệnh chạy lần đầu", "ràng buộc cứng ≤ 15", "liên kết tài liệu". Mũi tên trắng nhãn "khi cần" tỏa ra ba `icon_doc`: "docs/api-patterns.md", "docs/database-rules.md", "docs/testing-standards.md", mỗi cái nhãn nhỏ "50–150 dòng". Terminal nhỏ: `$ make setup && make test`.
Cách sửa là biến file đầu vào thành bộ định tuyến, không phải bách khoa toàn thư. Theo bài giảng, file AGENTS chấm md chỉ nên dài năm mươi đến hai trăm dòng, gồm bốn thứ: một hai câu tổng quan dự án, lệnh chạy lần đầu, các ràng buộc cứng toàn cục, không quá mười lăm quy tắc, và liên kết tới tài liệu theo chủ đề. Mỗi liên kết kèm điều kiện đọc, ví dụ bắt buộc đọc khi thêm endpoint. Mỗi tài liệu chủ đề dài năm mươi đến một trăm năm mươi dòng, agent chỉ mở khi cần. Giống như xếp đồ vào từng túi nhỏ trong vali, cần gì mở đúng túi đó.

## s08-rule-lifecycle
> [Manim · Cảnh 8] Một thẻ quy tắc có ba ô nhỏ bên dưới: "nguồn gốc", "khi nào áp dụng", "khi nào bỏ". Bên phải `icon_doc` dài với hai mũi tên cyan chỉ vào "đầu" và "cuối", vùng giữa có dấu X đỏ. Hai thẻ tint nhỏ: "OpenAI: ngắn, thiên về định tuyến", "Anthropic: súc tích, ưu tiên cao".
Mỗi quy tắc nên ghi rõ ba điều: vì sao nó ra đời, khi nào cần áp dụng, và khi nào có thể bỏ. Định kỳ rà lại và xóa mục lỗi thời, trùng lặp hay mâu thuẫn, như gỡ một dependency không còn dùng. Thông tin gắn với code như kiểu dữ liệu thì để ngay trong code. Quy tắc nào buộc phải nằm trong file đầu vào thì đặt ở đầu hoặc cuối, đừng để ở giữa. OpenAI và Anthropic cũng nói cùng một ý: file điều khiển agent phải ngắn và súc tích.

## s09-evidence
> [Manim · Cảnh 9] Ba thẻ dựng lần lượt. "OpenAI": `icon_doc` "~100 dòng → docs/ (lint + CI)", chú thích xám "không báo cáo tỷ lệ thành công". "ETH Zurich": "thành công: không cải thiện chung", "chi phí suy luận: tăng hơn 20%" (đỏ). "Lulla et al.": "gpt-5.2-codex · 124 nhiệm vụ · 10 repo", "thời gian trung vị 98,57 → 70,34 giây (−28,64%)", "token đầu ra 2.925 → 2.440 (−16,58%)", chú thích "đo hiệu suất, không đo đúng sai". Dòng nguồn nhỏ: "theo L04".
Bằng chứng thì sao? OpenAI thay file lớn bằng một file đầu vào khoảng một trăm dòng, dẫn tới thư mục docs được giữ bằng lint và CI, nhưng không công bố tỷ lệ thành công trước và sau. ETH Zurich không thấy file ngữ cảnh cải thiện thành công nói chung, còn chi phí suy luận tăng hơn hai mươi phần trăm. Lulla và cộng sự thử gpt năm chấm hai codex trên một trăm hai mươi bốn nhiệm vụ: có file AGENTS, thời gian trung vị giảm hai mươi tám phẩy sáu tư phần trăm, token đầu ra giảm mười sáu phẩy năm tám phần trăm. Nhưng đó là đo hiệu suất, không đo việc chia file. Tóm lại, file ngắn hơn không tự bảo đảm tốt hơn, phải thử trên tác vụ thật.

## s10-do-it-now
> [Manim · Cảnh 10] Bảng kiểm toán: hàng là các mục trong AGENTS.md, cột là 5 loại tác vụ ("sửa lỗi", "thêm endpoint", "viết test", "deploy", "refactor"), ô đánh dấu cyan khi liên quan. Hàng nào gần như trống chuyển màu xám rồi bay sang `icon_doc` "docs/". Cuối cảnh thẻ video kế: "Cordis: vì sao trong dsh mọi thứ đều là plugin".
Việc làm được ngay hôm nay là một buổi kiểm toán nhỏ. Mở file AGENTS chấm md hoặc CLAUDE chấm md trong repo, liệt kê từng mục. Chọn năm loại tác vụ hay giao cho agent, đánh dấu mục nào liên quan tới loại nào. Mục nào là nhiễu với phần lớn tác vụ thì chuyển sang tài liệu chủ đề trong thư mục docs, để lại một dòng liên kết kèm điều kiện đọc. Ràng buộc cứng đưa lên đầu file. Rồi chạy lại vài tác vụ quen thuộc để so trước và sau. Video tiếp theo quay lại thực hành với DeepSeek Harness: Cordis, và vì sao trong dsh mọi thứ đều là plugin.
