# 49ers 32, Seahawks 29: a foundations-of-statistics game breakdown

**Workshop 2 · Wednesday, Oct. 14, 2026 · Sport: football (NFL 2026 Week 5, Oct. 11 at Lumen Field) · Tool: Excel or Google Sheets**

Seattle was a 3-point home favorite and lost 32–29. **Seattle gained more passing yards and scored on more drives, so why did it lose?** Groups use the box score from that game to build charts and test a one-sentence explanation of the result.

## What you'll learn

| Concept | Mission |
| --- | --- |
| A game as a time series: lead changes, the biggest swing | 1 |
| Totals vs. rates: completion %, sack rate, yards per play | 2 |
| Mean vs. median, and meeting an outlier | 3 |
| Correlation, small samples, correlation vs. causation | 4 |
| Standard deviation and consistency | 5 |

## Run it

Follow `activity_guide.md`: it has every mission, the discussion questions, and an answer key for officers. The slides from the meeting are in `slides/`.

## The data

| File | One row = |
| --- | --- |
| `players.csv` | One player's offensive line (passing, rushing, receiving, fumbles) |
| `scoring_plays.csv` | One scoring play, with the running score and game clock |
| `quarter_scores.csv` | One team's points by quarter |
| `team_summary.csv` | One team's totals, derived from the player rows |

**Source:** the Pro-Football-Reference box score for SF @ SEA, Oct. 11, 2026. Each team's receiving totals were checked against its QB's passing totals, and the scoring plays against the official score. See the data notes at the end of the activity guide.

## What we found

Seattle reached scoring range more often (7 scores to 5) but settled for **five field goals**, took **five sacks** (a 14.7% sack rate vs. SF's 9.4%), and gave up a **defensive touchdown** with 13 seconds left in the first half. San Francisco was more efficient per play (4.80 yards vs. 4.18) and finished its drives. Mike Evans (113 yards) and Jaxon Smith-Njigba (102) each accounted for over half their team's receiving yards, which is why the mean receiving yards sits far above the median.
