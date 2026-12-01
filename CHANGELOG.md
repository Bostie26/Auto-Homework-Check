# Nhật ký thay đổi — Auto Homework Check

## 2026-12-01 — AHC-A01-R3

- Thêm thuật toán tìm video đính kèm theo URL bài viết trên dữ liệu mô phỏng, kiểm thử fixture và [báo cáo phương thức truy cập](experiments/stage_a/AHC-A01-R3.md). Fixture PASS 4/4, nghiệm thu live BLOCKED.

## 2026-12-01 — AHC-A01

- Thêm phép thử Python qua Meta oEmbed và [báo cáo](experiments/stage_a/AHC-A01.md). HTTP 200 cho URL đích, HTTP 400 cho đối chứng. Gate P0.1 live vẫn bị chặn.

## 2026-12-01 — Đồng bộ DOCSET-0.1.1 lên GitHub

- Nhập nguyên trạng Handover.md, README.md và Technical Requirements.md từ AHC-DOCSET-0.1.1.zip.
- Thêm AGENTS.md để ghi phạm vi làm việc và quy trình bàn giao giữa ChatGPT và Codex bằng SHA, commit, PR và bằng chứng trên GitHub.
- Thêm TASKS.md để ghi checkpoint P0, blocker tích hợp Facebook live và các mốc chưa triển khai.
- Lỗi HTTP 403 trong DOCSET là ghi nhận của hội thoại nguồn. Sau checkpoint đó, Codex đã tạo [commit kiểm tra kết nối](https://github.com/Bostie26/Auto-Homework-Check/commit/6dfc2926fbf9c5d2821238f582aba9a94db89edc) trên main và đọc lại tệp từ GitHub.
- Phạm vi lần này là tài liệu và quy trình đồng bộ. Baseline AHC-ARCH-0.1 tiếp tục ở trạng thái đề xuất.

## Lịch sử bộ tài liệu nguồn

- DOCSET-0.1.1 ghi nhận GitHub công khai, ma trận khả thi sơ bộ P0.1 và các blocker quyền ghi GitHub, quyền Meta và mẫu bài nộp hợp lệ.
- DOCSET-0.1.0 ghi yêu cầu, baseline đề xuất và các gate Facebook, AI QA ban đầu.
