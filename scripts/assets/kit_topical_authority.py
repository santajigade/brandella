"""Topical Authority Kit workbook (asset 23).

Topic Inventory: one row per subtopic (500 rows): topic, subtopic, keyword, demand, intent, value, your URL, position,
clicks, last update, pillar link, which rivals cover it and whether AI answers cite you. The sheet finds coverage, a
ranking band, rivals covering, content age, freshness, a status (strong, refresh, improve, rework, new, gap, open gap),
an action, ease, hours, a gap score, a priority and a data check.
Topics: one row per topic. Coverage, demand covered, top 10 share, best rival coverage, parity, AI citation rate,
freshness, pillar links, clicks, a Topical Authority Score (0 to 100), a stage and the weakest factor.
Publish Plan: what to publish or refresh next, with dates, next steps and a weekly hours check.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

TI_FIRST, TI_LAST = 5, 504       # Topic Inventory (500 rows)
TP_FIRST, TP_LAST = 5, 54        # Topics (50 rows)
PP_FIRST, PP_LAST = 5, 154       # Publish Plan (150 rows)
S = 'Settings'
TIS, TPS, PPS = "'Topic Inventory'", 'Topics', "'Publish Plan'"

RULES = [
    ('Your brand name', 'TrailNest', '@'),
    ('Your website domain (no https, no www)', 'trailnest.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 1), 'dd mmm yyyy'),
    ('Monthly searches that earn full demand marks', 2000, '#,##0'),
    ('Content counts as fresh for this many days after its last update', 365, '0'),
    ('A page younger than this many days is new: give it time to rank', 90, '0'),
    ('Stage Authority when the topic score is at least', 70, '0'),
    ('Stage Building when at least', 45, '0'),
    ('Stage Thin when at least (below = Not started)', 25, '0'),
    ('P1: work on it now when the gap score is at least', 80, '0'),
    ('P2: this month when at least', 55, '0'),
    ('P3: this quarter when at least (below = P4: later)', 35, '0'),
    ('Writing hours available per week', 10, '0'),
]
(BRAND, SITE, DATE, FULLD, FRESHD, NEWD, ST_A, ST_B, ST_T, P1, P2, P3, HOURS) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
RIVALS = [('PeakPath', 'peakpath.example'), ('HikeHub', 'hikehub.example'), ('SummitSack', 'summitsack.example')]
RIV = [f'{S}!$E${6 + k}' for k in range(3)]
NRIV = f'MAX(1,COUNTA({S}!$E$6:$E$8))'
TW = [('Search demand you cover', 30), ('Top 10 rankings', 25), ('Parity with the best rival', 15), ('AI answers that cite you', 10),
      ('Fresh content', 10), ('Pages linked from the pillar', 10)]
TW_CELLS = [f'{S}!$E${12 + i}' for i in range(6)]
TW_NAMES = f'{S}!$D$12:$D$17'
GW = [('Search demand', 30), ('Business value', 25), ('Rivals that cover it', 20), ('Ease of the action', 15), ('AI answers do not cite you yet', 10)]
G_DEM, G_VAL, G_RIV, G_EASE, G_AI = (f'{S}!$E${21 + i}' for i in range(5))
STATUSES = [
    ('Strong: keep it fresh', 'Keep', None, 0, 'Ranking in the top 10 and updated within the fresh window. Check it once a quarter.'),
    ('New: give it time', 'Wait', None, 0, 'Published recently and not ranking yet. Link to it from the pillar and wait.'),
    ('Refresh: ranking but stale', 'Refresh the page', 3, 3, 'Ranks in the top 10 but has not been updated for a long time. Refresh facts, examples and dates.'),
    ('Improve: close to page 1', 'Expand and improve', 3, 4, 'Ranks 11 to 30. Answer the missing questions, add original value and internal links.'),
    ('Rework: covered but not ranking', 'Rework or merge', 1, 6, 'Covered but beyond 30 or not ranking. Rewrite for the intent or merge into a stronger page.'),
    ('Gap: rivals cover it', 'New page', 2, 6, 'You have no page and at least one rival does. Plan a better page.'),
    ('Open gap: nobody covers it', 'New page', 2, 6, 'Nobody in your set covers it yet. A chance to be first, if the demand and value are real.'),
]
SF = 28
ST_N = f'{S}!$D${SF}:$D${SF + len(STATUSES) - 1}'
ST_ACT = f'{S}!$E${SF}:$E${SF + len(STATUSES) - 1}'
ST_EASE = f'{S}!$F${SF}:$F${SF + len(STATUSES) - 1}'
ST_HRS = f'{S}!$G${SF}:$G${SF + len(STATUSES) - 1}'
INTENTS = ['Know', 'Do', 'Compare', 'Buy', 'Local']
PSTAT = ['Idea', 'Briefed', 'Writing', 'Published']
OWNERS = ['Ritu (editor)', 'Dev (writer)', 'Guest expert', 'SEO']
WEEKS = [f'Week {i}' for i in range(1, 9)]

# Demo: TrailNest, a fictional trekking gear shop and guide site in India (trailnest.example). All data is illustrative.
TOPICS = [
    ('Trek planning', 'https://trailnest.example/trek-planning/', 3, 'Core topic: leads to gear sales'),
    ('Trekking gear', 'https://trailnest.example/trekking-gear/', 3, 'What we sell'),
    ('Himalayan treks', 'https://trailnest.example/himalayan-treks/', 2, 'Trek guides bring early stage readers'),
    ('Camp cooking', None, 1, 'New topic, no pillar yet'),
]
U = 'https://trailnest.example/'
Y, N_ = 'Yes', 'No'
# topic, subtopic, keyword, searches, intent, value, URL, position, clicks, updated, linked from pillar, rival 1..3, AI cites you
ROWS = [
    ('Trek planning', 'Plan a first Himalayan trek', 'how to plan a himalayan trek', 1600, 'Know', 3, U + 'trek-planning/', 4.2, 820, '2026-09-10', Y, Y, Y, Y, 'Yes'),
    ('Trek planning', 'Best time to trek', 'best time for himalayan trek', 2400, 'Know', 3, U + 'best-time-himalayan-trek/', 2.1, 1900, '2026-03-02', Y, Y, Y, N_, 'Yes'),
    ('Trek planning', 'Fitness plan for a trek', 'trek fitness plan', 900, 'Do', 2, U + 'trek-fitness-plan/', 14, 120, '2025-08-15', Y, Y, Y, N_, 'No'),
    ('Trek planning', 'Altitude sickness signs', 'altitude sickness symptoms trek', 3200, 'Know', 2, U + 'altitude-sickness/', 38, 20, '2024-11-01', N_, Y, Y, Y, 'No'),
    ('Trek planning', 'Trek permits in India', 'trek permits india', 700, 'Know', 2, None, None, None, None, None, Y, N_, N_, 'Not tested'),
    ('Trek planning', 'Solo vs group trek', 'solo vs group trek', 500, 'Compare', 2, U + 'solo-vs-group-trek/', 9, 140, '2026-10-01', Y, N_, Y, N_, 'Not tested'),
    ('Trek planning', 'Trek cost and budget', 'himalayan trek cost', 1300, 'Buy', 3, None, None, None, None, None, Y, Y, Y, 'No'),
    ('Trek planning', 'Trek insurance', 'trek insurance india', 600, 'Buy', 2, None, None, None, None, None, N_, N_, N_, 'Not tested'),
    ('Trek planning', 'Trekking packing list', 'trekking packing list', 2900, 'Do', 3, U + 'trekking-packing-list/', 6, 1100, '2025-05-20', Y, Y, Y, Y, 'Yes'),
    ('Trek planning', 'Trekking with kids', 'trekking with kids', 400, 'Know', 1, U + 'trekking-with-kids/', None, None, '2026-11-10', N_, N_, N_, Y, 'Not tested'),
    ('Trekking gear', 'Best trekking shoes', 'best trekking shoes', 4400, 'Compare', 3, U + 'best-trekking-shoes/', 3, 2600, '2026-08-01', Y, Y, Y, Y, 'Yes'),
    ('Trekking gear', 'Backpack size guide', 'trekking backpack size', 1200, 'Know', 3, U + 'backpack-size-guide/', 12, 210, '2026-06-12', Y, Y, Y, N_, 'No'),
    ('Trekking gear', 'Down jacket vs fleece', 'down jacket vs fleece', 800, 'Compare', 2, U + 'down-vs-fleece/', 7, 260, '2026-02-20', Y, Y, N_, N_, 'Not tested'),
    ('Trekking gear', 'How to use trekking poles', 'how to use trekking poles', 900, 'Do', 2, None, None, None, None, None, Y, Y, Y, 'No'),
    ('Trekking gear', 'Sleeping bag temperature ratings', 'sleeping bag temperature rating', 1100, 'Know', 3, None, None, None, None, None, Y, Y, N_, 'No'),
    ('Trekking gear', 'Rent or buy trekking gear', 'rent trekking gear', 600, 'Compare', 3, U + 'rent-vs-buy-gear/', 18, 60, '2025-09-01', N_, N_, Y, N_, 'Not tested'),
    ('Trekking gear', 'Waterproof jacket ratings', 'waterproof rating jacket', 700, 'Know', 2, U + 'waterproof-ratings/', 5, 330, '2026-07-15', Y, Y, Y, Y, 'Yes'),
    ('Trekking gear', 'Trekking socks', 'best trekking socks', 500, 'Buy', 2, None, None, None, None, None, Y, N_, Y, 'Not tested'),
    ('Himalayan treks', 'Kedarkantha trek', 'kedarkantha trek', 5400, 'Know', 2, U + 'kedarkantha-trek/', 8, 1500, '2026-04-01', Y, Y, Y, Y, 'No'),
    ('Himalayan treks', 'Hampta Pass trek', 'hampta pass trek', 3600, 'Know', 2, None, None, None, None, None, Y, Y, Y, 'No'),
    ('Himalayan treks', 'Valley of Flowers trek', 'valley of flowers trek', 4000, 'Know', 2, None, None, None, None, None, Y, Y, Y, 'Not tested'),
    ('Himalayan treks', 'Roopkund trek', 'roopkund trek', 3000, 'Know', 2, None, None, None, None, None, Y, Y, N_, 'No'),
    ('Himalayan treks', 'Easy treks for beginners', 'easy himalayan treks for beginners', 2200, 'Know', 3, U + 'easy-himalayan-treks/', 11, 400, '2026-01-15', Y, Y, Y, Y, 'No'),
    ('Himalayan treks', 'Kashmir Great Lakes trek', 'kashmir great lakes trek', 2500, 'Know', 2, None, None, None, None, None, Y, N_, Y, 'Not tested'),
    ('Camp cooking', 'Camp stove types', 'camping stove types', 500, 'Compare', 1, None, None, None, None, None, Y, N_, N_, 'Not tested'),
    ('Camp cooking', 'Trek meal plan', 'trek meal plan', 400, 'Do', 2, None, None, None, None, None, N_, Y, N_, 'Not tested'),
    ('Camp cooking', 'Dehydrated trek food', 'dehydrated food for trekking', 300, 'Buy', 1, None, None, None, None, None, N_, N_, N_, 'Not tested'),
    ('Camp cooking', 'Water purification on treks', 'water purification trekking', 700, 'Know', 2, U + 'water-purification-trek/', 26, 35, '2025-03-10', N_, Y, Y, N_, 'No'),
]
# subtopic, owner, week, status, due, published on, notes
PLAN = [
    ('Hampta Pass trek', 'Dev (writer)', 'Week 1', 'Writing', '2026-12-04', None, 'Use our own 2026 trip photos'),
    ('Altitude sickness signs', 'Ritu (editor)', 'Week 1', 'Briefed', '2026-11-28', None, 'Ask a doctor to review it'),
    ('Trekking packing list', 'Dev (writer)', 'Week 1', 'Idea', '2026-12-05', None, ''),
    ('Valley of Flowers trek', 'Guest expert', 'Week 2', 'Idea', '2026-12-11', None, ''),
    ('Trek cost and budget', 'Ritu (editor)', 'Week 2', 'Briefed', '2026-12-12', None, 'Add a cost table'),
    ('Backpack size guide', 'Dev (writer)', 'Week 3', 'Idea', None, None, ''),
    ('Solo vs group trek', 'Dev (writer)', None, 'Published', '2026-10-01', '2026-10-01', ''),
]

TI_IN = ['Topic', 'Subtopic', 'Main keyword', 'Monthly searches (estimate)', 'Intent', 'Business value (1 to 3)', 'Your URL (blank if none)',
         'Your average position', 'Clicks, last 3 months', 'Last updated', 'Linked from the pillar?'] + \
        [f'Rival {k + 1} covers it?' for k in range(3)] + ['AI answers cite you?', 'Notes']
TI_FH = ['Covered?', 'Ranking band', 'Rivals covering', 'Content age (days)', 'Fresh?', 'Status', 'Action', 'Ease (1 to 3)', 'Hours',
         'Gap score (0 to 100)', 'Priority', 'Data check', 'Rank (helper)']
TI_HEAD = TI_IN + TI_FH
IC = {h: L(i + 1) for i, h in enumerate(TI_HEAD)}
TI_F = tuple(range(len(TI_IN) + 1, len(TI_HEAD) + 1))
RCOL = ['L', 'M', 'N']

TP_IN = ['Topic', 'Pillar page URL', 'Business value (1 to 3)', 'Notes']
TP_FH = ['Subtopics mapped', 'Covered', 'Coverage', 'Search demand covered', 'Top 10 share', 'Best rival covers', 'Parity with best rival',
         'AI citation rate', 'Fresh share', 'Linked from pillar share', 'Clicks, last 3 months', 'Topical Authority Score (0 to 100)',
         'Stage', 'Weakest factor', 'New pages to publish', 'Pages to refresh or improve']
TP_HID = [f'Rival {k + 1} covers (helper)' for k in range(3)] + [f'Factor {k + 1} (helper)' for k in range(6)]
TP_HEAD = TP_IN + TP_FH + TP_HID
PC = {h: L(i + 1) for i, h in enumerate(TP_HEAD)}
TP_F = tuple(range(len(TP_IN) + 1, len(TP_HEAD) + 1))


def ti(h):
    c = IC.get(h, h)
    return f'{TIS}!${c}${TI_FIRST}:${c}${TI_LAST}'


def tp(h):
    c = PC.get(h, h)
    return f'{TPS}!${c}${TP_FIRST}:${c}${TP_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your site, rivals, rules, weights, statuses and lists. Change a blue value and every score, stage and priority updates.')
    for c, w in zip('ABCDEFGHIJKLMN', [54, 18, 3, 34, 22, 9, 9, 60, 3, 12, 14, 16, 3, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR SITE AND RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A20'] = ('Topical Authority Score = demand weight x share of the topic\'s search demand you cover + rankings weight x share of subtopics '
                 'in the top 10 + parity weight x (your covered subtopics / the best rival\'s, up to 1) + AI weight x share of tested AI answers that '
                 'cite you + freshness weight x share of your pages updated within the fresh window + links weight x share of your pages linked '
                 'from the pillar. Gap score = demand weight x (searches / full marks, up to 1) + value weight x value / 3 + rival weight x rivals '
                 'covering / rivals tracked + ease weight x ease / 3 + AI weight x (1 when tested answers do not cite you, 0.5 when not tested). '
                 'All weights, limits and the search numbers in the demo are assumptions for you to change.')
    ws['A20'].font = K.f(9, False, '777777', True)
    ws['A20'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A20:B34')

    def head(col, row, title, heads):
        ws.cell(row=row - 1, column=col, value=title).font = K.f(10, True, K.DEEP)
        for j, h in enumerate(heads):
            ws.cell(row=row, column=col + j, value=h).font = K.f(9, True, '555555')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    head(4, 5, 'RIVALS (sites you compare coverage with)', ['#', 'Rival', 'Their domain'])
    for k, (n, dm) in enumerate(RIVALS):
        cell(6 + k, 4, f'Rival {k + 1}')
        cell(6 + k, 5, n, True)
        cell(6 + k, 6, dm, True)
        ws.merge_cells(start_row=6 + k, start_column=6, end_row=6 + k, end_column=8)
    head(4, 11, 'TOPICAL AUTHORITY SCORE WEIGHTS (add up to 100)', ['Factor', 'Weight'])
    for i, (n, w) in enumerate(TW):
        cell(12 + i, 4, n)
        cell(12 + i, 5, w, True, '0')
    ws['D18'], ws['E18'] = 'Total', '=SUM(E12:E17)'
    ws['E18'].fill, ws['E18'].font = K.FORMULA_FILL, K.f(10, True)
    head(4, 20, 'GAP SCORE WEIGHTS (add up to 100)', ['Factor', 'Weight'])
    for i, (n, w) in enumerate(GW):
        cell(21 + i, 4, n)
        cell(21 + i, 5, w, True, '0')
    ws['D26'], ws['E26'] = 'Total', '=SUM(E21:E25)'
    ws['E26'].fill, ws['E26'].font = K.FORMULA_FILL, K.f(10, True)
    head(4, SF - 1, 'STATUSES: ACTION, EASE AND HOURS (assumptions)', ['Status', 'Action', 'Ease (1 to 3)', 'Hours', 'What it means'])
    for i, (n, act, ease, hrs, means) in enumerate(STATUSES):
        r = SF + i
        cell(r, 4, n)
        cell(r, 5, act, True)
        cell(r, 6, ease, ease is not None, '0')
        cell(r, 7, hrs, True, '0')
        cell(r, 8, means)
        ws.row_dimensions[r].height = 30
    lists = [('J', 'Intent', INTENTS, 7), ('K', 'Plan status', PSTAT, 5), ('L', 'Owner', OWNERS, 8)]
    ws['J4'] = 'LISTS (used by the dropdowns)'
    ws['J4'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in lists:
        ws[f'{col}5'] = h
        ws[f'{col}5'].font = K.f(9, True, '555555')
        for i in range(n):
            c = ws[f'{col}{6 + i}']
            c.value = vals[i] if i < len(vals) else None
            c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws['J16'] = 'Week'
    ws['J16'].font = K.f(9, True, '555555')
    for i, wk in enumerate(WEEKS):
        c = ws[f'J{17 + i}']
        c.value, c.fill, c.border, c.font = wk, K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def inventory_sheet(wb):
    ws = wb.create_sheet('Topic Inventory')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Topic inventory', f'One row per subtopic. Rows 5 to {4 + len(ROWS)} are DEMO rows for TrailNest, a fictional trekking site (illustrative numbers). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('List every subtopic a real expert site would cover, whether you have a page or not. Add your URL, Search Console position and clicks, '
                'which rivals cover it and whether AI answers cite you. The grey columns tell you what to publish, refresh or leave alone.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [16, 28, 30, 10, 10, 9, 36, 9, 9, 11, 9, 9, 9, 9, 11, 22, 9, 14, 8, 9, 8, 28, 18, 7, 7, 10, 14, 30, 8]
    K.header_row(ws, 4, TI_HEAD, formula_cols=TI_F, widths=widths)
    for k in range(3):
        ws.cell(row=4, column=12 + k, value=f'={RIV[k]}&" covers it?"')
    c = IC
    for r in range(TI_FIRST, TI_LAST + 1):
        i = r - TI_FIRST
        if i < len(ROWS):
            row = list(ROWS[i])
            row[9] = d(row[9])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'B{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Covered?'] = f'=IF({e},"",IF(TRIM(G{r})="","No","Yes"))'
        age = g('Content age (days)')
        f['Content age (days)'] = f'=IF(OR({e},J{r}=""),"",MAX(0,{DATE}-J{r}))'
        f['Ranking band'] = (f'=IF({e},"",IF(TRIM(G{r})="","Not covered",IF(H{r}="",IF(AND(J{r}<>"",N({age})<{NEWD}),"New, not ranking yet","Not ranking"),'
                             f'IF(H{r}<=3,"Top 3",IF(H{r}<=10,"Top 10",IF(H{r}<=30,"11 to 30","Beyond 30"))))))')
        f['Rivals covering'] = f'=IF({e},"",COUNTIF(L{r}:N{r},"Yes"))'
        f['Fresh?'] = f'=IF(OR({e},TRIM(G{r})=""),"",IF(J{r}="","No date",IF({age}<={FRESHD},"Yes","No")))'
        bd = g('Ranking band')
        f['Status'] = (f'=IF({e},"",IF(TRIM(G{r})="",IF(N({g("Rivals covering")})>0,"{STATUSES[5][0]}","{STATUSES[6][0]}"),'
                       f'IF({bd}="New, not ranking yet","{STATUSES[1][0]}",IF(OR({bd}="Top 3",{bd}="Top 10"),IF({g("Fresh?")}="Yes","{STATUSES[0][0]}","{STATUSES[2][0]}"),'
                       f'IF({bd}="11 to 30","{STATUSES[3][0]}","{STATUSES[4][0]}")))))')
        mt = f'MATCH({g("Status")},{ST_N},0)'
        f['Action'] = f'=IF({e},"",IFERROR(INDEX({ST_ACT},{mt}),""))'
        f['Ease (1 to 3)'] = f'=IF({e},"",IFERROR(IF(INDEX({ST_EASE},{mt})="","",INDEX({ST_EASE},{mt})),""))'
        f['Hours'] = f'=IF({e},"",IFERROR(INDEX({ST_HRS},{mt})+0,0))'
        ea = g('Ease (1 to 3)')
        ai = f'IF(O{r}="Yes",0,IF(O{r}="No",1,0.5))'
        f['Gap score (0 to 100)'] = (f'=IF(OR({e},NOT(ISNUMBER({ea}))),"",ROUND({G_DEM}*MIN(1,N(D{r})/{FULLD})+{G_VAL}*N(F{r})/3'
                                     f'+{G_RIV}*N({g("Rivals covering")})/{NRIV}+{G_EASE}*{ea}/3+{G_AI}*{ai},0))')
        sc = g('Gap score (0 to 100)')
        f['Priority'] = (f'=IF({e},"",IF(ISNUMBER({sc}),IF({sc}>={P1},"P1: now",IF({sc}>={P2},"P2: this month",IF({sc}>={P3},"P3: this quarter","P4: later"))),'
                         f'IF(LEFT({g("Status")},3)="New","Wait","Keep")))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(A{r},{tp("A")},0)),"Topic not on the Topics tab",IF(C{r}="","Add the main keyword",'
                           f'IF(COUNTIF({ti("C")},C{r})>1,"Same keyword on two rows: merge them",IF(F{r}="","Choose the business value",'
                           f'IF(AND(TRIM(G{r})="",H{r}<>""),"Position without a URL",IF(AND(TRIM(G{r})<>"",J{r}=""),"Add the last updated date",'
                           f'IF(AND(J{r}<>"",J{r}>{DATE}),"Date is after Today on Settings","OK"))))))))')
        f['Rank (helper)'] = f'=IF(ISNUMBER({sc}),{sc}-ROW()/100000,"")'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: TI_HEAD.index(h) + 1
    K.style_body(ws, TI_FIRST, TI_LAST, len(TI_HEAD), formula_cols=TI_F,
                 number_formats={4: '#,##0', 6: '0', 8: '0.0', 9: '#,##0', 10: 'dd mmm yyyy', idx('Rivals covering'): '0', idx('Content age (days)'): '0',
                                 idx('Hours'): '0', idx('Gap score (0 to 100)'): '0', idx('Rank (helper)'): '0.00000'},
                 wrap_cols=(2, 3, 7, 16, idx('Status'), idx('Data check')))
    K.dropdown(ws, f'A{TI_FIRST}:A{TI_LAST}', tp('A'), 'Topics from the Topics tab.')
    K.dropdown(ws, f'E{TI_FIRST}:E{TI_LAST}', f'{S}!$J$6:$J$12')
    K.dropdown(ws, f'F{TI_FIRST}:F{TI_LAST}', '"1,2,3"', '3 close to a sale or lead, 2 builds trust, 1 loosely related.')
    K.dropdown(ws, f'K{TI_FIRST}:N{TI_LAST}', '"Yes,No"')
    K.dropdown(ws, f'O{TI_FIRST}:O{TI_LAST}', '"Yes,No,Not tested"', 'Run the subtopic as a question in the AI assistants you track. Yes when an answer cites your page.')
    st = IC['Status']
    rng = f'{st}{TI_FIRST}:{st}{TI_LAST}'
    for start, fill, fc_ in (('Str', 'B7E4A0', '1F1F1F'), ('New', 'EEF8E6', '3D7F12'), ('Ref', 'FFF4CC', '1F1F1F'), ('Imp', 'FCE5CD', '1F1F1F'),
                             ('Rew', 'F8D7D3', '9B2C1F'), ('Gap', 'F8D7D3', '9B2C1F'), ('Ope', 'FCE5CD', '1F1F1F')):
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'LEFT({st}{TI_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    sc = IC['Gap score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{TI_FIRST}:{sc}{TI_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    pc = IC['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('P4', 'EEEEEE', '555555'),
                             ('Ke', 'B7E4A0', '1F1F1F'), ('Wa', 'EEF8E6', '3D7F12')):
        ws.conditional_formatting.add(f'{pc}{TI_FIRST}:{pc}{TI_LAST}', FormulaRule(formula=[f'LEFT({pc}{TI_FIRST},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for col in ['K', 'L', 'M', 'N']:
        ws.conditional_formatting.add(f'{col}{TI_FIRST}:{col}{TI_LAST}', CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='EEF8E6')))
    dc = IC['Data check']
    ws.conditional_formatting.add(f'{dc}{TI_FIRST}:{dc}{TI_LAST}', FormulaRule(formula=[f'AND({dc}{TI_FIRST}<>"",{dc}{TI_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.column_dimensions[IC['Rank (helper)']].hidden = True
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{IC["Data check"]}{TI_LAST}'
    return ws


def topics_sheet(wb):
    ws = wb.create_sheet(TPS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Topics', f'One row per topic you want to own. Rows 5 to {4 + len(TOPICS)} are DEMO topics (illustrative). 50 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('A topic is a subject a buyer would expect an expert in your field to cover in full, with a pillar page and many subtopic pages. '
                'Pick 3 to 6 topics close to what you sell. The score shows how close each one is to real authority, and the weakest factor shows what to fix.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [18, 36, 9, 26, 9, 9, 9, 10, 9, 9, 9, 9, 9, 10, 10, 12, 26, 24, 9, 10] + [6] * 9
    K.header_row(ws, 4, TP_HEAD, formula_cols=TP_F, widths=widths)
    c = PC
    tA, tC, tStat = ti('A'), ti('Covered?'), ti('Status')
    for r in range(TP_FIRST, TP_LAST + 1):
        i = r - TP_FIRST
        if i < len(TOPICS):
            for col, v in enumerate(TOPICS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Subtopics mapped'] = f'=IF({e},"",COUNTIFS({tA},A{r},{ti("B")},"?*"))'
        mp = g('Subtopics mapped')
        f['Covered'] = f'=IF({e},"",COUNTIFS({tA},A{r},{tC},"Yes"))'
        cv = g('Covered')
        z = f'OR({e},N({mp})=0)'
        f['Coverage'] = f'=IF({z},"",{cv}/{mp})'
        f['Search demand covered'] = f'=IF(OR({z},SUMIF({tA},A{r},{ti("D")})=0),"",SUMIFS({ti("D")},{tA},A{r},{tC},"Yes")/SUMIF({tA},A{r},{ti("D")}))'
        f['Top 10 share'] = f'=IF({z},"",(COUNTIFS({tA},A{r},{ti("Ranking band")},"Top 3")+COUNTIFS({tA},A{r},{ti("Ranking band")},"Top 10"))/{mp})'
        for k in range(3):
            f[TP_HID[k]] = f'=IF({e},"",COUNTIFS({tA},A{r},{ti(RCOL[k])},"Yes"))'
        rh = f'{c[TP_HID[0]]}{r}:{c[TP_HID[2]]}{r}'
        f['Best rival covers'] = f'=IF({e},"",MAX({rh}))'
        f['Parity with best rival'] = f'=IF({e},"",IF(N({g("Best rival covers")})=0,1,MIN(1,{cv}/{g("Best rival covers")})))'
        yes, no = f'COUNTIFS({tA},A{r},{ti("O")},"Yes")', f'COUNTIFS({tA},A{r},{ti("O")},"No")'
        f['AI citation rate'] = f'=IF(OR({e},{yes}+{no}=0),"",{yes}/({yes}+{no}))'
        f['Fresh share'] = f'=IF(OR({e},N({cv})=0),"",COUNTIFS({tA},A{r},{ti("Fresh?")},"Yes")/{cv})'
        f['Linked from pillar share'] = f'=IF(OR({e},N({cv})=0),"",COUNTIFS({tA},A{r},{tC},"Yes",{ti("K")},"Yes")/{cv})'
        f['Clicks, last 3 months'] = f'=IF({e},"",SUMIF({tA},A{r},{ti("I")}))'
        facts = [g('Search demand covered'), g('Top 10 share'), g('Parity with best rival'), g('AI citation rate'), g('Fresh share'), g('Linked from pillar share')]
        for k in range(6):
            f[TP_HID[3 + k]] = f'=IF({z},"",N({facts[k]}))'
        fh = [g(TP_HID[3 + k]) for k in range(6)]
        f['Topical Authority Score (0 to 100)'] = '=IF({},"",ROUND({},0))'.format(z, '+'.join(f'{TW_CELLS[k]}*{fh[k]}' for k in range(6)))
        sc = g('Topical Authority Score (0 to 100)')
        f['Stage'] = (f'=IF({z},"",IF({sc}>={ST_A},"Authority: defend and deepen",IF({sc}>={ST_B},"Building: fill the gaps",'
                      f'IF({sc}>={ST_T},"Thin: focus here or pause it","Not started: decide if it is worth it"))))')
        fr = f'{c[TP_HID[3]]}{r}:{c[TP_HID[8]]}{r}'
        f['Weakest factor'] = f'=IF({z},"",INDEX({TW_NAMES},MATCH(MIN({fr}),{fr},0)))'
        f['New pages to publish'] = f'=IF({e},"",COUNTIFS({tA},A{r},{tStat},"Gap*")+COUNTIFS({tA},A{r},{tStat},"Open gap*"))'
        f['Pages to refresh or improve'] = f'=IF({e},"",COUNTIFS({tA},A{r},{tStat},"Refresh*")+COUNTIFS({tA},A{r},{tStat},"Improve*")+COUNTIFS({tA},A{r},{tStat},"Rework*"))'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: TP_HEAD.index(h) + 1
    nf = {3: '0'}
    for h in ['Coverage', 'Search demand covered', 'Top 10 share', 'Parity with best rival', 'AI citation rate', 'Fresh share', 'Linked from pillar share']:
        nf[idx(h)] = '0%'
    for h in ['Subtopics mapped', 'Covered', 'Best rival covers', 'Topical Authority Score (0 to 100)', 'New pages to publish', 'Pages to refresh or improve']:
        nf[idx(h)] = '0'
    nf[idx('Clicks, last 3 months')] = '#,##0'
    for h in TP_HID[3:]:
        nf[idx(h)] = '0.00'
    K.style_body(ws, TP_FIRST, TP_LAST, len(TP_HEAD), formula_cols=TP_F, number_formats=nf, wrap_cols=(2, 4, idx('Stage'), idx('Weakest factor')))
    K.dropdown(ws, f'C{TP_FIRST}:C{TP_LAST}', '"1,2,3"', '3 close to what you sell, 1 loosely related.')
    sc = PC['Topical Authority Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{TP_FIRST}:{sc}{TP_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    stc = PC['Stage']
    for start, fill, fc_ in (('Aut', 'B7E4A0', '1F1F1F'), ('Bui', 'FFF4CC', '1F1F1F'), ('Thi', 'FCE5CD', '1F1F1F'), ('Not', 'F8D7D3', '9B2C1F')):
        ws.conditional_formatting.add(f'{stc}{TP_FIRST}:{stc}{TP_LAST}', FormulaRule(formula=[f'LEFT({stc}{TP_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for col in ['Coverage', 'Search demand covered', 'Top 10 share', 'Parity with best rival']:
        cc = PC[col]
        ws.conditional_formatting.add(f'{cc}{TP_FIRST}:{cc}{TP_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='B7E4A0'))
    for h in TP_HID:
        ws.column_dimensions[PC[h]].hidden = True
    for r in range(TP_FIRST, TP_FIRST + len(TOPICS)):
        ws.row_dimensions[r].height = 36
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{PC["Pages to refresh or improve"]}{TP_LAST}'
    return ws


def plan_sheet(wb):
    ws = wb.create_sheet('Publish Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Publish plan', 'One row per page you will publish or refresh. Pick the subtopic; the topic, action, score, hours and next step fill in.')
    head = ['Subtopic', 'Owner', 'Week', 'Status', 'Due date', 'Published on', 'Notes', 'Topic', 'Action', 'Gap score', 'Priority', 'Hours', 'Next step']
    fc = tuple(range(8, 14))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[30, 15, 9, 11, 11, 11, 28, 16, 18, 9, 13, 7, 44])
    m = lambda r: f'MATCH(A{r},{ti("B")},0)'
    for r in range(PP_FIRST, PP_LAST + 1):
        i = r - PP_FIRST
        if i < len(PLAN):
            for col, v in enumerate(PLAN[i], 1):
                if col in (5, 6):
                    v = d(v)
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ws[f'H{r}'] = f'=IF({e},"",IFERROR(INDEX({ti("A")},{m(r)}),"Subtopic not on the Topic Inventory"))'
        ws[f'I{r}'] = f'=IF({e},"",IFERROR(INDEX({ti("Action")},{m(r)}),""))'
        ws[f'J{r}'] = f'=IF({e},"",IFERROR(INDEX({ti("Gap score (0 to 100)")},{m(r)}),""))'
        ws[f'K{r}'] = f'=IF({e},"",IFERROR(INDEX({ti("Priority")},{m(r)}),""))'
        ws[f'L{r}'] = f'=IF({e},"",IFERROR(INDEX({ti("Hours")},{m(r)})+0,0))'
        ws[f'M{r}'] = (f'=IF({e},"",IF(D{r}="Published",IF(F{r}="","Add the published date","Done: update the Topic Inventory row and check its position after "&TEXT(F{r}+{NEWD},"dd mmm yyyy")),'
                       f'IF(E{r}="","Set a due date",IF({DATE}>E{r},"Overdue by "&({DATE}-E{r})&" days",IF(D{r}="Idea","Write the brief: due "&TEXT(E{r},"dd mmm yyyy"),'
                       f'D{r}&": due "&TEXT(E{r},"dd mmm yyyy"))))))')
    K.style_body(ws, PP_FIRST, PP_LAST, len(head), formula_cols=fc, number_formats={5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 10: '0', 12: '0'}, wrap_cols=(1, 7, 13))
    for r in range(PP_FIRST, PP_FIRST + len(PLAN)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'A{PP_FIRST}:A{PP_LAST}', ti('B'), 'Subtopics from the Topic Inventory.')
    K.dropdown(ws, f'B{PP_FIRST}:B{PP_LAST}', f'{S}!$L$6:$L$13')
    K.dropdown(ws, f'C{PP_FIRST}:C{PP_LAST}', f'{S}!$J$17:$J$24')
    K.dropdown(ws, f'D{PP_FIRST}:D{PP_LAST}', f'{S}!$K$6:$K$10')
    t = f'M{PP_FIRST}:M{PP_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(M{PP_FIRST},4)="Done"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(M{PP_FIRST},7)="Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(M{PP_FIRST},3)="Set",LEFT(M{PP_FIRST},3)="Add")'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws['O4'] = 'WEEKLY WRITING HOURS'
    ws['O4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Week', 'Hours planned', 'Capacity', 'Status']):
        cc = ws.cell(row=5, column=15 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(len(WEEKS)):
        r = 6 + i
        ws.cell(row=r, column=15, value=f'={S}!J{17 + i}')
        ws.cell(row=r, column=16, value=f'=SUMIFS($L${PP_FIRST}:$L${PP_LAST},$C${PP_FIRST}:$C${PP_LAST},O{r},$D${PP_FIRST}:$D${PP_LAST},"<>Published")')
        ws.cell(row=r, column=17, value=f'={HOURS}')
        ws.cell(row=r, column=18, value=f'=IF(P{r}=0,"Free",IF(P{r}>Q{r},"Over capacity by "&(P{r}-Q{r})&" hours","OK"))')
        for cc in range(15, 19):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10)
    for col, w in zip(['N', 'O', 'P', 'Q', 'R'], [3, 12, 10, 9, 26]):
        ws.column_dimensions[col].width = w
    ws.conditional_formatting.add('R6:R13', FormulaRule(formula=['LEFT(R6,4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:M{PP_LAST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


TOP_T = 18


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [44, 12, 3, 30, 16, 9, 13, 30, 3, 3]):
        ws.column_dimensions[col].width = w
    st, bd = ti('Status'), ti('Ranking band')
    n = f'COUNTIF({ti("B")},"?*")'
    kpis = [
        ('Topics tracked', f'=COUNTIF({tp("A")},"?*")', '0'),
        ('Subtopics mapped', f'={n}', '0'),
        ('Subtopics you cover', f'=COUNTIF({ti("Covered?")},"Yes")', '0'),
        ('Coverage, all topics', f'=IFERROR(COUNTIF({ti("Covered?")},"Yes")/{n},"")', '0%'),
        ('Search demand covered, all topics', f'=IFERROR(SUMIF({ti("Covered?")},"Yes",{ti("D")})/SUM({ti("D")}),"")', '0%'),
        ('Subtopics in the top 10', f'=COUNTIF({bd},"Top 3")+COUNTIF({bd},"Top 10")', '0'),
        ('Strong pages', f'=COUNTIF({st},"Strong*")', '0'),
        ('Gaps your rivals cover', f'=COUNTIF({st},"Gap*")', '0'),
        ('Open gaps nobody covers', f'=COUNTIF({st},"Open gap*")', '0'),
        ('Pages to refresh, improve or rework', f'=COUNTIF({st},"Refresh*")+COUNTIF({st},"Improve*")+COUNTIF({st},"Rework*")', '0'),
        ('P1 actions (work on now)', f'=COUNTIF({ti("Priority")},"P1*")', '0'),
        ('AI answers that cite you (tested subtopics)', f'=IFERROR(COUNTIF({ti("O")},"Yes")/(COUNTIF({ti("O")},"Yes")+COUNTIF({ti("O")},"No")),"")', '0%'),
        ('Subtopics not tested in AI answers yet', f'=COUNTIF({ti("O")},"Not tested")', '0'),
        ('Clicks, last 3 months', f'=SUM({ti("I")})', '#,##0'),
        ('Strongest topic', f'=IFERROR(INDEX({tp("A")},MATCH(MAX({tp("Topical Authority Score (0 to 100)")}),{tp("Topical Authority Score (0 to 100)")},0)),"")', '@'),
        ('Weakest topic', f'=IFERROR(INDEX({tp("A")},MATCH(MIN({tp("Topical Authority Score (0 to 100)")}),{tp("Topical Authority Score (0 to 100)")},0)),"")', '@'),
        ('Pages in the Publish Plan, not yet published', f'=COUNTIF({PPS}!$A${PP_FIRST}:$A${PP_LAST},"?*")-COUNTIF({PPS}!$D${PP_FIRST}:$D${PP_LAST},"Published")', '0'),
        ('Overdue in the Publish Plan', f'=COUNTIF({PPS}!$M${PP_FIRST}:$M${PP_LAST},"Overdue*")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'TOP 10 NEXT ACTIONS (by gap score)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Subtopic', 'Topic', 'Score', 'Priority', 'Action'])
    rk = ti('Rank (helper)')
    for k in range(1, 11):
        r = 5 + k
        mt = f'MATCH(LARGE({rk},{k}),{rk},0)'
        for j, col in enumerate(['B', 'A', 'Gap score (0 to 100)', 'Priority', 'Action']):
            cell = ws.cell(row=r, column=4 + j, value=f'=IFERROR(INDEX({ti(col)},{mt}),"")')
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, j == 0)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
            cell.number_format = '0' if j == 2 else '@'
        ws.row_dimensions[r].height = 28
    ws.cell(row=TOP_T - 1, column=4, value='TOPICS: SCORE AND COVERAGE VS BEST RIVAL').font = K.f(10, True, K.DEEP)
    head_cells(ws, TOP_T, 4, ['Topic', 'Score', 'Your coverage', 'Best rival coverage', 'Stage'])
    for i in range(10):
        r = TOP_T + 1 + i
        tr = TP_FIRST + i
        ws.cell(row=r, column=4, value=f'=IF({TPS}!A{tr}="","",{TPS}!A{tr})')
        ws.cell(row=r, column=5, value=f'=IF(D{r}="","",{TPS}!{PC["Topical Authority Score (0 to 100)"]}{tr})').number_format = '0'
        ws.cell(row=r, column=6, value=f'=IF(D{r}="","",{TPS}!{PC["Coverage"]}{tr})').number_format = '0%'
        ws.cell(row=r, column=7, value=f'=IF(OR(D{r}="",N({TPS}!{PC["Subtopics mapped"]}{tr})=0),"",{TPS}!{PC["Best rival covers"]}{tr}/{TPS}!{PC["Subtopics mapped"]}{tr})').number_format = '0%'
        ws.cell(row=r, column=8, value=f'=IF(D{r}="","",{TPS}!{PC["Stage"]}{tr})')
        for cc in range(4, 9):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    n_t = len(TOPICS)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Topical Authority Score by topic'
    ch.add_data(Reference(ws, min_col=5, min_row=TOP_T + 1, max_row=TOP_T + n_t), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=TOP_T + 1, max_row=TOP_T + n_t))
    ch.legend = None
    ch.height, ch.width = 7.5, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.y_axis.scaling.min, ch.y_axis.scaling.max = 0, 100
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'J4')
    ch2 = BarChart()
    ch2.type = 'col'
    ch2.title = 'Coverage: you vs best rival'
    ch2.add_data(Reference(ws, min_col=6, min_row=TOP_T, max_row=TOP_T + n_t), titles_from_data=True)
    ch2.add_data(Reference(ws, min_col=7, min_row=TOP_T, max_row=TOP_T + n_t), titles_from_data=True)
    ch2.set_categories(Reference(ws, min_col=4, min_row=TOP_T + 1, max_row=TOP_T + n_t))
    ch2.height, ch2.width = 7.5, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.y_axis.numFmt = '0%'
    ch2.legend.position = 'b'
    ch2.legend.overlay = False
    for s, col in zip(ch2.series, [K.GREEN, 'E07A5F']):
        s.graphicalProperties.solidFill = col
    ws.add_chart(ch2, 'J21')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    inventory_sheet(wb)
    topics_sheet(wb)
    plan_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'TrailNest, its rivals (PeakPath, HikeHub, SummitSack), every .example URL, search number, position, click count, AI answer result and '
                      'plan row in the demo are fictional and illustrative. Trek names are real places used only as example subtopics.', ''),
        ('Search numbers are your estimate', 'Monthly searches come from whatever keyword tool you use. Use one tool for every row so the numbers compare. '
                                             'The demo numbers are made up.', ''),
        ('Weights, limits and statuses', 'The Topical Authority Score weights, the gap score weights, the 2,000 search full marks, the 365 day fresh window, '
                                         'the 90 day new page window, the stage and priority thresholds and the ease and hours per status are assumptions of this kit. '
                                         'Google has not published a topical authority formula. Tune them on Settings.', ''),
        ('No official formula', 'Ahrefs notes that Google has never published a formal specification for topical authority, so this score is a planning tool, '
                                'not a Google metric.', 'https://ahrefs.com/blog/topical-authority/'),
        ('AI answers and subtopics', 'Google says AI Overviews and AI Mode may issue multiple related searches across subtopics and data sources to build a response, '
                                     'which is why the kit tracks subtopics one by one.', 'https://developers.google.com/search/docs/appearance/ai-features'),
    ])
    K.start_here(
        wb, 'Topical Authority Kit',
        [
            'This workbook measures how completely your site covers the topics you want to be known for, and tells you what to publish next. '
            'You list every subtopic an expert site would cover, then mark which ones you have, how they rank, how fresh they are, which rivals cover them and whether AI answers cite you.',
            f'Each topic gets a Topical Authority Score from 0 to 100, a stage and its weakest factor. Each subtopic gets a status, an action and a gap score, '
            f'and the Publish Plan turns the top gaps into dated work within your weekly hours. A worked demo for a fictional trekking site '
            f'({len(TOPICS)} topics, {len(ROWS)} subtopics, 3 rivals, {len(PLAN)} plan rows) shows every formula working.',
        ],
        [
            ('Topic Inventory', 'One row per subtopic, 500 rows ready. Coverage, ranking band, rivals covering, age, freshness, status, action, ease, hours, gap score, priority and a data check.'),
            ('Topics', 'One row per topic, 50 rows ready. Coverage, demand covered, top 10 share, rival parity, AI citation rate, freshness, pillar links, clicks, score, stage and weakest factor.'),
            ('Publish Plan', 'What to publish or refresh next, with owner, week, due date, next step and a weekly hours check.'),
            ('Dashboard', '18 key numbers, the top 10 next actions, a topic table and two charts.'),
            ('Settings', 'Your site, 3 rivals, rules, two sets of weights, statuses with action, ease and hours, and lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to map subtopics, check coverage, test AI answers and plan pages, including a 5 prompt chained workflow.'),
            ('Checklist', 'The quarterly topical authority audit as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab. Then clear the yellow demo cells on Topics, Topic Inventory and Publish Plan.',
            'On Settings, type your site, 3 rivals and today\'s date. Keep the default weights for your first audit.',
            'On Topics, add 3 to 6 topics close to what you sell, with their pillar pages.',
            'On Topic Inventory, list every subtopic an expert would cover for each topic, with a main keyword and monthly searches from one tool.',
            'Fill in your URL, Search Console position, clicks and last update date, then mark which rivals cover each subtopic.',
            'Ask each subtopic as a question in the AI assistants you track and record whether an answer cites your page.',
            'Read the Topics scores and the Dashboard top 10, then plan the next pages on the Publish Plan within your weekly hours.',
        ],
        url,
    )
    order = ['Start Here', 'Topics', 'Topic Inventory', 'Publish Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:5] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Topic Inventory', 'header_row': 4, 'rows': 12,
           'cols': [1, 2, 4, 8, len(TI_IN) + 2, len(TI_IN) + 6, len(TI_IN) + 10, len(TI_IN) + 11],
           'formula_idx': [4, 5, 6, 7]}


def values(wb):
    t = wb['Topics']
    return {TOPICS[i][0]: {h: t[f'{PC[h]}{TP_FIRST + i}'].value for h in TP_HEAD} for i in range(len(TOPICS))}


def inv(wb):
    t = wb['Topic Inventory']
    return {ROWS[i][1]: {h: t[f'{IC[h]}{TI_FIRST + i}'].value for h in TI_HEAD} for i in range(len(ROWS))}


EXPECT = {
    ('Trek planning', 'Subtopics mapped'): 10, ('Trek planning', 'Covered'): 7, ('Trek planning', 'Best rival covers'): 7,
    ('Trek planning', 'Search demand covered'): 11900 / 14500, ('Trek planning', 'Top 10 share'): 0.4, ('Trek planning', 'AI citation rate'): 0.5,
    ('Trek planning', 'Fresh share'): 4 / 7, ('Trek planning', 'Linked from pillar share'): 5 / 7,
    ('Trek planning', 'Topical Authority Score (0 to 100)'): 67, ('Trek planning', 'Stage'): 'Building: fill the gaps',
    ('Trek planning', 'Weakest factor'): 'Top 10 rankings', ('Trek planning', 'New pages to publish'): 3,
    ('Trekking gear', 'Topical Authority Score (0 to 100)'): 63, ('Trekking gear', 'Best rival covers'): 7, ('Trekking gear', 'Covered'): 5,
    ('Himalayan treks', 'Topical Authority Score (0 to 100)'): 40, ('Himalayan treks', 'Stage'): 'Thin: focus here or pause it',
    ('Himalayan treks', 'Weakest factor'): 'AI answers that cite you', ('Himalayan treks', 'Covered'): 2, ('Himalayan treks', 'Best rival covers'): 6,
    ('Camp cooking', 'Topical Authority Score (0 to 100)'): 19, ('Camp cooking', 'Stage'): 'Not started: decide if it is worth it',
    ('Hampta Pass trek', 'Gap score (0 to 100)'): 87, ('Hampta Pass trek', 'Priority'): 'P1: now', ('Hampta Pass trek', 'Status'): 'Gap: rivals cover it',
    ('Trek permits in India', 'Gap score (0 to 100)'): 49, ('Trek permits in India', 'Priority'): 'P3: this quarter',
    ('Trekking packing list', 'Status'): 'Refresh: ranking but stale', ('Trekking packing list', 'Gap score (0 to 100)'): 90,
    ('Easy treks for beginners', 'Gap score (0 to 100)'): 100, ('Easy treks for beginners', 'Status'): 'Improve: close to page 1',
    ('Altitude sickness signs', 'Status'): 'Rework: covered but not ranking', ('Altitude sickness signs', 'Gap score (0 to 100)'): 82,
    ('Trekking with kids', 'Status'): 'New: give it time', ('Trekking with kids', 'Priority'): 'Wait',
    ('Trek insurance', 'Status'): 'Open gap: nobody covers it', ('Plan a first Himalayan trek', 'Priority'): 'Keep',
}


def check(wb):
    """Assert the worked examples used in the guide."""
    v, iv = values(wb), inv(wb)
    for k, row in iv.items():
        assert row['Data check'] == 'OK', (k, row['Data check'])
    for (topic, key), want in EXPECT.items():
        got = v[topic][key] if topic in v else iv[topic][key]
        if isinstance(want, float):
            assert round(got, 3) == round(want, 3), (topic, key, got, want)
        else:
            assert got == want, (topic, key, got, want)
    assert wb['Settings']['E18'].value == 100 and wb['Settings']['E26'].value == 100
    p = wb['Publish Plan']
    q = [p[f'M{PP_FIRST + i}'].value for i in range(len(PLAN))]
    assert q[0] == 'Writing: due 04 Dec 2026' and q[1] == 'Overdue by 3 days' and q[5] == 'Set a due date' and q[6].startswith('Done'), q
    assert p['P6'].value == 15 and p['R6'].value == 'Over capacity by 5 hours', (p['P6'].value, p['R6'].value)
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)}
    assert k['Subtopics mapped'] == 28 and k['Subtopics you cover'] == 15 and k['P1 actions (work on now)'] == 8 and k['Gaps your rivals cover'] == 11, k
    assert k['Strongest topic'] == 'Trek planning' and k['Weakest topic'] == 'Camp cooking' and k['Overdue in the Publish Plan'] == 1, k
    assert dsh['D6'].value == 'Easy treks for beginners' and dsh['D8'].value == 'Hampta Pass trek', (dsh['D6'].value, dsh['D8'].value)
    return v, iv, k
