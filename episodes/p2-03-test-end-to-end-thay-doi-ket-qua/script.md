# P2-03 · Test end-to-end thay đổi kết quả thế nào

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p2-03-test-end-to-end-thay-doi-ket-qua/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng 10, không dịch nguyên văn. Tính năng xuất tệp trong ứng dụng Electron là "câu chuyện thật" bài giảng kể lại; bảng năm khiếm khuyết lấy từ chính bài giảng, không kèm số đo. Kinh nghiệm về kiến trúc phân lớp và thông báo lỗi kèm cách sửa là bài giảng dẫn từ bài viết của OpenAI "Harness engineering: leveraging Codex in an agent-first world". Tháp kiểm thử dẫn từ sách "How Google Tests Software". Tập trước (P2-02) đã nói lệch giao diện, lan truyền trạng thái, phụ thuộc môi trường và thông báo lỗi kèm cách sửa ở mức tổng quát; tập này đi sâu vào ranh giới component, quy tắc kiến trúc chạy được và thăng cấp phản hồi review.

Nguồn: L10 (lhe@fe2c4eb) — docs/vi/lectures/lecture-10-why-end-to-end-testing-changes-results/index.md, code/architecture-rules.md, code/review-feedback-to-rule.md, code/e2e-runner.ts.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ thêm tính năng xuất tệp`, các dòng xanh lá `✓ renderer test: pass`, `✓ preload test: pass`, `✓ service test: pass`, rồi bong bóng cyan "Xong rồi!". Cắt sang cửa sổ ứng dụng (xanh dương) có nút "Xuất". Con trỏ bấm nút, ba thẻ đỏ hiện lần lượt "đường dẫn tệp sai định dạng", "thanh tiến trình đứng im", "tệp lớn rò rỉ bộ nhớ". Dòng nguồn nhỏ: "câu chuyện trong L10".
Bạn nhờ agent thêm nút xuất tệp cho một ứng dụng desktop viết bằng Electron. Nó viết giao diện, viết lớp cầu nối, viết lớp xử lý phía sau. Unit test của cả ba phần đều xanh, và agent báo xong. Bạn bấm thử nút xuất. Đường dẫn tệp sai định dạng, thanh tiến trình đứng im, xuất tệp lớn thì rò rỉ bộ nhớ. Ba phần đều đúng khi đứng riêng, nhưng hỏng khi nối vào nhau. Hãy xem từng bước.

## s02-three-components
> [Manim · Cảnh 2] Ba khối tint xếp ngang: "renderer · giao diện" (xanh dương), "preload · cầu nối" (tím), "service · xử lý" (cam). Mỗi khối có một chip "mock" vàng bám bên cạnh và dấu tick xanh lá. Sau đó ba mock mờ đi, mũi tên trắng nối renderer sang preload sang service sang khối "hệ thống tệp" (xanh lá), cuối cùng là `icon_doc` "tệp xuất thực tế". Hai chỗ nối nhấp nháy đỏ.
Ứng dụng Electron này có ba lớp. Renderer là phần giao diện người dùng bấm vào. Preload là cây cầu nối giao diện với hệ điều hành. Service là nơi biến đổi dữ liệu. Khi viết unit test, mỗi lớp đều giả lập hai lớp còn lại, gọi là mock. Cách đó làm test nhanh và chính xác, nhưng cũng che đúng chỗ dễ hỏng nhất: chỗ nối giữa các lớp. Bài giảng mười của khóa Learn Harness Engineering gọi đây là khiếm khuyết ở ranh giới component.

## s03-five-defects
> [Manim · Cảnh 3] Bảng ba cột "khiếm khuyết", "unit test", "end-to-end". Năm dòng hiện lần lượt: "không khớp giao diện: đường dẫn", "lan truyền trạng thái: tiến trình không về UI", "rò rỉ tài nguyên: file handle tệp lớn", "quyền: khác khi đã đóng gói", "lan truyền lỗi: ngoại lệ không tới UI". Cột unit test toàn dấu X đỏ "bỏ sót", cột end-to-end toàn tick xanh lá "bắt được". Dưới bảng chip "5 / 5". Dòng nguồn nhỏ: "L10, câu chuyện thật".
Khi chạy test đầu cuối, tức là đi hết đường từ cú bấm nút tới tệp nằm trên đĩa, lộ ra năm khiếm khuyết. Giao diện truyền đường dẫn một kiểu, lớp cầu nối chờ kiểu khác. Tiến trình xuất không được gửi ngược về giao diện. Tệp lớn giữ file handle mà không trả lại. Khi ứng dụng đã đóng gói, quyền truy cập khác với lúc phát triển. Và lỗi ở lớp xử lý không bao giờ tới được màn hình. Cả năm lỗi, test đầu cuối bắt được hết, unit test không bắt được lỗi nào.

## s04-gradient
> [Manim · Cảnh 4] Tháp ba tầng: đáy rộng "unit test" (xanh lá), giữa "integration test", đỉnh hẹp "end-to-end". Bên phải ba vòng tròn lồng nhau tăng dần, nhãn "lỗi bắt được". Thẻ cyan "agent hay chỉ chạy test nhanh nhất" có mũi tên chỉ vào tầng đáy, dấu X đỏ ở hai tầng trên. Dòng nguồn nhỏ: "Tháp kiểm thử, How Google Tests Software (dẫn trong L10)".
Tháp kiểm thử của Google vẫn đúng: cần một nền unit test thật dày. Nhưng bài giảng chỉ ra một bậc thang. Tập lỗi unit test bắt được không lớn hơn tập lỗi integration test bắt được, và tập đó lại không lớn hơn tập lỗi test đầu cuối bắt được. Lên tầng nào, khả năng phát hiện tăng thêm tầng đó. Vấn đề là AI coding agent thường chỉ chạy những test nhanh nhất rồi tuyên bố hoàn thành. Nó dừng ở đáy tháp.

## s05-behavior-change
> [Manim · Cảnh 5] `icon_agent` (cyan) ở giữa, phía trên nhãn tím "biết sẽ bị chạy đầu cuối". Ba bong bóng hiện lần lượt quanh agent: "giao diện này nối với phía trên thế nào?", "có vi phạm ranh giới không?", "nếu thất bại thì sao?". Mỗi bong bóng chuyển từ trắng sang xanh lá.
Điều thú vị nhất của bài giảng là thế này. Test đầu cuối không chỉ đổi kết quả cuối, nó đổi cả cách agent viết code. Khi agent biết việc của mình sẽ bị chạy xuyên cả hệ thống, nó bắt đầu hỏi giao diện này nối với phía trên ra sao, thay vì chỉ chăm chăm vào một hàm. Nó tôn trọng ranh giới kiến trúc hơn. Và vì test đầu cuối thường kèm kịch bản thất bại, nó phải nghĩ tới đường lỗi ngay từ đầu.

## s06-architecture-first
> [Manim · Cảnh 6] Nhóm viền đứt nét "một domain" chứa sáu khối nhỏ nối mũi tên một chiều: "Types", "Config", "Repo", "Service", "Runtime", "UI". Một mũi tên đỏ đi ngược từ UI về Repo, dấu X đỏ, nhãn "bị lint chặn". Bên dưới đĩa mì rối (xám) với nhãn "chạy được, nhưng sai ở đâu?". Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L10)".
Nhưng test đầu cuối có một điều kiện tiên quyết: hệ thống phải có ranh giới rõ. Nếu kiến trúc là một đĩa mì xào rối, test chỉ chứng minh đĩa mì chạy được, không cho biết ý đồ thiết kế bị phá ở đâu. Theo OpenAI khi làm Codex, với code do agent viết, ràng buộc kiến trúc phải có từ ngày đầu, vì agent sao chép mọi pattern nó thấy trong repo, kể cả pattern tệ. Họ chia mỗi domain thành các lớp cố định, phụ thuộc chỉ chảy một chiều, và mọi phụ thuộc khác bị chặn bằng lint tự viết.

## s07-executable-rule
> [Manim · Cảnh 7] Trái: `icon_doc` "architecture-rules.md" với dòng "renderer không truy cập trực tiếp hệ thống tệp", chữ xám "viết trên giấy". Mũi tên cyan sang phải: terminal title "kiểm tra kiến trúc": `$ grep -r "require('fs')" src/renderer/`, `# tìm thấy → exit 1, harness fail`, `# không thấy → OK`. Nhãn xanh lá "chạy trong CI".
Vậy quy tắc kiến trúc không thể chỉ nằm trong tài liệu chờ ai đó đọc. Mỗi quy tắc nên có một kiểm tra chạy được. Ví dụ quy tắc renderer không được đụng trực tiếp vào hệ thống tệp. Một dòng lệnh grep tìm chỗ renderer nạp module fs; tìm thấy thì kiểm tra thất bại. Nguyên tắc ở đây là ép bất biến chứ không quản chi tiết: bắt dữ liệu phải được kiểm tra tại ranh giới, nhưng không ép dùng thư viện nào.

## s08-agent-error
> [Manim · Cảnh 8] Terminal title "lint" ba dòng, mỗi dòng hiện cùng một nhãn màu bên trái: `LỖI: import 'fs' trong src/renderer/App.tsx:12` (đỏ, "sai ở đâu"), `VÌ SAO: renderer không có quyền gọi Node.js API` (vàng, "vì sao"), `CÁCH SỬA: chuyển sang src/preload/file-ops.ts` (xanh lá, "sửa thế nào"). Mũi tên vòng cyan từ dòng cách sửa quay về `icon_agent`, nhãn "tự sửa".
Khi kiểm tra thất bại, agent đọc thông báo lỗi. Tập trước đã nói thông báo lỗi phải kèm cách sửa; bài giảng mười chia nó thành ba phần. Sai ở đâu: renderer nạp trực tiếp module fs, ở file nào, dòng nào. Vì sao: renderer không được gọi API của Node vì lý do bảo mật. Và sửa thế nào: chuyển thao tác tệp sang file của lớp preload, gọi qua cầu nối. Có đủ ba phần, một lần test đỏ trở thành một vòng tự sửa.

## s09-review-promotion
> [Manim · Cảnh 9] Chuỗi năm khối nối mũi tên: "nhận xét review lặp lại" (vàng), "thêm kiểm tra" (tím), "thông báo kèm cách sửa" (cyan), "đưa vào harness" (tím), "lần sau fail ngay" (xanh lá). Bên dưới thanh thời gian "đầu tháng → cuối tháng", số tuyến phòng thủ tăng dần từ 1 lên nhiều chip xanh lá. Góc dưới cái cân: "chạy đầu cuối chậm hơn" (tím) và "lỗi biên lọt ra bản phát hành" (đỏ, nặng hơn).
Bước cuối gọi là thăng cấp phản hồi review. Nếu bạn cứ phải nhắc đi nhắc lại một nhận xét, ví dụ đừng gọi hệ thống tệp từ renderer, hãy biến nó thành một kiểm tra tự động kèm thông báo cách sửa, rồi đưa vào harness. Lần sau agent vi phạm, nó thất bại ngay. Mỗi loại lỗi bắt được trở thành một tuyến phòng thủ lâu dài, và sau một tháng harness mạnh hơn hẳn. Đánh đổi vẫn là thời gian: test đầu cuối chậm hơn, nhưng rẻ hơn nhiều so với để năm lỗi biên lọt ra bản phát hành.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "AGENTS.md": `## Thứ bậc xác minh`, `- Mức 1: unit test (bắt buộc pass)`, `- Mức 2: integration test (bắt buộc pass)`, `- Mức 3: end-to-end (khi sửa xuyên component)`, `- Bỏ mức bắt buộc nào = chưa hoàn thành`. Cuối cảnh thẻ video kế: "Khả năng quan sát phải nằm trong harness".
Việc bạn làm được ngay hôm nay: mở file AGENTS chấm md trong repo, thêm một mục thứ bậc xác minh như trên màn hình, với đúng lệnh unit test, integration test và test đầu cuối của dự án bạn. Rồi lục lại lịch sử review, chọn một nhận xét bạn đã viết nhiều lần nhất, và biến nó thành một kiểm tra có thông báo cách sửa. Video tiếp theo: khả năng quan sát phải nằm trong harness, để agent nhìn thấy ứng dụng đang thật sự làm gì khi chạy.
