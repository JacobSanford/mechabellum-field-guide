"""Render the dataset to a static site with Jinja2."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import REPO_ROOT, icons
from .load import Dataset
from .staleness import all_records, stale_hits

TEMPLATE_DIR = REPO_ROOT / "templates"
PAGES = {
    "index.html": "index.html.j2",
    "intents.html": "intents.html.j2",
    "threats.html": "threats.html.j2",
    "matchups.html": "matchups.html.j2",
    "upgrades.html": "upgrades.html.j2",
    "sources.html": "sources.html.j2",
}
PRINT_PAGES = {
    "print/unit-counters.html": "print/matchups.html.j2",
    "print/threats.html": "print/threats.html.j2",
    "print/intents.html": "print/intents.html.j2",
    "print/upgrades.html": "print/upgrades.html.j2",
}
GRADE_ORDER = {"strong": 0, "moderate": 1, "weak": 2}
RELATION_ORDER = {"favorable": 0, "contextual": 1, "even": 2, "unfavorable": 3}
TIER_ORDER = {"core": 0, "strong": 1, "situational": 2, "niche": 3, "trap": 4, "unranked": 5}
WORTH_ORDER = {
    "strong": 0,
    "situational": 1,
    "unrated": 2,
    "niche": 3,
    "overpriced-from-scratch": 4,
}


def _ref_unit(ref: str) -> str:
    return ref.split("/", 1)[0]


def tech_synergy_view(ds: Dataset, record: dict) -> dict:
    """A tech synergy with the units it touches and, for a chain, its drawn path."""
    units: list[str] = []

    def add(uid):
        if uid not in units:
            units.append(uid)

    path = []
    for ref in record.get("steps", []):
        tech = ds.tech(ref) or {}
        if not path:
            path.append({"kind": "unit", "id": _ref_unit(ref)})
        add(_ref_unit(ref))
        summons = tech.get("summons", {})
        path.append({"kind": "tech", "ref": ref, "rank": summons.get("rank")})
        if summons:
            path.append({"kind": "unit", "id": summons["unit"]})
            add(summons["unit"])
    for ref in record.get("techs", []) + record.get("carries", []):
        add(_ref_unit(ref))
    for uid in record.get("partners", []):
        add(uid)
    triggers = {_ref_unit(r) for r in record.get("steps", [])[:1] + record.get("techs", [])}
    return {"ts": record, "units": units, "triggers": triggers, "path": path}


def techset_view(ds: Dataset, techset: dict) -> dict:
    """A unit's techs grouped for display: the buy order, the conditional ones, the rest."""
    techs = techset["techs"]
    ordered = sorted((t for t in techs if "order" in t), key=lambda t: t["order"])
    ordered += [t for t in techs if "order" not in t and t["tier"] == "core"]
    strong = [t for t in techs if "order" not in t and t["tier"] == "strong"]
    situational = [t for t in techs if "order" not in t and t["tier"] == "situational"]
    traps = [t for t in techs if "order" not in t and t["tier"] == "trap"]
    rest = sorted(
        (
            t
            for t in techs
            if "order" not in t and t["tier"] not in ("core", "strong", "situational", "trap")
        ),
        key=lambda t: TIER_ORDER[t["tier"]],
    )
    return {
        "set": techset,
        "unit": techset["unit"],
        "ordered": ordered,
        "strong": strong,
        "situational": situational,
        "traps": traps,
        "rest": rest,
        "charted": techset["unit"] in ds.unit_by_id,
    }


def _env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    return env


def _answers_for(ds: Dataset, enemy: str) -> list[dict]:
    """Claims that say how to deal with `enemy`, phrased from the answering unit's side."""
    rows = []
    for m in ds.matchups:
        if m["object"] == enemy and m["relation"] in ("favorable", "contextual", "even"):
            rows.append({"answer": m["subject"], "claim": m, "flipped": False})
        elif m["subject"] == enemy and m["relation"] == "unfavorable":
            rows.append({"answer": m["object"], "claim": m, "flipped": True})
    rows.sort(
        key=lambda r: (
            RELATION_ORDER[r["claim"]["relation"] if not r["flipped"] else "favorable"],
            GRADE_ORDER[r["claim"]["grade"]],
            ds.unit_name(r["answer"]),
        )
    )
    return rows


def build_context(ds: Dataset) -> dict:
    def stale(kind, record):
        return stale_hits(ds, kind, record)

    synergy_views = sorted(
        (
            {**tech_synergy_view(ds, t), "stale": stale("tech-synergy", t)}
            for t in ds.tech_synergies
        ),
        key=lambda v: (v["ts"]["kind"] != "chain", WORTH_ORDER[v["ts"]["worth"]]),
    )

    def synergies_for(unit_ids):
        """Tech synergies started by a tech on one of these units."""
        wanted = set(unit_ids)
        return [v for v in synergy_views if wanted & v["triggers"]]

    def icon(ref_or_tech):
        tech = ds.tech(ref_or_tech) if isinstance(ref_or_tech, str) else ref_or_tech
        return icons.icon(tech)

    enemies = []
    for unit in sorted(ds.units, key=lambda u: u["name"]):
        enemies.append(
            {
                "unit": unit,
                "stale": stale("unit", unit),
                "answers": [
                    {**row, "stale": stale("matchup", row["claim"])}
                    for row in _answers_for(ds, unit["id"])
                ],
                "beats": sorted(
                    (
                        m
                        for m in ds.matchups
                        if m["subject"] == unit["id"] and m["relation"] == "favorable"
                    ),
                    key=lambda m: ds.unit_name(m["object"]),
                ),
                "synergies": [s for s in ds.synergies if unit["id"] in s["units"]],
                "tech_synergies": [v for v in synergy_views if unit["id"] in v["units"]],
            }
        )
    entry = 0
    for e in enemies:
        for row in e["answers"]:
            entry += 1
            row["n"] = entry
    live = ds.patch_by_version[ds.meta["live_patch"]]
    baseline = ds.patch_by_version[ds.meta["balance_baseline"]]
    cited = sorted(
        {e["source"] for _, r in all_records(ds) for e in r["evidence"]}
        | {e["source"] for ts in ds.techsets for t in ts["techs"] for e in t.get("evidence", [])}
        | {p["source"] for p in ds.patches}
    )
    return {
        "ds": ds,
        "meta": ds.meta,
        "live": live,
        "baseline": baseline,
        "sources": ds.source_by_id,
        "cited_sources": [ds.source_by_id[s] for s in cited if s in ds.source_by_id],
        "unit_name": ds.unit_name,
        "tech": ds.tech,
        "icon": icon,
        "sprite": icons.sprite(),
        "upgrade_path": ds.upgrade_path,
        "units": ds.unit_by_id,
        "techsets": [
            {**techset_view(ds, t), "stale": stale("techs", t)}
            for t in sorted(ds.techsets, key=lambda t: ds.unit_name(t["unit"]))
        ],
        "techset_for": ds.techset_by_unit,
        "tech_synergies": synergy_views,
        "synergies_for": synergies_for,
        "enemies": enemies,
        "intents": [{"intent": i, "stale": stale("intent", i)} for i in ds.intents],
        "threats": [{"threat": t, "stale": stale("threat", t)} for t in ds.threats],
        "stale_count": sum(1 for kind, r in all_records(ds) if stale(kind, r)),
        "counts": {
            "units": len(ds.units),
            "matchups": len(ds.matchups),
            "intents": len(ds.intents),
            "threats": len(ds.threats),
            "techsets": len(ds.techsets),
            "tech_synergies": len(ds.tech_synergies),
        },
    }


def source_data(ds: Dataset) -> dict:
    return {
        "meta": ds.meta,
        "sources": ds.sources,
        "roster": ds.roster,
        "patches": ds.patches,
        "units": ds.units,
        "matchups": ds.matchups,
        "synergies": ds.synergies,
        "intents": ds.intents,
        "threat_classes": ds.threats,
        "techs": ds.techsets,
        "tech_synergies": ds.tech_synergies,
    }


def render(ds: Dataset, out: Path) -> list[Path]:
    out = Path(out)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    shutil.copytree(TEMPLATE_DIR / "static", out / "static")
    env = _env()
    ctx = build_context(ds)
    written = []
    for page, template in {**PAGES, **PRINT_PAGES}.items():
        html = env.get_template(template).render(page=page, **ctx)
        path = out / page
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        written.append(path)
    data_path = out / "source-data.json"
    data_path.write_text(
        json.dumps(source_data(ds), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    written.append(data_path)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return written
