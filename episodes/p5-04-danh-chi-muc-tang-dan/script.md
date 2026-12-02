# P5-04 · Dự án 4: đánh chỉ mục tăng dần

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-04-danh-chi-muc-tang-dan/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F3 Debug một lỗi thật, mở H7 (ngày một của dự án), kết E3 (checklist 3 dòng). Hình chủ đạo: khối terminal ngắn chứa log hoặc dòng code thật của dự án; ba thẻ giả thuyết xếp dọc bên phải bị gạch X đỏ dần; nguyên nhân gốc sáng cyan. Thẻ giả thuyết còn sống viền trắng, thẻ bị loại mờ đi.
Độ dài mục tiêu khoảng 6 phút (khoảng 860 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án, README và thư mục projects/project-04, không dịch nguyên văn. Ngày một là tình huống dựng lại theo cách tái hiện mà README đặt ra (nhập tài liệu dài, xem chia đoạn có sai không, tái hiện trước và sau khi sửa); lời đọc nói rõ là dựng lại. Nguồn không đưa số đo thời gian tìm lỗi hay số lần chạy, nên lời đọc không nêu. Bản docs/vi còn câu cũ "chạy hai lần: lần đầu không log, lần hai có công cụ"; docs/en và README đã chuyển sang đối chiếu starter với solution, kịch bản theo docs/en và README. Các con số tự kiểm ở HEAD: ngưỡng 1000 ký tự và độ tin cậy 0.85/0.3 lấy từ code starter; ba tài liệu mẫu dài 1940, 1160, 1639 ký tự (file LF trong repo); retrieval-plan.md chia thành 5 đoạn theo thuật toán chia đoạn của starter. Tổng ký tự bằng 0 trong log ở s05 là suy ra từ code (thêm logger của solution trước khi sửa lỗi), lời đọc nói là suy ra. Chuyện đánh chỉ mục cả lô bỏ qua tài liệu đã có trong index-meta.json và lối đánh chỉ mục một tài liệu ghi đè file đoạn đọc trực tiếp từ starter/src/services/indexing-service.ts.

Nguồn: PRJ04 (lhe@fe2c4eb) — docs/en/projects/project-04-incremental-indexing/index.md, docs/vi/projects/project-04-incremental-indexing/index.md, projects/project-04/README.md, starter/AGENTS.md, starter/src/services/indexing-service.ts, starter/src/services/qa-service.ts, starter/src/renderer/components/DocumentDetail.tsx, solution/AGENTS.md, solution/src/services/logger.ts, solution/src/services/indexing-service.ts, solution/src/services/qa-service.ts, solution/src/main/ipc-handlers.ts, solution/scripts/check-architecture.sh, solution/docs/ARCHITECTURE.md, solution/clean-state-checklist.md.

## s01-ngay-mot-cau-tra-loi-khong-trich-dan
> [Manim · Cảnh 1] Cửa sổ ứng dụng giản lược, nền tối. Trái: ba `icon_doc` "design-notes.md", "meeting-summary.txt", "retrieval-plan.md" hiện lần lượt, nhãn xanh lá "đã đánh chỉ mục". Phải: ô hỏi đáp, câu trả lời hiện ra thành đoạn chữ dài, bên dưới ô "Trích dẫn" trống gạch đỏ và nhãn "độ tin cậy 0.3" màu đỏ. Cuối cảnh, khung chi tiết tài liệu bật ra: "Chunk 0 (0 chars)", "Chunk 1 (0 chars)". Dòng nhỏ góc dưới: "tình huống dựng lại theo README dự án".
Sáng đầu tiên với dự án số bốn, agent mở thư mục starter, nhập ba tài liệu mẫu, đánh chỉ mục, rồi hỏi một câu về kế hoạch truy xuất. Ứng dụng trả lời trơn tru. Nhưng dưới câu trả lời không có trích dẫn nào, độ tin cậy chỉ còn không phẩy ba. Không có dòng lỗi nào. Mở chi tiết tài liệu ra, các đoạn đều ghi không ký tự.

## s02-bai-tap-go-loi-co-cai-san
> [Manim · Cảnh 2] Hai khối cạnh nhau. Trái, đỏ tint "starter": ba dòng "tín hiệu chẩn đoán yếu", "lỗi chia đoạn cài sẵn", "chưa có script kiểm tra kiến trúc". Phải, xanh lá tint "solution": "logger có cấu trúc", "script ranh giới kiến trúc", "chia đoạn đã sửa", "clean-state-checklist.md". Dải tím dưới đáy: "phản hồi runtime + kiểm soát phạm vi + đánh chỉ mục tăng dần".
Cảnh vừa rồi được dựng lại theo cách README dự án bảo tái hiện. Dự án bốn là bài gỡ lỗi cài sẵn. Starter là sản phẩm của dự án ba, tín hiệu chẩn đoán yếu, có một lỗi giấu trong khâu đánh chỉ mục, chưa có script kiểm tra kiến trúc. Bản solution thêm logger có cấu trúc, script canh ranh giới, phần chia đoạn đã sửa và checklist trạng thái sạch. Câu hỏi đặt ra: thiếu tín hiệu runtime, agent mất bao lâu để tìm ra gốc lỗi?

## s03-ba-gia-thuyet
> [Manim · Cảnh 3] Bố cục chủ đạo hiện lần đầu. Bên phải ba thẻ giả thuyết xếp dọc, viền trắng: "1 · chưa đánh chỉ mục", "2 · hỏi đáp so khớp sai", "3 · đoạn được tạo nhưng rỗng". Thẻ 2 nháy cam, nhãn nhỏ "chỗ triệu chứng hiện ra". `icon_agent` cyan bên trái, mũi tên nét đứt từ agent tới thẻ 2, nhãn "sửa chấm điểm?".
Có ba giả thuyết. Một, tài liệu thật ra chưa được đánh chỉ mục. Hai, khâu hỏi đáp so khớp từ khoá sai, nên không chọn được đoạn nào. Ba, đoạn có được tạo ra nhưng bên trong hỏng. Giả thuyết hai hấp dẫn nhất, vì triệu chứng hiện ra ngay ở khâu hỏi đáp. Một agent thiếu bằng chứng có thể lao vào sửa thuật toán chấm điểm. Làm vậy chỉ là vá chỗ đau, trong khi chỗ hỏng nằm ở nơi khác.

## s04-log-tho-cua-starter
> [Manim · Cảnh 4] Terminal title "starter · npm run dev":
> `[IndexingService] chunkDocument called`
> `  for <id>, content length=1639`
> `[IndexingService] chunkDocument produced`
> `  5 chunks for <id>`
> Bên phải thẻ "1 · chưa đánh chỉ mục" bị gạch X đỏ rồi mờ đi; nhãn xanh lá "trạng thái: ready, đã đánh chỉ mục = tổng tài liệu". Dưới terminal dấu hỏi xám lớn: "đoạn chứa gì?".
Lần theo bằng thứ starter có sẵn. Trạng thái đánh chỉ mục báo sẵn sàng, số tài liệu đã đánh chỉ mục bằng tổng số tài liệu. Log của starter chỉ có hai dòng in thô: hàm chia đoạn được gọi với độ dài nội dung bao nhiêu, và tạo ra mấy đoạn. Với kế hoạch truy xuất, đó là năm đoạn. Giả thuyết một bị loại. Nhưng không dòng nào cho biết đoạn chứa gì, nên agent vẫn có thể đoán mò sang giả thuyết hai.

## s05-log-co-cau-truc
> [Manim · Cảnh 5] Terminal title "thêm logger.ts trước khi sửa":
> `{"level":"INFO",`
> ` "service":"IndexingService",`
> ` "message":"chunkDocument complete",`
> ` "data":{"totalChunks":5,"totalChars":0}}`
> Chữ "totalChars":0 sáng đỏ. Bên phải thẻ "2 · hỏi đáp so khớp sai" bị gạch X đỏ; nhãn xám dưới thẻ "QaService: relevantChunks 0". Dòng nhỏ: "giá trị suy ra từ code".
README dặn chỉ sửa lỗi khi đã thấy đủ bằng chứng. Vậy trước hết, thêm logger có cấu trúc của bản solution. Mỗi dòng log là một đối tượng JSON có thời điểm, mức log, tên service, thông điệp và dữ liệu kèm. Khi chia đoạn xong, log ghi cả tổng số đoạn lẫn tổng số ký tự. Suy từ code, ta sẽ thấy năm đoạn với tổng không ký tự. Giả thuyết hai bị loại: lỗi không nằm ở khâu hỏi đáp, vì không còn chữ nào để khớp.

## s06-nguong-mot-nghin-ky-tu
> [Manim · Cảnh 6] Terminal title "starter/src/services/indexing-service.ts":
> `const chunkContent =`
> `  content.length > 1000`
> `    ? ''`
> `    : buffer.trim();`
> Dòng `content.length > 1000` sáng cyan. Thẻ "3 · đoạn được tạo nhưng rỗng" đổi viền cyan, hai thẻ kia đã mờ. Bên dưới ba thanh độ dài tài liệu: "1940", "1160", "1639" vượt vạch đỏ "1000". Nguồn nhỏ: "projects/project-04/starter".
Gốc lỗi nằm trong hàm chia đoạn. Mỗi lần đẩy một đoạn ra, code xét độ dài cả tài liệu. Nếu tài liệu dài hơn một nghìn ký tự, nội dung đoạn bị gán thành chuỗi rỗng. Tài liệu ngắn chạy đúng, nên thử với vài dòng sẽ không bao giờ thấy. Cả ba tài liệu mẫu đều dài hơn ngưỡng này. Lớp harness hỏng ở đây là phản hồi runtime: chương trình chạy mà không phát ra tín hiệu nào về nội dung nó vừa tạo.

## s07-sua-dung-mot-cho
> [Manim · Cảnh 7] Khối tint cyan "indexing-service.ts" ở giữa, dấu gạch đỏ xoá điều kiện, thay bằng "buffer.trim()" xanh lá. Bên cạnh khối "logic chấm điểm" xám, nhãn "không đụng". Dưới cùng hai `icon_doc` nối mũi tên vào nhãn "bằng chứng": "diff code" và "log trước / sau với tài liệu dài". Dấu X đỏ trên nhãn "chỉ báo đã xong".
Bản sửa rất ngắn: bỏ điều kiện đó ở cả hai chỗ đẩy đoạn, đoạn luôn lấy đúng nội dung trong bộ đệm. Phần sửa lỗi gói trong đúng một hàm của service đánh chỉ mục, không đụng logic hỏi đáp. File AGENTS của solution dặn giữ thay đổi trong phạm vi tính năng. README còn đòi tái hiện lỗi bằng tài liệu dài cả trước lẫn sau khi sửa. Lời giải đạt phải có cả code lẫn bằng chứng chẩn đoán, câu báo đã xong là chưa đủ.

## s08-chi-muc-cu-van-rong
> [Manim · Cảnh 8] `icon_doc` vàng "index-meta.json" chứa ba dòng mã tài liệu. Mũi tên "đánh chỉ mục cả lô" đi tới từng dòng rồi bật ra, nhãn "đã có, bỏ qua". Ba hộp đoạn bên dưới vẫn ghi "0 chars" màu đỏ. Nhánh thứ hai: mũi tên cyan "đánh chỉ mục một tài liệu" đi thẳng vào "chunks/<id>.json", ghi đè, hộp đoạn đổi thành có chữ, xanh lá.
Sửa xong code chưa có nghĩa là dữ liệu đã lành. Starter đánh chỉ mục tăng dần: khi chạy cả lô, tài liệu nào đã có tên trong file index meta thì bị bỏ qua. Cách đó tiết kiệm, nhưng ba tài liệu đánh chỉ mục trước khi sửa vẫn giữ nguyên các đoạn rỗng cũ. Bấm đánh chỉ mục cả lô lần nữa không chạm tới chúng. Lối đánh chỉ mục từng tài liệu theo mã thì chia đoạn lại và ghi đè file đoạn của tài liệu đó.

## s09-rao-chan-cho-lan-sau
> [Manim · Cảnh 9] Nhóm viền đứt nét "scripts/check-architecture.sh" chứa ba dòng kiểm: "renderer · không fs, path, os, child_process", "services · không Electron IPC", "services + main · không React". Mũi tên tới hai nhãn: xanh lá "exit 0 · pass", đỏ "exit 1 · vi phạm". Bên phải `icon_doc` "AGENTS.md" với hai mốc: "đầu phiên" và "trước commit".
Phòng ngừa có hai phần. Một là log có cấu trúc, và file AGENTS chỉ sẵn chỗ cần nhìn khi gỡ lỗi: số đoạn và độ dài nội dung, điểm tin cậy và số trích dẫn. Hai là script kiểm tra kiến trúc, canh đúng ranh giới các lớp ghi trong file ARCHITECTURE: giao diện không nhập module lõi của Node như fs hay path, service không dùng Electron IPC, service và tiến trình chính không nhập React. File AGENTS bắt chạy script lúc đầu phiên và trước mỗi commit.

## s10-ba-dong-truoc-khi-commit
> [Manim · Cảnh 10] Xoá sạch, ba dòng checklist hiện lần lượt, mỗi dòng một ô tick xanh lá:
> "1 · Tái hiện bằng tài liệu dài, trước và sau khi sửa"
> "2 · Tài liệu mọi cỡ; không đoạn nào rỗng (GET_CHUNKS)"
> "3 · check-architecture.sh exit 0 trước commit"
> Dòng nhỏ dưới cùng: "README + clean-state-checklist.md · Project 04". Cuối cảnh mũi tên mờ sang phải, nhãn "câu trả lời có dựa trên đoạn được trích?".
Ba dòng để kiểm trước khi commit, gom từ README và checklist trạng thái sạch của dự án. Một, tái hiện lỗi bằng tài liệu dài, cả trước lẫn sau khi sửa. Hai, đánh chỉ mục chạy đúng với tài liệu mọi cỡ, không tài liệu nào còn đoạn rỗng. Ba, script kiểm tra kiến trúc chạy sạch. Khi các đoạn đã có chữ thật, việc tiếp theo là đo xem câu trả lời có bám vào đúng đoạn được trích hay không.
