# P1-04 · Mỗi phiên phải để lại trạng thái sạch

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-04-moi-phien-de-lai-trang-thai-sach/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F10 (Nhật ký dự án), mở H4 (Câu hỏi có đáp án), kết E1 (Thử thách). Độ dài mục tiêu khoảng 6,5 phút (khoảng 950 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn.
Ghi chú sự thật: "tuần nhật ký" (thứ Hai đến thứ Sáu của repo) là khung kể chuyện dựng từ tình huống minh họa mở đầu bài giảng (20 tệp, 30 phút dò lại), lời đọc nói rõ là dựng lại. Bảng 12 tuần (68%, 61%, hơn 60 phút; 97%, 95%, 9 phút) được bài giảng ghi là dự án giả định ("hypothetical" ở bản tiếng Anh) dù mục "Câu chuyện thật" dùng cùng số, nên lời đọc nói là ví dụ giả định. Ngày thứ Sáu khoảng 20%, năm tháng thí nghiệm Codex, ba cách dọn có hệ thống là của OpenAI, bài giảng dẫn link gốc. Định luật Lehman do bài giảng dẫn. Tài liệu chất lượng A/C là mẫu trong bài.
Hình chủ đạo (F10): cột lịch bên trái, mỗi ngày/phiên là một thẻ; bảng "Trạng thái repo" bên phải với năm dòng (build, test, tiến độ, tệp tạm, khởi động) đổi màu theo từng phiên.

Nguồn: L12 (lhe@fe2c4eb) — docs/vi/lectures/lecture-12-why-every-session-must-leave-a-clean-state/index.md và code/cleanup-loop.md.

## s01-vi-sao-don-thu-sau
> [Manim · Cảnh 1] Giữa màn hình dấu hỏi lớn (vàng) trên tấm lịch tuần năm ô, ô "Thứ Sáu" nhấp nháy đỏ, nhãn "dọn repo cả ngày?". Dưới đó câu hỏi thứ hai hiện mờ: "Sau đó thôi dọn tay, repo vẫn sạch?". Lịch thu nhỏ sang cạnh trái thành cột nhật ký; bên phải khung trống "Trạng thái repo". Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L12)".
Vì sao một đội kỹ sư OpenAI từng dành trọn ngày thứ Sáu mỗi tuần chỉ để dọn repo? Và vì sao sau đó họ thôi dọn tay mà repo vẫn sạch? Video này trả lời cả hai câu, bằng cách đọc nhật ký một tuần của một repo do agent viết code.

## s02-thu-hai-phien-tuong-xong
> [Manim · Cảnh 2] Cột lịch trái: thẻ "Thứ Hai" sáng lên, trong thẻ `icon_agent` (cyan), đồng hồ "cả buổi chiều", nhãn "20 tệp đã sửa · commit". Bảng "Trạng thái repo" bên phải lần lượt đổi màu: "Build" đỏ, "Test" đỏ, "Tệp tạm" vàng (nhãn "debug rải rác"), "Tiến độ" xám gạch (nhãn "feature list cũ"). Dòng nguồn nhỏ: "tình huống minh họa, L12".
Thứ Hai. Tuần này dựng lại từ tình huống minh họa trong bài giảng mười hai của khóa Learn Harness Engineering. Agent làm cả buổi chiều, sửa hai mươi tệp, commit, rồi phiên kết thúc. Trên giấy, phiên đã xong. Nhưng nhìn bảng trạng thái bên phải. Build hỏng. Test đỏ. Tệp debug nằm rải rác. Feature list vẫn ghi như buổi sáng. Và không ai ghi lại phiên này đã làm tới đâu.

## s03-thu-ba-nua-gio-do-lai
> [Manim · Cảnh 3] Thẻ "Thứ Ba" sáng lên, `icon_agent` mới bước vào, đồng hồ đỏ "30 phút: phiên trước làm gì?". Bảng trạng thái giữ màu đỏ, rồi thêm hai dòng vàng "tệp debug mới". Phía dưới vòng mũi tên đỏ: "repo bừa" → "phiên sau dò lại" → "xây tiếp lên trên" → "bừa hơn", nhãn "vòng phản hồi dương".
Thứ Ba, phiên mới mở. Agent mới không biết hôm qua có gì, nên nửa giờ đầu chỉ để dò xem phiên trước thật ra đã làm gì, chỗ nào cố ý, chỗ nào là tạm. Rồi nó còn việc riêng phải làm. Nó lờ đống lộn xộn đi, xây tiếp lên trên, và để lại thêm vài tệp debug của chính nó. Lộn xộn sinh thêm lộn xộn. Bài giảng gọi đó là vòng phản hồi dương của entropy.

## s04-thu-tu-agent-bat-chuoc
> [Manim · Cảnh 4] Thẻ "Thứ Tư". Bên phải, bảng trạng thái mờ đi, thay bằng mặt bàn (khối tint trắng) nhãn "repo": một cốc cà phê, rồi hai, rồi phủ kín mặt bàn. `icon_agent` (cyan) có mũi tên "sao chép pattern" trỏ vào các cốc. Dòng nguồn nhỏ: "Lehman; OpenAI, Harness engineering (dẫn trong L12)".
Thứ Tư, chuyện tệ hơn. Định luật tiến hóa phần mềm của Lehman nói hệ thống thay đổi liên tục sẽ phức tạp dần nếu không ai chủ động quản lý. Với agent, điều đó càng đúng. Trong năm tháng thí nghiệm Codex, OpenAI thấy agent sao chép pattern đang có trong repo, kể cả pattern dở hoặc không nhất quán. Giống phòng làm việc chung. Một người để quên cốc cà phê, người sau thấy đã bừa nên để thêm một cốc. Một tuần sau, cả bàn ngập cốc.

## s05-thu-nam-de-lan-sau
> [Manim · Cảnh 5] Thẻ "Thứ Năm", bong bóng vàng "hết giờ, để lần sau dọn", rồi bị gạch đỏ thành "không bao giờ". Bên phải bảng nhỏ "Dự án giả định, tuần 12, không dọn": "Build 68%" (đỏ), "Test 61%" (đỏ), "Mở phiên mới: hơn 60 phút" (đỏ). Dòng nguồn nhỏ: "ví dụ giả định, L12".
Thứ Năm, phiên hết giờ khi test còn đỏ. Câu quen thuộc: để lần sau dọn. Nhưng lần sau là một phiên khác, với mục tiêu khác, và nó sẽ lại lờ đi như hôm thứ Ba. Bài giảng phác một dự án giả định mười hai tuần. Không dọn, đến tuần mười hai build chỉ còn pass sáu mươi tám phần trăm, test sáu mươi mốt phần trăm, mở một phiên mới mất hơn một giờ. Dọn sau nghĩa là không bao giờ dọn.

## s06-thu-sau-don-tay
> [Manim · Cảnh 6] Thẻ "Thứ Sáu" tô đỏ cả ô, nhãn "dọn rác AI bằng tay, khoảng 20% tuần". Thanh tuần năm ô, một ô đỏ chiếm một phần năm. Sau đó mũi tên "lượng việc agent" dốc lên, đường "sức dọn tay" nằm ngang, khoảng hở giữa hai đường tô cam. Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L12)".
Thứ Sáu. Đội OpenAI từng làm đúng điều trực giác mách bảo: dành nguyên ngày thứ Sáu, khoảng hai mươi phần trăm sức làm việc của tuần, để dọn tay thứ rác do AI để lại. Đó là đáp án cho nửa đầu câu hỏi lúc mở đầu. Nhưng khi lượng việc agent làm ra tăng lên, chi phí dọn tay vượt quá lợi ích thu về. Một ngày dọn mỗi tuần không còn theo kịp. Họ cần đưa việc dọn vào chính hệ thống.

## s07-don-vao-he-thong
> [Manim · Cảnh 7] Ô "Thứ Sáu" đổi từ đỏ sang tím, nhãn "Dọn có hệ thống". Ba khối tím xếp dọc, đánh số: 1 "Quy tắc vàng trong repo, máy kiểm được", 2 "Task nền quét sai lệch, mở PR có mục tiêu" (nhãn nhỏ "đa số merge trong 1 phút"), 3 "Nhận xét review, lỗi người dùng → tài liệu hoặc code kiểm tra". Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L12)".
Nửa sau của đáp án. Một, ghi các quy tắc vàng vào repo, đủ cụ thể và cơ học để máy kiểm tra tự động. Hai, một đội task Codex chạy nền định kỳ, quét chỗ lệch chuẩn, cập nhật điểm chất lượng, mở PR tái cấu trúc có mục tiêu. Phần lớn PR ấy được duyệt và tự merge trong vòng một phút. Ba, nhận xét review hay lỗi người dùng gặp, hễ lặp lại là biến thành tài liệu, hoặc nâng hẳn thành code kiểm tra.

## s08-thu-hai-luat-moi
> [Manim · Cảnh 8] Thẻ "Thứ Hai tuần sau" (xanh lá viền). Bảng "Trạng thái repo" bên phải giờ là nhóm viền đứt nét "Trạng thái sạch", năm dòng tick xanh lá lần lượt: "Build pass", "Test pass, cả test cũ, trong CI", "Tiến độ đã ghi" (`icon_doc` vàng), "Không còn tệp tạm", "Khởi động chạy được". Cuối cảnh hai nhãn "commit" (xanh lá) và "rollback" (cam), giữa là nhãn gạch đỏ "dở dang".
Thứ Hai tuần sau, repo có luật mới: phiên chỉ xong khi tác vụ qua xác minh và trạng thái sạch. Sạch là năm điều. Build pass. Mọi test pass, kể cả test có từ trước, được xác nhận trong CI chứ không chỉ trên máy mình. Tiến độ ghi vào tệp máy đọc được, có quản lý phiên bản. Không còn log debug, code bị comment hay ghi chú TODO. Đường khởi động chuẩn vẫn chạy. Như giao dịch cơ sở dữ liệu: commit trọn vẹn hoặc rollback.

## s09-cuoi-phien-idempotent
> [Manim · Cảnh 9] Thẻ "cuối mỗi phiên" (cyan) trong cột lịch. Bên phải terminal title "cleanup.sh": `$ rm -f /tmp/debug-*.log`, `$ git checkout -- .env.local`, `$ npm run test`. Nút "chạy lại" xoay hai vòng, bảng trạng thái vẫn giữ năm tick xanh lá. Nhãn cyan "idempotent".
Cuối mỗi phiên là nhịp dọn tức thì: xoá tệp tạm, cập nhật feature list, chắc chắn build và test pass. Bước dọn phải idempotent, tức chạy một lần hay mười lần thì kết quả vẫn như nhau. Ví dụ trong bài: xoá log tạm bằng lệnh rm với cờ f, để không báo lỗi khi tệp đã mất. Khôi phục tệp cấu hình cục bộ về bản đã biết bằng git checkout. Rồi chạy test. Phiên lỗi phải chạy lại thì bước dọn vẫn an toàn.

## s10-cuoi-tuan-cuoi-thang
> [Manim · Cảnh 10] Ô "Thứ Sáu" tím giờ ghi "dọn định kỳ hằng tuần": ba dòng "quét cấu trúc", "tài liệu lỗi thời", "chạy lại benchmark". Bên phải `icon_doc` "Tài liệu chất lượng": "Xác thực: A" (xanh lá), "Thanh toán: C" (đỏ, nhãn "test chập chờn, vi phạm ranh giới"). Cuối cảnh thẻ "cuối tháng": một khối tím "thành phần harness" mờ đi, nhãn "tắt thử, chạy benchmark".
Còn ngày thứ Sáu giờ là nhịp dọn định kỳ hằng tuần: quét toàn repo tìm vấn đề cấu trúc tích tụ, tài liệu lỗi thời, chạy lại một bộ benchmark cố định để bắt trôi dạt. Kèm theo là tài liệu chất lượng chấm điểm từng module. Trong mẫu của bài, module xác thực đạt A, module thanh toán chỉ C vì test chập chờn và vi phạm ranh giới kiến trúc. Mỗi tháng, tạm tắt một thành phần harness rồi chạy benchmark. Không tụt thì gỡ hẳn.

## s11-nhin-lai-tuan-muoi-hai
> [Manim · Cảnh 11] Cột lịch trái cuộn nhanh tới thẻ "Tuần 12". Bảng hai cột bên phải: "không dọn: 68%, 61%, hơn 60 phút" (đỏ) và "có dọn: 97%, 95%, 9 phút" (xanh lá). Đường cơ sở xanh lá kéo ngang qua mọi thẻ phiên. Dòng nguồn nhỏ: "ví dụ giả định, L12".
Nhìn lại cả quý, vẫn trong ví dụ giả định ấy. Cùng dự án, có kiểm tra sạch cuối mỗi phiên cộng một vòng dọn hằng tuần, đến tuần mười hai build vẫn pass chín mươi bảy phần trăm, test chín mươi lăm, mở phiên mới chín phút thay vì hơn một giờ. Thứ harness giữ được là điểm xuất phát: phiên nào cũng bắt đầu từ cùng một đường cơ sở. Đánh đổi là vài phút cuối mỗi phiên, đổi lấy một repo mà phiên sau tin được.

## s12-thu-thach-nam-phien
> [Manim · Cảnh 12] Đồng hồ "15 phút" (vàng) góc phải. Terminal title "CLAUDE.md": `## Danh sách kiểm tra thoát phiên`, `- [ ] Build pass (npm run build)`, `- [ ] Tất cả test pass (npm test)`, `- [ ] Feature list đã cập nhật`, `- [ ] Không còn console.log, debugger, TODO`, `- [ ] npm run dev vẫn chạy`. Cột lịch trái hiện năm thẻ phiên trống, mỗi thẻ một ô đếm vi phạm. Cuối cảnh thẻ nhỏ: "Capability seam: đổi provider, tool giữ nguyên".
Thử thách mười lăm phút cho repo của bạn. Mở tệp hướng dẫn agent, như CLAUDE chấm md hoặc AGENTS chấm md, thêm mục kiểm tra thoát phiên với năm dòng trên màn hình, thay bằng lệnh của dự án bạn. Ghi rõ phiên chỉ xong khi cả năm dòng đạt. Rồi đếm qua năm phiên tới xem dòng nào bị vi phạm nhiều nhất. Còn muốn đổi nhà cung cấp mô hình mà tool giữ nguyên, tập về capability seam trong DeepSeek Harness sẽ chỉ cách.
