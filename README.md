# Less overplay, bigger matchups: where the Tour starts from

OneVision, the ATP's reform plan for 2028, aims to cut overplay and to give fans more of the top players
facing each other at the biggest events. Before 2028 changes anything, I measured where the Tour stands on both,
using public match data from 2015 to 2024.

**[Read the 3-page report (PDF)](outputs/onevision_one_pager.pdf)** · [Full findings and method](docs/details.md)

## Four takeaways

### 1. Top players are playing more because they enter more events, not because draws got bigger
All comparisons use the same windows: 2015-19 (before COVID, all nine Masters held) against 2023-24 (after the expansion).
Top-20 players' tour-level matches rose from 40 to 43 a season. They entered more Masters events (5.5 to 6.6 a season)
but played no more matches per event (2.7 to 2.8). Bigger Masters draws added about 0.1 of a match per event.

<p>
<img src="outputs/charts/chart_1.png" width="49%" alt="Tour-level matches per top-20 player">
<img src="outputs/charts/chart_7.png" width="49%" alt="Masters events entered per top-20 player">
</p>

### 2. Top-v-top matchups have recovered, but marquee finals have not
Top-20 v top-20 matchups per Masters event are back to pre-COVID levels (8 in both periods), after dipping to 6 in 2021-22.
Finals are where fans lost out: 33% of Masters finals in 2023-24 were top-10 v top-10, against 60% in 2015-19, partly
because the Big Four era ended.

<p>
<img src="outputs/charts/chart_3.png" width="49%" alt="Top-20 v top-20 matchups per Masters event">
<img src="outputs/charts/chart_4.png" width="49%" alt="Marquee Masters finals">
</p>

### 3. The 2023 Masters expansion mainly helped players ranked below the top 20
Players ranked 51-100 took 26 main-draw places per Masters event in 2023 and 24 in 2024, an average of 25,
against 18 a year in 2015-19. That is about 42% more.

<p><img src="outputs/charts/chart_2.png" width="49%" alt="Masters places for players ranked 51-100"></p>

### 4. What changes in 2028, and what can be tested now
**What OneVision changes from 2028** (as announced by the ATP in December 2026):
- Skipping a Masters event will cost ranking points outright: 250 and 500 results can no longer stand in for it.
- Only a limited number of 250 results will count towards top players' rankings.
- Deep runs at big events will earn more ranking points.
- Each tournament category gets its own dedicated weeks in the calendar.
- A 10th Masters event, in Saudi Arabia.
- More money for players: $350m+ in total compensation, a $50m bonus pool and a $25m year-end bonus that requires taking part in enough events.

**What I tested now.** Today a top player can count every 250 result. From 2028 only some will count, so extra
250s add matches without adding ranking points. Replaying 2023-24 with a cap of 2, 3 or 4 counting 250 results:

| Cap | Top-20 players over the cap | Matches that would stop earning points, per player a season |
|---|---|---|
| 2 | 51% | 2.0 |
| 3 | 34% | 1.0 |
| 4 | 18% | 0.5 |

Top-20 players play about 43 tour-level matches a season, so the cap on its own touches only 1-5% of their load.
The bigger lever is Masters participation, which the bonus rules reward. Full table: `outputs/cap_test_250.csv`.

**What has to wait for 2028.** Whether players actually enter fewer events, and whether players ranked 51-100 keep
their extra Masters places.

## Follow-up: days on site, not just matches
Match counts miss time at a tournament. Before 2023, 2 of the 9 Masters events ran about 12 days; Madrid, Rome
and Shanghai joined them in 2023, and Canada and Cincinnati in 2025, so 7 of 9 now do. Estimating each player's days on site from the round they reached, top-20 players spent about
**32 days a season at Masters events in 2023-24, against 27 in 2015-19 (+20%)**, for 1.5 more matches (+11%).
Each Masters match now comes with about 2.1 days on site, against 2.0. The 12-day events entered rose from 45
to 57 scheduled days a season. These are lower bounds: days before an event starts are not counted.
[How the estimate works](docs/details.md#days-on-site-follow-up).
A check on 2025-26 from public draws (top-16 seeds, so a slightly different measure) shows days per Masters
event still rising: 5.4 (2015-19), 5.9 (2023-24), 6.2 (2025-26).

<p><img src="outputs/charts/chart_9.png" width="60%" alt="Masters days on site v matches per top-20 player"></p>

## Real-world context behind the numbers
- **2022 was unusual.** Djokovic missed four Masters events (unable to enter the US unvaccinated) and Shanghai
  was not held, which makes the 2022-23 jump look bigger.
- **Injuries shape the averages.** Nadal played no Masters events in 2023 (hip); Djokovic missed five in 2024
  (knee surgery).
- **The rules push top players to enter.** Under the 2026 rulebook, top-30 players must play every Masters event
  they are accepted into, plus four ATP 500s. Each Masters event missed cuts their share of a $21.5m bonus pool
  by 25%.
- **Marquee finals are partly an era effect.** 2015 was the Big Four's peak (Djokovic reached 8 of 9 Masters finals). Later, rising players were still climbing the rankings: Alcaraz won Miami 2022 ranked 16, Rune won Paris 2022 ranked 18. Finalists ranked outside the top 10 rose from 23% (2015-19) to 33% (2023-24), so ranking at the time understates star power.
- **One baseline, no cherry-picking.** 2015-19 had all nine Masters events, so Shanghai's 2020-22 absence does not
  drive any comparison. 2020-22 is shown in the charts but never used as a baseline.

Sources and the full list of top players' absences are in [the detail page](docs/details.md#real-world-context-full-with-sources).

---
Data: Jeff Sackmann's ATP match data (CC BY-NC-SA 4.0), via the
[tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror. Independent, non-commercial analysis;
not ATP data. The outputs here are shared under the same CC BY-NC-SA 4.0 licence.

Author: Gana Cariappa.
