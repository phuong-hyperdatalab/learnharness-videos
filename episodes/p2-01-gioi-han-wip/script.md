# P2-01 · Agent làm lan man mà không làm xong: giới hạn WIP

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p2-01-gioi-han-wip/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F11 (mô phỏng từng vòng), mở H1 (con số bất ngờ), kết E5 (cây quyết định). Độ dài mục tiêu khoảng 6 phút (khoảng 850 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Mô phỏng chạy trên trường hợp REST API 8 tính năng mà L07 kể dưới mục "Câu chuyện thật" nhưng không dẫn dự án hay dữ liệu công bố, nên lời đọc xem đây là ví dụ minh họa: 5 tính năng mở cùng lúc, khoảng 800 dòng trên 12 tệp, 20% pass, 3/8 hết phiên 3; WIP = 1 thì khoảng 200 dòng trên 4 tệp, 7/8 hết phiên 4 (tính năng 8 bị chặn bởi phụ thuộc bên ngoài); tổng khoảng 800 dòng qua 4 phiên so với khoảng 1.200 dòng qua 3 phiên; 87,5% so với 37,5%. Phép chia C/k, sáu bước "tiện thể", định nghĩa vượt phạm vi/dở dang, định luật Little, bằng chứng hoàn thành (curl trả 201), bề mặt phạm vi bốn trạng thái, VCR < 1.0 chặn việc mới, ba quy tắc AGENTS.md/CLAUDE.md và hướng dẫn của Anthropic đều lấy từ L07 ở HEAD. Cây quyết định cuối là phần tự tổng hợp từ các ý trên.

Nguồn: L07 (lhe@fe2c4eb) — docs/vi/lectures/lecture-07-why-agents-overreach-and-under-finish/index.md và code/next-task-template.md, code/scope-surface-example.md, code/scope-tracker.ts.

## s01-bay-tren-tam
> [Manim · Cảnh 1] Nền trống. Hai con số rất lớn hiện cạnh nhau: trái đỏ "3/8", phải xanh lá "7/8". Dưới mỗi số một hàng 8 ô vuông tô màu tương ứng. Giữa hai số hiện dấu hỏi trắng, rồi đổi thành nhãn cyan "số việc mở cùng lúc". Dòng nguồn nhỏ: "ví dụ minh họa, L07".
Bảy trên tám tính năng xong, so với ba trên tám. Cùng một dự án REST API tám tính năng, chỉ khác số việc được phép mở cùng lúc. Bài giảng bảy của khóa Learn Harness Engineering kể trường hợp này mà không kèm dữ liệu công bố, nên ta xem nó là ví dụ minh họa. Vậy vì sao bớt việc lại xong nhiều hơn?

## s02-chia-ngan-sach
> [Manim · Cảnh 2] Một thanh ngang lớn cyan, nhãn "ngân sách lý luận = C". Đường nét đứt đỏ ngang qua, nhãn "mức tối thiểu để xong một việc". Bộ đếm "k = 1": thanh nguyên khối, vượt vạch. Bộ đếm nhảy "k = 2", rồi "k = 5": thanh tách thành các khối "C / k" thấp dần; ở k = 5 cả năm khối nằm dưới vạch, đổi đỏ.
Cơ chế gói trong một phép chia. Gọi dung lượng ngữ cảnh của agent là C. Nếu nó mở k việc cùng lúc, mỗi việc nhận trung bình C chia k sức lý luận. Mở năm việc, mỗi việc chỉ còn một phần năm. Khi phần chia rơi xuống dưới mức tối thiểu để làm xong một việc, không việc nào xong cả. Sự chú ý của agent là tài nguyên có hạn, và mỗi việc mở thêm lại cắt nó nhỏ hơn.

## s03-phien-mot-nam-viec
> [Manim · Cảnh 3] Bộ đếm góc trên phải "phiên 1", nhãn đỏ "không ràng buộc". Hàng 8 ô tính năng màu xám. `icon_agent` cyan bắn mũi tên tới 5 ô cùng lúc, cả 5 sáng cyan với vạch tiến độ dở dang. Nhãn "~800 dòng · 12 tệp". Thanh đo "pass E2E" bên phải: 1 ô xanh lá "đăng ký", 4 ô đỏ với nhãn nhỏ "schema thiếu logic xác thực", "route trả sai định dạng". Thanh đo dừng ở "20%". Dòng nhỏ: "ví dụ minh họa".
Giờ chạy mô phỏng. Phiên một, không có ràng buộc nào. Agent mở năm trong tám tính năng cùng lúc. Hết phiên, nó viết khoảng tám trăm dòng trên mười hai tệp. Nhưng khi chạy kiểm tra end-to-end, tức kiểm hành vi từ đầu đến cuối, chỉ đăng ký người dùng chạy được. Bốn tính năng kia dở dang: schema đã tạo mà thiếu logic xác thực, route đã khai báo mà trả phản hồi sai định dạng. Thanh đo dừng ở hai mươi phần trăm.

## s04-tien-the-them-viec
> [Manim · Cảnh 4] Thu về một ô "thêm đăng ký người dùng". `icon_agent` ở giữa; sáu ô đánh số hiện lần lượt quanh nó: 1 "User model", 2 "route đăng ký", 3 "dịch vụ gửi mail", 4 "bcrypt hash mật khẩu", 5 "refactor error middleware", 6 "sắp lại thư mục test". Ô 5 và 6 có nhãn nhỏ vàng "tiện thể"; ô 4 có nhãn nhỏ cam "phát sinh". Bộ đếm "việc con đang mở" nhảy từ 1 lên 6. Cuối cảnh cả sáu ô viền đỏ, vạch tiến độ dở dang.
Vì sao một agent lại ôm nhiều việc thế? Nhìn vào chỉ một tính năng: thêm đăng ký người dùng. Agent tạo model, viết route. Thấy cần xác minh email, nó thêm dịch vụ gửi mail. Thấy mật khẩu phải hash, nó kéo thư viện bcrypt vào. Thấy xử lý lỗi chưa đồng nhất, nó refactor middleware chung. Thấy thư mục test lộn xộn, nó sắp lại. Với agent, thêm một việc tiện thể gần như chẳng tốn token nào. Sáu việc, việc nào cũng dở.

## s05-vong-xoay-do-dang
> [Manim · Cảnh 5] Hình chậm lại. Ba khối tint nối thành vòng tròn bằng mũi tên: đỏ "vượt phạm vi", đỏ "dở dang", cam "độ phức tạp tăng". Bộ đếm phiên nhảy "phiên 2", "phiên 3"; hàng 8 ô tính năng chỉ thêm dần ô xanh lá, dừng ở "3/8 · 37,5%". Góc dưới công thức nhỏ "L = λ × W", nhãn "định luật Little". Dòng nguồn nhỏ: "ví dụ minh họa, L07".
Đây là điểm gãy, và nó có tên. Vượt phạm vi, hay overreach, là mở nhiều việc hơn mức nên mở. Dở dang, hay under-finish, là khi tỷ lệ việc đã mở mà pass xác minh tụt xuống dưới ngưỡng. Hai thứ nuôi nhau: code dở làm hệ thống rối hơn, hệ thống rối lại kéo agent lan man ở việc sau. Kanban hay dùng định luật Little để nói điều này: việc dở càng nhiều, mỗi việc càng lâu mới xong. Hết phiên ba, mới xong ba trên tám.

## s06-wip-bang-mot
> [Manim · Cảnh 6] Xoá sạch. Bộ đếm "WIP = 1" (cyan) thay nhãn "không ràng buộc". Hàng 8 ô xám; mỗi lúc chỉ một ô sáng cyan, xong thì chuyển xanh lá có dấu tích "commit" rồi mới tới ô kế. Phiên 1 chỉ một ô (đăng ký); các phiên sau, các ô xanh nối tiếp nhau. "phiên 1": nhãn "~200 dòng · 4 tệp · 100% pass". Bộ đếm nhảy tới "phiên 4": 7 ô xanh lá, ô thứ 8 xám nhãn "bị chặn: phụ thuộc bên ngoài". Dòng tổng nhỏ "~800 dòng / 4 phiên so với ~1.200 dòng / 3 phiên". Hai thanh đo đặt cạnh: đỏ "37,5%", xanh lá "87,5%". Dòng nhỏ: "ví dụ minh họa".
Giờ đổi đúng một tham số: giới hạn WIP, viết tắt của work in progress, đặt bằng một. Chạy lại. Phiên một chỉ làm đăng ký người dùng: khoảng hai trăm dòng trên bốn tệp, test end-to-end pass hết, commit sạch. Hết phiên bốn, bảy trên tám tính năng xong, cái cuối vướng phụ thuộc bên ngoài. Tổng code còn ít hơn: khoảng tám trăm dòng qua bốn phiên, so với chừng một nghìn hai trăm dòng qua ba phiên.

## s07-the-nao-la-xong
> [Manim · Cảnh 7] Hai cột: trái gạch đỏ "code trông có vẻ ổn", phải xanh lá "hành vi pass kiểm tra". Bên dưới Terminal title "feature_list": `F01: Đăng ký người dùng`, `$ curl -X POST /api/register ...`, `# mong đợi: status 201`, `# trạng thái: passing`.
Cả mô phỏng dựa vào một chữ: pass. Thế nào thì một việc được tính là xong? Bài giảng gọi đó là bằng chứng hoàn thành: một điều kiện chạy được mà việc phải thỏa trước khi chuyển từ đang làm sang xong. Thiếu nó, agent sẽ coi code trông ổn là xong. Trong danh sách tính năng, mục đăng ký kèm một lệnh curl gửi yêu cầu đăng ký, và chỉ tính là xong khi phản hồi trả mã hai trăm lẻ một.

## s08-be-mat-pham-vi
> [Manim · Cảnh 8] `icon_doc` vàng "bề mặt phạm vi (JSON / Markdown)". Đồ thị nhỏ các nút nối bằng mũi tên phụ thuộc, mỗi nút một màu trạng thái: xám "not_started", cyan "active" (đúng một nút), đỏ "blocked", xanh lá "passing". Bên phải thanh đo "VCR = đã xác minh / đã kích hoạt"; khi tụt dưới 1.0 thanh chuyển đỏ, ổ khóa hiện trên nút "mở việc mới".
Để giữ WIP bằng một qua nhiều phiên, phạm vi phải nằm ngoài cuộc hội thoại, trong một tệp máy đọc được ở repo. Bài giảng gọi đó là bề mặt phạm vi: mỗi đơn vị công việc là một nút, phụ thuộc là cạnh, và chỉ có bốn trạng thái: chưa bắt đầu, đang làm, bị chặn, đã pass. Harness có thể theo dõi tỷ lệ việc đã xác minh trên việc đã mở, và chặn mở việc mới khi tỷ lệ này còn dưới một.

## s09-ba-dong-trong-agents-md
> [Manim · Cảnh 9] Terminal title "AGENTS.md": `## Quy tắc làm việc`, `- Làm một tính năng tại một thời điểm`, `- Chỉ sang tính năng sau khi đã pass E2E`, `- Không tiện thể refactor tính năng khác`. Bên dưới dòng nhỏ: "Anthropic: làm từng tính năng → xác minh → commit → cập nhật tiến độ".
Quy tắc gói trong ba dòng của AGENTS chấm md hay CLAUDE chấm md: làm một tính năng một lúc, chỉ sang tính năng sau khi cái hiện tại pass end-to-end, không tiện thể refactor tính năng khác. Anthropic cũng hướng dẫn agent chạy dài theo nhịp này: làm, xác minh, commit, cập nhật tiến độ. Giới hạn WIP cộng bằng chứng hoàn thành tạo ra áp lực hoàn thành, buộc agent xong việc này mới mở việc khác. Phiên đầu trông chậm, nhưng phần đã xong là xong thật.

## s10-cay-mo-viec-moi
> [Manim · Cảnh 10] Cây quyết định dựng dần. Gốc vàng "Agent định mở việc mới?". Nhánh 1 "Việc đang làm đã có bằng chứng pass?": đỏ "Chưa → làm tiếp đúng việc đó"; xanh lá "Rồi → commit, cập nhật tệp phạm vi, chọn việc kế". Nhánh 2 tím "Vướng phụ thuộc bên ngoài?" → "đánh dấu blocked, chọn việc khác". Nhánh 3 cam "Thấy chỗ khác cần sửa?" → "ghi vào hàng đợi, không sửa tiện thể". Cuối cảnh nhánh xanh lá nhấp nháy, nhãn nhỏ "pass thật chưa?".
Đây là cây quyết định trước mỗi lần mở việc mới. Việc đang làm có bằng chứng pass chưa? Chưa thì làm tiếp đúng việc đó. Rồi thì commit, cập nhật tệp phạm vi, chọn việc kế. Vướng phụ thuộc bên ngoài thì đánh dấu bị chặn, chọn việc khác. Thấy chỗ khác cần sửa thì ghi vào hàng đợi, không sửa tiện thể. Nhánh đã pass chỉ đáng tin khi agent không tự tuyên bố xong quá sớm, và đó là chuyện của tập sau.
