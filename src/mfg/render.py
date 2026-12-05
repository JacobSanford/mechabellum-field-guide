"""Render the dataset to a static site with Jinja2."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from . import REPO_ROOT
from .load import Dataset
from .staleness import stale_hits

TEMPLATE_DIR = REPO_ROOT / "templates"
PAGES = {
    "index.html": "index.html.j2",
    "intents.html": "intents.html.j2",
    "threats.html": "threats.html.j2",
    "matchups.html": "matchups.html.j2",
    "sources.html": "sources.html.j2",
}
GRADE_ORDER = {"strong": 0, "moderate": 1, "weak": 2}
RELATION_ORDER = {"favorable": 0, "contextual": 1, "even": 2, "unfavorable": 3}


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
            }
        )
    live = ds.patch_by_version[ds.meta["live_patch"]]
    baseline = ds.patch_by_version[ds.meta["balance_baseline"]]
    cited = sorted(
        {e["source"] for _, r in _records(ds) for e in r["evidence"]}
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
        "units": ds.unit_by_id,
        "enemies": enemies,
        "intents": [{"intent": i, "stale": stale("intent", i)} for i in ds.intents],
        "threats": [{"threat": t, "stale": stale("threat", t)} for t in ds.threats],
        "stale_count": sum(1 for kind, r in _records(ds) if stale(kind, r)),
        "counts": {
            "units": len(ds.units),
            "matchups": len(ds.matchups),
            "intents": len(ds.intents),
            "threats": len(ds.threats),
        },
    }


def _records(ds: Dataset):
    for kind, items in (
        ("unit", ds.units),
        ("matchup", ds.matchups),
        ("synergy", ds.synergies),
        ("intent", ds.intents),
        ("threat", ds.threats),
    ):
        for r in items:
            yield kind, r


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
    for page, template in PAGES.items():
        html = env.get_template(template).render(page=page, **ctx)
        path = out / page
        path.write_text(html, encoding="utf-8")
        written.append(path)
    data_path = out / "source-data.json"
    data_path.write_text(
        json.dumps(source_data(ds), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    written.append(data_path)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return written
