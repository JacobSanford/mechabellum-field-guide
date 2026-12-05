"""Compare the official Steam news feed with data/patches.

One HTTP request per run, to the public Steam Web API. The command reports
update posts that have no patch file; it never edits data.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import urllib.request
from dataclasses import dataclass

from .load import Dataset

APP_ID = 669330
FEED_URL = (
    "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/"
    f"?appid={APP_ID}&count=20&maxlength=200&feeds=steam_community_announcements&format=json"
)
USER_AGENT = "mechabellum-field-guide-patch-check/0.1"
TITLE_RE = re.compile(
    r"^(?P<test>\[Test Server\]\s*)?Update\s+(?P<version>\d+(?:\.\d+)*[a-z]?(?:x\d+)?)\b"
)


@dataclass
class FeedUpdate:
    gid: str
    title: str
    version: str
    test_server: bool
    date: dt.date
    url: str


def parse_feed(payload: dict) -> list[FeedUpdate]:
    updates = []
    for item in payload.get("appnews", {}).get("newsitems", []):
        match = TITLE_RE.match(item.get("title", ""))
        if not match:
            continue
        updates.append(
            FeedUpdate(
                gid=str(item["gid"]),
                title=item["title"],
                version=match["version"],
                test_server=bool(match["test"]),
                date=dt.datetime.fromtimestamp(item["date"], dt.UTC).date(),
                url=item.get("url", ""),
            )
        )
    return updates


def fetch_feed(timeout: float = 20.0) -> dict:
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def missing_updates(ds: Dataset, updates: list[FeedUpdate]) -> list[FeedUpdate]:
    """Live update posts with no patch file, newer than the oldest recorded patch."""
    known_gids = {p.get("steam_gid") for p in ds.patches}
    known_versions = {p["version"] for p in ds.patches}
    oldest = min((p["released"] for p in ds.patches), default="0000-00-00")
    return [
        u
        for u in updates
        if not u.test_server
        and u.gid not in known_gids
        and u.version not in known_versions
        and u.date.isoformat() >= oldest
    ]
