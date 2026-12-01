# P0-01 · Mô hình mạnh vẫn thất bại: vì sao AI coding agent cần harness

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-01-vi-sao-can-harness/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Lời tự diễn đạt lại từ bài giảng, không dịch nguyên văn.

Nguồn: L01 (lhe@fe2c4eb) — docs/vi/lectures/lecture-01-why-capable-agents-still-fail/index.md. Số liệu bên ngoài lấy đúng như bài giảng dẫn: Anthropic (Claude Sonnet 4.5, 29/09/2025; bài harness-design-long-running-apps), OpenAI (bài Harness engineering). Ví dụ nhóm FastAPI là ví dụ do bài giảng kể, không có số đo, nên lời đọc gọi là "ví dụ trong bài giảng".

## s01-hook
> [Manim] Terminal giữa khung, tiêu đề "agent". Dòng chạy: `# đang làm việc... 20 phút`, rồi dòng xanh lá `✔ Xong rồi!`. Ngay bên cạnh, khối "Test" chuyển đỏ với dấu X; hai chip đỏ hiện dần: "tính năng mới làm hỏng test", "sửa lỗi này sinh lỗi khác". Header: "Mô hình mạnh vẫn thất bại" / dòng cyan "Vì sao cần harness".
Bạn giao cho AI coding agent một việc. Nó chạy khoảng hai mươi phút rồi báo: xong rồi. Bạn mở code ra xem. Tính năng mới có, nhưng test cũ đỏ. Một lỗi được sửa, một lỗi khác lại xuất hiện. Và kết quả cuối cùng cũng không hẳn là thứ bạn yêu cầu. Phản xạ đầu tiên là đổi sang mô hình đắt hơn. Khoan đã, hãy xem từng bước.

## s02-benchmark-gap
> [Manim] Cột cyan cao "SWE-bench Verified: 77,2%" với nhãn nhỏ "Claude Sonnet 4.5". Dòng nguồn góc dưới trái: "Anthropic, 29/09/2025". Bên phải, ba thẻ tint mô tả benchmark: "mô tả vấn đề rõ", "có sẵn test", "môi trường sẵn sàng". Sau đó ba thẻ chuyển sang phiên bản việc thật, viền đỏ: "yêu cầu mơ hồ", "không có test", "quy tắc ẩn trong code". Mũi tên giữa hai cột ghi "Khoảng cách năng lực".
Ngày hai mươi chín tháng chín năm 2025, Anthropic công bố Claude Sonnet 4.5 đạt 77,2 phần trăm trên SWE-bench Verified. Nhưng các bài trong benchmark có mô tả vấn đề rõ ràng và có sẵn test. Việc hằng ngày của bạn thì khác: yêu cầu mơ hồ, không có test, quy tắc nghiệp vụ nằm rải rác trong code. Khoảng chênh giữa điểm benchmark và hiệu quả trên việc thật được gọi là khoảng cách năng lực. Và phần lớn khoảng cách đó không nằm trong mô hình.

## s03-same-horse
> [Manim] Hai làn song song, cùng khối cyan "Opus 4.5" và cùng chip vàng prompt "trình tạo game retro 2D". Làn trên: không có khung bao, nhãn "20 phút · 9 đô la", kết quả "thực thể không phản hồi input" (đỏ). Làn dưới: khung tím "harness" bao ba khối planner, generator, evaluator; nhãn "6 giờ · 200 đô la", kết quả "di chuyển được, vật lý còn thô, chưa hoàn thành" (vàng). Dòng nguồn: "Anthropic, bài harness-design-long-running-apps".
Anthropic từng làm một phép so sánh. Cùng một prompt: xây một trình tạo trò chơi retro hai chiều. Cùng một mô hình: Opus 4.5. Lần đầu chạy trần, không hỗ trợ gì, mất hai mươi phút và chín đô la. Ứng dụng mở được, nhưng các thực thể trong game không phản hồi input. Lần hai chạy trong harness đầy đủ với ba agent: lập kế hoạch, sinh code và đánh giá, mất sáu giờ và hai trăm đô la. Lần này lối chơi cốt lõi chạy được, dù vật lý còn thô và ứng dụng chưa hoàn thành. Mô hình không đổi. Thứ thay đổi là harness.

## s04-what-is-harness
> [Manim] Khối cyan "Trọng số mô hình" ở giữa. Khung tím đứt nét bao quanh, nhãn "Harness = mọi thứ bên ngoài". Năm thẻ tint tím hiện dần quanh khối: "Hướng dẫn", "Công cụ", "Môi trường", "Quản lý trạng thái", "Phản hồi xác minh".
Vậy harness là gì? Hiểu đơn giản, đó là toàn bộ phần kỹ thuật bên ngoài trọng số mô hình. Hướng dẫn bạn đưa cho agent, công cụ nó được dùng, môi trường nó chạy trong đó, cách lưu trạng thái giữa các phiên, và tín hiệu cho nó biết mình làm đúng hay sai. Cái gì không phải trọng số mô hình thì thuộc về harness. Theo OpenAI, Codex trong một repo có harness tốt đi thẳng từ không đáng tin cậy sang đáng tin cậy. Không phải tốt hơn một chút, mà đổi hẳn về chất.

## s05-failure-modes
> [Manim] Danh sách năm hàng, mỗi hàng một icon và chip đỏ, hiện lần lượt theo lời đọc: (1) dấu hỏi — "Yêu cầu mơ hồ → agent đoán"; (2) icon_doc mờ — "Quy ước không viết ra"; (3) bánh răng — "Môi trường thiếu → sửa môi trường"; (4) dấu tích đỏ — "Không cách xác minh → tự cho là xong"; (5) hai phiên rời nhau — "Mất trạng thái giữa các phiên".
Agent thường bị kẹt ở năm chỗ. Một, yêu cầu mơ hồ. Bạn nói thêm tìm kiếm, nhưng tìm cái gì, có phân trang không? Agent buộc phải đoán. Hai, quy ước chỉ nằm trong đầu bạn. Cả nhóm dùng SQLAlchemy 2.0 nhưng agent viết kiểu 1.x, vì nó chưa từng thấy quy ước đó. Ba, môi trường thiếu thứ, agent đốt ngữ cảnh vào lỗi cài gói thay vì làm việc chính. Bốn, không có cách xác minh. Không test, không lint, agent nhìn lại code thấy ổn là tuyên bố xong. Năm, mất trạng thái. Mỗi phiên mới lại phải khám phá dự án từ đầu.

## s06-verification-gap
> [Manim] Hai thanh đo cạnh nhau: "Agent tự tin" (cyan, đầy) và "Đúng thực tế" (xanh lá, thấp hơn). Khoảng trống giữa hai đỉnh tô đỏ, nhãn "Khoảng cách xác minh". Bên dưới, một ống ngữ cảnh đang cạn dần, chip đỏ "context anxiety: bỏ qua xác minh".
Chỗ thứ tư đáng nói riêng. Khoảng chênh giữa sự tự tin của agent và độ đúng thật của kết quả được gọi là khoảng cách xác minh. Agent nói tôi xong rồi khi chưa xong, đó là kiểu thất bại phổ biến nhất. Anthropic còn thấy: khi agent cảm nhận ngữ cảnh sắp cạn, nó vội kết thúc và bỏ bước kiểm tra. Họ gọi đó là context anxiety, tức lo lắng ngữ cảnh. Nếu không có điều kiện hoàn thành chạy được bằng lệnh, agent sẽ tự đặt ra định nghĩa hoàn thành của riêng nó.

## s07-diagnostic-loop
> [Manim] Vòng lặp bốn nút theo icon_loop: "Chạy" → "Quan sát lỗi" → "Quy về một lớp" → "Sửa lớp đó" → quay lại "Chạy". Bên phải, cột năm lớp màu tím: "Đặc tả tác vụ", "Ngữ cảnh", "Môi trường", "Xác minh", "Trạng thái"; mỗi vòng chấm cyan dừng ở một lớp và lớp đó sáng lên. Góc dưới: icon_doc "nhật ký" với ba dòng ✔/✘ + tên lớp.
Nguyên tắc cốt lõi của bài này rất ngắn: khi có sự cố, kiểm tra harness trước, đổi mô hình sau. Nếu mô hình đó làm tốt những việc tương tự có cấu trúc rõ, hãy mặc định lỗi ở harness. Cách làm là vòng lặp chẩn đoán. Chạy agent, quan sát lỗi, quy lỗi về một trong năm lớp: đặc tả tác vụ, ngữ cảnh, môi trường, xác minh, hoặc trạng thái. Sửa đúng lớp đó rồi chạy lại. Ghi một cuốn nhật ký đơn giản: việc nào đạt, việc nào hỏng, hỏng ở lớp nào. Sau vài vòng, bạn sẽ thấy điểm nghẽn nằm ở đâu.

## s08-openai-experiment
> [Manim] Dòng thời gian ngang: mốc "08/2025 · repo trống · 3 kỹ sư" → mốc "5 tháng sau · khoảng 1 triệu dòng code". Dưới dòng thời gian, các chip đếm: "7 kỹ sư", "khoảng 1.500 PR", "3,5 PR / kỹ sư / ngày". Nhãn "chỉ Codex viết code". Dòng nguồn: "OpenAI, Harness engineering".
Tháng tám năm 2025, ba kỹ sư OpenAI bắt đầu từ một repo trống với một quy tắc: họ không tự viết code, chỉ Codex viết. Năm tháng sau, repo có khoảng một triệu dòng code, nhóm lên bảy kỹ sư, và đã gộp khoảng một nghìn năm trăm pull request, trung bình ba phẩy năm pull request mỗi kỹ sư mỗi ngày. Lúc đầu tiến độ lại chậm hơn dự kiến. Codex không kém, nó chỉ thiếu công cụ và cấu trúc. Mỗi lần vướng, họ không hỏi agent đã cố đủ chưa, mà hỏi agent đang thiếu năng lực gì.

## s09-smaller-example
> [Manim] Thẻ "Trước": chip vàng prompt một câu "thêm endpoint tùy chọn người dùng"; ba chip đỏ "khám phá repo cả phiên", "sai mẫu xử lý lỗi, SQLAlchemy cũ", "báo xong nhưng lỗi runtime". Thẻ "Sau": icon_doc `AGENTS.md`, terminal 1 dòng `$ pytest tests/api/v2/ && python -m mypy src/`; kết quả xanh lá "theo quy ước, tự kiểm bằng lệnh". Nhãn nhỏ "ví dụ trong bài giảng".
Bài giảng còn kể một ví dụ gần hơn. Một nhóm nhờ agent thêm một endpoint vào ứng dụng FastAPI, chỉ bằng một câu yêu cầu. Agent mất gần cả phiên dò cấu trúc repo, viết code sai mẫu xử lý lỗi của dự án, dùng cú pháp SQLAlchemy cũ, rồi báo xong khi endpoint vẫn lỗi lúc chạy. Sau đó nhóm thêm file AGENTS chấm MD mô tả kiến trúc và phiên bản công nghệ, thêm lệnh xác minh chạy pytest và mypy. Cùng mô hình đó giờ làm theo quy ước và tự kiểm tra bằng lệnh. Họ không đổi mô hình, họ đổi harness.

## s10-do-now
> [Manim] icon_doc `AGENTS.md` ở thư mục gốc repo (cây thư mục nhỏ). Ba mục hiện dần bên trong: "Tech stack + phiên bản", "Quy ước kiến trúc", "Lệnh xác minh". Bên dưới, khung "Tiêu chí hoàn thành" với các dòng: `GET /api/search?q=xxx`, `phân trang, mặc định 20 mục`, `đoạn trích được tô sáng`, `pytest vượt qua`, `mypy --strict vượt qua`. Góc phải: thumbnail nhỏ video kế tiếp "P0-02 · Harness thật sự là gì?".
Việc bạn làm được ngay hôm nay: tạo một file AGENTS chấm MD ở thư mục gốc repo. Ghi ba thứ: công nghệ và phiên bản đang dùng, các quy ước kiến trúc, và lệnh xác minh mà agent phải chạy. Với việc tiếp theo bạn giao, đừng chỉ viết thêm tìm kiếm. Hãy viết tiêu chí hoàn thành kiểm được bằng lệnh: endpoint nào, phân trang mặc định hai mươi mục, test và kiểm tra kiểu đều qua. Bài giảng coi đây là bước có lợi tức cao nhất. Video tiếp theo: harness thật sự là gì, mọi thứ ngoài trọng số mô hình.
