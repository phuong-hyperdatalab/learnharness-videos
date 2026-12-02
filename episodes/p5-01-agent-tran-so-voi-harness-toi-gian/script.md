# P5-01 · Dự án 1: chạy agent trần so với harness tối giản

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-01-agent-tran-so-voi-harness-toi-gian/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F4 Thí nghiệm có đo, mở H7 (ngày đầu của dự án, kể theo thời gian), kết E2 (câu hỏi mở, mời bình luận). Hình chủ đạo: biểu đồ cột "số tính năng pass" trên thang 0–4, hai cột "Lần 1: chỉ prompt" và "Lần 2: harness tối giản", dựng dần qua các cảnh; đỉnh cột ghi "?" vì nguồn không công bố số đo; dòng nguồn nhỏ "PRJ01" ở góc dưới.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án, không dịch nguyên văn. Nguồn không đưa số đo kết quả nào; trang dự án nói rõ khoảng thời gian chuẩn bị trong kịch bản bài học chỉ là ví dụ, không phải kết quả đo cố định, nên lời đọc và biểu đồ không nêu con số thời gian hay tỷ lệ hoàn thành (cột để "?"). Thang 0–4 chỉ là số tính năng của lát sản phẩm. Câu "mỗi bên một lần là một quan sát" và câu về cái giá dựng harness là nhận xét của kênh, đọc rõ là cách nhìn của mình.
Bản docs/vi của trang dự án ngắn hơn bản docs/en cùng commit: phần giao thức chạy (hai thư mục tách biệt, không dùng branch, xoá mã tham chiếu trong starter, đặt lại bằng chứng trước lần chạy mạnh, bảng đo) lấy từ docs/en và thư mục projects/project-01 mà trang docs/vi dẫn tới (README và docs/vi tụt sau docs/en, theo ghi chú vai Nguồn). Giữ các sửa chữa đã qua review: "hai thư mục con" thay vì "hai nhánh"; xoá nhật ký phiên nhưng giữ tiêu đề tệp tiến độ; dùng thống nhất "định nghĩa hoàn thành" và "tệp tiến độ"; câu cái giá dựng harness đọc như nhận xét riêng.

Nguồn: PRJ01 (lhe@fe2c4eb) — docs/vi/projects/project-01-baseline-vs-minimal-harness/index.md, docs/en/projects/project-01-baseline-vs-minimal-harness/index.md, projects/project-01/README.md, starter/task-prompt.md, solution/AGENTS.md, solution/CLAUDE.md, solution/init.sh, solution/feature_list.json, solution/claude-progress.md.

## s01-ngay-dau-mot-cau-prompt
> [Manim · Cảnh 1] Nhãn trên cùng "Ngày 1 · Dự án 1". Một thư mục `icon_doc` gần như trống, bên trong chỉ một `icon_doc` "task-prompt.md" mở ra dòng chữ `Build an Electron app that can show documents and answer questions.` Bên phải `icon_agent` (cyan) với hai mũi tên đi ra: "Lần 1: chỉ prompt" (đỏ tint) và "Lần 2: harness tối giản" (tím tint). Cuối cảnh dấu "?" lớn giữa hai mũi tên.
Ngày đầu của dự án thực hành số một. Thư mục gần như trống, chỉ có một file nhiệm vụ với đúng một câu: dựng một ứng dụng Electron hiển thị được tài liệu và trả lời được câu hỏi. Bạn sẽ đưa câu đó cho cùng một agent hai lần, lần sau có thêm một harness tối giản trong repo. Thêm vài file như vậy thì số tính năng chạy được thay đổi bao nhiêu?

## s02-bon-tinh-nang-lam-thuoc-do
> [Manim · Cảnh 2] Khung cửa sổ ứng dụng đơn giản (xanh dương): cột trái "Danh sách tài liệu", panel phải "Hỏi đáp", bên dưới `icon_doc` "thư mục dữ liệu". Bốn ô đánh số sáng lần lượt: 1 "Mở cửa sổ", 2 "Danh sách tài liệu", 3 "Panel câu hỏi", 4 "Thư mục dữ liệu". Cuối cảnh bốn ô thu nhỏ thành trục dọc của biểu đồ cột, vạch 0 đến 4, nhãn trục "số tính năng pass"; hai cột còn trống.
Muốn so sánh thì phải có thước đo. Sản phẩm là vỏ của một ứng dụng kho tri thức, gồm bốn tính năng: mở cửa sổ, danh sách tài liệu bên trái, panel hỏi đáp, và tạo thư mục dữ liệu cục bộ. Mỗi tính năng hoặc chạy được, hoặc không. Vậy mỗi lần chạy cho ra một con số từ không tới bốn. Bản thân tác vụ không khó. Cái khó là làm sao để agent thật sự làm xong nó.

## s03-chi-doi-mot-bien
> [Manim · Cảnh 3] Bảng hai cột "Giữ nguyên" và "Thay đổi". Cột trái hiện lần lượt: `icon_agent` "cùng agent (Claude Code hoặc Codex)", `icon_doc` "cùng prompt: task-prompt.md", `icon_doc` "data/: giữ cả hai hoặc bỏ cả hai", đồng hồ "bấm giờ mỗi lần". Cột phải chỉ một ô tím sáng: "harness". Dòng nguồn nhỏ "PRJ01".
Một thí nghiệm tốt chỉ đổi một biến. Ở đây biến thay đổi là harness, mọi thứ khác giữ nguyên. Cùng một agent, Claude Code hoặc Codex, chọn một và dùng cho cả hai lần. Cùng câu prompt lấy từ file task prompt chấm md. Tài liệu mẫu trong thư mục data thì tùy bạn, giữ ở cả hai lần hoặc bỏ ở cả hai. Nhớ bấm giờ từng lần chạy.

## s04-don-sach-starter
> [Manim · Cảnh 4] Nhóm viền đứt nét "projects/project-01" chia hai thư mục con: trái "starter/" (đỏ tint) với `icon_doc` "task-prompt.md" và một khối xám bị gạch chéo đỏ "src/, package.json, cấu hình, scripts/ · xoá trước khi chạy"; phải "solution/" (tím tint) với các `icon_doc` "AGENTS.md", "CLAUDE.md", "init.sh", "feature_list.json", "claude-progress.md", "docs/".
Khóa học có sẵn thư mục dự án một, chia làm hai thư mục con. Starter là lượt harness yếu, chỉ có file task prompt, không có AGENTS chấm md hay feature list. Solution là cùng lát sản phẩm nhưng đủ file harness. Cái bẫy: starter cũng chứa sẵn mã tham chiếu của ứng dụng. Trước khi chạy, hãy xoá thư mục src, file package chấm json, các file cấu hình và thư mục scripts, để agent phải dựng từ đầu.

## s05-cach-ly-hai-thu-muc
> [Manim · Cảnh 5] Hai thư mục `icon_doc` lớn "p01-baseline/" và "p01-improved/", mỗi lúc chỉ một cái sáng; mũi tên vòng "chạy → lưu kết quả → xoá" rồi sang cái kia. Bên dưới: hai nhánh git "baseline" và "improved" cạnh nhau, `icon_agent` thò mũi tên nét đứt đỏ sang nhánh kia đọc "feature_list.json", dấu X đỏ, nhãn "thí nghiệm bị nhiễm".
Bước chuẩn bị quan trọng nhất là cách ly. Tạo hai thư mục làm việc, ví dụ p01 baseline và p01 improved, và mỗi lúc chỉ để một cái tồn tại. Chạy xong, lưu kết quả, xoá thư mục, rồi mới sang cái kia. Đừng tách hai lần chạy bằng hai branch Git. Agent có toàn quyền với hệ thống file và sẽ lục cả thư mục bên cạnh lẫn branch khác. Lần chạy yếu mà thấy feature list của lần mạnh là thí nghiệm bị nhiễm.

## s06-lan-mot-chi-co-prompt
> [Manim · Cảnh 6] Header phần "Lần 1: chỉ prompt". Terminal title "p01-baseline": `$ claude "Build an Electron app..."`, `# không AGENTS.md, không init script`, `# không tiêu chí chấp nhận`, `$ npm start`. Bên phải ba `icon_doc` vàng lần lượt: "output terminal", "diff chính", "tóm tắt cuối của agent". Chip đỏ: "không sửa tay". Góc phải biểu đồ cột thu nhỏ, cột 1 hiện viền với "?" ở đỉnh.
Lần một, trong thư mục baseline chỉ có câu prompt. Không file hướng dẫn, không script khởi tạo, không tiêu chí chấp nhận. Khi agent dừng, bạn chạy npm start, hoặc lệnh khởi chạy mà agent tạo ra, để xem ứng dụng có lên không. Ghi lại ba thứ: output của terminal, phần diff chính và bản tóm tắt cuối của agent. Luật cứng là không sửa code bằng tay. Ứng dụng không chạy thì ghi đúng như vậy, đó cũng là dữ liệu.

## s07-ba-file-loi
> [Manim · Cảnh 7] Header phần "Lần 2: harness tối giản". Nhóm "p01-improved/" (tím). Ba `icon_doc` lớn hiện trước: "AGENTS.md" (nhãn nhỏ "cấu trúc, lệnh chạy, ranh giới lớp"), "init.sh" (nhãn "npm install → npm run check → npm run build"), "feature_list.json" (vàng, "4 tính năng + trạng thái"). Sau đó ba `icon_doc` nhỏ hơn: "CLAUDE.md", "claude-progress.md", "docs/ (ARCHITECTURE, PRODUCT)".
Lần hai, trong thư mục improved, harness được đặt sẵn trước khi gọi agent. Lõi gồm ba file. AGENTS chấm md mô tả cấu trúc dự án, lệnh khởi chạy và luật ranh giới giữa các lớp của Electron. Init chấm sh kiểm tra dự án build sạch: cài dependency, kiểm tra kiểu, rồi build. Feature list chấm json liệt kê bốn tính năng cùng trạng thái. Bản đầy đủ thêm CLAUDE chấm md, tệp tiến độ claude progress, và thư mục docs chứa đặc tả.

## s08-dinh-nghia-hoan-thanh
> [Manim · Cảnh 8] Khối cyan "Định nghĩa hoàn thành" (ý từ AGENTS.md). Năm dòng tick hiện lần lượt: "npm run check không lỗi", "npm run dev mở được cửa sổ", "feature_list: pass + bằng chứng" (vàng), "đúng ranh giới lớp", "console không lỗi". Mũi tên từ dòng vàng nối sang trục 0–4 của biểu đồ cột, nhãn "đây là thước đo".
Phần đáng giá nhất trong AGENTS là định nghĩa hoàn thành. Một tính năng chỉ được tính là xong khi mã TypeScript biên dịch không lỗi, ứng dụng mở được cửa sổ, feature list ghi trạng thái pass kèm bằng chứng, code tôn trọng ranh giới lớp, và console không báo lỗi khi dùng bình thường. Thước đo từ không tới bốn ở đầu video giờ đã thành luật nằm trong repo, thứ agent đọc được trước khi viết dòng code nào.

## s09-dat-lai-bang-chung
> [Manim · Cảnh 9] Thẻ feature `"id": "window-launch"` với `"status": "pass"` và `"evidence": "npm run dev launches window..."`; nhãn cam "solution ghi sẵn cả 4 là pass". Hiệu ứng tẩy: status thành `"not-started"`, `"evidence": ""`, `"testedAt": ""`, các trường vẫn giữ. Bên cạnh `icon_doc` "claude-progress.md" chỉ còn dòng tiêu đề. Cuối cảnh terminal nhỏ title "p01-improved": `$ ./init.sh`.
Thêm một cái bẫy nữa: bản solution đã ghi sẵn cả bốn tính năng là pass. Trước lần chạy mạnh, đặt mọi trạng thái về chưa bắt đầu, xoá giá trị bằng chứng và thời điểm kiểm thử nhưng giữ nguyên các trường, rồi xoá nhật ký phiên trong tệp tiến độ, chỉ giữ tiêu đề. Không thì agent chẳng còn gì để làm. Rồi chạy cùng prompt như lần một. Khi agent dừng, chạy init chấm sh và ghi kết quả.

## s10-bieu-do-con-trong
> [Manim · Cảnh 10] Biểu đồ cột phóng to giữa màn hình: hai cột "Lần 1" (đỏ tint) và "Lần 2" (tím tint) viền đứt nét, đỉnh mỗi cột ghi "?". Dòng nhỏ "nguồn không công bố số đo · khoảng thời gian trong bài học chỉ là ví dụ". Bên phải bảng năm hàng, hai cột để trống: "Mức hoàn thành", "Thời gian tới lần khởi chạy đầu", "Số lần người can thiệp", "Tính năng còn thiếu khi báo xong", "Báo xong khi chưa chạy?" (đỏ). Dòng nguồn "PRJ01".
Biểu đồ kết quả đang trống. Trang dự án không công bố số đo nào, khoảng thời gian trong bài học chỉ là ví dụ. Ngoài việc ghi tính năng nào mỗi lần làm xong, trang dự án đưa năm thước đo: mức hoàn thành, thời gian tới lần khởi chạy thành công đầu tiên, số lần người phải can thiệp, tính năng còn thiếu khi agent báo xong, và agent có báo xong khi ứng dụng chưa chạy hay không.

## s11-doc-ket-qua-cho-tinh
> [Manim · Cảnh 11] Cán cân hai đĩa: trái "kết quả hỏng / dở dang" (đỏ) đè lên nhãn xanh lá "vẫn là bằng chứng hợp lệ"; phải `icon_doc` "feature_list.json" với nhãn "định nghĩa cái cần đo". Bên dưới biểu đồ cột nhỏ, mỗi cột kèm chú thích "n = 1 lần chạy". Chip tím: "nhận xét của kênh" cạnh dòng cuối.
Đọc kết quả cần tỉnh táo. Đây là thí nghiệm so sánh, không đòi cả hai lần phải ra một ứng dụng dùng được ngay. Kết quả dở dang hay hỏng vẫn là bằng chứng hợp lệ. Feature list định nghĩa cái cần đo, chứ không bắt lần chỉ có prompt phải qua hết. Mỗi bên một lần chạy chỉ là một quan sát. Theo cách nhìn của mình, cái giá là phải bỏ công dựng harness trước khi agent gõ dòng code đầu tiên.

## s12-con-so-cua-ban
> [Manim · Cảnh 12] `icon_doc` "ghi chú so sánh 1–2 trang" cạnh hai `icon_doc` "bản ghi lần 1", "bản ghi lần 2". Biểu đồ cột trở lại, đỉnh cột "Lần 1" nhấp nháy "? / 4". Dòng chữ lớn cuối cảnh: "Lần chỉ có prompt đạt 4/4 thì harness có còn đáng công?" và biểu tượng bình luận.
Bài nộp gồm bản ghi của hai lần chạy và một ghi chú so sánh dài một đến hai trang. Trong repo của bạn, cứ tách tác vụ kế tiếp thành vài tính năng, mỗi cái một ô bằng chứng. Tập sau mổ xẻ chính file feature list đó, từng trường và cách trạng thái chuyển. Câu hỏi để lại: nếu lần chỉ có prompt cũng đạt bốn trên bốn, harness có còn đáng công không? Hãy để lại con số của bạn ở phần bình luận.
