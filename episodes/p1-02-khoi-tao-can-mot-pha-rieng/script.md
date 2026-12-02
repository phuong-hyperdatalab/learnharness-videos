# P1-02 · Khởi tạo cần một pha riêng

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p1-02-khoi-tao-can-mot-pha-rieng/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F1 (Phản biện hiểu lầm), mở H6 (Niềm tin phổ biến), kết E6 (Nối tập sau theo nội dung). Hình chủ đạo: thẻ niềm tin màu vàng bị gạch dần qua từng cảnh, bằng chứng dựng thành bảng và đồ thị bên cạnh, kết bằng sơ đồ hai pha.
Độ dài mục tiêu khoảng 6,5 phút (980 từ đọc, 12 đoạn). Lời và hình tự soạn, diễn đạt lại ý của bài giảng, không dịch nguyên văn. Các con số phút và phần trăm (20 phút, 10 phút, dưới 3 phút, khoảng 60%, 3–4 phiên) là ví dụ bài giảng kể lại, không kèm nghiên cứu công bố, nên lời đọc và dòng nguồn trên hình nói rõ là minh họa.

Nguồn: L06 (lhe@fe2c4eb) — docs/vi/lectures/lecture-06-why-initialization-needs-its-own-phase/index.md.

## s01-cu-de-agent-tu-lo
> [Manim · Cảnh 1] Thẻ niềm tin lớn màu vàng giữa khung: "Cứ để agent vừa dựng môi trường vừa code". Bên dưới `icon_agent` (cyan) cạnh hai khối tint nhỏ nối bằng dấu cộng: "dựng môi trường" (tím) và "viết tính năng" (cyan). Dòng nhỏ xám: "niềm tin phổ biến".
Nhiều người dùng agent lập trình tin một điều nghe rất hợp lý: cứ giao việc, để agent vừa dựng môi trường vừa code, thiếu gì nó tự cài. Đỡ tốn một phiên, mà mô hình bây giờ cũng đủ giỏi để tự xoay xở. Tập này đặt niềm tin đó cạnh bài giảng sáu của khóa Learn Harness Engineering, để xem nó gãy ở chỗ nào, và vì sao.

## s02-vi-sao-nghe-hop-ly
> [Manim · Cảnh 2] Thẻ niềm tin thu nhỏ lên góc trên phải. Giữa khung khối tint "Phiên 1" với tick xanh lá "tính năng chạy được" và bong bóng cyan "agent còn nhớ: đã cài gì, test ở đâu". Bên phải khối "Phiên 2" mờ, chỉ có một dấu hỏi trắng.
Niềm tin này có phần đúng. Trộn hai việc trong một phiên vẫn thường ra kết quả: cuối phiên, repo có code chạy được, tính năng đầu tiên đã xong. Suốt phiên đó mọi thứ trông ổn, vì agent còn nhớ mình đã cài gì, đặt test ở đâu, chọn thư viện nào. Có điều, trí nhớ ấy nằm trong ngữ cảnh của phiên chứ không nằm trong repo. Nó chỉ lộ ra khi phiên kết thúc.

## s03-hai-muoi-phut-do-du-an
> [Manim · Cảnh 3] Terminal title "agent": `$ thêm tính năng tìm kiếm`, rồi lần lượt dòng đỏ `# test: chưa cấu hình xong`, dòng đỏ `# migration: sai định dạng`. Bên phải đồng hồ hiện "20 phút", rồi "+10 phút" (đỏ). Thẻ niềm tin ở góc nhận nét gạch đỏ đầu tiên. Dòng nguồn nhỏ: "ví dụ minh họa, L06".
Bằng chứng ngược đầu tiên là một cảnh mà bài giảng dùng làm ví dụ minh họa. Bạn mở phiên mới, bảo agent thêm tính năng tìm kiếm. Nó lao vào code ngay. Hai mươi phút sau mới phát hiện khung test chưa cấu hình xong, mất thêm mười phút sửa, rồi lại vấp script migration cơ sở dữ liệu sai định dạng. Tính năng cuối cùng cũng xong, nhưng phần lớn phiên đã đổ vào việc tìm hiểu dự án chạy ra sao.

## s04-phien-hai-khong-biet-gi
> [Manim · Cảnh 4] Cái cân: đĩa trái "code tính năng" (cyan, nặng, hạ xuống, nhãn "thấy ngay"), đĩa phải "hạ tầng" (tím, nhẹ, nhãn "giá trị ở phiên sau"). Ba thẻ nhỏ rơi khỏi đĩa phải, gạch đỏ: "test chưa chạy thử", "lint quá lỏng", "không có file tiến độ". Rồi `icon_agent` mới ở "Phiên 2" với ba dấu hỏi đỏ: "chạy thế nào?", "test ở đâu?", "tới đâu rồi?".
Vì sao lại thế? Khi hai việc trộn vào nhau, agent phải theo đuổi hai mục tiêu cùng lúc mà không ai xếp thứ tự ưu tiên. Nó sẽ nghiêng về code tính năng, vì đó là thứ thấy ngay. Hạ tầng thành việc tiện tay: khung test có cấu hình nhưng chưa ai chạy thử, lint đặt cho có, không có file tiến độ. Sang phiên thứ hai, agent mới không biết chạy dự án thế nào, test nằm đâu, việc đang tới đâu.

## s05-ba-chi-phi-an
> [Manim · Cảnh 5] Ba thẻ tint hiện lần lượt. Đỏ "Code chưa xác minh tích tụ" với chồng khối cao dần. Vàng "Ngân sách ngữ cảnh" với thanh bị phần tím "khởi tạo" chiếm hơn nửa. Đỏ "Giả định ngầm": hai `icon_doc` "Vitest" và "Jest" cùng tồn tại, nhãn "bảo trì x2". Thẻ niềm tin nhận nét gạch thứ hai.
Còn ba cái giá khó thấy hơn. Một, code viết trước khi có khung test là code chưa xác minh; thêm test rồi mới thấy thiết kế sai, code càng nhiều thì phần phải đập đi càng lớn. Hai, cài môi trường và đọc cấu trúc dự án ăn mất một mảng lớn ngân sách ngữ cảnh, phần còn lại không đủ làm trọn tính năng. Ba, giả định ngầm: phiên đầu chọn Vitest mà không ghi lại, phiên sau thêm Jest, thế là repo nuôi hai khung test.

## s06-mong-va-tuong
> [Manim · Cảnh 6] Hai khối tint cạnh nhau: "Khởi tạo" (tím) nhãn "tối ưu: độ tin cậy cho mọi phiên sau"; "Triển khai" (cyan) nhãn "tối ưu: số tính năng được xác minh". Bên dưới móng tím, tường cyan xây trên móng. Rồi nhóm viền đứt nét "Phiên 1: Initializer" (tím) sinh bốn `icon_doc`: "init.sh", "file tiến độ", "danh sách tính năng", "commit đầu tiên"; mũi tên trắng nhãn "đọc" sang chuỗi khối "Phiên 2, 3..." (cyan). Dòng nguồn nhỏ: "Anthropic, Effective harnesses for long-running agents (dẫn trong L06)".
Mô hình đúng: đây là hai loại việc. Triển khai nhắm tới số tính năng đã xác minh. Khởi tạo nhắm tới độ tin cậy của mọi phiên về sau. Như móng và tường, thước đo khác nhau. Công trình về agent chạy dài của Anthropic làm đúng vậy: phiên đầu chỉ dành cho agent khởi tạo, viết script init chấm sh, file tiến độ, danh sách tính năng và commit Git đầu tiên. Các phiên sau đọc lại trạng thái đó, mỗi lần một tính năng.

## s07-repo-la-ban-ghi
> [Manim · Cảnh 7] `icon_doc` lớn "repo" (tím) ở giữa, nhãn "bản ghi hoạt động". Ba `icon_agent` nhỏ "phiên 1", "phiên 2", "phiên 3" lần lượt đi vào và chỉ đọc repo. Bên cạnh nhánh sai mờ: ba agent tự đoán, mỗi con một dấu hỏi đỏ "quy ước?". Dòng nguồn nhỏ: "OpenAI, Harness engineering (dẫn trong L06)".
Hướng dẫn harness engineering của OpenAI cho Codex nói cùng ý theo cách khác: repo là bản ghi hoạt động của dự án. Cấu trúc vận hành phải rõ ngay từ lần chạy đầu. Nếu không, phiên nào cũng tự đoán lại quy ước, và mỗi lần đoán là một lần có thể đoán khác, như chuyện Vitest với Jest.

## s08-nam-dau-ra-khoi-tao
> [Manim · Cảnh 8] Nhóm "Đầu ra của khởi tạo" (tím). Năm chip đánh số hiện lần lượt: 1 "Môi trường chạy được", 2 "Test mẫu pass" (xanh lá), 3 "Danh sách sẵn sàng" (`icon_doc`, vàng), 4 "Phân rã tác vụ" (vàng), 5 "Commit checkpoint" (xanh lá). Góc dưới nhãn đỏ bị gạch: "code nghiệp vụ".
Vậy phiên khởi tạo làm ra gì? Hạ tầng, không một dòng code nghiệp vụ. Một, môi trường chạy được: dependency đã cài, dự án khởi động không lỗi. Hai, ít nhất một test mẫu pass, chứng minh khung test cấu hình đúng. Ba, danh sách sẵn sàng ghi lệnh cài, chạy, test và trạng thái hiện tại. Bốn, danh sách tác vụ có thứ tự, mỗi tác vụ kèm tiêu chí chấp nhận, như một file test phải pass. Năm, một commit sạch làm điểm xuất phát.

## s09-bon-dieu-kien-ban-giao
> [Manim · Cảnh 9] Bốn ô vuông xếp 2x2, tick xanh lá lần lượt: "Chạy được", "Test được", "Thấy tiến độ", "Chọn được bước tiếp". Bên dưới khối cyan "Luôn sẵn sàng bàn giao", `icon_agent` mới bước vào repo, nhãn "chỉ đọc repo". Bên phải `icon_doc` "template" (tím) với nhãn "từ mẫu, không từ thư mục rỗng".
Khởi tạo xong khi nào? Khi đạt đủ bốn điều kiện: chạy được, test được, thấy tiến độ, và chọn được bước tiếp theo. Mục tiêu là dự án lúc nào cũng sẵn sàng bàn giao: một agent hoàn toàn mới chỉ đọc repo, không cần ai giải thích, vẫn làm tiếp được. Để phiên này đỡ nặng, đừng bắt đầu từ thư mục rỗng. Dùng template có sẵn cấu trúc, dependency và khung test, rồi chỉ khởi tạo phần riêng của dự án.

## s10-hai-cach-cho-du-an-react
> [Manim · Cảnh 10] Hai làn ngang. Làn trên đỏ "Trộn lẫn": Phiên 2 có đoạn đỏ "khoảng 20 phút dò dự án". Làn dưới xanh lá "Khởi tạo riêng": Phiên 1 tím "chỉ khởi tạo", Phiên 2 có đoạn nhỏ "dưới 3 phút". Thẻ cam "Tái thiết lập cộng dồn: cao hơn khoảng 60%". Rồi đồ thị hai đường chi phí cộng dồn: đường tím "khởi tạo riêng" bắt đầu cao hơn, bị đường đỏ "trộn lẫn" vượt ở khoảng phiên 3–4, nhãn cyan "khoản trả trước". Thẻ niềm tin bị gạch hết. Dòng nguồn nhỏ: "L06, số liệu không kèm phép đo công bố, xem như minh họa".
Bài giảng đặt hai cách cạnh nhau cho một dự án React. Bài gọi đây là ví dụ thật nhưng không dẫn phép đo nào, nên hãy coi các con số dưới đây là minh họa. Trộn lẫn thì phiên hai mất khoảng hai mươi phút dò lại dự án. Tách riêng, với Vitest, React Testing Library, một test mẫu pass và một commit, thì phiên hai bắt nhịp chưa tới ba phút. Cộng dồn, trộn lẫn tốn thời gian tái thiết lập nhiều hơn khoảng sáu mươi phần trăm, và phần bỏ thêm được ước tính thu hồi sau chừng ba đến bốn phiên.

## s11-cai-gia-cua-tach-pha
> [Manim · Cảnh 11] Thẻ niềm tin gạch hết, một góc nhỏ sáng lại màu vàng: "đúng nếu chỉ nhìn phiên 1". Bên dưới hai khối: đỏ nhạt "một phiên chưa có tính năng" và tím "template thu nhỏ phiên khởi tạo". Cuối cảnh hai đồng hồ cyan: "thời gian tới test pass đầu tiên" và "tỷ lệ phiên sau xong việc không cần kiến thức ngầm".
Vậy niềm tin cũ sai hoàn toàn? Không hẳn. Chỉ nhìn phiên đầu, trộn lẫn trông nhanh hơn vì tính năng ra sớm. Tách pha thì chịu một phiên chưa có tính năng để khoe, khoản đó chỉ thu hồi ở các phiên sau. Template làm khoản này nhỏ lại. Để biết mình làm đúng chưa, theo dõi hai chỉ số: thời gian từ lúc bắt đầu tới test pass đầu tiên, và tỷ lệ phiên sau xong việc mà không cần kiến thức ngầm.

## s12-giao-viec-theo-hai-pha
> [Manim · Cảnh 12] Terminal title "INIT-CHECK.md": `## Danh sách chấp nhận khởi tạo`, `- [ ] Lệnh cài đặt chạy thành công từ đầu`, `- [ ] Lệnh test có ít nhất 1 test pass`, `- [ ] Agent mới trả lời: chạy và test thế nào?`, `- [ ] Có file tác vụ, ít nhất 3 tác vụ`, `- [ ] Tất cả đã commit`. Cuối cảnh thẻ niềm tin cũ được thay bằng thẻ tím "Phiên 1 khởi tạo, phiên 2 mới code", rồi một dấu hỏi cyan lớn: "agent trần hay harness tối giản?".
Vậy hãy giao việc theo hai pha. Phiên đầu chỉ khởi tạo, và chỉ xong khi qua danh sách chấp nhận trên màn hình: cài đặt chạy thành công từ đầu, có test pass, agent mới tự biết chạy và test thế nào, có file tác vụ, mọi thứ đã commit. Từ phiên hai mới code. Còn một câu hỏi: harness tối giản đặt sẵn trong repo, so với agent trần chỉ có prompt, khác nhau bao nhiêu khi đếm tính năng thật sự chạy được?
