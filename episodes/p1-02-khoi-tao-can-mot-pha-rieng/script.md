# P1-02 · Khởi tạo cần một pha riêng

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-02-khoi-tao-can-mot-pha-rieng/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Độ dài mục tiêu khoảng 6,5 phút (khoảng 950 từ đọc). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Các con số phút và phần trăm (20 phút, 10 phút, dưới 3 phút, khoảng 60%, 3–4 phiên) là ví dụ bài giảng kể lại, không kèm nghiên cứu công bố, nên lời đọc nói rõ là ví dụ minh họa.

Nguồn: L06 (lhe@fe2c4eb) — docs/vi/lectures/lecture-06-why-initialization-needs-its-own-phase/index.md và code/initializer-output-checklist.md, code/init.sh.

## s01-hook
> [Manim · Cảnh 1] Terminal title "agent": `$ thêm tính năng tìm kiếm`, rồi lần lượt dòng đỏ `# test: chưa cấu hình`, dòng đỏ `# migration: sai định dạng`. Bên phải đồng hồ chạy "20 phút", "+10 phút" (đỏ). Thanh ngang chia hai màu: phần lớn đỏ "tìm hiểu dự án", phần nhỏ cyan "viết tính năng". Dòng nguồn nhỏ: "ví dụ minh họa, L06".
Bạn mở một phiên agent mới và gõ: thêm tính năng tìm kiếm. Agent lao vào code ngay. Hai mươi phút sau nó mới phát hiện khung test chưa cấu hình, mất thêm mười phút sửa, rồi lại vấp script migration sai định dạng. Cuối cùng tính năng cũng xong, nhưng phần lớn phiên đã dùng để tìm hiểu dự án chạy thế nào. Đây là ví dụ minh họa trong bài giảng, nhưng chắc bạn thấy quen. Hãy xem từng bước.

## s02-two-jobs
> [Manim · Cảnh 2] Hai khối tint đặt cạnh nhau. Trái: "Khởi tạo" (tím) với nhãn "tối ưu: độ tin cậy cho mọi phiên sau". Phải: "Triển khai" (cyan) với nhãn "tối ưu: số tính năng được xác minh". Bên dưới hình móng nhà (tím) và bức tường (cyan) xây trên móng.
Bài giảng sáu của khóa Learn Harness Engineering tách hai loại việc mà ta hay gộp làm một. Triển khai nhắm tới số tính năng làm xong và đã được xác minh. Khởi tạo nhắm tới thứ khác: làm cho mọi phiên triển khai về sau chạy tin cậy và nhanh. Giống như móng và tường. Cả hai đều cần, nhưng thước đo của chúng khác nhau, nên không nên làm chung trong một phiên.

## s03-why-mixing-fails
> [Manim · Cảnh 3] `icon_agent` (cyan) đứng trước cái cân. Đĩa trái "code tính năng" (cyan, nặng, hạ xuống, nhãn "thấy ngay"). Đĩa phải "hạ tầng" (tím, nhẹ, nhãn "giá trị ở phiên sau"). Các thẻ nhỏ rơi khỏi đĩa phải, gạch đỏ: "test chưa xác minh", "lint quá lỏng", "không có file tiến độ".
Khi trộn hai việc, agent phải tối ưu cùng lúc hai mục tiêu. Không ai đặt thứ tự ưu tiên, nó sẽ nghiêng về code tính năng, vì đó là thứ thấy ngay. Hạ tầng thì giá trị chỉ lộ ra ở phiên sau, nên bị làm qua loa. Khung test có cấu hình nhưng chưa ai chạy thử. Quy tắc lint đặt cho có. Không có file tiến độ nào. Phiên đầu không thấy vấn đề, vì agent vẫn nhớ mình vừa làm gì. Sang phiên thứ hai, agent mới không biết chạy dự án ra sao, test nằm đâu, việc đang tới đâu.

## s04-hidden-costs
> [Manim · Cảnh 4] Ba thẻ tint xuất hiện lần lượt. Thẻ đỏ "Code chưa xác minh tích tụ" với chồng khối cao dần. Thẻ vàng "Ngân sách ngữ cảnh" với thanh bị chiếm hơn nửa bởi phần tím "khởi tạo". Thẻ đỏ "Giả định ngầm": hai `icon_doc` "Vitest" và "Jest" cùng tồn tại, nhãn "bảo trì x2".
Còn ba cái giá khó thấy hơn. Thứ nhất, code viết trước khi có khung test là code chưa được xác minh. Đến lúc thêm test, có khi bạn phát hiện thiết kế sai từ đầu, và code càng nhiều thì phần phải đập đi càng lớn. Thứ hai, ngân sách ngữ cảnh. Cài môi trường, dựng test, đọc cấu trúc dự án đã ăn mất một mảng lớn, phần còn lại không đủ để làm trọn tính năng. Thứ ba, giả định ngầm. Phiên đầu chọn Vitest làm khung test nhưng không ghi lại. Phiên sau không biết, lại thêm Jest. Thế là hai khung test cùng sống trong một repo.

## s05-anthropic
> [Manim · Cảnh 5] Nhóm viền đứt nét "Phiên 1: Initializer" (tím) sinh ra bốn `icon_doc`: "init.sh", "tệp tiến độ", "danh sách tính năng", "commit đầu tiên". Mũi tên trắng nhãn "đọc" sang chuỗi các khối "Phiên 2", "Phiên 3"... (cyan), mỗi khối có vòng nhỏ "1 tính năng → test → commit". Dòng nguồn nhỏ: "Anthropic, Effective harnesses for long-running agents (dẫn trong L06)".
Bài giảng dẫn công trình về agent chạy dài của Anthropic: họ dành hẳn phiên đầu tiên cho một agent khởi tạo. Agent này viết script init chấm sh, một tệp tiến độ, một danh sách tính năng và tạo commit Git đầu tiên. Các phiên code về sau đọc lại trạng thái đó, mỗi lần làm một tính năng, chạy test đầu cuối, commit rồi cập nhật tệp tiến độ. Hướng dẫn của OpenAI cho Codex cũng đi cùng hướng.

## s06-five-outputs
> [Manim · Cảnh 6] Nhóm "Đầu ra của khởi tạo" (tím). Năm chip đánh số hiện lần lượt: 1 "Môi trường chạy được", 2 "Test mẫu pass" (xanh lá), 3 "Danh sách sẵn sàng" (`icon_doc`, vàng), 4 "Phân rã tác vụ" (vàng), 5 "Commit checkpoint" (xanh lá). Góc dưới nhãn đỏ gạch: "code nghiệp vụ".
Vậy phiên khởi tạo làm ra cái gì? Không phải code nghiệp vụ, mà là hạ tầng. Một, môi trường chạy được: dependency đã cài, dự án khởi động không lỗi. Hai, khung test có ít nhất một test mẫu pass, để chứng minh bản thân khung test đã cấu hình đúng. Ba, một tài liệu sẵn sàng cho phiên sau: lệnh cài đặt, lệnh chạy, lệnh test, trạng thái hiện tại và cấu trúc thư mục. Bốn, danh sách tác vụ có thứ tự, mỗi tác vụ kèm tiêu chí chấp nhận rõ ràng, ví dụ một file test cụ thể phải pass. Năm, một commit Git sạch làm điểm xuất phát cho mọi việc sau.

## s07-readiness
> [Manim · Cảnh 7] Bốn ô vuông lớn xếp 2x2, đánh dấu tick xanh lần lượt: "Chạy được", "Test được", "Thấy tiến độ", "Chọn được bước tiếp". Bên dưới khối cyan "Luôn sẵn sàng bàn giao" với `icon_agent` mới bước vào repo, nhãn "chỉ đọc repo".
Làm sao biết khởi tạo đã xong? Thước đo không phải viết được bao nhiêu dòng code. Bài giảng dùng bốn điều kiện, thiếu một là chưa đạt. Chạy được. Test được. Nhìn thấy tiến độ. Và chọn được bước tiếp theo. Mục tiêu là dự án lúc nào cũng sẵn sàng bàn giao: một agent hoàn toàn mới chỉ cần đọc nội dung repo, không cần ai giải thích bằng lời, là tiếp tục được. Bài giảng cũng khuyên đừng bắt đầu từ thư mục rỗng. Dùng một template dự án có sẵn cấu trúc, dependency và khung test, rồi chỉ khởi tạo phần riêng của dự án.

## s08-example
> [Manim · Cảnh 8] Hai làn ngang. Làn trên đỏ "Trộn lẫn": Phiên 1 (khối dài), Phiên 2 có đoạn đỏ "khoảng 20 phút dò dự án". Làn dưới xanh lá "Khởi tạo riêng": Phiên 1 tím "chỉ khởi tạo", Phiên 2 có đoạn nhỏ "dưới 3 phút". Bên phải thẻ cam "Tái thiết lập cộng dồn: cao hơn khoảng 60%". Dòng nguồn nhỏ: "ví dụ minh họa, L06".
Bài giảng so sánh hai cách làm cho một dự án React, và đây cũng là ví dụ minh họa. Cách trộn lẫn: phiên một vừa dựng khung vừa làm tính năng đầu, nhưng không ghi lệnh chạy, lệnh test, không có tệp tiến độ. Phiên hai mất khoảng hai mươi phút chỉ để dò lại dự án. Cách tách riêng: phiên một chỉ khởi tạo, cấu hình Vitest với React Testing Library, viết một test mẫu pass, lập danh sách sẵn sàng và danh sách tác vụ, rồi commit. Phiên hai mất chưa tới ba phút để bắt nhịp. Cộng dồn cả dự án, cách trộn lẫn tốn thời gian tái thiết lập nhiều hơn khoảng sáu mươi phần trăm.

## s09-tradeoff
> [Manim · Cảnh 9] Đồ thị đơn giản: trục ngang "phiên 1, 2, 3, 4", hai đường chi phí cộng dồn. Đường tím "khởi tạo riêng" bắt đầu cao hơn rồi bị đường đỏ "trộn lẫn" vượt qua ở khoảng phiên 3–4. Nhãn cyan "khoản trả trước". Dòng nguồn nhỏ: "L06".
Đánh đổi ở đây khá rõ. Bạn bỏ ra thêm một phiên đầu mà chưa có tính năng nào để khoe. Theo bài giảng, phần đầu tư đó được thu hồi trong khoảng ba đến bốn phiên kế tiếp. Nên hãy coi nó là khoản trả trước, không phải chi phí thêm. Và hai chỉ số đáng theo dõi là thời gian từ lúc bắt đầu tới test pass đầu tiên, cùng tỷ lệ phiên sau làm xong việc mà không cần kiến thức ngầm.

## s10-do-it-now
> [Manim · Cảnh 10] Terminal title "READY.md": `## Danh sách chấp nhận khởi tạo`, `- [ ] Lệnh cài đặt chạy từ đầu`, `- [ ] Lệnh test có ít nhất 1 test pass`, `- [ ] Agent mới trả lời được: chạy thế nào?`, `- [ ] Có file tác vụ, ít nhất 3 tác vụ`, `- [ ] Tất cả đã commit`. Cuối cảnh thẻ video kế: "Dự án 1: chạy agent trần so với harness tối giản".
Việc bạn làm được ngay hôm nay: tạo trong repo của mình một file danh sách chấp nhận khởi tạo với năm dòng như trên màn hình. Rồi mở một phiên agent hoàn toàn mới, không kể gì thêm, để nó thử từng dòng chỉ bằng nội dung repo. Dòng nào trượt là chỗ harness của bạn cần gia cố. Video tiếp theo là dự án thực hành đầu tiên: chạy cùng một tác vụ với agent trần và với một harness tối giản, để tự mắt thấy khác biệt.
