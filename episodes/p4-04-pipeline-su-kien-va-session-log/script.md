# P4-04 · Pipeline sự kiện và session log: model thấy gì thì phải ghi lại

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-04-pipeline-su-kien-va-session-log/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Lệnh, tên sự kiện và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời.

Nguồn: DSH-ARCH (dsh@841f76d), DSH-EVENTS (dsh@841f76d), DSH-TOOLPIPE (dsh@841f76d), DSH-LIFECYCLE (dsh@841f76d)

## s01-hook
> [Manim] Khối cyan "agent" giữa khung, bên dưới icon_doc "auth.ts" bị gạch đỏ, nhãn đỏ "sửa sai file". Bong bóng vàng của người dùng: "hôm qua nó đã thấy gì?". Bên phải khung chat xanh dương chỉ có 3 dòng tin nhắn; quanh nó hiện mờ dần các chip xám có dấu hỏi: "file hướng dẫn", "kết quả tool", "đoạn chèn từ hook", "bản tóm tắt sau nén". Chip nhỏ góc dưới: "ví dụ giả định".
Sáng nay bạn mở lại phiên làm việc hôm qua. Agent đã sửa nhầm một file, và bạn muốn biết vì sao. Khung chat chỉ cho thấy vài tin nhắn. Còn file hướng dẫn được nạp, kết quả tool, đoạn chèn từ hook, bản tóm tắt sau khi nén ngữ cảnh thì không thấy đâu. Bạn không dựng lại được đúng thứ mô hình đã đọc. DeepSeek Harness, gọi tắt là dsh, đặt ra một luật để tránh chuyện này: mô hình thấy gì thì phải được ghi lại. Hãy xem từng bước.

## s02-buoc-va-luot
> [Manim] Header phần: "Bước và lượt". Một chip cyan "step" gồm hai phần nối nhau: "1 request mô hình" → "các tool nó gọi". Sau đó nhóm đứt nét "turn" bao ba chip step xếp ngang, nhãn dưới: "0 hoặc nhiều step". Mũi tên cuối nhóm nhãn "đóng khi không còn nợ gì". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Trước hết là hai đơn vị thời gian. Một bước, trong tài liệu gọi là step, gồm đúng một request gửi mô hình cộng với các tool mà mô hình gọi trong request đó. Một lượt, gọi là turn, gồm không hoặc nhiều bước. Lượt mở ra trước khi nhận đầu vào đầu tiên, và chỉ đóng khi không còn gì phải trả. Ví dụ mô hình gọi tool thì còn nợ một request nữa để đọc kết quả, nên lượt chưa đóng.

## s03-ba-loai-su-kien
> [Manim] Header phần: "Ba loại sự kiện". Ba cột hiện lần lượt. Cột vàng "session event" với icon_doc và nhãn "sự thật bền, sống qua reload". Cột cyan "agent/*" với icon_agent và nhãn "quan sát, chặn việc đang chạy". Cột tím "capability" với ba chip "fs/*", "tools/*", "telemetry/*", nhãn "gắn chính sách vào seam". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Mọi thứ trong dsh đi qua sự kiện, và sự kiện chia ba loại. Loại thứ nhất là sự kiện session: những sự thật bền, được nối vào log và phải sống qua lần tải lại. Loại thứ hai là sự kiện agent: dùng để quan sát hoặc chặn công việc đang chạy, như hàng đợi, trạng thái, request. Loại thứ ba là sự kiện năng lực, nơi gắn chính sách cho file, tool hay telemetry mà không phải import vòng lặp agent.

## s04-mot-buoc-trong-log
> [Manim] Header phần: "Một bước trong log". Cột dọc bên trái là log vàng, từng dòng chip được nối vào từ trên xuống, khớp lời đọc: "turn/start", "step/start", "system/message", "user/message", "request/header", "assistant/message", "tool/call", "tool/result", "step/end", "turn/end". Bên phải khối cyan "deriveMessages()" với mũi tên từ log sang, ra chip "lịch sử gửi mô hình", nhãn "đóng băng".
Giờ hãy theo một bước. Log ghi mở lượt, rồi mở bước. Các cập nhật system prompt, tin nhắn của người dùng, phần đầu request đều được ghi vào log trước. Chỉ sau đó vòng lặp mới dựng lịch sử gửi mô hình, và nó dựng từ chính log này rồi đóng băng lại. Mô hình trả lời, log ghi tin nhắn của trợ lý. Mỗi lời gọi tool và kết quả của nó cũng thành một dòng. Cuối cùng là đóng bước và đóng lượt. Thứ tự ở đây quan trọng: ghi trước, dựng request sau.

## s05-waterfall
> [Manim] Header phần: "Waterfall: chặn mà không sửa vòng lặp". Chuỗi ba khối tím listener nối nhau bằng mũi tên nhãn "next()". Chip cyan "agent/pre-step" đi vào đầu chuỗi; ra ba nhánh: xanh lá "nhận", vàng "viết lại", đỏ "từ chối". Bên dưới khối tím "compaction-basic" cắm vào chuỗi, nhãn "đo áp lực ngữ cảnh". Chip nhỏ cuối cảnh: "112 sự kiện · đếm tại dsh@841f76d".
Nhiều sự kiện agent là dạng waterfall. Các listener nối thành chuỗi, mỗi listener phải gọi hàm next để chuyển tiếp cho listener sau. Ví dụ sự kiện trước bước cho phép một plugin nhận, viết lại hoặc từ chối các tin nhắn sắp gửi. Plugin nén ngữ cảnh dùng chính điểm này để đo áp lực ngữ cảnh. Riêng sự kiện lúc lượt sắp dừng là dạng nối tiếp, không có next. Muốn biết ai phát và ai nghe sự kiện nào, mở bảng producer và consumer trong thư mục docs. Bảng sinh tự động, ở commit tôi đọc có 112 sự kiện. dsh đang là developer preview, nên con số này sẽ còn đổi.

## s06-pipeline-tool
> [Manim] Header phần: "Đường đi của một lời gọi tool". Luồng dọc từ trên xuống, chấm cyan chạy theo: chip vàng "tool/call" nhãn "ghi trước khi chạy" → khối tím "tools/pre-execute" nhãn "hook, quyền, sandbox" → khối tím "guards" → khối tím "tools/execute" nhãn "timeout, retry, metrics" → khối xanh dương "thân tool" → khối tím "tools/post-execute" nhãn "nhận, chặn, thay, thêm ngữ cảnh" → chip vàng "tool/result" nhãn "kết quả duy nhất mô hình thấy". Nhánh đỏ từ pre-execute: "từ chối → bỏ qua thân tool". Dòng nguồn: "deepseek-harness, docs/tool-execution-pipeline.md".
Lời gọi tool có đường đi riêng. Đầu tiên lời gọi được ghi vào log, trước khi chạy. Sau đó là ba waterfall nối nhau. Waterfall trước khi chạy là chỗ cho hook, quyền và sandbox. Nó có thể cho qua, từ chối, hoặc hỏi người dùng. Nếu không có ai trả lời được, câu trả lời mặc định là từ chối. Tiếp theo là các guard, rồi waterfall bọc quanh lần chạy, chỗ của timeout, thử lại và đo đạc. Sau khi tool chạy xong, waterfall hậu kỳ có thể nhận, chặn, thay kết quả hoặc thêm ngữ cảnh. Cuối cùng chỉ một kết quả được ghi vào log, và đó là thứ duy nhất mô hình thấy.

## s07-model-thay-la-da-ghi
> [Manim] Header phần: "Model thấy gì thì phải ghi lại". Câu lớn giữa khung: "Model-visible means logged". Bên dưới ba dòng hiện lần lượt, mỗi dòng có dấu tích xanh lá: "đầu vào mới → sự kiện session mới", "sửa nội dung → projection thuần", "agent.inject() → request kế tiếp". Sau đó hai chip: xanh lá "assistant/message: lưu đúng stream" và vàng "assistant/attempt: lần thử hỏng, không vào lịch sử".
Đây là luật trung tâm của tập này. Tài liệu kiến trúc viết rằng mọi request gửi mô hình phải dựng lại được từ log. Hệ quả thứ nhất: muốn đưa một loại đầu vào mới cho mô hình thấy, bạn phải định nghĩa sự kiện session cho nó. Hệ quả thứ hai: plugin muốn sửa nội dung tin nhắn có sẵn phải đăng ký một phép chiếu thuần, để người đọc log về sau áp lại đúng phép đó. Ngay cả câu trả lời của mô hình cũng được lưu kèm đúng luồng stream đã sinh ra nó. Các lần thử thất bại, bị hủy hay phải thử lại được giữ riêng, không lọt vào lịch sử gửi mô hình.

## s08-mot-log-nhieu-cong-dung
> [Manim] Header phần: "Một log, nhiều công dụng". Trụ xanh lá "session log" ở giữa, nhãn "append-only". Năm mũi tên tỏa ra năm chip: "fork", "resume", "transcript", "telemetry", "lưu trữ". Một mũi tên nét đứt cyan riêng từ "agent/assistant-stream" sang icon trình duyệt, nhãn "UI trực tiếp". Dưới trụ hai icon_doc: "session.jsonl" và "session.v1.jsonl", nhãn "không đổi tên, không xóa".
Vì mọi thứ nằm trong một log chỉ nối thêm, rất nhiều tính năng đọc từ cùng một chỗ. Tách nhánh phiên, mở lại phiên, bản ghi hội thoại, telemetry và lưu trữ đều suy ra từ log. Giao diện trực tiếp thì nghe một luồng stream riêng, tạm thời. Tài liệu dặn người viết SDK: cần dữ liệu để phát lại thì đọc sự kiện session, đừng đọc luồng trực tiếp. Trên đĩa, log là file JSONL, mỗi phiên bản định dạng một file riêng. Khi nâng định dạng, dsh ghi một file mới bên cạnh và không bao giờ đổi tên hay xóa file cũ.

## s09-danh-doi
> [Manim] Header phần: "Đánh đổi". Cán cân: bên trái chip xanh lá "dựng lại mọi request", "fork, resume, transcript chung một nguồn", "chính sách gắn qua sự kiện"; bên phải chip đỏ "đầu vào mới phải thiết kế sự kiện", "listener quên next()", "mất tiến trình đột ngột: không còn lần thử dở".
Luật này có giá. Mỗi khi muốn cho mô hình thấy thêm một thứ, bạn phải thiết kế sự kiện, không thể nhét thẳng vào prompt. Listener của waterfall phải nhớ chuyển tiếp, nếu không các listener phía sau sẽ không chạy. Và tài liệu nói rõ: nếu tiến trình chết đột ngột trước khi một lần gọi mô hình kết thúc, lần thử dở đó không để lại dấu vết. Đổi lại, khi agent làm sai, bạn mở log và thấy đúng những gì nó đã đọc.

## s10-viec-lam-ngay
> [Manim] Icon_doc "nhung-gi-model-thay.md" vàng, bảng ba cột điền dần: "đầu vào" | "ai thêm vào" | "có trong log?". Bốn dòng: "file hướng dẫn", "kết quả tool", "đoạn chèn từ hook", "tóm tắt sau nén"; cột cuối hiện lần lượt tích xanh lá hoặc X đỏ. Cuối cảnh: thẻ video kế tiếp "P5-03 · Dự án 3: giữ liên tục qua nhiều phiên".
Việc bạn làm được ngay hôm nay: trong repo của mình, liệt kê mọi thứ đi vào ngữ cảnh của agent. File hướng dẫn, kết quả tool, đoạn chèn từ hook, bản tóm tắt sau khi nén. Với mỗi dòng, ghi xem ai thêm nó vào, và nó có được ghi lại ở đâu không. Rồi chọn một lần agent làm sai gần đây, thử dựng lại đúng thứ nó đã đọc. Dòng nào không dựng lại được là chỗ cần thêm log. Video tiếp theo là dự án thực hành thứ ba: giữ cho agent làm việc liên tục qua nhiều phiên.
