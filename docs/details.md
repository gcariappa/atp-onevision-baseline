# Detail: findings, method and how to run it

[Back to the summary](../README.md)

## All findings (2015-2024)
Every before/after comparison uses 2015-19 (before COVID, all nine Masters held) against 2023-24 (after the expansion). 2020-22 is shown in the charts but not used as a baseline, so no headline depends on a chosen best or worst year.

**Less overplay? Player workload**
- Top-20 players' tour-level matches rose from 40 a season to 43. The rise came from entering more Masters events (5.5 to 6.6 a season), not from deeper runs (2.7 to 2.8 matches per event).
- Bigger draws added little load at the top: at the three events that expanded in 2023, top-20 players' matches per event rose by 0.12, vs 0.03 at unchanged events (a difference of about 0.1 a match). See `outputs/expansion_test.csv`.
- Top-20 players' 250/500 matches barely changed (16 a season in both periods, team cups excluded). They vary year to year (12 to 18), so single years mislead.
- Retirements and walkovers end about 3% of Masters matches in both periods (3.4% v 3.3%).

**Bigger matchups? What fans see**
- Top-20 v top-20 matchups per Masters event are back to pre-COVID levels (7.8 v 7.9), after dipping to 5.9 in 2021-22.
- 33% of Masters finals in 2023-24 were top-10 v top-10, vs 60% in 2015-19 (partly an era effect, see below).

**The trade-off: who gains from the expansion**
- Players ranked 51-100 took 26 main-draw places per Masters event in 2023 and 24 in 2024 (25 on average), vs 18 a year in 2015-19 (about 42% more). The bigger draws mostly added matches below the top 20, not for it.
- Tested now: with a cap of 2-4 counting 250 results, 18-51% of top-20 players in 2023-24 play more 250s than the cap, but the excess is only 0.5-2 matches a player a season, out of about 43. The cap alone will not cut much load; Masters participation is the bigger lever. See `outputs/cap_test_250.csv`.

## How the Masters expanded
Indian Wells and Miami already ran 96-player draws over about 12 days. From 2023, Madrid, Rome and Shanghai
moved to the same format ([announced June 2022](https://tennisnow.com/Blogs/NET-POSTS/June-2022-(1)/ATP-Expanding-Madrid,-Rome-and-Shanghai-Masters-St.aspx)),
and Canada and Cincinnati followed in 2025 ([Reuters via The Star](https://www.thestar.com.my/sport/tennis/2024/03/22/tennis-canadian-and-cincinnati-masters-to-be-expanded-to-12-day-events-from-2025)).
Monte Carlo and Paris kept smaller draws. The ATP agreed it with players as a package: longer events in return
for profit sharing with the tournaments and higher prize money. This data runs to 2024, so it covers the first
wave only.

## Expansion or a generation that wins more?
A first-principles check on the workload rise. If a new generation were simply winning more, top-20 players would play more matches per event everywhere. If the bigger draws were the cause, matches per event would rise only at the expanded events. Comparing the three events that moved to 96-player draws in 2023 (Madrid, Rome, Shanghai) with events whose draws did not change (Monte Carlo, Canada, Cincinnati, Paris), before and after 2023, shows neither: matches per event barely moved in either group. The extra load came from top-20 players entering more Masters events.

## Real-world context (full, with sources)
Averages hide who was missing and why. `outputs/top5_masters_absences.csv` lists the Masters events each top-5 player missed in every season. Four points change how the load figures should be read:

- **2022:** Novak Djokovic missed Indian Wells and Miami because, unvaccinated, he could not enter the US ([NBC Sports](https://www.nbcsports.com/tennis/news/unvaccinated-novak-djokovic-says-he-is-out-of-indian-wells-miami)). The data shows he also missed Canada and Cincinnati. Shanghai was not held in 2020-22. Both pull 2022's figures down, which flatters the 2022-23 jump.
- **2023-24:** Rafael Nadal played no Masters events in 2023 because of a hip injury ([CBS Sports](https://www.cbssports.com/tennis/news/rafael-nadal-pulls-out-of-french-open-because-of-hip-injury-says-he-plans-to-retire-after-2024)). Djokovic missed five in 2024, including after knee surgery in June ([Sky Sports](https://www.skysports.com/tennis/news/12040/13148277/novak-djokovic-has-knee-surgery-and-targets-return-as-soon-as-possible-after-french-open-withdrawal)).
- **The veteran opt-out is closing:** the old rule cut a player's Masters commitment for 600+ matches, 12+ years on tour and age 31+ ([2012 rule text](https://tennishorts.com/federer-first-to-enjoy-quirky-atp-world-tour-rule)). The 2026 rulebook only honours reductions earned by the end of 2022. In 2015-24, the top-20 averages mix these veterans with players who had to play.
- **The rules push top players to enter:** under the 2026 ATP rulebook, top-30 players must play every Masters event they are accepted into, plus four ATP 500s. Each Masters event missed cuts their share of the $21.5m Masters bonus pool by 25% (section 1.08). Monte Carlo is not mandatory; it counts toward the 500 requirement.
- **Marquee finals are partly an era effect.** 2015 was the Big Four's peak (Djokovic reached 8 of 9 Masters finals). Later, rising players were still climbing the rankings: Alcaraz won Miami 2022 ranked 16, Rune won Paris 2022 ranked 18. Finalists ranked outside the top 10 rose from 23% (2015-19) to 33% (2023-24), so ranking at the time understates star power.
- **Shanghai's absence does not drive the result:** the 2015-19 baseline had all nine events, and top-20 players still entered more Masters events in 2023-24 (about 6.6 v 5.5 a season).

## Method and limits
- Match counts are a proxy for load. Minutes on court and recovery days between matches are closer to it, but public minutes data is patchy.
- The expansion test uses only two seasons after the change, so it is a short window. Indian Wells and Miami (96-player draws throughout) are left out of it.
- Shanghai was not played in 2020-22, so any 2022-23 comparison mixes the expansion with its return.
- Retirements and walkovers are read from the score text (`RET`, `W/O`). They mix injury with withdrawals, so they are not a clean fatigue signal.
- Marquee finals rest on 8-9 finals a season, so single seasons swing widely.
- "Top-20" means ranked 1-20 going into the match. Players move in and out within a season, so "per top-20 player" averages the matches each player played while ranked top 20.
- "Masters main-draw places" count each player once per event, by ranking at the event (qualifiers included).
- Workload counts tour-level main-draw matches only (Grand Slams, Masters 1000, ATP 250/500, Finals). It excludes Davis Cup, Challengers and exhibitions.
- Team events (Laver Cup, ATP Cup, United Cup) are coded as 250/500 in the source. They are counted in total load but not as 250/500 matches. ATP 500s are identified by name.
- The season finale is coded inconsistently in the source (e.g. 2023 Tour Finals as `A`), so it is reclassified by name; NextGen Finals (under-21) are excluded.
- "Top-4 seeds out in first match" uses tournament seeding and each seed's first match played (after any bye).
- 2020 was shortened by COVID and should be read with care.
- Monte Carlo is not mandatory under the rules (it counts toward the 500 requirement) but is included here as a Masters event.
- This is a baseline, not a causal test of the 2028 reforms. They can only be judged once that season's data exists.

## Days on site (follow-up)
Prompted by a practitioner's point that two-week Masters events mean "days off but not really days off".
The data has no match dates, so `src/days_on_site.py` estimates the day of each round from a typical
schedule: 96-player events run 12 days (first round days 1-2, then days 3-4, 5-6, 7, quarter-finals 8-9,
semi-finals 10-11, final 12); 48/56-player events run 8 days (days 1-2, 3-4, 5, 6, 7, 8). A player's days on
site = the estimated day of their last match. Same player base and windows as the main analysis.
- Top-20 players: about 27 Masters days on site a season in 2015-19, 32 in 2023-24 (+20%); Masters matches 13.7 to 15.2 (+11%).
- Days on site per Masters match: 1.97 to 2.13.
- Scheduled days of the Masters events entered: 45 to 57 a season.
- Limits: arrival and practice days before an event are not counted (lower bound); real schedules vary by
  event and weather; a player who loses still often stays for doubles or leaves a day later.
  See `outputs/days_on_site.csv`.
- **2025-26 check (outside the dataset).** The source data ends in 2024, so I took each 2025 and 2026 Masters
  event's top-16 seeds and the round they reached from Wikipedia's draw pages, and computed the same measure for
  top-16 seeds in 2015-24 from the dataset. Days on site per seeded entry: 5.4 (2015-19), 5.9 (2023-24),
  6.2 (2025-26); per season across the nine events, about 47, 52 and 54 days per seed place. 2025 was the
  highest (6.5 a seed per event); 2026 dipped to 5.9 as more seeds lost early. Canada and Cincinnati moved to
  96-player, 12-day events in 2025. Seeds stand in for rankings here, so these figures are not directly
  comparable with the top-20 numbers above.

## What I would add next
- Top-20 players' entries at 250 events in the weeks after an early Masters loss (the behaviour the ranking change targets).
- Prize money for players ranked 51-100, the financial side of the access trade-off.
- Match minutes per player as a better load measure than match counts.
- Off-season length per player.

## Output
- `outputs/onevision_one_pager.pdf`: three pages. Page 1 = findings and the four key charts; page 2 = supporting charts, real-world context and what I would track from 2028; page 3 = method, limits and top players' absences
- `outputs/player_metrics.csv`, `outputs/fan_metrics.csv`: season tables
- `outputs/expansion_test.csv`: the expansion-or-generation check
- `outputs/cap_test_250.csv`: replay of a 2, 3 or 4 cap on counting 250 results
- `outputs/top5_masters_absences.csv`: Masters events missed by each top-5 player, by season
- `outputs/days_on_site.csv`: estimated Masters days on site per top-20 player (follow-up)

## Reproduce it
```bash
git clone https://github.com/farhadGithub/tennis-atp-data.git
pip install -r requirements.txt
python src/analysis.py --data tennis-atp-data/data/raw
python src/days_on_site.py --data tennis-atp-data/data/raw
```

