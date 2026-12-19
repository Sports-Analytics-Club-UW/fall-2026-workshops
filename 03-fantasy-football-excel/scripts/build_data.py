"""Builds the four CSVs behind the fantasy football workbook from public nflverse data.
Inputs (put in raw/):
  stats_player_week_2026.csv  https://github.com/nflverse/nflverse-data/releases/download/stats_player/stats_player_week_2026.csv
  games.csv                   https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv
Window: 2026 Weeks 1-6, through the Sunday games of Oct 18 (Monday night WAS @ SF excluded, as in the workshop)."""
import pandas as pd, os
os.makedirs('out', exist_ok=True)
d = pd.read_csv('raw/stats_player_week_2026.csv', low_memory=False)
d = d[(d.season_type == 'REG') & (d.week <= 6) & (d.game_id != '2026_06_WAS_SF') & d.position.isin(['QB', 'RB', 'WR', 'TE'])]
W = [f'wk{i}' for i in range(1, 7)]
w = d.pivot_table(index=['player_display_name', 'position', 'team'], columns='week', values='fantasy_points_ppr', aggfunc='sum').reset_index()
w.columns = ['player', 'position', 'team'] + W
w['tot'] = w[W].sum(axis=1)
# Player list: top scorers by total PPR at each position (12 QB, 16 RB, 15 WR, 8 TE = 51 players)
take = {'QB': 12, 'RB': 16, 'WR': 15, 'TE': 8}
pl = pd.concat([w[w.position == p].nlargest(n, 'tot') for p, n in take.items()])
pl[['player', 'position', 'team'] + W].round(1).to_csv('out/players_weekly_ppr.csv', index=False)
# Week 7 schedule
g = pd.read_csv('raw/games.csv')
g = g[(g.season == 2026) & (g.game_type == 'REG') & (g.week == 7)]
rows = []
for _, r in g.iterrows():
    rows.append({'team': r.away_team, 'opponent': r.home_team, 'home_away': 'Away', 'kickoff_date': r.gameday})
    rows.append({'team': r.home_team, 'opponent': r.away_team, 'home_away': 'Home', 'kickoff_date': r.gameday})
playing = {x['team'] for x in rows}
for t in sorted(set(d.team) - playing):
    rows.append({'team': t, 'opponent': 'BYE', 'home_away': '', 'kickoff_date': ''})
pd.DataFrame(rows).sort_values('team').to_csv('out/week7_schedule.csv', index=False)
# Defense vs position: PPR allowed per game
allowed = d.groupby(['opponent_team', 'position', 'game_id']).fantasy_points_ppr.sum().reset_index()
dv = allowed.groupby(['opponent_team', 'position']).agg(games=('game_id', 'nunique'), total=('fantasy_points_ppr', 'sum')).reset_index()
dv['ppr_allowed_per_game'] = (dv.total / dv.games).round(1)
dv = dv.rename(columns={'opponent_team': 'defense'})
dv['key'] = dv.defense + '-' + dv.position
dv[['key', 'defense', 'position', 'games', 'ppr_allowed_per_game']].sort_values(['position', 'defense']).to_csv('out/defense_vs_position.csv', index=False)
# Game log for the listed players
cols = ['player_display_name', 'position', 'team', 'week', 'opponent_team', 'completions', 'attempts', 'passing_yards', 'passing_tds',
        'passing_interceptions', 'carries', 'rushing_yards', 'rushing_tds', 'receptions', 'targets', 'receiving_yards', 'receiving_tds',
        'fantasy_points_ppr']
log = d[d.player_display_name.isin(pl.player)][cols].rename(columns={'player_display_name': 'name'}).sort_values(['name', 'week'])
log.to_csv('out/player_game_log.csv', index=False)
print(len(pl), 'players;', len(dv), 'defense rows;', len(log), 'game-log rows')
