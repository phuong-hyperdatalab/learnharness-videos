# P4-01 · Cài DeepSeek Harness (dsh) trên Windows và macOS

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-01-cai-dsh-windows-macos/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 850 từ đọc). Lệnh trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói lệnh thành lời.

Nguồn: INSTALLER (installer@d421c22), DSH-README (dsh@841f76d), DSH-SAFETY (dsh@841f76d)

## s01-hook
> [Manim] Laptop ở giữa. Lần lượt hiện ba thẻ lỗi đỏ quanh laptop: "Node.js sai phiên bản", "thiếu Git", "dự án nằm trong thư mục OneDrive". Đồng hồ góc phải chạy. Cuối cảnh: ba thẻ mờ đi, hiện khối cyan "dsh" với nhãn "một lệnh".
Bạn muốn thử một AI coding agent mới cho repo của mình. Cả buổi trôi qua, bạn vẫn chưa gõ được câu lệnh đầu tiên cho agent: máy thiếu Git, Node.js sai phiên bản, còn thư mục dự án lại nằm trong OneDrive đang đồng bộ liên tục. Video này đi từ máy trống đến lúc DeepSeek Harness, gọi tắt là dsh, chạy trong trình duyệt, chủ yếu chỉ với một dòng lệnh. Hãy xem từng bước.

## s02-dsh-la-gi
> [Manim] Khối đặc cyan "dsh" ở giữa, xung quanh các chip tím nhỏ "plugin" cắm vào. Nhãn dưới: "everything is a plugin · Cordis". Sau đó hiện dải đỏ ngang: "developer preview: sẽ có thay đổi phá vỡ tương thích". Dòng nguồn: "deepseek-ai/deepseek-harness, README".
DeepSeek Harness là một agent harness mã nguồn mở do DeepSeek phát triển. Nó được xây trên kiến trúc mọi thứ đều là plugin, dựa trên một thư viện tên là Cordis. Video sau trong phần này sẽ mổ xẻ kỹ ý tưởng đó. Điều quan trọng cần biết trước khi cài: dsh đang ở giai đoạn developer preview, thay đổi rất nhanh, và chính nhóm phát triển cảnh báo rằng sẽ có những thay đổi phá vỡ tương thích.
## s03-hai-cach-cai
> [Manim] Hai cột. Trái, nhãn "Cách chính thức": terminal
> `$ npx @deepseek-ai/dsh web`
> kèm chip vàng "cần Node.js trước". Phải, nhãn "Bộ cài khóa học": icon_doc "dsh-installer", các chip "Node.js · pnpm · Git · dsh · Harness Flow · Harness Map" lần lượt rơi vào một hộp tím.
Có hai đường để cài. Đường chính thức trong README của dsh là cài Node.js trước, rồi chạy lệnh n p x tải gói dsh và mở giao diện web. Đường thứ hai, mà kênh dùng cho phần thực hành, là bộ cài dsh-installer. Nó cài một bước trên Windows và macOS, không cần cài Node.js trước. Bộ cài tự đặt một bản Node.js và pnpm riêng, thêm Git nếu máy Windows chưa có, build dsh từ mã nguồn ở một commit đã ghim, rồi cài thêm hai plugin của khóa học là Harness Flow và Harness Map. Đánh đổi: cách chính thức luôn lấy bản mới, còn bộ cài cho mọi người cùng một môi trường đã thử.

## s04-windows
> [Manim] Header phần: "Windows". Terminal tiêu đề "PowerShell":
> `$ irm https://raw.githubusercontent.com/nguyenquocan0101/dsh-installer/main/install-dsh.cmd -OutFile "$env:TEMP\install-dsh.cmd"; & "$env:TEMP\install-dsh.cmd"`
> (tách làm 3 dòng trên hình, mỗi dòng ≤ 48 ký tự). Thanh tiến trình chạy, cuối hiện chữ xanh lá "DONE". Nhãn nhỏ: "khoảng 5–10 phút". Icon thư mục "C:\dsh".
Trên Windows, mở PowerShell bằng cách nhấn phím Windows, gõ chữ PowerShell rồi nhấn Enter. Dán dòng lệnh trên màn hình vào và nhấn Enter. Bạn chờ khoảng năm đến mười phút, đến khi cửa sổ hiện chữ DONE. Nếu không muốn dùng PowerShell, bạn có thể tải file install-dsh chấm cmd về và nhấp đúp. Khi Windows hiện cảnh báo bảo vệ máy tính, bấm More info rồi Run anyway. Mọi thứ được cài vào thư mục dsh ở ổ C. Nếu máy chưa có Git, bộ cài đặt một bản Git riêng vào cùng chỗ đó.

## s05-macos
> [Manim] Header phần: "macOS". Terminal tiêu đề "Terminal":
> `$ curl -fsSL https://raw.githubusercontent.com/nguyenquocan0101/dsh-installer/main/install-dsh.sh | bash`
> (tách 3 dòng). Hộp thoại vàng "Command Line Tools · Install", mũi tên vòng quay lại terminal với nhãn "chạy lại lệnh". Cuối: "DONE" xanh lá, icon thư mục "~/dsh".
Trên macOS, nhấn Command và phím cách, gõ Terminal rồi nhấn Return. Dán dòng lệnh curl trên màn hình và nhấn Return. Lần đầu, macOS có thể hỏi cài Command Line Tools, đây là gói cần cho Git. Bấm Install, chờ xong, rồi chạy lại đúng dòng lệnh đó. Cũng chờ khoảng năm đến mười phút đến khi thấy chữ DONE. Lần này mọi thứ nằm trong thư mục dsh ở thư mục nhà của bạn. Trên cả hai hệ điều hành, bạn không cần quyền quản trị, chỉ cần kết nối Internet và khoảng bốn gigabyte trống.

## s06-chay-lan-dau
> [Manim] Hai icon_doc cạnh nhau: "C:\dsh\run-dsh.cmd" (Windows) và "~/dsh/run-dsh.command" (macOS), mũi tên "nhấp đúp" tới icon trình duyệt xanh dương. Trong trình duyệt: ô nhập vàng "DeepSeek API key", rồi khung chính có nhãn cyan "Harness Flow (mặc định)" và panel phải tím "Harness Map".
Để khởi động, trên Windows bạn nhấp đúp file run-dsh chấm cmd trong thư mục dsh ở ổ C. Trên macOS, nhấp đúp file run-dsh chấm command trong thư mục dsh ở thư mục nhà. Trình duyệt sẽ mở giao diện dsh. Lần đầu, bạn nhập API key DeepSeek của chính mình ngay trên trang đó. Bộ cài không chứa sẵn API key nào. Từ đây, phiên làm việc mới mặc định dùng Harness Flow, còn Harness Map nằm sẵn ở panel bên phải. Muốn dừng dsh, đóng cửa sổ dòng lệnh đang chạy nó, hoặc trên macOS nhấn Control C.

## s07-starter
> [Manim] Icon_doc "harness-tool" trượt vào khung "default-workspace". Bên trong hiện icon_doc "AGENTS.md" màu vàng với ba dòng trống: "cài đặt", "chạy", "kiểm chứng". Chip xám: "chỉ tạo khi cài mới". Chip đường dẫn hai dòng: `C:\dsh\deepseek-harness\default-workspace` và `~/dsh/deepseek-harness/default-workspace`.
Bộ cài còn clone sẵn một dự án khởi đầu tên là harness-tool. Lần đầu mở dsh, dự án này là workspace mặc định. Dự án khởi đầu cố ý không chọn sẵn ngôn ngữ hay framework. Bạn tự chọn công nghệ trong bài thực hành, rồi ghi lại lệnh cài đặt, lệnh chạy và lệnh kiểm chứng vào file AGENTS chấm md. Lưu ý, dsh chỉ tạo workspace mặc định khi cài mới hoàn toàn. Nếu bạn đã dùng dsh trước đó, hãy tự thêm thư mục default-workspace nằm trong thư mục deepseek-harness của bộ cài làm workspace.

## s08-vi-sao-ghim
> [Manim] Bảng 3 hàng chip: "Node.js 24.22.3", "pnpm 11.28.5", "dsh 0.2.3-alpha.3 (commit ghim)", "Harness Flow 8c395eb", "Harness Map 2e2fc4b". Mỗi chip có icon ghim. Bên cạnh: thư mục "workspace" có mũi tên đỏ gạch chéo tới icon đám mây "OneDrive / iCloud". Dòng nguồn: "dsh-installer README".
Vì sao bộ cài lại ghim phiên bản cụ thể của từng thứ? Vì dsh đang thay đổi nhanh. Plugin được ghim theo commit đầy đủ, nên một lần cài mới không âm thầm chạy theo một nhánh đang di chuyển. Bộ cài cũng đặt thư mục workspace trong thư mục cài đặt thay vì thư mục Documents, để dự án không bị OneDrive hay iCloud đồng bộ. Nếu cài hỏng, cửa sổ hiện INSTALL FAILED. Bạn chụp màn hình gửi người hỗ trợ, sửa lỗi, rồi chạy lại. Những bước đã xong sẽ được bỏ qua. Khi cần bản mới hơn, bộ cài cho phép đặt commit khác qua biến môi trường rồi chạy lại. Đánh đổi ở đây: bạn có một môi trường ổn định cho khóa học, nhưng không tự động có bản dsh mới nhất.

## s09-an-toan
> [Manim] Khối cyan "dsh" chạy lệnh, mũi tên tới ba icon: thư mục, chìa khóa, mạng. Dải đỏ: "chưa được kiểm toán bảo mật". Sau đó hiện danh sách 5 dòng tick xanh lá: "quyền tối thiểu", "máy ảo / container / môi trường riêng", "sao lưu file", "không lộ thông tin đăng nhập", "đọc lệnh trước khi cho chạy". Dòng nguồn: "deepseek-harness, SAFETY.md".
Trước khi giao việc thật cho agent, hãy đọc thông báo an toàn của dsh. Đây là phần mềm thử nghiệm, chưa qua kiểm toán bảo mật. Nó có thể chạy mã và lệnh do mô hình sinh ra, nạp plugin bên thứ ba, truy cập mạng, file và thông tin đăng nhập mà bạn cho phép. Sandbox và hộp thoại xin phép giúp giảm rủi ro, nhưng không bảo đảm cô lập. Vì vậy nhóm phát triển khuyên: chạy với quyền tối thiểu, ưu tiên máy ảo, container hoặc một môi trường riêng, giữ bản sao lưu, không đưa thông tin đăng nhập hay dữ liệu nhạy cảm cho nó nếu không chấp nhận rủi ro, và xem kỹ plugin, cấu hình cùng các lệnh được đề xuất trước khi cho chạy.

## s10-viec-lam-ngay
> [Manim] Terminal:
> `$ git status`
> `$ git add -A`
> `$ git commit -m "truoc khi chay agent"`
> Bên cạnh icon_doc "AGENTS.md" vàng, ba dòng điền dần: "cài đặt: ...", "chạy: ...", "kiểm chứng: ...". Cuối cảnh: thẻ video kế tiếp "P0-03 · Repo phải là nguồn sự thật duy nhất của agent".
Việc bạn làm được ngay hôm nay, kể cả khi chưa cài dsh: mở repo của bạn, thêm mọi thay đổi đang dở, kể cả file mới, rồi commit để có điểm quay lại, rồi tạo file AGENTS chấm md ở thư mục gốc. Viết vào đó ba dòng: lệnh cài đặt, lệnh chạy và lệnh kiểm chứng của dự án. Đó cũng là việc dự án khởi đầu của khóa học yêu cầu bạn làm trong bài thực hành, và cả bạn lẫn agent đều đọc được. Nhưng vì sao mọi thứ agent cần lại phải nằm trong repo, chứ không phải trong đầu bạn hay trong tin nhắn chat? Video tiếp theo sẽ trả lời: repo phải là nguồn sự thật duy nhất của agent.
