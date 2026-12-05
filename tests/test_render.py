import json

from mfg.load import load
from mfg.render import PAGES, render


def test_render_writes_every_page(data, tmp_path):
    ds = load(data)
    out = tmp_path / "site"
    render(ds, out)
    for page in PAGES:
        assert (out / page).exists()
    assert (out / "static" / "style.css").exists()
    dump = json.loads((out / "source-data.json").read_text(encoding="utf-8"))
    assert len(dump["matchups"]) == len(ds.matchups)


def test_every_claim_shows_patch_confidence_and_sources(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    html = (tmp_path / "site" / "matchups.html").read_text(encoding="utf-8")
    assert html.count('class="answer') == len(ds.matchups)
    assert html.count("checked 2.1.0.3") >= len(ds.matchups)
    assert "https://mechabellum.wiki.gg/wiki/Vulcan" in html
    for unit in ds.units:
        assert f'id="{unit["id"]}"' in html


def test_footer_credits_sources(data, tmp_path):
    render(load(data), tmp_path / "site")
    for page in PAGES:
        html = (tmp_path / "site" / page).read_text(encoding="utf-8")
        assert "wiki.gg" in html and "MechaMonarch" in html
