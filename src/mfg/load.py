"""Read the YAML dataset into one in-memory graph."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from pathlib import Path

import yaml


class LoadError(Exception):
    pass


def _plain(value):
    """Convert YAML-parsed dates to ISO strings so JSON Schema sees one type."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if isinstance(value, dt.date):
        return value.isoformat()
    return value


def read_yaml(path: Path):
    try:
        with path.open(encoding="utf-8") as fh:
            return _plain(yaml.safe_load(fh))
    except yaml.YAMLError as exc:
        raise LoadError(f"{path}: invalid YAML: {exc}") from exc


@dataclass
class Dataset:
    root: Path
    meta: dict
    sources: list[dict]
    roster: list[dict]
    patches: list[dict]
    units: list[dict]
    matchups: list[dict]
    synergies: list[dict]
    intents: list[dict]
    threats: list[dict]
    techsets: list[dict] = field(default_factory=list)
    tech_synergies: list[dict] = field(default_factory=list)
    # file each record came from, keyed by (kind, id), for error messages
    origin: dict[tuple[str, str], Path] = field(default_factory=dict)

    @property
    def source_by_id(self) -> dict[str, dict]:
        return {s["id"]: s for s in self.sources}

    @property
    def roster_by_id(self) -> dict[str, dict]:
        return {u["id"]: u for u in self.roster}

    @property
    def unit_by_id(self) -> dict[str, dict]:
        return {u["id"]: u for u in self.units}

    @property
    def patch_by_version(self) -> dict[str, dict]:
        return {p["version"]: p for p in self.patches}

    def unit_name(self, unit_id: str) -> str:
        entry = self.roster_by_id.get(unit_id)
        return entry["name"] if entry else unit_id

    @property
    def techset_by_unit(self) -> dict[str, dict]:
        return {t["unit"]: t for t in self.techsets}

    def tech(self, ref: str) -> dict | None:
        unit_id, tech_id = ref.split("/", 1)
        techset = self.techset_by_unit.get(unit_id)
        if not techset:
            return None
        return next((t for t in techset["techs"] if t["id"] == tech_id), None)

    def upgrade_path(self, unit_id: str, upgrades: dict | None = None) -> list[str]:
        """Tech refs to buy first on a unit: the context's own list, else the unit's order."""
        if upgrades and unit_id in upgrades:
            return list(upgrades[unit_id])
        techset = self.techset_by_unit.get(unit_id)
        if not techset:
            return []
        ordered = sorted((t for t in techset["techs"] if "order" in t), key=lambda t: t["order"])
        if not ordered:
            ordered = [t for t in techset["techs"] if t["tier"] == "core"]
        return [f"{unit_id}/{t['id']}" for t in ordered[:2]]


# file kind -> schema file; used by load() and validate()
SCHEMAS = {
    "meta": "meta.schema.json",
    "sources": "sources.schema.json",
    "roster": "roster.schema.json",
    "patch": "patch.schema.json",
    "unit": "unit.schema.json",
    "matchups": "matchup.schema.json",
    "synergies": "synergies.schema.json",
    "intents": "intents.schema.json",
    "threats": "threat-classes.schema.json",
    "techs": "techs.schema.json",
    "tech_synergies": "tech-synergies.schema.json",
}


def data_files(root: Path) -> list[tuple[str, Path]]:
    """Every data file with the schema kind that governs it."""
    files = [
        ("meta", root / "meta.yaml"),
        ("sources", root / "sources.yaml"),
        ("roster", root / "roster.yaml"),
        ("synergies", root / "synergies.yaml"),
        ("intents", root / "intents.yaml"),
        ("threats", root / "threat-classes.yaml"),
        ("tech_synergies", root / "tech-synergies.yaml"),
    ]
    files += [("patch", p) for p in sorted((root / "patches").glob("*.yaml"))]
    files += [("unit", p) for p in sorted((root / "units").glob("*.yaml"))]
    files += [("matchups", p) for p in sorted((root / "matchups").glob("*.yaml"))]
    files += [("techs", p) for p in sorted((root / "techs").glob("*.yaml"))]
    return files


def load(root: Path) -> Dataset:
    root = Path(root)
    raw: dict[str, list] = {k: [] for k in SCHEMAS}
    origin: dict[tuple[str, str], Path] = {}
    for kind, path in data_files(root):
        if not path.exists():
            raise LoadError(f"missing data file: {path}")
        doc = read_yaml(path)
        if doc is None:
            doc = []
        raw[kind].append((path, doc))

    def single(kind):
        return raw[kind][0][1]

    def merged(kind):
        out = []
        for path, doc in raw[kind]:
            items = doc if isinstance(doc, list) else [doc]
            for item in items:
                if isinstance(item, dict) and "id" in item:
                    origin[(kind, str(item["id"]))] = path
                if isinstance(item, dict) and "unit" in item and kind == "techs":
                    origin[(kind, str(item["unit"]))] = path
                if isinstance(item, dict) and "version" in item:
                    origin[(kind, str(item["version"]))] = path
                out.append(item)
        return out

    patches = merged("patch")
    patches.sort(key=lambda p: str(p.get("released", "")))
    return Dataset(
        root=root,
        meta=single("meta"),
        sources=single("sources") or [],
        roster=single("roster") or [],
        patches=patches,
        units=merged("unit"),
        matchups=merged("matchups"),
        synergies=single("synergies") or [],
        intents=single("intents") or [],
        threats=single("threats") or [],
        techsets=merged("techs"),
        tech_synergies=single("tech_synergies") or [],
        origin=origin,
    )
