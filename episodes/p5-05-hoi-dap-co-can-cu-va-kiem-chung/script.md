# P5-05 · Dự án 5: hỏi đáp có căn cứ và kiểm chứng

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-05-hoi-dap-co-can-cu-va-kiem-chung/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F4 Thí nghiệm có đo, mở H1 (con số bất ngờ: 1,6 so với 4,9 trên thang 5), kết E2 (câu hỏi mở, mời bình luận). Hình chủ đạo: biểu đồ cột ba biến thể "Một vai", "Generator + Evaluator", "Planner + Generator + Evaluator" trên thang 0–5, nhãn số ở đỉnh, dựng dần qua các cảnh; dòng nguồn nhỏ "PRJ05 · evaluator-rubric.md" ở góc dưới trái.
Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của trang dự án và các file bằng chứng mà trang dẫn tới, không dịch nguyên văn.
Số liệu đều lấy từ các file evaluator-rubric.md và sprint-contract.md trong projects/project-05 ở HEAD: điểm tổng 1.6/3.3/4.9, điểm tiêu chí hiển thị trích dẫn 1/3/5, chuỗi điểm qua các vòng sửa 2.8→3.1→3.3 và 4.2→4.6→4.8→4.9, 10 tiêu chí chấp nhận, 7 bước kiểm chứng. Nguồn không ghi các con số này là minh họa; đó là điểm do evaluator (agent) chấm cho các bản giải mẫu, mỗi biến thể một lần chạy, nên cảnh giới hạn nói rõ điều đó. Ở biến thể một vai, file rubric ghi người chấm là chính agent đó. File rubric của plan-gen-eval ghi planner lập 6 tiêu chí còn sprint-contract.md ghi 10; lời đọc chỉ dùng con số 10 của hợp đồng sprint. Câu trả lời của ứng dụng mẫu được giả lập theo từ khóa (MOCK_PATTERNS trong src/services/qa-service.ts). Câu "phần lớn bước nhảy đến từ việc viết tiêu chí trước" là cách đọc của kênh, nói rõ là cách đọc.

Nguồn: PRJ05 (lhe@fe2c4eb) — docs/vi/projects/project-05-grounded-qa-verification/index.md, docs/en/projects/project-05-grounded-qa-verification/index.md, projects/project-05/README.md, solution/single-role/evaluator-rubric.md, solution/gen-eval/evaluator-rubric.md, solution/plan-gen-eval/evaluator-rubric.md, solution/plan-gen-eval/sprint-contract.md, solution/plan-gen-eval/src/services/qa-service.ts.

## s01-mot-phay-sau-va-bon-phay-chin
> [Manim · Cảnh 1] Trục dọc 0–5. Cột trái mọc lên rất thấp, nhãn đỉnh "1.6", tên cột "Một vai" (đỏ tint). Cột phải mọc vọt lên, nhãn đỉnh "4.9", tên cột "Planner + Generator + Evaluator" (tím tint). Giữa hai cột chữ nhỏ "cùng tính năng · cùng ứng dụng". Cuối cảnh dấu "?" lớn. Dòng nguồn "PRJ05 · evaluator-rubric.md".
Một phẩy sáu trên năm. Đó là điểm của một agent tự lên kế hoạch, tự viết code và tự chấm bài. Cùng tính năng đó, cùng ứng dụng đó, khi chia thành ba vai lập kế hoạch, viết và chấm, điểm là bốn phẩy chín. Vậy hơn ba điểm chênh lệch đến từ đâu?

## s02-ung-dung-tra-loi-kem-trich-dan
> [Manim · Cảnh 2] Khung cửa sổ ứng dụng Electron (xanh dương): cột trái ba `icon_doc` "design-notes.md", "meeting-summary.txt", "retrieval-plan.md"; panel phải ô câu hỏi, câu trả lời, bên dưới các ô trích dẫn vàng "tài liệu · đoạn số · trích đoạn". Cuối cảnh một khung mới trượt vào bên phải: "ConversationHistory" viền cyan, nhãn "tính năng cần nâng cấp".
Bối cảnh là dự án thực hành số năm. Ứng dụng là kho tài liệu chạy trên Electron, nối tiếp dự án bốn. Bạn đặt câu hỏi, ứng dụng trả lời và kèm trích dẫn trỏ về đoạn cụ thể trong tài liệu. Đó là hỏi đáp có căn cứ. Việc cần làm là nâng cấp lịch sử hội thoại nhiều lượt, thành phần có tên Conversation History, nơi từng câu hỏi, câu trả lời và trích dẫn được xếp lại để xem.

## s03-chi-doi-cach-chia-vai
> [Manim · Cảnh 3] Bảng hai cột "Giữ nguyên" và "Thay đổi". Cột trái hiện lần lượt: `icon_doc` "starter/ (từ dự án 4)", "tính năng: ConversationHistory", `icon_agent` "Claude Code hoặc Codex". Cột phải một ô tím sáng: "cách chia vai". Dưới bảng ba mũi tên song song tách từ cùng gốc "starter" thành "A", "B", "C", nhãn "ba lần chạy độc lập, không nối tiếp".
Một thí nghiệm sạch chỉ đổi một biến. Ở đây biến duy nhất là cách chia vai cho agent. Điểm xuất phát giống nhau, là thư mục starter dựng trên bản giải của dự án bốn. Tính năng giống nhau. Ba thư mục lời giải là ba lần chạy độc lập của cùng một tính năng, chứ chẳng phải ba chặng nối tiếp. Trang dự án dặn rõ: đổi tính năng giữa các lần chạy là phép so sánh mất giá trị.

## s04-ba-cach-chia-vai
> [Manim · Cảnh 4] Ba nhóm viền đứt nét xếp ngang. A "single-role": một `icon_agent` cyan với ba nhãn "lập kế hoạch · viết · tự chấm". B "gen-eval": `icon_agent` cyan "Generator" mũi tên sang `icon_agent` cam "Evaluator", mũi tên ngược "sửa". C "plan-gen-eval": thêm `icon_agent` tím "Planner" đứng trước, cầm `icon_doc` "sprint-contract.md"; `icon_loop` giữa Generator và Evaluator.
Biến thể A dùng một agent làm tất cả: tự lập kế hoạch, tự viết, tự đánh giá. Biến thể B tách đôi. Một generator viết code, một evaluator riêng đọc kết quả và yêu cầu sửa. Biến thể C thêm planner đứng trước. Planner viết tiêu chí chấp nhận và phạm vi trước khi ai gõ dòng code nào, ghi thành một hợp đồng sprint. Generator làm theo hợp đồng, evaluator chấm theo hợp đồng.

## s05-tam-tieu-chi-tren-thang-nam
> [Manim · Cảnh 5] Bảng tám hàng hiện lần lượt, mỗi hàng một nhãn: "Đủ chức năng", "Thiết kế hình", "Mốc thời gian", "Hiển thị trích dẫn" (viền vàng, sáng hơn), "Tương tác", "Ca biên", "Khả năng truy cập", "Chất lượng code". Bên phải thước "1 → 5". Cuối cảnh bảng thu nhỏ thành trục hoành của biểu đồ, hàng "Hiển thị trích dẫn" vẫn sáng.
Cả ba được chấm bằng cùng một bảng tiêu chí, mỗi tiêu chí từ một đến năm điểm. Có tám tiêu chí: đủ chức năng, thiết kế hình, cách hiện mốc thời gian, hiển thị trích dẫn, khả năng tương tác, xử lý ca biên, khả năng truy cập và chất lượng code. Với một ứng dụng hỏi đáp có căn cứ, hãy để mắt tới tiêu chí hiển thị trích dẫn. Câu trả lời mất trích dẫn là mất căn cứ.

## s06-cot-trich-dan-tu-mot-len-nam
> [Manim · Cảnh 6] Biểu đồ cột dựng dần ba cột điểm tổng: "A 1.6" (đỏ tint), "B 3.3" (cam tint), "C 4.9" (tím tint), nhãn số ở đỉnh. Bên cạnh ba cột nhỏ của tiêu chí "Hiển thị trích dẫn": "1", "3", "5" (vàng), dưới mỗi cột một dòng chữ: "bỏ qua dữ liệu trích dẫn", "chỉ hiện số lượng", "mở rộng: tài liệu · đoạn số · trích đoạn". Dòng nguồn "PRJ05 · evaluator-rubric.md".
Kết quả đây. Điểm tổng lần lượt là một phẩy sáu, ba phẩy ba và bốn phẩy chín. Riêng tiêu chí trích dẫn là một, ba và năm. Bản một vai bỏ qua hoàn toàn dữ liệu trích dẫn, lịch sử chỉ còn câu hỏi và câu trả lời cắt ở một trăm ký tự. Bản hai vai hiện được số trích dẫn nhưng không mở ra xem được. Bản ba vai cho mở từng trích dẫn, thấy tên tài liệu, số thứ tự đoạn và đoạn trích.

## s07-diem-xuat-phat-da-cao
> [Manim · Cảnh 7] Biểu đồ đường hai dòng theo vòng sửa. Dòng cam B: "2.8 → 3.1 → 3.3" qua hai vòng. Dòng tím C: "4.2 → 4.6 → 4.8 → 4.9" qua ba vòng. Một vạch ngang nét đứt từ điểm "4.2" của C kéo sang trái, nằm trên điểm cuối "3.3" của B, nhãn cyan "trước vòng sửa nào". Góc dưới chữ nhỏ "cách đọc của kênh".
Biểu đồ theo từng vòng sửa cho thấy điều thú vị hơn. Bản hai vai khởi đầu ở hai phẩy tám, evaluator bắt được lỗi thiếu khung chat và thiếu trích dẫn, qua hai vòng sửa lên ba phẩy ba. Bản ba vai khởi đầu đã ở bốn phẩy hai, cao hơn điểm cuối của bản hai vai, rồi qua ba vòng lên bốn phẩy chín. Theo cách đọc của mình, phần lớn bước nhảy đến từ việc viết tiêu chí trước khi viết code.

## s08-hop-dong-sprint-muoi-tieu-chi
> [Manim · Cảnh 8] `icon_doc` lớn "sprint-contract.md" mở ra ba khối: "Trong phạm vi" (xanh lá) với vài dòng ngắn; "Ngoài phạm vi" (đỏ tint): "lưu phiên qua lần khởi động lại", "tìm kiếm hội thoại", "xuất hội thoại"; "Tiêu chí chấp nhận: 10" với thanh đếm 1→10. Dưới cùng "Kế hoạch kiểm chứng: 7 bước", dòng 4 sáng cyan "copy → dán ra để kiểm".
Mở hợp đồng sprint ra xem. Phần trong phạm vi liệt kê khung chat, mốc thời gian, trích dẫn mở rộng được, nút sao chép và gợi ý câu hỏi tiếp. Phần ngoài phạm vi gạch hẳn ba việc: lưu phiên qua lần khởi động lại, tìm kiếm và xuất hội thoại. Rồi mười tiêu chí chấp nhận và bảy bước kiểm chứng. Chẳng hạn nút sao chép phải được thử bằng cách dán ra thật.

## s09-so-lieu-chua-noi-dieu-gi
> [Manim · Cảnh 9] Ba thẻ cảnh báo hiện lần lượt cạnh biểu đồ cột thu nhỏ: "n = 1 lần chạy mỗi biến thể", "người chấm là agent · bản A tự chấm mình", "câu trả lời giả lập theo từ khóa (qa-service.ts)". Thẻ thứ tư màu xám: "thời gian, token: không ghi". Dòng nguồn "PRJ05".
Số liệu này chưa nói nhiều điều. Mỗi biến thể chỉ có một lần chạy, là bản giải mẫu chứ chưa phải nghiên cứu thống kê. Người chấm là agent, và ở bản một vai, đó chính là agent vừa viết code. Câu trả lời trong ứng dụng mẫu được giả lập theo từ khóa, nên thứ được đo là thành phần lịch sử, chưa phải chất lượng câu trả lời. Thêm vai là thêm vòng sửa, còn thời gian và token thì nguồn không ghi.

## s10-chay-lai-voi-starter
> [Manim · Cảnh 10] Terminal title "project-05": `$ cd starter`, `$ npm install`, `# cùng ConversationHistory, chạy 3 lần`, `# A: một vai · B: gen-eval · C: plan-gen-eval`. Bên phải bảng ba cột trống "Điểm rubric", "Số lỗi tìm thấy", "Lượng làm lại", ba hàng A, B, C.
Bạn có thể tự chạy lại. Vào thư mục starter, chạy npm install, rồi làm cùng một nâng cấp Conversation History ba lần, mỗi lần một cách chia vai. Hướng dẫn trong repo đề nghị so ba thứ: điểm theo bảng tiêu chí, số lỗi tìm thấy và lượng việc phải làm lại. Nếu muốn đổi tính năng, trang dự án gợi ý thiết kế lại panel trích dẫn hoặc lọc tài liệu, miễn giữ cố định qua cả ba lần.

## s11-vai-nao-dang-giu
> [Manim · Cảnh 11] Ba `icon_agent` "Planner" (tím), "Generator" (cyan), "Evaluator" (cam) đứng thành hàng; một ô chọn "bỏ bớt một vai?" lần lượt đặt lên Planner rồi Evaluator, mỗi lần biểu đồ cột nhỏ bên cạnh hiện "?" ở đỉnh; dưới biểu đồ chữ xám nhỏ "chưa có bản Planner + Generator không Evaluator". Dòng chữ lớn cuối cảnh: "Chỉ giữ được một vai ngoài Generator: Planner hay Evaluator?" và biểu tượng bình luận.
Còn một câu hỏi chưa có đáp án. Nếu chỉ thêm được một vai cạnh generator, bạn chọn planner viết tiêu chí trước, hay evaluator chấm và đòi sửa sau? Dự án không có bản planner mà thiếu evaluator. Bốn phẩy chín là của planner và evaluator cùng lúc, trong một lần chạy, nên chưa tách được phần của riêng planner. Hãy chạy thử và để lại con số trong bình luận. Tập sau: ứng dụng chạy mà vẫn sai, và cách quan sát để gỡ lỗi khi đang chạy.
