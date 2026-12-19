import sys, nbformat as nbf
MODE = sys.argv[1]  # 'starter' or 'key'
OUT = sys.argv[2]
KEY = MODE == 'key'
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s): C.append(nbf.v4.new_code_cell(s))
def yt(starter, key): code(key if KEY else starter)

md("""# Grade the NBA's biggest offseason trades
**UW Sports Analytics Club** · Intro to Jupyter + pandas

Two of this summer's biggest trades:
- **Giannis to Miami:** the Heat got Giannis Antetokounmpo and Bobby Portis. The Bucks got Tyler Herro, Kel'el Ware, Jaime Jaquez Jr., Kasparas Jakučionis, the No. 13 pick (Nate Ament) and future picks.
- **Brown for George:** the 76ers got Jaylen Brown. The Celtics got Paul George and draft picks.

Tonight you'll grade both trades using last season's stats, then see why one week of this season can't change your grade much.

**How a notebook works:** click a gray code cell and press **Shift + Enter** to run it. The result appears right under it. Run cells **in order, top to bottom**. Cells marked **YOUR TURN** have blanks (`___`) for you to fill in.""")

md("""## Setup
Before running anything, upload the three CSV files:
1. Click the **folder icon** on the left sidebar of Colab.
2. Drag in `nba_2025_26.csv`, `nba_2026_27_week1.csv` and `trades.csv`.
3. Wait until all three appear in the list, then run Cell 1.""")
code("""# Cell 1: load the tools
import pandas as pd                # pandas = Excel for Python: tables you control with code
import matplotlib.pyplot as plt    # matplotlib = charts
pd.set_option('display.max_columns', 30)
print("Tools loaded")""")
code("""# Cell 2: load the data
last = pd.read_csv('nba_2025_26.csv')          # every player's full 2025-26 season
week1 = pd.read_csv('nba_2026_27_week1.csv')   # this season so far (Oct. 20-25, 2026)
trades = pd.read_csv('trades.csv')             # who moved in the two trades
print("Loaded", len(last), "players from last season and", len(week1), "from this season")""")

md("""## Mission 1: Look at the data
A **DataFrame** is a table: rows are players, columns are stats. These are season **totals**, not per-game numbers. `minutes` is total minutes played all season.""")
code("""# Cell 3: show the first 5 rows
last.head()""")
code("""# Cell 4: how big is the table? (rows, columns)
last.shape""")

md("""## Mission 2: Filter and sort
**Filter** = keep only the rows that match a rule. **Sort** = put rows in order.""")
code("""# Cell 5: filter, only Milwaukee's players last season
last[last['team'] == 'MIL']""")
code("""# Cell 6: sort, top 10 scorers last season
last.sort_values('points', ascending=False).head(10)""")
md("""### YOUR TURN (Cell 7)
Who scored the most for **Miami** last season? Fill in the team abbreviation and the column to sort by.""")
yt("""# Cell 7: YOUR TURN
last[last['team'] == '___'].sort_values('___', ascending=False).head(5)""",
"""# Cell 7: YOUR TURN
last[last['team'] == 'MIA'].sort_values('points', ascending=False).head(5)""")

md("""## Mission 3: Fair stats
Totals reward players who play a lot. To compare players fairly we use two rates:
- **Points per 36 minutes:** how many points a player scores in 36 minutes of floor time (about a starter's night). It answers "how productive is he *when he plays*?"
- **True shooting % (TS%):** scoring efficiency that counts 2s, 3s and free throws. League average for regular players last season was about **58.6%**. Above 60% is very good.""")
code("""# Cell 8: points per 36 minutes
last['pts_per36'] = last['points'] / last['minutes'] * 36
last[['player', 'team', 'minutes', 'points', 'pts_per36']].head()""")
code("""# Cell 9: true shooting %
last['ts_pct'] = last['points'] / (2 * (last['fga'] + 0.44 * last['fta']))
last[['player', 'team', 'points', 'fga', 'fta', 'ts_pct']].head()""")
code("""# Cell 10: best scorers per 36, among players with 1,000+ minutes
regulars = last[last['minutes'] >= 1000]
regulars.sort_values('pts_per36', ascending=False).head(10)[['player', 'team', 'age', 'games', 'minutes', 'pts_per36', 'ts_pct']]""")
md("""### YOUR TURN (Cell 11)
Who were the **most efficient** scorers among regulars? Sort `regulars` by true shooting %.""")
yt("""# Cell 11: YOUR TURN
regulars.sort_values('___', ascending=False).head(10)[['player', 'team', 'minutes', 'pts_per36', 'ts_pct']]""",
"""# Cell 11: YOUR TURN
regulars.sort_values('ts_pct', ascending=False).head(10)[['player', 'team', 'minutes', 'pts_per36', 'ts_pct']]""")

md("""## Mission 4: The trades
`win_shares` estimates how many team wins a player produced last season. `salary_2026_27` is what he's paid this season. Dividing them shows **value**: wins per $10 million of salary.""")
code("""# Cell 12: the two trades
trades""")
code("""# Cell 13: attach last season's stats to every traded player
trade_players = trades.merge(last, on='player', how='left')
trade_players['ws_per_10m'] = trade_players['win_shares'] / (trade_players['salary_2026_27'] / 10_000_000)
trade_players[['trade', 'player', 'to_team', 'age', 'games', 'pts_per36', 'ts_pct', 'win_shares', 'salary_2026_27', 'ws_per_10m']]""")
md("""### YOUR TURN (Cell 14)
Add up what each team **received** in each trade. `groupby` puts the rows into groups (one per trade and team), then you choose how to combine each group.""")
yt("""# Cell 14: YOUR TURN
trade_players.groupby(['trade', 'to_team'])[['salary_2026_27', 'win_shares']].___()""",
"""# Cell 14: YOUR TURN
trade_players.groupby(['trade', 'to_team'])[['salary_2026_27', 'win_shares']].sum()""")

md("""## Mission 5: Does week 1 change anything?
The season started Oct. 20. Most players have played **3 or 4 games**. Let's see what those games say.""")
code("""# Cell 15: same fair stats for this season so far
week1['pts_per36'] = week1['points'] / week1['minutes'] * 36
week1['ts_pct'] = week1['points'] / (2 * (week1['fga'] + 0.44 * week1['fta']))
early = trades.merge(week1, on='player', how='left')
early[['trade', 'player', 'to_team', 'games', 'minutes', 'points', 'pts_per36', 'ts_pct']]""")
code("""# Cell 16: chart, last season vs. week 1 (points per 36)
compare = trade_players[['player', 'pts_per36']].merge(early[['player', 'pts_per36']], on='player', suffixes=('_last_season', '_week1'))
compare.set_index('player').plot.barh(figsize=(9, 6))
plt.xlabel('Points per 36 minutes')
plt.title('Traded players: last season vs. first week')
plt.show()""")
code("""# Cell 17: the 'best shooters' of week 1, no filter
week1.sort_values('ts_pct', ascending=False).head(5)[['player', 'team', 'games', 'minutes', 'points', 'ts_pct']]""")
md("""### YOUR TURN (Cell 18)
That list is full of players who barely played. Keep only players with **60+ minutes**, then sort by TS% again.""")
yt("""# Cell 18: YOUR TURN
week1[week1['minutes'] >= ___].sort_values('ts_pct', ascending=False).head(5)[['player', 'team', 'games', 'minutes', 'points', 'ts_pct']]""",
"""# Cell 18: YOUR TURN
week1[week1['minutes'] >= 60].sort_values('ts_pct', ascending=False).head(5)[['player', 'team', 'games', 'minutes', 'points', 'ts_pct']]""")

md("""## Grade the trades
Double-click this cell and write a grade (A to F) for each team, plus one stat that backs it up.

| Trade | Team | Grade | The stat that proves it |
|---|---|---|---|
| Giannis to Miami | Heat | | |
| Giannis to Miami | Bucks | | |
| Brown for George | 76ers | | |
| Brown for George | Celtics | | |

Things to weigh: production per 36, efficiency (TS%), availability (games), age, value (wins per $10M), and what the stats can't see (draft picks, fit, injuries).""")

nb['cells'] = C
nb['metadata'] = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}
nbf.write(nb, OUT)
print('wrote', OUT)
