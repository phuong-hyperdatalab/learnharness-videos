# P4-08 · Harness Map: nhìn thấy agent đang làm gì

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-08-harness-map-nhin-thay-agent-dang-lam-gi/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F12 (Hỏi đáp), mở H4 (câu hỏi có đáp án), kết E1 (thử thách 15 phút). Độ dài mục tiêu khoảng 6 phút (khoảng 850 từ đọc). Hình chủ đạo: mỗi câu hỏi là một thẻ lớn lật ra câu trả lời, bộ đếm 1/5…5/5 ở góc trên phải (dưới logo kênh). Phiên "mười phút" ở cảnh mở và việc mẫu ở thử thách là ví dụ giả định của kênh. Mọi chi tiết về Map lấy từ README của harness-map ở HEAD; các phiên bản 0.4.0/0.5.0 nhắc trong README chỉ dùng cho tính năng xem trước prompt. Tên trạm giữ đúng nhãn trên giao diện tiếng Việt (Bạn, Model, Memory, Files, Shell, Network, Browser, Agents, Skills, Ngữ cảnh). Đây là tập cuối theo `data/schedule.json`, nên không có tập sau để nhắc.

Nguồn: MAP (map@2e2fc4b)

## s01-muoi-phut-agent-da-lam-gi
> [Manim] Header phần: "Câu hỏi". Giữa khung icon_agent cyan, dưới là đồng hồ nhỏ "10:00" chạy hết. Ba thẻ trắng viền đen hiện lần lượt khớp lời đọc, mỗi thẻ một dấu hỏi: "đụng file nào?", "gọi shell mấy lần?", "ngữ cảnh còn bao nhiêu?". Rồi cả ba thu nhỏ, trượt vào một khung panel tím nhãn "Harness Map". Bộ đếm góc phải hiện "0/5". Góc dưới trái: "ví dụ giả định".
Agent vừa chạy mười phút trong repo của bạn. Nó đã đụng vào những file nào, gọi shell mấy lần, và ngữ cảnh còn trống bao nhiêu? Ba câu đó đều có câu trả lời, dù có câu chỉ là ước lượng, và bạn đọc được trên một panel duy nhất. Hôm nay là năm câu hỏi về agent mà Harness Map trả lời được, cộng thêm một câu nó cố ý không trả lời.

## s02-map-nam-trong-panel-dsh
> [Manim] Header phần: "Harness Map là gì". Khung lớn viền trắng đứt nét nhãn "DeepSeek Harness (dsh)". Bên trong: khung nhập ở dưới có nút xanh dương "Mở Harness Map"; panel bên phải có dấu "+" và mục "Harness Map". Khối tím "plugin harness-map" cắm vào panel phải. Bên ngoài khung, ba khối xám nhỏ "trang web riêng", "iframe", "server riêng", mỗi khối gạch X đỏ. Nhãn nhỏ: "renderer port từ lot-map" và "dành cho dsh 0.2.2-rc.5". Dòng nguồn: "harness-map, README.md".
Harness Map là một plugin cho DeepSeek Harness, gọi tắt là dsh. Nó vẽ hoạt động của agent ngay trong panel của dsh: không trang web riêng, không iframe, không server riêng, và không sửa lõi. Bạn mở bằng nút Mở Harness Map dưới khung nhập, hoặc ở panel bên phải bấm dấu cộng rồi chọn Harness Map. Phần vẽ được chuyển từ bộ vẽ gốc của dự án lot map. README ghi rõ plugin làm cho một bản dsh cụ thể, nâng dsh thì phải kiểm lại.

## s03-cau-1-luc-nay-dang-lam-gi
> [Manim] Header phần: "Câu 1/5". Thẻ lớn trắng "Lúc này agent đang làm gì?" lật sang mặt câu trả lời: một dòng hiện tại gồm năm ô hiện lần lượt "model/tool", "tên file rút gọn", "bước/lượt", "trạng thái", "thời gian". Bên dưới, một trạm tròn xanh dương "Files" có quầng sáng lan ra và vòng đồng hồ quanh nút. Thanh trượt lịch sử xám mờ bị gạch X đỏ. Bộ đếm "1/5". Dòng nguồn: "harness-map, README.md".
Câu một: lúc này agent đang làm gì? Dòng hiện tại ghi model hoặc tool đang chạy, tên file rút gọn, bước và lượt, trạng thái, thời gian. Trên bản đồ, trạm đang chạy có màu xanh dương, quầng sáng lan ra và một vòng đồng hồ quanh nút. Map theo dõi trực tiếp: không có thanh trượt lịch sử, không cú bấm nào làm nó đứng hình. Hoạt động mới nhất nằm trên cùng, lượt đang chạy mang nhãn Đang chạy, hay running nếu giao diện tiếng Anh.

## s04-cau-2-muoi-tram-tron
> [Manim] Header phần: "Câu 2/5". Thẻ lớn "Agent đã chạm vào đâu?" lật ra bản đồ mười trạm tròn xếp vòng: Bạn, Model, Memory, Files, Shell, Network, Browser, Agents, Skills, Ngữ cảnh. Mũi tên trắng có hướng Model → Files nhãn "dispatch", chấm cyan chạy; mũi tên ngược Files → Model nhãn "kết quả". Các trạm chưa có bằng chứng giữ xám. Bên cạnh danh sách, một dòng xám "Khác" nhãn "tool không nhận diện". Bộ đếm "2/5".
Câu hai: agent đã chạm vào những đâu? Bản đồ có mười trạm tròn: Bạn, Model, Memory, Files, Shell, Network, Browser, Agents, Skills và Ngữ cảnh. Mỗi lần gọi tool là một đường có hướng, ví dụ từ Model sang Files, rồi kết quả chạy ngược về Model. Trạm nào chưa có bằng chứng thì giữ màu xám. Tool không nhận diện được thì nằm ở mục Khác trong danh sách, chứ không bị gán bừa cho một trạm.

## s05-loc-danh-sach-theo-tram
> [Manim] Header phần: "Câu 2/5 · lọc". Dưới bản đồ, danh sách 6 dòng monospace (mẫu rút gọn của 16 dòng) với bốn cột: ký hiệu, trạm, thao tác/file, thời gian căn phải. Một dòng "Files  read  app.py  +3" nhấp cyan ở phần "+3". Con trỏ bấm trạm "Shell": viền trạm đổi cyan, danh sách chỉ còn các dòng Shell; bản đồ phía trên vẫn có chấm chạy. Nút "Tất cả" sáng lên khi bỏ lọc. Góc dưới trái: "tên file ví dụ giả định".
Muốn biết riêng Shell đã làm gì, dùng danh sách bên dưới bản đồ. Đó là mười sáu dòng chữ đơn cách: ký hiệu, trạm, tên thao tác hoặc file, và thời gian căn phải. Các lượt thành công liên tiếp ở cùng một trạm được gộp thành dấu cộng kèm số lượt. Bấm một trạm tròn để lọc theo trạm đó, bấm lại hoặc chọn Tất cả để bỏ lọc. Bản đồ phía trên vẫn chạy trực tiếp toàn bộ, chỉ danh sách bị lọc.

## s06-cau-3-vong-ngu-canh
> [Manim] Header phần: "Câu 3/5". Thẻ lớn "Ngữ cảnh đã đầy tới đâu?" lật ra vòng tròn trung tâm, cung cyan đầy dần. Bên cạnh phân số: "projectedTokens ÷ contextWindow" (nhãn nhỏ "fallback: pressureTokens"). Nhãn dưới vòng: "ước lượng context đã dùng". Một thanh "% việc đã xong" xám bị gạch X đỏ. Vòng thứ hai nhỏ hiện "—" nhãn "chưa có dữ liệu". Trạm Memory sáng nhãn "nén / checkpoint". Bộ đếm "3/5".
Câu ba: ngữ cảnh đã đầy tới đâu? Nhìn vòng trung tâm. Nó lấy số token dự kiến mà dsh tính ra, chia cho kích thước cửa sổ ngữ cảnh, và ghi là ước lượng context đã dùng. Con số đó đo độ đầy của cửa sổ, chẳng nói gì về việc đã xong bao nhiêu phần trăm. Chưa có dữ liệu thì vòng hiện dấu gạch. Vừa đổi model thì số liệu có thể lệch một lúc. Còn trạm Memory chỉ sáng khi có bằng chứng nén hoặc checkpoint.

## s07-cau-4-loi-va-thu-lai
> [Manim] Header phần: "Câu 4/5". Thẻ lớn "Có gì hỏng hay đang thử lại?" lật ra năm chấm màu kèm nhãn chữ: xanh dương "đang chạy", xanh lá "hoàn tất", đỏ "lỗi", vàng "hủy", xám "chưa ghi nhận". Trạm "Shell" đổi đỏ có huy hiệu lỗi. Một bước được chia đôi: trái "llm/retry · chờ", phải "llm/retry-started · gửi lại". Dòng "request/context" xám nhãn "metadata, không đếm là request mới". Bộ đếm "4/5".
Câu bốn: có gì hỏng hay đang thử lại không? Trạm lỗi chuyển đỏ và giữ huy hiệu lỗi, còn vàng là bị hủy. Mỗi trạng thái đều có chữ hoặc ký hiệu đi kèm, không chỉ dựa vào màu. Trong cùng một bước, Map tách hai loại retry: retry đang chờ và retry đã gửi lại. Sự kiện đổi route chỉ là metadata, không bị đếm thành request mới. Thêm một lưu ý: số lượt gọi chẳng phải số tác vụ nền đã hoàn thành.

## s08-cau-5-chia-se-man-hinh
> [Manim] Header phần: "Câu 5/5". Thẻ lớn "Bật Map có lộ bí mật không?" lật ra một phễu tím "Host projection". Bên trái vào: sự kiện đầy đủ. Bên phải ra, dấu tích xanh lá: "nhãn thao tác", "tên file rút gọn", "model/provider", "ID băm", "trạng thái, thời gian", "mô tả shell/agent (che một phần)". Rơi xuống dưới phễu, gạch X đỏ: "đường dẫn đầy đủ", "lệnh shell thô", "nội dung file/kết quả". Dòng Bạn hiện ô "prompt ≤ 600 ký tự · che một số mẫu secret". Cảnh báo vàng: "tên file, tên model vẫn có thể lộ dự án". Bộ đếm "5/5".
Câu năm: chia sẻ màn hình Map có lộ bí mật không? Map rút gọn sự kiện: giữ nhãn thao tác, tên file rút gọn, model, ID băm, trạng thái, thời gian; bỏ đường dẫn đầy đủ, lệnh shell thô, nội dung file. Dòng Bạn xem trước tối đa sáu trăm ký tự prompt; mô tả việc của shell hay agent con cũng hiện, có giới hạn. Cả hai che mẫu bí mật phổ biến, không bảo đảm bắt hết. Tên file, tên model vẫn có thể lộ dự án.

## s09-cau-map-khong-tra-loi
> [Manim] Header phần: "Tổng kết". Năm thẻ nhỏ đã lật xếp quanh icon_agent cyan, mỗi thẻ nối bằng mũi tên trắng tới đúng thành phần của Map: "1 dòng hiện tại", "2 mười trạm + danh sách", "3 vòng ngữ cảnh", "4 màu đỏ + retry", "5 lớp rút gọn". Rồi một thẻ thứ sáu đỏ hiện ở giữa: "Vì sao agent quyết định vậy?" gạch X đỏ. Mũi tên Model → request tiếp theo nhãn "thứ tự ghi nhận ≠ nguyên nhân". Dòng nguồn: "harness-map, README.md".
Ghép năm câu lại. Dòng hiện tại: đang làm gì. Mười trạm và danh sách: đã chạm đâu. Vòng trung tâm: ngữ cảnh. Màu đỏ và retry: sự cố. Lớp rút gọn: cái gì được hiện. Còn một câu Map cố ý không trả lời: vì sao agent quyết định vậy. Mũi tên sang request tiếp theo chỉ là thứ tự ghi nhận, không chứng minh một tool cụ thể gây ra quyết định sau. Map chỉ vẽ sự kiện đã ghi, không đọc suy nghĩ của mô hình.

## s10-thu-thach-nam-cau-tra-loi
> [Manim] Header phần: "Thử thách 15 phút". Đồng hồ cyan "15:00" góc phải đếm ngược. Khung terminal title "thư mục local: kiểm tra trước khi dùng", các dòng:
> `$ npm install --ignore-scripts`
> `$ npm run check`
> `# rồi khởi động lại dsh`
> Nhãn nhỏ cạnh khung terminal: "dsh: developer preview · Map làm cho 0.2.2-rc.5".
> Bên dưới, năm ô trống đánh số 1–5 lần lượt được điền dấu tích xanh lá: "đang làm gì", "chạm trạm nào", "ngữ cảnh", "lỗi / retry", "tên file lộ ra". Góc dưới trái: "việc mẫu: ví dụ giả định".
Thử thách mười lăm phút. dsh vẫn là developer preview; Map làm cho bản 0.2.2-rc.5, bản mới nhất đã đổi client; panel không hiện thì kiểm tra phiên bản dsh trước. Thư mục local thiếu dependency: chạy npm install kèm cờ bỏ qua script, rồi npm run check; cài hoặc cập nhật xong, khởi động lại dsh. Cho agent sửa một hàm nhỏ và chạy test, chỉ nhìn Map, ghi năm câu trả lời, kể cả tên file bạn không muốn ai thấy. Đây là bài kiểm tra cuối khóa.
