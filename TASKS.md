# Tiến độ — Auto Homework Check

Checkpoint ngày 2026-12-01 (UTC+07:00). Giai đoạn P0 Discovery / Feasibility. Tài liệu gốc DOCSET-0.1.1, kiến trúc đề xuất AHC-ARCH-0.1.

| Hạng mục | Trạng thái | Bằng chứng, điều kiện và bước tiếp theo |
|---|---|---|
| Kết nối GitHub | VERIFIED | Codex đã ghi commit đầu tiên [6dfc292](https://github.com/Bostie26/Auto-Homework-Check/commit/6dfc2926fbf9c5d2821238f582aba9a94db89edc) và đọc lại CONNECTION_TEST.md từ main. |
| Đồng bộ DOCSET-0.1.1 | Hoàn tất khi commit này có trên main | Ba tệp nguồn được nhập nguyên trạng. [AGENTS.md](AGENTS.md) mô tả cách bàn giao và đối chiếu bằng chứng qua GitHub. |
| P0.1 — Khả thi Facebook | BLOCKED cho tích hợp live | Đã có ma trận sơ bộ trong [Technical Requirements §13](Technical%20Requirements.md#13-p01--ma-trận-khả-thi-sơ-bộ-2026-12-01). Còn thiếu quyền Meta và mẫu hợp lệ. |
| AHC-A01 — Facebook Post Access | VERIFIED cho tham chiếu oEmbed | HTTP 200 và mã nhúng khớp URL mục tiêu. Nội dung và quyền truy cập live ngoài oEmbed chưa được xác minh. [Báo cáo và cách chạy](experiments/stage_a/AHC-A01.md). |
| AHC-A01-R3 — Automatic Video Discovery | BLOCKED live | Fixture PASS 4/4. Chưa xác minh quyền liệt kê bình luận và lấy Video ID từ bài thật. [Báo cáo](experiments/stage_a/AHC-A01-R3.md). |
| P0.2 — Khả thi AI | NOT STARTED | Sau khi được giao phạm vi, chuẩn bị audio giả lập hoặc được phép, nhãn giáo viên, rubric và ngưỡng QA. Có thể đánh giá độc lập với quyền Facebook. |
| P1 — Core MVP | NOT STARTED | Local import, tách audio, chấm, feedback nháp, review và lưu dữ liệu. Chờ phê duyệt bootstrap và điều kiện P0.2. |
| P2 — Batch và UI | NOT STARTED | Sau P1, kiểm tra queue, restart, chống trùng, mapping và ngân sách. |
| P3 — Tích hợp Facebook | BLOCKED | Cần bằng chứng quyền từng thao tác, test có giám sát và xác nhận đúng comment. Giữ phương án manual/import khi thiếu quyền. |
| P4 — Phát hành Windows | NOT STARTED | Cần build và test trên Windows thật, kèm hướng dẫn và rollback. |
| P5 — Full auto (tùy chọn) | BLOCKED | Phụ thuộc P3/P4, chất lượng, quyền dữ liệu, cơ chế dừng và phê duyệt. |

## Bước tiếp theo khi chủ dự án giao P0.1

Đối chiếu điều khoản Meta và quyền đọc bình luận, lấy video, liên kết đúng học sinh, chuẩn bị, đăng và xác nhận phản hồi. Ghi căn cứ và giới hạn theo từng thao tác. Xác định biến thể bài nộp bằng fixture hoặc mẫu được phép và chốt phương án local import/manual khi quyền live còn thiếu. Bàn giao ma trận đã cập nhật, phương án nhập liệu và điều kiện đánh giá P0.2.

Chỉ ghi IMPLEMENTED hoặc VERIFIED khi có đầu ra và bằng chứng tương ứng. Ghi rõ loại môi trường, mức độ kiểm chứng và blocker trong từng lần bàn giao.
