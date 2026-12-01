"""Discover comment video IDs from a local, synthetic post snapshot."""

import argparse
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

FIXTURE = Path(__file__).parent / "fixtures" / "comment_video_posts.json"
FACEBOOK_HOSTS = {"facebook.com", "www.facebook.com", "m.facebook.com"}


def numeric_id(value):
    return isinstance(value, str) and value.isascii() and value.isdecimal() and value.lstrip("0") != ""


def post_identity(url):
    parts = urlsplit(url)
    if (parts.scheme, parts.path) != ("https", "/story.php") or parts.netloc not in FACEBOOK_HOSTS:
        raise ValueError("expected an HTTPS Facebook story.php URL")
    params = parse_qs(parts.query, keep_blank_values=True)
    story = params.get("story_fbid", [])
    owner = params.get("id", [])
    if len(story) != 1 or len(owner) != 1 or not all(map(numeric_id, (story[0], owner[0]))):
        raise ValueError("expected one numeric story_fbid and one numeric id")
    return story[0], owner[0]


def discover(post_url, snapshot):
    identity = post_identity(post_url)
    posts = [post for post in snapshot["posts"] if (post["story_fbid"], post["owner_id"]) == identity]
    if len(posts) != 1:
        raise ValueError("post identity must match exactly one fixture post")

    matches = set()
    unresolved = set()
    for page in posts[0]["comment_pages"]:
        for comment in page:
            comment_id = comment["id"]
            if not isinstance(comment_id, str) or not comment_id.strip():
                raise ValueError("fixture comment has no stable ID")
            for attachment in comment.get("attachments", []):
                if attachment["type"] != "video":
                    continue
                video_id = attachment.get("video_id")
                if numeric_id(video_id):
                    matches.add((comment_id, video_id))
                else:
                    unresolved.add(comment_id)
    return {
        "source": "fixture",
        "videos": [{"comment_id": comment, "video_id": video} for comment, video in sorted(matches)],
        "comments_with_unresolved_video_ids": sorted(unresolved),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("post_url", help="synthetic Facebook story.php URL from the local fixture")
    args = parser.parse_args()
    try:
        snapshot = json.loads(FIXTURE.read_text(encoding="utf-8"))
        result = discover(args.post_url, snapshot)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
