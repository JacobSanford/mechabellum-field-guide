"""Command line entry point: mfg <command>."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import REPO_ROOT
from .load import LoadError, load
from .validate import validate


def _load_valid(data: Path):
    errors = validate(data)
    if errors:
        for e in errors:
            print(f"error: {e}", file=sys.stderr)
        print(f"{len(errors)} validation error(s)", file=sys.stderr)
        sys.exit(1)
    return load(data)


def cmd_validate(args) -> int:
    ds = _load_valid(args.data)
    print(
        f"ok: {len(ds.units)} units, {len(ds.matchups)} matchups, {len(ds.intents)} intents, "
        f"{len(ds.threats)} threat classes, {len(ds.patches)} patches"
    )
    return 0


def cmd_build(args) -> int:
    from .render import render

    ds = _load_valid(args.data)
    written = render(ds, args.out)
    print(f"wrote {len(written)} files to {args.out}")
    return 0


def cmd_pdf(args) -> int:
    from .pdf import PdfError, print_pdfs

    try:
        for path in print_pdfs(args.site, args.dist):
            print(f"wrote {path}")
    except PdfError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_stale(args) -> int:
    from .staleness import record_id, stale_report

    ds = _load_valid(args.data)
    report = stale_report(ds)
    if not report:
        print("no records need patch review")
        return 0
    for kind, record, hits in report:
        checked = record.get("validated_through") or record.get("checked_patch")
        print(f"{kind} {record_id(record)} (validated through {checked})")
        for h in hits:
            tech = f" [{h.tech}]" if h.tech else ""
            print(f"    {h.patch}: {h.unit}{tech}: {h.summary}")
    print(f"{len(report)} record(s) need patch review")
    return 1 if args.strict else 0


def cmd_patch_check(args) -> int:
    from .patch_check import fetch_feed, missing_updates, parse_feed

    ds = _load_valid(args.data)
    try:
        updates = parse_feed(fetch_feed())
    except OSError as exc:
        print(f"error: Steam news feed unavailable: {exc}", file=sys.stderr)
        return 2
    missing = missing_updates(ds, updates)
    tests = [u for u in updates if u.test_server]
    if tests:
        newest = tests[0]
        print(f"newest test-server post: {newest.title} ({newest.date})")
    if not missing:
        print(f"data/patches is current with the Steam feed (live patch {ds.meta['live_patch']})")
        return 0
    print("update posts without a data/patches file:")
    for u in missing:
        print(f"  {u.version}  {u.date}  gid {u.gid}  {u.title}")
        print(f"      {u.url}")
    print("write a patch file for each, update meta.yaml, then run `just stale`")
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mfg", description="Mechabellum Field Guide tools")
    parser.add_argument("--data", type=Path, default=REPO_ROOT / "data", help="dataset directory")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="check schemas and cross-references").set_defaults(
        func=cmd_validate
    )
    p = sub.add_parser("build", help="validate and render the static site")
    p.add_argument("--out", type=Path, default=REPO_ROOT / "site")
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("pdf", help="print the three sheets to PDF")
    p.add_argument("--site", type=Path, default=REPO_ROOT / "site")
    p.add_argument("--dist", type=Path, default=REPO_ROOT / "dist")
    p.set_defaults(func=cmd_pdf)
    p = sub.add_parser("stale", help="list records touched by later patches")
    p.add_argument("--strict", action="store_true", help="exit 1 when anything is stale")
    p.set_defaults(func=cmd_stale)
    sub.add_parser(
        "patch-check", help="compare the Steam news feed with data/patches"
    ).set_defaults(func=cmd_patch_check)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except LoadError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
