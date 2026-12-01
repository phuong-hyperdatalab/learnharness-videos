# P4-01 · SEO

**Tiêu đề:** Cài DeepSeek Harness (dsh) trên Windows và macOS bằng một lệnh

**Mô tả:**
Thiếu Git, Node.js sai phiên bản, dự án nằm trong thư mục OneDrive... cả buổi trôi qua mà chưa chạy được agent. Video này hướng dẫn cài DeepSeek Harness (dsh) bằng bộ cài của khóa học: một lệnh cho Windows, một lệnh cho macOS, rồi chạy lần đầu, mở dự án khởi đầu và giữ an toàn khi cho agent chạy lệnh.

Lưu ý: dsh đang ở bản developer preview, lệnh và API có thể thay đổi giữa các phiên bản.

Lệnh cài (dán nguyên một dòng):
Windows (PowerShell):
irm https://raw.githubusercontent.com/nguyenquocan0101/dsh-installer/main/install-dsh.cmd -OutFile "$env:TEMP\install-dsh.cmd"; & "$env:TEMP\install-dsh.cmd"
macOS (Terminal):
curl -fsSL https://raw.githubusercontent.com/nguyenquocan0101/dsh-installer/main/install-dsh.sh | bash
Cách chính thức (cần cài Node.js trước):
npx @deepseek-ai/dsh web

Trong video này:
00:00 Cả buổi chưa cài xong
00:23 dsh là gì
00:47 Hai cách cài
01:26 Cài trên Windows
01:59 Cài trên macOS
02:33 Chạy lần đầu
03:11 Dự án khởi đầu và AGENTS.md
03:43 Vì sao bộ cài ghim phiên bản
04:25 An toàn khi chạy agent
05:02 Việc làm ngay: commit trước khi chạy agent

Tham khảo:
- dsh-installer README, commit d421c22: https://github.com/nguyenquocan0101/dsh-installer/blob/d421c22bb821acd567f570ab155cedebe6dd3e79/README.md
- DeepSeek Harness README, commit 841f76d: https://github.com/deepseek-ai/deepseek-harness/blob/841f76d3c51966375ebed9b25512ebce4ac02079/README.md
- DeepSeek Harness SAFETY.md, commit 841f76d: https://github.com/deepseek-ai/deepseek-harness/blob/841f76d3c51966375ebed9b25512ebce4ac02079/SAFETY.md
- Khóa học đầy đủ: learnharness.org

Series "Thực hành với DeepSeek Harness" · LearnHarness - Làm chủ AI Agent. Video mới lúc 20h mỗi ngày.

**Thẻ:** DeepSeek Harness, dsh, cài dsh, AI coding agent, DeepSeek, Harness Flow, Harness Map, harness engineering, Windows, macOS

**Shorts gợi ý:**
1. "Cài dsh trên Windows bằng một lệnh" (s04, khoảng 33 giây).
2. "Commit trước khi cho agent chạy" (s10, khoảng 35 giây).
