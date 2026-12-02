# P4-04 · Pipeline sự kiện và session log: model thấy gì thì phải ghi lại

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-04-pipeline-su-kien-va-session-log/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6–7 phút (khoảng 900 từ đọc). Flow F7 (tour mã nguồn theo một luồng), mở H2 (trích dẫn "Model-visible means logged." từ tài liệu kiến trúc dsh), kết E3 (checklist 3 dòng). Hình chủ đạo: một chấm cyan đi từ trái sang phải qua hàng khối "tool/call → tools/pre-execute → guards → tools/execute → tools/post-execute → tool/result" và dừng ở trụ xanh lá "session log"; mỗi chặng phóng to tên sự kiện hoặc hàm của chặng đó. Lời và hình tự soạn, diễn đạt lại tài liệu dsh, không dịch nguyên văn. Tên sự kiện và hàm trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Đã giữ các sửa chữa của review vòng trước: chỉ một số sự kiện là waterfall (sự kiện trước bước và ba sự kiện của tool), ngữ cảnh thêm vào chỉ được ghi sau khi cả lô kết quả tool đã vào log, file định dạng mới chỉ xuất bản khi phiên được mở để ghi (bộ lưu JSONL), "người dùng SDK", nối thuật ngữ waterfall với tập Cordis và "session log tức nhật ký phiên", quên next là chuỗi bị cắt ngang, nhắc developer preview.

Nguồn: DSH-ARCH (dsh@841f76d), DSH-EVENTS (dsh@841f76d), DSH-TOOLPIPE (dsh@841f76d), DSH-LIFECYCLE (dsh@841f76d)

## s01-model-visible-means-logged
> [Manim] Nền than trống. Câu trích trắng đậm gõ ra giữa khung: "Model-visible means logged." Dòng nguồn nhỏ bên dưới: "DeepSeek Harness, docs/architecture.md". Câu dịch cyan hiện dưới câu trích: "mô hình thấy gì, log phải có nấy". Cuối cảnh câu trích thu nhỏ lên góc; hàng sáu khối mờ hiện dần từ trái sang phải "tool/call · tools/pre-execute · guards · tools/execute · tools/post-execute · tool/result", cuối hàng là trụ xanh lá "session log"; chấm cyan đặt ở mép trái.
Model visible means logged. Câu ngắn này nằm trong tài liệu kiến trúc của DeepSeek Harness, gọi tắt là dsh. Ý nó là: thứ gì mô hình được thấy thì phải nằm trong log. Nhưng một lời gọi tool phải qua hook, kiểm tra quyền, sandbox, và kết quả còn có thể bị viết lại. Dấu vết có còn nguyên không? Ta sẽ đi theo đúng một lời gọi như thế, từ lúc mô hình yêu cầu tới dòng cuối cùng trong session log.

## s02-mot-buoc-mot-luot
> [Manim] Header phần: "Điểm xuất phát". Khối cyan "assistant/message" có một ô con viền cyan "lời gọi tool", nhãn nhỏ "ví dụ giả định: đọc một file". Nhóm đứt nét "turn" bao hai khối "step"; nhãn dưới mỗi khối "1 request + các tool nó gọi", nhãn dưới nhóm "0 hoặc nhiều step". Mũi tên cuối nhóm nhãn "đóng khi không còn nợ gì". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Điểm xuất phát là một câu trả lời của mô hình có kèm yêu cầu gọi tool, chẳng hạn đọc một file. Câu trả lời đó thuộc về một bước, tài liệu gọi là step: đúng một request gửi mô hình cộng với các tool mà nó gọi. Các bước gộp thành một lượt, gọi là turn, có thể không có bước nào. Lượt chỉ đóng khi không còn nợ gì. Gọi tool xong thì còn nợ một request để mô hình đọc kết quả, nên lượt này chưa đóng.

## s03-ghi-truoc-khi-chay
> [Manim] Header phần: "Chặng 1 · Ghi trước khi chạy". Chấm cyan chạy từ khối "assistant/message" vào khối tím "ctx.tools.execute()", tên hàm phóng to, bốn nhãn nhỏ quanh khối: "tách lô", "xếp lịch", "hủy", "ghi log". Chấm đi tiếp sang trụ xanh lá "session log": một dòng vàng mới "tool/call" được nối vào, nhãn "ghi trước khi chạy". Nhánh phụ xanh dương nét đứt tới icon trình duyệt, nhãn "thẻ đang chờ trên UI". Dòng nguồn: "deepseek-harness, docs/tool-execution-pipeline.md".
Lời gọi đi vào hàm execute của dịch vụ tools. Hàm này tách lô lời gọi, xếp lịch chạy, lo việc hủy và ghi log. Việc đầu tiên nó làm không phải là chạy tool mà là ghi. Sự kiện tool call được nối vào session log, tức nhật ký phiên, trước khi bất kỳ dòng mã nào của tool chạy. Cùng lúc, giao diện hiện một thẻ đang chờ. Nếu những chặng phía sau có hỏng, log vẫn biết mô hình đã yêu cầu gì.

## s04-cua-truoc-khi-chay
> [Manim] Header phần: "Chặng 2 · tools/pre-execute". Chấm cyan vào khối tím "tools/pre-execute", phóng to nhãn "hooks, permission, sandbox". Bên trong khối, ba listener tím nhỏ nối nhau bằng mũi tên nhãn "next()". Ra ba nhánh: xanh lá "allow", đỏ có dấu X "deny → bỏ qua thân tool", vàng "ask → ctx.approval". Từ nhánh "ask" một mũi tên đỏ: "không ai trả lời → deny". Góc dưới nhỏ, xám: "hooks-claude-code · hooks-codex · auto-review". Dòng nguồn: "deepseek-harness, docs/tool-execution-pipeline.md, docs/event-producer-consumer.md".
Chặng thứ hai là waterfall trước khi chạy. Waterfall là kiểu sự kiện ta đã gặp ở tập về Cordis: các listener nối thành chuỗi, mỗi listener gọi hàm next để chuyển tiếp. Đây là chỗ của hook, quyền và sandbox. Các plugin chạy hook theo kiểu Claude Code hay Codex đều nghe ở đây. Kết quả có thể là cho qua, từ chối, hoặc hỏi người dùng. Không ai trả lời được thì mặc định là từ chối, thân tool bị bỏ qua.

## s05-guard-va-lan-chay-that
> [Manim] Header phần: "Chặng 3 · guards và tools/execute". Chấm cyan đi qua hàng khối tím nhỏ "guards", nhãn "deny hoặc abstain". Rồi vào khối tím lớn "tools/execute" bọc quanh khối xanh dương "thân tool", nhãn "timeout, retry, metrics". Từ thân tool, các dòng vàng nhỏ bay sang trụ "session log": "hook/invoked", "hook/result", "fs/observed", "todo/write". Dòng nguồn: "deepseek-harness, docs/tool-execution-pipeline.md".
Qua được cửa đầu, lời gọi gặp các guard. Mỗi guard chỉ có hai lựa chọn: từ chối, hoặc đứng ngoài. Chính sách nào không được phép bị đổi thứ tự thì đặt ở guard. Sau đó là waterfall thứ hai, bọc quanh lần chạy thật, chỗ dành cho giới hạn thời gian, thử lại và đo đạc. Rồi thân tool mới chạy. Trong lúc chạy, tool có thể tự ghi sự kiện riêng vào log, như hook nào được gọi và trả về gì.

## s06-mot-ket-qua-duy-nhat
> [Manim] Header phần: "Chặng 4 · tools/post-execute". Chấm cyan vào khối tím "tools/post-execute", bốn nhánh nhỏ hiện lần lượt: "accept", "block", "replace", "add context". Tiếp theo khối trắng viền "finalizeContent", rồi khối cyan "tools/result", nhãn "kết quả đóng băng". Trụ "session log" nhận dòng xanh lá "tool/result", nhãn "kết quả duy nhất mô hình thấy". Bên dưới, nhãn xám "cả lô đã có tool/result", rồi một dòng vàng "user/message", nhãn "ngữ cảnh thêm vào". Dòng nguồn: "deepseek-harness, docs/tool-execution-pipeline.md".
Tool chạy xong, kết quả đi vào waterfall thứ ba. Listener ở đây có thể nhận, chặn, thay kết quả, hoặc gắn thêm ngữ cảnh. Bước chốt cuối kiểm nội dung, rồi kết quả đóng băng. Lúc này log mới nhận dòng tool result. Đây là kết quả duy nhất của lời gọi mà mô hình được thấy, dù trên đường đi nó bị viết lại bao nhiêu lần. Ngữ cảnh gắn thêm thì đợi cả lô tool ghi xong kết quả, rồi mới vào log thành tin nhắn riêng.

## s07-lich-su-dung-tu-log
> [Manim] Header phần: "Nơi ghi lại". Trụ "session log" phóng to thành cột dòng từ trên xuống, mỗi dòng hiện khớp lời đọc: "turn/start", "step/start", "user/message", "assistant/message", "tool/call", "tool/result", "step/end", "step/start". Mũi tên từ cột sang khối cyan "deriveMessages()", ra khối "lịch sử gửi mô hình", nhãn "đóng băng". Nhánh đỏ nhỏ bên cạnh: "bước hỏng → ghi bù tool/result còn thiếu". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Giờ nhìn cả bước trong log. Mở lượt, mở bước, tin nhắn người dùng, câu trả lời của mô hình, lời gọi tool, kết quả tool, rồi đóng bước. Vì tool còn nợ một request, vòng lặp mở bước mới. Lịch sử gửi mô hình ở bước này được dựng lại từ chính log, qua hàm derive messages, rồi đóng băng trước khi gửi. Nếu một bước hỏng giữa chừng, vòng lặp ghi bù những kết quả tool còn thiếu, để lời gọi nào cũng có kết quả đi kèm.

## s08-ben-va-tam
> [Manim] Header phần: "Bền và tạm". Hai cột. Cột trái xanh lá, icon_doc, tiêu đề "session event", nhãn "sống qua reload", hai dòng: "assistant/message" và "assistant/attempt" (dòng sau có nhãn nhỏ đỏ "không vào lịch sử"). Cột phải nét đứt cyan, tiêu đề "agent/assistant-stream", nhãn "khung tạm cho UI trực tiếp". Mũi tên từ icon người dùng SDK chỉ vào cột trái, nhãn "phát lại: đọc session/event". Dòng nguồn: "deepseek-harness, docs/agent-lifecycle.md".
Còn câu trả lời của mô hình thì sao? Mỗi lần gọi thành công được ghi thành tin nhắn trợ lý, kèm đúng luồng stream đã sinh ra nó. Lần thử hỏng, bị hủy hay phải thử lại được lưu riêng, không lọt vào lịch sử gửi mô hình. Luồng trực tiếp cho giao diện chỉ là tạm. Tài liệu dặn người dùng SDK: cần dữ liệu để phát lại thì đọc sự kiện session; sự kiện agent chỉ dùng để phối hợp lúc đang chạy.

## s09-mot-log-nhieu-viec
> [Manim] Header phần: "Vì sao chọn đường này". Trụ xanh lá "session log" ở giữa, nhãn "append-only". Năm mũi tên tỏa ra năm nhãn trắng: "fork", "resume", "transcript", "telemetry", "persistence". Dưới trụ hai icon_doc: "session.jsonl" và "session.v1.jsonl", nhãn "không đổi tên, không xóa". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Vì sao ghi kỹ đến vậy? Vì một log chỉ nối thêm phục vụ được nhiều việc. Tách nhánh phiên, mở lại phiên, bản ghi hội thoại, telemetry và lưu trữ đều suy ra từ cùng một nguồn. Khi agent làm sai, bạn mở log và thấy đúng những gì nó đã đọc. Log nằm trong file JSONL. Khi định dạng đã nâng cấp và phiên cũ được mở để ghi tiếp, bộ lưu viết một file mới bên cạnh, và không bao giờ đổi tên hay xóa file cũ.

## s10-cai-gia-cua-luat
> [Manim] Header phần: "Cái giá". Cán cân: bên trái nhãn xanh lá "dựng lại được mọi request", "chính sách gắn qua sự kiện"; bên phải nhãn đỏ "đầu vào mới cần sự kiện session", "quên next() là đứt chuỗi", "mất tiến trình: không còn lần thử dở". Góc dưới nhỏ, xám: "dsh: developer preview". Dòng nguồn: "deepseek-harness, docs/architecture.md".
Luật này có giá. Muốn cho mô hình thấy một loại đầu vào mới, bạn phải định nghĩa sự kiện session cho nó. Plugin muốn sửa tin nhắn có sẵn phải đăng ký một phép chiếu thuần. Listener của waterfall quên gọi next là chuỗi bị cắt ngang. Còn nếu tiến trình chết đột ngột trước khi một lần gọi mô hình kết thúc, luồng của lần thử dở đó không được lưu. dsh đang là developer preview, tên sự kiện còn có thể đổi.

## s11-ba-dong-kiem-tra
> [Manim] Header phần: "Ba dòng kiểm tra". Ba dòng trắng hiện lần lượt, mỗi dòng có ô vuông trống bên trái, lần lượt được tích xanh lá:
> "1. Mọi thứ model thấy đều có một dòng log?"
> "2. Lời gọi tool được ghi trước khi chạy?"
> "3. Kết quả bị hook sửa: log giữ bản model thấy?"
> Cuối cảnh, dòng nhỏ cyan dưới cùng: "Phiên bị ngắt giữa chừng: phiên sau nhặt lại thế nào?"
Mang ba câu hỏi này về harness của bạn. Một: mọi thứ mô hình thấy, kể cả đoạn chèn của hook, có dòng log tương ứng không. Hai: lời gọi tool có được ghi trước khi chạy không. Ba: khi hook sửa kết quả, log có giữ đúng bản mà mô hình nhận được không. Câu nào trả lời không, đó là chỗ cần thêm log. Log đủ như vậy cũng giúp phiên sau nhặt lại một phiên bị ngắt giữa chừng, chuyện của dự án thực hành thứ ba.
