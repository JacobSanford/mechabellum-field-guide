# Methodology

## Three layers

The project keeps facts, interpretation and presentation apart.

1. **Facts**: units, techs and patches in `data/units`, `data/roster.yaml` and `data/patches`.
2. **Interpretation**: matchups, synergies, intents and threat classes, each with conditions,
   confidence and evidence.
3. **Presentation**: Jinja templates that turn the same records into three sheets. The web
   pages and PDFs share one HTML layout, so they always match.

## Why conditions matter

Counters in Mechabellum depend on targeting order, chaff, range, levels, techs and
positioning. A Melting Point beats a Fortress when the beam holds its lock, and loses when Fang
Production keeps pulling the beam away. A sheet that says only "Melting Point counters
Fortress" is wrong whenever the beam cannot hold its lock, so every claim lists when it works
and when it gets weaker.

## Staleness

Each record stores the patch it was checked against (`validated_through`, or `checked_patch`
for units). A record is stale when a patch released after that one changes any unit it
depends on:

- a matchup depends on its two units and the units whose techs it lists;
- an intent depends on its core units, partners and tech directions;
- a threat class depends on its candidates and examples;
- a synergy depends on its units.

Staleness is computed at build time from the patch files. Moving a record's checked patch
forward is the only step that clears it. The rule is deliberately broad: any change to a unit
flags every record that mentions it, because a small change to one tech can change a matchup
that never mentions that tech.

The tooling never changes a grade. A balance diff shows where to look; testing and sources
decide what is true.

## What is out of scope for now

- Game-file importers for statistics.
- Replay analysis. Replay files store player inputs. Combat results cannot be fully rebuilt
  from them, so replays show what players do and cannot prove why it works.
- An interactive army-builder. The dataset is designed so one can be added later.
