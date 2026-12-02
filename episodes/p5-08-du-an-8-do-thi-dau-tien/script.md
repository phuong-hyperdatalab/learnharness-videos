# P5-08 · Dự án 8: đồ thị đầu tiên

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-08-du-an-8-do-thi-dau-tien/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F10 Nhật ký dự án, mở H7 (ngày một của dự án), kết E3 (checklist 3 dòng). Hình chủ đạo: cột lịch phiên ở cạnh trái, mỗi phiên là một thẻ (Ngày 1, phiên 1 · đồ thị tường minh, phiên 2 · song song, phiên 3 · người duyệt); khung "trạng thái repo" bên phải đổi theo từng phiên (state.md, graph.md, ba nhánh git, sơ đồ nút và cạnh lớn dần). Phiên đang kể viền cyan, phiên đã qua mờ đi.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án 8, không dịch nguyên văn. Cuốn nhật ký là tình huống giả định, dựng trên ba thí nghiệm trang dự án đặt ra; lời đọc nói rõ là giả định. Các lựa chọn trong nhật ký (tách xác minh làm hai, chuẩn fan-in "cả hai cùng đạt", cạnh ẩn là đường tra cứu thêm) đều lấy từ ví dụ mà trang dự án gợi ý, nhưng việc "ta chọn" là giả định. Nguồn không có số đo nào (thời gian, token, số cạnh ẩn); lời đọc chỉ nói "ít nhất một cạnh ẩn", "ít nhất hai vòng", "quá một số giờ" (N giờ trong nguồn) và nhắc người xem tự đo. Dự án 8 chỉ có tài liệu, chưa có thư mục mã starter/solution trong repo nguồn. Luật hết giờ: "tự động đánh trả hoặc tự động nâng cấp" (bản en: auto-reject or auto-escalate), lời đọc nói "chuyển lên cấp cao hơn".

Nguồn: PRJ08 (lhe@fe2c4eb) — docs/vi/projects/project-08-graph-engineering-first-graph/index.md, đối chiếu docs/en/projects/project-08-graph-engineering-first-graph/index.md.

## s01-ngay-mot-ba-nhanh-git
> [Manim · Cảnh 1] Bố cục chủ đạo hiện lần đầu. Cạnh trái cột lịch dọc, thẻ đầu "Ngày 1" viền cyan, ba thẻ dưới để trống mờ. Bên phải khung "trạng thái repo": `icon_loop` (cyan maker, cam checker) nhãn "vòng lặp từ Dự án 7". Ba nhánh git mọc ra lần lượt, nhãn monospace: `p08-explicit-graph`, `p08-parallel`, `p08-human-in-the-loop`. Cuối cảnh `icon_doc` vàng `state.md` nhãn "bàn làm việc chung". Dòng nhỏ góc dưới: "nhật ký giả định".
Sáng ngày đầu, repo mới chỉ có vòng lặp maker checker từ dự án bảy, vẫn chạy tốt. Việc đầu tiên của dự án tám rất nhỏ: tạo ba nhánh git, mỗi nhánh cho một thí nghiệm, và một file trạng thái tên là state, làm bàn làm việc chung. Đây là cuốn nhật ký giả định, dựng theo đúng các bước trang dự án đặt ra, kể qua ba phiên làm việc.

## s02-vong-lap-giau-cau-truc
> [Manim · Cảnh 2] Thẻ "Ngày 1" vẫn sáng. Khung phải: `icon_loop` lớn với bốn nhãn quanh vòng "triển khai → xác minh → phản hồi → triển khai". Một khung mờ hình đầu agent bao trọn vòng, nhãn đỏ "mọi quyết định nằm trong ngữ cảnh". Rồi khung mờ tách ra, bốn khối tint hiện lần lượt bên dưới: "nút", "cạnh", "trạng thái dùng chung", "quy tắc định tuyến". Cuối cảnh ba thẻ nhỏ đánh số 1 2 3: "vẽ lại vòng", "thêm song song", "thêm đường lùi + người duyệt".
Mục tiêu nghe đơn giản. Ở dự án bảy, vòng lặp triển khai, xác minh, phản hồi, rồi triển khai tiếp. Mọi quyết định rẽ hướng đều nằm trong cửa sổ ngữ cảnh của một agent duy nhất, nên không ai nhìn thấy chúng. Dự án tám yêu cầu viết cấu trúc đó ra, từng chữ một: nút, cạnh, trạng thái dùng chung và quy tắc định tuyến. Ba thí nghiệm nối tiếp nhau: vẽ lại vòng lặp, thêm nhánh song song, rồi thêm đường lùi và một người duyệt.

## s03-phien-mot-liet-ke-nut-va-canh
> [Manim · Cảnh 3] Thẻ "phiên 1 · đồ thị tường minh" viền cyan, "Ngày 1" mờ. Khung phải: bốn nút hiện lần lượt thành hàng "nghiên cứu", "triển khai", "xác minh", "hợp nhất"; nút agent màu cyan, nút mã xác định màu tím. Cạnh "xác minh" nhấp nháy một bảng nhỏ bốn dòng: "trách nhiệm", "đầu vào", "đầu ra", "agent hay mã?". Rồi mũi tên trắng nối các nút; từ "xác minh" tách hai mũi tên: xanh lá "đạt → hợp nhất", đỏ nét đứt "trượt → triển khai", nhãn "cạnh điều kiện" và "cạnh lùi".
Phiên một, trên nhánh đồ thị tường minh. Mỗi bước của vòng lặp được viết thành một nút. Với mỗi nút ghi bốn điều: trách nhiệm, đầu vào, đầu ra, và nó là agent hay một đoạn mã chạy xác định. Sau đó là các cạnh nối giữa các nút. Hai loại cạnh được đánh dấu riêng. Cạnh điều kiện nói xác minh đạt thì đi đâu, trượt thì đi đâu. Cạnh lùi nói khi thất bại thì trở về nút nào.

## s04-phien-mot-trang-thai-va-luat-re
> [Manim · Cảnh 4] Thẻ "phiên 1" vẫn viền cyan. Khung phải: `icon_doc` vàng `state.md` mở ra bốn trường "yêu cầu", "code", "kết quả test", "kết luận đánh giá", mỗi trường kèm nhãn nhỏ "đọc: …  ghi: …". Bên dưới khối mã ba dòng:
> `if xác minh đạt → nút hợp nhất`
> `if xác minh thất bại → nút triển khai`
> `if triển khai thiếu thông tin → nút nghiên cứu`
> Cuối cảnh ba thứ thu vào một `icon_doc` `graph.md` với ba nhãn "mermaid", "bảng nút + bảng cạnh", "luật định tuyến".
Tiếp theo là trạng thái dùng chung: yêu cầu, code, kết quả test, kết luận đánh giá, kèm ai đọc và ai ghi từng trường. Rồi tới luật rẽ, viết bằng câu nếu thì đơn giản nhất. Nếu xác minh đạt, sang nút hợp nhất. Nếu xác minh thất bại, về nút triển khai. Nếu nút triển khai thiếu thông tin, sang nút nghiên cứu. Cuối phiên, tất cả gom vào file graph: một sơ đồ mermaid, bảng nút, bảng cạnh và các luật rẽ.

## s05-canh-an-lo-ra
> [Manim · Cảnh 5] Thẻ "phiên 1" có thêm vạch đỏ nhỏ "sự cố". Khung phải: đồ thị bốn nút như cảnh 3, chưa có cạnh "triển khai → nghiên cứu". Một vệt mờ xám (ngữ cảnh agent) phủ lên nút "triển khai", bên trong lộ dần một mũi tên nét đứt xám tới "nghiên cứu". Mũi tên đổi sang cyan, nhãn "cạnh ẩn"; một dòng mới trượt vào bảng cạnh của `graph.md`. Dòng nhỏ: "ví dụ giả định · yêu cầu: ít nhất một cạnh ẩn".
Sự cố của phiên một là một phát hiện, chưa phải lỗi code. Vẽ xong, trang dự án bắt tìm ít nhất một cạnh ẩn: đường quyết định chỉ sống trong ngữ cảnh agent, đến người làm cũng không biết. Trong nhật ký giả định này, đó là lúc agent thiếu thông tin và tự đi tra cứu thêm. Đường đó vẫn chạy, nhưng chưa từng được ghi ra. Giờ nó có tên, có mũi tên, có một dòng trong bảng.

## s06-phien-hai-tach-hai-nguoi-xac-minh
> [Manim · Cảnh 6] Thẻ "phiên 2 · song song" viền cyan, "phiên 1" mờ. Khung phải: nút "xác minh" tách đôi (fan-out) thành hai nút cạnh nhau: "test + lint" (tím, mã xác định) và "đánh giá code" (cyan, agent). Mỗi nút nằm trong một khung nhóm đứt nét riêng, nhãn monospace `worktree A`, `worktree B`. `state.md` thêm dòng vàng "tách thành 2 tác vụ con". Giữa hai khung một dấu X đỏ nhỏ trên mũi tên "sửa chung file".
Phiên hai, sang nhánh song song. Trong nhật ký, ta chọn tách bước xác minh thành hai cuộc đánh giá độc lập. Một bên chạy test và lint. Bên kia đọc code, với chỉ dẫn khác hẳn. Đó là fan out: file state ghi việc được tách thành hai tác vụ con, mỗi tác vụ một ngữ cảnh, một nút. Mỗi tác vụ chạy trong một git worktree riêng để hai bên không giẫm lên file của nhau.

## s07-phien-hai-gom-ket-qua-va-do
> [Manim · Cảnh 7] Thẻ "phiên 2" vẫn viền cyan. Khung phải: hai mũi tên từ "test + lint" và "đánh giá code" hội về nút cam "fan-in", hai nhãn câu hỏi "ai gom?", "chuẩn nào?". Hai lựa chọn hiện cạnh nhau: "cả hai đạt" (viền xanh lá, được chọn) và "một bên đạt". Bên dưới bảng ba cột "thời gian đồng hồ", "token", "chất lượng", hai hàng "trước song song", "sau song song", ô để trống với dấu hỏi xám. Dòng nhỏ: "nguồn không đưa số · tự đo".
Fan in khó hơn: ai gom kết quả, theo chuẩn nào? Cả hai cùng đạt, hay một bên đạt là đủ? Nhật ký chọn chuẩn chặt: cả hai cùng đạt mới hợp nhất. Rồi chạy một lần, ghi thời gian đồng hồ, lượng token và chất lượng, trước và sau khi song song. Đây là chỗ đánh đổi lộ ra: thời gian tiết kiệm có thể bị chi phí điều phối ăn mất. Trang dự án không đưa con số, bạn phải tự đo.

## s08-phien-ba-lui-ve-dung-tang
> [Manim · Cảnh 8] Thẻ "phiên 3 · người duyệt" viền cyan, hai phiên trước mờ. Khung phải: đồ thị bốn nút. Nút "xác minh" mở ra ba lối: xanh lá "đạt", đỏ "trượt", cam "đạt một phần". Hai nhãn nhỏ cạnh lối cam: "test xanh", "hiểu sai yêu cầu". Mũi tên cam nét đứt vượt qua "triển khai" (dấu X đỏ mờ trên đường về triển khai) và về thẳng "nghiên cứu", mang theo `icon_doc` nhỏ "phản hồi". `state.md` thêm trường vàng "vấn đề ở tầng: nghiên cứu".
Phiên ba, nhánh có con người, cũng là thí nghiệm quan trọng nhất. Nút xác minh có thêm kết quả thứ ba: đạt một phần. Ví dụ test đều xanh, nhưng đánh giá code thấy yêu cầu bị hiểu sai. Khi đó không đánh trả cả gói về nút triển khai. Cạnh quay lại có điều kiện mang phản hồi cụ thể về đúng nút gây ra vấn đề, ở đây là nút nghiên cứu. Vì vậy file state phải ghi vấn đề nằm ở tầng nào.

## s09-phien-ba-nguoi-duyet-dung-do-thi
> [Manim · Cảnh 9] Thẻ "phiên 3" vẫn viền cyan. Khung phải: nút vàng hình người "duyệt" chen vào trước "hợp nhất"; luồng chấm cyan chạy tới đó thì đứng lại, nhãn "dừng". `state.md` hiện hai ô "phê duyệt" / "đánh trả". Đồng hồ nhỏ cạnh nút, nhãn "quá N giờ → tự đánh trả hoặc chuyển lên cấp trên". Rồi khung yêu cầu duyệt bốn dòng: "chuyện gì xảy ra", "đã đổi gì", "vì sao cần người", "mỗi lựa chọn dẫn tới đâu". Cuối cảnh hai vòng tròn số 1 2 nhãn "ít nhất 2 vòng", mỗi vòng một dấu so sánh "người ↔ nút xác minh".
Rồi thêm một nút người trước nút hợp nhất. Tới đây đồ thị dừng hẳn, chờ ta ghi phê duyệt hoặc đánh trả vào file state. Có thể kèm luật hết giờ: quá một số giờ im lặng thì tự đánh trả, hoặc chuyển lên cấp cao hơn. Yêu cầu duyệt phải nói rõ chuyện gì xảy ra, đã đổi gì, vì sao cần người, mỗi lựa chọn dẫn tới đâu. Ta chạy ít nhất hai vòng, tự tay quyết, rồi so với nút xác minh.

## s10-nhin-lai-vong-thanh-do-thi
> [Manim · Cảnh 10] Cột lịch trái: cả bốn thẻ sáng lại cùng lúc. Khung phải "trạng thái repo" cuối cùng: `icon_doc` `graph.md`, `icon_doc` vàng `state.md`, ba nhánh git. Bên dưới, `icon_loop` nhỏ bên trái, mũi tên trắng "đủ phức tạp" chỉ sang đồ thị đầy đủ (nghiên cứu, triển khai, hai nút xác minh, người duyệt, hợp nhất) bên phải. Dòng chữ trắng: "đồ thị = vòng lặp đã đủ phức tạp".
Nhìn lại ba phiên, thứ giữ được nằm hết trong repo: file graph, file state và ba nhánh git. Phiên nào mở ra cũng đọc được đồ thị có những nút nào, cạnh nào, vấn đề đang ở tầng nào. Bước nào hỏng, ta chỉ thẳng vào cạnh sai. Điều dự án muốn bạn tự cảm nhận: đồ thị chẳng phải phát minh mới, nó là hình dạng vòng lặp tự mang lấy khi đủ phức tạp. Còn việc nào đáng vẽ đồ thị thì bạn tự tổng kết.

## s11-ba-dong-kiem-do-thi
> [Manim · Cảnh 11] Xoá sạch khung phải, cột lịch thu nhỏ mờ. Ba dòng kiểm tra hiện lần lượt, mỗi dòng một ô vuông trắng đánh dấu xanh lá khi đọc tới:
> "☐ Mỗi nút: trách nhiệm, vào, ra, agent hay mã"
> "☐ Ít nhất một cạnh ẩn đã có dòng trong graph.md"
> "☐ Lối thất bại về đúng nút gây lỗi, yêu cầu duyệt đủ rõ"
> Cuối cảnh dòng cyan nhỏ: "Kế tiếp: mổ xẻ harness Claude Code và Codex".
Ba dòng để tự kiểm đồ thị đầu tiên của bạn. Một, mỗi nút đã ghi trách nhiệm, đầu vào, đầu ra, là agent hay mã chưa? Hai, đã có ít nhất một cạnh ẩn được ghi vào bảng chưa? Ba, mỗi lối thất bại có lùi về đúng nút gây lỗi, và yêu cầu duyệt có đủ rõ chưa? Còn Claude Code và Codex, hai công cụ của dự án này, sẽ được mở nắp để so từng thành phần harness bên trong.
