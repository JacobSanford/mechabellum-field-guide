# Mechabellum Field Guide

Beginner cheat sheets for [Mechabellum](https://store.steampowered.com/app/669330/Mechabellum/),
generated from one sourced, patch-aware dataset. Each counter entry records the conditions it
depends on, how strong the evidence is, and the patch it was last checked against.

The build produces four sheets, as web pages and as printable PDFs:

- **I want to…**: start from a plan, such as swarming or killing giants.
- **I'm losing to…**: start from what is beating you, such as air or long-range missiles.
- **Unit counters**: look up one enemy unit and see what works against it, and when.
- **Upgrades**: which tech to buy first on each unit, which techs pay off only in certain
  fights, and which techs work together across units.

## Credit

This project uses work the Mechabellum community published first. Please visit and support
these sources:

- **[Mechabellum Wiki on wiki.gg](https://mechabellum.wiki.gg/)** and its contributors: unit
  statistics, technologies, update histories and counter notes. Wiki content is licensed
  CC BY-SA 4.0.
- **[MechaMonarch](https://mechamonarch.com/)** and **Surrey**, the high-MMR player who writes
  its unit guides and [counter list](https://mechamonarch.com/guide/mechabellum-counters/):
  matchup reasoning, conditions and tech advice.
- **[Game River's Steam announcements](https://steamcommunity.com/app/669330/announcements/)**:
  patch versions, dates and balance changes.
- [Mechabellum Counters](https://alex-3015.github.io/mechabellum-konter/) by Alex-3015 and
  [Mechabellum Companion](https://mechabellum-companion.netlify.app/) informed the design:
  the first separates targeting facts from community consensus, and the second records how
  each patch changes its data.

Each entry in the dataset links to the exact pages it draws on, and the generated
Sources page lists all of them. The strategy text in this repository is
original writing; see [THIRD_PARTY.md](THIRD_PARTY.md) for the reuse terms of each source.

## Quick start

Requirements: [uv](https://docs.astral.sh/uv/), [just](https://just.systems/), and Google
Chrome or Chromium for the PDFs.

```sh
just setup      # install dependencies
just check      # validate the data, lint, run tests
just build      # render site/
just pdf        # print dist/*.pdf
just serve      # browse site/ on http://localhost:8000
```

## How the data is organised

```text
data/
  meta.yaml             live patch, balance baseline, data date
  sources.yaml          every cited page, with publisher and reuse terms
  roster.yaml           all units and their supply cost
  patches/<ver>.yaml    one file per update, with the units and techs it changed
  units/<unit>.yaml     targeting, range, roles of the charted units
  techs/<unit>.yaml     every tech of a unit: effect, pictogram, tier, buy order, conditions
  matchups/<unit>.yaml  conditional counter claims, filed by the answering unit
  synergies.yaml        unit pairings
  tech-synergies.yaml   tech chains and combinations across units, rated Works and Worth it
  intents.yaml          "I want to…" plans
  threat-classes.yaml   "I'm losing to…" threat types
schema/                 JSON Schemas for every file above
src/mfg/                validator, staleness check, renderer, PDF printer, patch check
templates/              Jinja templates and CSS shared by the web pages and PDFs
```

A matchup claim looks like this:

```yaml
- id: melting-point-vs-fortress
  subject: melting-point          # the answering unit
  object: fortress                # the enemy unit
  relation: favorable             # favorable | unfavorable | even | contextual
  grade: strong                   # strong | moderate | weak
  durability: patch-sensitive     # durable | patch-sensitive
  why: A Fortress is one huge HP pool, which is exactly what a ramping beam is built to burn.
  favorable_when: [...]
  weaker_when: [...]
  techs: {subject: [melting-point/energy-absorption], object: [fortress/fang-production]}
  confidence: high                # quality of evidence: high | medium | low | unvalidated
  validated_through: "2.1.0.3"
  evidence:
    - {source: wikigg-melting-point, checked: 2026-12-05}
    - {source: mm-melting-point, checked: 2026-12-05}
```

`mfg validate` enforces the rules in [docs/evidence-policy.md](docs/evidence-policy.md): every
reference resolves, each unit pair has one claim, every claim states its conditions, and
`high` confidence needs two independent publishers.

## When a patch lands

```sh
just patch-check   # one request to the Steam news API; lists updates with no patch file
```

1. Write `data/patches/<version>.yaml` with every unit and tech the update changed.
2. Set `live_patch` (and `balance_baseline` for a balance update) in `data/meta.yaml`.
3. Run `just stale`. It lists every unit, claim, intent and threat that depends on a changed
   unit; the sheets show a review warning on each.
4. For each listed record, re-read the sources and then either move `validated_through`
   forward, lower `confidence`, or edit the claim.

The tooling detects that advice may be out of date. Only a reviewed edit marks it current.
[docs/methodology.md](docs/methodology.md) explains the reasoning.

## Publishing

Builds and releases run locally. GitHub Actions only validates pushes and pull requests.

```sh
just publish                 # push site/ to the gh-pages branch
just release v2.1.0.3-r1     # build, print, and attach PDFs, HTML zip and JSON to a release
```

Release tags follow `v<live patch>-r<revision>`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections with a source link are the most useful
contribution.

## Licences

- Code: [MIT](LICENSE).
- Dataset and strategy text in `data/`: [CC BY 4.0](LICENSE-DATA.md).
- Third-party sources keep their own terms: [THIRD_PARTY.md](THIRD_PARTY.md).

Mechabellum is a trademark of its owners. This is an unofficial fan project, not affiliated
with Game River, and it contains no game artwork.
