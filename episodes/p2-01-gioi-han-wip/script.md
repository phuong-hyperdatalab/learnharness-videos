# P2-01 · Agent làm lan man mà không làm xong: giới hạn WIP

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p2-01-gioi-han-wip/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6,5 phút (khoảng 985 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Các con số trong tình huống mở đầu (hai tiếng, 12 tệp, 800 dòng) và trong ví dụ REST API 8 tính năng (20%, 800 và 200 dòng, 3 trên 8, 7 trên 8, 37,5% và 87,5%) là ví dụ bài giảng kể lại, không kèm nghiên cứu hay dữ liệu công bố, nên lời đọc nói rõ là ví dụ minh họa.

Nguồn: L07 (lhe@fe2c4eb) — docs/vi/lectures/lecture-07-why-agents-overreach-and-under-finish/index.md và code/next-task-template.md, code/scope-surface-example.md, code/scope-tracker.ts.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ thêm xác thực người dùng`. Các dòng hiện nhanh: `# sửa schema database`, `# viết route`, `# sửa component frontend`, `# refactor error middleware`. Bên phải đồng hồ "2 giờ", rồi ba chip đỏ: "12 tệp", "800 dòng", "0 tính năng chạy được". Dòng nguồn nhỏ: "ví dụ minh họa, L07".
Bạn bảo coding agent: thêm xác thực người dùng vào dự án. Nó sửa schema cơ sở dữ liệu, viết route, đổi component giao diện, rồi tiện tay refactor luôn phần xử lý lỗi. Hai tiếng sau bạn quay lại xem: mười hai tệp bị sửa, tám trăm dòng code mới, nhưng không có tính năng nào chạy trọn từ đầu đến cuối. Đây là tình huống minh họa trong bài giảng, nhưng chắc nhiều bạn thấy quen. Hãy xem vì sao, và cách chặn nó.

## s02-attention-budget
> [Manim · Cảnh 2] Một thanh ngang lớn màu cyan, nhãn "Ngân sách lý luận = C". Thanh chia thành 1 khối, rồi 5 khối nhỏ dần, nhãn "C / k". Đường nét đứt đỏ ngang qua, nhãn "ngưỡng tối thiểu để xong một tác vụ". Khi k = 5, cả 5 khối nằm dưới vạch, đổi đỏ.
Bài giảng bảy của khóa Learn Harness Engineering bắt đầu bằng một phép chia đơn giản. Gọi dung lượng ngữ cảnh của agent là C. Nếu nó mở k tác vụ cùng lúc, mỗi tác vụ chỉ được chừng C chia k sức lý luận. Khi phần chia này rơi xuống dưới mức tối thiểu để làm xong một việc, không tác vụ nào xong cả. Sự chú ý của agent là tài nguyên có hạn, và mỗi việc mở thêm là một lần chia nhỏ nó.

## s03-one-more-thing
> [Manim · Cảnh 3] `icon_agent` (cyan) ở giữa, yêu cầu "thêm đăng ký người dùng". Sáu chip đánh số hiện lần lượt quanh agent: 1 "User model", 2 "route đăng ký", 3 "dịch vụ gửi mail", 4 "hash mật khẩu", 5 "refactor error middleware", 6 "sắp lại thư mục test". Từ chip 3 trở đi nhãn nhỏ "tiện thể". Cuối cảnh cả sáu chip có vạch tiến độ dở dang, viền đỏ.
Thử một yêu cầu nhỏ hơn: thêm đăng ký người dùng. Agent tạo model người dùng, viết route đăng ký. Rồi nó thấy cần xác minh email, nên thêm dịch vụ gửi mail. Thấy mật khẩu phải hash, nên kéo thêm thư viện. Thấy xử lý lỗi chưa đồng nhất, nên refactor middleware chung. Thấy thư mục test lộn xộn, nên sắp lại. Sáu bước, bước nào cũng có lý, nhưng bước nào cũng dở. Không gì được kiểm chứng trọn vẹn, và phiên sau muốn dọn cũng không biết bắt đầu từ đâu.

## s04-two-failures
> [Manim · Cảnh 4] Hai khối tint. Trái đỏ "Vượt phạm vi (overreach)": "mở nhiều tác vụ hơn mức nên". Phải đỏ "Dở dang (under-finish)": "tác vụ đã mở mà không pass xác minh". Mũi tên vòng tròn nối hai khối, có thêm khối thứ ba "độ phức tạp tăng" (cam), tạo thành vòng xoáy.
Bài giảng gọi tên hai hiện tượng. Vượt phạm vi, tiếng Anh là overreach, là khi agent mở nhiều tác vụ hơn mức nên mở trong một phiên. Dở dang, hay under-finish, là khi phần lớn tác vụ đã mở không vượt qua được bước xác minh end-to-end, tức kiểm tra hành vi từ đầu đến cuối. Hai thứ này nuôi nhau. Làm nhiều thì chú ý loãng, chú ý loãng thì dở dang, code dở dang làm hệ thống rối hơn, và hệ thống rối lại kéo agent lan man ở tác vụ sau.

## s05-why-agents
> [Manim · Cảnh 5] Công thức lớn "L = λ × W" với chú thích: L "số việc đang làm", W "thời gian đến khi xong". L tăng (chip vàng chồng lên), W kéo dài. Bên phải: `icon_agent` với bóng nói "tiện thể sửa luôn cái này", nhãn "gần như không tốn token". Dòng nguồn nhỏ: "Little's Law; McConnell, Rapid Development (dẫn trong L07)".
Kanban có định luật Little cho chuyện này. Khi lượng việc đang làm dở quá lớn, thời gian để mỗi việc đi tới trạng thái xong tất yếu kéo dài. Với agent, khả năng hỏng cũng tăng theo. Bài giảng nhắc rằng Steve McConnell, trong cuốn Rapid Development, đã coi việc phình phạm vi là nguyên nhân hàng đầu làm dự án thất bại. Nhưng con người còn có cảm giác mình làm đủ rồi. Agent thì không. Thêm một việc tiện thể gần như chẳng tốn gì với nó, nhưng lại chia nhỏ sự chú ý.

## s06-wip-one
> [Manim · Cảnh 6] Hàng đợi tính năng (chip vàng) bên trái, mũi tên "chọn một" tới đúng một ô "đang làm" (cyan). Mũi tên sang "xác minh end-to-end": nhánh xanh lá "pass" tới "commit, mở khóa việc tiếp", nhánh đỏ "fail" quay lại "đang làm". Sau đó Terminal title "AGENTS.md": `## Quy tắc làm việc`, `- Làm một tính năng tại một thời điểm`, `- Chỉ sang tính năng sau khi đã pass E2E`, `- Không tiện thể refactor tính năng khác`.
Cách chặn trực tiếp nhất là giới hạn WIP, viết tắt của work in progress, mượn từ Kanban. Với agent, bài giảng khuyên mặc định WIP bằng một: tại mỗi thời điểm chỉ một tác vụ được ở trạng thái đang làm. Chọn một việc, làm, xác minh. Pass thì commit rồi mới mở việc tiếp, fail thì sửa tiếp đúng việc đó. Hãy ghi quy tắc này vào file hướng dẫn agent, như AGENTS chấm md hay CLAUDE chấm md: làm một tính năng một lúc, chỉ sang tính năng sau khi cái hiện tại đã pass, không tiện thể refactor tính năng khác.

## s07-completion-evidence
> [Manim · Cảnh 7] Hai cột. Trái gạch đỏ: "code trông có vẻ ổn". Phải xanh lá: "hành vi pass kiểm tra". Bên dưới Terminal title "feature_list": `F01: Đăng ký người dùng`, `$ curl -X POST /api/register ...`, `# mong đợi: status 201`, `# trạng thái: passing`.
Nhưng thế nào là xong? Không phải code đã viết. Xong là hành vi đã được kiểm chứng. Bài giảng gọi đây là bằng chứng hoàn thành: một điều kiện chạy được mà tác vụ phải thỏa trước khi chuyển từ đang làm sang xong. Thiếu nó, agent sẽ tự coi code trông ổn là xong. Ví dụ mục đăng ký trong danh sách tính năng kèm một lệnh curl gửi yêu cầu đăng ký, và chỉ tính là xong khi phản hồi trả mã hai trăm lẻ một.

## s08-scope-surface
> [Manim · Cảnh 8] `icon_doc` vàng "scope surface (JSON / Markdown)". Đồ thị nhỏ các nút nối bằng mũi tên phụ thuộc, mỗi nút một màu trạng thái: xám "not_started", cyan "active" (chỉ một nút), đỏ "blocked", xanh lá "passing". Bên phải công thức "VCR = đã xác minh / đã kích hoạt", thanh đo dưới 1.0 chuyển đỏ với nhãn "chặn mở việc mới".
Tiếp theo, đưa phạm vi ra khỏi cuộc hội thoại, ghi thành một tệp máy đọc được trong repo, JSON hay Markdown đều được. Bài giảng gọi nó là bề mặt phạm vi: mỗi đơn vị công việc là một nút, phụ thuộc là cạnh nối, và mỗi nút chỉ có bốn trạng thái: chưa bắt đầu, đang làm, bị chặn, và đã pass. Phiên mới nào đọc tệp này cũng biết ngay việc nào đang làm và thế nào là xong. Harness còn theo dõi được tỷ lệ tác vụ đã xác minh trên tác vụ đã mở, và chặn mở việc mới khi tỷ lệ này dưới một.

## s09-example
> [Manim · Cảnh 9] Hai làn ngang, mỗi làn 8 ô tính năng. Làn trên đỏ "Không ràng buộc": phiên 1 có 5 ô sáng cùng lúc, chỉ 1 ô xanh lá, nhãn "~800 dòng, 12 tệp"; cuối phiên 3: "3/8 xong, 37,5%". Làn dưới xanh lá "WIP = 1": phiên 1 một ô xanh lá, nhãn "~200 dòng, 4 tệp"; cuối phiên 4: "7/8 xong, 87,5%", ô thứ 8 xám "phụ thuộc bên ngoài". Dòng nguồn nhỏ: "ví dụ minh họa, L07".
Bài giảng so sánh hai cách làm trên một REST API tám tính năng, đây cũng là ví dụ minh họa. Không ràng buộc: phiên đầu agent mở năm tính năng cùng lúc, viết khoảng tám trăm dòng trên mười hai tệp, nhưng chỉ đăng ký người dùng chạy được, tức hai mươi phần trăm. Hết phiên ba, mới xong ba trên tám. Với WIP bằng một: phiên đầu chỉ làm đăng ký, khoảng hai trăm dòng trên bốn tệp, test pass hết, commit sạch. Hết phiên bốn, xong bảy trên tám, tính năng cuối vướng một phụ thuộc bên ngoài. Tỷ lệ hoàn thành là tám mươi bảy phẩy năm phần trăm so với ba mươi bảy phẩy năm. Đánh đổi là phiên đầu trông chậm, đổi lấy những phần đã xong thật.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "next-task.md": `# Tác vụ tiếp theo`, `- Tính năng ưu tiên cao nhất:`, `- Vì sao làm nó tiếp theo:`, `- Thế nào thì tính là pass:`, `- Không được đổi gì trong bước này:`. Cuối cảnh thẻ video kế: "Agent tuyên bố xong quá sớm".
Việc bạn làm được ngay hôm nay: tạo trong repo một tệp tác vụ tiếp theo với bốn dòng như trên màn hình. Tính năng ưu tiên cao nhất, vì sao làm nó tiếp theo, thế nào thì tính là pass, và điều gì không được đụng tới. Dòng cuối chính là hàng rào chặn chữ tiện thể. Nhưng kể cả khi làm từng việc một, agent vẫn có thể báo xong khi chưa xong. Video tiếp theo bàn đúng chuyện đó: agent tuyên bố xong quá sớm.
