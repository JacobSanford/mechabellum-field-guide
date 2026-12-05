# Third-party sources and reuse terms

This project cites the sources below. It copies no prose, images or game files from any of them.
Statistics and other facts are recorded as data; explanations are written fresh and link back to
the page they draw on.

| Source | What is used | Terms |
| --- | --- | --- |
| [Mechabellum Wiki, wiki.gg](https://mechabellum.wiki.gg/) | Unit statistics, technology effects, update histories, counter notes | Page content is CC BY-SA 4.0 ([copyright page](https://mechabellum.wiki.gg/wiki/Mechabellum_Wiki:Copyrights), checked 2026-12-05). |
| [MechaMonarch](https://mechamonarch.com/) unit guides and counter list, by Surrey | Matchup reasoning, conditions, tech advice | No licence stated (checked 2026-12-05). Cited and paraphrased only. |
| [Steam announcements for Mechabellum](https://steamcommunity.com/app/669330/announcements/) | Patch versions, dates and change lists | Official notes from Game River; facts only. |
| [Steam Web API, ISteamNews](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=669330) | `just patch-check` reads update titles and dates | Public API; one request per run. |
| [Barlow and Barlow Condensed](https://github.com/jpt/barlow) by The Barlow Project Authors | Typefaces bundled in `templates/static/fonts/` for the site | SIL Open Font License 1.1; licence text in `templates/static/fonts/OFL.txt`. |
| [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic) by The Noto Project Authors | Typeface for the printed PDFs, static instances subset to Latin in `templates/static/fonts/noto-sans-*.woff2` | SIL Open Font License 1.1; licence text in `templates/static/fonts/OFL-NotoSans.txt`. |

## Rules for contributors

- Do not paste wiki or MechaMonarch text into `data/`. Text copied from the wiki would carry
  its ShareAlike terms; text copied from MechaMonarch has no reuse grant at all.
- Do not add game artwork, icons or screenshots. Tech pictograms are original drawings in
  `src/mfg/icons.py`; draw new ones from the tech's effect, and never trace or redraw a game
  icon.
- Fetch source pages by hand or at a polite rate. Automated collection from any community site
  needs a delay of several seconds between requests, a local cache, and a descriptive
  User-Agent. Ask the site owner first for anything larger than spot checks.
