---
name: Mechabellum Field Guide
description: Beginner cheat sheets for Mechabellum, read as a matchup chart of graded strength bands.
colors:
  shell: "#14161a"
  shell-ink: "#f2f0ea"
  shell-muted: "#a9a59b"
  shell-hover: "#2c3038"
  ground: "#f2f0ea"
  row: "#ffffff"
  ink: "#14161a"
  ink-2: "#3a3c41"
  muted: "#5f5d57"
  rule: "#dedad0"
  rule-strong: "#14161a"
  link: "#14161a"
  strong: "#d93a24"
  strong-ink: "#ffffff"
  moderate: "#f08a24"
  weak: "#e8c22e"
  situational-hatch: "#f4dc7a"
  good: "#23683a"
  review: "#3a5f9e"
  review-bg: "#e3ebfa"
  paper: "#ffffff"
  print-ink: "#000000"
  print-grey: "#4d4d4d"
typography:
  display:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(2.5rem, 5vw, 3.6rem)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "0.01em"
  headline:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "0.02em"
  title:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.75rem"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "0.02em"
  band:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "0.06em"
  tab:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.05em"
  body:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: "\"tnum\" 1"
  body-sm:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "0.9rem"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "0.8rem"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.12em"
  badge:
    fontFamily: "Barlow, system-ui, sans-serif"
    fontSize: "0.76rem"
    fontWeight: 600
    lineHeight: 1.5
  print-title:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "20pt"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.01em"
  print-heading:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "11pt"
    fontWeight: 800
    lineHeight: 1.3
    letterSpacing: "0.03em"
  print-entry:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "10.5pt"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.02em"
  print-body:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "8.5pt"
    fontWeight: 400
    lineHeight: 1.3
    fontFeature: "\"tnum\" 1"
  print-small:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "7.5pt"
    fontWeight: 400
    lineHeight: 1.3
  print-label:
    fontFamily: "Noto Sans, sans-serif"
    fontSize: "7pt"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.08em"
rounded:
  none: "0"
spacing:
  row-gap: "0.4rem"
  cell-y: "0.85rem"
  cell-x: "1rem"
  head-gap: "1.25rem"
  gutter: "clamp(1rem, 3vw, 2.5rem)"
  section: "2.5rem"
components:
  band-strong:
    backgroundColor: "{colors.strong}"
    textColor: "{colors.strong-ink}"
    typography: "{typography.band}"
    rounded: "{rounded.none}"
    padding: "0.75rem 0.5rem"
    width: "9.5rem"
  band-moderate:
    backgroundColor: "{colors.moderate}"
    textColor: "{colors.ink}"
    typography: "{typography.band}"
    rounded: "{rounded.none}"
    padding: "0.75rem 0.5rem"
    width: "9.5rem"
  band-weak:
    backgroundColor: "{colors.weak}"
    textColor: "{colors.ink}"
    typography: "{typography.band}"
    rounded: "{rounded.none}"
    padding: "0.75rem 0.5rem"
    width: "9.5rem"
  band-situational:
    backgroundColor: "{colors.weak}"
    textColor: "{colors.ink}"
    typography: "{typography.band}"
    rounded: "{rounded.none}"
    padding: "0.75rem 0.5rem"
    width: "9.5rem"
  band-plan:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
    rounded: "{rounded.none}"
    padding: "0.9rem 0.75rem"
    width: "15rem"
  answer-cell:
    backgroundColor: "{colors.row}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "0.85rem 1rem"
  tab:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-muted}"
    typography: "{typography.tab}"
    rounded: "{rounded.none}"
    padding: "0 1.1rem"
    height: "4rem"
  tab-hover:
    textColor: "{colors.shell-ink}"
  tab-active:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.ink}"
  filter-input:
    backgroundColor: "{colors.row}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0.65rem"
  picker-item:
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.32rem 0.7rem"
  picker-item-hover:
    backgroundColor: "{colors.row}"
  picker-item-active:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
  badge:
    textColor: "{colors.ink-2}"
    typography: "{typography.badge}"
    rounded: "{rounded.none}"
    padding: "0 0.45rem"
  badge-high-confidence:
    textColor: "{colors.good}"
  badge-review:
    backgroundColor: "{colors.review-bg}"
    textColor: "{colors.ink}"
  review-note:
    backgroundColor: "{colors.review-bg}"
    textColor: "{colors.ink}"
    typography: "{typography.body-sm}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0.75rem"
  tech-chip:
    textColor: "{colors.ink}"
    typography: "{typography.badge}"
    rounded: "{rounded.none}"
    padding: "0 0.4rem"
  jump-chip:
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.2rem 0.6rem"
  door-band:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
    rounded: "{rounded.none}"
    padding: "1.1rem 1.25rem"
    width: "17rem"
  door-band-hover:
    backgroundColor: "{colors.shell-hover}"
  jump-chip-hover:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
  table-head:
    backgroundColor: "{colors.shell}"
    textColor: "{colors.shell-ink}"
    typography: "{typography.label}"
    padding: "0.55rem 0.8rem"
  print-mark-strong:
    backgroundColor: "{colors.print-ink}"
    rounded: "{rounded.none}"
    size: "9pt"
  print-mark-weak:
    backgroundColor: "{colors.paper}"
    rounded: "{rounded.none}"
    size: "9pt"
  print-entry-number:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.print-ink}"
    rounded: "{rounded.none}"
    padding: "0 7pt"
    height: "13pt"
  print-field-label:
    textColor: "{colors.print-ink}"
    typography: "{typography.print-label}"
    width: "0.86in"
---

# Design System: Mechabellum Field Guide

## Overview

**Creative North Star: "The Matchup Chart"**

The guide reads like a row on a fighting-game community tier list: every answer sits beside a solid block of colour that states its strength before a word is read. A near-black shell frames a warm paper ground, and white answer rows stack on that ground with a narrow gap between them. The player scans the left edge of the chart for the hottest band, reads the unit in condensed capitals, then reads its conditions in the columns to the right.

The system is dense and flat. Square corners, hairline dividers, heavy black rules under headings, and one fixed column armature carry every sheet: strength, build, works when, weaker when. Colour carries meaning on one channel only, the grade ramp; everything else is ink, paper, and a dashed blue tint for review state. Type does the rest: Barlow Condensed in capitals for anything a player scans (sheet tabs, unit names, bands, column heads), Barlow for anything a player reads.

The dark scheme follows `prefers-color-scheme`, darkens shell, ground and rows, and keeps the grade ramp at the same hues. The printed sheets have their own system on white paper, set out in the Print section.

**Key Characteristics:**
- One fixed column grid on every sheet, led by a band column (9.5rem, widened to 15rem on the plan and threat sheets).
- One grade ramp sitewide: strong red-orange, moderate orange, weak yellow, situational yellow hatched at 45 degrees.
- Ink and paper for every state outside grade; review state in dashed blue.
- Condensed capitals for scan targets; regular-width text for reading.
- Square corners, no shadows, depth from tone and rules.
- Tabular figures everywhere, so patch numbers and counts align.

## Colors

A warm paper-and-ink neutral set with one hot ramp reserved for strength, plus a green and a blue for evidence state. Links are ink.

### Primary
- **Strong Red-Orange** (strong): the STRONG band fill, with white band text. Also the hottest step of the legend ramp on the home page.
- **Moderate Orange** (moderate): the MODERATE band fill, with ink text.
- **Weak Yellow** (weak): the WEAK band fill, with ink text, and the base stripe of the situational hatch.
- **Hatch Straw** (situational-hatch): the light stripe of the SITUATIONAL band, laid at -45 degrees in 0.5rem stripes over Weak Yellow.

### Tertiary
- **Checked Green** (good): text and border of the "high confidence" badge.
- **Review Blue** (review) on **Review Tint** (review-bg): every "needs review" surface, always with a 1.5px dashed border: the stale note under a row, the review badge, and the count in the header stamp.

### Neutral
- **Shell Black** (shell): header, footer, plan and threat bands, home-page door bands, table heads, the selected picker item, and text selection.
- **Shell Hover** (shell-hover): the lifted grey a home-page door band takes on hover.
- **Shell Paper** (shell-ink) and **Shell Grey** (shell-muted): text on the shell; grey for inactive tabs, the stamp, and footer prose; paper for hover and emphasis.
- **Warm Paper** (ground): page background, and the fill of the active tab so it joins the page below.
- **Row White** (row): answer rows, door rows, the filter input, tables, notes.
- **Ink** (ink), **Ink Two** (ink-2), **Muted** (muted): headings and primary text; secondary text such as row explanations and conditions; column heads, labels, captions and placeholders.
- **Hairline** (rule): 1px dividers between cells and above row footers, and the border of neutral badges.
- **Heavy Rule** (rule-strong): the 3px rule under page and enemy headings, the 2px filter-input border, and chip outlines.
- **Link** (link): ink in both schemes, underlined at 1px with a 0.18em offset; the underline thickens to 2px on hover. Evidence links start Muted and turn Ink on hover.

### Named Rules
**The One Ramp Rule.** Red-orange, orange and yellow appear only as grade. Links, focus rings, the text caret, form accents, selection, confidence and hover use ink or shell. A new surface that needs emphasis takes ink weight or a shell block.

**The Hatch Is a Relation Rule.** Situational is drawn as the weak yellow hatched with straw. It is a relation between units, and its pattern keeps it legible as a separate category in greyscale print.

**The Dashed Blue Rule.** Review state is always a blue tint with a dashed blue border. Dashes belong to review and to the patch-sensitive badge.

**The Border Style Rule.** Confidence and currency read from border style alone: solid green for high confidence, 3px double ink for medium, dotted ink for low or unvalidated, solid ink for the checked patch, dashed for patch-sensitive, dashed blue on a blue tint for needs review.

## Typography

**Display Font:** Barlow Condensed (with Arial Narrow, sans-serif)
**Body Font:** Barlow (with system-ui, sans-serif)

**Character:** A condensed grotesque in heavy capitals gives the chart its broadcast-scoreboard voice and fits long unit names into narrow columns; its regular-width sibling keeps conditions readable at small sizes. Both are self-hosted as WOFF2, Latin subset.

### Hierarchy
- **Display** (700, clamp(2.5rem, 5vw, 3.6rem), 1.05, capitals): the chosen enemy's name on Unit counters. 2.4rem on phones. The heading opens with the lead-in "Enemy", an inline span inside the same heading at 0.4em, 600 weight, 0.14em tracking, in Muted, raised 0.55em.
- **Headline** (700, 2.25rem, 1.05, capitals): the page heading in each sheet's head. 1.8rem on phones.
- **Title** (700, 1.75rem, 1.05, capitals): the answer unit in the build column, a link in ink that underlines at 2px on hover; plan and threat titles in their bands at 1.4rem; unit lists in threat rows at 1.35rem.
- **Band** (800, 1.5rem, 0.06em, capitals): STRONG / MODERATE / WEAK / SITUATIONAL inside the band. 1.2rem on phones.
- **Tab** (600, 1.15rem, 0.05em, capitals): sheet tabs, the brand at 700 1.4rem, jump chips at 1.05rem.
- **Body** (400, 1rem, 1.5): prose. Intro and summary measures run 62 to 75ch. Conditions lists at 0.95rem; row explanations and notes at 0.9 to 0.92rem.
- **Label** (600, 0.8rem, 0.12em, capitals, Muted): column heads, cell labels on phones, the picker heading, related-unit headings, table heads.
- **Badge** (Barlow 600, 0.76rem, 1.5): confidence, patch and review badges; tech chips at 0.78rem.

### Named Rules
**The Scan in Capitals Rule.** Anything a player hunts for at a glance (sheet, unit, grade, column) is Barlow Condensed in capitals. Sentences stay in Barlow sentence case.

**The Grade Is Colour Rule.** Strength is carried by the band ramp. Every answer unit uses the same title size whatever its grade.

**The Tabular Figures Rule.** `font-variant-numeric: tabular-nums` is set on the root so patch numbers, dates and counts align.

## Layout

The armature is a four-column grid shared by column heads, answer rows and chart rows: band (9.5rem), build (15rem), works-when (1fr), weaker-when (1fr). The plan and threat sheets widen the band to 15rem and the build to 17rem. The band spans every grid row of its answer, so the colour block runs the full height of the row, including its footer. Row footers (badges, evidence links, review notes) and threat notes span from the build column to the right edge.

Rows stack with a 0.4rem gap of Warm Paper between them. Cells pad 0.85rem by 1rem and divide with 1px hairlines. The page gutter is clamp(1rem, 3vw, 2.5rem); main content caps at 92rem. Page heads end in a 3px heavy rule with 1.25rem below.

Unit counters add a 13.5rem sticky picker column to the left of the chart, with a 2.25rem gap. The home page uses doors: a 17rem shell band beside a white description cell, then a legend in auto-fit columns of at least 14rem: Strength, Confidence, Patch and Upgrades (tiers and the Works and Worth it verdicts).

**Breakpoints.** At 70rem and below the header wraps: brand and stamp on their own lines, tabs below on a row that wraps. At 30rem and below the four tabs form a 2x2 grid of centred cells. At 56rem and below the grid collapses to one column: column heads hide, each band becomes a strip above its cells, cells divide with top hairlines and show their labels, the picker becomes a sticky horizontal chip row on paper, and on Unit counters the page head moves to screen-reader-only so the chosen enemy and its first answer fill the first screen.

**Browser print.** The `@media print` block in the site stylesheet is a fallback for a reader who prints a web page from the browser: white ground, black ink, grade ramp kept, tabs and picker hidden, every enemy shown, rows kept whole. The PDFs print from their own templates and stylesheet; the Print section holds their rules.

## Elevation & Depth

The system is flat. No element casts a shadow. Depth comes from three tones (shell black, warm paper, row white), from the 0.4rem paper gap between rows, and from rule weight: 1px hairlines inside a row, 3px heavy rules under headings. The active tab takes the ground colour and reads as cut out of the shell into the page.

### Named Rules
**The Flat Chart Rule.** Surfaces separate by tone and rule weight. Hover changes colour or underline weight; nothing lifts.

## Shapes

Every corner is square (0), including inputs, chips, badges, tabs and bands. Borders are the only outline device and their weight encodes role: 1px hairline for dividers, 1.5px for badges and chips, 2px for the filter input and the skip link, 3px for heading rules. Border style encodes state, as set out in the Border Style Rule: solid, double, dotted and dashed. The one drawn glyph is the disclosure chevron on the techs toggle, built from two 2.5px borders on a rotated square.

## Components

### Strength Band (signature)
The colour block at the left of every answer row.
- **Shape:** square, full row height, 9.5rem wide; text centred.
- **Fills:** the grade ramp; situational uses the straw hatch. White text on strong, ink on the rest.
- **Variant:** on plan and threat sheets the band is Shell Black, left-aligned, carries the plan or threat title at 1.4rem with a 0.82rem Barlow description beneath in Shell Grey.
- **Motion:** when an enemy is chosen, its bands wipe in left to right with `clip-path` over 0.38s on cubic-bezier(.16, 1, .3, 1), staggered 0.04s per row up to 0.12s. Only under `prefers-reduced-motion: no-preference`. This is the one authored motion moment.
- **Phone:** becomes a strip above the row, left-aligned, 1.2rem.

### Answer Row
- **Background:** Row White; four cells with hairline dividers; a footer strip of badges and evidence links in Muted at 0.8rem.
- **Build cell:** unit name in Title type with a 1px resting underline, linking to that unit's Upgrades entry because the unit is the reader's answer (threat and plan answer lists behave the same). A unit shown as an enemy, as in "strong against", links to its counters entry with the title "What beats …"; a one-line why in Ink Two; tech chips below.

### Enemy Heading
The chosen enemy's name in Display type, opened by the inline lead-in "Enemy" in small tracked Muted capitals inside the same heading element, followed on the same baseline row by a facts line in 0.92rem Ink Two with values in Ink at 600. A 3px heavy rule closes it. This treatment belongs to the enemy heading on Unit counters.

### Navigation
- **Header:** Shell Black bar, 4rem tall; brand in condensed capitals; sheet tabs in Shell Grey, Shell Paper on hover with a 0.15s ease-out colour transition. The active tab fills with Warm Paper and Ink.
- **Stamp:** right-aligned 0.82rem Shell Grey line with live patch and checked date in Shell Paper bold, plus the review count in the dashed blue style when any record needs review.
- **Narrow screens:** at 70rem and below the tabs wrap onto their own row; at 30rem and below they form a 2x2 grid.

### Inputs / Fields
- **Filter input:** Row White, 2px Heavy Rule border, square, Barlow at body size, Muted placeholder.
- **Focus:** a 3px Ink outline at 2px offset sitewide; on the shell and inside bands the outline turns Shell Paper and insets 5px.

### Picker
- **Desktop:** a sticky list of unit names at 600 weight; hover fills Row White; the selected unit inverts to Shell Black with Shell Paper text.
- **Phone:** a horizontal chip row with 1.5px Heavy Rule outlines.
- **Search:** "/" focuses the box anywhere on the page; Enter opens the first match. With no match, the list says the unit has no counter entry and links to "I'm losing to…". A link to a unit without an entry shows the first enemy under a status line that says so.

### Badges and Chips
- **Badge:** Barlow 600 at 0.76rem, 1.5px border, square. High confidence is solid green; medium is a 3px double Ink Two border; low and unvalidated are dotted; patch-sensitive is dashed; checked-patch is solid Ink Two; needs review is dashed blue on the blue tint.
- **Tech chip:** 1.5px Ink outline, 0.78rem, used for tech requirements under an answer. It is a link to the unit's Upgrades entry and carries the tech's effect as its title.
- **Jump chip:** condensed capitals at 1.05rem with a 1.5px Heavy Rule outline; inverts to Shell Black on hover.

### Review Note
A Review Tint panel with a 1.5px dashed Review Blue border, 0.88rem text, bold lead "Needs review:" and a list of the patch changes behind it. It sits in the row footer, under an enemy's summary, or under a threat.

### Door (home page)
Four doors, one per sheet: I want to…, I'm losing to…, Unit counters and Upgrades. Each is a 17rem Shell Black band holding the sheet title at 1.9rem as a link, beside a white cell with a description and jump chips. On hover the band shifts to Shell Hover and underlines at 2px.

### Tech Pictogram
Original line drawings, one per tech effect, from `src/mfg/icons.py`, each drawn from what the tech does.
- **Grid:** 24 units, a shared cut-corner frame, 1.8 stroke with round caps and joins in `currentColor`; solid parts fill with `currentColor`.
- **Badges:** chevrons for an elite tech and a gear for a production tech, bottom-left; the glyph shrinks to 19 units when a badge is present.
- **Size:** 1.25rem beside a tech name, 1.4rem in a buy list. The name always sits beside it, and the icon is `aria-hidden`.
- **Delivery:** one hidden SVG sprite inlined at the top of every page; each icon is a `<use>` of its frame, glyph and badge.

### Upgrade Line
Under every recommended unit on plans, threats and unit counters: a plain "Tech first" label in 0.74rem tracked Muted capitals, then one to three tech names (pictogram plus the name at 600, unboxed). Each tech name links to the unit's Upgrades entry and carries its effect as a tooltip; on the Upgrades page itself the names are plain text joined by inline SVG arrows in a second grid column, so wrapped techs align under the first. Each arrow stays on the line of the tech it leads to. With no standard first tech it reads "No standard first tech; pick by the fight" in Muted. On unit counters, a tech the matchup depends on replaces the line and keeps the boxed Tech chip, under its own "Techs in play" label (the chips can be the enemy's techs).

### Tech Chain
A 1.5px Heavy Rule box holding unit nodes in Title type capitals, joined by arrows that carry the producing tech's pictogram, name and a Muted note on the rank of the units it makes. A combination uses the same box with its techs and owners.

### Works / Worth Badges
Two badges on every tech synergy, in the Badge style. Works: confirmed is solid green, reported is a solid Ink Two outline, unverified is a Rule outline in Muted. Works badges stay solid: dashes and dots keep their review and confidence meanings, and the badge words carry the verdict. Worth it: strong is solid Ink, situational is an Ink outline, the rest are a Rule outline in Muted. Grade hues stay reserved for grades.

### Upgrades Page
A Row White tax panel with a 1.5px Heavy Rule border explains the 200-supply tech tax; a search box ("/" to focus, Enter jumps to the first match) filters the jump chips and unit sections; jump chips list every unit; a key under the tax text explains 1st · Core, Strong, Only when and Beginner trap; unit sections flow in 24rem CSS columns, top to bottom, so a short unit leaves no gap. Each section has an ordered buy list (tier in 0.82rem tracked capitals, name with pictogram, effect in Ink Two, Take it / Skip it lines), a "Strong picks, in no set order" list for strong techs without a sourced order, an "Only when the fight calls for it" list, a Beginner trap list and the other techs in a disclosure.

### Table (sources)
Full-width on Row White, 0.9rem, hairline row tops, Shell Black head row in Label type.

## Do's and Don'ts

### Do:
- **Do** put every graded answer in a band from the ramp, and use the hatch for situational.
- **Do** keep the four-column armature on any new sheet: band, build, two condition columns.
- **Do** mark review state with the Review Tint and a 1.5px dashed Review Blue border.
- **Do** set unit names, tabs, bands and column heads in Barlow Condensed capitals, and sentences in Barlow.
- **Do** keep corners square and separate surfaces with tone, the 0.4rem row gap and rule weight.
- **Do** keep the band wipe as the single authored motion, behind `prefers-reduced-motion: no-preference`.

### Don't:
- **Don't** use red-orange, orange or yellow for focus, selection, confidence, hover or decoration.
- **Don't** encode grade with type size, weight or position; the band colour carries it.
- **Don't** add shadows, rounded corners or gradients beyond the situational hatch.
- **Don't** use game artwork, icons or screenshots; the repository carries none and THIRD_PARTY.md forbids adding them.
- **Don't** hide an answer's conditions behind a toggle; works-when and weaker-when stay visible in the row.

## Print

The three PDFs (unit counters, threat counters, plans) are a technical reference card for the desk beside the keyboard. They print from `templates/print/` and `templates/static/print.css` through headless Chrome (`src/mfg/pdf.py`), and share no styles with the screen chart. Page one of the unit counters is the overview: a matchup chart with enemies down the left and answering units rotated across the top. The pages after it are the detail: numbered entries in two columns, grouped under enemy headings. The threats and plans sheets open with an overview ledger table and follow it with their entries.

### Paper and page
- **Size:** US Letter for the threats and plans sheets. Legal for the unit counters, because at 8.5pt body it fits in 4 pages, where Letter takes 5. Chart rows grow to 0.62in on Legal to use the extra height.
- **Margins:** 0.55in top and bottom, 0.5in left and right.
- **Running head:** the top margin boxes carry the sheet title on the left (7pt 600 capitals, tracked 0.06em, Print Grey) and the live patch and check date on the right (7pt Print Grey).
- **Foot:** the bottom margin boxes carry the credit line on the left (7pt Print Grey) and "Page X of Y" on the right (7pt 600, Print Ink).
- **Title block:** the sheet title in Print Title capitals, a one-line how-to beneath, and a stamp of boxed facts (live patch, balance baseline, data checked) on the right; a 2pt ink rule closes it. A "Need review" count, when present, inverts to white on ink.

### Ink
White paper (paper), black ink (print-ink), and one grey (print-grey) for secondary text and hairlines. Nothing else: no tints, no grade colours, no fills beyond solid black and the hatch.

**The One Grey Rule.** A printed element is ink, grey or paper. Secondary text (facts lines, summaries, status lines, the colophon, the running head) and every hairline take Print Grey; anything a reader acts on takes Print Ink.

### Type
Noto Sans, self-hosted as static WOFF2 files at 400, 600, 700 and 800 plus 400 italic, Latin subset. Tabular figures on the root.
- **Print Title** (800, 20pt, capitals): the sheet title in the title block.
- **Print Heading** (800, 11pt, capitals, 0.03em): enemy headings; plan and threat titles at 10.5pt.
- **Print Entry** (700, 10.5pt, capitals, 0.02em): the answering unit in an entry head; answer units in the threats ledger at 10pt.
- **Print Body** (400, 8.5pt, 1.3): entry prose and condition lists.
- **Print Small** (400, 7.5pt): enemy summaries, review notes, the chart key, "often paired with" lines.
- **Print Label** (700, 7pt, 0.08em, capitals, Print Ink): field labels (WORKS WHEN, WEAKER WHEN, AVOID, TECHS; tracked 0.06em), the grade word, ledger column heads, stamp labels.

**The 7pt Floor Rule.** No printed text is set under 7pt.

**The Black Labels Rule.** Field labels are Print Ink, uppercase and tracked, in a fixed 0.86in label column. Grey belongs to secondary prose; a label tells the reader where to look, so it stays black.

### Grade marks
Grade survives a greyscale printer through the mark's fill and border, mapped from the web grade meanings:
- **Strong:** solid black.
- **Moderate:** a 135° hatch of 0.9pt black lines on a 2.8pt repeat.
- **Weak:** a 1.5pt solid outline on paper.
- **Situational** (also used for "even" relations): a dashed outline.

Marks are 9pt squares beside entry heads and in the legend; in the chart the mark fills the cell to a 3pt inset.

**The Word Beside the Mark Rule.** Every grade mark is printed with its grade word beside it: in the entry head, in the legend, and in the chart's screen-reader text. A mark alone is never the only carrier of grade.

**The Same-Unit Slash Rule.** A chart cell where a unit meets itself carries a short diagonal hairline across its middle 40%, and stays otherwise blank. A blank cell with no slash means no curated answer yet.

### Chart and entries
- **Chart:** fixed table layout, 0.5pt grey hairlines, 1.25pt ink rules under the column heads and beside the row heads, and a 0.75pt ink rule after every fourth row. Column heads are rotated 8pt 700 capitals. The corner cell carries the axis labels "Build" and "Enemy" in Print Label grey.
- **Cross-reference by number:** each filled chart cell prints the entry number (8.5pt 700, on a paper chip; white on solid black for strong). The same number opens its entry in a 1pt ink box (8pt 700), so the reader finds the detail by number. In the PDF each cell number is also a link to its entry.
- **Entry:** number box, grade mark, grade word, answering unit; then the why line, the label column of conditions, any review note, and a 7pt grey status line (confidence, check patch, patch-sensitive in italic, sources). Entries are separated by 0.5pt grey hairlines and never break across a column or page.
- **Enemy heading:** a 1.5pt ink rule above, the name in Print Heading, a 7pt grey facts line, and the summary. The heading is kept together with its first entry.
- **Columns:** two columns with a 0.28in gap and a 0.5pt grey column rule.
- **Ledger:** the threats and plans overview tables; 1pt ink rules between rows, Print Label column heads over a 1.25pt ink rule, rows never split.
- **Review note:** a 1pt dashed ink border around 7.5pt text with a bold "Needs review:" lead.
- **Colophon:** sources, the confidence key and the licence, in 7pt grey under a 1.25pt ink rule. It is placed where it fills space: under the chart and its key on the unit counters page one (three columns), and at the end of the column flow on the plans sheet (one column).

### Upgrades sheet
- **Unit entries:** two columns; each unit has a 0.7in label column of Buy first (up to three techs joined by arrows), Strong (strong techs with no sourced order), Only when (each situational tech with its first condition, in ink) and Trap. A long unit may continue into the next column; its heading stays with its first row and no tech line splits.
- **Tech synergies:** follow the unit entries in the same two columns; each has the drawn chain, Works and Worth it words, the why line, the first Take it and Skip it condition, and the status line. The site's Upgrades page carries every condition.
- **Pictograms:** 10pt, black, beside every tech name; the upgrade line on the other sheets uses the same names and arrows.
- **Upgrade line elsewhere:** on unit counters it is the first row of the entry's label column, "Tech first"; a tech the matchup depends on is labelled "Techs in play". On the threats ledger the techs follow each answering unit, and each threat's two rows never split.

### Arrows
Noto Sans carries no arrow glyphs, so arrows are inline SVG: a 1-unit stroke in `currentColor`, 6pt tall, aligned to the text baseline. Each arrow carries a screen-reader word in hidden text: "then" between techs in a buy order, "with" before the tech in a chain, and "makes" before the unit it produces. The web arrows follow the same rule.

### Do's and Don'ts (print)
- **Do** print the grade word beside every grade mark.
- **Do** keep a heading with its first entry, and an entry whole on one page and column.
- **Do** choose the paper size that saves a page: Legal for the unit counters, Letter for the rest.
- **Don't** set printed text under 7pt.
- **Don't** add tints, grade colours or a second grey to the sheets.
- **Don't** use font glyphs for arrows; draw them as inline SVG.

## Accessibility
- Strong Red-Orange stays `#d93a24` in dark mode so white band text holds 4.5:1 at the legend size.
- Every script-driven change writes to a hidden `role="status"` line: search result counts on Unit counters and Upgrades, and the enemy chosen on Unit counters.
- Headings hold text only; the "What beats …" link sits beside the Upgrades unit heading. The enemy heading keeps a space inside its "Enemy " label so it reads as two words.
- Touch targets are at least 24px tall; the Sources table scrolls inside its own labelled region.
