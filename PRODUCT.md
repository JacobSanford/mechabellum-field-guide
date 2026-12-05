# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

New Mechabellum players in their first weeks. The main situation is mid-match: during the
deploy phase between rounds, with the guide open on a phone or a second monitor beside the
game. They have seconds to find an answer before the round timer runs out. They often do not
know unit names yet; they know what they want to do or what is beating them.

## Product Purpose

Beginner cheat sheets for Mechabellum, generated from one sourced, patch-aware dataset. Three
sheets answer three questions:

- **I want to…**: start from a plan, such as swarming or killing giants.
- **I'm losing to…**: start from what is beating you, such as air or long-range missiles.
- **Unit counters**: look up one enemy unit and see what works against it, and when.

A Sources page lists every cited page. Success is a new player finding a usable answer for the
next round within the deploy-phase timer.

## Positioning

Confirmed by the user as what sets it apart:

- **Start from a problem.** Players enter through what they want to do or what is beating
  them; they do not need to know unit names first.
- **Printable sheets.** The same content prints as PDF cheat sheets, released alongside the
  site.

Each claim also records the conditions it depends on, its confidence, its evidence and the
patch it was checked against (docs/methodology.md, docs/evidence-policy.md). The user did not
select these as differentiators; they are product facts the sheets must keep showing.

## Operating Context

- Built locally: `just build` renders `site/` from `data/` with Jinja templates in
  `templates/`; `just pdf` prints the three sheets to `dist/*.pdf` with headless Chrome;
  `just publish` pushes `site/` to the gh-pages branch; `just release` attaches PDFs, an HTML
  zip and `source-data.json` to a GitHub release.
- Release tags follow `v<live patch>-r<revision>`; the header shows the live patch and data
  date from `data/meta.yaml`.
- When a patch lands, `just stale` lists records that depend on changed units, and the sheets
  show a "Needs review" warning on each until a person re-checks it.

## Capabilities and Constraints

- Current implementation: static HTML from Python + Jinja, one CSS file
  (`templates/static/style.css`), one small script (`templates/static/filter.js`) for the
  unit filter. The user did not make this stack binding.
- Current implementation: the web pages and the PDFs render from the same templates and CSS,
  with print rules in `@media print`. The user did not make this binding; the PDF gets its own
  design pass after the site redesign.
- Terminology from the data: relation (favorable, unfavorable, even, contextual, shown as
  "situational"), grade (strong, moderate, weak), confidence (high, medium, low,
  unvalidated), durability (durable, patch-sensitive), "checked <patch>", "Needs review".

## Brand Commitments

- Present it clearly as an unofficial fan project with no affiliation to Game River, and credit
  its sources prominently: the Mechabellum Wiki on wiki.gg and its contributors, MechaMonarch
  and Surrey, and Game River's Steam announcements. (Confirmed binding by the user.)
- Name: Mechabellum Field Guide.
- Voice (CONTRIBUTING.md): plain language for a player in their first weeks; say what a unit
  does and when; "always" or "hard counter" only when the mechanics guarantee it.

## Evidence on Hand

- Dataset in `data/`: 12 units with full records, matchups, intents, threat classes,
  synergies, five patch files, and cited sources (`data/sources.yaml`).
- No game artwork, icons or screenshots are in the repository; THIRD_PARTY.md tells
  contributors not to add any. No testimonials, usage figures or player counts exist; do not
  invent them.

## Product Principles

1. Answer within the deploy-phase timer: the next action a new player can take comes first,
   detail comes after.
2. Enter through the player's problem: plans and threats lead, unit names follow.
3. Never strip the conditions: an answer shows when it works and when it gets weaker.
4. Show how current an answer is: the checked patch and any review warning stay visible.
5. Credit the community sources the guide draws on.
