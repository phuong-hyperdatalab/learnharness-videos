# P1-03 · Feature list là viên gạch nền của harness

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-03-feature-list-la-vien-gach-nen/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 7 phút (khoảng 1.000 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Các con số trong câu chuyện nền tảng thương mại điện tử (10 tính năng, sau 3 phiên, 20 phút so với 3 phút) là ví dụ bài giảng kể lại, không kèm nghiên cứu công bố, nên lời đọc nói rõ là ví dụ minh họa. Mục F03 và lệnh curl là mẫu định dạng trong bài giảng. Thuật ngữ: giữ "feature list" (giải thích một lần là danh sách tính năng, khớp P1-02), "harness", "pass-state gating" giữ nguyên.

Nguồn: L08 (lhe@fe2c4eb) — docs/vi/lectures/lecture-08-why-feature-lists-are-harness-primitives/index.md và code/feature_list.json, code/pass-gate-policy.md.

## s01-hook
> [Manim · Cảnh 1] `icon_agent` (cyan) với bong bóng "xong rồi!" (xanh lá). Bên phải ba khối tint xếp dọc: "Đăng nhập" (tick xanh lá), "Nút thanh toán trong giỏ" (X đỏ, nhãn "bấm không có gì"), "Luồng thanh toán" (X đỏ, nhãn "chưa nối với gì"). Bong bóng "xong rồi!" chuyển sang viền đỏ.
Bạn giao cho agent xây một trang bán hàng. Một lúc sau nó báo: xong rồi. Bạn mở code ra xem. Phần đăng nhập chạy ổn. Nhưng nút thanh toán trong giỏ hàng bấm vào không có gì, còn luồng thanh toán thì chưa nối với đâu cả. Bạn chưa từng nói cho nó biết xong nghĩa là gì, nên nó tự đặt chuẩn riêng. Hãy xem từng bước.

## s02-not-a-note
> [Manim · Cảnh 2] Trái: `icon_doc` "ghi chú" (xám) bị gạch, nhãn "viết cho người". Phải: khối đặc vàng "feature list" ở giữa, ba khối tím nối mũi tên "đọc" tới nó: "Bộ lập lịch", "Bộ xác minh", "Báo cáo bàn giao". Dòng nguồn nhỏ: "L08, dẫn Anthropic và OpenAI".
Nhiều người coi feature list, tức danh sách tính năng, là tờ ghi chú cho khỏi quên. Bài giảng tám của khóa Learn Harness Engineering thì khác. Trong harness, feature list là cấu trúc nền mà các thành phần khác dựa vào. Bộ lập lịch đọc nó để chọn việc kế tiếp, bộ xác minh để phán xét thế nào là xong, phần báo cáo bàn giao để tóm tắt phiên. Bài giảng dẫn cả Anthropic và OpenAI cho cùng một ý: trạng thái tính năng phải nằm trong một tệp máy đọc được ngay trong repo, chứ không trôi nổi trong đoạn hội thoại.

## s03-what-done-means
> [Manim · Cảnh 3] Bong bóng vàng của người dùng "thêm giỏ hàng". Hai nhánh mũi tên: nhánh cyan từ `icon_agent` "Cart component + addToCart" (nhãn "agent hiểu"), nhánh xanh lá "duyệt → thêm vào giỏ → thanh toán" (nhãn "bạn muốn"). Giữa hai nhánh dấu "≠" đỏ. Dưới cùng terminal title "progress.txt": `Đã làm đăng nhập, giỏ hàng hầu như xong` / `vẫn cần thanh toán`, chữ "hầu như xong" chuyển đỏ.
Vấn đề gốc là agent không tự biết chữ xong của bạn. Bạn nói thêm giỏ hàng. Mô hình có thể hiểu là viết một component giỏ hàng và một hàm thêm sản phẩm. Còn bạn muốn người dùng duyệt sản phẩm, bỏ vào giỏ và thanh toán trọn vẹn từ đầu đến cuối. Không có danh sách chung, agent thường lấy chuẩn ngầm kiểu code không có lỗi cú pháp rõ ràng. Ghi chú tiến độ quen thuộc như: giỏ hàng hầu như xong, vẫn cần thanh toán. Hầu như xong là sao? Đã qua test nào? Phiên agent mới đọc vào không trả lời được.

## s04-three-fields
> [Manim · Cảnh 4] Nhóm viền đứt nét "Một hàng tính năng". Ba chip hiện lần lượt: "Hành vi" (cyan), "Lệnh xác minh" (xanh lá), "Trạng thái" (vàng). Sau đó terminal title "feature_list.json": `"id": "F03",` / `"behavior": "POST /cart/items → 201",` / `"verification": "curl ... | jq .status",` / `"state": "passing",` / `"evidence": "commit abc123"`. Cuối cảnh hình ghế ba chân, một chân rút ra thì ghế đổ (đỏ). Dòng nguồn nhỏ: "mẫu định dạng, L08".
Vậy một mục cần gì? Một bộ ba. Thứ nhất là mô tả hành vi, để agent biết phải làm gì. Thứ hai là lệnh xác minh, cho biết cái gì mới tính là xong. Thứ ba là trạng thái hiện tại, cho biết việc đang tới đâu. Mẫu trong bài giảng là mục F ba: gửi yêu cầu thêm sản phẩm vào giỏ thì phải nhận về mã hai trăm lẻ một, kèm đúng câu lệnh curl để kiểm tra, trạng thái passing và bằng chứng trỏ tới commit. Thiếu một trong ba phần thì mục đó chưa dùng được, giống cái ghế ba chân mất một chân.

## s05-state-machine
> [Manim · Cảnh 5] Bốn trạng thái thành chuỗi: "not_started" (xám) → "active" (cyan) → "passing" (xanh lá); nhánh phụ "blocked" (đỏ) từ "active". Giữa "active" và "passing" là cổng tím "Bộ xác minh". `icon_agent` thử kéo thẳng sang "passing", bị X đỏ. Mũi tên từ "passing" quay ngược về bị gạch, nhãn "một chiều".
Mỗi mục có bốn trạng thái: chưa bắt đầu, đang làm, bị chặn, và đã pass. Điểm then chốt là agent không được tự đổi trạng thái, nó chỉ gửi yêu cầu xác minh. Harness chạy lệnh xác minh của đúng mục đó. Pass thì đánh dấu passing và đính kèm bằng chứng. Fail thì giữ ở trạng thái đang làm. Vướng phụ thuộc thì chuyển sang bị chặn. Cơ chế này có tên là pass-state gating, tạm hiểu là cổng chặn trạng thái pass. Theo bài giảng, đó là con đường duy nhất để lên passing, và đã lên rồi thì không quay lại.

## s06-primitive-vs-doc
> [Manim · Cảnh 6] Hai cột. Trái "Kiểm tra ở tầng ứng dụng" (khối tint xanh dương), một mũi tên đỏ vòng qua nhãn "lách được". Phải "Ràng buộc trong database" (`icon_db` xanh lá), mũi tên đỏ đập vào và dừng, nhãn "engine ép". Bên dưới bốn chip tím đánh số: 1 "Lập lịch", 2 "Xác minh", 3 "Bàn giao", 4 "Theo dõi tiến độ", cùng nối về `icon_doc` "feature list".
Vì sao gọi nó là viên gạch nền, chứ không chỉ là tài liệu? Tài liệu thì có thể bị bỏ qua. Viên gạch nền thì hệ thống dựa vào để thực thi. Bài giảng so sánh với cơ sở dữ liệu. Kiểm tra ở tầng ứng dụng phụ thuộc code có viết đúng không, và có thể vô tình bị lách. Ràng buộc đặt trong database thì engine ép, không câu lệnh nào né được. Feature list đóng vai ràng buộc đó, phục vụ bốn bộ phận: lập lịch, xác minh, báo cáo bàn giao và theo dõi tiến độ.

## s07-granularity
> [Manim · Cảnh 7] Ba thẻ xếp ngang như thanh đo. Trái đỏ "Triển khai giỏ hàng" (nhãn "quá rộng"). Giữa xanh lá "Người dùng thêm được sản phẩm vào giỏ" (nhãn "vừa một phiên", tick). Phải đỏ "Tạo trường tên trên Cart model" (nhãn "quá hẹp"). Bên dưới terminal title "CLAUDE.md": `## Quy tắc feature list` / `- Chỉ 1 tính năng active mỗi lúc` / `- Xác minh pass mới đánh dấu passing` / `- Không tự sửa trạng thái`.
Bài giảng khuyên mỗi mục vừa đủ làm xong trong một phiên. Triển khai giỏ hàng là quá rộng, một phiên không xong. Tạo trường tên trên model giỏ hàng là quá hẹp, việc quản lý danh sách sẽ phình lên. Người dùng thêm được sản phẩm vào giỏ là vừa đẹp. Rồi ghi luật chơi vào file hướng dẫn cho agent, ví dụ CLAUDE chấm md: mỗi lúc chỉ một tính năng đang làm, xác minh pass mới được đánh dấu passing, và agent không tự sửa trạng thái.

## s08-story
> [Manim · Cảnh 8] Hai làn ngang. Làn trên đỏ "Ghi chú tự do": `icon_doc` với dòng "giỏ hàng hầu như xong nhưng có bug", đồng hồ "20 phút", nhãn đỏ "làm lại việc đã xong". Làn dưới xanh lá "Có cấu trúc": dãy 10 chip F01–F10, năm chip đầu xanh lá "passing", F06 cyan "active", F07–F10 xám "not_started", đồng hồ "3 phút". Dòng nguồn nhỏ: "ví dụ minh họa, L08".
Bài giảng kể một ví dụ minh họa về nền tảng bán hàng có mười tính năng. Cách thứ nhất dùng ghi chú tự do. Sau ba phiên, ghi chú chỉ còn kiểu: giỏ hàng hầu như xong nhưng có lỗi, thanh toán chưa bắt đầu. Phiên mới mất hai mươi phút dò trạng thái, rồi vẫn làm lại tính năng đã xong. Cách thứ hai dùng feature list có cấu trúc. Ba phút là phiên mới biết: F một đến F năm đã pass, F sáu đang làm, bốn mục còn lại chưa bắt đầu. Nó đi thẳng vào F sáu, không làm lại gì cả.

## s09-tradeoff
> [Manim · Cảnh 9] `icon_doc` "feature list" ở giữa, nhãn "nguồn sự thật duy nhất". Các mảnh xám bay vào rồi bị hút vào nó: "yêu cầu trong hội thoại", "TODO trong code". Bên phải đồng hồ đo cam "Áp lực ngược" với số chip chưa pass giảm dần 5 → 0, về 0 thì nhãn xanh lá "hoàn thành". Dưới cùng cán cân: trái "công viết lệnh xác minh" (tím), phải "phiên sau không phải đoán" (xanh lá).
Thêm hai ý. Một, feature list là nguồn sự thật duy nhất. Mọi thông tin về việc cần làm phải xuất phát từ đó, không để yêu cầu rải rác trong hội thoại hay dòng TODO mâu thuẫn với danh sách. Hai, số tính năng chưa pass chính là áp lực mà harness đặt lên agent. Áp lực về không nghĩa là dự án xong. Cái giá phải trả là công sức viết trước mô tả hành vi và lệnh xác minh cho từng mục. Đổi lại, chữ xong không còn là cảm giác của agent, mà là một lệnh chạy được.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "feature_list.json": `[{"id": "F01",` / `  "behavior": "...",` / `  "verification": "npm test -- ...",` / `  "state": "not_started",` / `  "evidence": ""}]` / `# viết đủ 5 mục như vậy`. Cuối cảnh thẻ video kế: "Mỗi phiên phải để lại trạng thái sạch".
Việc bạn làm được ngay hôm nay: tạo trong repo của mình một file feature list chấm json, ghi năm tính năng thật của dự án. Mỗi mục có mã, mô tả hành vi, lệnh xác minh, trạng thái và chỗ ghi bằng chứng. Tự hỏi: lệnh xác minh này chứng minh hành vi đầu cuối, hay chỉ chứng minh code biên dịch được? Rồi thêm ba dòng luật vào file hướng dẫn cho agent như ở cảnh trước. Video tiếp theo nói về nửa còn lại của chuyện bàn giao: vì sao mỗi phiên agent phải để lại trạng thái sạch.
