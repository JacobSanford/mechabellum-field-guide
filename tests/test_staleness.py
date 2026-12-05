from mfg.load import load
from mfg.render import render
from mfg.staleness import record_id, stale_report


def add_patch(data, unit="crawler"):
    (data / "patches" / "2.2.yaml").write_text(
        f"""version: "2.2"
released: 2026-12-20
kind: balance
source: steam-news
changes:
  - {{unit: {unit}, tech: subterranean-blitz, summary: "Damage reduction 35% to 30%"}}
""",
        encoding="utf-8",
    )


def test_nothing_stale_at_live_patch(data):
    assert stale_report(load(data)) == []


def test_later_patch_marks_dependants(data):
    add_patch(data)
    report = {(kind, record_id(r)) for kind, r, _ in stale_report(load(data))}
    assert ("matchup", "vulcan-vs-crawler") in report
    assert ("matchup", "crawler-vs-marksman") in report
    assert ("intent", "swarm") in report
    assert ("unit", "crawler") in report
    assert ("matchup", "vulcan-vs-fang") not in report
    assert ("matchup", "fortress-vs-phoenix") not in report


def test_revalidating_clears_flag(data):
    add_patch(data)
    path = data / "matchups" / "vulcan.yaml"
    path.write_text(
        path.read_text(encoding="utf-8")
        .replace("id: vulcan-vs-crawler", "id: vulcan-vs-crawler")
        .replace('validated_through: "2.1.0.3"', 'validated_through: "2.2"', 1),
        encoding="utf-8",
    )
    report = {record_id(r) for _, r, _ in stale_report(load(data))}
    assert "vulcan-vs-crawler" not in report


def test_stale_badge_renders(data, tmp_path):
    add_patch(data)
    render(load(data), tmp_path / "site")
    html = (tmp_path / "site" / "matchups.html").read_text(encoding="utf-8")
    assert "Needs review" in html
    assert "Damage reduction 35% to 30%" in html
