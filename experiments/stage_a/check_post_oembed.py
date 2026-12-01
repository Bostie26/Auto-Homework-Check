"""Check whether Facebook's official oEmbed API recognizes a public post URL."""

import argparse
import json
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENDPOINT = "https://graph.facebook.com/v27.0/oembed_post"
FACEBOOK_HOSTS = {"facebook.com", "www.facebook.com", "m.facebook.com"}


class StopAtRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        return None


class EmbedPostLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = (attributes.get("class") or "").split()
        if tag in {"div", "blockquote"} and "fb-post" in classes:
            href = attributes.get("data-href")
            if href:
                self.links.append(href)


def story_identity(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.netloc not in FACEBOOK_HOSTS:
        return None
    query = parse_qs(parts.query)
    story = query.get("story_fbid", [])
    owner = query.get("id", [])
    if parts.path == "/story.php" and len(story) == len(owner) == 1:
        if all(value.isascii() and value.isdecimal() for value in (story[0], owner[0])):
            return story[0], owner[0]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("post_url", help="HTTPS Facebook story.php URL")
    args = parser.parse_args()
    identity = story_identity(args.post_url)
    if identity is None:
        parser.error("expected a Facebook story.php URL with numeric story_fbid and id")

    query = urlencode({"url": args.post_url, "omitscript": "true"})
    request = Request(f"{ENDPOINT}?{query}", headers={"Accept": "application/json"})
    try:
        with build_opener(StopAtRedirect).open(request, timeout=20) as response:
            print(f"HTTP status: {response.status}")
            print(f"HTTP URL: {response.geturl()}")
            payload = json.load(response)
    except HTTPError as error:
        with error:
            print(f"HTTP status: {error.code}")
            print(f"HTTP URL: {error.geturl()}")
            if error.headers.get("Location"):
                print(f"Redirect location (not followed): {error.headers['Location']}")
            try:
                detail = json.load(error).get("error", {})
                print(f"Graph error: code={detail.get('code')}, "
                      f"subcode={detail.get('error_subcode')}, message={detail.get('message')}")
            except (ValueError, AttributeError):
                print("No readable Graph error JSON.")
        print("Target post: UNCONFIRMED")
        return 1
    except (URLError, TimeoutError, ValueError) as error:
        print(f"Request failed: {error}")
        print("Target post: UNCONFIRMED")
        return 1

    if isinstance(payload, dict) and isinstance(payload.get("html"), str):
        links = EmbedPostLinks()
        links.feed(payload["html"])
        for link in links.links:
            if story_identity(link) == identity:
                print(f"Matched post URL: {link}")
                print("Target post reference: MATCHED in oEmbed response")
                return 0
    print("Target post: UNCONFIRMED (no matching post reference in oEmbed response)")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
