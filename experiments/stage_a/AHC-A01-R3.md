# AHC-A01-R3 — Automatic Video Discovery

Ngày 2026-12-01 (UTC+07:00). Hồ sơ đầu vào trên `main` tại `8390119240b019f94f2eec400b0249752001a212`. [AHC-A01](AHC-A01.md) chỉ xác minh tham chiếu bài viết. Lượt này tập trung vào bình luận và video đính kèm.

## Phương thức và điều kiện truy cập

| Phương thức | Khả năng và điều kiện |
|---|---|
| Meta Graph API | Ưu tiên nếu xác minh được loại bài và quyền ứng dụng. Page Post Comments liệt kê nút Comment và phân trang cho bài đăng Page, có yêu cầu quyền phụ thuộc tài nguyên. Cần kiểm tra ứng dụng có đọc được bình luận của người dùng và metadata đính kèm có Video ID cho đúng bài. Không suy ra quyền Group từ endpoint Page hoặc từ URL `story.php`. [Page Post Comments](https://developers.facebook.com/docs/graph-api/reference/page-post/comments/), [Comment](https://developers.facebook.com/docs/graph-api/reference/comment), [Page](https://developers.facebook.com/docs/graph-api/reference/page/) |
| Playwright | Tự động hóa trình duyệt từ URL bài viết. Khả năng điều khiển trình duyệt không cấp quyền tự động thu dữ liệu trên Facebook. [Playwright Python](https://playwright.dev/python/docs/intro), [Chính sách Meta](https://about.fb.com/news/2021/04/how-we-combat-scraping/) |
| Selenium | WebDriver hỗ trợ điều hướng, chờ và đọc phần tử trong trình duyệt. Cùng điều kiện quyền Meta như Playwright. [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/), [Chính sách Meta](https://about.fb.com/news/2021/04/how-we-combat-scraping/) |
| Browser Extension | Chrome `activeTab` cấp quyền tạm thời cho tab sau khi người dùng kích hoạt extension. Quyền tab thuộc trình duyệt. Việc đọc tự động bình luận vẫn cần quyền Meta, kể cả khi người dùng đã đăng nhập và kích hoạt một lần. [Chrome activeTab](https://developer.chrome.com/docs/extensions/develop/concepts/activeTab), [Chính sách Meta](https://about.fb.com/news/2021/04/how-we-combat-scraping/) |

Hồ sơ P0.1 ghi nhận Groups API cũ đã ngừng. Với bài mẫu, chưa xác minh loại Page/Profile/Group, quyền Meta cho phép liệt kê bình luận, hoặc API được cấp quyền trả Video ID đính kèm. Chưa chạy truy cập Facebook live, nên không có mã HTTP hay kết quả tìm video live để báo cáo.

## Thiết kế và kiểm thử fixture

Đầu vào duy nhất của CLI là URL bài viết. Chương trình tách cặp `story_fbid` và `id`, tìm đúng bài trong dữ liệu cục bộ, duyệt từng trang bình luận và ghép ID bình luận với ID của video đính kèm. Dữ liệu giả lập sử dụng schema chuẩn hóa nội bộ, gồm các comment và reply đã được liệt kê thành bản ghi. Schema này chưa được xác nhận là phản hồi thực tế của Meta. Chương trình bỏ qua liên kết trong nội dung văn bản, ghi riêng đính kèm video thiếu ID và khử trùng theo cặp bình luận/video. Một video có thể xuất hiện ở nhiều bình luận.

Khi có quyền, nguồn live cần phân giải URL sang đúng bài qua phương thức Meta hỗ trợ, đọc các trang bình luận và reply được phép, rồi chuẩn hóa ID đính kèm có bằng chứng. Trường hợp đọc thiếu trang hoặc thiếu ID cần được báo là chưa xác định. Chỉ so sánh URL đối chứng với đầu ra live sau khi chương trình đã phát hiện video. Phiên này chưa có đầu ra live để đối chiếu. Fixture và thuật toán chỉ dùng ID tổng hợp.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s experiments/stage_a -p test_discover_comment_videos.py -v
python3 experiments/stage_a/discover_comment_videos.py 'https://m.facebook.com/story.php?story_fbid=1001&id=2001'
```

**Fixture PASS (4/4).** CLI trả ba cặp video/bình luận, gồm video ở trang sau, hai video trong một reply và cùng video ở hai bình luận khác nhau. Một bình luận thiếu Video ID được đánh dấu chưa xác định. Kiểm thử cũng bao phủ bài cùng story ID khác chủ sở hữu, bài không có trong snapshot và URL có tham số trùng.

**Nghiệm thu Facebook live — BLOCKED, chưa đạt.** Chưa xác minh được phương thức Meta cho phép đọc danh sách bình luận và Video ID đính kèm cho đúng bài viết. Gate P0.1 live giữ nguyên. Bước tiếp theo là xác minh loại tài nguyên và quyền của ứng dụng cho hai thao tác đó trước khi chạy nghiệm thu từ URL bài.
