# P4-02 · Cordis: vì sao trong dsh mọi thứ đều là plugin

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-02-cordis-moi-thu-la-plugin/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Flow F7 (tour mã nguồn theo một luồng), mở H4 (câu hỏi có đáp án, trả lời ở s09), kết E1 (thử thách 15 phút). Hình chủ đạo: một chấm cyan đi từ trái sang phải qua hàng khối "cordis.yml → Loader → service → fiber → waterfall → tools/result"; mỗi tầng phóng to tên file hoặc hàm của tầng đó. Lời và hình tự soạn, diễn đạt lại tài liệu dsh, không dịch nguyên văn. Lệnh và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Đã giữ các sửa chữa của review vòng trước: FAILED gồm cả lỗi kiểm tra cấu hình, thứ tự lớp patch đầy đủ, dsh-base là nền của hầu hết profile (sdk-minimal là ngoại lệ), "nằm chờ chừng nào service chưa có", thống nhất "session log", nhắc developer preview, lỗi gõ sai tên module chỉ báo qua logger.

Nguồn: DSH-ARCH (dsh@841f76d), DSH-CORDIS (dsh@841f76d), DSH-CORDIS-TUT (dsh@841f76d)

## s01-mot-dong-log-sua-bao-nhieu-loi
> [Manim] Câu hỏi trắng đậm giữa khung: "Ghi một dòng log mỗi lần gọi tool: sửa bao nhiêu dòng lõi?". Bên dưới, khối cyan "agent" nối mũi tên tới khối tím "tools", dấu hỏi vàng lơ lửng giữa hai khối. Ô đáp án để trống, viền đứt nét, nhãn nhỏ "đáp án ở cuối hành trình". Cuối cảnh: hàng sáu khối mờ hiện dần từ trái sang phải "cordis.yml · Loader · service · fiber · waterfall · tools/result", chấm cyan đặt ở mép trái.
Muốn agent ghi ra một dòng mỗi khi nó gọi xong một tool, bạn phải sửa bao nhiêu dòng trong mã lõi của harness? Với DeepSeek Harness, đáp án là không dòng nào. Để thấy vì sao, ta sẽ viết một plugin nhỏ, rồi đi theo nó qua từng tầng của Cordis, cho đến lúc nó bắt được kết quả của một lần gọi tool thật.

## s02-khong-co-loi-dac-quyen
> [Manim] Header phần: "Không có lõi đặc quyền". Bốn khối tím lần lượt hiện thành hàng: "model adapter", "tool registry", "session log", "agent loop". Bên dưới một thanh ngang cam "context dùng chung", mỗi khối có mũi tên cắm xuống; trên thanh hiện ba nhãn "service · sự kiện · hiệu ứng". Một khối tím thứ năm "plugin của bạn" trượt vào đứng cạnh, viền cyan. Dòng nguồn: "deepseek-harness, docs/architecture.md".
Cordis là framework plugin nằm dưới dsh, mã nguồn được chép thẳng vào repo. Tài liệu kiến trúc nói mọi phần của sản phẩm đều là plugin: bộ chuyển đổi gọi mô hình, sổ đăng ký tool, session log tức nhật ký phiên, và cả vòng lặp agent. Các plugin góp vào một context dùng chung ba thứ: service, sự kiện có kiểu, và hiệu ứng gỡ được. Không có lõi đặc quyền nào phải vá. Muốn mở rộng, bạn gắn thêm một plugin bên cạnh.

## s03-hello-ts
> [Manim] Header phần: "Điểm xuất phát". Khối đầu hàng "cordis.yml" sáng lên, phóng to. Bên trái icon_doc "hello.ts", khối code:
> `export function apply(ctx: Context) {`
> `  console.log('hello from my first plugin')`
> `}`
> Bên phải icon_doc "cordis.yml" với dòng `- name: './hello.ts'`. Terminal dưới cùng:
> `$ node --import tsx ../../vendor/cordis/bin.js`
> `hello from my first plugin`
Điểm xuất phát là một file tên hello chấm t s. Trong đó chỉ có một hàm tên apply, in ra một câu chào. Cordis gọi hàm này và đưa cho nó một context, viết tắt là c t x, qua đó plugin đăng ký mọi thứ nó góp vào. Bên cạnh là file cordis chấm yml, một danh sách các mục plugin, ở đây chỉ có một dòng trỏ tới hello. Chạy lên, màn hình in đúng câu chào. File plugin không có dòng khởi động framework nào.

## s04-loader-gan-plugin
> [Manim] Header phần: "Tầng 1 · Loader". Chấm cyan chạy từ icon_doc "cordis.yml" qua khối tím "Loader" tới khối "hello.ts", nhãn mũi tên "mount", rồi phóng to dòng `apply(ctx)`. Hai mục trong cordis.yml khởi động cùng lúc, hai mũi tên song song. Nhánh đỏ có dấu X: "apply ném lỗi → tiến trình dừng". Nhánh xám nét đứt: "gõ sai tên module → chỉ báo qua logger".
Tầng đầu tiên: launcher tạo context gốc và gắn plugin Loader. Loader đọc file cordis chấm yml, tìm ra module hello, gắn nó làm plugin con, rồi Cordis gọi apply. Các mục trong file khởi động đồng thời, nên vị trí trên dưới không quyết định ai chạy trước. Apply ném lỗi thì tiến trình dừng hẳn. Riêng một dòng gõ sai tên module chỉ được báo qua logger, lúc khởi động có thể lạc mất, nên plugin mới thêm mà im lặng thì kiểm tra chính tả trước.

## s05-greeter-va-inject
> [Manim] Header phần: "Tầng 2 · Service". Khối tím "greeter.ts" đăng ký thẻ cam "ctx.greeter". Khối xanh dương "consumer.ts" với nhãn `inject = ['greeter']`, mũi tên nét đứt tới thẻ cam. Hai dòng trong cordis.yml đổi chỗ cho nhau, kết quả vẫn "Hello, world!". Xoá greeter.ts: consumer chuyển sang nhãn xám "PENDING", không in gì.
Tầng thứ hai là service. Plugin greeter đăng ký một năng lực dưới tên greeter trên context. Plugin consumer không import greeter, chỉ khai báo trong danh sách inject rằng nó cần service tên đó. Cordis giữ consumer ở trạng thái chờ, gọi là PENDING, cho đến khi đủ mọi service nó cần. Đảo thứ tự hai dòng trong file cấu hình, kết quả vẫn là Hello, world. Xoá hẳn greeter, consumer nằm chờ, không in gì và cũng không báo lỗi. Thứ tự chạy do phụ thuộc quyết định.

## s06-fiber-va-hieu-ung
> [Manim] Header phần: "Tầng 3 · Vòng đời". Dòng trạng thái fiber hiện dần, chấm cyan nhảy qua từng ô:
> `PENDING → LOADING → ACTIVE → UNLOADING → DISPOSED`
> Nhánh đỏ từ LOADING xuống "FAILED". Khối tím "plugin" kéo theo ba nhãn nhỏ "listener", "tool", "timer"; khi plugin sang UNLOADING, ba nhãn mờ đi theo thứ tự ngược. Cuối cảnh: khối cam "service" mờ đi, mũi tên phụ thuộc đứt, plugin phụ thuộc mờ theo rồi sáng lại khi service hiện lại.
Tầng thứ ba: mỗi plugin có một fiber đi từ chờ, đang nạp, đang chạy, tới đang gỡ và đã gỡ, hoặc rẽ sang thất bại nếu apply hay bước kiểm tra cấu hình ném lỗi. Listener, plugin con hay tool đăng ký qua Cordis đều tự gỡ theo plugin chủ. Bộ hẹn giờ hay kết nối thì bạn bọc trong hàm effect, trả về hàm dọn dẹp. Service biến mất giữa chừng thì plugin phụ thuộc bị gỡ theo, rồi nạp lại khi service trở về.

## s07-waterfall-va-next
> [Manim] Header phần: "Tầng 4 · Waterfall". Năm nhãn nhỏ "emit · parallel · serial · bail · waterfall", nhãn waterfall chuyển cyan. Hai listener lồng nhau như vỏ hành: listener 1 bọc ngoài, listener 2 bên trong, mũi tên `next()` đi vào tâm. Input "blocked words": listener 2 trả về sớm, khối mặc định ở tâm bị gạch X đỏ, đầu ra "** BLOCKED **". Cuối cảnh hai nhãn monospace: `agent/pre-step`, `approval/request`.
Tầng thứ tư là sự kiện. Cordis có năm kiểu phát, kiểu nào là một phần hợp đồng của sự kiện. Kiểu waterfall bọc quanh như middleware: mỗi listener nhận thêm hàm next. Gọi next là chuyển tiếp xuống phía sau, trả về mà không gọi next là chặn cả chuỗi. Ở ví dụ này, listener thứ hai chặn chữ blocked, hàm mặc định không chạy. dsh dùng waterfall trước mỗi bước của agent, và ở yêu cầu xin phép, nơi một chính sách trả lời thay người dùng.

## s08-tools-result
> [Manim] Header phần: "Đích đến · tools/result". Khối tím "greet-tool.ts" mũi tên "register" tới khối cam "ctx.tools". Khối tím "tool-logger.ts" lắng nghe sự kiện `tools/result` từ ctx.tools. Chấm cyan chạy: lời gọi "greet" đi vào ctx.tools, rồi tỏa ra tool-logger. Terminal:
> `[tool-logger] greet -> Hello, Cordis!`
> Giữa hai khối tím một đường nét đứt đỏ gạch X, nhãn "không biết nhau". Ô đáp án từ cảnh mở đầu hiện lại, điền số "0" màu cyan, nhãn "dòng lõi phải sửa".
Chấm sáng tới đích. Plugin greet tool khai báo cần service tools, rồi đăng ký một tool tên greet để mô hình gọi được. Plugin tool logger lắng nghe sự kiện tools gạch chéo result và in một dòng mỗi khi có tool chạy xong. Chạy một lời gọi greet, chấm sáng đi vào sổ đăng ký tool rồi tỏa ra logger. Hai plugin không hề biết nhau, service và sự kiện nối chúng lại. Đó là đáp án cho câu hỏi đầu video: không dòng lõi nào bị sửa.

## s09-profile-va-patch
> [Manim] Header phần: "Vì sao chọn đường này". Bốn lớp xếp chồng từ dưới lên: khối tím "dsh-base" (nhãn nhỏ "model adapters · tools · persistence · sandbox"), khối xanh dương "dsh-web-app", khối vàng "cordis.patch.yml của profile", khối vàng nhạt "home patch · --patch". Mũi tên cyan từ lớp trên cùng thay một hàng của lớp dưới, nhãn "thay theo id". Nhãn góc: "sdk-minimal: không dùng dsh-base".
Vì sao chọn đường này? Một dsh đang chạy là cây plugin ráp lúc khởi động từ nhiều lớp. Profile là một bản ráp có tên, như web hay headless. Bundle dsh base là lớp nền của hầu hết các profile, chứa bộ chuyển đổi mô hình, tool, lưu trữ và sandbox. Bên trên là file patch của profile, patch ở thư mục home, rồi các patch truyền khi chạy lệnh. Một patch nhắm vào một dòng theo id và thay cả cấu hình dòng đó, hoặc chèn dòng mới.

## s10-gia-cua-su-im-lang
> [Manim] Header phần: "Cái giá". Cán cân: bên trái nhãn xanh lá "thay bằng cấu hình", "gỡ sạch khi unload", "nạp lại nóng"; bên phải nhãn đỏ "PENDING im lặng", "quên next() là nuốt mất hành vi", "tên service chung một không gian".
Đánh đổi nằm ở sự im lặng. Plugin thiếu service sẽ nằm chờ mà không báo lỗi, chừng nào service đó còn chưa có, nên plugin không làm gì thì hãy xem fiber của nó. Một listener waterfall chỉ để ghi log mà quên gọi next sẽ lặng lẽ nuốt hành vi mặc định của mọi plugin phía sau, và repo dsh coi việc gọi next là luật bắt buộc. Tên service nằm chung một không gian, nên hãy đặt tiền tố riêng cho service của mình.

## s11-thu-thach-muoi-lam-phut
> [Manim] Header phần: "Thử thách 15 phút". Đồng hồ cát nhỏ góc phải. Terminal:
> `$ dsh --profile web --dump-config`
> Bên cạnh icon_doc "thu-thach.md" vàng, ba dòng đánh dấu dần: "model adapter: dòng nào?", "tool registry: dòng nào?", "session log: dòng nào?". Dòng dưới: "agent của bạn: sửa cấu hình hay sửa mã?". Nhãn xám nhỏ: "dsh: developer preview". Cuối cảnh thanh ngang "cửa sổ ngữ cảnh" đầy dần, nhãn "nén hay đặt lại?".
Thử thách mười lăm phút. Nếu đã cài dsh, chạy lệnh dsh với profile web và cờ dump config, rồi tìm ba dòng: bộ chuyển đổi mô hình, sổ đăng ký tool và session log. Rồi với agent bạn đang dùng: thêm một bộ ghi log tool thì sửa một dòng cấu hình hay sửa mã nguồn? dsh vẫn ở bản developer preview, nên tên cờ có thể đổi. Tập sau trả lời câu khác: tác vụ dài làm đầy cửa sổ ngữ cảnh thì nên nén hay đặt lại.
