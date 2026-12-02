# P0-03 · Repo phải là nguồn sự thật duy nhất của agent

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-03-repo-la-nguon-su-that/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F2 Trước/Sau, mở H5 (kết quả trước rồi tua lại), kết E4 (mẫu cấu trúc repo chép được). Hình chủ đạo: màn hình chia đôi trái/phải cùng bố cục, trái là phiên khi quyết định nằm trên Slack, phải là phiên khi quyết định nằm trong repo; phần khác nhau tô cyan; nhãn kết quả đặt ngay dưới mỗi bên.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Tình huống hai phiên (bảng users_v1 và accounts) là ví dụ giả định, lời đọc nói rõ. So sánh "50 dòng hữu ích hơn 500 trang" là hình ảnh so sánh của bài giảng, không phải số đo. Số liệu OpenAI (khoảng 1.500 PR, năm tháng, ba kỹ sư, 3,5 PR mỗi người mỗi ngày, sau tăng lên bảy người) lấy đúng như bài giảng dẫn, kèm lưu ý: không phải thí nghiệm đối chứng, đóng góp riêng của tài liệu không được đo. Giữ các sửa chữa đã qua review: OpenAI gọi repo là "system of record" ("What Codex can't see doesn't exist"); "repo là spec" ghi là lời bài giảng; Anthropic: mỗi phiên ghi tiến độ vào file và commit git (vai Sự thật đã đối chiếu bài gốc); "được mở và hợp nhất".

Nguồn: L03 (lhe@fe2c4eb) — docs/vi/lectures/lecture-03-why-the-repository-must-become-the-system-of-record/index.md và code/system-of-record-checklist.md. Số liệu bên ngoài lấy đúng như bài giảng dẫn: OpenAI (bài Harness engineering), Anthropic (bài Effective harnesses for long-running agents).

## s01-hai-phien-sang-thu-hai
> [Manim · Cảnh 1] Màn hình chia đôi, hai nửa cùng bố cục: mỗi bên một `icon_agent` (cyan) và thẻ tác vụ giống hệt "thêm endpoint /orders". Bên trái kết quả `INSERT INTO users_v1 ...` (đỏ) và bong bóng "Xong rồi!"; bên phải `INSERT INTO accounts ...` (cyan) và dấu tích xanh lá. Nhãn dưới mỗi bên: trái "bảng cũ · sai", phải "bảng mới · đúng". Góc dưới: "ví dụ giả định". Cuối cảnh, hiệu ứng tua ngược, nhãn "chiều thứ Sáu".
Sáng thứ Hai, hai phiên agent nhận cùng một yêu cầu: thêm một endpoint cho đơn hàng. Bên trái, agent ghi dữ liệu vào bảng người dùng cũ rồi báo xong. Bên phải, agent dùng đúng bảng mới. Cùng mô hình, cùng câu lệnh, chỉ khác một file trong repo. Đây là ví dụ giả định. Giờ tua lại về chiều thứ Sáu.

## s02-quyet-dinh-tren-slack
> [Manim · Cảnh 2] Giữa màn hình: khung chat nhãn "Slack" (vàng), tin nhắn "Từ tuần sau bỏ users_v1, dùng accounts" cùng vài biểu tượng đồng ý. Repo (xanh lá, icon database trụ) bên dưới không đổi, nhãn nhỏ "không ai sửa repo". Bốn thẻ mờ hiện quanh khung chat khi được nhắc: "Slack", "Jira", "Confluence", "đầu kỹ sư".
Chiều thứ Sáu, cả nhóm thống nhất trong Slack: từ tuần sau bỏ bảng users v1, chuyển sang bảng accounts. Mọi người đồng ý, nhưng không ai sửa gì trong repo. Kiểu quyết định này rất quen. Nó nằm rải rác trong Slack, Jira, Confluence, hay trong đầu vài kỹ sư lâu năm. Với con người vẫn tạm ổn, vì quên thì hỏi đồng nghiệp hoặc lục lại lịch sử chat.

## s03-ben-trai-agent-khong-thay-slack
> [Manim · Cảnh 3] Nửa trái sáng lên, nửa phải mờ. `icon_agent` (cyan) với ba mũi tên trắng đi vào: "system prompt + tác vụ", "tệp trong repo" (`icon_doc`), "kết quả công cụ". Khung Slack đặt ngoài viền đứt nét "Ngoài tầm nhìn", mũi tên nét đứt từ Slack bị dấu X đỏ chặn. Code mẫu trong repo vẫn ghi `users_v1`, agent chép theo; nhãn dưới: "bảng cũ · sai".
Bên trái là lần chạy thứ nhất. Agent chỉ có ba nguồn đầu vào: system prompt kèm mô tả tác vụ, nội dung các tệp trong repo, và kết quả khi chạy công cụ. Tin nhắn Slack không thuộc nguồn nào. Agent cũng không thể đi hỏi ai. Nó đọc code, thấy bảng users v1 vẫn được dùng khắp nơi, và viết tiếp theo mẫu đó. Agent không kém. Với nó, quyết định hôm thứ Sáu chưa từng có.

## s04-mot-file-canh-code
> [Manim · Cảnh 4] Nửa phải sáng lên. Cây thư mục `src/db/` hiện ra, một `icon_doc` mới "CONSTRAINTS.md" (cyan, phần khác biệt duy nhất) mọc ngay trong thư mục, nội dung ngắn "users_v1 đã bỏ · dùng accounts". Phía dưới, so sánh nhỏ: chồng giấy xám "Confluence · 500 trang · không ai bảo trì" so với `icon_doc` "src/api/ARCHITECTURE.md · 50 dòng". Dòng nhỏ: "hình ảnh so sánh trong bài giảng".
Giờ đổi đúng một thứ. Quyết định ấy được viết thành vài dòng trong file CONSTRAINTS chấm md, đặt ngay trong thư mục src db, cạnh code truy cập cơ sở dữ liệu. Không thêm trang wiki, không viết dài. Bài giảng có một hình ảnh so sánh: file kiến trúc năm mươi dòng trong thư mục API hữu ích hơn hẳn tài liệu thiết kế năm trăm trang trên Confluence mà không ai bảo trì. Vị trí quan trọng hơn độ dài.

## s05-ben-phai-doc-thay-rang-buoc
> [Manim · Cảnh 5] Màn hình chia đôi lại đầy đủ. Bên phải: `icon_agent` đi vào `src/db/`, chạm `CONSTRAINTS.md` (cyan), mũi tên tới `INSERT INTO accounts ...`, nhãn dưới "bảng mới · đúng". Bên trái giữ nguyên kết quả sai. Thanh "Chi phí khám phá" dưới mỗi bên: trái dài đỏ (thông tin không có trong repo), phải ngắn xanh lá.
Chạy lại cùng tác vụ, trên một phiên mới tinh. Agent mở thư mục src db để viết truy vấn, và file ràng buộc nằm ngay đó. Nó đọc thấy bảng cũ đã bỏ, chuyển sang accounts, không cần ai nhắc. Phần ngữ cảnh agent phải đốt để tìm ra một thông tin được gọi là chi phí khám phá. Thông tin giấu càng sâu, chi phí càng cao, và ngữ cảnh còn cho việc thật càng ít.

## s06-vi-sao-repo-co-tieng-noi-cuoi
> [Manim · Cảnh 6] Khối đặc lớn "Repo" (xanh lá, icon database trụ) giữa màn hình, nhãn trên "System of Record". Hai thẻ tint hiện lần lượt: trái "OpenAI: What Codex can't see doesn't exist", phải "Anthropic: tiến độ ghi vào file + commit git". Hai mũi tên trắng chỉ vào khối Repo. Nhãn nhỏ cạnh khối: "Bài giảng: repo là spec". Dòng nguồn nhỏ: "L03, Learn Harness Engineering".
Vì sao một file nhỏ đổi được kết quả? Với agent, repo là cả thế giới làm việc. OpenAI, trong bài harness engineering, coi repo là hệ thống ghi chép: thứ Codex không nhìn thấy thì coi như không tồn tại. Bài giảng tóm lại thành nguyên tắc repo là spec, bản đặc tả có thẩm quyền cao nhất. Anthropic, với agent chạy dài, cho mỗi phiên ghi tiến độ vào file và commit vào git để phiên sau đọc tiếp. Repo nói gì, đó là lời cuối.

## s07-bon-nguyen-tac-ve-ban-do
> [Manim · Cảnh 7] Cây thư mục dựng dần: `project/`, `AGENTS.md` (cyan, nhãn "trang đích · 50–100 dòng"), `src/api/ARCHITECTURE.md`, `src/db/CONSTRAINTS.md`. Bốn thẻ tint bên phải hiện theo lời: "1. Kiến thức sống cạnh code", "2. Một tệp đầu vào chuẩn", "3. Tối giản nhưng đầy đủ", "4. Cập nhật cùng code".
Từ một file lẻ, bài giảng khái quát thành bốn nguyên tắc. Một, kiến thức sống cạnh code, như file ràng buộc vừa rồi. Hai, có một tệp đầu vào chuẩn, thường là AGENTS chấm md hoặc CLAUDE chấm md, làm trang đích cho agent; năm mươi tới một trăm dòng là đủ. Ba, tối giản nhưng đầy đủ: bỏ một quy tắc mà quyết định của agent không đổi thì quy tắc đó không cần có. Bốn, cập nhật cùng lúc với code.

## s08-acid-cho-trang-thai-agent
> [Manim · Cảnh 8] Bốn chip lớn xếp ngang, hiện theo lời đọc: "A · mỗi việc một commit" (cyan), "C · test pass, lint 0 lỗi" (xanh lá), "I · branch hoặc file tiến độ riêng" (tím), "D · ghi vào file git theo dõi" (vàng). Terminal nhỏ dưới thẻ A: `git stash`.
Với trạng thái của agent, bài giảng mượn bốn chữ ACID của cơ sở dữ liệu. Nguyên tử: mỗi thao tác logic gói trong một commit, hỏng giữa chừng thì dùng git stash để lùi về. Nhất quán: chỉ commit khi đạt định nghĩa ổn, chẳng hạn test pass hết và lint không còn lỗi. Cô lập: nhiều agent chạy cùng lúc thì mỗi agent một branch hoặc file tiến độ riêng. Bền vững: kiến thức cần sống qua nhiều phiên phải nằm trong file git theo dõi.

## s09-openai-giu-tri-thuc-trong-repo
> [Manim · Cảnh 9] Ba icon người (vàng) cạnh `icon_agent` "Codex" (cyan). Bộ đếm chạy lên "~1.500 PR" trong "5 tháng", nhãn "3,5 PR / người / ngày". Sau đó thêm bốn icon người, nhãn "tăng lên 7 người". Thẻ cam bên dưới: "Kết quả cả quy trình · không phải thí nghiệm đối chứng". Dòng nguồn: "OpenAI, Harness engineering".
OpenAI làm sản phẩm nội bộ bằng Codex và giữ kiến trúc, quyết định thiết kế, kế hoạch, tiến độ trong tệp có quản lý phiên bản. Họ báo cáo khoảng một nghìn năm trăm pull request được mở và hợp nhất trong năm tháng, do ba kỹ sư điều phối Codex, trung bình ba phẩy năm mỗi người mỗi ngày. Nhóm sau tăng lên bảy người. Đây là kết quả cả quy trình, không phải thí nghiệm đối chứng; đóng góp riêng của tài liệu không được đo.

## s10-cai-gia-giu-file-con-dung
> [Manim · Cảnh 10] Màn hình chia đôi lần cuối. Bên phải: code trong `src/db/` đổi, `CONSTRAINTS.md` bên cạnh dần ngả đỏ, nhãn "Suy giảm kiến thức"; mũi tên đỏ dẫn agent lệch hướng, bong bóng agent "đúng rồi!". Bên trái: bảng hai cột "Trong repo" (xanh lá) / "Ngoài repo" (đỏ), đồng hồ "Khoảng cách hiển thị kiến thức" kim chỉ mốc "< 10%".
Thay đổi này có giá. Code đổi mà tài liệu đứng yên thì sinh ra suy giảm kiến thức, và tài liệu lỗi thời còn tệ hơn không có, vì agent đi sai mà vẫn tin mình đúng. Nên mỗi lần sửa code phải xem lại tài liệu cạnh nó, CI có thể nhắc việc này. Còn để biết repo thiếu bao nhiêu, liệt kê các quyết định quan trọng và đếm phần còn nằm ngoài repo; bài tập đặt mục tiêu dưới mười phần trăm.

## s11-mau-cau-truc-repo
> [Manim · Cảnh 11] Terminal title "cấu trúc mẫu", hiện từng dòng: `project/`, `├── AGENTS.md`, `├── src/api/ARCHITECTURE.md`, `├── src/db/CONSTRAINTS.md`, `├── PROGRESS.md`, `└── Makefile   # setup, test, lint, check`. Bên phải thẻ cyan "Bài kiểm tra phiên mới" với năm dòng: "Hệ thống là gì?", "Tổ chức ra sao?", "Chạy thế nào?", "Xác minh bằng gì?", "Đang ở đâu?". Cuối cảnh thẻ nhỏ: "Vì sao một file hướng dẫn khổng lồ thất bại".
Mẫu cấu trúc để bạn chép: gốc repo có AGENTS chấm md, src api có ARCHITECTURE chấm md, src db có CONSTRAINTS chấm md, thêm PROGRESS chấm md và Makefile cho setup, test, lint, check. Sau đó mở một phiên mới, chỉ cho nó repo, hỏi năm câu: hệ thống là gì, tổ chức ra sao, chạy thế nào, xác minh bằng gì, đang ở đâu. Còn vì sao dồn mọi thứ vào một file hướng dẫn khổng lồ lại phản tác dụng là câu hỏi của tập kế.
