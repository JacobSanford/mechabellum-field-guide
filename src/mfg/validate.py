"""Schema and integrity checks over the dataset."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

from . import REPO_ROOT
from .load import SCHEMAS, Dataset, LoadError, data_files, load, read_yaml

SCHEMA_DIR = REPO_ROOT / "schema"


def _registry() -> Registry:
    resources = []
    for path in SCHEMA_DIR.glob("*.schema.json"):
        contents = json.loads(path.read_text(encoding="utf-8"))
        resources.append((path.name, Resource.from_contents(contents)))
    return Registry().with_resources(resources)


def schema_errors(root: Path) -> list[str]:
    registry = _registry()
    errors = []
    for kind, path in data_files(root):
        if not path.exists():
            errors.append(f"{path}: missing")
            continue
        try:
            doc = read_yaml(path)
        except LoadError as exc:
            errors.append(str(exc))
            continue
        schema = registry.contents(SCHEMAS[kind])
        validator = Draft202012Validator(schema, registry=registry, format_checker=FormatChecker())
        for err in sorted(validator.iter_errors(doc), key=lambda e: list(e.absolute_path)):
            where = "/".join(str(p) for p in err.absolute_path) or "(root)"
            errors.append(f"{path.relative_to(root.parent)}: {where}: {err.message}")
    return errors


def _publishers(ds: Dataset, evidence: list[dict]) -> set[str]:
    """Publishers that count towards confidence; player reports count as none."""
    by_id = ds.source_by_id
    return {
        by_id[e["source"]]["publisher"]
        for e in evidence
        if e["source"] in by_id and by_id[e["source"]]["type"] != "player-report"
    }


def integrity_errors(ds: Dataset) -> list[str]:
    errors: list[str] = []
    err = errors.append
    roster = ds.roster_by_id
    units = ds.unit_by_id
    sources = ds.source_by_id
    patches = ds.patch_by_version

    def where(kind, key):
        path = ds.origin.get((kind, key))
        return f"{path.relative_to(ds.root.parent)}: {key}" if path else key

    def dupes(kind, ids):
        for key, n in Counter(ids).items():
            if n > 1:
                err(f"{kind}: duplicate id {key!r} ({n} times)")

    dupes("sources", [s["id"] for s in ds.sources])
    dupes("roster", [u["id"] for u in ds.roster])
    dupes("patches", [p["version"] for p in ds.patches])
    dupes("units", [u["id"] for u in ds.units])
    dupes("matchups", [m["id"] for m in ds.matchups])
    dupes("synergies", [s["id"] for s in ds.synergies])
    dupes("intents", [i["id"] for i in ds.intents])
    dupes("threat-classes", [t["id"] for t in ds.threats])
    dupes("techs", [t["unit"] for t in ds.techsets])
    dupes("tech-synergies", [t["id"] for t in ds.tech_synergies])
    techsets = ds.techset_by_unit

    for key in ("live_patch", "balance_baseline"):
        if ds.meta[key] not in patches:
            err(f"meta.yaml: {key} {ds.meta[key]!r} has no file in data/patches/")
    live = patches.get(ds.meta["live_patch"])

    def check_evidence(label, evidence):
        for e in evidence:
            if e["source"] not in sources:
                err(f"{label}: unknown source {e['source']!r}")

    def check_validated(label, version):
        patch = patches.get(version)
        if not patch:
            err(f"{label}: validated_through {version!r} has no file in data/patches/")
        elif live and patch["released"] > live["released"]:
            err(f"{label}: validated_through {version!r} is newer than the live patch")

    def check_confidence(label, record):
        if record["confidence"] == "high" and len(_publishers(ds, record["evidence"])) < 2:
            err(f"{label}: confidence high needs evidence from two or more publishers")

    def check_roster(label, ids):
        for uid in ids:
            if uid not in roster:
                err(f"{label}: unknown unit {uid!r}")

    def check_tech(label, ref, owner=None):
        unit_id = ref.split("/", 1)[0]
        if owner and unit_id != owner:
            err(f"{label}: tech {ref!r} belongs to {unit_id!r}, expected {owner!r}")
        if unit_id not in techsets:
            err(f"{label}: tech {ref!r} refers to a unit without a data/techs file")
        elif ds.tech(ref) is None:
            err(f"{label}: unknown tech {ref!r}")

    for p in ds.patches:
        label = where("patch", p["version"])
        if p["source"] not in sources:
            err(f"{label}: unknown source {p['source']!r}")
        for c in p["changes"]:
            if c["unit"] not in roster:
                err(f"{label}: change refers to unknown unit {c['unit']!r}")
            elif "tech" in c and c["unit"] in techsets:
                check_tech(label, f"{c['unit']}/{c['tech']}")

    for u in ds.units:
        label = where("unit", u["id"])
        path = ds.origin.get(("unit", u["id"]))
        if path and path.stem != u["id"]:
            err(f"{label}: file name must be {u['id']}.yaml")
        if u["id"] not in roster:
            err(f"{label}: unit missing from roster.yaml")
        if u["id"] not in techsets:
            err(f"{label}: charted unit has no data/techs/{u['id']}.yaml")
        check_evidence(label, u["evidence"])
        if u["checked_patch"] not in patches:
            err(f"{label}: checked_patch {u['checked_patch']!r} has no file in data/patches/")

    relations = {}
    for m in ds.matchups:
        label = where("matchups", m["id"])
        path = ds.origin.get(("matchups", m["id"]))
        if path and path.stem != m["subject"]:
            err(f"{label}: claim with subject {m['subject']!r} belongs in {m['subject']}.yaml")
        if m["subject"] == m["object"]:
            err(f"{label}: subject and object are the same unit")
        for side in ("subject", "object"):
            if m[side] not in units:
                err(f"{label}: {side} {m[side]!r} has no data/units file")
            for ref in m.get("techs", {}).get(side, []):
                check_tech(label, ref, owner=m[side])
        pair = (m["subject"], m["object"])
        if pair in relations:
            err(f"{label}: a second claim for {pair[0]} vs {pair[1]}")
        relations[pair] = m["relation"]
        if not m.get("unconditional") and not (m.get("favorable_when") or m.get("weaker_when")):
            err(f"{label}: needs favorable_when/weaker_when, or unconditional: true")
        check_evidence(label, m["evidence"])
        check_validated(label, m["validated_through"])
        check_confidence(label, m)

    for (a, b), rel in relations.items():
        if a < b and rel == "favorable" and relations.get((b, a)) == "favorable":
            err(f"matchups: {a} vs {b} and {b} vs {a} are both favorable")

    for s in ds.synergies:
        label = f"synergies.yaml: {s['id']}"
        check_roster(label, s["units"])
        for ref in s.get("techs", []):
            check_tech(label, ref)
        check_evidence(label, s["evidence"])
        check_validated(label, s["validated_through"])
        check_confidence(label, s)

    for i in ds.intents:
        label = f"intents.yaml: {i['id']}"
        check_roster(label, i["core"] + i.get("partners", []))
        for ref in i.get("tech_directions", []):
            check_tech(label, ref)
        check_evidence(label, i["evidence"])
        check_validated(label, i["validated_through"])
        check_confidence(label, i)

    def check_upgrades(label, record, allowed):
        for unit_id, refs in record.get("upgrades", {}).items():
            if unit_id not in allowed:
                err(f"{label}: upgrades for {unit_id!r}, which this record does not recommend")
            for ref in refs:
                check_tech(label, ref, owner=unit_id)

    for i in ds.intents:
        check_upgrades(f"intents.yaml: {i['id']}", i, set(i["core"]) | set(i.get("partners", [])))

    for t in ds.threats:
        label = f"threat-classes.yaml: {t['id']}"
        check_roster(label, t["candidates"] + t.get("examples", []))
        check_upgrades(label, t, set(t["candidates"]))
        check_evidence(label, t["evidence"])
        check_validated(label, t["validated_through"])
        check_confidence(label, t)

    from .icons import GLYPHS

    for ts in ds.techsets:
        label = where("techs", ts["unit"])
        path = ds.origin.get(("techs", ts["unit"]))
        if path and path.stem != ts["unit"]:
            err(f"{label}: file name must be {ts['unit']}.yaml")
        if ts["unit"] not in roster:
            err(f"{label}: unit missing from roster.yaml")
        dupes(f"{ts['unit']} techs", [t["id"] for t in ts["techs"]])
        dupes(f"{ts['unit']} tech order", [t["order"] for t in ts["techs"] if "order" in t])
        check_evidence(label, ts["evidence"])
        check_validated(label, ts["validated_through"])
        for t in ts["techs"]:
            tlabel = f"{label}/{t['id']}"
            if t["icon"]["glyph"] not in GLYPHS:
                err(f"{tlabel}: unknown icon glyph {t['icon']['glyph']!r}")
            if "summons" in t and t["summons"]["unit"] not in roster:
                err(f"{tlabel}: summons unknown unit {t['summons']['unit']!r}")
            evidence = t.get("evidence", ts["evidence"])
            check_evidence(tlabel, evidence)
            check_confidence(tlabel, {"confidence": t["confidence"], "evidence": evidence})

    synergy_ids = {t["id"] for t in ds.tech_synergies}
    for s in ds.synergies:
        for ref in s.get("tech_synergies", []):
            if ref not in synergy_ids:
                err(f"synergies.yaml: {s['id']}: unknown tech synergy {ref!r}")

    for ts in ds.tech_synergies:
        label = f"tech-synergies.yaml: {ts['id']}"
        refs = ts.get("steps", []) + ts.get("techs", []) + ts.get("carries", [])
        for ref in refs:
            check_tech(label, ref)
        check_roster(label, ts.get("partners", []))
        produced = None
        for ref in ts.get("steps", []):
            owner = ref.split("/", 1)[0]
            if produced and owner != produced:
                err(
                    f"{label}: step {ref!r} must be a tech of {produced!r}, the unit made before it"
                )
            tech = ds.tech(ref)
            if tech is not None and "summons" not in tech:
                err(f"{label}: step {ref!r} does not summon or produce a unit")
            produced = tech["summons"]["unit"] if tech and "summons" in tech else None
        for ref in ts.get("carries", []):
            if produced and ref.split("/", 1)[0] != produced:
                err(f"{label}: carried tech {ref!r} must belong to {produced!r}")
        if ts["works"] == "confirmed" and not _publishers(ds, ts["evidence"]):
            err(f"{label}: works confirmed needs a source other than player reports")
        check_evidence(label, ts["evidence"])
        check_validated(label, ts["validated_through"])
        check_confidence(label, ts)

    recommended = set()
    for t in ds.threats:
        recommended |= set(t["candidates"])
    for i in ds.intents:
        recommended |= set(i["core"]) | set(i.get("partners", []))
    for s in ds.synergies:
        recommended |= set(s["units"])
    for ts in ds.tech_synergies:
        refs = ts.get("steps", []) + ts.get("techs", [])
        recommended |= {r.split("/", 1)[0] for r in refs} | set(ts.get("partners", []))
    for unit_id in sorted(recommended - set(techsets)):
        if unit_id in roster:
            err(f"{unit_id}: recommended by the guide but has no data/techs/{unit_id}.yaml")

    return errors


def validate(root: Path) -> list[str]:
    """All errors for the dataset at root; an empty list means it is valid."""
    errors = schema_errors(root)
    if errors:
        return errors
    return integrity_errors(load(root))
