# Handover — Auto Homework Check

> Hồ sơ bàn giao trạng thái dự án giữa các hội thoại. Không chứa mật khẩu, API key hoặc dữ liệu định danh học sinh.

| Trường | Giá trị |
|---|---|
| Project | Auto Homework Check |
| Hội thoại nguồn | Phát triển ý tưởng |
| Ngày cập nhật | 2026-12-01 (UTC+07:00) |
| Bộ tài liệu | DOCSET-0.1.1 |
| Baseline kiến trúc đề xuất | AHC-ARCH-0.1 |
| Giai đoạn | P0 — Discovery / Feasibility, chưa lập trình |
| Trạng thái triển khai | Chưa có bằng chứng về mã nguồn, bản chạy hoặc thử nghiệm |
| Bước tiếp theo | P0.1 — Xác minh tích hợp Facebook (đã rà soát tài liệu; live integration còn bị chặn) |

## 1. Cách tiếp tục trong hội thoại khác

1. Mở đúng Project **Auto Homework Check**; ưu tiên đọc ba file từ GitHub khi đã được commit; nếu repo chưa có file, dùng bộ DOCSET mới nhất đã xác minh từ hội thoại/Project.
2. Đọc [Handover.md](Handover.md) để biết checkpoint, sau đó đọc toàn bộ [README.md](README.md) và [Technical Requirements.md](Technical%20Requirements.md) trước khi đề xuất hay sửa code.
3. Kiểm tra mã DOCSET, mã baseline, trạng thái quyết định, các đường dẫn và bằng chứng thực tế. Nếu có repo, kiểm tra branch, commit, working tree và lockfile thay vì dựa vào lời kể.
4. Tiếp tục đúng bước P0.1; không tự chuyển sang xây GUI hoặc triển khai tự động Facebook khi điều kiện chưa đạt.
5. Sau mỗi lượt có thay đổi đáng kể, cập nhật hồ sơ theo quy trình tại README §8. Nếu file chưa có mặt trong hội thoại mới, yêu cầu truy xuất từ Project/Library hoặc nhận lại file; không giả vờ đã đọc.

**Prompt chuyển giao có thể sao chép:**

```text
Tiếp tục dự án Auto Homework Check. Đọc Handover.md, README.md và Technical Requirements.md từ GitHub (khi đã đồng bộ) hoặc bộ DOCSET mới nhất được cung cấp trước khi làm. Kiểm tra checkpoint và bằng chứng thực tế; giữ nguyên baseline và các quyết định đã duyệt. Tiếp tục đúng mục Next action trong Handover. Không tự ý đổi công nghệ, rubric hoặc cơ chế Facebook. Nếu có thay đổi, ghi ADR và cập nhật đồng bộ bộ tài liệu. Báo cáo rõ việc đã làm, kết quả kiểm chứng, blocker và bước tiếp theo. Không tuyên bố đã chạy thử nếu chưa có bằng chứng.
```

## 2. Bối cảnh nghiệp vụ đã xác nhận

- Chủ dự án là giáo viên tiếng Anh, phụ trách hàng chục lớp; có nhiều video bài nói cần kiểm tra thường xuyên.
- Công ty yêu cầu giao và nhận bài tập qua các nhóm Facebook. Giáo viên đăng bài tập; học sinh nộp video nói tiếng Anh trực tiếp trong bình luận bài đăng.
- Người dùng suy đoán quy trình Facebook có thể phục vụ marketing, nhưng đây không phải thông tin đã xác nhận về chính sách công ty.
- Mục tiêu: phần mềm/tool trên Windows thu được video từng học sinh, chấm bằng AI, nhận diện lỗi và phản hồi đúng bình luận theo cú pháp giáo viên tùy chọn; giảm thao tác thủ công mà không ép học sinh đổi nơi nộp.
- Đang cùng phát triển ý tưởng, chưa được yêu cầu bắt đầu viết ứng dụng. Tên dự án: Auto Homework Check; tên hội thoại: Phát triển ý tưởng.

## 3. Checkpoint và tiến độ

| Hạng mục | Trạng thái | Bằng chứng / việc còn lại |
|---|---|---|
| Hiểu quy trình nghiệp vụ | CONFIRMED | Mô tả trực tiếp của người dùng |
| Mục tiêu Windows và phản hồi tùy chỉnh | CONFIRMED | Mô tả trực tiếp của người dùng |
| Kiến trúc module, hybrid AI | PROPOSED | Đã thảo luận; chưa được duyệt hoặc benchmark |
| Mẫu dashboard, feedback customizer | PROPOSED | Mockup minh họa trong hội thoại; số liệu giả định |
| Facebook Groups API và rào cản quyền | DOCUMENTED | Đã tra cứu tài liệu; chưa xác minh quyền dành riêng cho dự án |
| P0.1 — Khả thi tích hợp Facebook | BLOCKED / OPEN | Đã rà soát tài liệu Meta, Zapier; chưa có quyền tích hợp và mẫu bài đăng hợp lệ; xem Technical Requirements §13 |
| P0.2 — Chấm thử AI | NOT STARTED | Chưa có mẫu audio được phép, rubric, khóa dịch vụ |
| P1 — Core MVP offline/import | NOT STARTED | Repo đã xác nhận; chưa có code |
| P2 — Batch và UI | NOT STARTED | Phụ thuộc P1 và QA |
| P3 — Facebook integration | NOT STARTED / BLOCKED | Phụ thuộc quyền từng thao tác |
| P4 — Windows release | NOT STARTED | Phụ thuộc build/test Windows thật |
| P5 — Full auto (optional) | NOT STARTED / BLOCKED | Phụ thuộc các gate quyền, QA và phê duyệt |
| Hồ sơ bàn giao | CREATED | DOCSET-0.1.1, ba file Markdown này |

Không có tỷ lệ % hoàn thành chính thức. Không có bất kỳ chức năng nào được đánh dấu IMPLEMENTED hoặc VERIFIED.

## 4. Môi trường thực tế và môi trường mục tiêu

| Hạng mục | Thực tế tại checkpoint |
|---|---|
| Môi trường đích | Windows; phiên bản, CPU/GPU/RAM chưa biết |
| Môi trường tạo tài liệu | ChatGPT; đã tạo 3 file Markdown trong sandbox của lượt này |
| Môi trường phát triển Windows | Chưa được xác minh hoặc cấu hình |
| IDE, Python, FFmpeg, Qt, SDK | Chưa cài đặt/xác minh cho dự án |
| GitHub repository, branch, commit | https://github.com/Bostie26/Auto-Homework-Check, main, Public; API báo quyền push nhưng create_file trả 403; chưa đồng bộ |
| API account/model/region/budget | Chưa xác nhận |
| Tài khoản/quyền Facebook | Người dùng giao bài qua group; quyền tích hợp của bên thứ ba chưa xác minh |
| Dữ liệu test | Chưa có mẫu video/audio được phép sử dụng trong dự án |
| Secrets | Không có trong tài liệu; không được yêu cầu gửi mật khẩu/cookie |
| Artifact phần mềm | Chưa có `.exe`, mã nguồn hay bản build được xác minh |

Đừng lấy repo, cấu hình hoặc kết quả từ một dự án khác rồi gán cho Auto Homework Check. Sandbox/link tải file của hội thoại cũ không đảm bảo tồn tại ở hội thoại mới; cần kiểm tra lại file thật.

## 5. Các quyết định và giả định đang mở

- CONFIRMED: Không thay đổi quy trình học sinh nộp video bằng bình luận Facebook; mục tiêu là giảm thao tác cho giáo viên.
- PROPOSED: Python + PySide6 + FFmpeg + Faster-Whisper + Azure Speech Pronunciation Assessment + OpenAI API + SQLite + PyInstaller; GitHub cho mã nguồn (đã được người dùng chấp thuận). Xem mã ADR trong Technical Requirements.
- PROPOSED: Human review mặc định khi phát triển, manual/import là phương án dự phòng; full-auto là mục tiêu dài hạn có điều kiện, không phải tính năng đã hoạt động.
- OPEN: quyền tự động hóa Facebook, kiểu video (đính kèm trực tiếp/link), group public/private, cách định danh học sinh, khối lượng/dung lượng video, bài đọc hay nói tự do, template feedback, rubric, mức chấp nhận lỗi, ngân sách và thiết bị.
- OPEN: chính sách công ty và sự đồng ý/quyền xử lý dữ liệu học sinh, đặc biệt nếu có trẻ vị thành niên; thời gian lưu trữ và quyền chuyển dữ liệu ra dịch vụ AI.

## 6. Next action — P0.1 Facebook Feasibility

**Mục tiêu:** xác minh xem quy trình mục tiêu có thể tích hợp hợp lệ, ổn định đến mức nào, trước khi đầu tư vào adapter Facebook.

- Rà lại điều khoản Meta hiện hành và xác định có phương thức chính thức hoặc quyền cụ thể phù hợp để đọc comment, nhận video và reply không. Không coi quyền quản trị group là quyền tự động thu thập.
- Xác định các biến thể bài đăng và video bằng dữ liệu mô phỏng hoặc mẫu được phép; mô tả khóa liên kết đúng group/post/comment/student.
- Lập ma trận từng thao tác: đọc danh sách bình luận, lấy media, liên kết danh tính, chuẩn bị reply, đăng reply, xác nhận reply. Ghi rõ `allowed / not available / unknown`, căn cứ và giới hạn.
- Nếu thiếu quyền, không chạy bot Facebook; tiếp tục thiết kế adapter mock/local import để kiểm chứng core. Không yêu cầu học sinh đổi nơi nộp nếu chưa được người dùng đồng ý.
- Chốt báo cáo P0.1 và điều kiện tiếp tục P0.2 trước khi đánh dấu gate đạt. P0.2 có thể làm song song với dữ liệu audio được phép; không phụ thuộc vào việc mở khóa full-auto.

**Deliverable mong đợi của lượt tiếp:** ma trận khả thi và phương án nhập liệu thử nghiệm được phép; cập nhật lại Handover. Chưa cần build EXE.

## 7. Nhật ký bàn giao

| Ngày | Mã | Thay đổi | Bằng chứng |
|---|---|---|---|
| 2026-12-01 | DOCSET-0.1.0 | Tạo hồ sơ khởi tạo, tách yêu cầu khỏi công nghệ đề xuất, đặt gate Facebook và AI QA | Ba file Markdown; chưa có test code |

| 2026-12-01 | DOCSET-0.1.1 | Chốt GitHub Public, rà soát P0.1, ghi blocker quyền ghi | API get_repo thành công; create_file README.md lỗi 403; không có commit được xác nhận |

### Mẫu ghi bổ sung ở mỗi checkpoint

```text
Ngày / hội thoại / DOCSET:
Baseline / branch / commit (nếu có):
Mục tiêu lượt này:
Việc đã thực hiện và file thay đổi:
Lệnh test thực chạy, kết quả, đường dẫn artifact:
Quyết định đã duyệt / đề xuất mới (ADR):
Blocker và rủi ro còn lại:
Next action cụ thể:
```

## 8. Cập nhật checkpoint 002 — GitHub và P0.1

- APPROVED: dùng GitHub làm nguồn chính thức khi đồng bộ thành công; giữ Public theo lựa chọn người dùng. Không đưa dữ liệu học sinh, nội dung nội bộ nhạy cảm hoặc secrets lên repo.
- BLOCKED: ghi GitHub. get_repo thành công, permissions.push=true, repo size=0, nhưng create_file README.md bị HTTP 403 Resource not accessible by integration. Không có commit được xác nhận. Tài liệu OpenAI mô tả app GitHub thông thường là read-only; Codex là phương án cần thiết lập để ghi.
- P0.1: đã có ma trận sơ bộ (Technical Requirements §13); chưa thử nghiệm live, chưa xác minh quyền Meta hoặc quyền xử lý dữ liệu học sinh.
- Next action: dùng Codex hoặc upload ba file thủ công để khởi tạo repo; xác minh commit và đọc lại nội dung. Song song, xác định loại comment/video thực tế bằng mẫu mô phỏng hoặc dữ liệu được phép; chuẩn bị fixture audio giả lập cho P0.2. Không tự chuyển sang bot Facebook live.
- Bộ DOCSET-0.1.1 này là bản local chưa đồng bộ. Baseline AHC-ARCH-0.1 giữ nguyên.

## 9. Checkpoint 003 — AHC-A01

- Đã chạy phép thử Python qua API oEmbed của Meta. HTTP 200 và mã nhúng tham chiếu đúng URL bài viết. Đối chứng ID 0/0 nhận HTTP 400. [Báo cáo và lệnh tái hiện](experiments/stage_a/AHC-A01.md).
- Chưa xác minh hiển thị nội dung, loại bài đăng hoặc quyền đọc ngoài oEmbed. P0.1 vẫn BLOCKED cho tích hợp live. Nếu tiếp tục đánh giá quyền đọc, bước tiếp theo là xác định loại bài đăng và đối chiếu endpoint cùng quyền của ứng dụng cho đúng loại bài.

## 10. Checkpoint 004 — AHC-A01-R3

- Fixture PASS 4/4. Chương trình nhận URL bài viết và gắn Video ID với bình luận trên dữ liệu tổng hợp. [Báo cáo và lệnh tái hiện](experiments/stage_a/AHC-A01-R3.md).
- Nghiệm thu live BLOCKED. Chưa xác minh loại tài nguyên, quyền liệt kê bình luận hoặc phương thức được phép trả Video ID đính kèm cho bài thật. Bước tiếp theo là xác minh loại bài và quyền ứng dụng cho hai thao tác này để chạy nghiệm thu.
