import sys, nbformat as nbf
MODE, OUT = sys.argv[1], sys.argv[2]
KEY = MODE == 'key'
nb = nbf.v4.new_notebook(); C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s): C.append(nbf.v4.new_code_cell(s))
def yt(starter, key): code(key if KEY else starter)

md("""# Who replaces Van Dijk? Soccer player archetypes with clustering
**UW Sports Analytics Club** · Premier League 2025–26

**The question:** Virgil van Dijk played every minute of Liverpool's season, but he turned 35 this summer. **If Liverpool had to replace him, who in the Premier League plays the most like him, and who's young enough to be the long-term answer?**

To answer it, you'll let the computer sort 315 players into **archetypes** (types of player) using only their stats, then measure which players are closest to Van Dijk.

**How a notebook works:** click a gray code cell and press **Shift + Enter**. Run cells **in order, top to bottom**. Cells marked **YOUR TURN** have blanks (`___`) to fill in.""")
md("""## Setup
1. Click the **folder icon** on the left sidebar.
2. Drag in `epl_2025_26_players.csv` and wait until it appears.
3. Run Cell 1.""")
code("""# Cell 1: load the tools
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler   # puts every stat on the same scale
from sklearn.cluster import KMeans                 # the clustering algorithm
pd.set_option('display.max_columns', 30)
pd.set_option('display.precision', 2)
print("Tools loaded")""")
code("""# Cell 2: load the data
players_all = pd.read_csv('epl_2025_26_players.csv')
print("Loaded", len(players_all), "players")""")

md("""## Mission 1: Meet your data
One row is one player's whole 2025–26 Premier League season. Stats are **totals**:
- `xg` (expected goals): how many goals his shots *should* have produced, based on shot quality
- `xa` (expected assists): the same idea for passes that led to shots
- `tackles`, `cbi` (clearances, blocks and interceptions), `recoveries` (winning back a loose ball)""")
code("""# Cell 3: first 5 rows (sorted by minutes played)
players_all.head()""")
code("""# Cell 4: rows, columns
players_all.shape""")
code("""# Cell 5: how many players at each position?
players_all['position'].value_counts()""")

md("""## Mission 2: Make it fair
Two problems: goalkeepers play a different sport, and a player with 90 minutes can look amazing by luck. So we keep **outfield players with 900+ minutes** (ten full games), then turn totals into **per 90 minutes**, the soccer version of per 36.""")
code("""# Cell 6: keep outfield players with 900+ minutes
players = players_all[(players_all['position'] != 'GK') & (players_all['minutes'] >= 900)].copy()
print(len(players), "players left")""")
code("""# Cell 7: per-90 stats
players['xg_per90'] = players['xg'] / players['minutes'] * 90
players['xa_per90'] = players['xa'] / players['minutes'] * 90
players['tackles_per90'] = players['tackles'] / players['minutes'] * 90
players['cbi_per90'] = players['cbi'] / players['minutes'] * 90
players['recoveries_per90'] = players['recoveries'] / players['minutes'] * 90
features = ['xg_per90', 'xa_per90', 'tackles_per90', 'cbi_per90', 'recoveries_per90']
players[players['player'] == 'Virgil van Dijk'][['player', 'team', 'age', 'minutes'] + features]""")
md("""### YOUR TURN (Cell 8)
Who makes the most clearances, blocks and interceptions per 90? Fill in the column name.""")
yt("""# Cell 8: YOUR TURN
players.sort_values('___', ascending=False).head(5)[['player', 'team', 'position', 'cbi_per90']]""",
"""# Cell 8: YOUR TURN
players.sort_values('cbi_per90', ascending=False).head(5)[['player', 'team', 'position', 'cbi_per90']]""")

md("""## Mission 3: Put every stat on the same scale
A center back makes about 7 clearances per 90 but only 0.06 expected goals. If we compared raw numbers, clearances would drown out everything else. So we convert each stat to a **z-score**: how many **standard deviations** above (+) or below (−) the average player. Same standard deviation from the 49ers–Seahawks workshop.""")
code("""# Cell 9: z-scores for every player
z = pd.DataFrame(StandardScaler().fit_transform(players[features]), columns=features, index=players.index)
z[players['player'] == 'Virgil van Dijk']""")

md("""## Mission 4: Let the computer find the archetypes
**K-means clustering** sorts players into a number of groups you choose (we'll use 5). It puts players with similar z-scores in the same group, without being told anyone's position. Then we look at each group and name it.""")
code("""# Cell 10: run k-means with 5 clusters
km = KMeans(n_clusters=5, n_init=10, random_state=42).fit(z)
players['cluster'] = km.labels_
# renumber so cluster 0 has the most expected goals, cluster 4 the least
order = players.groupby('cluster')['xg_per90'].mean().sort_values(ascending=False).index
players['cluster'] = players['cluster'].map({old: new for new, old in enumerate(order)})
players['cluster'].value_counts().sort_index()""")
code("""# Cell 11: the profile of each cluster (average per-90 stats)
profile = players.groupby('cluster')[features].mean()
profile['players'] = players['cluster'].value_counts()
profile""")
code("""# Cell 12: who's in each cluster? (4 players with the most minutes)
for c in range(5):
    names = players[players['cluster'] == c].sort_values('minutes', ascending=False)['player'].head(4).tolist()
    print(c, names)""")
md("""### YOUR TURN (Cell 13)
Look at Cells 11 and 12. Give each cluster a name, inside the quotes. Any name works, as long as the stats back it up.""")
yt("""# Cell 13: YOUR TURN
names = {0: '___', 1: '___', 2: '___', 3: '___', 4: '___'}
players['archetype'] = players['cluster'].map(names)
players['archetype'].value_counts()""",
"""# Cell 13: YOUR TURN
names = {0: 'Finisher', 1: 'Creator', 2: 'Ball-winner', 3: 'Cover defender', 4: 'Box defender'}
players['archetype'] = players['cluster'].map(names)
players['archetype'].value_counts()""")
code("""# Cell 14: chart, expected goals vs. clearances, colored by archetype
plt.figure(figsize=(9, 6))
for name, group in players.groupby('archetype'):
    plt.scatter(group['xg_per90'], group['cbi_per90'], label=name, s=25)
plt.xlabel('Expected goals per 90')
plt.ylabel('Clearances, blocks and interceptions per 90')
plt.title('Premier League 2025-26 archetypes')
plt.legend()
plt.show()""")

md("""## Mission 5: Scout Van Dijk's replacement
**Distance** measures how different two players' z-scores are, across all five stats at once. 0 means identical; bigger means less alike.""")
code("""# Cell 15: who plays most like Van Dijk?
target = 'Virgil van Dijk'
target_z = z[players['player'] == target].iloc[0]
players['distance'] = ((z - target_z) ** 2).sum(axis=1) ** 0.5
players.sort_values('distance').head(6)[['player', 'team', 'age', 'minutes', 'archetype', 'distance']]""")
md("""### YOUR TURN (Cell 16)
Liverpool needs a long-term answer. Keep only players **24 or younger**: fill in the column that holds age.""")
yt("""# Cell 16: YOUR TURN
players[players['___'] <= 24].sort_values('distance').head(5)[['player', 'team', 'age', 'minutes', 'archetype', 'distance']]""",
"""# Cell 16: YOUR TURN
players[players['age'] <= 24].sort_values('distance').head(5)[['player', 'team', 'age', 'minutes', 'archetype', 'distance']]""")
md("""### YOUR TURN (Cell 17)
Scout anyone. Type a player's name exactly as it appears in the `player` column (for example `Declan Rice` or `Bukayo Saka`).""")
yt("""# Cell 17: YOUR TURN
target = '___'
target_z = z[players['player'] == target].iloc[0]
players['distance'] = ((z - target_z) ** 2).sum(axis=1) ** 0.5
players.sort_values('distance').head(6)[['player', 'team', 'age', 'minutes', 'archetype', 'distance']]""",
"""# Cell 17: YOUR TURN
target = 'Declan Rice'
target_z = z[players['player'] == target].iloc[0]
players['distance'] = ((z - target_z) ** 2).sum(axis=1) ** 0.5
players.sort_values('distance').head(6)[['player', 'team', 'age', 'minutes', 'archetype', 'distance']]""")

md("""## Your scouting report
Double-click this cell and answer:

1. **Who would you recommend to replace Van Dijk, and why?** Name a number (distance, age, minutes, a per-90 stat).
2. **What can't these five stats see?** (Think: heading, passing, speed, leadership.)""")

nb['cells'] = C
nb['metadata'] = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}
nbf.write(nb, OUT); print('wrote', OUT)
