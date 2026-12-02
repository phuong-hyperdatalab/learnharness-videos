# P5-07 · Dự án 7: vòng lặp đầu tiên

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p5-07-vong-lap-tu-dong-dau-tien/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F6 (Demo trực tiếp), mở H3 (lỗi trên màn hình), kết E1 (thử thách 15 phút). Độ dài mục tiêu khoảng 6 phút (khoảng 900 từ đọc). Lời và hình tự soạn, diễn đạt lại trang Dự án 07 ở HEAD, không dịch nguyên văn. Nội dung file `loop-state.md` ở cảnh mở và cảnh s10 là ví dụ giả định của kênh, không phải kết quả chạy thật; hình ghi "ví dụ giả định". Hai ví dụ nhiệm vụ (độ phủ 80%, kiểm tra đầu vào endpoint API), các ví dụ việc giám sát, khoảng 10–30 phút, tối thiểu 2 giờ, tối thiểu 5 vòng, "ít nhất hai lần lặp" của `goal.md` đều lấy từ PRJ07. Câu "repo mới có trang mô tả, chưa có code" ở s03: đối chiếu `.cache/sources/lhe/CLAUDE.md` (dòng "project-07 and project-08 are docs-only so far") và thư mục `projects/` ở lhe@fe2c4eb chỉ có project-01…06; trang PRJ07 vẫn trỏ link tới `projects/project-07/starter|solution`. Cú pháp `/goal`, `/loop` không có trong PRJ07 nên hình không ghi cú pháp lệnh, chỉ ghi tên lệnh; lệnh git và `./init.sh` là lệnh thường. Ba cách chặn vòng kẹt ở s10 là tổng hợp của kênh từ các mục PRJ07 (điều kiện dừng số vòng tối đa, prompt checker "làm sao để đưa ra phản hồi", ghi "bạn có can thiệp không, tại sao"). Câu nối cuối trỏ tới P3-02 (graph engineering), tập đăng kế tiếp theo data/schedule.json.

Nguồn: PRJ07 (lhe@fe2c4eb) — docs/vi/projects/project-07-loop-engineering-first-loop/index.md

## s01-checker-bao-do-ba-vong
> [Manim] Giữa khung `icon_doc` vàng nhãn monospace `loop-state.md`, ba dòng hiện lần lượt, mỗi dòng đỏ:
> `vòng 3 · checker: THẤT BẠI · thiếu kiểm đầu vào rỗng`
> `vòng 4 · checker: THẤT BẠI · thiếu kiểm đầu vào rỗng`
> `vòng 5 · checker: THẤT BẠI · thiếu kiểm đầu vào rỗng`
> Viền file nhấp nháy đỏ một lần. Không chú thích thêm. Góc dưới trái: "ví dụ giả định".
Vòng ba, checker báo thất bại: thiếu kiểm tra đầu vào rỗng. Vòng bốn, đúng dòng đó. Vòng năm, vẫn y nguyên. Đây là file trạng thái của một vòng lặp maker checker, nội dung là ví dụ giả định. Suốt ba vòng không ai gõ lệnh nào, vòng lặp vẫn chạy đều, nhưng nó đang giậm chân tại chỗ. Cuối video, bạn sẽ biết chặn nó ở đâu.

## s02-ba-thi-nghiem-tang-dan
> [Manim] Header phần: "Mục tiêu". Bên trái khối tím "harness" (nhãn "môi trường · chỉ dẫn · phản hồi"), mũi tên cyan sang phải tới `icon_loop` cyan nhãn "tự chạy". Rồi ba khối tint xếp hàng, hiện lần lượt: "1 · /goal" (xanh lá, nhãn "việc làm tay → tự lặp"), "2 · /loop" (tím, nhãn "canh chừng → nhịp tim"), "3 · maker-checker" (cyan viền cam, nhãn "bạn bước ra ngoài"). Khối 3 sáng hơn hai khối kia. Dòng nguồn: "Learn Harness Engineering, Dự án 07".
Dự án bảy của khóa Learn Harness Engineering là bước chuyển từ harness sang vòng lặp. Bạn đã biết dựng cho agent môi trường, chỉ dẫn và phản hồi; giờ biến thiết lập đó thành thứ tự chạy. Có ba thí nghiệm tăng dần. Một, đổi một việc làm tay thành lệnh goal. Hai, đổi một việc canh chừng thành bộ hẹn giờ loop. Ba, dựng vòng lặp maker checker đầy đủ, để cảm nhận lúc chính bạn bước ra khỏi vòng lặp.

## s03-xuat-phat-tu-du-an-sau
> [Manim] Terminal title "chuẩn bị", các dòng hiện lần lượt:
> `$ git branch p07-goal-loop`
> `$ git branch p07-timer-loop`
> `$ git branch p07-maker-checker`
> `$ ./init.sh`
> Bên phải năm `icon_doc` vàng xếp dọc: `AGENTS.md`, `feature_list.json`, `init.sh`, `session-handoff.md`, `clean-state-checklist.md`, nhãn "harness cuối dự án 6". Dòng nhỏ xám: "lhe@fe2c4eb: dự án 7 mới có trang mô tả".
Điểm xuất phát là đúng commit nơi bạn xong dự án sáu: harness đủ bộ với AGENTS chấm md, feature list, init chấm sh, file bàn giao phiên và checklist trạng thái sạch. Ở commit tôi đọc, repo khóa học mới có trang mô tả dự án bảy, chưa có code, nên bạn dựng trên harness của chính mình. Tạo ba nhánh, mỗi nhánh một thí nghiệm, rồi chạy init để chắc mọi file trạng thái đã sẵn sàng.

## s04-chon-viec-co-vach-dich
> [Manim] Header phần: "Chọn nhiệm vụ". Đường đua ngang trắng, cuối đường vạch đích xanh lá. Hai khối tint đi trên đường, hiện lần lượt: "unit test mọi module · độ phủ 80%" và "kiểm tra đầu vào mọi endpoint API", cả hai chạm vạch đích, tích xanh lá. Khối thứ ba "làm code đẹp hơn" đi trên đường không có vạch đích, mũi tên chạy mãi ra lề, viền đỏ mờ. Dòng nguồn: "ví dụ của Dự án 07".
Trước khi viết gì, chọn một nhiệm vụ mục tiêu để vòng lặp làm đi làm lại: cỡ vừa, tiêu chí xong rõ ràng. Trang dự án gợi ý hai ví dụ. Thêm unit test cho mọi module đến khi độ phủ đạt tám mươi phần trăm. Hoặc thêm kiểm tra đầu vào cho mọi endpoint API. Cả hai đều cho máy đo được lúc nào xong. Làm code đẹp hơn thì không có vạch đích, vòng lặp chẳng biết khi nào dừng.

## s05-goal-md-va-lan-chay-tay
> [Manim] Header phần: "Bước 1: vòng lặp mục tiêu". `icon_doc` vàng `goal.md` giữa khung, bốn mục hiện lần lượt bên trong: "xong là gì" (xanh lá), "xác minh bằng gì: test · lint · độ phủ" (xanh lá), "khi nào dừng: lượt · thời gian · ngân sách" (cyan), "không được động: cấu hình production · schema DB" (đỏ). Rồi `icon_person` vàng cầm file đưa cho `icon_agent` cyan, ba bộ đếm hiện dưới: "số lượt", "số lần can thiệp", "chất lượng", nhãn "đường cơ sở".
Thí nghiệm một, trên nhánh goal loop. Viết file goal chấm md gồm bốn phần. Thế nào là xong. Xác minh bằng gì: test, lint hay độ phủ. Khi nào dừng: số lượt, thời gian hay ngân sách tối đa. Và những gì không được động vào, như cấu hình production hay schema cơ sở dữ liệu. Rồi tự tay giao việc cho agent một lần, ghi số lượt, số lần can thiệp và chất lượng. Đó là đường cơ sở.

## s06-de-goal-tu-lap
> [Manim] Khung chia đôi. Trái nhãn "chạy tay": `icon_person` vàng và `icon_agent` cyan nối mũi tên qua lại nhiều lần. Phải nhãn "/goal": cùng `goal.md` đi vào `icon_loop` cyan, vòng quay đến khi gặp một trong hai cổng: xanh lá "đạt mục tiêu", cyan "chạm điều kiện dừng". Dưới cả hai bên, bảng bốn hàng hiện dần: "số lượt", "số lần can thiệp", "chất lượng (cùng chuẩn)", "thời gian của bạn". Cuối cảnh `goal.md` nhân đôi thành "v1", "v2".
Sau đó đưa đúng file goal ấy vào chế độ goal. Agent tự lặp đến khi đạt mục tiêu hoặc chạm điều kiện dừng. So hai lần chạy trên bốn mặt: số lượt, số lần bạn nhảy vào, chất lượng theo cùng một chuẩn xác minh, và thời gian bạn bỏ ra. Kết quả kém thì sửa file goal rồi chạy lại, đến khi hài lòng hoặc thấy rõ giới hạn của cách này. Bài nộp cần ít nhất hai phiên bản file goal.

## s07-nhip-tim-giam-sat
> [Manim] Header phần: "Bước 2: vòng lặp hẹn giờ". Trục thời gian ngang "0 → 2 giờ", các nhịp tim tím đều nhau dọc trục, nhãn "mỗi 10–30 phút". Trên trục ba khối tint hiện lần lượt: "chạy test, sửa lỗi", "cập nhật bảo mật thư viện", "TODO đã cũ". Bên phải năm bộ đếm: "tìm thấy", "tự sửa", "dương tính giả" (cam), "làm tệ hơn" (đỏ), "phút bạn theo dõi" (vàng). Cuối cảnh cán cân "thời gian tiết kiệm" và "thời gian theo dõi".
Thí nghiệm hai, nhánh timer loop. Chọn một việc kiểm tra bạn hay làm tay: chạy test mỗi giờ rồi sửa lỗi, xem cập nhật bảo mật thư viện mỗi sáng, hay quét TODO đã cũ. Viết prompt nói rõ kiểm gì, gặp vấn đề làm gì, khi nào gọi người. Chạy bằng lệnh loop hoặc automation của Codex, mười đến ba mươi phút một lần, ít nhất hai giờ. Ghi số vấn đề tìm thấy, tự sửa, báo nhầm, làm tệ hơn, và thời gian bạn ngồi canh.

## s08-maker-checker-va-file-trang-thai
> [Manim] Header phần: "Bước 3: maker-checker". `icon_agent` cyan "maker · viết code, sửa file" bên trái, `icon_agent` cam "checker · test, review, đạt / thất bại" bên phải. Giữa hai bên `icon_doc` vàng `loop-state.md`, bốn dòng hiện dần: "vòng hiện tại", "đã làm gì", "kết quả xác minh", "tiếp theo". Mũi tên maker → file → checker → file. Dưới cùng cổng xanh lá "N lần đạt liên tiếp", cổng xám "số vòng tối đa". Ba `icon_doc` nhỏ hiện cuối: "prompt maker", "prompt checker", "điều khiển vòng".
Thí nghiệm ba quan trọng nhất, nhánh maker checker. Maker viết code, sửa file. Checker chạy test, review code, chấm đạt hay thất bại. Giữa hai bên là file loop state chấm md, ghi vòng hiện tại, việc đã làm, kết quả xác minh và bước kế. Vòng dừng khi đạt N lần liên tiếp hoặc chạm số vòng tối đa. Bạn viết ba prompt: cho maker, cho checker, và logic điều khiển: ai đi trước, bàn giao ra sao, vòng mới bắt đầu thế nào.

## s09-chay-nam-vong
> [Manim] Terminal title "quan sát vòng lặp", các dòng hiện lần lượt:
> `$ git switch p07-maker-checker`
> `$ tmux new -s p07`
> `# một khung cho vòng lặp, một khung xem loop-state.md`
> Bên phải bộ đếm "vòng 1 … 5". Mỗi vòng: mũi tên cyan maker → checker; vòng 1 mũi tên đỏ "thất bại · phản hồi" về maker, vòng 2 maker sửa rồi checker kiểm lại. Mỗi vòng thêm một dòng vào `loop-state.md`: "vòng · maker làm · checker thấy · đạt? · bạn can thiệp?". Dòng nhỏ xám: "bố cục khung là gợi ý của kênh".
Chạy ít nhất năm vòng, trong tmux hoặc screen để theo dõi được lâu. Vòng một, maker làm, checker kiểm, thất bại, phản hồi về cho maker. Vòng hai, maker sửa theo phản hồi, checker kiểm lại. Cứ thế đến khi đạt liên tiếp, hoặc bạn dừng. Mỗi vòng ghi vào file trạng thái: số vòng, maker đã làm gì, checker thấy vấn đề gì, đạt hay không, và bạn có nhảy vào không, nếu có thì vì sao.

## s10-giam-chan-tai-cho
> [Manim] Header phần: "Lỗi hay gặp". `loop-state.md` của cảnh mở hiện lại, ba dòng đỏ "vòng 3, 4, 5 · thiếu kiểm đầu vào rỗng". `icon_loop` cyan quay tại chỗ, nhãn đỏ "kẹt một chỗ". Ba khối xanh lá hiện lần lượt, mỗi khối nối mũi tên tới vòng lặp: "điều kiện dừng: số vòng tối đa", "prompt checker: phản hồi nói cách sửa", "loop-state: ghi lần can thiệp + lý do". Góc dưới trái: "ví dụ giả định".
Giờ tới file ở đầu video. Ba vòng liền, checker báo cùng một lỗi. Trang dự án hỏi đúng chuyện này: maker có cứ mắc lại một lỗi không, vòng lặp có kẹt mãi một chỗ không. Chặn nó ở ba thứ bạn đã viết. Điều kiện dừng phải có số vòng tối đa, để vòng kẹt tự tắt. Prompt checker phải nói cách đưa phản hồi, để maker biết sửa gì. Và khi bạn nhảy vào, file trạng thái ghi lại kèm lý do.

## s11-bang-do-ba-thi-nghiem
> [Manim] Header phần: "Kiểm tra". Bảng ba cột "mục tiêu", "hẹn giờ", "maker-checker", năm hàng hiện lần lượt: "hoàn thành", "con người can thiệp", "chất lượng", "thời gian tiết kiệm", "độ tin cậy". Ô "maker-checker × chất lượng" sáng cyan: "checker bắt được gì bạn bỏ sót?". Cuối cảnh cán cân: trái `icon_agent` cyan "maker", phải `icon_agent` cam "checker", dấu hỏi lớn ở giữa "trần chất lượng?". Dòng nguồn: "Dự án 07, Cách đo lường kết quả".
Làm sao biết đã đúng? Đo năm thứ trên cả ba thí nghiệm: hoàn thành tới đâu, con người can thiệp bao nhiêu, chất lượng kết quả, thời gian tiết kiệm, và điều kiện dừng có đáng tin không. Với maker checker, so cả thời gian thiết kế vòng lặp với thời gian nó tiết kiệm, và đếm vấn đề checker bắt được mà bạn sẽ bỏ sót. Câu cuối của bản tổng kết: trần chất lượng nằm ở năng lực maker, hay năng lực checker?

## s12-thu-thach-muoi-lam-phut
> [Manim] Header phần: "Thử thách". Đồng hồ đếm ngược "15:00" góc phải. `icon_doc` vàng `goal.md` trống, bốn ô điền dần: "xong là gì", "xác minh bằng gì", "khi nào dừng", "không được động". Ô "khi nào dừng" nhấp nháy cyan. Góc dưới phải: thẻ nhỏ "P3-02 · graph engineering".
Thử thách mười lăm phút với repo của bạn. Chọn một việc cỡ vừa có vạch đích máy đo được. Viết file goal chấm md đủ bốn phần: xong là gì, xác minh bằng gì, khi nào dừng, không được động vào đâu. Mười lăm phút chưa viết nổi điều kiện dừng thì việc đó chưa sẵn sàng để vòng lặp hóa. Còn khi muốn thêm agent và nối chúng thành đồ thị, liệu thêm như thế có thật sự tốt hơn một cặp maker checker?
