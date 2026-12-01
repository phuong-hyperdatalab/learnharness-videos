# P0-01 · SEO

**Tiêu đề:** Mô hình mạnh vẫn thất bại: vì sao AI coding agent cần harness

**Mô tả:**
Agent chạy 20 phút rồi báo "xong rồi", nhưng test cũ đỏ và lỗi này sinh lỗi khác. Phản xạ đầu tiên là đổi sang mô hình đắt hơn. Video này giải thích vì sao phần lớn khoảng cách nằm ở harness, tức mọi thứ bên ngoài trọng số mô hình, chứ không nằm trong mô hình.

Trong video này:
00:00 Agent báo xong, nhưng test đỏ
00:20 Điểm benchmark và khoảng cách năng lực
00:51 Cùng mô hình, cùng prompt, khác harness
01:27 Harness là gì?
01:57 Năm chỗ agent hay bị kẹt
02:32 Khoảng cách xác minh và context anxiety
03:02 Vòng lặp chẩn đoán: sửa harness trước, đổi mô hình sau
03:34 Thí nghiệm của OpenAI: chỉ Codex viết code
04:07 Ví dụ FastAPI: thêm AGENTS.md và lệnh xác minh
04:43 Việc làm được ngay: AGENTS.md và tiêu chí hoàn thành

Tham khảo:
- Learn Harness Engineering, Bài 01 "Why capable agents still fail" (bản tiếng Việt), commit fe2c4eb: https://github.com/walkinglabs/learn-harness-engineering/tree/fe2c4ebd2010aa877b504e141437729296c934e8/docs/vi/lectures/lecture-01-why-capable-agents-still-fail
- Số liệu Anthropic và OpenAI trích theo các bài được bài giảng dẫn: Anthropic (Claude Sonnet 4.5, 29/09/2025; Harness design for long-running apps), OpenAI (Harness engineering).
- Khóa học đầy đủ: learnharness.org

Series "Vì sao cần harness" · LearnHarness - Làm chủ AI Agent. Video mới lúc 20h mỗi ngày.

**Thẻ:** harness engineering, AI coding agent, AGENTS.md, Claude Code, Codex, DeepSeek Harness, SWE-bench, agent thất bại, lập trình với AI, context engineering

**Shorts gợi ý:**
1. "Cùng mô hình, cùng prompt: 9 đô la và 200 đô la cho hai kết quả khác hẳn" (s03, khoảng 35 giây).
2. "Năm chỗ AI coding agent hay bị kẹt" (s05, khoảng 35 giây).
