# P4-07 · Harness Flow: quy trình 6 nhóm trên dsh

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-07-harness-flow-quy-trinh-6-nhom/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F6 (Demo trực tiếp), mở H7 (ngày 1), kết E4 (mẫu yêu cầu chép được). Độ dài mục tiêu khoảng 6 phút (khoảng 850 từ đọc). Lệnh trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Dự án web, tính năng đăng nhập và các mốc giờ trong ngày là ví dụ giả định của kênh; hành vi của agent trong ngày được dựng theo quy tắc định tuyến (routing.md) và README của bundle, không phải bản ghi một phiên thật. Ba câu yêu cầu đầu ở cảnh cuối lấy từ ví dụ trong README; câu thứ tư là ví dụ của kênh. Tên nhóm dùng đúng tên tiếng Việt của bundle: Làm rõ, Kế hoạch, Triển khai, Kiểm chứng, Phát hành, Quy tắc và ngữ cảnh.

Nguồn: FLOW (flow@8c395eb), FLOW-ROUTING (flow@8c395eb)

## s01-tam-gio-sang-repo-moi
> [Manim] Dòng thời gian ngang dưới khung, các mốc hiện mờ: "8:00", "9:00", "13:00", "15:00", "16:00", "18:00"; mốc "8:00" sáng cyan. Phía trên: icon_doc "repo web" với hai dòng "trang chủ ✓" (xanh lá) và "đăng nhập ?" (đỏ mờ). Bên phải icon_agent cyan, nhãn "dsh". Góc dưới trái: "ví dụ giả định".
Ngày một của một dự án web nhỏ. Tám giờ sáng, repo mới có trang chủ, chưa có đăng nhập. Bạn muốn agent làm việc này có làm rõ, có kế hoạch, có kiểm chứng, mà không phải dặn lại từng bước. Hôm nay ta cài Harness Flow vào dsh và đi cùng nó hết một ngày. Dự án và giờ giấc là ví dụ giả định; hành vi của agent dựng theo quy tắc định tuyến của bundle.

## s02-sau-nhom-mot-preset
> [Manim] Header phần: "Mục tiêu". Nhóm viền đứt nét nhãn "preset Harness Flow". Bên trong sáu khối tint tím hiện lần lượt, mỗi khối hai dòng: "Làm rõ / hf-clarify", "Kế hoạch / hf-plan", "Triển khai / hf-build", "Kiểm chứng / hf-verify", "Phát hành / hf-ship", "Quy tắc & ngữ cảnh / hf-rules". Bên ngoài nhóm, khối xám "preset Standard", nhãn "không đổi". Dòng nguồn: "harness-flow, README.md".
Harness Flow là một bundle cho dsh. Nó mang một preset riêng và sáu nhóm việc, mỗi nhóm là một skill. Làm rõ lo yêu cầu, nghiên cứu và phương án. Kế hoạch lo phạm vi, thiết kế và tiêu chí. Triển khai viết code frontend và backend. Kiểm chứng chạy test và review riêng. Phát hành lo commit, PR, CI và deploy khi được cho phép. Nhóm thứ sáu giữ quy tắc và ngữ cảnh. Preset Standard của dsh vẫn nguyên.

## s03-cai-bundle-chon-preset
> [Manim] Terminal title "thư mục bundle", các dòng hiện lần lượt:
> `$ npm run check`
> `# cần Node ≥ 22`
> `# guard · sáu skill · tài nguyên đóng gói`
> `# lifecycle đăng ký`
> Bên phải, bốn khối xanh dương hiện theo thứ tự có mũi tên nối: "Plugins > Add plugin", "Install · Enable now", "phiên mới", "preset: Harness Flow" (viền cyan). Dưới cùng hai dòng vàng nhỏ: "test xanh ≠ cài đặt thật đã chạy đúng" và "dsh: developer preview · bundle cần dsh 0.2.x". Dòng nguồn: "harness-flow, README.md, package.json · dsh, README.md".
Muốn kiểm tra bundle trước, từ thư mục bundle, với Node 22 trở lên, chạy lệnh npm run check. Test xanh chưa chứng minh cài đặt thật chạy đúng. dsh còn là bản developer preview, lệnh và giao diện có thể đổi; bundle này khai báo chạy với dsh 0.2, từ bản 0.2.2-rc.5 trở lên. Tiếp theo, trong dsh mở Plugins, chọn Add plugin, dán đường dẫn tuyệt đối tới thư mục bundle, bấm Install rồi Enable now. Mở phiên mới, chọn preset Harness Flow.

## s04-chin-gio-lam-ro-ke-hoach
> [Manim] Header phần: "Bước 1 · 9:00". Khung chat xanh dương, dòng người dùng: "lập kế hoạch thêm đăng nhập". Mũi tên cyan lần lượt sáng qua ba khối tím: "Quy tắc & ngữ cảnh" (nhãn "đọc đầu tiên"), "Làm rõ" (nhãn "quyết định quan trọng"), "Kế hoạch" (nhãn "phạm vi · thiết kế · tiêu chí"). Cuối mũi tên, ô vàng "chờ duyệt". Góc phải icon_doc nhỏ "plan mode" với nhãn "lối thoát có review". Dòng nguồn: "harness-flow, routing.md".
Chín giờ. Bạn gõ: lập kế hoạch thêm đăng nhập. Theo quy tắc định tuyến, agent đọc nhóm Quy tắc và ngữ cảnh trước để nắm dự án. Việc này đáng kể, nên nó sang Làm rõ để hỏi các quyết định lớn, rồi sang Kế hoạch: phạm vi, thiết kế, tiêu chí chấp nhận. Kế hoạch phải được bạn duyệt trước khi code. Nếu đang ở plan mode của dsh, duyệt qua lối thoát có review của chính chế độ đó, câu đồng ý trong hội thoại chưa đủ.

## s05-mot-gio-chieu-trien-khai
> [Manim] Header phần: "Bước 2 · 13:00". Khối tím "Triển khai" sáng cyan. Bên dưới icon_doc vàng "tiến độ", ba dòng đánh dấu lần lượt. Mũi tên nét đứt từ "Triển khai" xuống icon_agent nhỏ "agent con", trên mũi tên bốn nhãn trắng nhỏ: "phạm vi", "quyền", "tiêu chí", "ranh giới sở hữu". Góc phải dòng xám: "không cố định mô hình hay nhà cung cấp". Dòng nguồn: "harness-flow, routing.md".
Một giờ chiều, kế hoạch đã duyệt, agent nạp skill Triển khai. Việc nhiều bước thì nó ghi tiến độ bằng tool sẵn có. Nếu giao bớt việc, nó dùng tool giao việc của dsh, không gắn cố định với mô hình hay nhà cung cấp nào, và trao cho agent con đủ phạm vi, quyền, tiêu chí chấp nhận cùng ranh giới sở hữu. Lưu ý, bundle không ép đi đủ sáu nhóm. Một thay đổi nhỏ, rõ ràng, đã chốt có thể vào thẳng Triển khai.

## s06-ba-gio-kiem-chung
> [Manim] Header phần: "Bước 3 · 15:00". Khối tím "Kiểm chứng" ở giữa. Bên trái icon_agent cyan "người viết code"; bên phải icon_agent cam "reviewer ngữ cảnh mới", vạch đứt nét ngăn hai bên. Dưới khối hai icon_doc tách rời: xanh lá "bằng chứng test", cam "kết quả review". Sau đó icon_agent cam mờ đi, thay bằng nhãn vàng "không giao việc được → ghi rõ: tự review". Dòng nguồn: "harness-flow, routing.md".
Ba giờ chiều, tới Kiểm chứng. Bạn cũng có thể vào thẳng nhóm này: một yêu cầu chạy test hay review trực tiếp bắt đầu ở đây. Với thay đổi code lớn, bundle dặn dùng một reviewer có ngữ cảnh mới khi có thể, tách khỏi agent vừa viết code. Bằng chứng test và kết quả review được giữ riêng. Nếu phiên không giao việc được, agent phải nói rõ đây là tự review, thay vì bịa ra một review độc lập.

## s07-bon-gio-phat-hanh
> [Manim] Header phần: "Bước 4 · 16:00". Ô xanh lá "kế hoạch đã duyệt (9:00)". Mũi tên đỏ có dấu X từ ô này tới bốn khối "commit", "push", "merge", "deploy". Bên dưới khối tím "Phát hành" với ô vàng "xác nhận đúng hành động". Góc phải ba dòng nhỏ: "câu hỏi bị bỏ qua ≠ đồng ý", "nối lại · fork · nén → đọc lại kế hoạch", "bộ nhớ plugin ≠ nguồn quyền". Dòng nguồn: "harness-flow, routing.md".
Bốn giờ, nhóm Phát hành, chỗ dễ hiểu nhầm nhất. Bạn duyệt kế hoạch lúc chín giờ, nhưng cái duyệt đó không cho phép commit, push, merge, deploy hay xóa tài nguyên. Agent phải xác nhận đúng hành động ra ngoài hoặc phá hủy, trừ khi bạn đã trực tiếp cho phép. Câu hỏi bị bỏ qua không tính là đồng ý. Khi phiên nối lại, tách nhánh hay nén ngữ cảnh, agent đọc lại kế hoạch đang chạy và tìm quyền trong hội thoại, không trong bộ nhớ plugin.

## s08-guard-chan-file-env
> [Manim] Header phần: "Tình huống dễ gặp". Khối cyan "agent" với mũi tên tới icon_doc ".env"; mũi tên đỏ, dấu X, nhãn "guard chặn". Bên cạnh icon_doc ".env.example" với mũi tên trắng, nhãn "được đọc". Dưới cùng hàng nhãn tool: "read · read_image · write · edit · glob · grep". Góc phải khối tím lớn "sandbox + permission policy của dsh", nhãn "lớp thực thi chính"; khối nhỏ "guard" đặt bên trong, nhãn "không phải sandbox". Dòng nguồn: "harness-flow, README.md".
Một tình huống dễ gặp trong ví dụ của ta: agent đòi đọc file chấm env. Guard chặn. Với đường dẫn ghi rõ trong tool đọc, ghi, sửa, tìm file, nó chặn file env, file khóa, credentials, thư mục chấm ssh và npmrc. File mẫu đuôi example vẫn đọc được. Không có nút xin duyệt: đưa bản đã che dữ liệu hoặc tự làm ngoài agent, đừng lách qua tool khác. Guard không phải sandbox; lớp thực thi chính là sandbox và chính sách quyền của dsh.

## s09-sau-gio-doc-bao-cao
> [Manim] Header phần: "Kiểm tra · 18:00". icon_doc lớn "báo cáo cuối", bốn dòng hiện lần lượt theo thứ tự: "1 kết quả", "2 kiểm chứng đã chạy" (xanh lá), "3 giới hạn", "4 việc bạn làm tiếp". Dòng đỏ nhỏ bên dưới: "không bằng chứng → không nói test qua, deploy xong". Bên phải hai khối: "phiên cũ" giữ nhãn "revision preset lúc bắt đầu", "phiên mới" viền cyan, nhãn "thấy thay đổi". Dòng nguồn: "harness-flow, routing.md, README.md".
Sáu giờ, làm sao biết ngày làm việc đã đúng? Đọc báo cáo cuối. Theo quy tắc, nó mở đầu bằng kết quả, rồi tới phần kiểm chứng đã thực sự chạy, các giới hạn, và việc bạn cần làm tiếp. Không có bằng chứng thì agent không được nói test đã qua hay deploy đã xong. Còn nếu bạn vừa sửa bundle mà không thấy khác, hãy mở phiên mới: phiên cũ giữ bản preset lúc nó bắt đầu, và tắt bundle cũng không thu hồi ngay bản đó.

## s10-bon-cau-yeu-cau-mau
> [Manim] Header phần: "Mẫu chép được". icon_doc "yeu-cau-mau.txt" giữa khung, bốn dòng hiện lần lượt, mỗi dòng có nhãn nhóm bên phải:
> `lập kế hoạch thêm đăng nhập` → "Làm rõ · Kế hoạch"
> `kiểm tra thay đổi này` → "Kiểm chứng"
> `sửa lỗi lưu dữ liệu` → "tùy độ rõ của việc"
> `commit và mở PR cho nhánh này` → "Phát hành"
> Cuối cảnh, icon_doc thu nhỏ sang trái; bên phải icon_agent cyan với vùng mờ quanh nó, nhãn "agent đang làm gì?". Dòng nguồn: "harness-flow, README.md".
Bốn câu để bạn chép. Lập kế hoạch thêm đăng nhập, để agent làm rõ rồi trình kế hoạch. Kiểm tra thay đổi này, đi thẳng vào Kiểm chứng. Sửa lỗi lưu dữ liệu, agent tự chọn nhóm theo độ rõ của việc. Và khi thật sự muốn phát hành, nói đúng hành động: commit và mở PR cho nhánh này. Cả ngày, ta chỉ biết agent làm gì qua báo cáo cuối; Harness Map cho bạn nhìn thấy agent đang làm gì ngay khi nó làm.
