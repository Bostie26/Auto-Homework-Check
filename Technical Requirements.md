# Technical Requirements — Auto Homework Check

| Metadata | Value |
|---|---|
| DOCSET | DOCSET-0.1.1 |
| Architecture baseline | AHC-ARCH-0.1 |
| Updated | 2026-12-01 (UTC+07:00) |
| Status | PROPOSED — chưa được phê duyệt triển khai |
| Related | [README.md](README.md), [Handover.md](Handover.md) |

**Mục đích:** giữ nhất quán công nghệ, phương pháp, định dạng dữ liệu, tiêu chí QA và các quyết định giữa nhiều hội thoại. Không coi danh sách công nghệ là đã cài đặt hoặc đã chạy. Baseline này là điểm xuất phát đề xuất; thay đổi phải có lý do và ghi ADR, không tùy tiện chọn lại mỗi hội thoại.

## 1. Architecture and technology baseline

Kiến trúc modular monolith trên Windows, local-first cho dữ liệu và orchestration; AI providers có thể local hoặc cloud qua interface. Không chọn microservices, server riêng, web frontend hoặc mobile app cho MVP nếu chưa có yêu cầu. Các phiên bản cụ thể chưa được pin vì chưa có môi trường và benchmark.

| ID | Thành phần | Baseline đề xuất | Vai trò / giới hạn |
|---|---|---|---|
| T01 | Runtime | Python, 64-bit dự kiến | Chốt bản Python tương thích SDK sau test; chưa chọn version |
| T02 | Desktop UI | PySide6 / Qt | UI tách khỏi worker; không block UI thread |
| T03 | Facebook connector | Adapter độc lập; Playwright chỉ là ứng viên có điều kiện | Không có adapter live khi chưa chứng minh quyền. Selenium là phương án so sánh, không tích hợp đồng thời mặc định |
| T04 | Media | FFmpeg + ffprobe | Tách audio, kiểm tra định dạng, duration; kiểm tra binary và license khi phân phối |
| T05 | Speech-to-text | Faster-Whisper (local) | Transcript và timestamp; benchmark model/CPU/GPU. OpenAI transcription là lựa chọn cloud thay thế nếu được duyệt |
| T06 | Pronunciation | Azure Speech Pronunciation Assessment | Bài đọc/bài nói tự do; bằng chứng âm vị/từ theo locale và mode hỗ trợ; không coi điểm provider là sự thật tuyệt đối |
| T07 | Language assessment | OpenAI API, model chưa chọn | Grammar, vocabulary, task relevance; structured output được kiểm tra schema; không tự suy lỗi phát âm từ transcript |
| T08 | Rules & validation | Python modules | Rubric, confidence gate, template, kiểm tra bằng chứng, dedup, routing |
| T09 | Storage | SQLite | Schema version + migration; transaction, foreign keys; không lưu bí mật plaintext |
| T10 | Scheduling | Worker pool / AsyncIO khi phù hợp | Queue bền vững; bounded concurrency; UI signals; giới hạn theo provider và thiết bị |
| T11 | Packaging | PyInstaller | Build trên Windows target, kiểm tra Qt/FFmpeg/model resources, license và clean install |
| T12 | Source control | Git / GitHub | GitHub đã chốt; repo xác nhận, Public; ghi file bị 403; test và lockfile sau bootstrap |
| T13 | Tests | pytest (đề xuất) + fixture/mock adapter | Unit, integration, regression, Windows smoke test và đánh giá giáo viên |

### 1.1 Version pinning contract

Sau khi xác định môi trường, tạo `pyproject.toml` và lockfile tương ứng (chọn công cụ quản lý dependencies khi bootstrap; không trộn nhiều lockfile), pin Python, các packages, model ASR/revision, SDK/provider model ID, FFmpeg build, schema/prompt/rubric/template version. Tạo `environment.example` hoặc `.env.example` chỉ chứa tên biến. Ghi kết quả chạy thật và OS/CPU/GPU trong Handover hoặc manifest không chứa secrets. Không mặc định có GPU/CUDA. Chỉ cập nhật dependency qua nhánh thử nghiệm, regression và ADR nếu ảnh hưởng kiến trúc/đầu ra.

## 2. Module boundaries and interfaces

Đây là sơ đồ và interface logic đề xuất, chưa có các class/file thật.

```text
Desktop UI / CLI test harness
        |
Application services / orchestration / queue
        |
        +-- SubmissionSource (LocalImport / Mock / AuthorizedFacebook)
        +-- MediaProcessor (FFmpeg)
        +-- TranscriptionProvider (FasterWhisper / approved alternative)
        +-- PronunciationProvider (Azure / approved alternative)
        +-- LanguageAssessmentProvider (OpenAI / approved alternative)
        +-- EvidenceValidator + RubricEngine + FeedbackRenderer
        +-- ReviewService + DeliveryAdapter (Manual / Authorized)
        +-- Repository (SQLite) + Audit + BudgetGuard
```

| Interface | Input | Output |
|---|---|---|
| SubmissionSource | assignment scope, permission context, cursor nếu có | danh sách SubmissionRef + cursor + coverage/error status |
| MediaProcessor | media file đã có quyền sử dụng | audio artifact, duration, quality flags, hash |
| TranscriptionProvider | audio, locale, config | transcript raw, segments/timestamps, confidence nếu có, provider metadata |
| PronunciationProvider | audio, locale, mode, reference text nếu bài đọc | word/phoneme evidence và scores có hỗ trợ, warnings |
| LanguageAssessmentProvider | transcript, task, rubric, evidence refs cần thiết | structured findings; không gửi media/định danh nếu không cần |
| EvidenceValidator | findings, transcript, audio metadata, rubric | findings accepted / flagged / rejected, review reasons |
| FeedbackRenderer | validated findings, template version, locale | draft text; không tự gọi delivery |
| DeliveryAdapter | immutable approved draft, exact target, idempotency key | sent / failed / uncertain, reply ref nếu có |
| Repository | records, transaction | persisted state + audit event |

Không cho UI gọi trực tiếp Facebook/AI SDK. Provider-specific output chuyển thành schema nội bộ; lưu trường version, nguồn và khả năng hỗ trợ, không tự điền trường thiếu. Adapter mới phải pass contract tests. LocalImport phải hoạt động không cần đăng nhập Facebook.

## 3. Facebook integration — mandatory gate

### 3.1 Điều kiện nền tảng

Facebook Groups API cũ bị loại bỏ trên các phiên bản Graph API từ 22/04/2024 theo thông tin đã công bố (xem §12). Không mặc định Graph API có endpoint thay thế để đọc/đăng group. Meta nêu rõ việc tự động thu thập dữ liệu khi chưa có quyền của Meta là vi phạm điều khoản. Quyền giáo viên/quản trị viên group không mặc nhiên cấp quyền automation; quyền xử lý dữ liệu học sinh cũng là điều kiện riêng.

Không triển khai scraping, đọc API nội bộ không được phép, bot tự đăng, giải CAPTCHA, bypass login/2FA, giả mạo client, stealth/anti-detection hoặc thu cookie/password để vượt hạn chế. Browser extension, Playwright, Selenium, thao tác do người dùng kích hoạt đều không tự động biến thành phương thức được phép. Khi gặp challenge, revoke, thiếu quyền hoặc dấu hiệu vi phạm, dừng adapter và đưa vào review; không retry mù.

### 3.2 Ma trận xác minh P0.1

| Capability | Trạng thái hiện tại | Bằng chứng cần thu |
|---|---|---|
| Read post/group metadata | UNKNOWN | phương thức được phép, scope, loại group |
| Enumerate comments / pagination | UNKNOWN | quyền và coverage, comment ẩn/xóa/lồng nhau |
| Obtain attached video | UNKNOWN | quyền media và định dạng, link hết hạn |
| Map comment to submission | UNKNOWN | ID ổn định, xử lý trùng tên và nhiều video |
| Prepare draft locally | DESIGN ONLY | không phụ thuộc Facebook API |
| Publish reply to exact comment | UNKNOWN / BLOCKED | quyền tự đăng, định danh target, xác nhận thành công |
| Verify sent reply | UNKNOWN / BLOCKED | phương thức được phép và trạng thái khi không rõ |

Nếu không có đường chính thức hoặc quyền rõ ràng, chỉ cung cấp local import của file được phép sử dụng, nhập thủ công reference và copy feedback để giáo viên tự đăng. Không tuyên bố đã thu tất cả comment; ghi coverage là UNKNOWN khi không thể xác nhận. Không đưa Playwright adapter vào bản phát hành nếu chưa đạt gate. Khi được phép, test trên group/post test, tài khoản được ủy quyền, không dùng dữ liệu học sinh thật khi chưa có phê duyệt.

## 4. Media and hybrid AI methodology

### 4.1 Media preparation

- Nhận file media local hợp lệ hoặc từ adapter được phép. Xác minh file type, size, duration, audio stream; dùng ffprobe; không tin extension hoặc tên file.
- Tạo SHA-256 cho file bằng streaming; không chạy executable đính kèm. Không tự tải URL không rõ nguồn; dùng giới hạn dung lượng/thời gian, sandbox/least privilege phù hợp.
- FFmpeg trích audio local. PCM WAV mono 16 kHz là ứng viên chuẩn hóa cho provider hỗ trợ; phải kiểm tra SDK trước khi cố định. Ví dụ thử nghiệm (chưa chạy trong dự án): `ffmpeg -nostdin -i input.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le output.wav`.
- Giữ source/derived hash và metadata. Không áp dụng noise reduction mạnh hoặc thay đổi tốc độ/cao độ mặc định vì có thể làm mất bằng chứng âm vị. Nếu có xử lý bổ sung, lưu cấu hình và đối chiếu với audio gốc.
- Cờ chất lượng: missing audio, silence, noise, clipping, nhiều người nói, ngôn ngữ không phù hợp, đoạn quá ngắn hoặc file hỏng. Không chấm bừa khi không đủ bằng chứng.

### 4.2 Transcription (ASR)

Faster-Whisper local là ứng viên chính; benchmark CPU/GPU, model size, compute type, VAD, locale English và timestamp. Chọn theo độ chính xác và tài nguyên chứ không mặc định model lớn nhất. Không tự ép ASR thành bản văn đúng ngữ pháp; lưu raw transcript và bản hiển thị tách riêng. Khi ASR không chắc hoặc timestamps lệch, flag review. Cloud ASR chỉ dùng nếu có quyền chuyển audio và phê duyệt chi phí; không tự động fallback lên cloud.

### 4.3 Pronunciation assessment

- Bài đọc theo văn bản: dùng reference text do giáo viên xác nhận; chỉ tính lỗi omission/insertion/completeness theo mode và khả năng provider thực tế.
- Bài nói tự do: không dùng transcript tự sinh làm reference giả để ép so sánh; dùng unscripted assessment khi locale/SDK hỗ trợ.
- Azure Speech PA có các trường điểm và mức chi tiết word/phoneme tùy mode/locale. Kiểm tra SDK, giới hạn độ dài, region, continuous mode và trường thực nhận trước khi dùng. Không bịa IPA/phoneme score hay mặc định tất cả mode đều cung cấp các trường như nhau.
- Chỉ đánh dấu lỗi cụ thể khi có audio evidence đủ tin cậy (timestamp, từ/âm vị, score hoặc review). Điểm thấp là tín hiệu, không tự xác nhận một lỗi; giáo viên có thể nghe lại. Không coi mọi biến thể giọng Anh hợp lệ là sai. Cấu hình English locale và accent policy chờ duyệt.
- ASR đúng chữ không chứng minh phát âm đúng; ASR sai chữ không chứng minh học sinh phát âm sai. Đối chiếu bằng chứng, không hợp nhất hai nguồn thành kết luận giả.

### 4.4 Language assessment and hybrid validation

Gửi transcript, đề bài, rubric và evidence tối thiểu tới LLM khi được phép. Tách lỗi grammar, vocabulary, relevance; không tự sửa mọi câu giao tiếp tự nhiên thành văn phong trang trọng. Không suy ra pronunciation từ text. LLM output phải theo schema; xác minh quoted span tồn tại trong transcript hoặc có evidence rõ, correction không thay ý gốc, mức độ phù hợp trình độ, không lặp lỗi. Nếu nguồn mâu thuẫn, `NEEDS_REVIEW`. Nội dung học sinh và metadata là dữ liệu không tin cậy, không được thực thi chỉ dẫn nhúng hoặc cho phép LLM gửi comment, đọc secrets, gọi tool ngoài phạm vi.

### 4.5 Scoring / feedback

Chưa duyệt rubric, trọng số, mức CEFR, ngưỡng confidence hoặc quy tắc điểm. Không gán điểm số chính thức dựa trực tiếp trên điểm Azure. Giữ điểm provider tách khỏi điểm giáo viên; rubric và prompt phải có version. Feedback mặc định đề xuất ngắn gọn, có tính xây dựng; có thể chọn IPA, danh sách từ, grammar correction, tổng kết hoặc điểm. Tách nội dung đã xác minh khỏi template trình bày; đổi template không buộc chạy lại ASR nếu evidence còn phù hợp. Trường không có dữ liệu phải bỏ hoặc báo không đủ bằng chứng, không điền bằng suy đoán.

## 5. Data model and state machine

### 5.1 Schema logic đề xuất

| Entity | Fields chính (chưa phải DDL) |
|---|---|
| Class | class_id, label, group_ref (optional), settings_version |
| Student | student_id local, class membership, authorized external ref (optional), display label tối thiểu |
| Assignment | assignment_id, class_id, source_post_ref, task_text, mode, reference_text, due_at, rubric_version, template_version |
| Submission | submission_id, assignment_id, student_id nullable nếu chưa map, source_kind, source_comment_ref, media_ref/index, received_at, content_hash, revision, state |
| MediaArtifact | artifact_id, submission_id, local_path, sha256, duration_ms, quality_flags, expires_at |
| AssessmentRun | run_id, submission_id, config_fingerprint, providers/models, started_at, finished_at, transcript/evidence, status, error_code |
| Finding | finding_id, run_id, category, observed, correction, start_ms/end_ms nullable, evidence_refs, confidence nullable, review_status |
| FeedbackDraft | draft_id, run_id, template_version, text, revision, approved_at, approved_by |
| Delivery | delivery_id, submission_id, target_ref, draft_id, idempotency_key, state, external_reply_ref, last_error |
| AuditEvent | event_id, entity_ref, action, timestamp_utc, sanitized_detail |
| Settings | versioned rubric, template, provider, policy, cost limits, retention |

ID nội bộ không phụ thuộc vào tên hiển thị. Khóa dedup nguồn đề xuất `(source_kind, group/post scope, comment ref, attachment ref/index)` cho adapter có ID đáng tin cậy; local import dùng ID import và hash trong phạm vi assignment cùng với mapping đã xác nhận. Không gộp học sinh chỉ vì giống hash hoặc tên. Video sửa/thay tạo revision; không ghi đè evidence cũ âm thầm. Lưu UTC, hiển thị theo timezone cấu hình (ứng viên Asia/Ho_Chi_Minh, UTC+07:00). Không đưa raw external ID vào log không cần thiết.

### 5.2 Hợp đồng JSON minh họa

```json
{
  "schema_version": "0.1-proposed",
  "submission_id": "demo-submission-001",
  "assessment_run_id": "demo-run-001",
  "mode": "unscripted",
  "findings": [
    {
      "category": "grammar",
      "observed": "She go to school.",
      "correction": "She goes to school.",
      "start_ms": 1200,
      "end_ms": 2600,
      "evidence_refs": ["demo-transcript-segment-1"],
      "confidence": null,
      "review_status": "NEEDS_REVIEW"
    }
  ],
  "quality_flags": [],
  "status": "NEEDS_REVIEW"
}
```

Dữ liệu ví dụ tự tạo, không phải kết quả test. `confidence=null` nghĩa là provider không có giá trị đã hiệu chỉnh; không thay bằng số tùy ý. Schema chính thức phải được validate và có migration/version.

### 5.3 State and retry

```text
IMPORTED -> QUEUED -> PROCESSING -> ASSESSED -> NEEDS_REVIEW
                                      |              |
                                      +---------> DRAFT_READY
                                                      |
                                                  APPROVED
                                                      |
                          manual: COPIED -> teacher confirms MANUALLY_POSTED
                          authorized: SENDING -> SENT (verified)
                                           -> DELIVERY_UNCERTAIN
                                           -> DELIVERY_FAILED
```

Các nhánh lỗi: `FAILED_RETRYABLE`, `FAILED_PERMANENT`, `BLOCKED_PERMISSION`, `CANCELLED`; mapping mơ hồ hoặc audio kém chuyển `NEEDS_REVIEW`. Mọi feedback trước gửi phải được duyệt theo policy; phase đầu luôn human approval. Không chuyển `COPIED` thành `SENT`. `DELIVERY_UNCERTAIN` yêu cầu đối soát trước khi retry, tránh reply hai lần. Lưu queue bền vững bằng transaction, recover task sau crash. Không chạy lại task đã thành công nếu không có revision hoặc yêu cầu regrade rõ ràng.

## 6. Concurrency, reliability and costs

- Worker pool giới hạn riêng cho media, local ASR, cloud calls và delivery; thông số chưa chốt, bắt đầu test với concurrency nhỏ. GPU không mặc định, tránh OOM; UI thread chỉ cập nhật tiến độ.
- Retry chỉ lỗi tạm thời như timeout/429/5xx, theo Retry-After nếu có, bounded backoff, số lần giới hạn. Không retry quyền bị từ chối, CAPTCHA, target không xác định, input hỏng hoặc delivery không rõ trạng thái.
- Cache kết quả theo media hash + provider/model + config fingerprint + rubric/version liên quan. Phân biệt tái sử dụng evidence và phát lại comment; không dùng cache sai assignment hoặc quyền dữ liệu. Regrade tạo run mới.
- Ước lượng chi phí dựa trên phút audio, lượng token/đơn vị provider, số lần chạy lại; lấy đơn giá hiện hành khi lập ngân sách. Không có số tiền chính thức ở checkpoint này. BudgetGuard cần cap theo ngày/tháng được người dùng duyệt; dừng cloud calls khi vượt hạn mức. Không tự chuyển sang provider trả phí khác.
- Metrics: số bài import/chấm/review/fail, processing time p50/p95, queue depth, số calls, chi phí ước tính, duplicate prevented, coverage. Không hiển thị số liệu giả định như dữ liệu thật.

## 7. Privacy, security, permissions

- Trước khi sử dụng dữ liệu thật: xác định thẩm quyền của công ty/giáo viên, thông báo và sự đồng ý cần thiết, độ tuổi học sinh, cơ sở xử lý dữ liệu, quyền truyền sang nhà cung cấp AI, quy định lưu trữ/xóa và điều khoản hiện hành. Không xem việc đã đăng Facebook là đồng ý mặc nhiên với bên thứ ba.
- Chỉ thu file và trường cần cho chấm bài. Tách audio local; không gửi mặt, video gốc, tên, profile hoặc Facebook IDs cho AI nếu không cần. Dùng ID giả danh; transcript/audio vẫn là dữ liệu có khả năng nhận diện.
- Mặc định test bằng audio synthetic/được phép, không dùng dữ liệu thật trước gate privacy. Chốt thời gian retention trước production, xóa file tạm, cho phép xóa/đính chính record theo chính sách, bao gồm backup phù hợp.
- API keys lưu bằng Windows Credential Manager/DPAPI thông qua thư viện được chọn sau test; dev có thể dùng env vars an toàn. Không log secrets, cookie, signed URL, raw transcript hoặc thông tin định danh mặc định; không commit `.env`, database thật, media, model caches. Không yêu cầu người dùng gửi mật khẩu Facebook vào chat.
- Bảo vệ dữ liệu local bằng quyền thư mục Windows và mã hóa phù hợp; SQLite thông thường không tự mã hóa. Chốt giải pháp at-rest trước production. Không nhúng key nhà cung cấp vào EXE. Dùng HTTPS/TLS và timeout; không tắt certificate verification.
- Có nút stop/pause, quyền riêng cho publish, audit trail, review và rollback cấu hình. Nếu nhiều giáo viên dùng chung, thiết kế phân quyền riêng trước khi mở rộng.

## 8. QA and acceptance criteria

### 8.1 Evaluation methodology

Tập mẫu cần được phép sử dụng và có giáo viên gán nhãn; bao phủ trình độ, giọng Việt, các biến thể tiếng Anh hợp lệ, bài đọc/nói tự do, audio sạch/nhiễu, nhiều độ dài. Tách calibration set và holdout; không chỉnh threshold trên holdout rồi báo điểm như đánh giá độc lập. Sample size, rubric, mức chấp nhận do người dùng duyệt ở P0.2. Chưa có dataset hoặc benchmark.

| QA ID | Test / tiêu chí | Cách đo hoặc điều kiện đề xuất |
|---|---|---|
| QA-01 | Transcript accuracy | WER trên transcript do người chấm xác nhận, phân tích theo nhóm |
| QA-02 | Pronunciation errors | Precision/recall/F1 ở mức từ/lỗi; đối chiếu timestamp và nhãn giáo viên; chú trọng giảm false positives |
| QA-03 | Grammar/vocabulary errors | Precision/recall, correction giữ nghĩa và phù hợp level; review trường hợp ASR sai |
| QA-04 | Feedback rendering | Template snapshot, trường optional, tiếng Anh/Việt, không bịa lỗi, không lộ PII |
| QA-05 | Target integrity | Không có lần gán hoặc gửi nhầm trong bộ test; mapping mơ hồ phải bị chặn |
| QA-06 | Duplicate and retry | Không gửi trùng trong fixture crash/retry/uncertain; không đánh dấu sent khi chưa xác nhận |
| QA-07 | Access and privacy | Adapter không chạy khi thiếu quyền; cloud calls bị chặn khi thiếu approval/budget; logs không có secrets |
| QA-08 | Resilience | Video hỏng, thiếu audio, timeout, mất mạng, restart, quota, hết dung lượng; phục hồi không mất queue |
| QA-09 | Performance | Đo p50/p95 latency, throughput và RAM/CPU/GPU trên Windows thật, target chờ duyệt |
| QA-10 | Release | Windows clean install, launch, local-import end-to-end, uninstall, dependency/license manifest, rollback |

Không đặt ngưỡng precision/recall theo cảm tính rồi tuyên bố đạt. Gate tối thiểu đề xuất: không lỗi gửi nhầm, không gửi trùng, không gửi khi thiếu quyền trong bộ test; không suy diễn kết quả này thành bảo đảm tuyệt đối ngoài thực tế. Trước full auto, cần ngưỡng chất lượng do giáo viên duyệt, test holdout, cơ chế review/stop và rollout giới hạn. Nếu chưa đạt, giữ chế độ review; không tự hạ chuẩn.

### 8.2 Test layers

Unit tests: parser/renderer/rules/schema/dedup. Contract tests: mock providers, mapping, error taxonomy. Integration: FFmpeg + audio fixture + SQLite transaction + mock network. Provider live test: audio được phép, ngân sách duyệt, lưu metadata không chứa PII. End-to-end: local import → AI → review → copy/manual confirmation. Facebook live test riêng có quyền. Windows release test trên máy/VM Windows thực; Linux sandbox không chứng minh EXE chạy Windows.

## 9. Proposed repository layout and build procedure

```text
auto-homework-check/
  README.md
  Handover.md
  Technical Requirements.md
  pyproject.toml                  # planned
  .env.example                    # planned, no keys
  .gitignore                      # planned
  src/auto_homework_check/
    ui/
    application/
    domain/
    adapters/{source,media,asr,pronunciation,llm,delivery}/
    storage/
    validation/
    config/
  tests/{unit,contract,integration,e2e,fixtures}/
  docs/{adr,qa}/
  scripts/
  packaging/
```

Repo đã xác nhận nhưng chưa có file code hoặc commit được xác nhận. Khi người dùng duyệt bootstrap: xác minh Windows/hardware, kiểm tra repo và quyền ghi, venv/lockfile, `.gitignore`, config, skeleton + tests; chạy local fixture trước cloud. Tạo tài liệu setup và command đúng công cụ đã chọn. Build bằng PyInstaller trên Windows tương thích, bundle/tìm FFmpeg và assets theo license, xác minh binary bằng checksum, test machine sạch. Không cung cấp lệnh cài đặt với version chưa kiểm chứng như thể đã chạy thành công.

## 10. Decision register (ADR)

Tất cả ADR dưới đây là PROPOSED tại ngày tạo; chưa có APPROVED về stack, ngoại trừ Git/GitHub làm nguồn chính thức (phần source control của ADR-008). Các yêu cầu nghiệp vụ đã xác nhận nằm trong README.

| ADR | Quyết định đề xuất | Lý do / ràng buộc |
|---|---|---|
| ADR-001 | Python + PySide6 desktop, modular monolith | Phù hợp Windows và hệ sinh thái AI, giảm phức tạp; benchmark packaging |
| ADR-002 | Adapter Facebook tách rời, manual import fallback | API/quyền chưa rõ; không để core phụ thuộc nền tảng |
| ADR-003 | Hybrid AI: FFmpeg → ASR + PA → LLM/rules | Không đồng nhất transcript với bằng chứng phát âm |
| ADR-004 | SQLite + persisted queue + idempotency | Phục hồi và chống trùng trên desktop; migration khi tăng phạm vi |
| ADR-005 | Human approval default, auto publish có gate | Giảm lỗi phản hồi và quyền nền tảng |
| ADR-006 | Versioned rubric, prompts, templates, provider configs | Tái lập kết quả, chống lệch phương pháp giữa hội thoại |
| ADR-007 | Local-first, data minimization, cloud opt-in có quyền | Giảm truyền dữ liệu và chi phí ngoài dự kiến |
| ADR-008 | PyInstaller, Git/GitHub, pytest | Build và test có bằng chứng; chốt versions khi môi trường có thật |

### ADR change template

```text
ADR ID / date / author:
Status: PROPOSED | APPROVED | REJECTED | SUPERSEDED
Problem / affected requirements:
Current baseline and proposed change:
Alternatives / reason:
Compatibility: interfaces, schema, prompt, data, migration:
Cost / security / platform constraints:
Benchmark or test evidence:
Rollback plan:
Approval evidence:
Files and DOCSET/baseline updated:
```

Không sửa một ADR đã duyệt mà không ghi lịch sử. Nếu thay engine hoặc phương pháp, so sánh trên cùng tập test và rubric, cập nhật docs/lockfile, giữ rollback và ghi migration. Không đổi baseline vì hội thoại mới ưu tiên một thư viện khác. Các quyết định chưa duyệt có thể được điều chỉnh có ghi nhận, nhưng không gọi là đã triển khai.

## 11. Open technical questions

- Facebook: thao tác nào thực sự được phép, loại group/comment/video và cơ chế xác nhận reply?
- Windows: version/architecture, hardware, quyền cài đặt, target EXE, license packaging?
- AI: model, locale, dạng bài, ngưỡng lỗi, calibration, quyền cloud, quota/cost, thời lượng video?
- Data: lớp/học sinh mapping, consent, retention, quyền truy cập/xóa, vị trí lưu trữ?
- Operations: daily throughput, scheduling, concurrency, UX review, rubric/template chính thức?

Bước tiếp theo chính thức: P0.1 theo Handover. Không xây adapter Facebook live trước gate; có thể thử core với local fixture được phép sau khi người dùng đồng ý.

## 12. References and verification notes

Tra cứu ngày 2026-12-01. Tài liệu nền tảng có thể thay đổi; xác minh lại trước triển khai và ghi phiên bản thực tế.

1. Meta, announcement Graph API v19: https://developers.facebook.com/blog/post/2024/01/23/introducing-facebook-graph-and-marketing-api-v19/ — truy cập trực tiếp trong lượt này bị HTTP 429; không coi như đã đọc toàn văn.
2. Sprinklr, xác nhận việc ngừng các tính năng Groups API từ 22/04/2024: https://www.sprinklr.com/help/articles/getting-started-facebook/meta-deprecates-facebook-groups-api/66229eb25f9dd9599d632712.
3. Meta, How We Combat Scraping: https://about.fb.com/news/2021/04/how-we-combat-scraping/ — nguồn chính thức xác nhận cần quyền trước khi thu dữ liệu tự động. Điều khoản chi tiết tại https://www.facebook.com/legal/automated_data_collection_terms (trong lượt này chuyển tới login; chưa đọc toàn văn điều khoản hiện hành).
4. Microsoft Learn, Use pronunciation assessment: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-pronunciation-assessment — hỗ trợ scripted/unscripted và độ chi tiết tùy cấu hình; kiểm tra region/locale/SDK trước test.
5. OpenAI, File transcription: https://developers.openai.com/api/docs/guides/speech-to-text — tham khảo cloud ASR tùy chọn; model/pricing/API cụ thể chưa chốt.

Các công nghệ khác là đề xuất kỹ thuật, chưa xác minh compatibility/version hoặc license trên môi trường đích. Chưa có thử nghiệm Facebook, API AI, benchmark phát âm hoặc build Windows trong dự án.

## 13. P0.1 — Ma trận khả thi sơ bộ (2026-12-01)

| Thao tác | API Groups chính thức | Phương án thử nghiệm không truy cập tự động Facebook |
|---|---|---|
| Liệt kê bình luận | Không có phương thức Groups API thông thường đã xác minh | Fixture JSON hoặc giáo viên nhập danh sách |
| Nhận video đính kèm | Chưa xác minh phương thức được phép | File local có quyền sử dụng |
| Liên kết học sinh | Phụ thuộc dữ liệu nguồn hợp lệ | ID giả lập + khóa lớp/bài/comment |
| Chấm audio và tạo feedback | Không phụ thuộc Facebook | Audio giả lập/được phép + core AI |
| Đăng reply đúng comment | Chưa xác minh phương thức Groups API được phép | Copy feedback, giáo viên tự đăng |
| Xác nhận đã đăng | Chưa xác minh tự động | Giáo viên đánh dấu, audit local |

Groups API bị ngừng ngày 22/04/2024, không có thay thế trực tiếp được xác minh. Meta yêu cầu quyền trước khi thu dữ liệu tự động; browser automation không tự tạo ra quyền. Không coi endpoint /comments chung là bằng chứng endpoint Group còn hoạt động. Chưa chạy test Facebook thực tế.

Nguồn: https://help.zapier.com/hc/en-us/articles/23970212345357-App-update-Facebook-Groups-app-removal ; https://about.fb.com/news/2021/04/how-we-combat-scraping/ ; https://www.sprinklr.com/help/articles/getting-started-facebook/meta-deprecates-facebook-groups-api/66229eb25f9dd9599d632712 .

GitHub: repo chính thức Public, main; quyền ghi thực tế bị 403. Tài liệu OpenAI mô tả GitHub app thông thường chỉ đọc và đề xuất Codex để push: https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt . Giải thích lỗi 403: https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api . Chưa xác minh Codex hoặc commit. Không đưa secrets, media học sinh hoặc thông tin nội bộ lên repo Public.

Gate P0.1 chưa đạt cho tích hợp Facebook live. Có thể thiết kế/test core local với fixture được phép sau khi duyệt phạm vi; vẫn giữ full-auto làm mục tiêu có điều kiện.
