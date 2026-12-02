# P4-03 · Capability seam: đổi provider mà tool không đổi

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-03-capability-seam-doi-provider/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Lệnh và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời.

Nguồn: DSH-SEAMS (dsh@841f76d), DSH-ARCH (dsh@841f76d)

## s01-hook
> [Manim] Bên trái laptop "máy của bạn", khối cyan "agent" với ba chip tím "tool shell", "tool đọc/ghi file", "tool LSP". Bong bóng vàng của người dùng: "chạy lệnh trên máy chủ từ xa đi". Mũi tên đỏ từ bong bóng tỏa vào cả ba chip, mỗi chip hiện nhãn đỏ "viết lại". Chip nhỏ góc dưới: "ví dụ giả định". Cuối cảnh: ba mũi tên đỏ mờ đi, một đường cyan duy nhất nối laptop sang icon server "máy từ xa".
Agent của bạn đang chạy tốt trên laptop. Nó gọi shell, đọc ghi file, hỏi máy chủ ngôn ngữ để tra định nghĩa hàm. Rồi bạn muốn nó chạy lệnh trên một máy từ xa, hoặc thử một nhà cung cấp mô hình khác. Với nhiều agent, việc này kéo theo sửa từng tool một. DeepSeek Harness, gọi tắt là dsh, thiết kế để chỉ phải đổi một chỗ. Chỗ đó có tên là capability seam. Hãy xem từng bước.

## s02-seam-la-gi
> [Manim] Header phần: "Seam là gì". Ba khối hiện lần lượt từ trái sang: khối tím viền "Service Definition" (nhãn nhỏ "khai báo giao diện"), khối cyan đặc "Service Provider" (nhãn "cài đặt"), khối xanh dương "Consumer" (nhãn "dùng, thường là tool cho mô hình"). Mũi tên từ Provider và Consumer cùng chỉ vào Definition. Nhóm viền đứt nét bao cả ba, nhãn "seam". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Seam, dịch sát là đường nối, là một năng lực có thể thay thế. Tài liệu kiến trúc của dsh chia nó thành ba vai. Vai thứ nhất là phần định nghĩa service, khai báo giao diện. Vai thứ hai là nhà cung cấp, tức bản cài đặt thật của giao diện đó. Vai thứ ba là bên tiêu dùng, thường là một tool mà mô hình gọi. Bên tiêu dùng chỉ biết giao diện, không biết bản cài đặt nào đứng sau. Nhớ lại video trước về Cordis: service là một cái tên cố định trên context. Seam là service được thiết kế để nhà cung cấp đổi được.

## s03-du-ba-vai
> [Manim] Header phần: "Đủ ba vai mới là seam". Khối "Service Definition" đứng một mình, gạch X đỏ, nhãn "một vai: chưa phải seam". Sau đó khối "gói A" phình ra chứa hai vai "Definition" và "Provider", dấu tích xanh lá, nhãn "một gói gộp nhiều vai: được". Cuối cảnh: checklist vàng ba dòng "giao diện", "provider", "consumer".
Có hai quy tắc đi kèm. Một gói có thể gánh nhiều vai cùng lúc, điều đó không sao. Nhưng chỉ có một vai thì chưa phải seam. Vì vậy khi thêm một năng lực mới vào dsh, bạn phải thiết kế đủ cả ba: giao diện, ít nhất một nhà cung cấp, và bên sẽ dùng nó. Thiếu giao diện thì bên tiêu dùng lại phải import thẳng bản cài đặt, và mất khả năng thay thế.

## s04-vi-du-shell
> [Manim] Header phần: "Ví dụ: shell". Giữa khung chip cam "ctx.shell". Bên phải các khối xanh dương: "tool-bash", "tool-pwsh", "hooks-claude-code", "hooks-codex", mũi tên "dùng" vào ctx.shell. Bên trái các khối tím: "bash-local", "bash-sandbox", "pwsh-local", mũi tên "đăng ký". Chấm cyan chạy từ tool-bash qua ctx.shell sang bash-local; rồi bash-local mờ đi, chấm cyan đổi sang bash-sandbox. Các khối bên phải không đổi, viền chuyển xanh lá.
Lấy service shell làm ví dụ. Bên tiêu dùng là tool bash, tool PowerShell, và hai cầu nối hook cho Claude Code và Codex. Bên cung cấp có bản chạy bash trên máy, bản chạy bash trong sandbox, và bản chạy PowerShell trên máy. Bảng seam của dsh ghi rõ: bộ chạy sandbox, bộ chạy từ xa hay PowerShell thay được bản bash trên máy mà không đụng tới các tool kia. Chỉ phần thực thi phía sau là đổi.

## s05-mot-the-gioi-thuc-thi
> [Manim] Header phần: "Một thế giới thực thi". Hai chip cam "ctx.fs" và "ctx.subprocess" đặt cạnh nhau trong nhóm đứt nét "máy đang chạy". Provider bên dưới: "fs-local" / "subprocess-local". Animation: hai provider cùng trượt sang "fs-ssh" / "subprocess-ssh", nhóm đổi nhãn thành "sandbox từ xa". Ba khối xanh dương "Bash", "PTY", "LSP" phía trên dịch theo cùng nhóm, nhãn "không cần fork provider".
Seam mạnh nhất khi nhiều seam cùng chỉ về một chỗ. Hệ thống file và tiến trình con là hai seam dùng chung một thế giới thực thi. Hệ thống file có bản trên máy, bản trong sandbox và bản qua SSH. Tiến trình con có bản trên máy và bản qua SSH. Theo tài liệu kiến trúc, trỏ hai nhà cung cấp này sang một sandbox từ xa thì bash, terminal giả lập và máy chủ ngôn ngữ đi theo luôn, không phải tách nhánh nhà cung cấp nào. Đó là lý do một lần đổi nhà cung cấp có thể thay đổi cả sản phẩm.

## s06-doi-mo-hinh
> [Manim] Header phần: "Đổi nhà cung cấp mô hình". Chip cam "ctx.llm". Bên trái ba khối tím: "llm-deepseek", "llm-pi-ai", "llm-replay". Bên phải khối cyan "agent-loop" và khối "compaction-basic", nhãn "gọi stream trung lập". Dưới cùng chip vàng "ctx.credentials": cấu hình giữ "tham chiếu", provider giữ "giá trị"; mũi tên vòng nhãn "đổi khóa → áp dụng ở request kế tiếp". Dòng nguồn: "deepseek-harness, docs/capability-seams.md".
Mô hình cũng là một seam. Muốn thêm một nhà cung cấp mô hình, tài liệu kiến trúc chỉ một việc: đăng ký bộ chuyển đổi của nó lên service llm. Bảng seam hiện liệt kê ba bộ chuyển đổi: một cho DeepSeek, một bộ tên pi ai, và một bộ tên replay. Vòng lặp agent và phần nén ngữ cảnh chỉ gọi một dịch vụ stream trung lập, không biết đằng sau là ai. Khóa API cũng tách riêng: cấu hình chỉ giữ tham chiếu tới bí mật, giá trị nằm ở nhà cung cấp. Bên dùng tra khóa ở mỗi lần gọi, nên khóa vừa đổi có hiệu lực ngay ở request kế tiếp.

## s07-ban-do-seam
> [Manim] Header phần: "Bản đồ seam". Icon_doc "capability-seams.md", nhãn nhỏ "sinh tự động". Bốn thanh ngang hiện lần lượt, độ dài theo số: "core 66" (xám), "seam 39" (cyan), "service 22" (tím), "bundle 1" (cam). Chip nhỏ: "đếm tại dsh@841f76d". Sau đó vài chip seam bật cyan: "ctx.web", "ctx.subagents", "ctx.sandbox", "ctx.storage".
Muốn biết dsh có những seam nào, mở file capability seams trong thư mục docs. File này được sinh tự động từ khai báo Cordis, kèm một bước kiểm tra để không sót service. Mỗi service được xếp vào một trong bốn loại: service lõi, seam thay được, điểm ghép bundle, hoặc service đứng riêng. Ở commit tôi đọc, bảng có 66 dòng lõi, 39 seam, 22 service đứng riêng và một bundle. dsh đang ở bản developer preview nên các con số này sẽ còn đổi. Vài seam đáng xem: tìm kiếm web, sandbox, lưu trữ, và subagent, nơi một giao diện che từ agent con mới tinh tới một lượt giao cho Codex hay Claude Code.

## s08-gan-chinh-sach
> [Manim] Header phần: "Gắn chính sách mà không sửa vòng lặp". Khối cyan "agent loop" bên trái, đường cyan đi qua chip cam "ctx.fs". Ba chip sự kiện "fs/*", "tools/*", "telemetry/*" hiện trên đường. Khối tím "fs-observation-policy" cắm vào "fs/*", nhãn "plugin đi kèm". Đường giữa khối tím và agent loop nét đứt có X đỏ, nhãn "không import vòng lặp".
Ngoài việc thay nhà cung cấp, seam còn là chỗ gắn chính sách. Tài liệu kiến trúc gọi đây là sự kiện năng lực, như nhóm sự kiện file, tool hay telemetry. Một plugin lắng nghe các sự kiện đó để thêm chính sách hoặc bộ chuyển đổi, mà không cần import vòng lặp agent. Ví dụ seam hệ thống file có một plugin đi kèm, góp thêm các bước kiểm tra trạng thái file đã quan sát, thông qua cổng sự kiện file. Tool đọc ghi file không phải biết plugin này tồn tại.

## s09-danh-doi
> [Manim] Header phần: "Đánh đổi". Cán cân: bên trái chip xanh lá "đổi provider ở một chỗ", "tool giữ nguyên", "chính sách gắn qua sự kiện"; bên phải chip đỏ "LSP: chỉ 4 thao tác chuẩn hóa", "computer use: không có API hành động chung", "thêm năng lực = thiết kế đủ 3 vai".
Giao diện chung có giá của nó. Seam máy chủ ngôn ngữ chỉ cho đúng bốn thao tác đã chuẩn hóa và không có lối thoát xuống giao thức gốc, nên bản cài đặt nào cũng phải tự dịch về dạng chuẩn. Có seam chấp nhận không có giao diện hành động chung, như điều khiển máy tính: mỗi nhà cung cấp tự mang theo tool của mình. Và mỗi năng lực mới tốn công thiết kế đủ ba vai. Đổi lại, khi đổi nơi chạy hay đổi mô hình, bạn sửa một chỗ thay vì mọi tool.

## s10-viec-lam-ngay
> [Manim] Icon_doc "seams-cua-ban.md" vàng, bảng ba cột điền dần: "tool" | "gọi thẳng vào" | "nếu đổi provider?". Ba dòng: "chạy lệnh", "gọi mô hình", "đọc khóa API". Bên cạnh terminal:
> `$ dsh --profile web --dump-config`
> Cuối cảnh: thẻ video kế tiếp "P2-01 · Agent làm lan man mà không làm xong: giới hạn WIP".
Việc bạn làm được ngay hôm nay: trong repo của mình, liệt kê các tool hay script mà agent dùng để chạy lệnh, gọi mô hình và đọc khóa API. Với mỗi cái, ghi xem nó gọi thẳng vào thứ gì cụ thể, và nếu đổi nhà cung cấp thì phải sửa bao nhiêu chỗ. Chỗ nào phải sửa nhiều nơi là ứng viên để tách thành một giao diện. Nếu đã cài dsh, chạy lệnh dsh với profile web và cờ dump-config, rồi tìm các dòng shell, fs và llm trong cây plugin. Video tiếp theo quay về lý thuyết: vì sao agent làm lan man mà không làm xong, và cách giới hạn số việc đang làm dở.
