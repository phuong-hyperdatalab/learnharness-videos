# P3-04 · Mổ xẻ DeepSeek Harness: harness tách khỏi mô hình

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p3-04-mo-xe-dsh-harness-tach-khoi-mo-hinh/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Flow F7 (tour mã nguồn theo một luồng), mở H5 (kết quả trước rồi tua lại: cây plugin đã dựng xong, khối mô hình chỉ là một lá nhỏ), kết E4 (mẫu lệnh `dsh --profile web --dump-config` chép được). Hình chủ đạo: một chấm cyan đi từ trái sang phải qua hàng khối "profile web → Loader → ctx.agentLoop → ctx.systemPrompt → ctx.llm → ctx.tools → ctx.sessions"; mỗi tầng phóng to tên gói hoặc khoá `ctx` của tầng đó. Lời và hình tự soạn, diễn đạt lại bài phân tích DeepSeek Harness của khóa học và tài liệu kiến trúc dsh, không dịch nguyên văn. Tên gói, khoá và lệnh trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Tin nhắn của người dùng trong tour là ví dụ giả định của kênh. Tập này là bức tranh tổng; chi tiết Cordis, capability seam và pipeline sự kiện đã có ở các tập P4-02, P4-03, P4-04.

Nguồn: HD-DSH (lhe@fe2c4eb), DSH-ARCH (dsh@841f76d)

## s01-mo-hinh-chi-la-mot-la
> [Manim] Mở thẳng vào kết quả: một cây plugin tím đã dựng xong chiếm giữa khung, khoảng mười khối nhỏ nối bằng đường vuông góc. Một khối duy nhất màu cyan, nhỏ, ở rìa cây: "llm adapter". Nhãn vàng cạnh nó: "mô hình ở đây". Cuối cảnh, chữ trắng to hiện giữa: "tua lại", cây mờ đi, chấm cyan đặt ở mép trái khung.
Đây là một agent DeepSeek Harness đang chạy, vẽ thành cây. Mô hình nằm đâu? Ở khối nhỏ màu cyan ngoài rìa, một bộ điều hợp cắm vào như mọi khối khác. Phần còn lại đều là harness. Vì sao lại dựng như thế? Tua lại, đi theo một tin nhắn từ lúc khởi động.

## s02-bon-thanh-phan
> [Manim] Header phần: "Điểm xuất phát". Bốn khối hiện lần lượt: cyan đặc "Model", tím "Environment", tím "Tools", vàng "State"; dấu cộng giữa các khối, trước chúng là chữ "Agent =". Rồi ba khối tím co lại thành một nhóm đứt nét nhãn "harness", tách khỏi khối "Model", mũi tên hai chiều có dấu hỏi giữa hai bên. Icon người dùng vàng bên trái, bong bóng: "sửa giúp tôi hàm này" (nhãn nhỏ "ví dụ giả định"). Dòng nguồn: "learn-harness-engineering, harness-designs/deepseek; Developer Preview 08/2026".
DeepSeek Harness, gọi tắt là dsh, ra mắt bản developer preview vào tháng tám năm hai nghìn hai mươi sáu. Nó định nghĩa agent bằng bốn thành phần: mô hình, môi trường, công cụ và trạng thái. Bài phân tích của khóa học đặt câu hỏi: ba phần sau có tách khỏi mô hình để thành một runtime riêng được không? dsh trả lời là có. Ta kiểm chứng bằng một tin nhắn giả định, nhờ agent sửa một hàm.

## s03-cay-dung-luc-khoi-dong
> [Manim] Header phần: "Tầng 1 · Khởi động". Chấm cyan chạy vào khối tím "profile web", phóng to nhãn. Bên dưới xếp dần các thanh tím: "dsh-base", "dsh-web-app", "cordis.patch.yml". Thanh "dsh-base" tách ra tám nhãn nhỏ: "model adapters · tools · persistence · sandbox · approval · settings · credentials · telemetry". Mũi tên đi lên tới icon_doc "cây plugin". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Trước khi tin nhắn tới, dsh phải dựng agent. Với profile web, nó xếp các lớp thành một cây plugin. Lớp nền dsh base chứa bộ điều hợp mô hình, công cụ, lưu trữ, sandbox, chính sách duyệt, cài đặt, thông tin xác thực và telemetry. Lớp web thêm ứng dụng trình duyệt. Trên cùng là các file patch: của profile, rồi của riêng bạn. Lõi bên dưới, Cordis, chỉ lo tải, gỡ plugin và phát sự kiện, không tự sở hữu năng lực nào của agent.

## s04-vong-lap-nhan-tin-nhan
> [Manim] Header phần: "Tầng 2 · Vòng lặp". Chấm cyan đi từ icon người dùng vào khối tím "ctx.agentLoop", nhãn phóng to "core/agent-loop". Khối nhỏ cạnh đó: "nhận tin nhắn". Chấm đi tiếp sang khối tím "ctx.systemPrompt", hai thanh nhỏ ghép vào: "các mục prompt" và "schema của tool". Phía trên, nhãn xám "agent/pre-step: nhận, viết lại, từ chối". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Tin nhắn đến tay vòng lặp agent. Chính vòng lặp này cũng là một plugin, gói core agent loop, chỉ là trình điều khiển mặc định. Vòng lặp nhận tin nhắn, rồi nhờ gói system prompt ghép các mục chỉ dẫn với schema của các tool. Trước mỗi bước, plugin khác có thể nghe sự kiện trước bước để nhận, viết lại hoặc từ chối tin nhắn. Plugin bộ nhớ có thể nghe ở đây, hoặc dùng hàm inject của agent để đưa ngữ cảnh vào request kế tiếp.

## s05-mo-hinh-cam-qua-adapter
> [Manim] Header phần: "Tầng 3 · Mô hình". Chấm cyan đi vào khối tím "ctx.llm". Bên trong, ổ cắm trống nhãn "adapter seam"; khối cyan đặc "adapter DeepSeek" trượt vào ổ, rồi trượt ra, khối cyan đặc "adapter khác" trượt vào thay. Bên trái, trụ xanh lá nhỏ "session log" có mũi tên sang khối "lịch sử gửi mô hình", nhãn "dựng từ log, đóng băng". Dòng dưới, chữ vàng: "thêm nhà cung cấp = đăng ký adapter". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Giờ mới tới mô hình. Lời gọi đi qua dịch vụ llm, nơi khai báo một ổ cắm cho bộ điều hợp. Bộ điều hợp cụ thể được gắn vào ngay trước khi gửi. Lịch sử hội thoại gửi đi không lấy từ bộ nhớ của vòng lặp, mà được dựng lại từ session log rồi đóng băng. Muốn dùng nhà cung cấp mô hình khác, tài liệu chỉ yêu cầu đăng ký bộ điều hợp của họ. Vòng lặp, prompt và tool không cần sửa.

## s06-tool-di-qua-seam
> [Manim] Header phần: "Tầng 4 · Công cụ". Mô hình trả lời bằng lời gọi tool "đọc file". Chấm cyan vào khối tím "ctx.tools", rồi đi xuống ba tầng xếp dọc: "Consumer: tool đọc file" → "FS Service" → hai provider song song "Local FS (fs-local)" và "SSH FS (fs-ssh)". Đổi provider sang SSH thì ba nhãn "Bash · PTY · LSP" trượt theo sang bên SSH, tool ở trên đứng yên. Dòng nguồn: "deepseek-harness, docs/architecture.md".
Mô hình trả lời bằng một lời gọi tool, chẳng hạn đọc file. Lời gọi vào sổ đăng ký tool, rồi đi qua một capability seam: tool chỉ biết giao diện của dịch vụ file, còn bản cài đặt có thể là ổ đĩa máy bạn, hay một máy từ xa qua SSH. Vì hệ file và tiến trình con dùng chung một thế giới chạy, trỏ chúng sang máy từ xa là Bash, terminal và LSP đi theo. Mô hình vẫn thấy đúng tool cũ.

## s07-dau-vet-trong-log
> [Manim] Header phần: "Nơi ghi lại". Chấm cyan chạy vào trụ xanh lá "ctx.sessions", nhãn phóng to "core/session · append-only". Các dòng vàng nối dần vào trụ: "user/message", "assistant/message", "tool/call", "tool/result". Câu trích trắng hiện dưới trụ: "Model-visible means logged." Cây plugin của cảnh mở hiện lại mờ phía sau, khối "session log" trong cây sáng lên. Dòng nguồn: "deepseek-harness, docs/architecture.md".
Mọi chặng vừa đi đều để lại dấu vết trong session log, nhật ký phiên chỉ nối thêm, cũng là một plugin. Tin nhắn, câu trả lời, lời gọi tool, kết quả tool, từng dòng một. Luật của dsh là model visible means logged: mọi request gửi mô hình đều phải dựng lại được từ log, và đầu vào mới nào mô hình thấy được cũng phải đi qua một sự kiện phiên. Và session log cũng chỉ là một khối trong cái cây ta thấy ở cảnh mở.

## s08-harness-thanh-he-dieu-hanh
> [Manim] Header phần: "Vì sao chọn đường này". Bên trái nhóm đứt nét "agent cụ thể", ba khối nhỏ "Pi", "Claude Code", "Codex", nhãn "tối ưu harness bên trong một agent". Bên phải khối tím lớn "harness = hệ điều hành", trên nó các ô cyan nhỏ là "ứng dụng agent", một ô trượt ra và ô khác trượt vào. Dưới cùng chữ trắng: "mọi thứ ngoài trọng số mô hình đều là harness". Dòng nguồn: "learn-harness-engineering, harness-designs/deepseek".
Vậy dsh chọn đường này để làm gì? Khóa học có câu: mọi thứ ngoài trọng số mô hình đều là harness. dsh đẩy câu đó tới cùng. Pi, Claude Code hay Codex tối ưu harness bên trong một agent cụ thể. dsh coi harness là một hệ điều hành độc lập với mô hình, còn chính agent chỉ là một ứng dụng chạy trên đó, thay được. Không có lõi đặc quyền nào để vá; muốn mở rộng thì gắn thêm plugin bên cạnh.

## s09-tu-do-co-gia
> [Manim] Header phần: "Cái giá". Cán cân: bên trái nhãn xanh lá "thay mô hình, môi trường, vòng lặp", "chính sách gắn qua sự kiện"; bên phải nhãn đỏ "chi phí cấu hình cao", "không có quy ước kiểu CLAUDE.md sẵn", "developer preview: cơ chế còn đổi". Dòng nguồn: "learn-harness-engineering, harness-designs/deepseek".
Tự do như vậy có giá. Bài phân tích nói thẳng: mức tự do cao đi kèm chi phí cấu hình cao. Quy tắc và kỹ năng đều được chèn dưới dạng plugin, nên dsh không có sẵn một quy ước kiểu file CLAUDE.md để bạn chỉ việc viết vào. Bạn phải tự quyết lớp nào nằm ở đâu. Và vì đang là developer preview, tên gói, sự kiện và lệnh còn có thể đổi giữa các phiên bản.

## s10-in-cay-cua-ban
> [Manim] Header phần: "Mẫu lệnh". Terminal title "in cây plugin", các dòng hiện lần lượt:
> `$ dsh --profile web --dump-config`
> `# mỗi dòng cấu hình gắn một plugin`
> `# dòng nào cũng thay được bằng patch`
> Bên phải, cây plugin của cảnh mở hiện lại, khối "llm adapter" sáng cyan. Dòng nhỏ cyan cuối khung: "skill: đóng gói một quy trình cho agent". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Muốn tự kiểm, chép lệnh này: dsh, cờ profile web, rồi cờ dump config. Nó in ra cây plugin mà máy bạn khởi động, và tài liệu ghi rằng dòng nào cũng có thể thay bằng một patch của riêng bạn. Tìm dòng bộ điều hợp mô hình, rồi đếm xem còn bao nhiêu dòng khác. Trong cây ấy, kỹ năng cũng chỉ là một thứ cắm vào, và ta sẽ đóng gói một quy trình thành skill rồi gọi nó.
