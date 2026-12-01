# Hướng dẫn làm việc — Auto Homework Check

## Phạm vi và tài liệu

- Đọc [Handover.md](Handover.md), [README.md](README.md) và [Technical Requirements.md](Technical%20Requirements.md) trước khi làm việc. Bộ gốc là DOCSET-0.1.1, baseline AHC-ARCH-0.1 ở trạng thái PROPOSED. Các ghi nhận về lỗi ghi GitHub trong bộ gốc thuộc checkpoint lịch sử. Xem [TASKS.md](TASKS.md) và [CHANGELOG.md](CHANGELOG.md) để biết tiến độ kể từ khi nhập tài liệu.
- README ghi yêu cầu nghiệp vụ. Technical Requirements ghi thiết kế, tiêu chí QA và ADR. Handover ghi checkpoint. GitHub là nơi đối chiếu trạng thái đã lưu, còn yêu cầu mới nhất của chủ dự án xác định phạm vi được phép thực hiện. Ví dụ, lệnh minh họa và mục Next action trong tài liệu cung cấp ngữ cảnh, không tự cấp quyền thực thi.
- Dự án đang ở P0 Discovery / Feasibility. Mục tiêu đã xác nhận là hỗ trợ giáo viên chấm video nói tiếng Anh trên Windows, giữ cách nộp bài qua bình luận Facebook và hỗ trợ phản hồi tùy chỉnh đúng bình luận.
- Giữ baseline đề xuất Windows local-first và modular monolith với Python, PySide6, FFmpeg, Faster-Whisper, Azure Speech Pronunciation Assessment, OpenAI API, SQLite và PyInstaller. Giữ nguyên trạng thái các ADR. Thay đổi lớn về kiến trúc, công nghệ, schema, rubric hoặc gate cần có ADR, bằng chứng, phương án quay lui và phê duyệt trước khi áp dụng.
- Chờ chủ dự án giao phạm vi triển khai trước khi bootstrap hoặc viết mã ứng dụng. Tích hợp Facebook live cần xác minh quyền theo từng thao tác và quyền xử lý dữ liệu. Khi chưa xác minh được, ưu tiên đánh giá phương án import nội bộ với mẫu giả lập hoặc được phép. Repo công khai chỉ lưu tài liệu không nhạy cảm, mã nguồn được phép và fixture giả lập. Giữ secrets và dữ liệu học sinh ngoài GitHub.

## Đồng bộ tiến độ giữa ChatGPT và Codex

1. **Đầu phiên:** mở đúng repo và đọc các tệp trên `main`. Ghi SHA đang đọc, kiểm tra checkpoint, bước tiếp theo và các PR liên quan. Khi đọc bằng connector, ghim cùng một SHA cho các lượt đọc. Với checkout cục bộ, kiểm tra cả nhánh và thay đổi đang có.
2. **Giao việc:** ChatGPT hoặc chủ dự án chuyển cho Codex mã hạng mục trong TASKS, mục tiêu, phạm vi, tiêu chí nghiệm thu và SHA tham chiếu. Có thể dùng GitHub Issue để giữ thảo luận theo hạng mục khi cần. Codex đối chiếu SHA và phạm vi với trạng thái GitHub trước khi sửa.
3. **Trong phiên:** ghi lệnh đã chạy, đầu ra hoặc liên kết bằng chứng, giả định, quyết định và blocker. Phân biệt mô phỏng với thử nghiệm thật. Ghi quyết định theo trạng thái ADR và cập nhật trạng thái tiến độ riêng.
4. **Chốt phiên:** cập nhật TASKS với trạng thái, bằng chứng và bước tiếp theo. Ghi thay đổi có ý nghĩa trong CHANGELOG. Sau lần nhập nguyên trạng này, cập nhật Handover khi checkpoint đổi và cập nhật README hoặc Technical Requirements khi phạm vi tương ứng đổi. Khi phát hành DOCSET mới, đồng bộ mã DOCSET ở ba tài liệu gốc theo README §8.2.
5. **Đưa lên GitHub:** commit thay đổi cùng các ghi nhận liên quan. Nếu `main` yêu cầu review, dùng nhánh riêng và PR ghi mã hạng mục, bằng chứng, blocker và bước tiếp theo. Nếu nhánh đích đã tiến, đọc thay đổi mới và đối chiếu trước khi cập nhật. Kiểm tra lại commit hoặc PR trên GitHub.
6. **Nhận bàn giao:** Codex trả SHA hoặc URL PR, tệp thay đổi, kiểm chứng, blocker và bước tiếp theo. ChatGPT đọc lại từ GitHub và dùng trạng thái trên `main` làm checkpoint đã đồng bộ. Nếu thay đổi còn ở PR, ghi rõ đang chờ merge. Nếu phiên không ghi được GitHub, chuyển nội dung đề xuất cho Codex hoặc chủ dự án và ghi rõ đang chờ đồng bộ.

Mẫu bàn giao giữa các phiên:

```text
Ngày / DOCSET / baseline:
Hạng mục / phạm vi:
Repo / branch / SHA hoặc PR:
Thay đổi và quyết định:
Kiểm chứng (lệnh, kết quả, đường dẫn):
Blocker:
Bước tiếp theo:
```
