# Less overplay, bigger matchups: where the Tour starts from

OneVision, the ATP's reform plan that takes effect in 2028, sets out to cut overplay and to give fans more of
the top players facing each other at the biggest events. Before 2028 changes anything, I wanted a clear picture
of where the Tour stands on both, using public 2015-2024 match data.

I looked at three things:

- **Overplay:** how much top-20 players play, and how often Masters matches end early.
- **Matchups:** how often top players meet in the late rounds and finals of Masters events. This is the core
  of the ATP's own pitch: it wants the best players in the best events.
- **The trade-off:** the 2023 Masters expansion gave more main-draw places to lower-ranked players. I checked
  whether it also added load for the top players.

## Headline findings (2015-2024)
**Less overplay? Player workload**
- Top-20 players' tour-level matches rose from 39 a season in 2022 to 44 in 2023 and 42 in 2024. At Masters events, the rise came from entering more events (5.2 a season in 2022, 7.1 in 2023, helped by Shanghai's return), not from deeper runs: matches per event stayed at 2.5-2.9.
- Bigger draws added little load at the top: at the three events that expanded in 2023, top-20 players' matches per event rose by 0.12, vs 0.03 at unchanged events (a difference of about 0.1 a match). See `outputs/expansion_test.csv`.
- Top-20 players' 250/500 matches fell from about 17 a season (2015-17) to 13-14 (2018-19), then rose to 19 in 2023 and 16 in 2024. OneVision's cap on 250 results counting is aimed at part of this load.
- Retirements and walkovers end about 3% of Masters matches, peaking at 4.0% in 2023.

**Bigger matchups? What fans see**
- Top-20 v top-20 matchups per Masters event fell from 11 (2015) to 4 (2021) and have recovered only to 8 (2022-24).
- 31% of Masters finals in 2022-24 were top-10 v top-10, vs 63% in 2015-17.

**The trade-off: who gains from the expansion**
- Players ranked 51-100 took about 25 main-draw places per Masters event in 2023-24, vs 18 in 2015-22 (about 42% more). The bigger draws mostly added matches below the top 20, not for it.
- The question for OneVision: top-20 players' load grew because they enter more events, which a bonus tied to participation rewards. Can the 2028 changes cut that load while keeping the extra Masters places that players ranked 51-100 gained?

## Expansion or a generation that wins more?
A first-principles check on the workload rise. If a new generation were simply winning more, top-20 players would play more matches per event everywhere. If the bigger draws were the cause, matches per event would rise only at the expanded events. Comparing the three events that moved to 96-player draws in 2023 (Madrid, Rome, Shanghai) with events whose draws did not change (Monte Carlo, Canada, Cincinnati, Paris), before and after 2023, shows neither: matches per event barely moved in either group. The extra load came from top-20 players entering more Masters events.

## Real-world context behind the numbers
Averages hide who was missing and why. `outputs/top5_masters_absences.csv` lists the Masters events each top-5 player missed in every season. Four points change how the load figures should be read:

- **2022:** Novak Djokovic missed Indian Wells and Miami because, unvaccinated, he could not enter the US ([NBC Sports](https://www.nbcsports.com/tennis/news/unvaccinated-novak-djokovic-says-he-is-out-of-indian-wells-miami)). The data shows he also missed Canada and Cincinnati. Shanghai was not held in 2020-22. Both pull 2022's figures down, which flatters the 2022-23 jump.
- **2023-24:** Rafael Nadal played no Masters events in 2023 because of a hip injury ([CBS Sports](https://www.cbssports.com/tennis/news/rafael-nadal-pulls-out-of-french-open-because-of-hip-injury-says-he-plans-to-retire-after-2024)). Djokovic missed five in 2024, including after knee surgery in June ([Sky Sports](https://www.skysports.com/tennis/news/12040/13148277/novak-djokovic-has-knee-surgery-and-targets-return-as-soon-as-possible-after-french-open-withdrawal)).
- **Veterans can opt out:** a long-standing ATP rule cuts a player's Masters commitment by one event for each of 600+ matches, 12+ years on tour and age 31+, and lifts it entirely when all three are met ([rule text as quoted in 2012](https://tennishorts.com/federer-first-to-enjoy-quirky-atp-world-tour-rule); check the current rulebook for today's wording). The top-20 averages mix these veterans with players who must play, and the 2028 rules will affect the two groups differently.
- **The rise holds without Shanghai:** even against 2018-19, when all nine events were held, top-20 players entered more Masters events in 2023-24 (about 6.6 v 5.2 a season).

## Output
- `outputs/onevision_one_pager.pdf`: three pages. Page 1 = findings and the four key charts; page 2 = supporting charts, real-world context and what I would track from 2028; page 3 = method, limits and top players' absences
- `outputs/onevision_one_pager.png`, `outputs/onevision_page2.png`, `outputs/onevision_page3.png`: the pages as images
- `outputs/onevision_one_pager.docx`: editable Word version (text editable, charts as images in `outputs/charts/`)
- `outputs/player_metrics.csv`, `outputs/fan_metrics.csv`: season tables
- `outputs/expansion_test.csv`: the expansion-or-generation check
- `outputs/top5_masters_absences.csv`: Masters events missed by each top-5 player, by season

## Run it
```bash
git clone https://github.com/farhadGithub/tennis-atp-data.git
pip install -r requirements.txt
python src/analysis.py --data tennis-atp-data/data/raw
python src/build_docx.py --out outputs   # optional: editable Word version
```

## Method and limits
- Match counts are a proxy for load. Minutes on court and recovery days between matches are closer to it, but public minutes data is patchy.
- The expansion test uses only two seasons after the change, so it is a short window. Indian Wells and Miami (96-player draws throughout) are left out of it.
- Shanghai was not played in 2020-22, so any 2022-23 comparison mixes the expansion with its return.
- Retirements and walkovers are read from the score text (`RET`, `W/O`). They mix injury with withdrawals, so they are not a clean fatigue signal.
- Marquee finals rest on 8-9 finals a season, so single seasons swing widely.
- "Top-20" means ranked 1-20 going into the match. Players move in and out within a season, so "per top-20 player" averages the matches each player played while ranked top 20.
- "Masters main-draw places" count each player once per event, by ranking at the event (qualifiers included).
- Workload counts tour-level main-draw matches only (Grand Slams, Masters 1000, ATP 250/500, Finals). It excludes Davis Cup, Challengers and exhibitions.
- The season finale is coded inconsistently in the source (e.g. 2023 Tour Finals as `A`), so it is reclassified by name; NextGen Finals (under-21) are excluded.
- "Top-4 seeds out in first match" uses tournament seeding and each seed's first match played (after any bye).
- 2020 was shortened by COVID and should be read with care.
- This is a baseline, not a causal test of the 2028 reforms. They can only be judged once that season's data exists.

## What I would add next
- Top-20 players' entries at 250 events in the weeks after an early Masters loss (the behaviour the ranking change targets).
- Prize money for players ranked 51-100, the financial side of the access trade-off.
- Match minutes per player as a better load measure than match counts.
- Off-season length per player.

## Data and credit
Match data: Jeff Sackmann's ATP match data, licensed CC BY-NC-SA 4.0, via the [tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror (the original `JeffSackmann/tennis_atp` repository is no longer available). Latest full season in public data: 2024 (I found no complete, trustworthy public 2025 file).
This project is non-commercial and independent; it is not ATP data or analysis.

Author: Gana Cariappa
