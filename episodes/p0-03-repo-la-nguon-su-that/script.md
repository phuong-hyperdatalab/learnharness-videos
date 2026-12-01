# P0-03 · Repo phải là nguồn sự thật duy nhất của agent

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-03-repo-la-nguon-su-that/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 990 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Tình huống mở đầu là ví dụ giả định. So sánh "50 dòng hữu ích hơn gấp mười lần 500 trang" là cách nói của bài giảng, không phải số đo, nên lời đọc nói rõ là hình ảnh so sánh. Số liệu OpenAI (khoảng 1.500 PR, năm tháng, ba kỹ sư, 3,5 PR mỗi người mỗi ngày, sau tăng lên bảy người) lấy đúng như bài giảng dẫn, kèm lưu ý của bài giảng: không phải thí nghiệm đối chứng, đóng góp riêng của tài liệu không được đo.

Nguồn: L03 (lhe@fe2c4eb) — docs/vi/lectures/lecture-03-why-the-repository-must-become-the-system-of-record/index.md và code/system-of-record-checklist.md. Số liệu bên ngoài lấy đúng như bài giảng dẫn: OpenAI (bài Harness engineering), Anthropic (bài Effective harnesses for long-running agents).

## s01-hook
> [Manim · Cảnh 1] Bên trái: khung chat nhãn "Slack" (vàng) với tin nhắn "Từ tuần này bỏ bảng users_v1, dùng accounts". Bên phải: `icon_agent` (cyan) và terminal title "agent": `# thêm endpoint /orders`, `SELECT * FROM users_v1 ...` (dòng đỏ), `Xong rồi!` (cyan). Một mũi tên nét đứt từ Slack sang agent bị dấu X đỏ chặn ngang. Dòng nhỏ góc dưới trái: "ví dụ giả định".
Thứ Sáu, cả nhóm thống nhất trong Slack: từ tuần này bỏ bảng dữ liệu cũ, chuyển sang bảng mới. Thứ Hai, bạn nhờ AI coding agent thêm một endpoint. Nó viết code chạy thẳng vào bảng cũ, rồi báo xong. Agent không kém. Nó chỉ không hề biết cuộc trao đổi hôm thứ Sáu. Đây là ví dụ giả định, nhưng chắc bạn từng gặp. Hãy xem từng bước.

## s02-three-inputs
> [Manim · Cảnh 2] `icon_agent` (cyan) ở giữa. Ba mũi tên trắng đi vào từ trái: "system prompt + tác vụ", "tệp trong repo" (`icon_doc`), "kết quả công cụ". Bên phải, nhóm viền đứt nét nhãn "Ngoài tầm nhìn" chứa bốn thẻ mờ: "Slack", "Jira", "Confluence", "đầu kỹ sư". Mỗi thẻ hiện một dấu X đỏ khi được nhắc.
Quyết định kiến trúc thường nằm rải rác trong Slack, Jira, Confluence, hay trong đầu vài kỹ sư lâu năm. Với con người vẫn tạm ổn, vì không biết thì đi hỏi. Agent thì khác. Theo bài giảng, nó chỉ có ba nguồn đầu vào: system prompt cùng mô tả tác vụ, nội dung các tệp trong repo, và kết quả khi chạy công cụ. Chat, ticket, wiki, nó không thấy, cũng không thể đi hỏi ai. Thứ gì không có trong repo thì với agent coi như không tồn tại.

## s03-repo-is-spec
> [Manim · Cảnh 3] Khối đặc lớn "Repo" (xanh lá, icon database trụ) ở giữa, nhãn trên "System of Record". Hai thẻ tint hiện lần lượt: trái "OpenAI: repo là system of record", phải "Anthropic: tiến độ ghi vào file + git". Hai mũi tên trắng chỉ vào khối Repo. Nhãn nhỏ cạnh khối Repo: "Bài giảng: repo là spec". Dòng nguồn nhỏ: "L03, Learn Harness Engineering".
OpenAI, trong bài viết về harness engineering, coi repo là hệ thống ghi chép: thứ Codex không nhìn thấy thì coi như không tồn tại. Bài giảng tóm lại thành nguyên tắc repo là spec, tức bản đặc tả có thẩm quyền cao nhất. Anthropic, trong tài liệu về agent chạy dài, cho mỗi phiên ghi lại tiến độ vào file và commit vào git để phiên sau đọc tiếp. Bài giảng rút ra: repo là nơi ổn định duy nhất agent truy cập được, nên trạng thái phải nằm ở đó. Bài giảng gọi vai trò này là hệ thống ghi chép. Repo nói gì thì đó là lời cuối cùng.

## s04-placement
> [Manim · Cảnh 4] Bên trái: chồng tài liệu cao, nhãn "Confluence · 500 trang · không ai bảo trì", màu xám mờ, xa agent. Bên phải: `icon_doc` nhỏ "src/api/ARCHITECTURE.md · 50 dòng" (cyan) nằm ngay cạnh thư mục `src/api/`. `icon_agent` đứng cạnh thư mục. Thanh "Chi phí khám phá" dưới mỗi bên: trái đầy đỏ, phải ngắn xanh lá. Dòng nhỏ: "hình ảnh so sánh trong bài giảng".
Vậy có phải viết thật nhiều tài liệu? Không hẳn. Vấn đề là đặt thông tin quyết định vào đúng chỗ. Bài giảng so sánh thế này: một file kiến trúc năm mươi dòng nằm ngay trong thư mục API hữu ích hơn hẳn một tài liệu thiết kế năm trăm trang trên wiki mà không ai cập nhật. Đây là hình ảnh so sánh, không phải số đo: vị trí quan trọng hơn độ dài. Bài giảng gọi phần ngữ cảnh agent phải đốt để tìm ra một thông tin là chi phí khám phá. Giấu càng sâu, ngữ cảnh còn cho việc thật càng ít.

## s05-fresh-session
> [Manim · Cảnh 5] Tiêu đề thẻ cyan "Bài kiểm tra phiên mới". Năm hàng hiện lần lượt, mỗi hàng một câu hỏi bên trái và tệp trả lời bên phải (`icon_doc`): "Hệ thống là gì?" → "AGENTS.md / README"; "Tổ chức ra sao?" → "ARCHITECTURE.md"; "Chạy thế nào?" → "Makefile / init.sh"; "Xác minh bằng gì?" → "test · lint · check"; "Đang ở đâu?" → "PROGRESS.md / git log". Cuối cảnh hàng thứ năm chuyển đỏ với nhãn "agent phải đoán".
Làm sao biết repo của bạn đã đủ chưa? Bài giảng đề xuất bài kiểm tra phiên mới. Mở một phiên agent mới, chỉ cho nó nhìn repo, rồi hỏi năm câu. Hệ thống này là gì? Nó được tổ chức ra sao? Chạy nó thế nào? Xác minh nó bằng cách nào? Và hiện đang làm tới đâu? Mỗi câu nên có một chỗ trả lời rõ ràng, từ file AGENTS chấm md, file kiến trúc, Makefile, lệnh test, tới file tiến độ và lịch sử git. Câu nào agent không trả lời được là một lỗ hổng trên bản đồ. Ở đó agent phải đoán. Đoán sai thành bug, và phiên sau lại đoán lại từ đầu.

## s06-near-code
> [Manim · Cảnh 6] Cây thư mục dựng dần ở giữa: `project/`, `AGENTS.md` (cyan, nhãn "trang đích · 50–100 dòng"), `src/api/ARCHITECTURE.md`, `src/db/CONSTRAINTS.md`, `PROGRESS.md` (vàng), `Makefile`. Hai thẻ tint bên phải: "1. Kiến thức sống cạnh code", "2. Một tệp đầu vào chuẩn".
Bài giảng đưa ra bốn nguyên tắc để vẽ bản đồ. Một, kiến thức sống cạnh code. Quy tắc về API nằm trong thư mục API. Agent chạm tới code là chạm luôn tới ràng buộc, không phải đi tìm. Hai, có một tệp đầu vào chuẩn, thường là AGENTS chấm md hoặc CLAUDE chấm md. Đây là trang đích của agent. Nó chỉ cần giúp agent nhanh chóng biết dự án là gì, chạy thế nào, xác minh ra sao. Theo bài giảng, năm mươi tới một trăm dòng là đủ.

## s07-minimal-and-fresh
> [Manim · Cảnh 7] Thêm hai thẻ tint: "3. Tối giản nhưng đầy đủ", "4. Cập nhật cùng code". Bên dưới, một `icon_doc` "ARCHITECTURE.md" dần ngả đỏ khi code bên cạnh đổi, nhãn "Suy giảm kiến thức". Mũi tên đỏ từ tài liệu cũ dẫn agent đi lệch hướng, bong bóng agent ghi "đúng rồi!".
Ba, tối giản nhưng đầy đủ. Bỏ một quy tắc đi mà quyết định của agent không đổi thì quy tắc đó không cần tồn tại. Nhưng năm câu hỏi kia câu nào cũng phải có lời đáp. Bốn, cập nhật cùng lúc với code. Tài liệu nằm trong thư mục module thì sửa code là thấy nó, và CI có thể nhắc kiểm tra lại. Bài giảng gọi kẻ thù ở đây là suy giảm kiến thức. Tài liệu lệch khỏi code còn tệ hơn không có tài liệu, vì nó dẫn agent đi sai trong khi agent vẫn tin mình đang đúng.

## s08-acid
> [Manim · Cảnh 8] Bốn chip lớn xếp ngang, hiện theo lời đọc: "A · mỗi việc một commit" (cyan), "C · test pass, lint 0 lỗi" (xanh lá), "I · branch hoặc file tiến độ riêng" (tím), "D · ghi vào file git theo dõi" (vàng). Terminal nhỏ dưới chip A: `git stash`.
Với trạng thái agent, bài giảng mượn bốn chữ ACID của cơ sở dữ liệu. Nguyên tử: mỗi thao tác logic gói trong một commit. Hỏng giữa chừng thì dùng git stash để quay lại. Nhất quán: định nghĩa rõ thế nào là ổn, chẳng hạn test pass hết và lint không còn lỗi, rồi chỉ commit khi đạt. Cô lập: nhiều agent chạy cùng lúc thì mỗi agent một branch hoặc file tiến độ riêng. Bền vững: kiến thức cần sống qua nhiều phiên phải nằm trong file được git theo dõi. Chỉ thứ viết ra mới tính.

## s09-openai-evidence
> [Manim · Cảnh 9] Ba icon người (vàng) cạnh `icon_agent` "Codex" (cyan). Bộ đếm chạy lên "~1.500 PR" trong "5 tháng", chip "3,5 PR / người / ngày". Sau đó thêm bốn icon người, nhãn "tăng lên 7 người". Thẻ cam bên dưới: "Kết quả cả quy trình · không phải thí nghiệm đối chứng". Dòng nguồn: "OpenAI, Harness engineering".
Còn thực tế thì sao? Theo bài giảng, khi làm sản phẩm nội bộ bằng Codex, OpenAI giữ kiến trúc, quyết định thiết kế, kế hoạch và tiến độ trong các tệp có quản lý phiên bản. Họ báo cáo khoảng một nghìn năm trăm pull request được mở và hợp nhất trong năm tháng, do ba kỹ sư điều phối Codex, trung bình ba phẩy năm pull request mỗi người mỗi ngày. Nhóm sau đó tăng lên bảy người. Nhưng bài giảng nói rõ: đây là kết quả của cả quy trình, không phải thí nghiệm đối chứng, và đóng góp riêng của tài liệu không được đo.

## s10-do-it-now
> [Manim · Cảnh 10] Bảng hai cột "Trong repo" (xanh lá) / "Ngoài repo" (đỏ). Các chip quyết định rơi vào hai cột. Đồng hồ tỷ lệ "Khoảng cách hiển thị" kim chỉ xuống mốc "< 10%". Terminal title "phiên mới": `# chỉ đọc repo, trả lời 5 câu hỏi`. Cuối cảnh thẻ video kế: "Vì sao một file hướng dẫn khổng lồ thất bại".
Việc bạn làm được ngay hôm nay: mở một phiên agent mới trong repo của mình, không giải thích gì, và hỏi năm câu vừa rồi. Ghi lại câu nào nó phải đoán. Sau đó liệt kê các quyết định và ràng buộc quan trọng, đánh dấu cái nào đã nằm trong repo, cái nào còn ở ngoài. Tỷ lệ nằm ngoài repo là khoảng cách hiển thị kiến thức, và bài tập của bài giảng đặt mục tiêu dưới mười phần trăm. Nhưng đừng dồn hết vào một file. Video tiếp theo sẽ giải thích vì sao một file hướng dẫn khổng lồ lại thất bại.
