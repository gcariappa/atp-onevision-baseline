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

## Follow-up: days off that aren't really days off
Match counts miss the time players spend at a tournament between matches. Before 2023, 2 of the 9 Masters events
ran about 12 days; 5 did in 2023-24, and 7 from 2025. Estimating each player's days on site from the round they
reached, **top-20 players spent about 17 days a season at Masters events without a match in 2023-24, against 13
in 2015-19 (+29%)**, while their Masters matches rose 11%. These are lower bounds: days before an event starts are
not counted. [How the estimate works](docs/details.md#days-on-site-follow-up).

<p><img src="outputs/charts/chart_days_on_site.png" width="60%" alt="Masters days on site without a match per top-20 player"></p>

## Real-world context behind the numbers
Numbers like these never sit in a vacuum, so here is what I kept in mind while reading them.

- I compare 2015-19 with 2023-24 throughout. All nine Masters events were held in 2015-19, so Shanghai's absence
  from 2020-22 doesn't affect the comparison. I show 2020-22 in the charts but don't use it as a baseline.
- Individual seasons can swing a lot. In 2022, Djokovic missed four Masters events because he couldn't enter the
  US unvaccinated, and Shanghai wasn't held. Nadal played no Masters events in 2023 because of his hip, and
  Djokovic missed five in 2024 after knee surgery.
- The rules already encourage top players to enter. Under the 2026 rulebook, top-30 players have to play every
  Masters event they're accepted into, plus four ATP 500s, and each Masters event they miss cuts their share of
  a $21.5m bonus pool by 25%.
- Part of the drop in marquee finals is likely the end of the Big Four era. Djokovic reached 8 of the 9 Masters
  finals in 2015. More recently, some finalists were still climbing the rankings, such as Alcaraz, who won Miami
  in 2022 ranked 16. Finalists ranked outside the top 10 rose from 23% to 33%, so ranking at the time may
  understate how big some of these finals were.

Sources and the full list of top players' absences are in [the detail page](docs/details.md#real-world-context-full-with-sources).

---
Data: Jeff Sackmann's ATP match data (CC BY-NC-SA 4.0), via the
[tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror. Independent, non-commercial analysis;
not ATP data. The outputs here are shared under the same CC BY-NC-SA 4.0 licence.

Author: Gana Cariappa.
