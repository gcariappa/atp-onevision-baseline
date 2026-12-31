# Detail: findings, method and how to run it

[Back to the summary](../README.md)

## All findings (2015-2024)
Every before/after comparison uses 2015-19 (before COVID, with all nine Masters events held) against 2023-24
(after the expansion). I show 2020-22 in the charts but don't use it as a baseline, so no comparison depends on
an unusually high or low year.

**Less overplay? Player workload**
- Top-20 players' tour-level matches went from about 40 a season to 43. They entered more Masters events (5.5 to 6.6 a season) and played about the same number of matches at each (2.7 to 2.8).
- The bigger draws didn't add matches for top-20 players. In a 96-player draw the top 32 seeds get a first-round bye, so the extra round is played by lower-ranked players. At Madrid, Rome and Shanghai, top-20 players played about 2.7 matches per event before 2023 and 2.8 after, much as at the events that didn't change (2.6 both times). With two seasons since the change, that small gap is within normal year-to-year variation. See `outputs/expansion_test.csv`.
- Top-20 players' 250/500 matches were about 16 a season in both periods (team cups excluded). Individual years ranged from 12 to 18.
- Retirements and walkovers ended about 3% of Masters matches in both periods (3.4% and 3.3%).

**Bigger matchups? What fans see**
- Top-20 v top-20 matches per Masters event were 7.8 in 2015-19 and 7.9 in 2023-24, after dipping to 5.9 in 2021-22.
- 33% of Masters finals in 2023-24 were between two top-10 players, against 60% in 2015-19. Some of this is likely an era effect (see the context below).

**The trade-off: who gains from the expansion**
- Players ranked 51-100 took 26 main-draw places per Masters event in 2023 and 24 in 2024 (25 on average), against 18 a year in 2015-19, about 42% more. Most of the extra places from the bigger draws went to players outside the top 20.
- A test that can be run now: with a cap of 2-4 counting 250 results, 18-51% of top-20 players in 2023-24 played more 250s than the cap, but the excess was 0.5-2 matches a player a season, out of about 43. On these numbers the cap alone would affect a small share of top players' matches; Masters events and Grand Slams make up about 25 of the 43, and 250s about 7. This assumes schedules stay the same once the rule applies. See `outputs/cap_test_250.csv`.

## How the Masters expanded
Indian Wells and Miami already ran 96-player draws over about 12 days. From 2023, Madrid, Rome and Shanghai
moved to the same format ([announced June 2022](https://tennisnow.com/Blogs/NET-POSTS/June-2022-(1)/ATP-Expanding-Madrid,-Rome-and-Shanghai-Masters-St.aspx)),
and Canada and Cincinnati followed in 2025 ([Reuters via The Star](https://www.thestar.com.my/sport/tennis/2024/03/22/tennis-canadian-and-cincinnati-masters-to-be-expanded-to-12-day-events-from-2025)).
Monte Carlo and Paris kept smaller draws. The ATP agreed it with players as a package: longer events in return
for profit sharing with the tournaments and higher prize money. This data runs to 2024, so it covers the first
wave only.

## Expansion or a generation that wins more?
Two explanations for the workload rise would leave different traces. If a new generation were simply winning
more, top-20 players would play more matches per event everywhere. If the bigger draws were the cause, matches
per event would rise only at the expanded events. I compared the three events that moved to 96-player draws in
2023 (Madrid, Rome, Shanghai) with events whose draws did not change (Monte Carlo, Canada, Cincinnati, Paris),
before and after 2023. Matches per event barely moved in either group, which fits how the draws work: top seeds
get a first-round bye in a 96-player draw, so the extra round doesn't add a match for them. The rise points
instead to top-20 players entering more Masters events. With only two seasons after the change, this is a short
window.

## Real-world context (full, with sources)
Averages hide who was missing and why. `outputs/top5_masters_absences.csv` lists the Masters events each top-5
player missed in every season. These points are worth keeping in mind when reading the load figures:

- **2022:** Novak Djokovic missed Indian Wells and Miami because, unvaccinated, he couldn't enter the US ([NBC Sports](https://www.nbcsports.com/tennis/news/unvaccinated-novak-djokovic-says-he-is-out-of-indian-wells-miami)). The data shows he also missed Canada and Cincinnati. Shanghai wasn't held in 2020-22. Both lower 2022's figures, which is one reason I don't use 2022 as a baseline.
- **2023-24:** Rafael Nadal played no Masters events in 2023 because of a hip injury ([CBS Sports](https://www.cbssports.com/tennis/news/rafael-nadal-pulls-out-of-french-open-because-of-hip-injury-says-he-plans-to-retire-after-2024)). Djokovic missed five in 2024, including after knee surgery in June ([Sky Sports](https://www.skysports.com/tennis/news/12040/13148277/novak-djokovic-has-knee-surgery-and-targets-return-as-soon-as-possible-after-french-open-withdrawal)).
- **Veteran reductions:** an older rule reduced a player's Masters commitment after 600+ matches, 12+ years on tour and age 31+ ([2012 rule text](https://tennishorts.com/federer-first-to-enjoy-quirky-atp-world-tour-rule)). The 2026 rulebook only honours reductions earned by the end of 2022, so the 2015-24 top-20 averages mix veterans who had reductions with players who didn't.
- **Entry rules:** under the 2026 ATP rulebook, top-30 players have to play every Masters event they're accepted into except Monte Carlo, plus four ATP 500s (Monte Carlo counts toward the 500s). Each mandatory Masters event they miss can cut their share of the $21.5m Masters bonus pool by 25%, less if they do promotional work on site (section 1.08).
- **Marquee finals and the end of an era:** 2015 was the Big Four's peak (Djokovic reached 8 of 9 Masters finals). More recently, some finalists were still climbing the rankings: Alcaraz won Miami 2022 ranked 16, and Rune won Paris 2022 ranked 18. Finalists ranked outside the top 10 rose from 23% (2015-19) to 33% (2023-24), so ranking at the time may understate how big some of these finals were.
- **Shanghai's absence:** the 2015-19 baseline had all nine events, and top-20 players still entered more Masters events in 2023-24 (about 6.6 against 5.5 a season), so Shanghai's return doesn't by itself explain the rise.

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
- 2020 was shortened by COVID, so its figures aren't comparable with other years.
- Monte Carlo is not mandatory under the rules (it counts toward the 500 requirement) but is included here as a Masters event.
- This is a baseline, not a causal test of the 2028 reforms. They can only be judged once that season's data exists.

## Days on site (follow-up)
Prompted by a practitioner's point that two-week Masters events mean "days off but not really days off". I use
one measure: days at a Masters event without a match, per top-20 player per season.
The data has no match dates, so `src/days_on_site.py` estimates the day of each round from a typical
schedule: 96-player events run 12 days (first round days 1-2, then days 3-4, 5-6, 7, quarter-finals 8-9,
semi-finals 10-11, final 12); 48/56-player events run 8 days (days 1-2, 3-4, 5, 6, 7, 8). A player's days on
site = the estimated day of their last match; days without a match = days on site minus matches played. Same
player base and windows as the main analysis (2015-19 v 2023-24).
- Days at Masters events without a match: about 13 a season in 2015-19 and 17 in 2023-24 (about 29% more).
- For comparison, Masters matches went from 13.7 to 15.2 (about 11% more).
- Limits: arrival and practice days before an event are not counted (lower bound); real schedules vary by
  event and weather; a player who loses may stay for doubles or leave a day later. The 2025 expansion of
  Canada and Cincinnati to 12 days falls after the data ends. See `outputs/days_on_site.csv`.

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
- `outputs/days_on_site.csv` and `outputs/charts/chart_days_on_site.png`: estimated Masters days on site, and days without a match, per top-20 player (follow-up)

## Reproduce it
```bash
git clone https://github.com/farhadGithub/tennis-atp-data.git
pip install -r requirements.txt
python src/analysis.py --data tennis-atp-data/data/raw
python src/days_on_site.py --data tennis-atp-data/data/raw
```

