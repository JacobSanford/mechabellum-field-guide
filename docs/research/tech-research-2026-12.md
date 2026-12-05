# Tech research notes, December 2026

These notes record how the tech priorities in `data/techs/` and the records in
`data/tech-synergies.yaml` were checked on 2026-12-05. Read them before you change a tier, an order
or a synergy verdict.

## Inputs

Two machine-written reports supplied by the maintainer started the work: a per-unit "best bets"
ranking and a report on tech cascades. The reports are not cited as sources. Every claim was
re-checked against the pages they cite: the wiki.gg unit pages, MechaMonarch unit guides, and
Game River's patch notes on Steam. Reddit threads could not be fetched; Steam forum threads and
guides are recorded as `player-report` sources, which never raise confidence.

## What did not survive checking

- **Rankings with no readable source.** The Abyss and Vortex rankings in the best-bets report have
  no page behind them: the wiki has no Abyss strategy text, MechaMonarch's Abyss page is a stub and
  its Vortex page does not exist. Those techs are `unranked` or rest on the wiki's role text.
- **Orders that contradict MechaMonarch.** The report's orders disagree with Surrey's guides for
  Vulcan (Range), Phoenix (Range), Stormcaller (High-Explosive Ammo first), Wasp (Jump Drive first),
  Crawler (Replicate first), Marksman (Elite Marksman second), Fortress (Range, Doubleshot), Fang
  (Range, Armor-Piercing Bullets) and Steel Ball (Mechanical Division). Where the sources disagree
  the dataset sets no order, or records the tier at low confidence.
- **The inheritance rule.** No wiki page or official note states that produced or summoned units
  receive the techs bought for their type. MechaMonarch's builds rely on it, and a Steam guide
  (player report) states it. Chains that depend on it are marked `works: reported`.
- **War Factory.** The report's "800 plus 200 upkeep" is obsolete: upkeep has been 0 since 1.7.0.
  The War Factory page does not say produced units inherit rank or techs; MechaMonarch does.
- **Wraith Land Cruiser cost.** The cut to 200 in 2.0.0.3 is a Star Expedition change.
- **Sticky Oil.** The official 1.10.2.0c note says only that an issue with Sticky Oil was fixed; the
  report's account of broken ignition is more specific than the source.
- **The tech tax.** Confirmed on the wiki's Category:Terminology page (each tech bought raises the
  price of later techs for that unit by 200), not on the Economy page the report cited for the number.

## Stale panels

Several wiki tech panels show older numbers than the same page's update table, and MechaMonarch's
pages mostly predate 2025. The dataset leaves costs out, and effects follow the update tables.

## Per-tech notes

Notes from the three checking passes, one row per tech where sources disagreed. Costs appear here
only to explain a conflict.

| Unit | Tech | Note |
| --- | --- | --- |
| vulcan | Ignite | MechaMonarch rates it good only against War Factories; the bestbets report ranks it 5th (B/A) as anti-giant utility. Cost: wiki tech panel 250, wiki update table (1.11.1) 300, MechaMonarch 200. |
| vulcan | Range Enhancement | MechaMonarch's tech entry calls it very strong but its build section calls it risky because the Vulcan gets stuck on barriers and giants, and wants a ranged Melting Point first. The bestbets report ranks it 1st (S/A) and the usual first buy. The wiki gives no strategy for Vulcan techs. |
| vulcan | Incendiary Bomb | Strength rests on MechaMonarch alone. Cost: wiki tech panel 300, wiki update table (1.11.1) 250. |
| vulcan | Scorching Fire | MechaMonarch lists +100% attack (old); the wiki shows +85% after 1.7.2. The bestbets report ranks it 3rd (A/A). |
| vulcan | Best Partner | Cost: wiki tech panel 300; the wiki's own update table records 300 -> 350 in 1.11.0.2 with a developer note calling Vulcan-Marksman one of the most popular combos and Best Partner too strong; MechaMonarch shows 200 (old). SteamDB 1.11.0.2 notes could not be fetched (HTTP 403). The bestbets report ranks it 2nd (S/A); no page read calls it the usual first buy, so tier stays strong. |
| vulcan | Sticky Oil Bomb | MechaMonarch calls it a weaker Incendiary Bomb that is only sometimes useful; the bestbets report ranks it 6th (B/A conditional). Cost: wiki tech panel 200, wiki update table (1.11.1) 150, MechaMonarch 250. |
| vulcan | Armor Enhancement | MechaMonarch lists +35% HP (old); the wiki panel shows +50%. Cost: wiki tech panel 100, wiki update table 150 (1.6.0, no later change), MechaMonarch 200. |
| marksman | Doubleshot | The wiki lists it among techs that help kill high-HP units. MechaMonarch rates Quick Reload above it and calls an early Doubleshot a mistake. The bestbets report ranks it 3rd (A/A). |
| marksman | Quick Reload | MechaMonarch describes the older -50% attack version and buys it after Elite Marksman; the order rests on MechaMonarch only. The bestbets report ranks it last (8th, B/B). Cost: wiki 150, MechaMonarch 300 (old). |
| marksman | Elite Marksman | MechaMonarch calls it usually the second tech after Range; the bestbets report ranks it 7th (B/A). MechaMonarch lists +8 range and +20% attack per level (old); the wiki shows +5 and +17%. |
| marksman | Shooting Squad | MechaMonarch still says five Fangs; the wiki update table records 5 -> 4 in 1.3.1. MechaMonarch usually passes on it because the other techs are better. |
| marksman | Assault Mode | Cost: wiki tech panel 150; the wiki update table records 150 -> 200 in 1.11.0.2 because it had become too dominant at high MMR. MechaMonarch shows 150 and the older +30% attack. |
| marksman | Aerial Specialization | MechaMonarch lists +75% attack against air (old); the wiki shows +90% after 1.8.1. |
| fang | Ignite | Cost: wiki 100 after 2.1; MechaMonarch 300 (old). |
| fang | Range Enhancement | The wiki calls it a must for chaff-clear Fangs and part of the damage build. MechaMonarch says carry Fangs are bad and to avoid it. The bestbets report ranks it 2nd (A/A). |
| fang | Portable Shield | The bestbets report ranks it 1st (A/A); the wiki calls it very situational. |
| fang | Armor-Piercing Bullets | The wiki lists it in the damage Fang build; MechaMonarch says not to build carry Fangs. The bestbets report ranks it 5th (B/A). Cost: wiki 100, MechaMonarch 250 (old). |
| fang | Grenade Launcher | MechaMonarch's Fang page does not list this tech. Cost: wiki 100 after 2.1 (developer note wants more Fang options). |
| fortress | Barrier | Cost: wiki 500; MechaMonarch 300 (old). |
| fortress | Range Enhancement | The wiki says it keeps the Fortress safe from Melting Point; MechaMonarch dislikes it because the Fortress stands back instead of tanking. The bestbets report ranks it 2nd (A/A). |
| fortress | Anti-Air Barrage | MechaMonarch calls it the Fortress's most important tech. The wiki notes the missiles spread randomly and miss small moving targets, and ATK upgrades from the Research Center do not raise their damage. |
| fortress | Fang Production | Rank: neither the wiki nor MechaMonarch states it. Two Steam player reports say produced Fangs are rank 1. MechaMonarch still lists 12 Fangs every 28 s (old); the wiki panel and 1.3.1 update show 8 every 36 s. |
| fortress | Elite Marksman | MechaMonarch warns that a high-rank Fortress is usually a liability. |
| fortress | Doubleshot | The wiki lists it among the Fortress damage techs; MechaMonarch says it hurts the Fortress's chaff clear. The bestbets report ranks it 6th (B/A). |
| fortress | Armor Enhancement | MechaMonarch lists +35% HP (old); the wiki panel shows +50%. |
| fortress | Rocket Punch | Cost: wiki panel 350, MechaMonarch 300; the wiki update table records no price change. MechaMonarch lists 15,000 damage (old); the wiki shows 12,000 after 1.6.0. |
| fortress | Solid Shot | No page read ranks it. MechaMonarch's Fortress page predates the tech (added 1.9.0). The bestbets report ranks it 8th (B/B) without a source I could check. |
| crawler | Mechanical Rage | MechaMonarch lists a 0.4 s reduction (old); the wiki shows 0.2 s since 0.7.34. |
| crawler | Replicate | The bestbets report puts Subterranean Blitz first and Replicate second; MechaMonarch calls Replicate probably the best tech in the game and buys it first. Rank of new Crawlers: not stated on the wiki or MechaMonarch. Cost: wiki 200 after 2.1; MechaMonarch 250 (old). |
| crawler | Subterranean Blitz | The bestbets report ranks it 1st (A/A). MechaMonarch takes it as the only Crawler tech when used, and lists 50% damage reduction (old); the wiki shows 35% after 2.1. |
| crawler | Acidic Explosion | MechaMonarch describes an older 6% HP/s drain with reduced DEF; the wiki shows 3% HP/s and 250% damage taken. |
| crawler | Loose Formation | MechaMonarch's Crawler page does not list it. The wiki update notes show repeated nerfs to its spacing and HP. |
| melting-point | Energy Absorption | HP bonus: wiki tech panel +60%; the wiki update table records 60% -> 40% in 2023 with no later change, and MechaMonarch lists +40%. MechaMonarch prefers Electromagnetic Barrage over it in most games. |
| melting-point | Electromagnetic Barrage | MechaMonarch buys it first or second depending on the game. MechaMonarch lists 13 s, 4,000 shield damage and 13 s disable (old); the wiki shows 15 s, 6,000 and 8 s. |
| melting-point | Crawler Production | Rank: neither the wiki nor MechaMonarch states it; two Steam player reports say produced Crawlers are rank 1. MechaMonarch lists 10 Crawlers every 30 s (old). The wiki update table's last interval entry is 32 s, while the panel shows 36 s. |
| melting-point | Armor Enhancement | MechaMonarch lists +35% HP (old); the wiki panel shows +50%. |
| steel-ball | Energy Absorption | MechaMonarch makes it the first tech when pushing; Range Enhancement is first when the Balls answer giants. |
| steel-ball | Damage Sharing | MechaMonarch calls it risky and would not take it; the bestbets report ranks it 4th (A/A conditional). |
| steel-ball | Range Enhancement | MechaMonarch makes it the first tech when the Balls answer giants; Energy Absorption is first when pushing. |
| steel-ball | Mechanical Division | MechaMonarch calls it a must-have; the bestbets report ranks it 6th (B/B). Cost: wiki 300 after 1.7.2; MechaMonarch 350 (old). |
| steel-ball | Armor Enhancement | Cost: wiki 300 after 1.7.2; MechaMonarch 350 (old). |
| steel-ball | Fortified Target Lock | MechaMonarch lists it under the old name Heavy Target with a -10 range penalty, which the wiki says was removed in 1.0.1. The bestbets report ranks it 5th (B/A). |
| steel-ball | Kinetic Charge | MechaMonarch's Steel Ball page does not list it. The bestbets report ranks it 3rd (A/A conditional). |
| hacker | Multi Control | MechaMonarch lists it as "Multiple Control"; the wiki uses "Multi Control". |
| hacker | Barrier | MechaMonarch shows 20,000 shield HP per level and an older cost; the wiki's history records patch 1.3 (2025-02-20) cutting it to 16,000 per rank and raising the cost. MechaMonarch is stale. |
| hacker | Enhanced Control | The wiki says it greatly raises the value of each hack; MechaMonarch calls it rarely useful and very expensive. The bestbets report ranks it second (A/A); no page I read supports an order. |
| hacker | Electromagnetic Interference | The wiki uses it to strip Marksman Assault Mode before a hack; MechaMonarch's author prefers Fortresses for Assault Marksmen and treats EMP as a cheap slow for rushing units. |
| mustang | Missile Interceptor | MechaMonarch calls it very niche and warns that a mistimed buy can lose the game; the bestbets report ranks it third (A/A conditional). |
| mustang | High-Explosive Ammo | MechaMonarch shows -40% attack and an older cost; the wiki's history records patch 1.7.3 (2025-09-11) changing it to -35%. MechaMonarch is stale. |
| mustang | Armor-Piercing Bullets | Cost conflict: the wiki tech panel and MechaMonarch show 300; the wiki's own history records patch 1.11.1 (2026-07-09) cutting it to 250. |
| mustang | Culling Rounds | MechaMonarch does not list this tech (added in 1.9.1). The wiki states only its drawbacks, so no page I read supports a tier; the bestbets report ranks it sixth (B/B). |
| phoenix | Quantum Reassembly | The wiki presents it as protection against dangerous spells; MechaMonarch says it is not that good in 1v1. MechaMonarch also shows the old 15 s rebuild and an older cost (wiki history: 12 s since 1.2.0.3, 2025-01-07). The bestbets report ranks it fifth (A/A conditional). |
| phoenix | Range Enhancement | The bestbets report ranks Range first (S/A). The wiki gives no order and says Phoenix works well with no techs; MechaMonarch warns against buying it too early. No page supports order 1. |
| phoenix | Energy Shield | The wiki presents it as a survival tool; MechaMonarch's author says he uses it less the more he plays. The bestbets report ranks it third (A/A). |
| phoenix | Jump Drive | MechaMonarch calls it the Phoenix's best tech; the bestbets report ranks it seventh (B/A). The wiki gives no ranking. |
| phoenix | Elite Marksman | MechaMonarch shows +25% attack per level; the wiki's history records the 1.0 change (0.8.2.2, 2024-07-04) to +20% per rank. MechaMonarch says it depends on play style; the bestbets report ranks it second (A/A). |
| phoenix | Charged Shot | MechaMonarch shows +175%; the wiki's history records patch 1.11.0.2 (2026-07-02) raising it to +200%. |
| stormcaller | Incendiary Bomb | MechaMonarch shows 350 damage per second and an older cost; the wiki shows 270 and records Update 2.1 (2026-11-13) cutting the cost and easing the range penalty from -20 to -15. |
| stormcaller | Range Enhancement | MechaMonarch calls it usually a do-nothing tech; the bestbets report ranks it third (A/A). The wiki gives no view. |
| stormcaller | Launcher Overload | The bestbets report ranks it first (A/A); both pages limit it to beating interception. MechaMonarch shows the old -40 range penalty; the wiki records Update 2.1 easing it to -30. |
| stormcaller | High-Explosive Ammo | MechaMonarch calls it the author's usual first tech; the bestbets report ranks it last (B/B). MechaMonarch shows -40% attack; the wiki shows -50% (since 1.1, 2024-11-14). |
| stormcaller | Heavy Missile | MechaMonarch does not list Heavy Missile; it lists an older attack tech (+100% attack, +15% interval) that the wiki records being replaced by Heavy Missile in 1.11.1 (2026-07-09). MechaMonarch's warning that this old tech makes rockets easier to intercept does not apply. |
| wasp | Energy Shield | The bestbets report ranks it first (A/A). MechaMonarch calls it strong on paper but costly in tech slots; the wiki gives no view. No page supports a tier. |
| wasp | Jump Drive | MechaMonarch takes it first almost always; the bestbets report ranks it ninth (B/A). |
| wasp | Ground Specialization | The wiki spells it "Ground Specialisation". |
| wasp | Elite Marksman | MechaMonarch shows an older, lower cost; the wiki records the 1.7.2 price rise. |
| wasp | Ignite | MechaMonarch calls it underwhelming on Wasps; the bestbets report ranks it A/A conditional. |
| wasp | Electromagnetic Shot | MechaMonarch calls it interesting but not that good; the bestbets report ranks it A/A conditional. |
| wasp | High-Explosive Ammo | MechaMonarch shows -40% attack; the wiki shows -30%. MechaMonarch's author rarely buys it. |
| wasp | Armor-Piercing Bullets | The bestbets report ranks it B/A; MechaMonarch prefers the specializations. |
| wasp | Aerial Specialization | MechaMonarch shows +75% against air; the wiki records the 0.7.34 rise to +90%. |
| arclight | Armor Enhancement | MechaMonarch shows +35% HP; the wiki records the 1.4.0 rise to +50%. |
| arclight | Charged Shot | MechaMonarch shows +200% attack and an older cost; the wiki's history records +300% with a slower interval since 0.8.2.2. |
| arclight | Elite Marksman | MechaMonarch shows +25% per level; the wiki records cuts to 17% per rank (1.7.2, 2025-09-04). |
| arclight | Shockwave | MechaMonarch does not list Shockwave (added 1.9.0, 2025-12-18). |
| fire-badger | Range Enhancement | The wiki lists Range then Scorching Fire as the first two carry techs, but its wording does not fix which comes first; the bestbets report puts Scorching Fire first. MechaMonarch treats Range as situational. |
| fire-badger | Napalm | MechaMonarch lists "Liquid Fire" (15 m, 20 s, no HP penalty); this matches Napalm's older values in the wiki history, but no page I read confirms the rename. MechaMonarch's advice predates the HP penalty. |
| fire-badger | Ignite | MechaMonarch says never tech it, yet its own featured Fire Badger build shows the Ignite icon. The bestbets report ranks it B/B. |
| fire-badger | Field Maintenance | MechaMonarch's author usually buys only this tech; the wiki's current carry and boom builds do not use it, and the bestbets report ranks it fifth (B/B). MechaMonarch's page predates Scorching Charge and Counter-Fire. |
| fire-badger | Scorching Fire | MechaMonarch shows +125% and an older cost; the wiki records +85% since 1.8.2 (2025-11-20). See Range Enhancement for the order conflict. |
| fire-badger | Scorching Charge | MechaMonarch does not list Scorching Charge. |
| fire-badger | Counter-Fire | MechaMonarch does not list Counter-Fire. |
| abyss | Range Enhancement | No fetched page ranks Abyss techs. The wiki Abyss page has no strategy section and the MechaMonarch Abyss page lists no techs ("coming soon"). The bestbets report calls Range the usual first buy; that rests on nothing I could read. |
| abyss | Dark Companion | The Wraith wiki calls Abyss the most obvious Wraith partner because of this tech, but no page ranks it among Abyss techs. Both reports treat it as a first buy, citing a Reddit guide I could not open. Patch 1.11.1.2 cut the Wraith spawn time from 2 s to 0.5 s. |
| abyss | Photon Coating | Patch 1.11.1 cut its cost and the developer note calls it one of the less popular Abyss techs. That records pick rate only; it gives no ranking. |
| abyss | Swarm Missiles | The only support is a developer note in patch 1.7.2 (September 2025) calling it the Abyss's most powerful tech while raising its price. That is old evidence. The bestbets report ranks it sixth of seven. |
| abyss | Vertical Sweep | The wiki Sledgehammer page notes that the horizontal sweep handles vertically placed Sledgehammers badly; no page says whether Vertical Sweep fixes that. |
| wraith | Floating Artillery Array | The wiki calls it very strong and usually second after Range; MechaMonarch (an older page) calls it a niche choice for committing to mass Wraith. The wiki notes that as a second tech it costs 200 more than its listed price. |
| wraith | Armor Enhancement | The wiki calls it mostly a one-round cheese play; MechaMonarch rates it fairly good against Mustangs but below Field Maintenance. |
| wraith | Degeneration Beam | MechaMonarch's older text lists it as hitting ground units only with a 30% attack cut; the current wiki and Status effects page say 20% attack cut with no ground-only limit. |
| wraith | Field Maintenance | The wiki calls it likely the weakest Wraith tech; MechaMonarch (older page) calls it good on high-rank unit-drop Wraiths and early against Mustangs and Marksmen without anti-air tech. |
| wraith | Land Cruiser | The bestbets report says later patches cut its price; the only such cut in the official notes (2.0.0.3) is listed under Star Expedition, so it does not apply to Standard Versus. MechaMonarch's Wraith page predates the tech and does not list it. |
| overlord | Overlord Artillery | MechaMonarch's older page lists 120 range; the wiki lists 140. MechaMonarch warns that with Range Enhancement the main guns can outrange the cannons; that warning predates the range change. |
| overlord | Launcher Overload | Neither source states which of Launcher Overload or Range to buy first, so no order is given. |
| overlord | Mothership | The wiki does not state the Wasps' rank; a Steam forum player says they are always rank 1. MechaMonarch's older page says four Wasps every 30 s; the wiki and patch 1.8.2.1 give five every 32 s. |
| overlord | Photon Emission | The wiki Overlord page calls it the only way to shield air units from EMP, but the wiki Photon coating page also lists the Photon Emission battlefield spell as covering air. The Overlord itself is not covered. The full effect also blocks Degeneration Beam; MechaMonarch's older text omits that. |
| overlord | Armor Enhancement | Only MechaMonarch (an older page) rates it; the wiki strategy text does not mention it. |
| overlord | Field Maintenance | Only MechaMonarch (an older page) rates it. |
| overlord | High-Explosive Ammo | Only MechaMonarch rates it, from an era when it was much cheaper. |
| vortex | Range Enhancement | No fetched page ranks Vortex techs. The wiki Vortex page describes three roles but no order, and the MechaMonarch Vortex page returns 404. The bestbets report's ranking has no source I could read. |
| vortex | Mobile Power Station | Attack bonus: the wiki tech card says 20%; the wiki's own update table, official patch 1.11.1 (+20% to +30%) and the Status effects page say 30%. No later official note reverses it, so 30% is current; check the in-game tooltip. |
| vortex | Electromagnetic Twin | The summon is a mirage with 1 HP and 30% of a normal Vortex's attack. |
| vortex | Machine Learning | Patch 2.0.0.4 cut its cost sharply because the developers had set the numbers too conservatively; no page ranks it. |
| war-factory | Range Enhancement | Only MechaMonarch rates it, on a page written before the 1.7.0 rework (it still lists the removed Efficient Maintenance tech). |
| war-factory | Phoenix Production | Rank: the wiki does not say. MechaMonarch lists same rank as the factory as an undocumented feature, and a Steam forum player agrees. Value: MechaMonarch (old) says full production builds have not been great; official notes in 1.8.1.1 and 1.11.0.1 say production War Factory was too strong and nerfed it. |
| war-factory | Steel Ball Production | Same rank and value conflicts as Phoenix Production. |
| war-factory | Sledgehammer Production | MechaMonarch (old) calls it usually the best production tech; the 1.11.0.1 nerf cut its count from 17 to 14. Same rank and value conflicts as Phoenix Production. |
| war-factory | Missile Interceptor | MechaMonarch (old) calls it the usual reason to build a War Factory; the bestbets report ranks it fifth. No current source ranks it. |
| war-factory | Photon Coating | MechaMonarch (old) says it is usually a bad idea and weak against Acid; patch 1.11.1 cut its cost and called it a less popular tech. The bestbets report rates it A/A. Cost conflict - the wiki tech card shows 250; its update table and patch 1.11.1 show 200. |
| sledgehammer | Field Maintenance | MechaMonarch calls it the best Sledgehammer tech and usually the first and only one, but that page predates many price changes. The wiki uses it only in the Damage Sharing finisher; the bestbets report ranks it fourth behind AP Bullets, Mechanical Rage and Range. |
| sledgehammer | Mechanical Rage | The wiki calls it important for aggro; MechaMonarch (older numbers) advises against buying it early. Patch 2.0.0.5 cut its cost to widen Sledgehammer use. |
| sledgehammer | Range Enhancement | The bestbets report ranks it third; MechaMonarch calls it usually not a good tech. The wiki does not rate it. |
| sledgehammer | Armor-Piercing Bullets | The bestbets report ranks it first (S tier). The wiki ties it to aggro play only; MechaMonarch (older +150% version) says it weakens the chaff-clear role. Patch 2.1 raised its cost after Sledgehammer use rose. The +300% value in patch 2.0.0.3 is Star Expedition only. |
| sledgehammer | Armor Enhancement | Only MechaMonarch rates it, using older stats (+20% HP). |
