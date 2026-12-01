# P4-02 · Cordis: vì sao trong dsh mọi thứ đều là plugin

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-02-cordis-moi-thu-la-plugin/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Lệnh và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời.

Nguồn: DSH-ARCH (dsh@841f76d), DSH-CORDIS (dsh@841f76d), DSH-CORDIS-TUT (dsh@841f76d)

## s01-hook
> [Manim] Khối cyan "agent" ở giữa, bên trong một khối xám khóa kín nhãn "lõi". Hiện bong bóng vàng của người dùng: "hỏi trước khi chạy lệnh shell" và "ghi lại mọi lần gọi tool". Mũi tên đỏ "vá vào lõi" đâm vào khối xám, rồi chip đỏ "bản mới ra: bản vá vỡ". Chip nhỏ góc dưới: "ví dụ giả định". Cuối cảnh: khối xám tan, thay bằng vòng chip tím "plugin" xếp quanh khối cyan.
Bạn muốn AI coding agent của mình hỏi trước mỗi lệnh shell, hoặc ghi lại mọi lần nó gọi tool. Với nhiều agent, bạn chỉ có hai lựa chọn: chờ nhà phát triển thêm tùy chọn, hoặc sửa thẳng vào mã lõi. Rồi bản mới ra, phần bạn sửa có thể không còn khớp. DeepSeek Harness chọn một hướng khác: không có lõi nào để vá. Hãy xem từng bước.

## s02-khong-co-loi
> [Manim] Header phần: "Không có lõi đặc quyền". Bốn khối tím lần lượt hiện thành hàng: "model adapter", "tool registry", "session log", "agent loop". Bên dưới một thanh ngang cam "context dùng chung", mỗi khối có mũi tên cắm xuống. Nhãn dưới cùng: "Cordis · framework plugin của dsh". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Bên dưới dsh là một framework plugin tên là Cordis, mã nguồn của nó được chép thẳng vào repo dsh. Tài liệu kiến trúc của dsh nói rõ: mọi phần của sản phẩm đều là plugin. Bộ chuyển đổi gọi mô hình là plugin. Sổ đăng ký tool là plugin. Session log là plugin. Ngay cả vòng lặp agent cũng là plugin. Vì vậy phần nào cũng thay được bằng cấu hình. Muốn mở rộng dsh, bạn không vá lõi, mà gắn thêm một plugin đứng cạnh các plugin khác.

## s03-plugin-dau-tien
> [Manim] Header phần: "Plugin là gì". Bên trái icon_doc "hello.ts", khối code:
> `export function apply(ctx: Context) {`
> `  console.log('hello from my first plugin')`
> `}`
> Bên phải icon_doc "cordis.yml" với dòng `- name: './hello.ts'`. Mũi tên từ cordis.yml qua khối tím "Loader" tới hello.ts, nhãn "mount". Terminal dưới cùng in `hello from my first plugin`.
Một plugin đơn giản nhất chỉ là một hàm tên apply. Cordis gọi hàm đó và đưa cho nó một context, gọi tắt là c t x. Mọi thứ plugin đóng góp đều đăng ký qua context này. Còn việc ráp ứng dụng nằm ở file cordis chấm yml, một danh sách các mục plugin. Bộ nạp, gọi là Loader, đọc file đó và gắn từng plugin vào. Plugin chỉ mô tả nó đóng góp gì, còn file cấu hình quyết định ứng dụng gồm những gì. Ngoài dạng hàm, plugin còn có thể là một object có hàm apply, hoặc một class kế thừa Service.

## s04-service-inject
> [Manim] Header phần: "Service và inject". Khối tím "greeter.ts" đăng ký chip cam "ctx.greeter". Khối xanh dương "consumer.ts" với nhãn `inject = ['greeter']`, mũi tên nét đứt tới chip cam. Đảo thứ tự hai dòng trong cordis.yml, kết quả vẫn "Hello, world!". Xóa greeter.ts: consumer chuyển sang chip xám "PENDING", không in gì.
Plugin chia sẻ năng lực cho nhau qua service. Một service chiếm một tên cố định trên context, ví dụ tools, llm hay sessions. Plugin dùng nó chỉ cần gọi đúng tên, không cần import bản cài đặt cụ thể. Plugin khai báo những service nó bắt buộc phải có trong danh sách inject. Cordis giữ plugin ở trạng thái chờ, gọi là PENDING, cho đến khi đủ mọi service đó. Nhờ vậy đảo thứ tự hai dòng trong file cấu hình, kết quả vẫn y hệt. Phụ thuộc, chứ không phải vị trí trong file, quyết định ai chạy trước.

## s05-effect
> [Manim] Header phần: "Đăng ký là hiệu ứng đảo ngược được". Dòng trạng thái fiber hiện dần:
> `PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED`
> Nhánh đỏ từ LOADING xuống "FAILED". Khối tím "plugin" kéo theo ba chip: "listener", "tool", "timer". Khi plugin chuyển sang UNLOADING, ba chip lần lượt mờ đi theo thứ tự ngược.
Mọi lần đăng ký đều là một hiệu ứng đảo ngược được. Listener, tool hay plugin con đều tự gỡ khi plugin chủ bị gỡ. Với tài nguyên Cordis không tự quản, như một bộ hẹn giờ hay một kết nối, bạn bọc nó trong hàm effect và trả về một hàm dọn dẹp. Mỗi plugin có một fiber đi từ chờ, đang nạp, đang chạy, tới đang gỡ và đã gỡ, hoặc rẽ sang thất bại nếu hàm apply ném lỗi. Còn nếu một service bị gỡ khi ứng dụng đang chạy, mọi plugin phụ thuộc nó cũng bị gỡ, rồi nạp lại khi service quay về.

## s06-event-waterfall
> [Manim] Header phần: "Sự kiện và waterfall". Bảng 5 chip: "emit", "parallel", "serial", "bail", "waterfall" (chip waterfall chuyển cyan). Sau đó chuỗi hai listener lồng nhau: listener 1 bọc ngoài, listener 2 bên trong, mũi tên `next()` đi vào. Input "blocked words": listener 2 trả về sớm, khối mặc định bị gạch X đỏ, đầu ra "** BLOCKED **".
Sự kiện cho phép một plugin thông báo điều gì đó mà không cần biết ai đang nghe. Cordis có năm kiểu phát sự kiện, và kiểu nào là một phần hợp đồng của sự kiện đó. Kiểu dùng để chặn và can thiệp là waterfall, hoạt động như middleware bọc quanh. Mỗi listener nhận thêm một hàm next. Gọi next là chuyển tiếp cho phần phía sau. Trả về mà không gọi next là chặn cả chuỗi. dsh dùng waterfall trước mỗi bước của agent, và cho yêu cầu xin phép, nơi một chính sách có thể trả lời thay người dùng.

## s07-profile-bundle
> [Manim] Header phần: "Profile và bundle". Ba lớp xếp chồng từ dưới lên: khối tím "dsh-base" (chip nhỏ: "model adapters · tools · persistence · sandbox"), khối xanh dương "dsh-web-app", khối vàng "cordis.patch.yml của bạn". Mũi tên cyan từ lớp trên cùng thay một hàng của lớp dưới, nhãn "thay theo id". Terminal:
> `$ dsh --profile web --dump-config`
Một dsh đang chạy là một cây plugin được ráp lúc khởi động từ nhiều lớp. Profile là một bản ráp có tên, ví dụ web hay headless. Bundle là gói các dòng cấu hình kèm mã mà chúng gắn vào. Bundle dsh-base là lớp nền chung, chứa bộ chuyển đổi mô hình, tool, lưu trữ, sandbox và chính sách xin phép. Bundle web thêm ứng dụng trình duyệt lên trên. Trên cùng là file patch của chính bạn. Một patch nhắm vào một dòng theo id và thay toàn bộ cấu hình của dòng đó, hoặc chèn dòng mới. Muốn xem cây plugin máy bạn khởi động, chạy lệnh dsh với profile web và cờ dump-config.

## s08-vao-harness
> [Manim] Header phần: "Vào harness thật". Khối tím "greet-tool.ts" mũi tên "register" tới khối cam "ctx.tools". Khối tím "tool-logger.ts" lắng nghe sự kiện `tools/result` từ ctx.tools. Chấm cyan chạy: lời gọi "greet" đi vào ctx.tools, rồi tỏa ra tool-logger. Terminal:
> `[tool-logger] greet -> Hello, Cordis!`
> Hai khối tím có đường nét đứt đỏ gạch X giữa chúng, nhãn "không biết nhau".
Chương cuối của bài hướng dẫn Cordis ghép mọi thứ vào harness thật. Plugin thứ nhất khai báo cần service tools, rồi đăng ký một tool tên greet để mô hình gọi được. Plugin thứ hai lắng nghe sự kiện kết quả tool và in ra mỗi lần có tool chạy xong. Hai plugin không hề biết nhau tồn tại. Service tools và sự kiện nối chúng lại. Một agent đầy đủ chỉ là bản ráp này cộng thêm bộ chuyển đổi mô hình, vòng lặp agent, phần lưu trữ và điểm khởi động.

## s09-danh-doi
> [Manim] Header phần: "Đánh đổi". Cán cân: bên trái chip xanh lá "thay bằng cấu hình", "gỡ sạch khi unload", "hot reload"; bên phải chip đỏ "PENDING im lặng", "quên next() là nuốt mất hành vi", "tên service dùng chung một không gian".
Thiết kế này có giá của nó. Plugin thiếu service sẽ đứng chờ mãi mà không báo lỗi, nên khi plugin không làm gì cả, hãy xem fiber của nó có đang ở trạng thái chờ không. Một listener waterfall chỉ để ghi log mà quên gọi next sẽ lặng lẽ chặn hành vi mặc định của mọi plugin phía sau. Repo dsh coi đây là luật bắt buộc. Tên service nằm chung một không gian, nên bạn phải đặt tên riêng cho service của mình. Đổi lại, bạn thay được bất kỳ phần nào mà không đụng vào mã lõi.

## s10-viec-lam-ngay
> [Manim] Icon_doc "harness-cua-ban.md" vàng, ba dòng điền dần: "model: ... → thay ở đâu?", "tool: ... → thay ở đâu?", "log: ... → thay ở đâu?". Bên cạnh terminal:
> `$ dsh --profile web --dump-config`
> Cuối cảnh: thẻ video kế tiếp "P1-01 · Tác vụ dài mất liên tục: nén hay đặt lại ngữ cảnh".
Việc bạn làm được ngay hôm nay: trong repo bạn đang dùng với agent, ghi ra ba thành phần của harness hiện tại là mô hình, các tool, và nơi lưu nhật ký phiên. Với mỗi thành phần, ghi xem muốn thay nó phải sửa ở đâu: một dòng cấu hình, hay mã nguồn của chính agent. Nếu đã cài dsh, chạy lệnh dsh với profile web và cờ dump-config, rồi tìm ba thành phần đó trong cây plugin. Video tiếp theo quay lại một lỗi rất hay gặp: tác vụ dài làm agent mất liên tục, nên nén ngữ cảnh hay đặt lại ngữ cảnh.
