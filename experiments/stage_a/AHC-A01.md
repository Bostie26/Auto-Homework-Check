# AHC-A01 — Facebook Post Access

Ngày 2026-12-01 (UTC+07:00). Hồ sơ đầu vào trên `main` tại `a9bcea855c20dabca3ee9c11d8b6922656c5ea56`. DOCSET-0.1.1, baseline đề xuất AHC-ARCH-0.1.

## Phương thức truy cập

- Meta cung cấp `GET /v27.0/oembed_post` cho bài viết có thể nhúng công khai. Tài liệu ghi Meta bỏ yêu cầu access token từ 15/06/2026. Đây là API lấy mã nhúng cho URL bài viết. [Meta Graph API — oEmbed Post](https://developers.facebook.com/docs/graph-api/reference/oembed-post)
- Graph API Page Post hỗ trợ bài đăng của Page và có thể yêu cầu Page Public Content Access. Chưa xác minh URL mẫu là Page Post hoặc dự án có quyền đọc qua endpoint đó. [Meta Graph API — Page Post](https://developers.facebook.com/docs/graph-api/reference/page-post/)
- P0.1 đã ghi nhận việc ngừng Groups API. Khi mở lại thông báo v19 của Meta, công cụ tra cứu nhận HTTP 429. Quyền đọc tự động qua trang web, quyền Groups API thay thế và quyền đọc nội dung thô vẫn chưa được xác minh cho dự án. [Thông báo v19](https://developers.facebook.com/blog/post/2024/01/23/introducing-facebook-graph-and-marketing-api-v19/), [Chính sách của Meta về thu thập tự động](https://about.fb.com/news/2021/04/how-we-combat-scraping/)

## Kết quả thực tế

Chạy với Python 3.12.14 trong Codex Cloud, dùng thư viện chuẩn, không token và không cookie. Dùng URL kiểm thử từ task làm đối số, giữ URL đầy đủ ngoài repository công khai.

```sh
python3 experiments/stage_a/check_post_oembed.py '<URL kiểm thử từ task>'
python3 experiments/stage_a/check_post_oembed.py 'https://m.facebook.com/story.php?story_fbid=0&id=0'
```

| Phép thử | HTTP và URL đích | Bằng chứng |
|---|---|---|
| URL do chủ dự án cung cấp | HTTP 200. Đích là `https://graph.facebook.com/v27.0/oembed_post` với `url` và `omitscript=true`. Không có chuyển hướng HTTP. | JSON oEmbed có `provider_name=Facebook`, `type=rich`. Thuộc tính `data-href` của phần tử nhúng trả đúng URL di động, khớp cả `story_fbid` và `id`. Thoát 0. |
| Đối chứng ID 0/0 | HTTP 400 tại cùng endpoint với URL đối chứng. | Graph code 100, `(#100) Invalid parameter`. Không xác nhận bài, thoát 1. |

**Kết luận:** đã xác minh Meta trả mã nhúng tham chiếu đúng URL đích. Mã nhúng quan sát được chỉ có một phần tử `div`, không có văn bản nội dung. Việc bài hiển thị khi render, sự tồn tại/khả năng đọc độc lập ngoài tham chiếu oEmbed, loại Page/Profile/Group và quyền đọc bình luận hoặc media đều chưa được xác minh. URL HTTP đích là API Graph, còn URL bài viết là tham chiếu trong phản hồi, chưa truy cập trực tiếp bằng Python. Phạm vi đọc nội dung qua API vẫn bị chặn vì chưa có endpoint và quyền phù hợp được xác minh cho bài này. Gate P0.1 live giữ trạng thái BLOCKED.
