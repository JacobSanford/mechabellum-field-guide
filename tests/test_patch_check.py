from mfg.load import load
from mfg.patch_check import missing_updates, parse_feed

FEED = {
    "appnews": {
        "appid": 669330,
        "newsitems": [
            {"gid": "900", "title": "Update 2.2", "url": "u", "date": 1797000000},
            {"gid": "899", "title": "[Test Server] Update 2.2", "url": "u", "date": 1796500000},
            {"gid": "1851095567572064", "title": "Update 2.1.0.3", "url": "u", "date": 1796287476},
            {
                "gid": "1849827110427830",
                "title": "Update 2.1.0.1 - Auto Battler Fest 50% Off Sale",
                "url": "u",
                "date": 1795083775,
            },
            {"gid": "5", "title": "Hotfixes", "url": "u", "date": 1795000000},
            {"gid": "1846651706673096", "title": "Update 2.0.0.4", "url": "u", "date": 1791950000},
        ],
    }
}


def test_parse_feed_extracts_versions():
    updates = parse_feed(FEED)
    assert [u.version for u in updates] == ["2.2", "2.2", "2.1.0.3", "2.1.0.1", "2.0.0.4"]
    assert updates[1].test_server


def test_missing_updates_reports_only_new_live_posts(data):
    missing = missing_updates(load(data), parse_feed(FEED))
    assert [u.version for u in missing] == ["2.2"]
