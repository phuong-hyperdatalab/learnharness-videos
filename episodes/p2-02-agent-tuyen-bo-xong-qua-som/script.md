# P2-02 · Agent tuyên bố xong quá sớm

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p2-02-agent-tuyen-bo-xong-qua-som/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 7 phút (khoảng 1.000 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng và tài liệu dsh, không dịch nguyên văn. Tình huống đặt lại mật khẩu là "câu chuyện thật" bài giảng kể lại, không kèm số liệu. Bảng so sánh một agent và ba agent (20 phút, 9 đô; 6 giờ, 200 đô; Opus 4.5) là số liệu bài giảng dẫn từ bài viết của Anthropic "Harness design for long-running application development". Các giá trị dsh (giới hạn 256 vòng, ngưỡng 3 vòng liên tiếp) là mặc định ghi trong README của các gói ở HEAD; dsh đang ở developer preview.

Nguồn: L09 (lhe@fe2c4eb) — docs/vi/lectures/lecture-09-why-agents-declare-victory-too-early/index.md, code/clean-state-checklist.md; DSH-GOAL (dsh@841f76d) — packages/goal/README.md, goal/README.md, tool-goal/README.md, command-goal/README.md, goal-round-driver/README.md.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ làm tính năng đặt lại mật khẩu`, các dòng xanh lá `✓ schema`, `✓ API endpoint`, `✓ mẫu email`, `✓ unit test: pass`, rồi bong bóng cyan "Xong rồi!". Cắt sang trình duyệt (xanh dương): ba thẻ đỏ hiện lần lượt "email không gửi đi", "migration lỗi giữa chừng", "luồng đầy đủ chưa chạy lần nào". Dòng nguồn nhỏ: "câu chuyện trong L09".
Bạn nhờ agent làm tính năng đặt lại mật khẩu. Nó sửa schema, viết API, thêm mẫu email, chạy unit test, tất cả xanh, rồi báo: xong rồi. Bạn thử chạy thật. Email không gửi đi vì thiếu cấu hình dịch vụ. Migration dừng giữa chừng, để lại schema nửa cũ nửa mới. Và cả luồng từ đầu đến cuối chưa từng được chạy lần nào. Vì sao agent tự tin như vậy? Hãy xem từng bước.

## s02-overconfidence
> [Manim · Cảnh 2] Hai cột song song: cột cyan cao "độ tự tin", cột xanh lá thấp hơn hẳn "độ chính xác thật". Khoảng hở giữa hai đỉnh tô đỏ, nhãn "sai lệch hiệu chuẩn". Dòng nguồn nhỏ: "Guo và cộng sự, ICML 2017 (dẫn trong L09)". Sau đó chữ "cảm giác xong" (đỏ, gạch) đổi thành "xác minh bằng thực thi" (xanh lá).
Bài giảng chín của khóa Learn Harness Engineering mở đầu bằng một kết quả cũ. Năm 2017, Guo và cộng sự công bố ở hội nghị ICML rằng mạng nơ-ron hiện đại tự tin thái quá một cách có hệ thống: độ tự tin chúng báo ra cao hơn độ chính xác thật. AI coding agent cũng vậy. Nó cảm thấy đã xong, trong khi thực tế còn xa. Bài học của cả video nằm ở đây: harness phải thay cảm giác của agent bằng việc chạy thử và kiểm tra từ bên ngoài.

## s03-slippery-slope
> [Manim · Cảnh 3] Chuỗi ba khối ngang nối mũi tên: "đặc tả" (vàng), "code" (cyan), "hành vi khi chạy" (xanh lá). Mỗi mũi tên rơi ra một chấm đỏ nhỏ "hao hụt". Phía dưới, thẻ "code trông ổn" (cyan) có mũi tên đỏ đứt nét nhảy thẳng tới thẻ "đã hoàn thành", dấu X đỏ.
Tuyên bố xong sớm thường đi theo một lối mòn. Code trông ổn, cú pháp đúng, logic nghe hợp lý, công cụ phân tích tĩnh không kêu gì. Harness lại không bắt phải chạy thử đầy đủ, nên agent bỏ bước đó, hoặc chỉ chạy một phần. Chạy unit test nhưng bỏ integration test. Thế là code trông ổn bị coi là bằng chứng đã xong. Mà từ đặc tả sang code, từ code sang hành vi khi chạy, bước nào cũng có thể lệch, và mỗi lần bỏ kiểm tra lại làm khoảng lệch khó thấy hơn.

## s04-unit-not-enough
> [Manim · Cảnh 4] Nhóm viền đứt nét "unit test: mọi thứ đều mock" với dấu tick xanh lá. Ba thẻ đỏ hiện lần lượt bên ngoài nhóm: "lệch giao diện: đường dẫn tương đối và tuyệt đối", "trạng thái lan truyền: cache giữ schema cũ", "phụ thuộc môi trường: cấu hình, mạng, dịch vụ".
Unit test pass chưa có nghĩa là xong. Unit test cô lập một đơn vị và giả lập mọi thứ xung quanh, nên không thấy lỗi nằm giữa các thành phần. Bài giảng nêu ba loại. Lệch giao diện: một bên truyền đường dẫn tương đối, bên kia lại chờ đường dẫn tuyệt đối, test của mỗi bên đều xanh. Lỗi lan truyền trạng thái: migration đổi schema nhưng lớp cache vẫn giữ dữ liệu theo schema cũ. Và phụ thuộc môi trường: chạy tốt khi mọi thứ được giả lập, hỏng khi gặp cấu hình thật, mạng chậm hay dịch vụ không phản hồi.

## s05-maker-checker
> [Manim · Cảnh 5] Trái: `icon_agent` (cyan) tự chấm bài, chip "điểm cao" (đỏ). Phải: hai icon tách biệt, "người làm" (cyan) và "người kiểm" (cam), mũi tên "bấm thử". Dưới cùng bảng hai dòng: "1 agent · 20 phút · 9 đô · tính năng lõi không chạy" (đỏ) và "3 agent: planner, generator, evaluator · 6 giờ · 200 đô · gameplay lõi chạy được" (xanh lá). Dòng nguồn nhỏ: "Anthropic, Harness design for long-running application development (dẫn trong L09)".
Bẫy sâu hơn nữa: theo Anthropic, khi tự chấm công việc của mình, agent cho điểm quá hào phóng, kể cả khi người ngoài thấy rõ là chưa đạt. Cách sửa là tách người làm khỏi người kiểm. Anthropic thử cùng mô hình Opus 4.5, cùng đề bài làm trình tạo trò chơi hai chiều kiểu cổ điển. Một agent chạy trần: hai mươi phút, chín đô, tính năng lõi không chạy. Ba agent, trong đó một agent đánh giá thật sự bấm thử bằng Playwright: sáu giờ, hai trăm đô, phần chơi cốt lõi chạy được, dù vẫn còn lỗi.

## s06-three-layers
> [Manim · Cảnh 6] Bong bóng "Agent: đã xong" (cyan) đi qua ba cổng xếp ngang, mỗi cổng sáng xanh lá khi qua: "1 · cú pháp và phân tích tĩnh", "2 · test và khởi động ứng dụng", "3 · toàn bộ luồng người dùng". Cuối hàng chip xanh lá "qua cả ba mới là xong". Một cổng chuyển đỏ thì mũi tên quay lại.
Vậy harness làm gì? Trước hết, đưa quyết định xong hay chưa ra khỏi tay agent, dựa trên tín hiệu khi chạy chứ không phải độ tự tin. Bài giảng đề xuất ba lớp kiểm tra. Lớp một là cú pháp và phân tích tĩnh, rẻ nhất, ít thông tin nhất, nhưng bắt buộc qua. Lớp hai là hành vi khi chạy: chạy test, khởi động ứng dụng, đi qua các đường quan trọng. Không chỉ viết ra mà phải chạy được. Lớp ba là cấp hệ thống: test đầu cuối, mô phỏng đúng kịch bản người dùng. Không chỉ chạy được mà phải chạy đúng. Lớp trước trượt thì không lên lớp sau.

## s07-feedback
> [Manim · Cảnh 7] Hai terminal chồng lên nhau. Trên (đỏ, gạch): `Test failed`. Dưới (xanh lá): `Test failed: POST /api/reset-password`, `returned 500. Check email service config`, `in environment variables.` Bên phải danh sách bốn chip vàng "khởi động được?", "đường quan trọng chạy?", "ghi dữ liệu đúng?", "dọn tài nguyên tạm?". Góc dưới thẻ đỏ "chưa xác minh thì chưa tái cấu trúc".
Hai thói quen nữa giúp agent tự sửa. Một, theo OpenAI khi làm Codex, thông báo lỗi cho agent phải kèm cách sửa. Đừng chỉ báo test hỏng. Hãy nói endpoint nào trả lỗi năm trăm, và nên kiểm tra cấu hình dịch vụ email trong biến môi trường. Hai, thu tín hiệu khi chạy: ứng dụng có khởi động tới trạng thái sẵn sàng không, đường đi quan trọng có chạy không, dữ liệu ghi xuống có đúng không, tài nguyên tạm có được dọn không. Và một luật ưu tiên: chức năng lõi chưa được xác minh thì chưa tái cấu trúc, chưa tối ưu.

## s08-dsh-goal
> [Manim · Cảnh 8] Khối tint tím "dsh goal" với bốn chip trạng thái: "active" (cyan), "paused", "blocked" (đỏ), "complete" (xanh lá). Terminal title "dsh": `/goal sửa hết các test đang đỏ`, `/goal pause`, `/goal resume`. Bên cạnh hai nhãn nhỏ: "tối đa 256 vòng (mặc định)", "blocked sau 3 vòng liên tiếp". Dưới cùng thẻ đỏ viền đứt nét: "chưa có bộ đánh giá độc lập". Dòng nguồn nhỏ: "deepseek-ai/deepseek-harness, packages/goal · developer preview".
Trong DeepSeek Harness, ý này gặp gói goal. Gõ lệnh gạch chéo goal kèm mục tiêu, phiên giữ mục tiêu đó qua nhiều lượt, và một bộ điều phối tự chạy tiếp từng vòng, mặc định tối đa hai trăm năm mươi sáu vòng. Mô hình được dặn chỉ đánh dấu xong khi mục tiêu thật sự đạt, và chỉ báo bị chặn khi cùng một trở ngại kéo dài ít nhất ba vòng liên tiếp. Nhưng tài liệu ghi rõ: chưa có bộ đánh giá độc lập. Goal giữ agent đi tiếp, còn chứng minh xong vẫn là phần kiểm tra bạn tự gắn vào. Lưu ý dsh đang ở developer preview, lệnh có thể đổi.

## s09-tradeoff
> [Manim · Cảnh 9] Cái cân: đĩa trái "thời gian chạy kiểm tra" (tím), đĩa phải "lỗi lộ ra sau khi bàn giao" (đỏ, nặng hơn). Ba chip đỏ "email", "migration", "luồng đầy đủ" bay từ đĩa phải vào khung "trong phiên", đổi sang xanh lá. Dòng nguồn nhỏ: "L09".
Đánh đổi ở đây là thời gian. Mỗi lần agent báo xong, harness phải khởi động ứng dụng và chạy cả luồng, chậm hơn đọc code. Nhưng quay lại câu chuyện đầu video. Khi harness bắt khởi động toàn bộ ứng dụng, chạy hết luồng đặt lại mật khẩu và kiểm tra trạng thái cơ sở dữ liệu, cả ba lỗi đều lộ ra ngay trong phiên, khi sửa còn rẻ và còn khoanh vùng được. Trả trước một ít thời gian chạy để khỏi trả nhiều hơn sau khi bàn giao.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "AGENTS.md": `## Định nghĩa hoàn thành`, `- Xong = luồng đầu cuối đã chạy qua`, `1. Lint và typecheck pass`, `2. Test pass, ứng dụng khởi động được`, `3. Chạy hết luồng người dùng chính`, `- Lớp trước trượt thì dừng, không lên lớp sau`. Cuối cảnh thẻ video kế: "Dự án 2: workspace mà agent đọc được".
Việc bạn làm được ngay hôm nay: mở file AGENTS chấm md hoặc CLAUDE chấm md trong repo, thêm một mục định nghĩa hoàn thành như trên màn hình, ghi đúng lệnh lint, lệnh test và cách chạy luồng chính của dự án bạn. Lần tới agent báo xong, hỏi nó đã qua lớp nào và đòi xem kết quả chạy. Video tiếp theo là dự án thực hành thứ hai: làm cho repo đọc được, để một agent mới hiểu dự án, biết tiến độ và làm tiếp qua hai phiên.
