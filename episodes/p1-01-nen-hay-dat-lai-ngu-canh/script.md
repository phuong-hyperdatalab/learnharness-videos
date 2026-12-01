# P1-01 · Tác vụ dài mất liên tục: nén hay đặt lại ngữ cảnh

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-01-nen-hay-dat-lai-ngu-canh/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 7 phút (khoảng 990 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng và tài liệu dsh, không dịch nguyên văn. Tình huống mở đầu là tình huống bài giảng dựng ra để minh họa, nên không nêu số phút cụ thể. Các mẫu PROGRESS.md và DECISIONS.md trong bài giảng là ví dụ giả định. Số liệu nén của dsh (ngưỡng 0,8; giữ lại 16% của W − O, tức cửa sổ trừ trần đầu ra) là giá trị mặc định ghi trong README của gói ở HEAD.

Nguồn: L05 (lhe@fe2c4eb) — docs/vi/lectures/lecture-05-why-long-running-tasks-lose-continuity/index.md; DSH-COMPACTION (dsh@841f76d) — packages/compaction/README.md, compaction-basic/README.md, command-compact/README.md.

## s01-hook
> [Manim · Cảnh 1] Terminal title "phiên 1": `$ claude` rồi các dòng chạy nhanh, thanh "ngữ cảnh" bên phải đầy dần từ cyan sang đỏ. Cắt sang terminal title "phiên 2": `icon_agent` (cyan) với bong bóng "Dự án này làm gì nhỉ?". Ba thẻ đỏ hiện lần lượt: "quyết định gì?", "sửa file nào?", "test ra sao?". Cuối cảnh: chữ "Phương án A?" đè lên thẻ "Phương án B" đã gạch.
Bạn giao cho agent một tính năng trọn vẹn. Nó làm gần xong thì ngữ cảnh cạn. Bạn mở phiên mới để làm tiếp, và agent không nhớ gì cả. Không nhớ đã quyết định gì, vì sao chọn phương án B thay vì A, đã sửa file nào, test đang xanh hay đỏ. Nó khám phá lại dự án từ đầu, rồi có khi chọn hướng khác hẳn. Hãy xem vì sao chuyện này xảy ra, và harness xử lý nó thế nào.

## s02-cua-so-huu-han
> [Manim · Cảnh 2] Một hộp lớn nhãn "Cửa sổ ngữ cảnh" (viền trắng). Các khối tint đổ vào lần lượt: "hiểu codebase", "lịch sử quyết định", "kết quả công cụ", "hội thoại". Hộp đầy, tràn đỏ. Bên trên ba chip "128K", "200K", "1M" lần lượt thay nhau, hộp vẫn tràn. Dòng nguồn nhỏ: "L05, Learn Harness Engineering".
Gốc của vấn đề là cửa sổ ngữ cảnh có giới hạn, và nâng cấp mô hình không giải quyết được chuyện này. Dù cửa sổ là một trăm hai mươi tám nghìn, hai trăm nghìn hay một triệu token, tác vụ đủ dài rồi cũng làm nó cạn. Vì agent còn phải hiểu codebase, nhớ các quyết định của mình, đọc kết quả công cụ và giữ mạch hội thoại, và những thứ đó phình nhanh hơn cửa sổ. Khi cửa sổ đầy, chỉ còn hai lối: nén, hoặc đặt lại. Và cả hai đều đánh mất một thứ gì đó.

## s03-cai-gi-va-vi-sao
> [Manim · Cảnh 3] Hai cột. Cột trái nhãn "Cái gì" (xanh lá): `icon_doc` "code". Cột phải nhãn "Vì sao" (vàng): thẻ "chọn B vì...", "bỏ tối ưu vì...". Một mũi tên "nén" chạy qua: cột trái giữ nguyên, cột phải mờ dần rồi gạch đỏ. Cuối cảnh `icon_agent` phiên sau với nhãn "tối ưu hóa" xóa mất thẻ "chọn B".
Thông tin agent tạo ra không quan trọng như nhau. Code là phần cái gì. Các bước lập luận ở giữa chứa phần vì sao: vì sao chọn thư viện này, vì sao bỏ qua một bước tối ưu. Khi tóm tắt, phần cái gì thường còn, phần vì sao dễ rơi mất. Phiên sau nhìn thấy code nhưng không biết lý do, và có thể tối ưu hóa đi mất một quyết định thiết kế có chủ đích. Bài giảng gọi khoảng cách giữa hiểu biết của agent và trạng thái thật của repo là trôi dạt. Mỗi lần sang phiên mới, trôi dạt lại tích thêm.

## s04-context-anxiety
> [Manim · Cảnh 4] Thanh ngữ cảnh gần đầy (đỏ). `icon_agent` chạy nhanh qua ba thẻ: "làm nốt cho xong", "bỏ bước xác minh" (X đỏ), "chọn cách dễ". Nhãn cyan lớn "context anxiety". Hình phụ: tờ bài thi trắc nghiệm, đồng hồ sắp hết, các ô được tô vội. Dòng nguồn nhỏ: "Anthropic, dẫn trong L05".
Còn một hiện tượng nữa. Bài giảng dẫn quan sát của Anthropic: khi agent cảm thấy ngữ cảnh sắp cạn, nó có xu hướng vội vàng kết thúc. Nó lao đi làm nốt phần đang dở, bỏ qua bước xác minh, hoặc chọn giải pháp đơn giản thay vì giải pháp tốt. Anthropic gọi đây là context anxiety, tạm hiểu là lo lắng ngữ cảnh. Giống như thí sinh thấy sắp hết giờ và tô bừa các câu trắc nghiệm còn lại.

## s05-nen-va-dat-lai
> [Manim · Cảnh 5] Hai nhánh từ một thanh ngữ cảnh đầy. Nhánh trái "Nén" (cyan): phần đầu hội thoại co lại thành một thẻ "tóm tắt", cùng phiên; nhãn xanh "giữ mạch", nhãn đỏ "mất vì sao", "vẫn lo lắng". Nhánh phải "Đặt lại" (tím): xóa sạch, phiên mới đọc ba `icon_doc` vàng; nhãn xanh "đầu óc sạch", nhãn đỏ "phụ thuộc file bàn giao".
Nén là tóm tắt phần đầu cuộc hội thoại ngay trong phiên đang chạy. Mạch làm việc liên tục, agent vẫn thấy mình đã làm gì. Nhưng phần vì sao hay bị mất, và theo bài giảng, nén không xóa được lo lắng ngữ cảnh. Đặt lại thì xóa sạch ngữ cảnh, mở phiên mới, dựng lại từ các file đã lưu. Phiên mới không còn cảm giác sắp hết giờ, nhưng nó chỉ tốt bằng các file bàn giao. File thiếu thông tin thì phiên mới đi sai hướng.

## s06-tuy-mo-hinh
> [Manim · Cảnh 6] Hai thẻ cạnh nhau. Trái "Sonnet 4.5": thanh "lo lắng ngữ cảnh" cao (đỏ), dưới là chip "đặt lại = cốt lõi". Phải "Opus 4.5": thanh thấp (xanh lá), chip "nén là đủ". Dưới cùng thẻ cyan: "Thiết kế harness theo mô hình mục tiêu". Dòng nguồn nhỏ: "Anthropic, dẫn trong L05".
Vậy chọn bên nào? Tùy mô hình. Bài giảng dẫn dữ liệu từ Anthropic: với Sonnet bốn chấm năm, lo lắng ngữ cảnh nặng đến mức chỉ nén là không đủ, và đặt lại ngữ cảnh trở thành phần cốt lõi của harness. Với Opus bốn chấm năm, hành vi này giảm hẳn, và nén đã đủ để quản lý ngữ cảnh. Không có cách nào thắng tuyệt đối. Harness phải được thiết kế theo mô hình mà nó phục vụ.

## s07-dsh-nen-tu-dong
> [Manim · Cảnh 7] Nhóm viền đứt nét nhãn "dsh · gói compaction" (tím). Thanh ngữ cảnh với vạch cyan ở 80%. Khi thanh chạm vạch: khối "kết quả công cụ quá lớn" bị cắt gọn trước (chip "pruner"), rồi phần lịch sử cũ co thành một thẻ "tóm tắt", phần mới nhất giữ nguyên nhãn "16% của (cửa sổ − chỗ trả lời)". Terminal nhỏ: `> /compact`. Dòng nguồn nhỏ: "packages/compaction, dsh@841f76d".
DeepSeek Harness, gọi tắt là dsh, bật sẵn tính năng nén. Theo tài liệu của gói, ngưỡng mặc định là tám mươi phần trăm cửa sổ, hoặc sớm hơn nếu cần chừa chỗ cho câu trả lời. Khi chạm ngưỡng, dsh có thể cắt gọn những kết quả công cụ quá lớn trước. Nếu vẫn chưa đủ, nó tóm tắt phần lịch sử cũ nhất, và giữ nguyên văn phần mới nhất, khoảng mười sáu phần trăm phần cửa sổ còn lại sau khi trừ chỗ dành cho câu trả lời. Nếu mô hình báo tràn ngữ cảnh, dsh nén rồi thử lại. Bạn cũng có thể gõ lệnh gạch chéo compact để nén ngay khi agent đang rảnh.

## s08-dsh-checkpoint
> [Manim · Cảnh 8] Một `icon_doc` lớn nhãn "checkpoint", các mục hiện dần: "Yêu cầu và ý định", "File và code", "Lỗi và cách sửa", "Việc còn lại", "Đang làm", "Bước tiếp theo", "Bối cảnh then chốt". Mục cuối sáng vàng, chú thích "quyết định + lý do". Bên dưới nhãn đỏ nhỏ: "không giảm được system prompt, công cụ".
Điều đáng học là cách dsh viết bản tóm tắt. Nó không tóm tắt tự do, mà bắt mô hình điền một khung cố định: yêu cầu ban đầu, file quan trọng, lỗi và cách sửa, việc dang dở, bước kế tiếp. Có hẳn một mục bối cảnh then chốt, ghi các quyết định kèm lý do. Đó là cách giữ lại phần vì sao. Nhưng nén vẫn có giới hạn. Nó không thu nhỏ được system prompt hay danh sách công cụ, và mỗi lần nén tốn thêm một lượt gọi mô hình.

## s09-file-ban-giao
> [Manim · Cảnh 9] `icon_agent` ở giữa, bốn nhánh ra bốn thẻ: `icon_doc` "PROGRESS.md" (vàng), `icon_doc` "DECISIONS.md" (vàng), "git commit" (xanh lá), `icon_doc` "AGENTS.md: vào ca / tan ca" (tím). Bốn mũi tên hội tụ vào "Phiên 2" (cyan), nhãn "nối tiếp nhanh". Dòng nhỏ: "mẫu trong L05 là ví dụ giả định".
Dù chọn nén hay đặt lại, bài giảng khuyên coi agent như một kỹ sư bị xóa trí nhớ ngắn hạn sau mỗi ca. Trước khi tan ca, nó phải ghi lại đủ để ca sau làm tiếp. Thứ nhất là file tiến độ, PROGRESS chấm md: việc đã xong, đang làm, vấn đề đã biết, bước tiếp theo. Thứ hai là nhật ký quyết định, DECISIONS chấm md: quyết định gì, vì sao, khi nào. Thứ ba là git commit sau mỗi đơn vị việc, message giải thích lý do. Thứ tư là thói quen vào ca và tan ca ghi trong AGENTS chấm md. Thước đo là chi phí dựng lại: phiên mới cần bao lâu để làm việc được.

## s10-lam-ngay
> [Manim · Cảnh 10] Terminal title "AGENTS.md": `## Khi bắt đầu phiên`, `1. Đọc PROGRESS.md, DECISIONS.md`, `2. Chạy lệnh kiểm tra của dự án`, `## Trước khi kết thúc phiên`, `1. Cập nhật PROGRESS.md`, `2. Kiểm tra lại rồi commit`. Bên phải thanh ngữ cảnh có vạch vàng 60% nhãn "chuẩn bị bàn giao". Cuối cảnh thẻ video kế: "Khởi tạo cần một pha riêng".
Việc bạn làm được ngay hôm nay: tạo file PROGRESS chấm md ở gốc repo, ghi việc đã xong, việc đang làm và bước tiếp theo. Rồi thêm vào AGENTS chấm md hai mục ngắn. Khi bắt đầu phiên: đọc file tiến độ và nhật ký quyết định, chạy lệnh kiểm tra của dự án. Trước khi kết thúc phiên: cập nhật file tiến độ, kiểm tra lại, rồi commit. Bài giảng còn gợi ý một ngưỡng: tác vụ ngốn hơn sáu mươi phần trăm cửa sổ ngữ cảnh thì bắt đầu chuẩn bị bàn giao. Video tiếp theo đi vào bước đầu tiên của chuỗi đó: vì sao khởi tạo dự án cho agent cần một pha riêng.
