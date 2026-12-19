# Fantasy football start/sit helper in Excel

**Workshop 3 · Wednesday, Oct. 21, 2026 · Sport: football (NFL 2026, Weeks 1–6) · Tool: Excel or Google Sheets**

Every fantasy manager faces the same question each week: **start the steady player or the boom-or-bust one?** In this workshop you build a start/sit tool in Excel from real 2026 fantasy points, then watch its answers flip as you change your strategy.

## What you'll learn

| Concept | Where in the workbook |
| --- | --- |
| Average, standard deviation, floor and ceiling | Mission 1, Players tab columns J–P |
| Conditional formatting: color scales and data bars | Mission 2 |
| `XLOOKUP` across tabs, building lookup keys | Mission 3, Players columns Q–S |
| A weighted score with locked (`$`) references | Mission 4, Players column U and the Start-Sit tab |
| Expected value vs. variance | Mission 5, the Dilemma Board |

## Run it

Open `workbooks/Fantasy_StartSit_STARTER.xlsx` in Excel, or upload it to Google Sheets. The **Start Here** tab walks through all five missions, and yellow cells are the ones you fill in. Row 2 (Jaxon Smith-Njigba) is done for you as a worked example.

`workbooks/Fantasy_StartSit_KEY.xlsx` has every formula filled in and the formatting applied.

## The data

| File | One row = |
| --- | --- |
| `data/players_weekly_ppr.csv` | A player: PPR fantasy points in each of Weeks 1–6 |
| `data/week7_schedule.csv` | A team's Week 7 opponent (or BYE) |
| `data/defense_vs_position.csv` | A defense vs. one position: PPR points allowed per game |
| `data/player_game_log.csv` | A player's raw box-score stats for one week |

The 51 players are the top 2026 PPR scorers through Week 6: 12 QBs, 16 RBs, 15 WRs and 8 TEs. Stats run through the Sunday games of Oct. 18; that week's Monday night game (WAS @ SF) isn't included.

**Source:** [nflverse](https://github.com/nflverse) weekly player stats and schedule. To rebuild, download the two files listed at the top of `scripts/build_data.py` into `raw/`, run `python build_data.py`, then `python build_workbook.py key x OUT.xlsx` (or `starter`).

## What we found

- **Steadiest player:** Aaron Jones (standard deviation 3.8 points). **Streakiest:** Tetairoa McMillan (16.0).
- **The strategy decides the answer.** On the Dilemma Board, switching from *Safe* (weights the floor) to *Boom* (weights the ceiling) flips all four steady-vs-streaky picks.
- **Matchups matter, if you trust them.** Jordan Love beats Jared Goff with matchups half-trusted, because Detroit's defense allows the most QB points (27.4 a game); ignore matchups and Goff wins. Six weeks is a small sample, so how much to trust it is a judgment call.

This is a teaching tool, not fantasy advice.

## Note on this version

The workbook was rebuilt in December 2026 from the same nflverse data. The player list follows the rule above, so a few rows may differ from the version shown in the meeting.
