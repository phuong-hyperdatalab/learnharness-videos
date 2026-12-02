# P5-01 · Dự án 1: chạy agent trần so với harness tối giản

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-01-agent-tran-so-voi-harness-toi-gian/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án, không dịch nguyên văn. Nguồn không đưa số đo kết quả nào; trang dự án nói rõ khoảng thời gian chuẩn bị trong kịch bản bài học chỉ là ví dụ, không phải kết quả đo cố định, nên lời đọc không nêu con số thời gian hay tỷ lệ hoàn thành.
Bản docs/vi của trang dự án ngắn hơn bản docs/en cùng commit: phần giao thức chạy (hai thư mục tách biệt, không dùng branch, xoá mã tham chiếu trong starter, đặt lại bằng chứng trước lần chạy mạnh, bảng đo) lấy từ docs/en và thư mục projects/project-01 mà trang docs/vi dẫn tới. Bản vi ghi harness tối giản gồm ba file; bản en và thư mục solution có thêm CLAUDE.md, claude-progress.md và docs/.

Nguồn: PRJ01 (lhe@fe2c4eb) — docs/vi/projects/project-01-baseline-vs-minimal-harness/index.md, docs/en/projects/project-01-baseline-vs-minimal-harness/index.md, projects/project-01/README.md, starter/task-prompt.md, solution/AGENTS.md, solution/CLAUDE.md, solution/init.sh, solution/feature_list.json, solution/claude-progress.md.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ claude "Build an Electron app that..."`, rồi dòng xanh `# Xong! Ứng dụng đã sẵn sàng.` Bên dưới terminal thứ hai title "bạn": `$ npm start`, dòng đỏ `# ?` và dấu X đỏ lớn cạnh `icon_agent`. Dòng nguồn nhỏ: "tình huống giả định".
Bạn giao cho agent đúng một câu: dựng một ứng dụng Electron hiển thị tài liệu và trả lời câu hỏi. Một lúc sau agent báo đã xong. Bạn gõ lệnh npm start, và rồi sao? Cửa sổ có mở không? Danh sách tài liệu ở đâu? Nếu agent nói xong mà ứng dụng chưa chạy, thì lỗi nằm ở mô hình hay ở cách bạn giao việc? Dự án thực hành đầu tiên trả lời bằng một thí nghiệm. Hãy xem từng bước.

## s02-thi-nghiem
> [Manim · Cảnh 2] Khung cửa sổ ứng dụng đơn giản (`icon` trình duyệt, xanh dương): cột trái "Danh sách tài liệu", panel phải "Hỏi đáp", bên dưới `icon_doc` "thư mục dữ liệu". Bốn chip đánh số hiện lần lượt: 1 "Mở cửa sổ", 2 "Danh sách tài liệu", 3 "Panel câu hỏi", 4 "Thư mục dữ liệu". Dưới cùng hai khối: "Lần 1: chỉ prompt" (đỏ tint), "Lần 2: harness tối giản" (tím tint), giữa là `icon_agent` "cùng agent, cùng prompt".
Sản phẩm rất nhỏ: vỏ của một ứng dụng kho tri thức chạy bằng Electron, gồm bốn tính năng: mở cửa sổ, danh sách tài liệu, panel câu hỏi, và tạo thư mục dữ liệu cục bộ. Bản thân tác vụ không khó. Cái khó là cách bạn để agent làm xong nó. Bạn chạy hai lần với cùng một agent, Claude Code hoặc Codex, chọn một và giữ nguyên. Lần đầu chỉ có prompt. Lần hai có một harness tối giản đặt sẵn trong repo. Rồi so sánh.

## s03-repo-mau
> [Manim · Cảnh 3] Nhóm viền đứt nét "projects/project-01". Hai cột: trái "starter/" (đỏ tint) với `icon_doc` "task-prompt.md" và một khối xám gạch chéo đỏ "src/, package.json, scripts/ (xoá trước khi chạy)"; phải "solution/" (tím tint) với các `icon_doc` "AGENTS.md", "CLAUDE.md", "init.sh", "feature_list.json", "claude-progress.md", "docs/". Chip vàng giữa hai cột: "data/: giữ cả hai hoặc bỏ cả hai".
Khóa học có sẵn thư mục dự án một với hai nhánh. Thư mục starter là lượt chạy harness yếu: chỉ có file task-prompt chấm md chứa đúng câu prompt mơ hồ lúc nãy. Có một bẫy nhỏ: starter cũng chứa sẵn mã tham chiếu của ứng dụng. Trước khi chạy, hãy xoá mã nguồn, file package chấm json, các file cấu hình và thư mục scripts, để agent phải dựng từ đầu. Còn tài liệu mẫu trong thư mục data thì tùy bạn, miễn là hai lần chạy giống nhau. Thư mục solution là cùng lát sản phẩm đó, nhưng có đủ file harness.

## s04-tach-thu-muc
> [Manim · Cảnh 4] Hai thư mục `icon_doc` lớn: "p01-baseline/" và "p01-improved/", chỉ một cái sáng tại mỗi thời điểm (mũi tên "chạy → lưu kết quả → xoá" rồi sang cái kia). Bên dưới: hai nhánh git "baseline" và "improved" cạnh nhau, `icon_agent` thò mũi tên nét đứt đỏ sang nhánh kia đọc "feature_list.json", dấu X đỏ, nhãn "thí nghiệm bị nhiễm".
Bước chuẩn bị quan trọng nhất là cách ly. Tạo hai thư mục riêng, ví dụ p01 baseline và p01 improved, và mỗi lúc chỉ có một cái tồn tại. Chạy xong, lưu kết quả, xoá thư mục, rồi mới sang lần kia. Đừng tách hai lần chạy bằng hai branch Git. Coding agent có toàn quyền với hệ thống file, nó sẽ đi xem thư mục bên cạnh và các branch khác. Chỉ cần lần chạy yếu nhìn thấy feature list hay tệp tiến độ của lần chạy mạnh, kết quả so sánh không còn ý nghĩa.

## s05-lan-yeu
> [Manim · Cảnh 5] Header phần: "Lần 1: harness yếu". Terminal title "p01-baseline": `$ claude "Build an Electron app..."`, `# không AGENTS.md, không init script`, `# không tiêu chí chấp nhận`, `$ npm start`. Bên phải ba `icon_doc` vàng lần lượt: "log terminal", "diff chính", "tóm tắt cuối của agent". Chip đỏ: "không sửa tay".
Lần một, trong thư mục baseline chỉ có prompt. Không file hướng dẫn, không script khởi tạo, không tiêu chí chấp nhận. Khởi động agent với đúng câu prompt đó. Khi agent dừng, chạy npm start, hoặc lệnh khởi chạy mà agent đã tạo, để xem ứng dụng có lên không. Ghi lại ba thứ: output của terminal, phần diff chính, và bản tóm tắt cuối cùng của agent. Luật cứng ở đây là không sửa code bằng tay. Nếu ứng dụng không chạy, ghi đúng như vậy. Đó cũng là dữ liệu.

## s06-harness-toi-gian
> [Manim · Cảnh 6] Header phần: "Lần 2: harness tối giản". Nhóm "p01-improved/" (tím). Ba `icon_doc` lớn hiện trước: "AGENTS.md" (nhãn nhỏ "cấu trúc, lệnh chạy, ranh giới lớp"), "init.sh", "feature_list.json" (vàng). Terminal nhỏ title "init.sh": `$ npm install`, `$ npm run check`, `$ npm run build`. Sau đó ba `icon_doc` nhỏ hơn: "CLAUDE.md", "claude-progress.md" (vàng), "docs/".
Lần hai, trong thư mục improved, bạn đặt sẵn harness trước khi gọi agent. Lõi là ba file. File AGENTS chấm md mô tả cấu trúc dự án, lệnh khởi chạy và luật ranh giới giữa các lớp của Electron. Script init chấm sh kiểm tra dự án build sạch: cài dependency, chạy kiểm tra kiểu, rồi build. Và file feature list chấm json liệt kê bốn tính năng cùng trạng thái của chúng. Bản đầy đủ thêm file CLAUDE chấm md để tra nhanh lệnh, tệp tiến độ claude progress, và thư mục docs chứa đặc tả kiến trúc và sản phẩm.

## s07-dinh-nghia-xong
> [Manim · Cảnh 7] Khối cyan "Định nghĩa hoàn thành" (trích ý AGENTS.md). Năm dòng tick hiện lần lượt: "npm run check không lỗi", "npm run dev mở được cửa sổ", "feature_list: pass + bằng chứng" (vàng), "đúng ranh giới lớp", "không lỗi console". Bên phải thẻ feature nhỏ: `"status": "not-started"`, `"evidence": ""`, `"testedAt": ""`, nhãn cam "đặt lại trước khi chạy".
Điểm đáng chú ý trong AGENTS là định nghĩa thế nào là xong. Một tính năng chỉ xong khi kiểm tra kiểu không lỗi, ứng dụng mở được cửa sổ, tính năng có trạng thái pass kèm bằng chứng trong feature list, code tôn trọng ranh giới lớp, và không có lỗi console. Thêm một bẫy nữa: bản solution đã ghi sẵn cả bốn tính năng là pass. Trước lần chạy mạnh, hãy đặt mọi trạng thái về chưa bắt đầu, xoá giá trị bằng chứng nhưng giữ các trường, và xoá nhật ký phiên trong tệp tiến độ. Không thì agent chẳng còn gì để làm. Rồi chạy cùng prompt như lần một, khi agent dừng thì chạy init chấm sh và ghi kết quả.

## s08-do-luong
> [Manim · Cảnh 8] Bảng năm hàng, hai cột "Lần 1" và "Lần 2" để trống: "Mức hoàn thành (xong / một phần / hỏng)", "Thời gian tới lần khởi chạy đầu", "Số lần người can thiệp", "Tính năng còn thiếu khi báo xong", "Báo xong sớm?" (đỏ). Góc dưới `icon_doc` "ghi chú so sánh 1–2 trang".
So sánh bằng gì? Trang dự án đưa năm thước đo. Một, mức hoàn thành: xong, một phần, hay hỏng. Hai, thời gian từ lúc bắt đầu tới lần đầu ứng dụng khởi chạy thành công. Ba, số lần người phải can thiệp để chạy được. Bốn, những tính năng còn thiếu lúc agent tuyên bố xong. Năm, agent có báo xong trong khi ứng dụng vẫn chưa chạy không. Bài nộp gồm bản ghi từng lần chạy và một ghi chú so sánh dài một đến hai trang.

## s09-dien-giai
> [Manim · Cảnh 9] Cán cân hai đĩa: trái "kết quả hỏng / dở dang" (đỏ) đè lên nhãn xanh lá "vẫn là bằng chứng hợp lệ". Phải `icon_doc` "feature_list.json" với nhãn "định nghĩa cái cần đo". Dòng nguồn nhỏ: "PRJ01, khung thí nghiệm".
Cách đọc kết quả cũng quan trọng. Đây là thí nghiệm so sánh, không đòi cả hai lần chạy phải ra một ứng dụng dùng được ngay. Kết quả dở dang hay hỏng vẫn là bằng chứng hợp lệ. Feature list định nghĩa cái cần đo, chứ không bắt lần chạy chỉ có prompt phải qua hết. Bài học nằm ở khoảng cách đo được giữa một prompt mơ hồ và một repo có luật rõ cùng bằng chứng kiểm chứng. Đánh đổi là bạn phải bỏ công viết harness trước khi agent gõ dòng code đầu tiên.

## s10-lam-ngay
> [Manim · Cảnh 10] Terminal title "repo của bạn": `$ cat feature_list.json`, `{"id": "window-launch",`, ` "status": "not-started",`, ` "evidence": ""}`, `# mỗi tính năng: trạng thái + bằng chứng`. Cuối cảnh thẻ video kế: "Feature list là viên gạch nền của harness".
Việc bạn làm được ngay trong repo của mình: chọn tác vụ tiếp theo định giao cho agent, tách nó thành ba hoặc bốn tính năng, và viết một file feature list chấm json, mỗi tính năng có trạng thái chưa bắt đầu và một ô bằng chứng để trống. Thêm vào AGENTS chấm md một mục định nghĩa xong, ghi rõ lệnh nào phải chạy qua. Rồi giao việc và xem agent có điền bằng chứng hay chỉ báo xong. Video tiếp theo đào sâu đúng file đó: vì sao feature list là viên gạch nền của harness.
