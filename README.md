# Auto Homework Check

**Tài liệu lối vào cho giáo viên, AI và lập trình viên.**

- DOCSET: `DOCSET-0.1.1` — 2026-12-01 (UTC+07:00)
- Baseline kiến trúc đề xuất: `AHC-ARCH-0.1`
- Giai đoạn: P0 — Discovery / Feasibility. Chưa có phần mềm đã chạy thử.

## 1. Bắt đầu từ đâu?

| File | Vai trò | Khi cần cập nhật |
|---|---|---|
| [Handover.md](Handover.md) | Trạng thái, môi trường, checkpoint, next action, bằng chứng | Sau mỗi lượt thay đổi tiến độ hoặc môi trường |
| README.md | Bài toán, yêu cầu, phạm vi, roadmap, quy tắc cho AI | Khi nghiệp vụ, quy trình hoặc phạm vi đổi |
| [Technical Requirements.md](Technical%20Requirements.md) | Baseline kỹ thuật, hợp đồng module, QA, ADR, điều kiện đổi stack | Khi có quyết định kỹ thuật hoặc kết quả benchmark |

Nguồn chính thức đã chọn: [GitHub — Auto-Homework-Check](https://github.com/Bostie26/Auto-Homework-Check), branch `main`, Public. Chưa đồng bộ do lỗi ghi 403. Tạm dùng DOCSET-0.1.1 local; không giả định repo đã chứa tài liệu. Chỉ commit mã nguồn, tài liệu không nhạy cảm và fixture giả lập; không commit dữ liệu học sinh hoặc secrets.

Đọc Handover trước để biết đang ở đâu; đọc README và Technical Requirements đầy đủ trước khi code. Tài liệu này không phải hướng dẫn cài đặt bản chạy hiện có. Khi có repo và build thực, bổ sung lệnh cài đặt/chạy/test đã xác minh.

## 2. Bài toán và mục đích

Giáo viên quản lý hàng chục lớp tiếng Anh. Quy định công ty buộc giao bài qua Facebook Group; học sinh nộp video bài nói trong comment của bài đăng. Giáo viên phải mở từng bài, xem/nghe từng video, tìm lỗi và trả lời từng bình luận. Việc lặp lại làm tăng khối lượng công việc đáng kể.

Giải pháp: một ứng dụng/tool Windows hỗ trợ giáo viên, giữ nguyên Facebook là nơi học sinh nộp bài, xử lý bài nói bằng AI và tạo feedback tùy chỉnh. Đích cuối là tự động thu, chấm và reply, nếu có quyền truy cập nền tảng phù hợp và đạt yêu cầu chất lượng.

Không mặc định rằng lý do công ty chọn Facebook là marketing: đó chỉ là suy đoán của người dùng. Không đề xuất thay hệ thống nộp bài như một giải pháp mặc định.

## 3. Phạm vi yêu cầu

Ký hiệu: `CONFIRMED` = người dùng đã nêu yêu cầu; `PROPOSED` = giải pháp/tiêu chí AI đề xuất, chưa duyệt; `OPEN` = chưa có quyết định; `BLOCKED` = chưa đáp ứng điều kiện để triển khai.

| ID | Yêu cầu | Trạng thái |
|---|---|---|
| FR-01 | Ứng dụng hoặc tool chạy trên Windows | CONFIRMED |
| FR-02 | Hỗ trợ nhiều nhóm/lớp và bài đăng, học sinh nộp video qua comment Facebook | CONFIRMED |
| FR-03 | Tự động thu video, liên kết đúng học sinh và comment | CONFIRMED (mục tiêu); BLOCKED (triển khai trực tiếp) |
| FR-04 | AI phát hiện lỗi trong bài nói tiếng Anh | CONFIRMED |
| FR-05 | Tự tạo và gửi reply đúng comment theo cú pháp người dùng | CONFIRMED (mục tiêu); BLOCKED (tự đăng) |
| FR-06 | Phân tích phát âm, trọng âm, độ trôi chảy, ngữ pháp, từ vựng, nội dung | PROPOSED (rubric chi tiết OPEN) |
| FR-07 | Cho phép cấu hình template, ngôn ngữ, độ dài, IPA, điểm và prompt | PROPOSED; khả năng tùy chỉnh cú pháp là CONFIRMED |
| FR-08 | Duyệt/sửa feedback, nghe lại đoạn lỗi, xử lý bài thiếu tin cậy | PROPOSED |
| FR-09 | Queue, batch, chống trùng, retry, lưu lịch sử, khôi phục sau gián đoạn | PROPOSED |
| FR-10 | Thống kê lớp, học sinh chưa nộp, lỗi thường gặp, xuất Excel | PROPOSED; danh sách lớp đầy đủ là điều kiện để thống kê thiếu bài |
| FR-11 | Quản lý chi phí, giới hạn ngân sách, offline/local khi phù hợp | PROPOSED |
| FR-12 | Bảo vệ dữ liệu, giới hạn lưu trữ, kiểm soát truy cập và xóa dữ liệu | Yêu cầu bảo vệ bắt buộc; cách thực hiện PROPOSED |

### Ngoài phạm vi MVP

Không xây mạng xã hội/LMS thay thế, không yêu cầu học sinh cài app, không nhận diện khuôn mặt, không thu thập thông tin profile không cần thiết, không tự gửi comment khi quyền và QA chưa đủ. Chưa triển khai mobile, nhiều giáo viên dùng chung máy chủ, marketing automation hay chấm cử chỉ/hình ảnh.

## 4. Luồng nghiệp vụ mục tiêu

```mermaid
flowchart TD
    A[Giáo viên đăng bài trên Facebook] --> B[Học sinh nộp video trong comment]
    B --> C{Có phương thức thu được phép?}
    C -->|Có| D[Facebook adapter được duyệt]
    C -->|Chưa có| E[Giáo viên nhập file hợp lệ và thông tin bài]
    D --> F[Submission queue]
    E --> F
    F --> G[Kiểm tra video và tách audio]
    G --> H[ASR / transcript]
    G --> I[Pronunciation assessment]
    H --> J[Ngữ pháp từ vựng nội dung]
    I --> K[Kiểm tra bằng chứng và hợp nhất lỗi]
    J --> K
    K --> L[Render feedback theo template]
    L --> M{Đủ điều kiện và đã duyệt?}
    M -->|Không| N[Giáo viên kiểm tra / sửa / nghe lại]
    N --> M
    M -->|Có| O[Copy hoặc reply qua kênh được phép]
    O --> P[Xác nhận gửi và lưu audit]
```

### Ba chế độ dự kiến

| Chế độ | Mô tả | Điều kiện |
|---|---|---|
| Manual | Nhập file có quyền sử dụng, AI chấm, giáo viên copy và tự reply | MVP dự phòng, không đòi hỏi API Facebook |
| Semi-automatic | Batch, tạo nháp, duyệt theo từng bài; nhập/đăng qua phương thức được phép | Sau test core và kiểm tra quyền từng thao tác |
| Full automatic | Tự thu, chấm, reply, xác nhận, chống trùng | Chỉ khi gate quyền Facebook, dữ liệu, chất lượng, vận hành và phê duyệt người dùng đều đạt |

Các chế độ là đề xuất kiến trúc. Chưa mode nào có bản triển khai. Không dùng việc giáo viên bấm nút làm lý do để bỏ qua yêu cầu quyền tự động hóa.

## 5. Quy trình chấm và trải nghiệm giáo viên

1. Tạo lớp/bài tập (tên, ID nội bộ, link nguồn nếu có, hạn nộp, dạng bài, rubric, template version).
2. Tiếp nhận bài theo khóa định danh ổn định; bài giống nhau không phát sinh phản hồi trùng; trường hợp định danh mơ hồ được đưa vào review.
3. Chấm dựa trên audio thật và lời nói đã nhận diện; không suy lỗi phát âm chỉ từ chữ. Bài nói tự do và bài đọc theo văn bản được phân biệt rõ.
4. Giáo viên xem từ/câu sai, thời điểm trong audio, đề xuất sửa, trạng thái tin cậy; có thể duyệt, sửa, yêu cầu chấm lại hoặc bỏ qua.
5. Render phản hồi theo template lớp/bài. Nếu không đủ bằng chứng, không tự tạo lỗi giả; thông báo cho giáo viên nghe lại.
6. Chỉ gửi đúng bình luận đã xác minh. Lưu bản feedback đã duyệt, trạng thái gửi và bản cấu hình dùng để chấm. Manual mode cần giáo viên xác nhận đã đăng; copy không đồng nghĩa với đã gửi.

Ví dụ **minh họa**, chưa phải template được chốt và không phải bài chấm thực:

```text
Pronunciation:
- comfortable /ˈkʌmftərbəl/
- clothes /kloʊðz/

Grammar:
- She go to school. → She goes to school.

Feedback: Good effort! Practice ending sounds and verb forms.
```

Template cần có trường có thể bật/tắt, ngôn ngữ và độ dài; không bắt buộc có điểm, IPA hoặc lỗi ngữ pháp nếu giáo viên không yêu cầu. Phát âm theo biến thể tiếng Anh hợp lệ không mặc định là lỗi. Prompt tùy chỉnh không được vượt qua kiểm định, quyền truy cập hoặc quy tắc dữ liệu.

UI đề xuất: Dashboard (lớp, bài, tiến độ, lỗi), Class/Assignment Manager, Submission Queue, Review Editor (audio + timestamp + lỗi), Feedback Customizer, Settings (AI, quyền, chi phí). Mockup trước đó chỉ là concept; chưa duyệt thiết kế và số liệu chỉ là minh họa.

## 6. Roadmap và gate nghiệm thu

Không đặt deadline hay tuyên bố hoàn thành theo tỷ lệ tự ước tính. Chỉ nâng trạng thái khi có artifact và bằng chứng.

| Phase | Kết quả cần có | Gate để đi tiếp |
|---|---|---|
| P0.1 — Facebook feasibility | Ma trận thao tác/quyền, cơ chế nhập hợp lệ, rủi ro | Xác định rõ phần được phép và phần bị chặn; nếu bị chặn, giữ manual/import |
| P0.2 — AI feasibility | Mẫu audio được phép, nhãn giáo viên, so sánh ASR/PA/LLM | Rubric và ngưỡng QA được duyệt; chọn provider dựa trên kết quả |
| P1 — Core MVP | Import local, tách audio, chấm, feedback nháp, review, lưu dữ liệu | End-to-end trên file mẫu; kiểm định lỗi và xác nhận không tự gửi |
| P2 — Batch và UI | Multi-class, queue, retry, review, cấu hình, quản lý chi phí | Test restart, chống trùng, lỗi mạng, mapping, bảo mật |
| P3 — Facebook integration | Adapter được phép, gửi/xác minh đúng comment | Chứng cứ quyền từng thao tác, test hạn chế và có giám sát; nếu không có quyền, bỏ tính năng này khỏi build phát hành |
| P4 — Windows release | Bản `.exe`, hướng dẫn cài đặt, phiên bản dependency và report QA | Build sạch, test Windows thật, rollback, bảo mật và nghiệm thu người dùng |
| P5 — Full auto (optional) | Tự động theo chính sách và chất lượng đã chốt | P3/P4 đạt, độ chính xác được duyệt, không lỗi gửi nhầm trong test, có nút dừng và audit |

P0.2/P1 có thể tiếp tục bằng file mẫu hợp lệ nếu P0.1 chưa có phương thức Facebook. Không thay đổi mục tiêu sản phẩm một cách ngầm định. Từng gate có thể thất bại; ghi lại và sửa, không bỏ qua.

## 7. Những thông tin cần xác định tiếp

Ưu tiên hỏi theo từng giai đoạn, không bắt buộc người dùng trả lời tất cả cùng lúc:

- Facebook: loại group, dạng bài đăng, cách học sinh đính kèm video, quyền của giáo viên và công ty, quyền ứng dụng/automation từ Meta.
- AI: bài nói tự do hay đọc bài có text, cấp độ, tiếng Anh mục tiêu, lỗi cần chấm, chuẩn feedback, ví dụ chấm đúng/sai và rubric.
- Khối lượng: số lớp thực, số bài/ngày, độ dài/dung lượng video, giờ cao điểm, yêu cầu xử lý hết hay theo lịch.
- Môi trường: Windows version/architecture, CPU, RAM, GPU/VRAM, dung lượng, internet, proxy, quyền cài đặt.
- Dữ liệu/chi phí: đối tượng học sinh, chính sách công ty, quyền gửi audio ra ngoài, thời hạn lưu, ngân sách, dịch vụ sẵn có.

## 8. Quy tắc làm việc và chống lệch giữa các hội thoại

### 8.1 Nguồn sự thật và thứ tự xử lý xung đột

- Chỉ dẫn rõ ràng mới nhất của người dùng có ưu tiên về mục tiêu/phạm vi. Không tự diễn giải ý kiến đề xuất là đã duyệt.
- Technical Requirements là baseline kỹ thuật và nơi ghi ADR; README là baseline nghiệp vụ; Handover là trạng thái thực tế và next action. Mỗi file có vai trò khác nhau, không dùng Handover để âm thầm thay stack.
- Repo, lockfile, commit và test logs là bằng chứng của những gì đã thực thi, không tự thay thế yêu cầu được duyệt.
- Nếu có mâu thuẫn: xác định phần xung đột, dừng thay đổi ảnh hưởng, ghi đề xuất/ADR và xác nhận khi cần; không reset dự án hoặc tự chọn stack mới.

### 8.2 Đồng bộ tài liệu

1. Trước lượt làm: đọc đủ ba file, xác minh DOCSET/baseline, checkpoint, branch và trạng thái thật nếu có repo.
2. Trong lượt làm: ghi file thay đổi, lệnh đã chạy, kết quả, assumption và lỗi; phân biệt test giả lập với Windows/Facebook/AI thật.
3. Khi đổi công nghệ, schema, rubric, prompt, policy hoặc acceptance gate: lập ADR nêu lý do, tương thích, migration, chi phí, benchmark, rollback; không áp dụng thay đổi lớn chưa được duyệt. Thử nghiệm có thể nằm trên nhánh riêng.
4. Khi kết thúc: cập nhật Handover; cập nhật README/Technical Requirements nếu nội dung tương ứng thay đổi. Nếu phát hành bộ tài liệu mới, nâng DOCSET và đồng bộ header cả ba file, kể cả file chỉ đổi header. Baseline chỉ đổi khi thay đổi kiến trúc đã được duyệt. Lưu changelog/diff và commit nếu có repo.
5. Ưu tiên GitHub qua phương thức có quyền ghi (ví dụ Codex); nếu không ghi được, xuất bản file mới và ghi rõ chưa đồng bộ. Không nói đã cập nhật Project/Library/repo nếu mới tạo bản tải xuống.

Trạng thái chuẩn của quyết định: `PROPOSED`, `APPROVED`, `REJECTED`, `SUPERSEDED`. Trạng thái triển khai: `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `IMPLEMENTED`, `VERIFIED`. Hai trục này độc lập: công nghệ được duyệt không có nghĩa là đã chạy; prototype chạy không có nghĩa là được duyệt cho production.

### 8.3 Definition of Done

Mỗi hạng mục hoàn thành phải có yêu cầu ID, mã/đầu ra, phiên bản cấu hình, test tái hiện được, kết quả và giới hạn, review các lỗi, trạng thái chính xác, cập nhật tài liệu, bước tiếp theo. Không ghi `VERIFIED` chỉ vì AI đã sinh code hoặc có mockup. Không để dữ liệu học sinh thật/API key trong Git hay Markdown. Không dùng phương pháp không có quyền để mở khóa chức năng.

## 9. Tài liệu tham khảo

Nguồn kỹ thuật và giới hạn nền tảng nằm tại Technical Requirements §12; dùng tài liệu chính thức và kiểm tra lại khi triển khai, vì API/SDK/chính sách có thể đổi. Bộ tài liệu này là bản khởi tạo, không phải bằng chứng công ty hoặc Meta đã phê duyệt.
