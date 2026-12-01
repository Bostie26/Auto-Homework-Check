import json
import unittest

from discover_comment_videos import FIXTURE, discover

POST = "https://m.facebook.com/story.php?story_fbid=1001&id=2001"


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_later_page_reply_deduplication_and_non_attachments(self):
        self.assertEqual(
            discover(POST, self.snapshot),
            {
                "source": "fixture",
                "videos": [
                    {"comment_id": "comment-reply", "video_id": "3001"},
                    {"comment_id": "comment-reply", "video_id": "3002"},
                    {"comment_id": "comment-video", "video_id": "3001"},
                ],
                "comments_with_unresolved_video_ids": ["comment-unresolved"],
            },
        )

    def test_same_story_id_different_owner(self):
        other_post = "https://m.facebook.com/story.php?story_fbid=1001&id=2002"
        self.assertEqual(
            discover(other_post, self.snapshot)["videos"],
            [{"comment_id": "other-post-comment", "video_id": "4001"}],
        )

    def test_unknown_post_is_not_reported_as_empty(self):
        with self.assertRaisesRegex(ValueError, "one fixture post"):
            discover(POST.replace("2001", "2003"), self.snapshot)

    def test_duplicate_url_parameters_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "one numeric"):
            discover(POST + "&id=", self.snapshot)


if __name__ == "__main__":
    unittest.main()
