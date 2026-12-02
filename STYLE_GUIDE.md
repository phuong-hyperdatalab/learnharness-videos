# Style guide video: DeepSeek Harness Engineering (v2, chung với kênh Kiến trúc phần mềm hiện đại)

Dựa trên khung hình thật của 3 video ByteByteGo (Rate Limiter 2023, Kafka 2024, OpenAI Data Agent 2026) và trang thumbnail của kênh, khảo sát ngày 01/12/2026. Mục tiêu là cùng **ngữ pháp hình ảnh**, không sao chép logo, tên hay hình của họ.
Phát hiện quan trọng: **video của ByteByteGo dùng nền than tối**, còn **thumbnail mới là nền sáng (bạc hà)**. Bản v1 của kênh (nền trắng ngà cho video) vì vậy chưa giống.

Code: `templates/bbg.py`. Cảnh mẫu (ở kênh SWD): `../SWD-Videos/episodes/p0-01-kien-truc-la-gi/scenes/style_v2.py` (`style-sample-v2.mp4`, `style-thumb-v2.png`).

## 1. Khung hình cố định

| Thành phần | Quy tắc |
|---|---|
| Nền | Than phẳng `#232323`, không gradient, không hoa văn |
| Góc trên trái | Tên video (trắng, đậm, nhỏ) + tên phần hiện tại ngay dưới (cyan `#22B8CF`). Dòng cyan đổi khi sang phần mới; đây là "mục lục sống" của video |
| Góc trên phải | Logo nhỏ + tên kênh, luôn có mặt |
| Vùng diagram | Giữa khung, chừa lề rộng. Mỗi khung chỉ 3–7 phần tử chính; khoảng trống là chủ ý |
| Phụ đề | Không đốt vào hình; dùng file .srt trên YouTube |

## 2. Màu (mỗi màu một nghĩa, giữ nguyên cả kênh)

| Màu | Mã | Dùng cho |
|---|---|---|
| Cyan | `#22B8CF` | Màu nhận diện, tên phần, luồng dữ liệu đang chạy, phần tử vừa thay đổi |
| Vàng | `#F5C518` | Người dùng, client, hàng đợi/message |
| Xanh lá | `#22C55E` | Database, lưu trữ, kết quả đúng |
| Tím | `#A78BFA` | Hạ tầng, gateway, hội đồng/quy trình |
| Xanh dương | `#60A5FA` | Giao diện, trình duyệt |
| Cam | `#F59E0B` | Broker, thành phần trung gian quan trọng |
| Đỏ | `#EF5350` | Lỗi, bị cấm, từ chối, đường trả lỗi (429, timeout) |
| Trắng | `#F5F5F5` | Chữ, mũi tên thường, viền nhóm |

## 3. Khối và icon

- **Khối đặc (solid):** nền màu đậm, chữ tối, bo góc 0,18. Dùng cho 1–2 thực thể chính của khung hình.
- **Khối tint:** nền tối pha màu + viền cùng màu + chữ trắng. Dùng cho các thành phần phụ, các lớp, danh sách.
- **Chip:** ô nhỏ màu đặc cho message, item, số thứ tự (ví dụ hàng 0 1 2 3 của partition).
- **Nhóm:** khung bo góc viền trắng đứt nét, nền xám mờ, nhãn đậm đặt phía trên (ví dụ "Kafka Cluster", "Ứng dụng phân lớp").
- **Icon nét một màu:** người dùng, điện thoại, laptop, server xếp tầng, database trụ, trình duyệt, tài liệu, bánh răng, hàng đợi. Nhãn trắng nhỏ đặt dưới icon. Ưu tiên icon hơn chữ khi có thể.

## 4. Mũi tên và luồng

- Mảnh (3px), trắng, đầu mũi nhỏ; đi thẳng hoặc gấp khúc vuông góc, không cong tự do.
- Nhãn động từ ngắn đặt sát mũi tên: "ghi", "đọc", "truy vấn", "xin ngoại lệ".
- Đỏ cho đường lỗi hoặc bị cấm (kèm dấu X), nét đứt cho bất đồng bộ hoặc sao chép.
- Nhiều mũi tên song song để diễn tả nhiều request.
- Chấm cyan chạy dọc mũi tên khi lời đọc nói dữ liệu đang đi.
- Số bước: vòng tròn trắng chứa số, đặt cạnh mũi tên tương ứng.

## 5. Chuyển động và nhịp

- **Dựng dần:** mỗi phần tử xuất hiện đúng lúc lời đọc nhắc tới nó (fade + nhích lên 0,08). Không bao giờ hiện cả sơ đồ một lúc.
- Mũi tên "vẽ ra" từ gốc tới ngọn (0,4–0,8 giây). Nhãn hiện cùng mũi tên.
- Nhấn mạnh bằng đổi màu (phần tử mới thành cyan) hoặc dấu X đỏ, không lắc hay nảy.
- Sang ý mới trong cùng phần: giữ sơ đồ, làm mờ phần cũ hoặc thêm vào bên cạnh. Sang phần mới: xoá sạch, đổi dòng cyan trên header.
- Một cảnh 15–35 giây, mỗi 3–5 giây có một thay đổi trên màn hình.

## 6. Lời đọc

- Câu ngắn, trực tiếp, mỗi câu một ý gắn với một thay đổi trên hình.
- Mở theo kiểu mở đã chọn cho tập (flows/hooks.md, ≤ 15 giây); không dùng câu chuyển cố định "hãy xem từng bước". Cấu trúc cảnh theo flow của tập (FLOWS.md, flows/), không theo một khuôn chung.
- Thuật ngữ tiếng Anh giữ nguyên khi người làm nghề vẫn nói vậy (cache, broker, partition), giải thích một lần.
- Đánh đổi nói ở chỗ flow đặt (thường một lần mỗi tập), không bắt buộc cuối mỗi phần. Kết theo kiểu kết đã chọn (flows/endings.md).
- Hạn mức chống lặp (kiểm bằng `python tools/script_lint.py <MÃ>`): 750–1.000 từ, mỗi cảnh 40–90 từ; mỗi cụm "không phải… mà…", "đánh đổi", "hãy xem từng bước", "quay lại", "theo bài giảng" tối đa 1 lần/tập; tối đa 3 cảnh terminal và 4 chip/tập.

## 7. Thumbnail (khác video)

- Nền bạc hà `#7EDCC0`, thanh tiêu đề đen ở trên có vạch xanh ngọc bên trái, chữ trắng đậm.
- Thân: 1 sơ đồ đơn giản hoặc 3–5 thẻ trắng viền đen dày, mỗi thẻ một icon đậm + nhãn đen, nền thẻ pastel.
- Tối đa 6 từ trong tiêu đề thumbnail.

## 8. Kiểm tra trước khi xuất (agent QA)

1. Header đúng tên video và tên phần ở mọi cảnh.
2. Không chữ chồng chữ, không mũi tên cắt ngang khối, không phần tử tràn lề 0,35.
3. Màu dùng đúng nghĩa (bảng mục 2).
4. Mỗi phần tử xuất hiện khớp lời đọc (±0,5 giây).
5. Thumbnail đúng mẫu mục 7.

---

# Phần riêng kênh DeepSeek Harness Engineering

Kênh dùng nguyên mục 1–8 ở trên (bản chép từ SWD-Videos, style v2 đã duyệt). Code: `templates/harness.py` (nạp `bbg.py`, đổi tên kênh trên header). Các điểm bổ sung:

## 9. Lệnh, file và code trên hình

- Dùng `terminal(lines, title)`: khung nền `#161616`, ba chấm màu, chữ monospace. Dòng `$ ...` là lệnh, dòng `# ...` là chú thích xám.
- Tối đa 6 dòng mỗi khối, mỗi dòng ≤ 48 ký tự; dài hơn thì tách cảnh.
- Chép đúng từng ký tự từ dòng `>` của script.md. Reviewer DeepSeek Harness đã đối chiếu lệnh với bản dsh mới nhất; sửa lệnh trên hình là phải review lại.
- Tên file (`AGENTS.md`, `feature_list.json`, `progress.md`) hiện bằng `icon_doc` + nhãn monospace.

## 10. Bảng màu theo khái niệm của kênh

| Khái niệm | Màu |
|---|---|
| Mô hình, agent đang chạy (`icon_agent`) | Cyan |
| Harness, môi trường, plugin (`icon_plugin`) | Tím |
| Kiểm chứng đạt, test xanh | Xanh lá |
| Agent báo xong sai, test đỏ, mất ngữ cảnh | Đỏ |
| Trạng thái lưu ra file (progress, feature list) | Vàng |
| Vòng lặp maker/checker (`icon_loop`) | Cyan cho maker, cam cho checker |

## 11. Ghi nguồn trên hình

Số liệu lấy từ nguồn hiện kèm dòng nguồn nhỏ (xám, cỡ 0.22) ở góc dưới trái, ví dụ "Anthropic, 09/2025". Ví dụ giả định ghi "ví dụ giả định".
