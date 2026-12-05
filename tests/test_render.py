import json

from mfg.load import load
from mfg.render import PAGES, PRINT_PAGES, render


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


def test_print_sheets_number_every_claim(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    for page in PRINT_PAGES:
        assert (tmp_path / "site" / page).exists()
    html = (tmp_path / "site" / "print" / "unit-counters.html").read_text(encoding="utf-8")
    assert html.count('class="entry answer"') == len(ds.matchups)
    for n in range(1, len(ds.matchups) + 1):
        assert f'id="n{n}"' in html
        assert f'<span class="num">{n}</span>' in html


def _page(tmp_path, page):
    return (tmp_path / "site" / page).read_text(encoding="utf-8")


def test_heavy_single_target_buys_melting_point_range_first(data, tmp_path):
    render(load(data), tmp_path / "site")
    for page in ("intents.html", "print/intents.html"):
        html = _page(tmp_path, page)
        plan = html[html.index("heavy-single-target") :]
        mp = plan.index("Range Enhancement")
        assert mp < plan.index("Energy Absorption")


def test_every_answer_has_an_upgrade_line(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    html = _page(tmp_path, "threats.html")
    answers = sum(len(t["candidates"]) for t in ds.threats)
    assert html.count('class="upgrade') >= answers


def test_every_tech_synergy_renders(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    for page in ("upgrades.html", "print/upgrades.html"):
        html = _page(tmp_path, page)
        for ts in ds.tech_synergies:
            assert ts["title"] in html, (page, ts["id"])


def test_sprite_has_every_glyph_in_use(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    html = _page(tmp_path, "upgrades.html")
    for techset in ds.techsets:
        for t in techset["techs"]:
            assert f'id="ti-g-{t["icon"]["glyph"]}"' in html
            if "badge" in t["icon"]:
                assert f'id="ti-b-{t["icon"]["badge"]}"' in html


def test_recommended_units_open_their_upgrades_entry(data, tmp_path):
    render(load(data), tmp_path / "site")
    threats = _page(tmp_path, "threats.html")
    assert 'href="upgrades.html#up-arclight"' in threats
    assert 'class="unit" href="matchups.html#vulcan"' not in threats


def test_home_lists_four_ways_in(data, tmp_path):
    render(load(data), tmp_path / "site")
    home = _page(tmp_path, "index.html")
    assert home.count('class="door"') == 4
    assert 'href="upgrades.html"' in home


def test_tech_names_carry_their_effect_outside_upgrades(data, tmp_path):
    ds = load(data)
    render(ds, tmp_path / "site")
    effect = ds.tech("melting-point/range-enhancement")["effect"]
    assert f'title="{effect}"' in _page(tmp_path, "intents.html")
    assert 'class="tn" href=' not in _page(tmp_path, "upgrades.html")


def test_enemy_headings_read_as_two_words(data, tmp_path):
    render(load(data), tmp_path / "site")
    assert '<span class="pre">Enemy </span>Crawler' in _page(tmp_path, "matchups.html")


def test_arrows_carry_their_meaning_for_screen_readers(data, tmp_path):
    render(load(data), tmp_path / "site")
    assert '<span class="sr-only"> then </span>' in _page(tmp_path, "threats.html")
    assert '<span class="sr-only"> makes </span>' in _page(tmp_path, "upgrades.html")


def test_search_boxes_have_status_regions(data, tmp_path):
    render(load(data), tmp_path / "site")
    assert 'id="unit-filter-status" class="sr-only" role="status"' in _page(
        tmp_path, "matchups.html"
    )
    assert 'id="up-filter-status" class="sr-only" role="status"' in _page(tmp_path, "upgrades.html")
