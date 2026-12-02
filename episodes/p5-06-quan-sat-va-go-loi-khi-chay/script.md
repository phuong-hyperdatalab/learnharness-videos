# P5-06 · Dự án 6: quan sát và gỡ lỗi khi chạy

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-06-quan-sat-va-go-loi-khi-chay/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F8 Phóng sự, mở H2 (trích một câu trong README dự án 6), kết E5 (cây quyết định ba nhánh). Hình chủ đạo: dòng thời gian ngang chạy dọc đáy khung với sáu mốc "báo động · đọc log · lần mã · máy quét · sửa · kiểm lại"; mốc đang kể viền cyan, mốc đã qua mờ đi; trích dẫn ngắn đặt trong khung viền trắng; số liệu kèm dòng nguồn xám ở góc dưới trái. Sự cố không có ngày thật nên các mốc ghi theo thứ tự, không ghi ngày.
Độ dài mục tiêu khoảng 6 phút (khoảng 870 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án và thư mục projects/project-06, không dịch nguyên văn. Sự cố là tình huống giả định, lời đọc nói rõ, nhưng mọi bước trong đó dựng trên mã thật ở HEAD: solution/src/services/document-service.ts (hàm deleteDocument gỡ metadata, ghi rỗng content/<id>.txt, không đụng index-meta.json và chunks/), indexing-service.ts (getAllChunks đọc mọi mục trong index-meta.json), qa-service.ts (chọn tối đa 2 đoạn, tên tài liệu thiếu thì ghi "Unknown Document", log DEBUG "Citation matched" có documentId, log INFO "Answer generated" có citationCount), logger.ts (mức mặc định DEBUG, đổi bằng LOG_LEVEL), scripts/cleanup-scanner.sh (năm phép kiểm; với sự cố này Check 1 ORPHANED và Check 5 STALE báo, Check 2 im vì index-meta.json còn mục; ba bước khuyến nghị khi có lỗi). Bản sửa tận gốc (cho thao tác xoá dọn cả chỉ mục) là đề xuất của kênh, nguồn không có; lời đọc nói rõ. Số liệu 15/15 tính năng pass và rubric 5.0/5 lấy từ solution/quality-document.md và evaluator-rubric.md; benchmark.sh không có bước xoá tài liệu. Các mốc giờ 2026-03-30 trong claude-progress.md là nhật ký mẫu, lời đọc không nhắc. Cây quyết định: hai nhánh đầu từ README dự án (build hỏng thì sửa lỗi TypeScript/Vite in ra trước; cửa sổ trắng không lỗi build thường do môi trường hiển thị Electron; báo lỗi kèm output terminal, phiên bản OS và Node), nhánh ba từ docs/RELIABILITY.md và AGENTS.md của solution.

Nguồn: PRJ06 (lhe@fe2c4eb) — docs/vi/projects/project-06-runtime-observability-and-debugging/index.md, docs/en/projects/project-06-runtime-observability-and-debugging/index.md, projects/project-06/README.md, starter/AGENTS.md, solution/AGENTS.md, solution/docs/RELIABILITY.md, solution/quality-document.md, solution/evaluator-rubric.md, solution/clean-state-checklist.md, solution/scripts/cleanup-scanner.sh, solution/scripts/benchmark.sh, solution/src/services/document-service.ts, solution/src/services/indexing-service.ts, solution/src/services/qa-service.ts, solution/src/services/logger.ts.

## s01-khoang-trong-quanh-ma
> [Manim · Cảnh 1] Khung trích dẫn viền trắng giữa màn hình, chữ trắng: "The gap is the operating system around the code." Dưới khung, dòng cyan nhỏ: "README · Dự án 06 · Learn Harness Engineering". Sau đó khung trích thu nhỏ lên góc trên; dòng thời gian ngang hiện ở đáy khung với sáu mốc xám "báo động · đọc log · lần mã · máy quét · sửa · kiểm lại". Nhãn góc dưới trái: "sự cố giả định, dựng trên mã thật".
Khoảng trống nằm ở hệ thống vận hành bao quanh mã. README của dự án sáu trong khóa Learn Harness Engineering dùng câu đó để tả bài capstone. Sản phẩm đã gần đủ tính năng, thứ còn thiếu là lớp giúp ta nhìn thấy nó chạy. Video này kể một sự cố giả định nhưng dựng trên mã thật của dự án, từ lúc báo động đến lúc sửa xong, để xem lớp quan sát ấy làm việc ra sao.

## s02-hai-thu-muc-mot-san-pham
> [Manim · Cảnh 2] Nhóm viền đứt nét "projects/project-06" chia hai thư mục. Trái "starter/" (đỏ tint): một `icon_doc` "AGENTS.md" và bốn ô trống gạch đỏ "feature_list.json", "session-handoff.md", "clean-state-checklist.md", "scripts/". Phải "solution/" (tím tint): các `icon_doc` "AGENTS.md", "CLAUDE.md", "feature_list.json", "session-handoff.md", "clean-state-checklist.md", "docs/RELIABILITY.md", "benchmark.sh", "cleanup-scanner.sh". Trên cùng một hàng năm thẻ xanh dương: "nhập tài liệu", "chỉ mục", "hỏi đáp có trích dẫn", "quan sát khi chạy", "repo khởi động lại được".
Bối cảnh trước. Dự án sáu gom năm dự án trước thành một sản phẩm: nhập tài liệu, đánh chỉ mục, hỏi đáp có trích dẫn, quan sát khi chạy, và repo đọc được, khởi động lại được. Thư mục starter có gần đủ sản phẩm, nhưng harness cố ý để yếu, chỉ một file AGENTS cơ bản. Thư mục solution có thêm feature list, thư bàn giao, checklist trạng thái sạch, tài liệu độ tin cậy, cùng hai script đo hiệu năng và quét dữ liệu cũ.

## s03-cau-tra-loi-khong-ten
> [Manim · Cảnh 3] Mốc "báo động" trên dòng thời gian viền cyan. Khối xanh dương "cửa sổ ứng dụng": danh sách ba `icon_doc` "design-notes.md", "meeting-summary.txt", "retrieval-plan.md"; "meeting-summary.txt" bị gạch đỏ rồi biến mất. Bên dưới, ô hỏi vàng "Cuộc họp đã chốt gì?" và ô trả lời có hai dòng trích dẫn; một dòng đổi đỏ: "nguồn: Unknown Document". Góc phải nhãn xanh lá "không có lỗi nào bật lên". Nhãn góc dưới trái: "tình huống giả định".
Mốc đầu tiên là báo động. Trong tình huống giả định của ta, người dùng xoá file tóm tắt cuộc họp khỏi danh sách tài liệu. Sau đó họ hỏi một câu về cuộc họp ấy. Ứng dụng vẫn trả lời, vẫn kèm trích dẫn, nhưng một nguồn hiện chữ Unknown Document, tức tài liệu không rõ tên. Tài liệu đã xoá mà câu trả lời vẫn lấy chữ từ nó. Không có thông báo lỗi nào, cửa sổ vẫn chạy bình thường.

## s04-dau-vet-trong-log
> [Manim · Cảnh 4] Mốc "đọc log" viền cyan, mốc "báo động" mờ. Khối terminal tiêu đề "log JSON · rút gọn, giả định", ba dòng:
> `{"level":"INFO","message":"Document deleted",...}`
> `{"level":"DEBUG","message":"Citation matched",...}`
> `{"level":"INFO","message":"Answer generated",...}`
> Bên phải khối, các nhãn hiện lần lượt: "documentId" (cyan) nối dòng một với dòng hai bằng mũi tên cyan; "citationCount: 2" cạnh dòng ba; "remainingDocuments" cạnh dòng một. Nhãn nhỏ: "mặc định LOG_LEVEL = DEBUG".
Mốc thứ hai: đọc log. Bản solution ghi mỗi sự kiện thành một dòng JSON, gồm thời điểm, mức log, tên dịch vụ, thông điệp và dữ liệu kèm theo. Mức mặc định là DEBUG, nên mỗi trích dẫn được chọn đều để lại mã tài liệu của nó. Dòng Answer generated cho biết câu trả lời có hai trích dẫn. Lần theo mã tài liệu trong dòng Citation matched, ta gặp đúng mã ấy ở dòng Document deleted ghi trước đó, kèm số tài liệu còn lại.

## s05-xoa-mot-nua
> [Manim · Cảnh 5] Mốc "lần mã" viền cyan. Bốn `icon_doc` xếp hàng ngang: "documents-meta.json" (mục tài liệu bị gạch đỏ, nhãn xanh lá "đã gỡ"), "content/<id>.txt" (nhãn vàng "ghi rỗng, file còn đó"), "index-meta.json" và "chunks/<id>.json" (cả hai viền đỏ, nhãn đỏ "không ai đụng tới"). Mũi tên cyan từ "index-meta.json" sang khối "dịch vụ hỏi đáp · chọn tối đa 2 đoạn", rồi sang ô trích dẫn "Unknown Document".
Mốc thứ ba: lần vào mã. Hàm xoá tài liệu của bản solution gỡ tài liệu khỏi file metadata và ghi rỗng file nội dung. Nhưng nó không đụng tới bảng chỉ mục, cũng không xoá các đoạn đã chia. Khi trả lời, dịch vụ hỏi đáp lấy mọi đoạn có trong bảng chỉ mục, chấm điểm theo từ khoá và chọn tối đa hai đoạn. Đoạn của tài liệu đã xoá vẫn được chọn, và vì metadata không còn tên nó, trích dẫn hiện Unknown Document.

## s06-may-quet-len-tieng
> [Manim · Cảnh 6] Mốc "máy quét" viền cyan. Khối terminal tiêu đề "cleanup-scanner.sh · rút gọn", năm dòng:
> `$ bash scripts/cleanup-scanner.sh`
> `[Check 1] ORPHANED: content/<id>.txt`
> `[Check 2] OK: No dangling chunk files`
> `[Check 5] STALE: Q&A citations ...`
> `Result: ISSUES FOUND (2)`
> Dòng Check 1 và Check 5 tô đỏ; dòng Check 2 tô xanh lá kèm nhãn cam bên phải "im lặng: index-meta.json vẫn còn mục".
Mốc thứ tư: xác nhận bằng máy quét. Script quét dữ liệu cũ đối chiếu thư mục dữ liệu với metadata qua năm phép kiểm. Ở sự cố này, hai phép kiểm sẽ báo. File nội dung bị ghi rỗng nhưng vẫn nằm đó, nên bị gắn cờ mồ côi. Lịch sử hỏi đáp có trích dẫn trỏ tới tài liệu đã xoá, nên bị gắn cờ cũ. Riêng phép kiểm đoạn treo lại im lặng, vì bảng chỉ mục vẫn giữ mục của tài liệu ấy.

## s07-reset-va-nhap-lai
> [Manim · Cảnh 7] Mốc "sửa" rồi "kiểm lại" lần lượt viền cyan. Ba thẻ đánh số hiện theo thứ tự: "1 · nút Reset: xoá thư mục dữ liệu", "2 · nhập lại data/sample-documents/", "3 · chạy lại máy quét". Thẻ thứ ba đổi xanh lá "CLEAN". Bên cạnh, khối vàng tint "mất cả lịch sử hỏi đáp và phản hồi". Dưới cùng, khối tím tint nét đứt "sửa tận gốc: thao tác xoá dọn cả chỉ mục" kèm nhãn xám "đề xuất của kênh, nguồn chưa có".
Mốc thứ năm: sửa. Máy quét tự đề xuất ba bước. Bấm nút Reset trong ứng dụng để xoá sạch thư mục dữ liệu, nhập lại tài liệu mẫu từ thư mục data sample documents, rồi chạy lại máy quét cho tới khi báo sạch. Cách này dọn được dữ liệu, nhưng cái giá là mất luôn lịch sử hỏi đáp và phản hồi. Bản sửa tận gốc là cho thao tác xoá dọn cả chỉ mục. Đó là đề xuất của kênh, nguồn chưa có bản sửa này.

## s08-diem-a-van-lot
> [Manim · Cảnh 8] Dòng thời gian thu nhỏ lên trên. Khối xanh lá "quality-document.md" với ba dòng: "15/15 tính năng pass", "rubric tự chấm 5.0/5", "máy quét: không có dữ liệu cũ". Mũi tên trắng sang khối xám "benchmark.sh: nhập · chỉ mục · hỏi · kiểm" và nhãn đỏ "không có bước xoá". Góc phải, khối đỏ tint "starter: không máy quét, không checklist" với `icon_agent` cyan đang nhìn bằng mắt. Dòng nguồn góc dưới trái: "solution/quality-document.md".
Điều đáng ngẫm nằm ở hồ sơ chất lượng của bản solution. Mười lăm trên mười lăm tính năng ở trạng thái pass, rubric tự chấm năm trên năm, máy quét báo không có dữ liệu cũ. Những con số ấy không sai. Nhưng script đo hiệu năng chạy trên tài liệu mẫu và không có bước xoá nào, nên đường đi gây sự cố chưa từng được chạy. Còn với bản starter, không máy quét, không checklist, ta chỉ còn cách quan sát bằng mắt.

## s09-go-tung-thanh-phan
> [Manim · Cảnh 9] Ba khối tím tint xếp dọc: "log JSON có cấu trúc → dấu vết", "máy quét → phép thử lặp lại được", "checklist trạng thái sạch → nhắc chạy trước khi kết phiên". Sau đó khối "máy quét" bị nhấc ra và mờ đi, nhãn cam "ablation: gỡ từng thành phần"; dòng thời gian bên dưới chỉ còn hai mốc sáng "báo động" và "đọc log", các mốc sau xám.
Bài học khái quát: lớp quan sát phải có sẵn trong harness trước khi sự cố xảy ra. Log có cấu trúc cho ta dấu vết. Máy quét cho ta một phép thử lặp lại được. Checklist trạng thái sạch nhắc agent chạy cả hai trước khi kết phiên. Trang dự án còn gợi ý thí nghiệm ablation: gỡ từng thành phần harness để xem cái nào thật sự quan trọng. Gỡ máy quét khỏi câu chuyện này, ta chỉ còn một câu trả lời lạ và vài dòng log.

## s10-ba-nhanh-khi-bao-dong
> [Manim · Cảnh 10] Cây quyết định từ gốc vàng "ứng dụng có vấn đề". Ba nhánh mũi tên trắng: (1) "build hỏng" → khối đỏ tint "sửa lỗi TypeScript/Vite in ra trước"; (2) "cửa sổ trắng, không lỗi build" → khối tím tint "thường do môi trường hiển thị Electron · báo lỗi kèm output, OS, Node"; (3) "chạy được, dữ liệu sai" → khối cyan "đọc log theo documentId → cleanup-scanner.sh → sửa". Dòng nguồn góc dưới trái: "README + docs/RELIABILITY.md · Dự án 06".
Áp vào dự án của bạn bằng cây quyết định ba nhánh. Build hỏng thì sửa lỗi TypeScript hay Vite in ra trước. Cửa sổ trắng mà build không lỗi thì theo README, thường do môi trường hiển thị của Electron; báo lỗi nhớ kèm output terminal, phiên bản hệ điều hành và Node. Ứng dụng chạy mà dữ liệu sai thì đọc log theo mã tài liệu, chạy máy quét, rồi mới sửa. Tập sau chạy Harness Flow trên dsh, một quy trình sáu nhóm từ đầu tới cuối.
