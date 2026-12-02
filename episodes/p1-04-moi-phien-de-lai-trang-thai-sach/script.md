# P1-04 · Mỗi phiên phải để lại trạng thái sạch

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-04-moi-phien-de-lai-trang-thai-sach/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6,5 phút (khoảng 990 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Tình huống mở đầu (20 tệp, 30 phút dò lại) là kịch bản bài giảng dựng để minh họa. Bảng 12 tuần (68%, 61%, hơn 60 phút, 97%, 95%, 9 phút, 103 và 11 artifact cũ) được bài giảng ghi là dự án giả định ("hypothetical" ở bản tiếng Anh), nên lời đọc nói rõ là ví dụ giả định. Con số 20% ngày thứ Sáu, năm tháng thí nghiệm Codex là của OpenAI, bài giảng dẫn link gốc.

Nguồn: L12 (lhe@fe2c4eb) — docs/vi/lectures/lecture-12-why-every-session-must-leave-a-clean-state/index.md và code/cleanup-loop.md.

## s01-hook
> [Manim · Cảnh 1] Bên trái `icon_agent` (cyan) với đồng hồ "cả buổi chiều" và chip "20 tệp đã sửa", rồi chip "phiên kết thúc". Bên phải `icon_agent` mới bước vào, lần lượt hiện các dấu đỏ: "build hỏng", "test đỏ", "tệp debug rải rác", "feature list cũ" (vàng gạch đỏ). Đồng hồ đỏ "30 phút: phiên trước đã làm gì?". Dòng nguồn nhỏ: "ví dụ minh họa, L12".
Agent của bạn làm cả buổi chiều, sửa hai mươi tệp, commit, rồi phiên kết thúc. Bạn mở phiên mới. Build hỏng. Test đỏ. Tệp debug nằm rải rác. Feature list chưa cập nhật. Agent mới mất nửa giờ đầu chỉ để đoán phiên trước thật ra đã làm gì. Đây là tình huống minh họa trong bài giảng, nhưng có lẽ bạn đã gặp. Hãy xem từng bước.

## s02-entropy
> [Manim · Cảnh 2] Một mặt bàn (khối tint trắng) nhãn "repo". Cốc cà phê nhỏ xuất hiện một cái, rồi hai, rồi phủ kín mặt bàn. Bên cạnh `icon_agent` (cyan) với mũi tên "sao chép pattern" trỏ vào các cốc. Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L12)".
Bài giảng mười hai của khóa Learn Harness Engineering bắt đầu từ một sự thật khó chịu: lộn xộn là trạng thái mặc định. Hệ thống thay đổi liên tục sẽ phức tạp dần nếu không ai chủ động quản lý. Trong năm tháng thí nghiệm với Codex, OpenAI thấy agent bắt chước những pattern đang có trong repo, kể cả pattern dở hoặc không nhất quán. Giống như phòng làm việc chung. Một người để quên cốc cà phê. Người sau thấy đã bừa rồi, để thêm một cốc. Một tuần sau cả bàn ngập cốc.

## s03-openai-friday
> [Manim · Cảnh 3] Lịch tuần năm ô, ô "Thứ Sáu" tô đỏ nhãn "dọn rác AI, khoảng 20%". Mũi tên sang nhóm "Dọn có hệ thống" (tím) với ba chip đánh số: 1 "quy tắc vàng trong repo", 2 "task nền quét sai lệch, mở PR", 3 "biến nhận xét review thành tài liệu hoặc công cụ". Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L12)".
Ban đầu đội OpenAI dành nguyên ngày thứ Sáu, khoảng hai mươi phần trăm sức làm việc của tuần, để dọn tay thứ rác do AI để lại. Khi lượng việc tăng, dọn tay không còn đáng công. Họ chuyển sang cách có hệ thống. Một, ghi các quy tắc vàng vào repo, đủ cụ thể để máy kiểm tra được. Hai, cho các task nền chạy định kỳ, quét chỗ lệch chuẩn và mở PR tái cấu trúc nhỏ. Ba, nhận xét nào lặp lại khi review thì biến thành tài liệu, hoặc nâng hẳn thành code kiểm tra.

## s04-five-conditions
> [Manim · Cảnh 4] Nhóm "Trạng thái sạch" (viền đứt nét). Năm ô hiện lần lượt, mỗi ô tick xanh lá: "Build pass", "Test pass (cả test cũ, trong CI)", "Tiến độ đã ghi" (`icon_doc` vàng), "Không còn artifact tạm", "Đường khởi động chạy được". Cuối cảnh nhãn đỏ: "thiếu 1 = chưa xong".
Vậy thế nào là sạch? Bài giảng đặt năm điều kiện. Một, build pass. Hai, mọi test pass, kể cả test có từ trước phiên, và phải được xác nhận trong CI, không phải chỉ chạy được trên máy tôi. Ba, tiến độ được ghi vào tệp máy đọc được và có quản lý phiên bản: việc nào xong, việc nào đang dở, việc nào chưa bắt đầu. Bốn, dọn hết thứ tạm như log debug, code bị comment, ghi chú TODO. Năm, đường khởi động chuẩn vẫn chạy, để phiên sau bắt tay vào việc mà không cần ai can thiệp. Thiếu một điều là phiên chưa xong.

## s05-transaction
> [Manim · Cảnh 5] Sơ đồ luồng ngang: "Xong phần việc" → hình thoi "Build?" → "Test?" → "Ghi tiến độ" → "Xóa tệp tạm" → "Khởi động được?" → khối xanh lá "Bàn giao sạch". Mỗi hình thoi có nhánh đỏ "không" quay về khối "Sửa trước khi thoát". Góc phải hai chip: "commit" (xanh lá) và "rollback" (cam), giữa là chip gạch đỏ "dở dang".
Hãy coi mỗi phiên như một giao dịch cơ sở dữ liệu. Hoặc commit trọn vẹn và để lại trạng thái sạch, hoặc rollback về trạng thái nhất quán gần nhất. Không có kiểu dở dang ở giữa. Trên hình là luồng thoát phiên: xong việc thì kiểm build, rồi test, rồi ghi tiến độ, dọn tệp tạm, và thử lại đường khởi động. Bước nào hỏng thì quay lại sửa trước khi thoát, không để cho phiên sau.

## s06-later-never
> [Manim · Cảnh 6] Hai vòng tròn mũi tên. Vòng đỏ: "test đỏ, tệp tạm" → "phiên sau dò lại" → "sửa trên repo bừa" → "thêm tệp debug" → quay về. Vòng xanh lá: "test xanh, tiến độ mới" → "mở repo là code tiếp" → quay về. Bên dưới bảng nhỏ hai cột "Tuần 12": "không dọn: build 68%, test 61%, khởi động hơn 60 phút" (đỏ) và "có dọn: 97%, 95%, 9 phút" (xanh lá). Dòng nguồn nhỏ: "ví dụ giả định, L12".
Cái bẫy quen thuộc nhất là câu: phiên này hết thời gian, để lần sau dọn. Nhưng phiên sau không biết bạn để lại gì. Nó có việc riêng, nên sẽ lờ đống lộn xộn đi và xây tiếp lên trên. Đó là vòng phản hồi dương. Bài giảng đưa một ví dụ giả định cho dự án mười hai tuần. Không dọn, đến tuần mười hai build chỉ pass sáu mươi tám phần trăm, test sáu mươi mốt phần trăm, mở phiên mới mất hơn một giờ. Có dọn đều, các con số là chín mươi bảy, chín mươi lăm, và chín phút. Dọn sau nghĩa là không bao giờ dọn.

## s07-two-modes
> [Manim · Cảnh 7] Hai khối tint cạnh nhau. Trái "Dọn tức thì: cuối mỗi phiên" (cyan) với chip "tệp tạm", "feature list", "build + test". Phải "Dọn định kỳ: hằng tuần" (tím) với chip "quét cấu trúc", "tài liệu lỗi thời", "chạy lại benchmark". Bên dưới `icon_doc` "Tài liệu chất lượng" với hai dòng: "Xác thực: A" (xanh lá), "Thanh toán: C" (đỏ).
Bài giảng đề xuất dọn theo hai nhịp. Dọn tức thì ở cuối mỗi phiên: xoá tệp tạm, cập nhật feature list, bảo đảm build và test pass. Dọn định kỳ mỗi tuần: quét toàn repo tìm vấn đề cấu trúc tích tụ, tài liệu lỗi thời, rồi chạy lại một bộ benchmark cố định để bắt trôi dạt. Kèm theo đó là một tài liệu chất lượng, chấm điểm từng module. Trong ví dụ của bài, module xác thực đạt điểm A, module thanh toán chỉ điểm C, có test chập chờn và vi phạm ranh giới kiến trúc. Phiên mới đọc tài liệu này là biết nên sửa chỗ nào trước.

## s08-simplify
> [Manim · Cảnh 8] Chồng khối tím "thành phần harness". Một khối "chia sprint" bị tắt (mờ), mũi tên sang `icon_agent` nhãn "Opus 4.6 tự phân rã việc", khối bị gỡ. Khối "evaluator" (cam) giữ lại, nhãn "vẫn bắt được tính năng thiếu và stub". Dòng nguồn nhỏ: "Anthropic, Harness design for long-running apps (dẫn trong L12)".
Dọn cả harness nữa. Mỗi thành phần harness có mặt vì mô hình chưa tự làm tốt việc đó, và giả định ấy có thể hết đúng khi mô hình mạnh lên. Báo cáo của Anthropic kể rằng harness đầu tiên, xây cho Opus bốn chấm năm, chia việc thành từng sprint. Đến Opus bốn chấm sáu, mô hình tự phân rã việc được, nên phần sprint thành thừa. Nhưng evaluator thì vẫn có ích khi tác vụ chạm giới hạn của mô hình. Lời khuyên là mỗi tháng tạm tắt một thành phần, chạy benchmark. Kết quả không tụt thì gỡ hẳn, tụt thì bật lại hoặc thay bằng thứ nhẹ hơn.

## s09-idempotent
> [Manim · Cảnh 9] Terminal title "cleanup.sh": `$ rm -f /tmp/debug-*.log`, `$ git checkout -- .env.local`, `$ npm run test`. Bên phải nút "chạy lại" xoay hai vòng, kết quả vẫn một tick xanh lá. Nhãn cyan "idempotent".
Thêm một yêu cầu nhỏ. Việc dọn phải idempotent, tức chạy một lần hay mười lần thì kết quả vẫn như nhau. Ví dụ xoá log tạm bằng lệnh rm với cờ f, để không báo lỗi khi tệp đã mất. Khôi phục tệp cấu hình cục bộ về bản đã biết bằng git checkout. Rồi chạy test để chắc rằng dọn không làm hỏng gì. Nhờ vậy, phiên lỗi phải chạy lại thì bước dọn vẫn an toàn. Đánh đổi ở đây là vài phút cuối mỗi phiên, đổi lấy một điểm xuất phát mà phiên sau tin được.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "CLAUDE.md": `## Danh sách kiểm tra thoát phiên`, `- [ ] Build pass (npm run build)`, `- [ ] Tất cả test pass (npm test)`, `- [ ] Feature list đã cập nhật`, `- [ ] Không còn console.log, debugger, TODO`, `- [ ] npm run dev vẫn chạy`. Cuối cảnh thẻ video kế: "Capability seam: đổi provider mà tool không đổi".
Việc bạn làm được ngay hôm nay: thêm vào tệp hướng dẫn agent trong repo, như CLAUDE chấm md hoặc AGENTS chấm md, một mục danh sách kiểm tra thoát phiên với năm dòng như trên màn hình. Thay các lệnh bằng lệnh của dự án bạn, và ghi rõ: phiên chỉ xong khi tác vụ đã được xác minh và cả năm dòng đều đạt. Áp dụng qua năm phiên liên tiếp, đếm xem dòng nào hay bị vi phạm nhất. Video tiếp theo quay lại DeepSeek Harness: capability seam, cách đổi nhà cung cấp mô hình mà các tool không phải đổi theo.
