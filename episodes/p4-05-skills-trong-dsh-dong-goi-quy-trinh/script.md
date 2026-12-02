# P4-05 · Skills trong dsh: đóng gói quy trình cho agent

Kịch bản 2 cột: dòng bắt đầu bằng `>` là cột **hình ảnh** (không đọc), phần còn lại là **lời đọc**.
`python tools/tts.py --script episodes/p4-05-skills-trong-dsh-dong-goi-quy-trinh/script.md` tạo `audio/<id>.mp3` cho từng đoạn.
Flow F6 (Demo trực tiếp), mở H3 (lỗi trên màn hình), kết E1 (thử thách 15 phút). Độ dài mục tiêu khoảng 6 phút (khoảng 800 từ đọc). Lệnh và code trên hình chép đúng từng ký tự từ dòng `>`; lời đọc nói thành lời. Skill `kiem-tra-commit`, nội dung của nó và phiên ở cảnh mở là ví dụ giả định của kênh; câu lỗi chép theo mẫu lỗi trong README của dsh-tool-skill. Khối dòng lệnh ở s04 và s07 là trích rút gọn; dòng `#` là chú thích của kênh, không phải nguyên văn đầu ra. Thuật ngữ thống nhất với P4-02, P4-03: "provider" là bản cài đặt Service Provider, "bên tiêu dùng" là Consumer.

Nguồn: DSH-SKILL (dsh@841f76d), gồm README của các gói con trong packages/skill/ (skill, skill-filesystem, tool-skill) mà README nhóm dẫn tới.

## s01-skill-khong-ton-tai
> [Manim] Khung terminal title "phiên dsh" giữa khung, các dòng hiện lần lượt:
> `> dùng skill kiem-tra-commit rồi commit giúp tôi`
> `[skill] kiem-tra-commit`
> `Error: skill "kiem-tra-commit" is unknown`
> `  or no longer available`
> Hai dòng Error đỏ, viền khung nhấp đỏ một lần. Bên phải icon_doc vàng "SKILL.md" nhãn "vẫn nằm trong repo", dấu hỏi trắng. Không chú thích thêm. Góc dưới trái: "ví dụ giả định".
Tôi vừa viết một skill, nhờ agent dùng nó, và nhận về dòng lỗi này: skill kiểm tra commit không tồn tại hoặc không còn khả dụng. Thế nhưng file vẫn nằm ngay trong repo. Đây là ví dụ giả định của kênh, còn câu lỗi chép đúng mẫu trong tài liệu của dsh. Đến cuối video, bạn sẽ tự chỉ ra được chỗ sai.

## s02-skill-nap-khi-can
> [Manim] Header phần: "Mục tiêu". Bên trái icon_doc vàng "SKILL.md". Mũi tên trắng nhãn "khám phá" tới khối tím "ctx.skills". Từ ctx.skills, mũi tên trắng nhãn "danh mục: tên + mô tả" tới icon_agent cyan. Sau đó mũi tên nét đứt cyan nhãn "tool skill: toàn bộ hướng dẫn · chỉ khi cần" chạy cùng hướng, chấm cyan chạy dọc. Dòng nguồn: "deepseek-harness, packages/skill/README.md".
Trong DeepSeek Harness, gọi tắt là dsh, skill là một bộ hướng dẫn dùng lại được cho một loại việc cụ thể. Lúc đầu agent chỉ thấy tên và một câu mô tả. Toàn bộ hướng dẫn chỉ được nạp khi cần: khi việc đang làm khớp với skill, hoặc khi bạn gọi thẳng tên nó. Mục tiêu hôm nay: một skill kiểm tra trước khi commit, nằm trong repo, hiện trong danh mục, được agent tự nạp, và được bạn gọi thẳng bằng tên.

## s03-ba-goi-ho-skill
> [Manim] Header phần: "Chuẩn bị". Ba khối hiện lần lượt từ trái sang: khối tím "dsh-skill" nhãn "registry · ctx.skills", khối tím "dsh-skill-filesystem" nhãn "provider: dò thư mục", khối xanh dương "dsh-tool-skill" nhãn "bên tiêu dùng: danh mục + tool skill". Mũi tên từ provider và từ tool-skill cùng chỉ vào registry. Nhóm viền đứt nét bao cả ba, nhãn "ba gói cốt lõi của họ skill". Dòng nhỏ phía dưới: "developer preview". Dòng nguồn: "deepseek-harness, packages/skill/README.md".
Bạn cần dsh đã cài. Đây là bản developer preview, chi tiết có thể còn đổi. Họ skill có năm gói, nhưng để dùng skill viết trên đĩa bạn chỉ cần ba gói cốt lõi. Gói skill là registry, gộp danh mục từ mọi nguồn và chọn bản thắng cho mỗi tên. Gói skill filesystem là provider, dò skill trên đĩa. Gói tool skill là bên tiêu dùng, dựng danh mục và cấp một tool tên skill. Registry không chứa skill nào, nên cần ít nhất một nguồn.

## s04-viet-file-skill
> [Manim] Header phần: "Bước 1: viết skill". Khung terminal title "bước 1", các dòng hiện lần lượt:
> `$ mkdir -p .dsh/skills/kiem-tra-commit`
> `# file: .dsh/skills/kiem-tra-commit/SKILL.md`
> `---`
> `name: kiem-tra-commit`
> `description: Rà diff và chạy test trước commit`
> `---`
> Bên phải icon_doc vàng "phần thân" với ba dòng: "1. xem diff", "2. chạy test", "3. báo lỗi trước khi commit". Dòng name và description đổi màu cyan khi lời đọc nhắc tới. Góc dưới trái: "nội dung skill: ví dụ giả định".
Bước một: trong repo, tạo thư mục chấm dsh, skills, rồi một thư mục con mang đúng tên skill, kiểm tra commit. Bên trong là file SKILL viết hoa, đuôi md. File mở đầu bằng phần frontmatter YAML với hai khóa bắt buộc: name, viết thường nối bằng gạch ngang, và description, một câu nói skill dùng cho việc gì. Phần thân bên dưới là hướng dẫn thật: xem diff, chạy test, báo lỗi trước khi commit.

## s05-danh-muc-tu-lam-moi
> [Manim] Header phần: "Bước 2: danh mục". Bên trái icon_doc vàng "SKILL.md" vừa xuất hiện; icon bánh răng tím "theo dõi thư mục" nhấp cyan. Mũi tên trắng nhãn "bước kế tiếp, không khởi động lại" tới khung xám "system-reminder" chứa dòng `- kiem-tra-commit: Rà diff và chạy test trước commit`. Bên phải icon_agent cyan nhận khung. Dòng nhỏ dưới khung: "rút gọn · mô tả cắt ở 500 ký tự (mặc định)". Dòng nguồn: "deepseek-harness, packages/skill/tool-skill/README.md".
Bước hai: không cần khởi động lại gì cả. Provider theo dõi các thư mục gốc, nên thêm, đổi tên hay xóa một skill đều làm danh mục làm mới ở bước kế tiếp của mô hình. Trước request đầu tiên, agent nhận một tin nhắn chứa danh mục: mỗi dòng một tên và phần mô tả, mặc định cắt ở năm trăm ký tự. Kèm theo là lời dặn: việc khớp skill nào thì nạp skill đó trước, đừng đoán hướng dẫn từ bản tóm tắt.

## s06-nam-thu-muc-goc
> [Manim] Header phần: "Thứ tự ưu tiên". Năm thanh ngang hiện lần lượt từ trên xuống: "100 · <repo>/.dsh/skills", "200 · <repo>/.agents/skills", "300 · customSkillDirs", "400 · ~/.dsh/skills", "500 · ~/.agents/skills". Hai icon_doc cùng nhãn "kiem-tra-commit" ở thanh 100 và thanh 400; thanh 100 viền xanh lá nhãn "thắng", thanh 400 mờ đi. Dòng nhỏ phía dưới: "gốc repo = thư mục cha gần nhất có .git". Dòng nguồn: "deepseek-harness, packages/skill/skill-filesystem/README.md".
Vì sao đặt ở chấm dsh trong repo? Theo mặc định, provider dò năm thư mục gốc theo hạng. Hạng một trăm là chấm dsh, skills trong repo, tiếp theo là chấm agents, skills trong repo, rồi các thư mục tùy chỉnh, rồi hai thư mục tương ứng ở thư mục home của bạn. Hai skill trùng tên thì hạng nhỏ hơn thắng, nên bản của repo che bản cá nhân. Gốc repo là thư mục cha gần nhất có git; không có thì dùng thư mục đang đứng.

## s07-goi-skill-hai-duong
> [Manim] Header phần: "Bước 3: gọi skill". Khung terminal title "bước 3", các dòng hiện lần lượt:
> `> /kiem-tra-commit rồi commit thay đổi này`
> `# chèn thẳng <skill_content>, không gọi tool`
> `> commit giúp tôi thay đổi này`
> `[skill] kiem-tra-commit`
> `# trả về <skill_content>: toàn bộ hướng dẫn`
> Bên phải hai mũi tên cyan từ hai nửa khung dồn vào cùng một icon_doc nhãn "<skill_content>", nhãn chung "cùng một khuôn". Góc dưới trái: "rút gọn; dòng # là chú thích của kênh".
Bước ba: gọi skill, có hai đường. Đường thứ nhất, bạn gõ dấu gạch chéo và tên skill ngay trong tin nhắn. Hướng dẫn được chèn thẳng vào bước đó, mô hình không phải tự nạp. Đường thứ hai, bạn chỉ nói commit giúp tôi. Việc khớp mô tả, nên mô hình gọi tool skill với đúng tên và nhận về khối skill content chứa toàn bộ hướng dẫn. Hai đường cho ra cùng một khuôn, và danh mục dặn mô hình đừng nạp lại lần nữa.

## s08-thu-muc-long-hai-cap
> [Manim] Header phần: "Lỗi hay gặp". Cây thư mục hai nhánh: ".dsh/skills/team/kiem-tra-commit/SKILL.md" đỏ, dấu X, nhãn "lồng hai cấp: không được dò"; bên dưới ".dsh/skills/kiem-tra-commit/SKILL.md" xanh lá, dấu tích. Sau đó ba dòng đỏ mờ hiện lần lượt: "name: Kiem_Tra → bỏ qua", "thiếu description → bỏ qua", "disable-model-invocation: maybe → bỏ qua". Dòng nhỏ: "chỉ có cảnh báo trong log; danh mục không ghi lý do". Dòng nguồn: "deepseek-harness, packages/skill/skill-filesystem/README.md".
Giờ đến lỗi ở đầu video. File nằm trong chấm dsh, skills, team, rồi mới tới thư mục skill. Provider chỉ dò sâu một cấp, nên skill lồng hai cấp không bao giờ vào danh mục, và gọi tên thì báo không tồn tại. Ba lỗi khác cũng làm skill biến mất: tên có chữ hoa hoặc gạch dưới, thiếu mô tả, hoặc khóa bật tắt viết sai kiểu. Chỉ log có cảnh báo; mô hình không phân biệt được skill vắng mặt với skill hỏng.

## s09-kiem-tra-va-cai-gia
> [Manim] Header phần: "Kiểm tra". Bên trái icon_doc vàng "SKILL.md", phần thân đổi màu cyan, nhãn "sửa thân: lần nạp sau đọc bản mới". Ba dấu tích xanh lá hiện lần lượt: "có trong danh mục", "mô hình gọi skill trước khi làm", "kết quả đúng phần thân". Sau đó bên phải cán cân: đĩa xanh lá "danh mục: chỉ tên + mô tả"; đĩa đỏ "thân nạp vào: không giới hạn cỡ", "nằm trong lịch sử tới khi nén", "đổi một mô tả: gửi lại cả danh mục". Dòng nguồn: "deepseek-harness, packages/skill/tool-skill/README.md".
Làm sao biết đã đúng? Skill có trong danh mục, mô hình gọi tool skill trước khi làm việc, và kết quả chứa đúng phần thân bạn viết. Sửa phần thân thì lần nạp sau đọc bản mới, không phải làm gì thêm. Cái giá cũng có thật. Danh mục rẻ, nhưng thân skill khi nạp không bị giới hạn cỡ và nằm lại trong lịch sử cho tới khi nén ngữ cảnh. Đổi một câu mô tả là cả danh mục được gửi lại.

## s10-thu-thach-skill-cua-ban
> [Manim] Header phần: "Thử thách 15 phút". Đồng hồ cyan "15:00" góc phải đếm ngược. Ba dòng trắng hiện lần lượt:
> `1. chọn một việc bạn hay dặn lại agent`
> `2. viết .dsh/skills/<tên>/SKILL.md`
> `3. skill thứ hai: disable-model-invocation: true`
> Dòng 3 kèm nhãn nhỏ "mất khỏi danh mục · vẫn chạy bằng /tên". Góc dưới phải: thẻ nhỏ "P4-06 · subagent và agent team".
Thử thách mười lăm phút với repo của bạn. Chọn một việc bạn hay phải dặn lại agent, như cách viết changelog, rồi viết nó thành skill trong chấm dsh, skills. Mở phiên, xem nó có trong danh mục chưa. Rồi thêm skill thứ hai, đặt khóa tắt gọi từ mô hình là true: nó phải biến khỏi danh mục, nhưng vẫn chạy khi bạn gõ gạch chéo và tên. Việc quá lớn cho một bộ hướng dẫn thì phải giao cho agent khác: một subagent, hay cả một đội.
