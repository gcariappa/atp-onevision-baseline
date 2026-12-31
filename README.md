# Less overplay, bigger matchups: where the Tour starts from

OneVision, the ATP's reform plan for 2028, aims to cut overplay and give fans more matches between the top players
at the biggest events. I used public match data from 2015 to 2024 to measure where the Tour stands on both before
anything changes.

**[Read the 3-page report (PDF)](outputs/onevision_one_pager.pdf)** · [Full findings and method](docs/details.md)

## Four takeaways
I compare 2015-19 with 2023-24, after the Masters expansion. All nine Masters events were held in both periods.
The charts also show 2020-22, but I don't use those years as a baseline because of COVID and because Shanghai
wasn't held.

### 1. Top players' extra matches come from entering more events, not from bigger draws
Top-20 players played about 43 tour-level matches a season in 2023-24, up from 40 in 2015-19. They entered more
Masters events (6.6 a season, up from 5.5) but played about as many matches at each one (2.8, against 2.7). Bigger
draws didn't add matches for them, because the top 32 seeds skip the first round. The events do run longer, though,
so they can spend more days on site.

<p>
<img src="outputs/charts/chart_1.png" width="49%" alt="Tour-level matches per top-20 player">
<img src="outputs/charts/chart_7.png" width="49%" alt="Masters events entered per top-20 player">
</p>

### 2. Top-v-top matchups are back to earlier levels; top-10 finals are not
There were about 8 matches between top-20 players per Masters event in both periods, after a dip to about 6 in
2021-22. Finals look different: 33% of Masters finals in 2023-24 were between two top-10 players, against 60% in
2015-19. Some of that is likely the end of the Big Four era.

<p>
<img src="outputs/charts/chart_3.png" width="49%" alt="Top-20 v top-20 matchups per Masters event">
<img src="outputs/charts/chart_4.png" width="49%" alt="Marquee Masters finals">
</p>

### 3. Most of the expansion's extra places went to players ranked below the top 20
Players ranked 51-100 took about 25 main-draw places per Masters event in 2023-24, against 18 in 2015-19. That is
about 42% more.

<p><img src="outputs/charts/chart_2.png" width="49%" alt="Masters places for players ranked 51-100"></p>

### 4. What changes in 2028, and what can be tested now
The ATP announced these changes in December 2026:
- Skipping a Masters event will cost ranking points, because 250 and 500 results can no longer stand in for it.
- Only a limited number of 250 results will count towards top players' rankings.
- Deep runs at big events will earn more ranking points.
- Each tournament category gets its own weeks in the calendar.
- Saudi Arabia will host a 10th Masters event.
- Total player compensation will be $350m+, with a $50m bonus pool and a $25m year-end bonus for players who enter enough events.

The cap on 250 results can be tested now. I haven't seen a confirmed number, so I replayed 2023-24 with a cap of
2, 3 or 4:

| Cap | Top-20 players over the cap | Matches that would stop earning points, per player a season |
|---|---|---|
| 2 | 51% | 2.0 |
| 3 | 34% | 1.0 |
| 4 | 18% | 0.5 |

On these numbers the cap alone would affect 1-5% of a top-20 player's 43 matches. Masters events and Grand Slams
make up about 25 of the 43, and 250s about 7. This assumes players keep the same schedule, which they may not. The
full table is in `outputs/cap_test_250.csv`.

Two questions have to wait for 2028: whether players actually enter fewer events, and whether players ranked 51-100
keep their extra Masters places.

## Follow-up: days off that aren't really days off
Match counts miss the time players spend at a tournament between matches. Two of the nine Masters events ran about
12 days before 2023, five did in 2023-24, and seven have since 2025. I estimate that top-20 players spent about 17
days a season at Masters events without a match in 2023-24, against 13 in 2015-19 (about 29% more). Their Masters
matches rose about 11%.

The data has no match dates, so I worked this out from the round each player reached. Days before an event starts
aren't counted. [How the estimate works](docs/details.md#days-on-site-follow-up).

<p><img src="outputs/charts/chart_days_on_site.png" width="60%" alt="Masters days on site without a match per top-20 player"></p>

## Real-world context
- Individual seasons can swing a lot. Djokovic missed four Masters events in 2022, two of them because he couldn't
  enter the US unvaccinated, and five in 2024, including after knee surgery. Nadal played none in 2023 because of
  his hip.
- The rules already push top players to enter. Under the 2026 rulebook, top-30 players have to play every mandatory
  Masters event they're accepted into, plus four ATP 500s. Monte Carlo isn't mandatory and counts towards the 500s.
  Each mandatory Masters they miss can cut their share of a $21.5m bonus pool by 25%.
- Djokovic alone reached 8 of the 9 Masters finals in 2015. More recently, some finalists were still climbing:
  Alcaraz won Miami in 2022 ranked 16. Rankings at the time may understate how big some of these finals were.

Sources and the full list of absences are on [the detail page](docs/details.md#real-world-context-full-with-sources).

---
Data: Jeff Sackmann's ATP match data (CC BY-NC-SA 4.0), via the
[tennis-atp-data](https://github.com/farhadGithub/tennis-atp-data) mirror. Independent, non-commercial analysis;
not ATP data. The outputs here are shared under the same CC BY-NC-SA 4.0 licence.

Author: Gana Cariappa. Built with AI-assisted Python.
