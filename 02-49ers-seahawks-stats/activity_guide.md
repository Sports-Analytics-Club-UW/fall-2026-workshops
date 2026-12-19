# 49ers 32, Seahawks 29: A Foundations-of-Stats Game Breakdown
**UW Sports Analytics Club · Week 5 (Oct 11, 2026, Lumen Field)**

**Format:** 45–60 min, pairs or groups of 3. Excel or Google Sheets only.

**Concepts covered:** rates vs. totals, mean vs. median, outliers, standard deviation, correlation, and "does the stat explain the result?"

---

## The data (3 files + 1 derived)

| File | One row = | Use it for |
|---|---|---|
| `players.csv` | one player's offensive line | passing, rushing, receiving, fumbles |
| `scoring_plays.csv` | one scoring play | game flow, running score, lead changes |
| `quarter_scores.csv` | one team | points by quarter |
| `team_summary.csv` | one team | totals **derived from the player rows** (see Data notes) |

**Game context for the opener:** The 49ers came in 4–0 and the Seahawks 3–1. Seattle was a **3-point home favorite** and the over/under was **46.5** (DraftKings, per FOX Sports). Final: **SF 32, SEA 29.** That's an upset, and the 61 total points went well over the line.

---

## Warm-up (5 min): Make a prediction before looking

Ask the room: *"Seattle lost. Who do you think gained more yards? Who turned it over more?"* Get a show of hands, then use the data to reveal the answers.

---

## Mission 1: Build the game-flow chart (10 min)
**File:** `scoring_plays.csv` · **Chart:** line chart (or step chart)

1. Put `game_minutes_elapsed` on the X-axis. Plot `sf_score` and `sea_score` as two lines.
2. Add a column called `margin`, defined as `sea_score - sf_score`. Chart it as a bar or line chart, with a horizontal line at 0.

**Discover:**
- How many times did the lead change? How many ties were there?
- What was the largest lead either team had?
- Find the play at 0:13 of the 2nd quarter. What kind of score was it, and why might it be the biggest swing of the game?

**Stat idea:** A single game is a *time series*. The final score hides how the game actually unfolded.

---

## Mission 2: Totals vs. rates (10 min)
**Files:** `team_summary.csv`, `players.csv`

Compute these for each team:

| Stat | Formula |
|---|---|
| Completion % | `pass_cmp / pass_att` |
| Sack rate | `times_sacked / (pass_att + times_sacked)` |
| Yards per carry | `rush_yds / rush_att` |
| Yards per play | `total_yds / offensive_plays` |

**Chart:** clustered bar chart, SF vs. SEA, one cluster per rate.

**Discover:**
- Darnold threw for *more* gross yards than Purdy. Who had the better day once you subtract sack yardage?
- Seattle ran *more* plays than SF. Did that turn into more yards?
- **Big question:** Why compare rates instead of totals?

---

## Mission 3: Mean vs. median, and meeting an outlier (10 min)
**File:** `players.csv`. Filter to players with `targets > 0`.

1. For each team, find the **mean** and **median** of `rec_yds`, using `AVERAGE` and `MEDIAN`.
2. Make a bar chart of `rec_yds` by player, colored by team.
3. Compute each team's top receiver's share of team receiving yards.

**Discover:**
- Why is the mean so much bigger than the median? Which player causes that?
- If you were describing a "typical" 49ers pass-catcher in this game, which number would you use?
- How dependent was each offense on one receiver?

---

## Mission 4: Efficiency and the scatter plot (10 min)
**File:** `players.csv` (`targets > 0`)

1. Make a scatter plot with X = `targets` and Y = `rec_yds`. Label the points.
2. Use `=CORREL(targets_range, rec_yds_range)`.
3. Add a column `yds_per_target = rec_yds / targets`.

**Discover:**
- Is the relationship strong? Remove the top two receivers and recompute. Does the correlation change?
- Who was most efficient per target? Should we trust that with only 1–3 targets? (This is the **small sample size** lesson.)
- Does more targets *cause* more yards, or do the best receivers get more targets? (This is **correlation vs. causation**.)

---

## Mission 5: Consistency and standard deviation (5–10 min)
**File:** `scoring_plays.csv`. Filter `score_type = Field Goal`.

1. Jason Myers made **5 field goals**. Find the mean and the `STDEV.S` of his distances.
2. Compute how many of Seattle's 29 points came from field goals vs. touchdowns.

**Discover:**
- Seattle scored on 7 drives and still lost. What does that tell you about **red-zone finishing**?
- What does a *small* standard deviation say about Myers's kicks?

---

## Wrap-up (5 min): Explain the result in one sentence

Each group writes one sentence: **"The 49ers won because ______, and here's the stat that proves it."** Read a few aloud. Push back on any sentence that uses a total where a rate would be fairer.

**Stretch for experienced members:** Turnovers were close (SF 3, SEA 4). Build a "points off turnovers" column by hand from the scoring plays, or argue for which single play mattered most.

---

## Answer key (for officers)

| Question | Answer |
|---|---|
| Lead changes / ties | **4 lead changes**, **2 ties** (7–7, 29–29) |
| Largest lead | **8 points**, SF 21–13 at halftime |
| 0:13, Q2 play | Defensive TD: Gracen Halton recovered a Seattle fumble in the end zone. Seattle was driving before the half and could have cut the lead to ~3. Instead SF went up 8. |
| Gross pass yds | SEA 195, SF 189 |
| Sacks | SEA 5 for −33, SF 3 for −14 |
| Net pass yds | **SF 175, SEA 162** |
| Completion % | SF 65.5%, SEA 62.1% |
| Sack rate | SF 9.4%, **SEA 14.7%** |
| Yards per carry | SF 3.92, SEA 3.42 |
| Total yds / plays / YPP | SF 269 / 56 / **4.80**; SEA 251 / 60 / **4.18** |
| Rec yds mean / median | SF 27.0 / **15**; SEA 27.9 / **20** |
| Outliers | Mike Evans 113 yds (59.8% of SF rec yds); Jaxon Smith-Njigba 102 yds (52.3% of SEA) |
| CORREL(targets, rec_yds) | **0.93** (n = 14). Without Evans & JSN: **0.89** |
| Best yds/target, ≥4 tgts | JSN 12.75, Evans 11.3 |
| Myers FGs | 49, 50, 43, 48, 40 → mean **46.0**, STDEV.S **4.30** |
| SEA scoring | 5 FG (15) + 2 TD (14) = 29. SF: 4 TD (incl. a 2-pt conversion) + 1 FG = 32 |
| Turnovers | SF 3 (1 INT, 2 FL), SEA 4 (2 INT, 2 FL) |

**The story in one line:** Seattle moved the ball into scoring range more often (7 scores to 5), but it settled for 5 field goals, took 5 sacks, and gave up a defensive TD right before halftime. SF was slightly more efficient per play and finished drives.

---

## Data notes (read before presenting)

- Player stats and every scoring play come directly from the **Pro-Football-Reference box score** (pulled Oct 12, 2026).
- **Every number was cross-checked.** Each team's receptions and receiving yards sum exactly to its QB's completions and passing yards. The scoring plays sum to the official quarter and final scores. The running score is consistent after every play.
- `team_summary.csv` is **computed from the player rows**, using standard NFL definitions (net pass yds = gross − sack yds; offensive plays = pass att + sacks + rush att). PFR's own team-stats table (first downs, penalties, 3rd-down rate, time of possession) didn't load in the scrape, so it's **not** included. Spot-check those numbers on the page before adding them.
- The player table only lists players with offensive stats. Defensive, kicking, and return stats aren't in the CSVs.
- Targets sum to 27 per team vs. 29 attempts. The other 2 are throwaways or spikes with no intended receiver, which is normal.
- Pregame odds come from FOX Sports (DraftKings line). Lines vary by book.
