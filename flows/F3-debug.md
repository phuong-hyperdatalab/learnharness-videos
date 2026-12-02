# F3 · Debug một lỗi thật

Hợp với: Có một triệu chứng cụ thể lần ra được nguyên nhân gốc (P0, P2, P5).

Cảnh (5–10, đặt tên `## sNN-<slug>` theo nội dung tập, không dùng tên chung như hook/do-it-now):
1. trieu-chung: lỗi nhìn thấy, đúng như người dùng gặp
2. gia-thuyet: 2-3 giả thuyết, giả thuyết đầu tiên thường sai
3. lan-theo: đọc log, trace, diff hoặc file để loại trừ
4. nguyen-nhan-goc: chỗ thật sự hỏng, gắn với một lớp harness
5. sua: cách sửa ở harness, không vá triệu chứng
6. phong-ngua: thứ gì giúp lần sau tự bắt được

Hình chủ đạo: Dòng log/trace thật (khối terminal ngắn), giả thuyết là thẻ bị loại dần bằng dấu X; nguyên nhân gốc sáng cyan.

Mở/kết: chọn trong flows/hooks.md và flows/endings.md theo data/flows.json; không dùng câu chuyển "hãy xem từng bước".

Ví dụ trong kênh: P0-04: vì sao agent phớt lờ quy tắc ở dòng 412 của AGENTS.md.
