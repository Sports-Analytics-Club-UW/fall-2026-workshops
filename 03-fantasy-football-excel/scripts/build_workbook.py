import sys, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

MODE = sys.argv[1]          # 'key' | 'starter'
LOOK = sys.argv[2]          # 'x' (XLOOKUP, shipped) | 'im' (INDEX/MATCH, for verification)
OUT = sys.argv[3]
D = 'out/'  # folder with the four CSVs (data/ in this repo)
p = pd.read_csv(D+'players_weekly_ppr.csv')
sch = pd.read_csv(D+'week7_schedule.csv').fillna('')
dv = pd.read_csv(D+'defense_vs_position.csv')
log = pd.read_csv(D+'player_game_log.csv')
KEY = MODE == 'key'

def lk(key, keys, ret, default=None):
    if LOOK == 'x':
        return f'_xlfn.XLOOKUP({key},{keys},{ret}' + (f',{default})' if default is not None else ')')
    core = f'INDEX({ret},MATCH({key},{keys},0))'
    return f'IFERROR({core},{default})' if default is not None else core

F = 'Arial'
base = Font(name=F, size=10); bold = Font(name=F, size=10, bold=True)
hdr_font = Font(name=F, size=10, bold=True, color='FFFFFF')
hdr_fill = PatternFill('solid', fgColor='002244')     # Seahawks navy
yellow = PatternFill('solid', fgColor='FFF2A8')
grey = PatternFill('solid', fgColor='F2F2F2')
blue = Font(name=F, size=10, color='0000FF')
thin = Side(style='thin', color='D0D0D0'); box = Border(left=thin, right=thin, top=thin, bottom=thin)

def header(ws, row, labels, col=1):
    for i, h in enumerate(labels):
        c = ws.cell(row, col+i, h); c.font = hdr_font; c.fill = hdr_fill
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.row_dimensions[row].height = 30

wb = Workbook()
# ---------------- Start Here ----------------
st = wb.active; st.title = 'Start Here'
lines = [
 ('Fantasy Start/Sit Helper — UW Sports Analytics Club, Workshop 3', Font(name=F, size=16, bold=True, color='002244')),
 ('Real 2026 NFL data, Weeks 1–6, PPR scoring. You will build a tool that answers: "Who should I start in Week 7?"', base),
 ('', base),
 ('HOW TO READ THIS WORKBOOK', bold),
 ('Yellow cells = you fill these in. Blue numbers = settings you can change. Everything else is data or already built.', base),
 ('A blank weekly score means the player did not play that week (bye or missed game). Blank is NOT zero — AVERAGE skips blanks.', base),
 ('', base),
 ('PPR SCORING USED', bold),
 ('1 pt per reception · 0.1 per rushing/receiving yard · 0.04 per passing yard · 6 per rushing/receiving TD · 4 per passing TD · −2 per INT · −2 per fumble lost · 2 per 2-pt conversion', base),
 ('', base),
 ('MISSION 1 — Describe each player (Players tab, columns J–P)', bold),
 ('Games  =COUNT(D2:I2)      Avg  =AVERAGE(D2:I2)      SD  =STDEV.S(D2:I2)', base),
 ('Floor  =K2-L2  (a bad-but-normal week)      Ceiling  =K2+L2  (a good-but-normal week)      Low  =MIN(D2:I2)      High  =MAX(D2:I2)', base),
 ('Row 2 (Jaxon Smith-Njigba) is done for you as an example. Write row 3, then double-click the fill handle to copy down.', base),
 ('', base),
 ('MISSION 2 — Make it visual (conditional formatting)', bold),
 ('Select D2:I52 → Home → Conditional Formatting → Color Scales → green-yellow-red. Who is streaky? Who is steady?', base),
 ('Select L2:L52 (SD) → Conditional Formatting → Data Bars. Long bar = boom-or-bust.', base),
 ('', base),
 ('MISSION 3 — Who do they play? (XLOOKUP)', bold),
 ("Wk7 Opp      =XLOOKUP(C2,'Week 7 Schedule'!A:A,'Week 7 Schedule'!B:B)", base),
 ('Matchup Key  =Q2&"-"&B2        (e.g. KC-WR = what KC allows to wide receivers)', base),
 ("Matchup Factor  =XLOOKUP(R2,'Defense vs Position'!A:A,'Defense vs Position'!G:G,0)     1.20 = defense allows 20% more than average. The ,0 handles BYE weeks.", base),
 ('', base),
 ('MISSION 4 — The weighted score (Players column U, then the Start-Sit tab)', bold),
 ("Score  =('Start-Sit'!$C$6*M2 + 'Start-Sit'!$C$7*K2 + 'Start-Sit'!$C$8*N2) * IF(Q2=\"BYE\",0,1+'Start-Sit'!$C$4*(S2-1))", base),
 ('In words: blend Floor / Avg / Ceiling based on your strategy, then nudge it up or down for the matchup. "Matchup trust" = how much we believe 6 weeks of defense data.', base),
 ("Then on Start-Sit: copy Player A's formulas (C13:C21) across to Player B (D13:D21). Verdict cell C22:  =IF(C21>D21,C12,D12)", base),
 ('', base),
 ('MISSION 5 — Expected value vs. variance', bold),
 ('On Start-Sit, switch Strategy between Safe, Balanced and Boom. Watch the Dilemma Board verdicts flip.', base),
 ("Safe = you're the favorite this week, protect the floor. Boom = you're the underdog, you need a ceiling. Balanced = just maximize expected points.", base),
 ('', base),
 ('DATA NOTES', bold),
 ('Source: nflverse weekly player stats (nflverse-data, stats_player_week_2026) and nflverse schedule. Player list: top 2026 Weeks 1–6 PPR scorers (12 QB, 16 RB, 15 WR, 8 TE).', base),
 ('Through Week 6 Sunday games (Oct 18). Monday night WAS @ SF is NOT included, so SF and WAS defenses have 5 games. Week 7 byes: BUF, JAX, LAC, WAS.', base),
 ('Defense vs Position = total PPR points scored by ALL players at that position against the defense, per game played. Six weeks is a small sample — that is why "Matchup trust" exists.', base),
 ('This is a teaching tool, not advice: always check injury reports before a real lineup decision.', base),
]
for i, (t, f) in enumerate(lines, 1):
    c = st.cell(i, 1, t); c.font = f
st.cell(5, 1).fill = yellow
st.column_dimensions['A'].width = 160

# ---------------- Players ----------------
ws = wb.create_sheet('Players')
cols = ['Player','Pos','Team','Wk1','Wk2','Wk3','Wk4','Wk5','Wk6','Games','Avg','SD','Floor','Ceiling','Low','High','Wk7 Opp','Matchup Key','Matchup Factor','Notes','Start-Sit Score']
header(ws, 1, cols)
# JSN first as worked example, then by position/avg
p['_o'] = p.player.eq('Jaxon Smith-Njigba').map({True: 0, False: 1})
posord = {'QB': 0, 'RB': 1, 'WR': 2, 'TE': 3}
p['_avg'] = p[[f'wk{i}' for i in range(1, 7)]].mean(axis=1)
p = p.assign(_p=p.position.map(posord)).sort_values(['_o', '_p', '_avg'], ascending=[True, True, False]).reset_index(drop=True)
byes = {5: ['CAR', 'KC'], 6: ['CIN', 'DET', 'MIA', 'MIN']}
N = len(p); last = N + 1
SS = "'Start-Sit'!"
for i, r in p.iterrows():
    R = i + 2
    ws.cell(R, 1, r.player); ws.cell(R, 2, r.position); ws.cell(R, 3, r.team)
    notes = []
    for w in range(1, 7):
        v = r[f'wk{w}']
        if pd.notna(v): ws.cell(R, 3+w, float(v)).number_format = '0.0'
        else: notes.append(f'Wk{w} ' + ('bye' if r.team in byes.get(w, []) else 'did not play'))
    ws.cell(R, 20, '; '.join(notes))
    f = {10: f'=COUNT(D{R}:I{R})', 11: f'=AVERAGE(D{R}:I{R})', 12: f'=_xlfn.STDEV.S(D{R}:I{R})',
         13: f'=K{R}-L{R}', 14: f'=K{R}+L{R}', 15: f'=MIN(D{R}:I{R})', 16: f'=MAX(D{R}:I{R})',
         17: '=' + lk(f'C{R}', "'Week 7 Schedule'!$A:$A", "'Week 7 Schedule'!$B:$B"),
         18: f'=Q{R}&"-"&B{R}',
         19: '=' + lk(f'R{R}', "'Defense vs Position'!$A:$A", "'Defense vs Position'!$G:$G", 0),
         21: f"=({SS}$C$6*M{R}+{SS}$C$7*K{R}+{SS}$C$8*N{R})*IF(Q{R}=\"BYE\",0,1+{SS}$C$4*(S{R}-1))"}
    for c, formula in f.items():
        cell = ws.cell(R, c)
        filled = KEY or (R == 2 and c <= 16)
        if filled: cell.value = formula
        else: cell.fill = yellow
        cell.number_format = '0.00' if c == 19 else ('0' if c == 10 else '0.0')
for row in ws.iter_rows(min_row=2, max_row=last, max_col=21):
    for c in row:
        c.font = base; c.border = box
for c, w in zip(range(1, 22), [21, 6, 6] + [7]*6 + [7, 7, 7, 7, 8, 7, 7, 9, 11, 10, 22, 11]):
    ws.column_dimensions[L(c)].width = w
ws.freeze_panes = 'D2'
ws['A1'].comment = Comment('Weekly PPR fantasy points. Source: nflverse weekly player stats, 2026 Weeks 1–6.', 'UWSAC')
ws['L1'].comment = Comment('Standard deviation: how far a typical week lands from the average. Big SD = boom-or-bust.', 'UWSAC')
ws['S1'].comment = Comment('Opponent points allowed to this position ÷ league average. 1.00 = average matchup.', 'UWSAC')
if KEY:
    ws.conditional_formatting.add(f'D2:I{last}', ColorScaleRule(start_type='min', start_color='F8696B', mid_type='percentile', mid_value=50, mid_color='FFEB84', end_type='max', end_color='63BE7B'))
    ws.conditional_formatting.add(f'L2:L{last}', DataBarRule(start_type='min', end_type='max', color='69BE28'))
    ws.conditional_formatting.add(f'S2:S{last}', ColorScaleRule(start_type='num', start_value=0.6, start_color='F8696B', mid_type='num', mid_value=1, mid_color='FFFFFF', end_type='num', end_value=1.4, end_color='63BE7B'))
    ws.conditional_formatting.add(f'Q2:Q{last}', FormulaRule(formula=[f'$Q2="BYE"'], fill=PatternFill('solid', fgColor='D9D9D9'), font=Font(name=F, bold=True, color='C00000')))

# ---------------- Week 7 Schedule ----------------
s = wb.create_sheet('Week 7 Schedule')
header(s, 1, ['Team', 'Opponent', 'Home/Away', 'Date'])
for i, r in sch.iterrows():
    for j, v in enumerate([r.team, r.opponent, r.home_away, r.kickoff_date], 1):
        c = s.cell(i+2, j, v); c.font = base; c.border = box
s.cell(len(sch)+3, 1, 'Source: nflverse schedule (nfldata games.csv), 2026 Week 7.').font = Font(name=F, size=9, italic=True)
for c, w in zip('ABCD', [8, 10, 11, 12]): s.column_dimensions[c].width = w

# ---------------- Defense vs Position ----------------
d = wb.create_sheet('Defense vs Position')
header(d, 1, ['Key', 'Defense', 'Pos', 'Games', 'PPR Allowed / Game', 'League Avg', 'Matchup Factor', 'Rank (1 = easiest)'])
n = len(dv); dl = n + 1
for i, r in dv.iterrows():
    R = i + 2
    vals = [r.key, r.defense, r.position, int(r.games), float(r.ppr_allowed_per_game),
            f'=AVERAGEIF($C$2:$C${dl},C{R},$E$2:$E${dl})', f'=E{R}/F{R}',
            f'=COUNTIFS($C$2:$C${dl},C{R},$E$2:$E${dl},">"&E{R})+1']
    for j, v in enumerate(vals, 1):
        c = d.cell(R, j, v); c.font = base; c.border = box
        c.number_format = {5: '0.0', 6: '0.0', 7: '0.00'}.get(j, 'General')
d.cell(dl+2, 1, 'PPR Allowed / Game = total PPR points scored by every player at that position against this defense, divided by games played (Weeks 1–6). Computed from nflverse weekly player stats.').font = Font(name=F, size=9, italic=True)
d.conditional_formatting.add(f'G2:G{dl}', ColorScaleRule(start_type='num', start_value=0.6, start_color='F8696B', mid_type='num', mid_value=1, mid_color='FFFFFF', end_type='num', end_value=1.4, end_color='63BE7B'))
d.auto_filter.ref = f'A1:H{dl}'; d.freeze_panes = 'A2'
for c, w in zip('ABCDEFGH', [9, 9, 6, 7, 11, 10, 10, 11]): d.column_dimensions[c].width = w

# ---------------- Start-Sit ----------------
ss = wb.create_sheet('Start-Sit', 1)
ss['B1'] = 'Start/Sit Decision Tool'; ss['B1'].font = Font(name=F, size=14, bold=True, color='002244')
ss['B3'], ss['C3'] = 'Strategy', 'Balanced'
ss['B4'], ss['C4'] = 'Matchup trust (0–1)', 0.5
ss['D3'] = '← pick Safe / Balanced / Boom'; ss['D4'] = '← 0 = ignore matchups, 1 = full trust'
ss['B6'], ss['B7'], ss['B8'] = 'Weight on Floor', 'Weight on Avg', 'Weight on Ceiling'
ss['C6'] = '=' + lk('$C$3', '$G$4:$G$6', '$H$4:$H$6')
ss['C7'] = '=' + lk('$C$3', '$G$4:$G$6', '$I$4:$I$6')
ss['C8'] = '=' + lk('$C$3', '$G$4:$G$6', '$J$4:$J$6')
header(ss, 3, ['Strategy', 'Floor', 'Avg', 'Ceiling', 'When to use it'], col=7)
for i, (nm, a, b, c, why) in enumerate([('Safe', .5, .5, 0, "You're favored — avoid a dud"), ('Balanced', 0, 1, 0, 'Maximize expected points'), ('Boom', 0, .5, .5, "You're the underdog — need a spike")]):
    R = 4 + i
    for j, v in enumerate([nm, a, b, c, why], 7):
        cell = ss.cell(R, j, v); cell.border = box
        cell.font = blue if j in (8, 9, 10) else base
for c in ('C3', 'C4'): ss[c].font = Font(name=F, size=10, bold=True, color='0000FF'); ss[c].fill = PatternFill('solid', fgColor='DDEBF7'); ss[c].border = box
dvs = DataValidation(type='list', formula1='"Safe,Balanced,Boom"', allow_blank=False); ss.add_data_validation(dvs); dvs.add('C3')
dvt = DataValidation(type='decimal', operator='between', formula1='0', formula2='1'); ss.add_data_validation(dvt); dvt.add('C4')

# Head-to-head compare
ss['B10'] = 'HEAD-TO-HEAD'; ss['B10'].font = bold
header(ss, 11, ['', 'Player A', 'Player B'], col=2)
P = "Players!"
rowsdef = [('Player', None), ('Pos', 'B'), ('Team', 'C'), ('Avg', 'K'), ('SD', 'L'), ('Floor', 'M'), ('Ceiling', 'N'),
           ('Wk7 Opp', 'Q'), ('Matchup Factor', 'S'), ('Start-Sit Score', 'U')]

ss['C12'], ss['D12'] = 'Jordan Love', 'Jared Goff'
for i, (lab, col) in enumerate(rowsdef):
    R = 12 + i
    ss.cell(R, 2, lab).font = bold
    for cc in ('C', 'D'):
        cell = ss[f'{cc}{R}']; cell.border = box; cell.font = base
        if col is None:
            cell.fill = PatternFill('solid', fgColor='DDEBF7'); cell.font = Font(name=F, size=10, bold=True, color='0000FF'); continue
        formula = '=' + lk(f'{cc}$12', f'{P}$A:$A', f'{P}${col}:${col}', '""')
        if KEY or cc == 'C': cell.value = formula
        else: cell.fill = yellow
        cell.number_format = '0.00' if col == 'S' else '0.0'
vR = 12 + len(rowsdef)
ss.cell(vR, 2, 'START →').font = Font(name=F, size=11, bold=True, color='C00000')
vf = f'=IF(OR(C21="",D21=""),"",IF(C21>D21,C12,IF(D21>C21,D12,"Coin flip")))'
ss.cell(vR, 3, vf if KEY else None).font = Font(name=F, size=12, bold=True, color='006100')
if not KEY: ss.cell(vR, 3).fill = yellow
ss.merge_cells(start_row=vR, start_column=3, end_row=vR, end_column=4)
plist = DataValidation(type='list', formula1=f'=Players!$A$2:$A${last}', allow_blank=True); ss.add_data_validation(plist); plist.add('C12'); plist.add('D12')

# Dilemma board
DB = vR + 3
ss.cell(DB-1, 2, 'DILEMMA BOARD — change Strategy and watch the verdicts flip').font = bold
header(ss, DB, ['The question', 'Player A', 'Player B', 'A Score', 'B Score', 'Start'], col=2)
dil = [('Steady vs. streaky QB', 'Kirk Cousins', 'Drake Maye'),
       ('Steady vs. streaky RB', 'Aaron Jones', 'Bucky Irving'),
       ('Steady vs. streaky WR', 'Matthew Golden', 'Davante Adams'),
       ('Steady vs. streaky TE', 'Trey McBride', 'Isaiah Likely'),
       ('Same game — does matchup beat average?', 'Jordan Love', 'Jared Goff'),
       ('Bench JSN vs. a tough KC defense?!', 'Jaxon Smith-Njigba', 'Puka Nacua'),
       ('Best QB in fantasy... on a bye', 'Josh Allen', 'Bryce Young'),
       ('Your pick', 'Kenneth Walker III', 'Bijan Robinson')]
for i, (q, a, b) in enumerate(dil):
    R = DB + 1 + i
    vals = [q, a, b, '=' + lk(f'C{R}', f'{P}$A:$A', f'{P}$U:$U', '""'), '=' + lk(f'D{R}', f'{P}$A:$A', f'{P}$U:$U', '""'),
            f'=IF(OR(E{R}="",F{R}=""),"",IF(E{R}>F{R},C{R},IF(F{R}>E{R},D{R},"Coin flip")))']
    for j, v in enumerate(vals, 2):
        c = ss.cell(R, j, v); c.font = base; c.border = box
        if j in (5, 6): c.number_format = '0.0'
    if i == len(dil) - 1:
        for cc in ('C', 'D'): ss[f'{cc}{R}'].fill = PatternFill('solid', fgColor='DDEBF7'); ss[f'{cc}{R}'].font = Font(name=F, size=10, bold=True, color='0000FF')
        plist.add(f'C{R}'); plist.add(f'D{R}')
DE = DB + len(dil)
ss.conditional_formatting.add(f'E{DB+1}:E{DE}', FormulaRule(formula=[f'AND(ISNUMBER(E{DB+1}),E{DB+1}>F{DB+1})'], fill=PatternFill('solid', fgColor='C6EFCE'), font=Font(name=F, bold=True, color='006100')))
ss.conditional_formatting.add(f'F{DB+1}:F{DE}', FormulaRule(formula=[f'AND(ISNUMBER(F{DB+1}),F{DB+1}>E{DB+1})'], fill=PatternFill('solid', fgColor='C6EFCE'), font=Font(name=F, bold=True, color='006100')))
ss.conditional_formatting.add('C21:D21', FormulaRule(formula=['AND(ISNUMBER(C21),C21=MAX($C$21:$D$21))'], fill=PatternFill('solid', fgColor='C6EFCE'), font=Font(name=F, bold=True, color='006100')))
note = ss.cell(DE+2, 2, 'Scores read Players column U, so they fill in once Mission 4 is done. Blue cells = change me.')
note.font = Font(name=F, size=9, italic=True)
for row in ss.iter_rows(min_row=1, max_row=DE+2):
    for c in row:
        if c.font is None or c.font.name != F: c.font = base
for c, w in zip('ABCDEFGHIJK', [2, 38, 20, 20, 10, 10, 18, 8, 8, 9, 32]): ss.column_dimensions[c].width = w

# ---------------- Game Log ----------------
g = wb.create_sheet('Game Log')
gl = log.rename(columns={'name': 'player', 'opponent_team': 'opp'})
header(g, 1, list(gl.columns))
for i, r in enumerate(gl.itertuples(index=False), 2):
    for j, v in enumerate(r, 1):
        c = g.cell(i, j, v if not (isinstance(v, float) and pd.isna(v)) else None); c.font = base
g.freeze_panes = 'B2'; g.auto_filter.ref = f'A1:{L(len(gl.columns))}{len(gl)+1}'
g.column_dimensions['A'].width = 21
g.cell(len(gl)+3, 1, 'Raw box-score stats behind each fantasy score. Source: nflverse weekly player stats, 2026.').font = Font(name=F, size=9, italic=True)

for w in wb.worksheets: w.sheet_view.showGridLines = w.title not in ('Start Here', 'Start-Sit')
wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
print('saved', OUT, 'players', N)
