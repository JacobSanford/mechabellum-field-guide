---
version: 1
slug: "templates-print-base-html-j2"
primary_target: "templates/print/base.html.j2"
related_targets: ["templates/static/print.css","templates/print/matchups.html.j2","templates/print/threats.html.j2","templates/print/intents.html.j2","src/mfg/pdf.py"]
---

# Surface brief: printed cheat sheets (PDF)

Scope: dist/mechabellum-unit-counters.pdf, mechabellum-threat-counters.pdf, mechabellum-intents.pdf, printed by headless Chrome from site/print/*.html (templates/print/, templates/static/print.css). Mode: Operate (a reference sheet kept beside the keyboard, glanced at mid-match).

Audience and job: new players who printed the sheet once; between rounds they find the enemy, read the answer and its conditions. Must survive a black-and-white laser printer. Paper: US Letter; legal only if it saves pages.

User pins (quoted): "Design the PDFs FOR reading and legibility on paper and apply rules assumptions of white background paper, appropriate fonts for technical documentation (noto sans?)"; "different from the obviously screen-focused design"; density "Overview + detail"; use "Printed, by the desk".

## Direction contract

THESIS: A technical reference card. Page one is a 12×12 matchup chart you read across from the enemy; numbered cells point to numbered entries on the following pages. Refuses the printed web page.

OWN-WORLD: White paper, black ink, one grey for secondary text and hairlines. Noto Sans at 8.5pt body, bold caps headings with light tracking, tabular figures. Strength in greyscale, always with its word: STRONG solid black, MODERATE 45° hatch, WEAK solid outline, SITUATIONAL dashed outline. Hairline rules, no tints, no rounded corners.

STORY: The player finds the enemy row, sees which columns are filled and how heavily, reads the cell number, and turns to that entry for when it works and when it gets weaker. Header and footer on every page show the patch, the check date and the fan-guide credit.

FIRST VIEWPORT: Page one, Letter portrait: title block (UNIT COUNTERS, patch, date, one-line how-to); the chart with enemy units down the left, answering units rotated across the top, each filled cell carrying its entry number; legend for the four grade marks under it. Pages two onward: two columns of numbered entries grouped under enemy headings.

FORM: Pinned whole by the user; seed: none (pinned). "apply rules assumptions of white background paper, appropriate fonts for technical documentation (noto sans?)" and "Overview + detail".

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
