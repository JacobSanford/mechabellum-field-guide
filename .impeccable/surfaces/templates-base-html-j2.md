---
version: 1
slug: "templates-base-html-j2"
primary_target: "templates/base.html.j2"
related_targets: ["templates/static/style.css","templates/matchups.html.j2","templates/threats.html.j2","templates/intents.html.j2","templates/index.html.j2","templates/sources.html.j2"]
---

# Surface brief: Field Guide site (GitHub Pages)

Scope: the web pages rendered from templates/ (index, intents, threats, matchups, sources) and templates/static/style.css. Mode: Operate (mid-match lookup under the deploy timer). The printed PDFs share these templates; their own design pass comes next, and this pass keeps printing working.

Audience and job: new players, phone or second monitor equally, find what to build against an enemy unit, threat or plan within seconds. First look: the ranked answers, with works-when / weaker-when visible under each without expanding. Feels wrong: anything that could pass for Game River's official UI; anything slow to scan.

Constraints: unofficial and credited prominently; tests require class="answer" per claim, "checked <patch>" text, and id per unit.

## Direction contract

THESIS: Every answer sits in a coloured strength band, like a row on a fighting-game community tier list or matchup chart; refuses the wiki/docs card stack where every answer looks equal.

OWN-WORLD: Near-black shell (#14161a) over a warm light ground (#f2f0ea), white rows. Grade ramp sitewide: STRONG red-orange, MODERATE orange, WEAK solid yellow, SITUATIONAL the same yellow hatched at 45° (a relation, not a grade), as band cells. Grade hues mean grade only: focus, selection and confidence use ink; needs review uses a dashed blue tint outside the ramp. Barlow Condensed caps for headings, tabs, unit names and bands; Barlow for text; tabular figures for patch numbers. Square corners, hairline row dividers, no shadows. Dark scheme follows prefers-color-scheme with the same ramp.

STORY: The player opens a sheet, picks the enemy, threat or plan, reads the top band's unit and its conditions, and goes back to the game. They also see how current each answer is and that the guide is a fan project built on credited sources.

FIRST VIEWPORT: Desktop: black top bar with brand, the four sheets as tabs (active tab inverted), and the stamp "Unofficial fan guide · live patch · checked date". Below, a 220px sticky enemy picker (filter input + 12 units, selected one marked) left of the main column: enemy name in large condensed caps with facts line and summary, then column heads STRENGTH / BUILD / WORKS WHEN / WEAKER WHEN and answer rows as bands. Phone: tabs scroll horizontally, picker becomes a horizontal chip row, each row stacks under its band strip; the enemy and its top answer fill the first screen.

FORM: Matchup Chart, candidate 4 of 7 on the grounded list; seed:ab33b3ed4eef7ed2. Raises: fixed column armature on every sheet (Crouwel); one state vocabulary for checked / patch-sensitive / needs review (folio); chosen enemy owns the phone's first screen (feed); grade on one fixed ramp, never type size (atlas). Signature move: the strength band.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
