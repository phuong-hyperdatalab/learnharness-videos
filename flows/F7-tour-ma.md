# F7 · Tour mã nguồn theo một luồng

Hợp với: Kiến trúc dsh hoặc harness: đi theo một lời gọi hay sự kiện (P3, P4).

Cảnh (5–10, đặt tên `## sNN-<slug>` theo nội dung tập, không dùng tên chung như hook/do-it-now):
1. diem-xuat-phat: một hành động người dùng
2. tang-1: thành phần đầu tiên nó đi qua
3. tang-2
4. tang-3
5. noi-ghi-lai: nó để lại dấu vết ở đâu
6. y-nghia: vì sao kiến trúc chọn đường này

Hình chủ đạo: Một chấm cyan đi xuyên qua các khối kiến trúc từ trái sang phải; mỗi tầng phóng to một đoạn tên file/hàm.

Mở/kết: chọn trong flows/hooks.md và flows/endings.md theo data/flows.json; không dùng câu chuyển "hãy xem từng bước".

Ví dụ trong kênh: P4-04: một lời gọi tool từ pre-execute tới dòng trong session log.
