# Less overplay, bigger matchups: where the Tour starts from

OneVision, the ATP's reform plan for 2028, aims to cut overplay and to give fans more of the top players
facing each other at the biggest events. Before 2028 changes anything, I measured where the Tour stands on both,
using public match data from 2015 to 2024.

**[Read the 3-page report (PDF)](outputs/onevision_one_pager.pdf)** · [Full findings and method](docs/details.md)

## Four takeaways
I compare two windows throughout: 2015-19, before COVID and with all nine Masters events held, and 2023-24, after
the Masters expansion.

### 1. Top players' extra matches come from entering more events, not from bigger draws
Top-20 players played about 43 tour-level matches a season in 2023-24, against 40 in 2015-19. They entered more
Masters events (6.6 a season, against 5.5), but played about the same number of matches at each one (2.8, against
2.7). The bigger draws didn't add matches for them: in a 96-player draw, the top 32 seeds get a bye through the
first round, so the extra round is played by lower-ranked players. At Madrid, Rome and Shanghai, top-20 players
played about 2.7 matches per event before 2023 and 2.8 after, much as at the events that didn't change.
The bye doesn't shorten the event, though: the tournament still runs about 12 days, so top players can spend more
days on site for the same number of matches (see the follow-up below).

<p>
<img src="outputs/charts/chart_1.png" width="49%" alt="Tour-level matches per top-20 player">
<img src="outputs/charts/chart_7.png" width="49%" alt="Masters events entered per top-20 player">
</p>

### 2. Top-v-top matchups are back to earlier levels; top-10 finals are not
Top-20 v top-20 matches per Masters event were about 8 in both periods, after dipping to about 6 in 2021-22.
Finals look different: 33% of Masters finals in 2023-24 were between two top-10 players, against 60% in 2015-19.
Some of that is likely the end of the Big Four era (see the context below).

<p>
<img src="outputs/charts/chart_3.png" width="49%" alt="Top-20 v top-20 matchups per Masters event">
<img src="outputs/charts/chart_4.png" width="49%" alt="Marquee Masters finals">
</p>

### 3. Most of the expansion's extra places went to players ranked below the top 20
Players ranked 51-100 took 26 main-draw places per Masters event in 2023 and 24 in 2024, an average of 25,
against 18 a year in 2015-19, about 42% more.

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
250s would add matches without adding ranking points. The exact cap hasn't been confirmed, so I replayed 2023-24
with a cap of 2, 3 or 4 counting 250 results:

| Cap | Top-20 players over the cap | Matches that would stop earning points, per player a season |
|---|---|---|
| 2 | 51% | 2.0 |
| 3 | 34% | 1.0 |
| 4 | 18% | 0.5 |

Top-20 players play about 43 tour-level matches a season, so on these numbers the cap alone would affect 1-5% of
their matches. Most of their load sits in Masters events, which top-30 players are already required to play. This
assumes players keep the same schedule; they may change it once the rule is in place. Full table:
`outputs/cap_test_250.csv`.

**What has to wait for 2028.** Whether players actually enter fewer events, and whether players ranked 51-100 keep
their extra Masters places.

## Follow-up: days off that aren't really days off
Match counts don't capture the time players spend at a tournament between matches. Before 2023, 2 of the 9
Masters events ran about 12 days; 5 did in 2023-24, and 7 from 2025. Estimating each player's days on site from
the round they reached, top-20 players spent about 17 days a season at Masters events without a match in
2023-24, against 13 in 2015-19 (about 29% more), while their Masters matches rose about 11%. The data has no match
dates, so these are estimates, and days before an event starts aren't counted.
[How the estimate works](docs/details.md#days-on-site-follow-up).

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
