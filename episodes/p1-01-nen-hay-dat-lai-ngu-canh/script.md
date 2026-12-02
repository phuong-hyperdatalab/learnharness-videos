# P1-01 · Tác vụ dài mất liên tục: nén hay đặt lại ngữ cảnh

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-01-nen-hay-dat-lai-ngu-canh/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F11 (mô phỏng từng vòng), mở H1 (con số bất ngờ), kết E3 (checklist 3 dòng). Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng và tài liệu dsh, không dịch nguyên văn. Cửa sổ một triệu token và các mức 20%, 45%, 70% trong mô phỏng là số minh họa. Số liệu nén của dsh (ngưỡng floor(min(W × 0,8, W − O − B)) với B = 65.536 token; giữ nguyên văn 16% của W − O, tức cửa sổ trừ trần đầu ra) là giá trị mặc định ghi trong README của gói ở HEAD; dsh đang là bản developer preview nên các tỉ lệ này có thể đổi. Các mẫu PROGRESS.md và DECISIONS.md trong bài giảng là ví dụ giả định.

Nguồn: L05 (lhe@fe2c4eb) — docs/vi/lectures/lecture-05-why-long-running-tasks-lose-continuity/index.md; DSH-COMPACTION (dsh@841f76d) — packages/compaction/README.md, compaction-basic/README.md, command-compact/README.md.

## s01-muoi-sau-phan-tram
> [Manim · Cảnh 1] Nền trống. Con số cyan rất lớn "16%" hiện giữa khung. Nó thu nhỏ lên trên, bên dưới hiện một thanh ngữ cảnh dài đầy các khối tin nhắn. Phần đuôi bên phải sáng cyan, nhãn "giữ nguyên văn". Toàn bộ phần bên trái co lại thành một thẻ vàng nhỏ "tóm tắt", trên thẻ hiện dấu hỏi trắng. Dòng nguồn nhỏ: "packages/compaction, dsh@841f76d".
Mười sáu phần trăm. Khi hội thoại gần chạm giới hạn ngữ cảnh, DeepSeek Harness, gọi tắt là dsh, chỉ giữ nguyên văn phần mới nhất, cỡ mười sáu phần trăm cửa sổ sau khi chừa chỗ cho câu trả lời. Phần cũ hơn co thành một bản tóm tắt. Vậy cái gì sống sót, và cái gì biến mất?

## s02-cua-so-co-han
> [Manim · Cảnh 2] Hộp lớn nhãn "Cửa sổ ngữ cảnh" (viền trắng). Bên trên ba nhãn kích thước "128K", "200K", "1M" lần lượt thay nhau. Các khối tint đổ vào hộp: "hiểu codebase", "lịch sử quyết định", "kết quả công cụ", "hội thoại". Hộp đầy, tràn đỏ dù nhãn đã là "1M". Cuối cảnh hộp tách hai lối: "nén" (cyan) và "đặt lại" (tím). Dòng nguồn nhỏ: "L05, Learn Harness Engineering".
Cơ chế gói trong một câu: cửa sổ ngữ cảnh có hạn, nên tới lúc phải bỏ bớt. Dù cửa sổ là một trăm hai mươi tám nghìn, hai trăm nghìn hay một triệu token, tác vụ đủ dài vẫn làm nó cạn. Agent phải hiểu codebase, nhớ các quyết định của mình, đọc kết quả công cụ và giữ mạch hội thoại. Những thứ đó phình nhanh hơn tốc độ cửa sổ được mở rộng. Khi đầy, chỉ còn hai lối: nén, hoặc đặt lại.

## s03-thanh-do-day-dan
> [Manim · Cảnh 3] Thanh ngữ cảnh nằm ngang, nhãn "cửa sổ 1M token (minh họa)". Vạch cyan đứng nhãn "ngưỡng: tối đa 80%". Góc trên phải bộ đếm "lượt 1", "lượt 2", "lượt 3"… Mỗi lượt thêm khối tin nhắn (cyan), lời gọi công cụ (trắng), kết quả công cụ (tint xám); số phần trăm trên thanh nhảy 20%, 45%, 70%. Lượt cuối một khối "kết quả công cụ" rất to đẩy thanh vượt vạch, hình chậm lại, thanh chuyển đỏ. Dòng nhỏ: "số minh họa".
Giờ chạy mô phỏng, với cửa sổ minh họa một triệu token. Mỗi lượt, agent thêm tin nhắn, lời gọi công cụ và kết quả trả về. Thanh đo nhích dần: hai mươi, bốn mươi lăm, bảy mươi phần trăm. Trước mỗi bước, dsh đo áp lực token. Ngưỡng mặc định là tám mươi phần trăm cửa sổ, hoặc sớm hơn nếu phải chừa chỗ cho câu trả lời và một khoảng dự phòng. Rồi một lần đọc file trả về khối kết quả khổng lồ, và thanh vượt vạch.

## s04-cat-gon-ket-qua
> [Manim · Cảnh 4] Thanh vẫn đỏ, vượt vạch. Nhóm viền đứt nét nhãn "dsh · tool-result-pruner" (tím) hiện bên trái. Kéo cắt chạy qua khối "kết quả công cụ" to, khối co lại còn một phần ba. Nhãn nhỏ xanh lá: "không gọi mô hình". Nhánh rẽ: "dưới ngưỡng → bỏ qua tóm tắt" (mờ). Thanh tụt chút ít nhưng vẫn đứng trên vạch, nhãn đỏ "vẫn quá ngưỡng".
Bước đầu tiên khi chạm ngưỡng chưa phải tóm tắt. Bản dsh dựng sẵn có gắn bộ cắt gọn, nên nó cắt ngắn những kết quả công cụ quá khổ trước. Bước này không gọi mô hình. Nếu cắt xong mà hội thoại đã nằm dưới ngưỡng, dsh bỏ qua luôn phần tóm tắt. Bộ cắt chỉ chạy khi ngưỡng đã bị chạm, hội thoại còn nhẹ thì không bị đụng tới. Khối kết quả co lại, nhưng thanh vẫn đứng trên vạch.

## s05-tom-tat-giu-duoi
> [Manim · Cảnh 5] Phần đầu thanh (các khối cũ nhất) được khung lại, mỗi cặp "gọi công cụ + kết quả" nối bằng ngoặc trắng nhỏ, rồi cả đoạn gom thành một thẻ vàng "tóm tắt". Đuôi phải giữ nguyên, nhãn cyan "16% của (W − O)". Chú thích nhỏ: "W: cửa sổ · O: trần đầu ra". Thẻ "+1 lượt gọi mô hình" (trắng) hiện cạnh thẻ tóm tắt. Bộ đếm "lần nén: 1". Thanh tụt xuống dưới vạch, chuyển cyan.
Vẫn quá ngưỡng, dsh tóm tắt. Nó lấy đoạn lịch sử cũ nhất, giữ trọn từng cặp lời gọi và kết quả công cụ, rồi thay cả đoạn bằng một tin nhắn tóm tắt. Phần mới nhất được giữ nguyên văn, bằng mười sáu phần trăm của cửa sổ sau khi trừ trần đầu ra. Mỗi lần tóm tắt tốn thêm một lượt gọi mô hình. Thanh tụt xuống dưới vạch, và hội thoại chạy tiếp từ bản tóm tắt.

## s06-khung-tam-muc
> [Manim · Cảnh 6] Một `icon_doc` lớn nhãn "checkpoint", tám mục hiện dần theo thứ tự: "Yêu cầu và ý định", "Khái niệm kỹ thuật", "File và code", "Lỗi và cách sửa", "Việc còn dang dở", "Đang làm", "Bước tiếp theo", "Bối cảnh then chốt". Mục cuối sáng vàng, chú thích "quyết định + lý do". Cuối cảnh bộ đếm "lần nén: 2": thẻ tóm tắt cũ trượt vào checkpoint mới, nhãn "gộp, bỏ điều đã cũ".
Bản tóm tắt không viết tự do. dsh bắt mô hình điền một khung tám mục theo thứ tự cố định: yêu cầu ban đầu, khái niệm kỹ thuật, file và code, lỗi và cách sửa, việc dang dở, việc đang làm, bước kế tiếp. Mục cuối là bối cảnh then chốt, nơi ghi quyết định kèm lý do. Tới lần nén thứ hai, bản tóm tắt cũ được gộp vào bản mới: điều còn đúng thì giữ, điều đã cũ thì bỏ.

## s07-diem-gay-mat-vi-sao
> [Manim · Cảnh 7] Hình chậm lại. Hai cột: trái "Cái gì" (xanh lá) với `icon_doc` "code"; phải "Vì sao" (vàng) với thẻ "chọn B vì…", "bỏ tối ưu vì…". Mũi tên "tóm tắt" chạy qua: cột trái giữ nguyên, cột phải mờ dần rồi gạch đỏ. `icon_agent` phiên sau xóa thẻ "chọn B", nhãn đỏ "tối ưu hóa nhầm". Dưới cùng thẻ đỏ nhỏ: "không nén được: system prompt · danh sách công cụ · một lời gọi công cụ khổng lồ".
Đây là điểm gãy. Code là phần cái gì, còn các bước lập luận ở giữa chứa phần vì sao: vì sao chọn phương án B thay vì A. Khi tóm tắt, cái gì thường còn, vì sao dễ rơi mất. Phiên sau thấy code mà không biết lý do, rồi tối ưu hóa đi một quyết định có chủ đích. Nén cũng không thu nhỏ được lời nhắc hệ thống, danh sách công cụ, hay một lời gọi công cụ khổng lồ không chia được.

## s08-lo-lang-ngu-canh
> [Manim · Cảnh 8] Thanh ngữ cảnh gần đầy (đỏ). `icon_agent` chạy vội qua ba thẻ: "làm nốt cho xong", "bỏ bước xác minh" (X đỏ), "chọn cách dễ". Nhãn cyan lớn "context anxiety". Hình phụ: tờ bài thi trắc nghiệm, đồng hồ sắp hết, các ô được tô vội. Cuối cảnh thanh co lại sau khi nén nhưng `icon_agent` vẫn chạy vội, nhãn đỏ "nén không chữa được". Dòng nguồn nhỏ: "Anthropic, dẫn trong L05".
Bài giảng còn dẫn một quan sát của Anthropic. Khi ngữ cảnh gần cạn, agent có xu hướng vội kết thúc: làm nốt cho xong, bỏ bước xác minh, chọn cách dễ thay vì cách tốt. Anthropic dùng tên context anxiety, tạm hiểu là lo lắng ngữ cảnh, giống thí sinh thấy sắp hết giờ thì tô bừa phần trắc nghiệm còn lại. Nén không xóa được chứng này, vì agent vẫn biết ngữ cảnh từng rất lớn.

## s09-thu-cua-so-con-128k
> [Manim · Cảnh 9] Thanh ngữ cảnh co từ nhãn "1M" xuống "128K". Ở đầu phải thanh, một khối xám nhãn "khoảng dự phòng B = 65.536 token" chiếm gần nửa thanh; cạnh nó khối nhỏ "O: trần đầu ra". Vạch ngưỡng cyan trượt từ "80%" xuống dưới "50%". Bộ đếm lượt chạy lại từ "lượt 1", thanh chạm vạch sớm hơn hẳn. Dòng nhỏ: "developer preview · tỉ lệ có thể đổi".
Đổi một tham số rồi chạy lại: thu cửa sổ xuống một trăm hai mươi tám nghìn token. Riêng khoảng dự phòng mặc định, sáu mươi lăm nghìn năm trăm ba mươi sáu token, đã chiếm khoảng một nửa cửa sổ, cộng thêm trần đầu ra, nên ngưỡng nén tụt xuống dưới năm mươi phần trăm. Cửa sổ nhỏ thì đặt khoảng dự phòng riêng, nhỏ hơn mặc định. Muốn nén sớm hơn thì hạ tỉ lệ ngưỡng. dsh còn là developer preview, các tỉ lệ này có thể đổi.

## s10-doi-mo-hinh
> [Manim · Cảnh 10] Hai thẻ cạnh nhau. Trái "Sonnet 4.5": thanh "lo lắng ngữ cảnh" cao (đỏ), dưới là nhãn "đặt lại = cốt lõi". Phải "Opus 4.5": thanh thấp (xanh lá), nhãn "nén là đủ". Dưới cùng nhánh "đặt lại" (tím): xóa sạch, phiên mới đọc ba `icon_doc` vàng, nhãn xanh "đầu óc sạch", nhãn đỏ "chỉ tốt bằng file bàn giao". Thẻ cyan: "Harness theo mô hình mục tiêu". Dòng nguồn nhỏ: "Anthropic, dẫn trong L05".
Đổi mô hình thì kết quả cũng khác. Anthropic ghi nhận với Sonnet bốn chấm năm, lo lắng ngữ cảnh nặng đến mức chỉ nén là không đủ, và đặt lại ngữ cảnh thành phần cốt lõi của harness. Với Opus bốn chấm năm, hành vi này giảm hẳn, nén đã đủ. Đặt lại là xóa sạch, mở phiên mới, dựng lại từ file đã lưu: đầu óc sạch, nhưng chỉ tốt bằng file bàn giao. Không có lối thắng tuyệt đối; harness phải theo mô hình nó phục vụ.

## s11-tan-ca-ghi-lai
> [Manim · Cảnh 11] `icon_agent` ở giữa, bốn nhánh ra: `icon_doc` "PROGRESS.md" (vàng), `icon_doc` "DECISIONS.md" (vàng), "git commit" (xanh lá), `icon_doc` "AGENTS.md: vào ca / tan ca" (tím). Bốn mũi tên hội tụ vào "Phiên 2" (cyan), nhãn "nối tiếp nhanh". Dòng nhỏ: "mẫu trong L05 là ví dụ giả định".
Quy tắc rút ra: dù nén hay đặt lại, hãy coi agent như kỹ sư mất trí nhớ ngắn hạn sau mỗi ca. Trước khi tan ca, nó ghi lại việc đã làm, vì sao, và bước tiếp theo. Bốn thứ đi cùng nhau: file tiến độ, nhật ký quyết định, git commit sau mỗi đơn vị việc, và thói quen vào ca, tan ca ghi trong AGENTS chấm md. Thước đo là chi phí dựng lại: phiên mới mất bao lâu để làm việc được.

## s12-ba-dong-kiem-tra
> [Manim · Cảnh 12] Nền trống, checklist ba dòng hiện lần lượt, mỗi dòng một ô vuông trắng tự đánh dấu xanh lá: "☐ PROGRESS.md: test xanh/đỏ, việc xong, bước tiếp", "☐ DECISIONS.md: quyết định + lý do", "☐ > 60% cửa sổ → bắt đầu bàn giao". Giữ checklist trên màn hình. Cuối cảnh, góc dưới phải một thẻ tím nhỏ "Phiên đầu tiên: pha khởi tạo".
Ba dòng để kiểm repo của bạn. Một, file tiến độ PROGRESS chấm md ghi test nào đang xanh hay đỏ, việc đã xong và bước tiếp theo. Hai, file DECISIONS chấm md ghi mỗi quyết định kèm lý do. Ba, tác vụ ngắn cứ làm gọn trong một phiên, còn tác vụ ngốn hơn sáu mươi phần trăm cửa sổ thì bắt đầu chuẩn bị bàn giao. Riêng phiên đầu tiên, khi repo chưa có file nào để đọc, cần một pha khởi tạo tách riêng.
