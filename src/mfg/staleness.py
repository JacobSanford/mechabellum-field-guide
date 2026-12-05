"""Derive review state from patch files.

A record is stale when a patch released after its validated_through patch changes
a unit the record depends on. Grades are never changed here: a person reviews the
record and moves validated_through forward, or edits it.
"""

from __future__ import annotations

from dataclasses import dataclass

from .load import Dataset


@dataclass(frozen=True)
class StaleHit:
    patch: str
    unit: str
    tech: str | None
    summary: str


def dependencies(kind: str, record: dict) -> set[str]:
    if kind == "unit":
        return {record["id"]}
    if kind == "matchup":
        deps = {record["subject"], record["object"]}
        for refs in record.get("techs", {}).values():
            deps.update(r.split("/", 1)[0] for r in refs)
        return deps
    if kind == "synergy":
        return set(record["units"]) | {r.split("/", 1)[0] for r in record.get("techs", [])}
    if kind == "intent":
        deps = set(record["core"]) | set(record.get("partners", []))
        return deps | {r.split("/", 1)[0] for r in record.get("tech_directions", [])}
    if kind == "threat":
        return set(record["candidates"]) | set(record.get("examples", []))
    if kind == "techs":
        return {record["unit"]}
    if kind == "tech-synergy":
        refs = record.get("steps", []) + record.get("techs", []) + record.get("carries", [])
        return {r.split("/", 1)[0] for r in refs} | set(record.get("partners", []))
    raise ValueError(kind)


def validated_version(kind: str, record: dict) -> str:
    return record["checked_patch"] if kind == "unit" else record["validated_through"]


def stale_hits(ds: Dataset, kind: str, record: dict) -> list[StaleHit]:
    base = ds.patch_by_version.get(validated_version(kind, record))
    if base is None:
        return []
    deps = dependencies(kind, record)
    hits = []
    for patch in ds.patches:
        if patch["released"] <= base["released"]:
            continue
        for change in patch["changes"]:
            if change["unit"] in deps:
                hits.append(
                    StaleHit(
                        patch["version"], change["unit"], change.get("tech"), change["summary"]
                    )
                )
    return hits


def all_records(ds: Dataset):
    for u in ds.units:
        yield "unit", u
    for m in ds.matchups:
        yield "matchup", m
    for s in ds.synergies:
        yield "synergy", s
    for i in ds.intents:
        yield "intent", i
    for t in ds.threats:
        yield "threat", t
    for t in ds.techsets:
        yield "techs", t
    for t in ds.tech_synergies:
        yield "tech-synergy", t


def record_id(record: dict) -> str:
    """The id a record is reported by; tech files are keyed by their unit."""
    return record.get("id") or record["unit"]


def stale_report(ds: Dataset) -> list[tuple[str, dict, list[StaleHit]]]:
    out = []
    for kind, record in all_records(ds):
        hits = stale_hits(ds, kind, record)
        if hits:
            out.append((kind, record, hits))
    return out
