# P4-03 · Capability seam: đổi provider mà tool không đổi

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-03-capability-seam-doi-provider/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F6 (Demo trực tiếp), mở H3 (lỗi trên màn hình), kết E3 (checklist 3 dòng). Độ dài mục tiêu khoảng 6 phút (khoảng 850 từ đọc). Lệnh và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Agent tự viết và dòng lỗi ở cảnh mở là ví dụ giả định của kênh, không phải mã của dsh. Khối terminal ở s04 và s07 là trích rút gọn; dòng `#` là chú thích của kênh, không phải nguyên văn đầu ra. Thuật ngữ: "provider" chỉ vai Service Provider (bản cài đặt), "nhà cung cấp mô hình" chỉ hãng mô hình.

Nguồn: DSH-SEAMS (dsh@841f76d), DSH-ARCH (dsh@841f76d)

## s01-tool-tom-tat-gay
> [Manim] Terminal title "agent tự viết" giữa khung, các dòng hiện lần lượt:
> `$ node agent.js --provider moi`
> `[run_shell] ok`
> `[read_file] ok`
> `Error: deepseekClient is not defined`
> `    at tools/summarize.js:12`
> Dòng Error đỏ, viền khung nhấp nháy đỏ một lần. Không chú thích thêm. Góc dưới trái: "ví dụ giả định".
Một agent tự viết vừa được trỏ sang nhà cung cấp mô hình mới. Tool chạy shell vẫn chạy. Tool đọc file vẫn chạy. Rồi tool tóm tắt đổ lỗi ở dòng mười hai, vì nó gọi thẳng vào client của nhà cung cấp cũ. Đây là ví dụ giả định. Sửa xong file này, còn bao nhiêu file khác cũng gọi thẳng như vậy?

## s02-ba-vai-cua-seam
> [Manim] Header phần: "Mục tiêu". Ba khối hiện lần lượt từ trái sang: khối tím "Service Definition" (nhãn "giao diện"), khối cyan đặc "Service Provider" (nhãn "provider: bản cài đặt"), khối xanh dương "Consumer" (nhãn "thường là tool"). Mũi tên từ Provider và Consumer cùng chỉ vào Definition. Nhóm viền đứt nét bao cả ba, nhãn "seam". Dưới nhóm, dòng vàng: "đổi provider · tool giữ nguyên". Dòng nguồn: "deepseek-harness, docs/architecture.md".
DeepSeek Harness, gọi tắt là dsh, giải bài này bằng capability seam, tức một năng lực thay được. Mỗi seam có ba vai. Phần định nghĩa service khai báo giao diện. Provider là bản cài đặt thật, tôi giữ nguyên chữ này. Bên tiêu dùng, thường là một tool mà mô hình gọi, chỉ biết giao diện. Seam được thiết kế quanh đủ ba vai này. Cuối video, bạn sẽ in cây plugin, thêm một provider, và thấy dòng tool đứng yên.

## s03-profile-xep-lop
> [Manim] Header phần: "Chuẩn bị". Bốn thanh tím xếp chồng từ dưới lên, hiện lần lượt: "bundle của profile (dsh-base trước)", "cordis.patch.yml của profile", "cordis.patch.yml ở home", "--patch trên dòng lệnh". Mũi tên cyan đi lên, nhãn "áp theo thứ tự". Bên phải icon_doc "cây plugin", một dòng trong đó đổi màu cyan, nhãn "patch nhắm theo id: thay cả config, hoặc chèn dòng mới".
Bạn cần dsh đã cài, bản developer preview, nên tên cờ và id dòng có thể đổi theo phiên bản; và biết cách nó dựng cây plugin. Một profile là một tổ hợp có tên, như web. Nó áp các lớp theo thứ tự: bundle của profile, mở đầu bằng dsh base, rồi file patch của profile, patch ở thư mục home, cuối cùng là patch trên dòng lệnh. Một patch nhắm vào một dòng theo id, thay toàn bộ cấu hình dòng đó hoặc chèn dòng mới.

## s04-in-cay-plugin
> [Manim] Terminal title "bước 1", các dòng hiện lần lượt:
> `$ dsh --profile web --dump-config`
> `# ... (rút gọn)`
> `- id: llm`
> `- id: llm-deepseek`
> `- id: llm-pi-ai`
> `- id: subprocess`
> `- id: tool-fs`
> Mỗi dòng id hiện thì một nhãn màu bật bên phải: llm tím "định nghĩa", llm-deepseek cyan "provider", llm-pi-ai cyan nhạt "đã có, chưa có route", subprocess cyan "provider", tool-fs xanh dương "consumer". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Bước một: chạy lệnh dsh, profile web, cờ dump config. Lệnh in cây plugin sẽ khởi động. Dòng llm là phần định nghĩa service mô hình. Dòng llm deepseek là provider, bộ chuyển đổi gốc gọi DeepSeek bằng API key. Dòng llm pi ai đã có nhưng chưa có route. Dòng subprocess là provider chạy tiến trình con trên máy. Dòng tool fs là bên tiêu dùng, tool đọc ghi file. Theo tài liệu kiến trúc, dòng nào ở đây cũng thay được bằng patch.

## s05-hang-shell
> [Manim] Header phần: "Bước 2: đọc một seam". Giữa khung khối cam "ctx.shell". Bên phải các khối xanh dương "tool-bash", "tool-pwsh", "hooks-claude-code", "hooks-codex", mũi tên "dùng". Bên trái các khối tím "bash-local", "bash-sandbox", "pwsh-local", mũi tên "đăng ký"; khối tím nhạt "pwsh-sandbox" hiện sau, nhãn nhỏ "gói có, bảng chưa liệt kê". Chấm cyan chạy từ tool-bash qua ctx.shell sang bash-sandbox, nhãn nhỏ "mặc định của dsh-base"; sau đó bash-sandbox mờ đi, chấm đổi sang bash-local. Các khối bên phải giữ nguyên, viền chuyển xanh lá. Dòng nguồn: "deepseek-harness, docs/capability-seams.md".
Bước hai: đối chiếu với bảng capability seams. Lấy seam shell. Bên tiêu dùng là tool bash, tool PowerShell và hai cầu nối hook cho Claude Code và Codex. Bảng liệt kê ba provider: bash trên máy, bash trong sandbox và PowerShell trên máy; gói còn có PowerShell trong sandbox. Theo bảng, bộ chạy sandbox, từ xa hay PowerShell thay được bash trên máy mà không đụng các tool. Bản dsh base mặc định đã dùng bash trong sandbox; đổi sang bản nào khác thì các tool vẫn đứng yên.

## s06-mot-the-gioi-thuc-thi
> [Manim] Header phần: "Một thế giới thực thi". Hai khối cam "ctx.fs" và "ctx.subprocess" trong nhóm đứt nét "máy đang chạy". Provider bên dưới "fs-local" / "subprocess-local" cùng trượt sang "fs-ssh" / "subprocess-ssh", nhóm đổi nhãn "sandbox từ xa". Ba khối xanh dương "Bash", "PTY", "LSP" phía trên dịch theo cả nhóm, nhãn "không fork provider". Sau đó góc phải icon_doc "capability-seams.md" với bốn thanh ngang theo số: "core 66" (xám), "seam 39" (cyan), "service 22" (tím), "bundle 1" (cam), nhãn nhỏ "đếm tại dsh@841f76d".
Hệ thống file và tiến trình con dùng chung một thế giới thực thi. Trỏ hai provider này sang một sandbox từ xa, thì bash, terminal giả lập và máy chủ ngôn ngữ đi theo, không phải tách nhánh provider nào. Bảng seam do script sinh ra: service được dò tự động, vai trò do người bảo trì xếp loại. Ở commit tôi đọc, bảng có ba mươi chín seam trong hơn trăm service; con số sẽ còn đổi.

## s07-them-adapter-mo-hinh
> [Manim] Terminal title "bước 3", các dòng hiện lần lượt:
> `$ dsh --profile web --dump-config \`
> `    --patch ./pi-ai-route.yml`
> `# + dòng mới: llm-pi-ai-<route> (@deepseek-ai/dsh-llm-pi-ai/provider)`
> `# llm, agent-loop: như cũ`
> `# tool-bash, tool-fs: như cũ`
> Bên phải khối cam "ctx.llm"; hai khối tím "llm-deepseek", "llm-pi-ai" cắm vào từ dưới; khối cyan "agent-loop" và khối "compaction-basic" gọi vào từ trên, nhãn "stream trung lập". Khối nhỏ xám "llm-replay", nhãn "chỉ để test". Dòng nguồn: "deepseek-harness, docs/capability-seams.md".
Bước ba: thêm một nhà cung cấp mô hình. Bảng seam có ba bộ chuyển đổi: DeepSeek, pi ai nối tới nhiều nhà cung cấp, và replay phát lại phiên đã ghi để test. Bộ pi ai đã nằm sẵn trong dsh base nhưng đang ngủ, chưa có route nào. Tôi viết file patch chèn một dòng provider pi ai, khai báo route và tham chiếu khóa, in lại cây: dòng mới xuất hiện. Vòng lặp agent và phần nén ngữ cảnh chỉ gọi stream trung lập, nên không đổi.

## s08-dong-dang-tat
> [Manim] Header phần: "Lỗi hay gặp". icon_doc "cây plugin" với các dòng nổi bật: "tool-bash, bash-sandbox · tắt trên Windows" (đỏ mờ) cạnh "tool-pwsh, pwsh-sandbox · bật" (xanh lá); rồi "fs-observation-policy · disabled: true" (đỏ mờ). Mũi tên cyan từ fs-observation-policy tới khối cam "ctx.fs", nhãn "fs/*"; khối xanh dương "tool-fs" nối vào ctx.fs, nhãn "không biết policy tồn tại". Dòng nhỏ: "sự kiện năng lực: fs/* · tools/* · telemetry/*". Dòng nguồn: "deepseek-harness, packages/bundle/base/cordis.patch.yml".
Lỗi hay gặp: dòng có trong cây nhưng không chạy. Trên Windows, dòng tool bash và bash sandbox bị tắt, bạn tìm tool pwsh và pwsh sandbox thay vào. Thứ hai, chính sách quan sát file mặc định đang tắt. Khi bật, nó buộc agent đọc file trước khi sửa, qua nhóm sự kiện file. Tool đọc ghi file không cần biết plugin này tồn tại. Tài liệu kiến trúc gọi đây là sự kiện năng lực: gắn chính sách vào seam mà không import vòng lặp agent.

## s09-cai-gia-giao-dien-chung
> [Manim] Header phần: "Cái giá". Khối vàng "ctx.credentials": cấu hình giữ "tham chiếu", provider giữ "giá trị", mũi tên vòng nhãn "khóa đổi → request kế tiếp". Sau đó cán cân: trái nhãn xanh lá "đổi provider ở một chỗ", "tool giữ nguyên"; phải nhãn đỏ "LSP: đúng 4 thao tác chuẩn hóa", "computer use: không có API hành động chung", "năng lực mới: thiết kế đủ 3 vai".
Khóa API cũng là seam. Cấu hình chỉ giữ tham chiếu, giá trị nằm ở provider, bên dùng tra khóa ở mỗi lần gọi, nên khóa vừa đổi có hiệu lực ở request kế tiếp. Đánh đổi thì có thật. Seam máy chủ ngôn ngữ chỉ cho đúng bốn thao tác chuẩn hóa, không có lối thoát xuống giao thức gốc. Seam điều khiển máy tính không có giao diện hành động chung, mỗi provider mang tool riêng. Năng lực mới nào cũng phải thiết kế đủ ba vai.

## s10-ba-dong-kiem-tra
> [Manim] Header phần: "Kiểm tra". Ba dòng trắng hiện lần lượt, mỗi dòng một dấu tích xanh lá:
> `1. dump-config: dòng provider mới có mặt`
> `2. dòng tool và agent-loop không đổi`
> `3. không tool nào gọi thẳng provider`
> Góc dưới phải: thẻ nhỏ "P2-01 · giới hạn WIP".
Làm sao biết đã đúng? Ba dòng kiểm tra. Một, in lại cây và thấy dòng provider mới có mặt. Hai, dòng tool và dòng vòng lặp agent y như trước. Ba, trong repo của bạn, không tool nào gọi thẳng vào một nhà cung cấp cụ thể, như tool tóm tắt ở đầu video. Còn khi agent không gãy mà cứ mở việc mới liên tục và chẳng xong việc nào, cách chữa là giới hạn số việc đang làm dở.
