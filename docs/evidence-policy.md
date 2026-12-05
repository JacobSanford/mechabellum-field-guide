# Evidence policy

## Kinds of source

| Kind | Used for | Example |
| --- | --- | --- |
| Official | Patch versions, dates, numerical changes | Steam patch notes |
| Community wiki | Unit statistics, tech effects, documented counters | mechabellum.wiki.gg |
| Expert guide | Why a matchup works, conditions, tech choices | MechaMonarch unit guides |
| Observation (future) | What strong players actually build | Replay statistics |
| Player report | Leads to re-check; mechanics that no other source states | Reddit and Steam forum threads |

Mechanics come from official notes and the wiki. Interpretation comes from expert guides.
Observations show behaviour, and a pick rate alone never establishes that one unit counters
another. Developer statements in official patch notes count as official.

Player reports count as zero publishers: they never raise `confidence`, and a tech synergy
whose only evidence is player reports is `works: reported`. Tech tiers and buy order are
interpretation, so they need an expert guide or the wiki's own strategy text.

## Confidence

`confidence` grades the evidence and says nothing about the chance of winning a fight.

| Level | Meaning |
| --- | --- |
| `high` | Two or more independent publishers agree, checked against the live patch. |
| `medium` | One publisher, or sources that agree only in part. |
| `low` | Sources disagree, or the only evidence predates a relevant balance change. |
| `unvalidated` | Plausible, not yet checked against a source. |

The validator counts publishers. Two wiki pages are one publisher.

## Durability

- `durable`: follows from how units work, such as targeting rules, area damage against many
  bodies, or ramping beams against retargeting. Modest number changes rarely flip it.
- `patch-sensitive`: depends on tech costs, breakpoints or level parity. Recheck it after
  every balance patch that touches either unit.

## Required on every claim

- At least one condition (`favorable_when` or `weaker_when`), or `unconditional: true` with a
  mechanical reason in `why`.
- `confidence`, `validated_through` and dated `evidence`.
- Original wording.

## Known limits of the current sources

- MechaMonarch pages carry no date or patch label, so its advice may predate Update 2.1.
  Claims that rest on it alone stay at `medium`.
- Some wiki tech lists show older costs than their own update histories. The dataset leaves
  tech costs out for that reason and records cost changes in patch files.
