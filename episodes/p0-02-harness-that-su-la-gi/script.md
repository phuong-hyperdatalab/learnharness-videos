# P0-02 · Harness thật sự là gì? Mọi thứ ngoài trọng số mô hình

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p0-02-harness-that-su-la-gi/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 7 phút (khoảng 990 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Câu chuyện bốn giai đoạn của một nhóm là giai thoại khóa học kể lại, không kèm nghiên cứu công bố, nên lời đọc nói rõ là câu chuyện tham khảo.

Nguồn: L02 (lhe@fe2c4eb) — docs/vi/lectures/lecture-02-what-a-harness-actually-is/index.md và code/harness-components.md.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ npm install` (dòng đỏ: "lockfile: yarn.lock"), `# test: không tìm thấy lệnh`, cuối cùng dòng cyan `Xong rồi!`. Bên phải `icon_agent` (cyan) với bong bóng "Xong!", bên dưới dấu X đỏ trên chữ "đã kiểm chứng".
Bạn giao cho agent một tính năng nhỏ trong dự án React. Nó cài thư viện bằng npm, trong khi cả nhóm dùng yarn. Nó đặt tên component sai quy ước. Rồi nó báo xong, dù chưa chạy được một bài test nào. Phản xạ đầu tiên thường là đổi sang mô hình mạnh hơn. Nhưng vấn đề có thể không nằm ở mô hình. Hãy xem từng bước.

## s02-not-a-prompt
> [Manim · Cảnh 2] `icon_doc` nhãn "prompt.md" ở giữa, nhãn hỏi "Harness?". Dấu X đỏ đè lên. Sau đó một vòng tròn lớn "Mô hình" (cyan, khối đặc) ở tâm, quanh nó một nhóm viền đứt nét nhãn "Harness = mọi thứ còn lại" (tím).
Chữ harness đang xuất hiện ở khắp nơi, nhưng nhiều người dùng nó để chỉ một file prompt. Một file prompt chưa phải là harness. Khóa Learn Harness Engineering đưa ra một định nghĩa gọn: harness là toàn bộ phần kỹ thuật nằm ngoài trọng số của mô hình. File hướng dẫn, công cụ, môi trường chạy, các bước kiểm tra, tất cả đều là harness. Và phần bao quanh đó quyết định mô hình phát huy được bao nhiêu năng lực.

## s03-new-engineer
> [Manim · Cảnh 3] Bên trái: icon người (vàng) đứng trước một dự án mờ, các thẻ "README", "hướng dẫn chạy test", "cấu hình CI" bị gạch đỏ. Bên phải: `icon_agent` (cyan) trong khung chỉ có hai ô sáng "file được đưa" và "lệnh được phép"; phần còn lại tối.
Hãy hình dung bạn là kỹ sư mới, được thả vào một dự án không có tài liệu. Không có README, không ai chỉ cách chạy test. Bạn vẫn viết được code, nhưng phần lớn thời gian sẽ dành cho việc đoán xem dự án này vận hành thế nào. Agent còn khổ hơn bạn. Bạn có thể hỏi đồng nghiệp, còn agent chỉ thấy những file bạn đặt trước mặt nó và chỉ chạy được những lệnh nó có quyền. Thứ gì không có trong repo thì với agent coi như không tồn tại.

## s04-two-companies
> [Manim · Cảnh 4] Hai cột thẻ tint. Cột trái nhãn "OpenAI": "repo là spec", "thiết kế môi trường", "diễn đạt ý định", "vòng phản hồi". Cột phải nhãn "Anthropic": "trạng thái liên tục", "đường phục hồi", "theo dõi tiến độ", "Agent SDK = harness đa năng". Hai cột hội tụ bằng mũi tên trắng vào một thẻ cyan "Ngoài mô hình quyết định năng lực thực tế". Dòng nguồn nhỏ: "L02, Learn Harness Engineering".
Hai công ty làm mô hình hàng đầu cũng đi tới cùng kết luận, dù nhấn vào những chỗ khác nhau. Theo bài giảng, OpenAI coi repo chính là bản đặc tả: mọi ngữ cảnh agent cần phải nằm trong kho mã, qua file hướng dẫn có cấu trúc và lệnh kiểm chứng rõ ràng. Họ tóm việc của kỹ sư thành ba phần: thiết kế môi trường, diễn đạt ý định và xây vòng phản hồi. Anthropic thì nhấn vào tính liên tục của trạng thái, đường phục hồi khi hỏng, và theo dõi tiến độ có cấu trúc. Họ còn gọi thẳng Claude Agent SDK là một harness đa năng cho agent.

## s05-real-tools
> [Manim · Cảnh 5] Bốn thẻ xếp ngang: "Claude Code" (`icon_doc` CLAUDE.md, shell, test), "Cursor" (`icon_doc` .cursorrules, terminal; chấm đỏ "mất ngữ cảnh khi mở lại"), "Codex" (git worktree, logs/metrics/traces), "AutoGPT" (vòng lặp đỏ quay mãi). Mỗi thẻ hiện đúng lúc lời đọc nhắc tới.
Claude Code đọc file CLAUDE chấm md trong repo, chạy được lệnh shell và chạy test. Nhưng nếu bạn không cho nó biết cách chạy test, nó không có cách nào tự kiểm tra. Cursor lấy hướng dẫn từ file cursor rules, nhưng phần trạng thái khá yếu: đóng IDE mở lại là ngữ cảnh cũ biến mất. Codex tách mỗi tác vụ vào một git worktree riêng, kèm log, metric và trace, nên mỗi thay đổi được kiểm chứng trong môi trường độc lập. Còn AutoGPT là bài học cảnh báo. Ngữ cảnh phình mãi, không có phản hồi chính xác, agent cứ quay vòng. Nhiều người bảo AutoGPT không chạy được, nhưng theo bài giảng, thứ không chạy được là harness của nó.

## s06-five-subsystems
> [Manim · Cảnh 6] Sơ đồ dựng dần theo luồng trái sang phải: "Hướng dẫn" (`icon_doc` AGENTS.md / CLAUDE.md) → `icon_agent` "Agent" (cyan); "Trạng thái" (vàng, PROGRESS.md / commits) → Agent; Agent → "Công cụ" (tím, shell / files / tests) → "Môi trường" (tím, deps / services / versions) → "Phản hồi" (xanh lá, test / lint / build) → quay lại Agent. Chấm cyan chạy hết vòng.
Bài giảng chia harness thành năm hệ thống con. Một là hướng dẫn: file AGENTS chấm md hoặc CLAUDE chấm md, nói dự án làm gì, dùng công nghệ phiên bản nào, lệnh chạy lần đầu, những ràng buộc không được vi phạm. Hai là công cụ: đủ quyền để làm việc, như chạy shell để cài gói, nhưng theo nguyên tắc quyền tối thiểu. Ba là môi trường: khóa phiên bản thư viện, ghi rõ phiên bản runtime, dùng Docker hoặc devcontainer để dựng lại được. Bốn là trạng thái: một file tiến độ ghi việc đã xong, đang làm và đang bị chặn, cập nhật trước khi hết phiên, đọc lại khi phiên mới bắt đầu. Năm là phản hồi: các lệnh kiểm chứng như test, kiểm tra kiểu, lint và build. Thiếu một trong năm phần, agent sẽ làm việc rất gượng gạo.

## s07-team-story
> [Manim · Cảnh 7] Biểu đồ cột bốn giai đoạn, trục tỷ lệ thành công. GĐ1 "README sơ sài" 20% (đỏ); GĐ2 "+ AGENTS.md" 60%; GĐ3 "+ lệnh kiểm chứng" 80%; GĐ4 "+ file tiến độ" 80–100% (xanh lá). Trên cùng nhãn cố định "GPT-4o · không đổi". Terminal nhỏ ở GĐ3: `yarn test && yarn lint && yarn build`. Dòng nguồn nhỏ: "Câu chuyện tham khảo trong L02".
Khóa học kể lại câu chuyện của một nhóm làm ứng dụng React viết bằng TypeScript, khoảng hai mươi nghìn dòng code, dùng GPT bốn o. Bài giảng không kèm nghiên cứu công bố, nên hãy coi đây là câu chuyện tham khảo. Lúc đầu chỉ có README sơ sài, năm lần chạy thì một lần thành công, tức hai mươi phần trăm, với đúng những lỗi ở đầu video. Thêm file AGENTS chấm md ghi rõ công nghệ và quy ước, tỷ lệ lên sáu mươi phần trăm. Ghi thêm lệnh kiểm chứng gồm yarn test, yarn lint và yarn build, lên tám mươi phần trăm. Cuối cùng thêm file tiến độ, kết quả ổn định từ tám mươi tới gần trọn vẹn. Mô hình không đổi. Thứ thay đổi là harness.

## s08-ablation
> [Manim · Cảnh 8] Năm khối của sơ đồ cảnh 6 xếp hàng. Lần lượt từng khối mờ đi (gỡ ra), bên cạnh một thanh "hiệu suất" tụt xuống mức khác nhau. Thẻ cam bên phải: "Mức giảm lớn nhất = giá trị biên lớn nhất". Thẻ đỏ nhỏ hơn: "Chưa phải điểm nghẽn: cần nhật ký lỗi".
Làm sao biết phần nào đáng đầu tư nhất? Bài giảng gợi ý một thí nghiệm gỡ bỏ có kiểm soát. Giữ nguyên mô hình, mỗi lần gỡ đúng một hệ thống con, rồi xem gỡ phần nào làm kết quả tụt mạnh nhất. Phần đó đang đóng góp nhiều nhất cho tác vụ hiện tại. Nhưng cần cẩn thận: thí nghiệm này không tự chỉ ra điểm nghẽn. Muốn tìm điểm nghẽn, bạn phải đọc nhật ký lỗi và tìm nguyên nhân: tác vụ mơ hồ, thiếu ngữ cảnh, hay thiếu kiểm chứng. Và harness cũng mục dần như code, nên phải rà lại định kỳ như trả nợ kỹ thuật.

## s09-do-it-now
> [Manim · Cảnh 9] Terminal title "AGENTS.md": dòng `## Lệnh xác minh`, `- Test: <lệnh test của bạn>`, `- Lint: <lệnh lint>`, `- Build: <lệnh build>`, `- Đầy đủ: <một lệnh chạy tất cả>`. Bên phải bảng chấm điểm 1–5 cho năm hệ thống con, ô thấp nhất sáng cyan, nhãn "30 phút". Cuối cảnh thẻ video kế: "Cài DeepSeek Harness (dsh) trên Windows và macOS".
Trong năm phần, phản hồi thường là phần rẻ nhất mà lợi nhiều nhất. Vì vậy, việc bạn làm được ngay hôm nay là mở file AGENTS chấm md hoặc CLAUDE chấm md trong repo của mình, thêm một mục tên là lệnh xác minh, ghi đúng lệnh chạy test, lint, build, và nếu được thì một lệnh chạy tất cả. Sau đó tự chấm năm hệ thống con theo thang một đến năm, chọn phần thấp điểm nhất và dành ba mươi phút cải thiện nó. Video tiếp theo chuyển sang thực hành: cài DeepSeek Harness, gọi tắt là dsh, trên Windows và macOS, để bạn có một harness thật để thử ngay những ý vừa học.
