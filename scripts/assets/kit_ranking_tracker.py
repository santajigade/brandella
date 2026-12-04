"""Ranking Tracker Kit workbook (asset 32).

Rankings (500 rows): one row per keyword, device and location, with 12 weekly positions (from Search Console or one
rank tracker). The sheet works out the current position, week, 4 week and 12 week change, best position, weeks
ranked, 4 week range (volatility), trend, rank band, estimated CTR from an editable CTR curve (lowered when an AI
Overview shows), estimated clicks, extra clicks at position 3, whether the right page ranks, an alert with the next
step, a priority and a data check. Helper columns hold estimated clicks for every week.
Weekly Review: 12 weeks of ranking keywords, top 3, top 10, average position, visibility and clicks, plus your notes.
Action Plan: the top 40 keywords to work on, sorted by priority and extra clicks. SERP Snapshot: you against 3
competitors and who the AI Overview cites. Dashboard sums it all up with two charts.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

RK_FIRST, RK_LAST = 5, 504     # Rankings (500 rows)
SN_FIRST, SN_LAST = 5, 104     # SERP Snapshot (100 rows)
AP_FIRST, AP_N = 6, 40         # Action Plan
WR_FIRST, NW = 5, 12           # Weekly Review rows, number of weeks
S = 'Settings'
RKS, WRS, APS, SNS = 'Rankings', "'Weekly Review'", "'Action Plan'", "'SERP Snapshot'"

RULES = [
    ('Your brand name', 'TrailMint', '@'),
    ('Your website domain (no https, no www)', 'trailmint.example', '@'),
    ('Today (set it to the day you update the sheet)', datetime.date(2026, 12, 8), 'dd mmm yyyy'),
    ('Big drop alert: lost at least this many places in one week', 3, '0'),
    ('Big gain alert: gained at least this many places in one week', 3, '0'),
    ('Volatile when the 4 week range (worst minus best) is at least', 6, '0'),
    ('Trend counts as Up or Down after a 4 week change of at least', 2, '0'),
    ('Striking distance starts at position', 4, '0'),
    ('Striking distance ends at position', 15, '0'),
    ('Target position for the extra clicks estimate', 3, '0'),
    ('CTR multiplier when an AI Overview shows (1 = no effect)', 0.65, '0.00'),
    ('Competitor 1', 'PeakPack', '@'),
    ('Competitor 2', 'RidgeLine Outfitters', '@'),
    ('Competitor 3', 'CampCraft', '@'),
]
(BRAND, SITE, DATE, DROP, GAIN, VOLA, TRENDMIN, SD_LO, SD_HI, TARGETPOS, AIOF, COMP1, COMP2, COMP3) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
CTR = [0.25, 0.13, 0.09, 0.06, 0.045, 0.035, 0.028, 0.022, 0.018, 0.015, 0.01, 0.01, 0.01, 0.01, 0.01, 0.006, 0.006, 0.006, 0.006, 0.006]
CTR_RNG = f'{S}!$E$5:$E$24'
GROUPS = ['Brand', 'Footwear', 'Packs', 'Clothing', 'Camping', 'Guides']
INTENTS = ['Informational', 'Commercial', 'Transactional', 'Navigational']
DEVICES = ['Mobile', 'Desktop', 'All devices']
AIO = ['Yes', 'No', 'Not checked']
GRP_R, INT_R, DEV_R = f'{S}!$H$5:$H$16', f'{S}!$I$5:$I$8', f'{S}!$J$5:$J$7'
BANDS = ['Top 3', '4 to 10', '11 to 20', '21 to 50', '51 to 100', 'Not ranking']

# Demo: TrailMint, a fictional outdoor gear shop (trailmint.example). All keywords, volumes and positions are illustrative.
U = 'https://trailmint.example/'
N = None
KW = [
    # keyword, group, intent, monthly searches, target URL, device, location, AI Overview?, ranking URL, 12 weekly positions, notes
    ('trailmint', 'Brand', 'Navigational', 1900, U, 'Mobile', 'United Kingdom', 'No', U, [1] * 12, ''),
    ('waterproof hiking boots', 'Footwear', 'Commercial', 8100, U + 'hiking-boots/waterproof/', 'Mobile', 'United Kingdom', 'No', U + 'hiking-boots/waterproof/',
     [9, 8, 8, 7, 7, 6, 6, 5, 5, 4, 4, 3], 'New size guide added in October'),
    ('best hiking backpack', 'Packs', 'Commercial', 6600, U + 'guides/best-hiking-backpacks/', 'Mobile', 'United Kingdom', 'Yes', U + 'guides/best-hiking-backpacks/',
     [4, 4, 5, 4, 5, 4, 4, 5, 4, 4, 5, 5], ''),
    ('how to layer for hiking', 'Guides', 'Informational', 2900, U + 'guides/layering-for-hiking/', 'Mobile', 'United Kingdom', 'Yes', U + 'guides/layering-for-hiking/',
     [12, 11, 11, 10, 9, 9, 8, 8, 7, 7, 6, 12], 'Dropped after a template change on 1 Dec'),
    ('trail running shoes women', 'Footwear', 'Commercial', 5400, U + 'trail-running-shoes/women/', 'Mobile', 'United Kingdom', 'No', U + 'trail-running-shoes/',
     [14, 13, 13, 12, 12, 11, 12, 11, 11, 10, 11, 11], 'The general category page ranks instead'),
    ('tent footprint', 'Camping', 'Transactional', 1300, U + 'tents/footprints/', 'Mobile', 'United Kingdom', 'No', N,
     [22, 21, 20, 20, 19, 19, 18, 18, 17, 18, 18, N], 'Product range sold out'),
    ('camping stove', 'Camping', 'Commercial', 3600, U + 'camping-stoves/', 'Mobile', 'United Kingdom', 'No', U + 'camping-stoves/',
     [N] * 11 + [27], 'New category launched 20 Nov'),
    ('hiking gaiters', 'Footwear', 'Commercial', 880, U + 'gaiters/', 'Mobile', 'United Kingdom', 'No', U + 'gaiters/',
     [7, 15, 6, 14, 8, 16, 7, 13, 6, 15, 7, 14], ''),
    ('merino base layer', 'Clothing', 'Commercial', 2400, U + 'base-layers/merino/', 'Mobile', 'United Kingdom', 'No', U + 'base-layers/merino/',
     [13, 13, 12, 12, 12, 12, 11, 11, 11, 11, 11, 11], ''),
    ('trekking poles', 'Packs', 'Commercial', 4400, U + 'trekking-poles/', 'Mobile', 'United Kingdom', 'Yes', U + 'trekking-poles/',
     [28, 27, 25, 24, 24, 23, 22, 21, 20, 20, 19, 14], 'Comparison table added on 30 Nov'),
    ('hiking socks', 'Clothing', 'Commercial', 3600, U + 'socks/hiking/', 'Mobile', 'United Kingdom', 'No', U + 'socks/hiking/',
     [38, 37, 37, 36, 36, 35, 36, 35, 35, 35, 35, 35], ''),
    ('how to waterproof a tent', 'Guides', 'Informational', 1600, U + 'guides/waterproof-a-tent/', 'Mobile', 'United Kingdom', 'Yes', U + 'guides/waterproof-a-tent/',
     [3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2], ''),
    ('sleeping bag temperature rating', 'Guides', 'Informational', 1900, U + 'guides/sleeping-bag-ratings/', 'Mobile', 'United Kingdom', 'Yes', U + 'guides/sleeping-bag-ratings/',
     [10, 10, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8], ''),
    ('best headlamp for hiking', 'Guides', 'Commercial', 1000, U + 'guides/best-headlamps/', 'Mobile', 'United Kingdom', 'Yes', N,
     [N] * 12, 'Guide published 1 Dec'),
    ('rain jacket', 'Clothing', 'Commercial', 14800, U + 'jackets/rain/', 'Mobile', 'United Kingdom', 'Yes', U + 'jackets/rain/',
     [52, 50, 51, 49, 49, 48, 48, 48, 47, 48, 48, 48], 'Very competitive head term'),
    ('hydration pack', 'Packs', 'Commercial', 1600, U + 'hydration-packs/', 'Mobile', 'United Kingdom', 'No', U + 'hydration-packs/',
     [19, 18, 18, 18, 17, 17, 17, 16, 16, 16, 16, 16], ''),
]
SNAP = [
    # keyword, comp1, comp2, comp3, AI Overview cites you?, who it cites, notes
    ('best hiking backpack', 2, 1, 7, 'No', 'PeakPack, a magazine review', 'Our guide has no test results table'),
    ('how to layer for hiking', 3, 9, N, 'No', 'RidgeLine Outfitters', ''),
    ('waterproof hiking boots', 5, 2, 8, 'Not checked', '', ''),
    ('how to waterproof a tent', 6, N, 1, 'Yes', 'TrailMint, CampCraft', 'Cited for the step list'),
    ('trekking poles', 4, 3, 11, 'No', 'PeakPack', ''),
    ('sleeping bag temperature rating', 12, 5, 3, 'No', 'CampCraft, a standards page', ''),
]

WEEKS = [f'Week {i}' for i in range(1, NW)] + ['Week 12 (this week)']
RK_IN = ['Keyword', 'Group', 'Intent', 'Monthly searches', 'Target URL', 'Device', 'Location', 'AI Overview shows?', 'Ranking URL (this week)'] + WEEKS + ['Notes']
RK_FH = ['Current position', 'Last week', 'Change this week', 'Change over 4 weeks', 'Change over 12 weeks', 'Best position', 'Weeks ranked',
         'Range in the 4 weeks before', 'Trend', 'Rank band', 'Estimated CTR', 'Estimated clicks a month', 'Extra clicks at target position', 'Page match',
         'Alert and next step', 'Priority (1 = first)', 'Action key', 'Data check']
HELP = ['Clicks at position 1'] + [f'Clicks W{i}' for i in range(1, NW + 1)]
RK_HEAD = RK_IN + RK_FH + HELP
RC = {h: L(i + 1) for i, h in enumerate(RK_HEAD)}
RK_F = tuple(range(len(RK_IN) + 1, len(RK_HEAD) + 1))
WC = [RC[w] for w in WEEKS]          # week columns J..U
W1, W8, W9, W11, W12 = WC[0], WC[7], WC[8], WC[10], WC[11]
HC = [RC[f'Clicks W{i}'] for i in range(1, NW + 1)]


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def rk(h):
    return rng(RKS, RC.get(h, h), RK_FIRST, RK_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def ctr(pos):
    """Estimated CTR for a position cell (blank or above 20 = 0)."""
    return f'IF(OR({pos}="",N({pos})<1,N({pos})>20),0,INDEX({CTR_RNG},ROUND(N({pos}),0)))'


def norm(x):
    y = f'LOWER(TRIM({x}))'
    for a in ('https://', 'http://', 'www.'):
        y = f'SUBSTITUTE({y},"{a}","")'
    return f'IF(RIGHT({y},1)="/",{y},{y}&"/")'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, the CTR curve and the lists. Change a blue value and every estimate and alert updates.')
    for c, w in zip('ABCDEFGHIJ', [62, 20, 3, 10, 10, 3, 3, 16, 16, 14]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A21'] = ('The CTR curve, the AI Overview multiplier, the alert limits, the striking distance range and the target position are assumptions of '
                 'this kit, not Google numbers. Published CTR studies disagree and change as AI Overviews spread. The best curve is your own: in Search '
                 'Console, export queries with clicks, impressions and position for 3 months, group them by rounded position and divide clicks by '
                 'impressions. Positions below 20 count as 0 clicks. Estimated clicks are a way to compare keywords, not a forecast.')
    ws['A21'].font = K.f(9, False, '777777', True)
    ws['A21'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A21:B34')
    ws['D3'] = 'CTR CURVE (assumption: edit it)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Position', 'CTR']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, v in enumerate(CTR):
        a = ws.cell(row=5 + i, column=4, value=i + 1)
        a.font, a.border = K.f(10), K.BORDER
        c = ws.cell(row=5 + i, column=5, value=v)
        c.fill, c.border, c.font, c.number_format = K.INPUT_FILL, K.BORDER, K.f(10, True, '0000FF'), '0.0%'
    ws['H3'] = 'LISTS (used by the dropdowns)'
    ws['H3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('H', 'Groups', GROUPS, 12), ('I', 'Intent', INTENTS, 4), ('J', 'Device', DEVICES, 3)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def rankings_sheet(wb):
    ws = wb.create_sheet(RKS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Rankings', f'One row per keyword, device and location. Rows 5 to {4 + len(KW)} are DEMO rows for TrailMint, a fictional outdoor shop (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = 'Each Monday, type this week\'s position in the Week 12 column after moving the older weeks one column left (or paste 12 weeks from your tracker). Leave a week blank when the keyword is not in the top 100.'
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [26, 11, 13, 9, 30, 9, 13, 9, 30] + [7] * NW + [26] + \
             [8, 7, 8, 8, 8, 7, 7, 7, 8, 10, 8, 9, 9, 22, 40, 8, 10, 26] + [8] * (NW + 1)
    K.header_row(ws, 4, RK_HEAD, formula_cols=RK_F, widths=widths)
    for i, wc in enumerate(WC):
        c = ws[f'{wc}3']
        c.value = f'={DATE}-WEEKDAY({DATE},2)+1-7*{NW - 1 - i}'
        c.number_format = 'dd mmm'
        c.font = K.f(8, True, '555555')
    c = RC
    for r in range(RK_FIRST, RK_LAST + 1):
        i = r - RK_FIRST
        if i < len(KW):
            kw, grp, intent, vol, tgt, dev, loc, aio, rurl, pos, note = KW[i]
            for col, v in enumerate([kw, grp, intent, vol, tgt, dev, loc, aio, rurl] + pos + [note], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        wr = f'{W1}{r}:{W12}{r}'
        f = {}
        f['Current position'] = f'=IF(OR({e},{W12}{r}=""),"",{W12}{r})'
        f['Last week'] = f'=IF(OR({e},{W11}{r}=""),"",{W11}{r})'
        f['Change this week'] = f'=IF(OR({e},{W12}{r}="",{W11}{r}=""),"",{W11}{r}-{W12}{r})'
        f['Change over 4 weeks'] = f'=IF(OR({e},{W12}{r}="",{W8}{r}=""),"",{W8}{r}-{W12}{r})'
        f['Change over 12 weeks'] = f'=IF(OR({e},{W12}{r}="",{W1}{r}=""),"",{W1}{r}-{W12}{r})'
        f['Best position'] = f'=IF(OR({e},COUNT({wr})=0),"",MIN({wr}))'
        f['Weeks ranked'] = f'=IF({e},"",COUNT({wr}))'
        f['Range in the 4 weeks before'] = f'=IF(OR({e},COUNT({W8}{r}:{W11}{r})<2),"",MAX({W8}{r}:{W11}{r})-MIN({W8}{r}:{W11}{r}))'
        c4 = g('Change over 4 weeks')
        f['Trend'] = f'=IF(OR({e},{c4}=""),"",IF({c4}>={TRENDMIN},"Up",IF({c4}<=-{TRENDMIN},"Down","Flat")))'
        cp = g('Current position')
        f['Rank band'] = (f'=IF({e},"",IF({cp}="","Not ranking",IF({cp}<=3,"Top 3",IF({cp}<=10,"4 to 10",IF({cp}<=20,"11 to 20",IF({cp}<=50,"21 to 50","51 to 100"))))))')
        aio = f'IF(H{r}="Yes",{AIOF},1)'
        f['Estimated CTR'] = f'=IF({e},"",{ctr(cp)}*{aio})'
        f['Estimated clicks a month'] = f'=IF({e},"",ROUND(N(D{r})*{g("Estimated CTR")},0))'
        f['Extra clicks at target position'] = (f'=IF({e},"",MAX(0,ROUND(N(D{r})*INDEX({CTR_RNG},{TARGETPOS})*{aio}-{g("Estimated clicks a month")},0)))')
        f['Page match'] = (f'=IF(OR({e},{cp}=""),"",IF(TRIM(I{r})="","Add the ranking URL",IF({norm(f"I{r}")}={norm(f"E{r}")},"Right page","Wrong page ranks")))')
        ch = g('Change this week')
        rg = g('Range in the 4 weeks before')
        pm = g('Page match')
        f['Alert and next step'] = (
            f'=IF({e},"",IF(COUNT({wr})=0,"Not ranking yet: check the page is indexed and matches the intent",'
            f'IF(AND({W12}{r}="",{W11}{r}<>""),"Lost: dropped out of the top 100. Check the page, stock and redirects",'
            f'IF(AND({W12}{r}<>"",{W11}{r}=""),"New: started ranking at "&{W12}{r}&". Add internal links",'
            f'IF(AND({rg}<>"",{rg}>={VOLA}),"Volatile: moved "&{rg}&" places in 4 weeks. Wait before changing the page",'
            f'IF(AND({ch}<>"",{ch}<=-{DROP}),"Big drop: down "&(-{ch})&" places this week. Check the page and the results page",'
            f'IF({pm}="Wrong page ranks","Wrong page ranks: point internal links to the target URL",'
            f'IF(AND({ch}<>"",{ch}>={GAIN}),"Big gain: up "&{ch}&" places. Find out why and repeat it",'
            f'IF({cp}<={TARGETPOS},"Top "&{TARGETPOS}&": protect it and keep the page fresh",'
            f'IF(AND({cp}>={SD_LO},{cp}<={SD_HI}),"Striking distance: improve the page to reach the top "&{TARGETPOS},'
            f'IF({cp}<=20,"Page two: strengthen the content and internal links","Deep: rework the page or lower its priority")))))))))))')
        al = g('Alert and next step')
        f['Priority (1 = first)'] = (f'=IF({e},"",IF(OR(LEFT({al},4)="Lost",LEFT({al},8)="Big drop"),1,IF(OR(LEFT({al},5)="Wrong",LEFT({al},8)="Striking"),2,'
                                     f'IF(OR(LEFT({al},3)="New",LEFT({al},3)="Big",LEFT({al},4)="Page",LEFT({al},3)="Not"),3,""))))')
        pr = g('Priority (1 = first)')
        f['Action key'] = f'=IF(OR({e},{pr}=""),"",(5-{pr})*10000000000+N({g("Extra clicks at target position")})*1000+(1000-ROW()))'
        f['Data check'] = (f'=IF({e},"",IF(N(D{r})<=0,"Add monthly searches",IF(TRIM(E{r})="","Add the target URL",'
                           f'IF(COUNTIF({wr},">100")+COUNTIF({wr},"<1")>0,"Positions must be 1 to 100 (blank if not ranking)",'
                           f'IF(COUNTIFS({rk("A")},A{r},{rk("F")},F{r},{rk("G")},G{r})>1,"Same keyword, device and location twice",'
                           f'IF(H{r}="","Check whether an AI Overview shows","OK"))))))')
        f['Clicks at position 1'] = f'=IF({e},"",N(D{r})*INDEX({CTR_RNG},1)*{aio})'
        for k, wc in enumerate(WC):
            f[f'Clicks W{k + 1}'] = f'=IF({e},"",N(D{r})*{ctr(f"{wc}{r}")}*{aio})'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: RK_HEAD.index(h) + 1
    nf = {4: '#,##0', idx('Estimated CTR'): '0.0%', idx('Estimated clicks a month'): '#,##0', idx('Extra clicks at target position'): '#,##0',
          idx('Action key'): '0', idx('Clicks at position 1'): '#,##0'}
    for h in ('Change this week', 'Change over 4 weeks', 'Change over 12 weeks'):
        nf[idx(h)] = '+0;-0;0'
    for k in range(NW):
        nf[idx(f'Clicks W{k + 1}')] = '#,##0'
    K.style_body(ws, RK_FIRST, RK_LAST, len(RK_HEAD), formula_cols=RK_F, number_formats=nf,
                 wrap_cols=(1, 5, 9, len(RK_IN), idx('Page match'), idx('Alert and next step'), idx('Data check')))
    for r in range(RK_FIRST, RK_FIRST + len(KW)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'B{RK_FIRST}:B{RK_LAST}', GRP_R, 'Groups from Settings.')
    K.dropdown(ws, f'C{RK_FIRST}:C{RK_LAST}', INT_R)
    K.dropdown(ws, f'F{RK_FIRST}:F{RK_LAST}', DEV_R, 'Positions differ by device, so track them separately.')
    K.dropdown(ws, f'H{RK_FIRST}:H{RK_LAST}', '"Yes,No,Not checked"', 'Search the keyword in a private window from the same location.')
    K.whole_number(ws, f'{W1}{RK_FIRST}:{W12}{RK_LAST}', 1, 100, 'Positions are 1 to 100. Leave the cell blank when the keyword is not in the top 100.')
    for h in HELP:
        ws.column_dimensions[RC[h]].outlineLevel = 1
    wr = f'{W1}{RK_FIRST}:{W12}{RK_LAST}'
    ws.conditional_formatting.add(wr, ColorScaleRule(start_type='num', start_value=1, start_color='8BC34A', mid_type='num', mid_value=10, mid_color='FFF4CC', end_type='num', end_value=50, end_color='F8D7D3'))
    chc = RC['Change this week']
    for col in (chc, RC['Change over 4 weeks'], RC['Change over 12 weeks']):
        ws.conditional_formatting.add(f'{col}{RK_FIRST}:{col}{RK_LAST}', FormulaRule(formula=[f'AND(ISNUMBER({col}{RK_FIRST}),{col}{RK_FIRST}>0)'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
        ws.conditional_formatting.add(f'{col}{RK_FIRST}:{col}{RK_LAST}', FormulaRule(formula=[f'AND(ISNUMBER({col}{RK_FIRST}),{col}{RK_FIRST}<0)'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    bc = RC['Rank band']
    for v, fill in (('Top 3', 'B7E4A0'), ('4 to 10', 'D9F2C4'), ('11 to 20', 'FFF4CC'), ('Not ranking', 'EEEEEE')):
        ws.conditional_formatting.add(f'{bc}{RK_FIRST}:{bc}{RK_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    ac = RC['Alert and next step']
    for start, fill, fc_ in (('Lost', 'F8D7D3', '9B2C1F'), ('Big ', 'FCE5CD', '9B2C1F'), ('Wron', 'F8D7D3', '9B2C1F'), ('Stri', 'FFF4CC', '1F1F1F'),
                             ('Vola', 'EEEEEE', '555555'), ('Top ', 'D9F2C4', '1F1F1F'), ('New:', 'D9F2C4', '1F1F1F')):
        ws.conditional_formatting.add(f'{ac}{RK_FIRST}:{ac}{RK_LAST}', FormulaRule(formula=[f'LEFT({ac}{RK_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.conditional_formatting.add(f'{ac}{RK_FIRST}:{ac}{RK_LAST}', FormulaRule(formula=[f'LEFT({ac}{RK_FIRST},8)="Big gain"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    pc = RC['Page match']
    ws.conditional_formatting.add(f'{pc}{RK_FIRST}:{pc}{RK_LAST}', CellIsRule(operator='equal', formula=['"Wrong page ranks"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = RC['Data check']
    ws.conditional_formatting.add(f'{dc}{RK_FIRST}:{dc}{RK_LAST}', FormulaRule(formula=[f'AND({dc}{RK_FIRST}<>"",{dc}{RK_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{RC["Data check"]}{RK_LAST}'
    return ws


def weekly_sheet(wb):
    ws = wb.create_sheet('Weekly Review')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Weekly review', 'Twelve weeks of totals from the Rankings tab. Add a note each week on what changed on your site or in Google.')
    head = ['Week starting', 'Keywords ranking', 'Top 3', 'Top 10', 'Average position', 'Visibility', 'Estimated clicks', 'Change in visibility',
            'What changed this week (type it)']
    K.header_row(ws, 4, head, formula_cols=(1, 2, 3, 4, 5, 6, 7, 8), widths=[12, 10, 8, 8, 10, 10, 11, 11, 60])
    maxc = rk('Clicks at position 1')
    notes = {9: 'Comparison table added to trekking poles (30 Nov). Layering guide template changed (1 Dec)', 3: 'Size guide added to boot pages'}
    for i in range(NW):
        r = WR_FIRST + i
        wc = rk(WC[i])
        ws[f'A{r}'] = f'={RANKINGS_W3(i)}'
        ws[f'B{r}'] = f'=COUNT({wc})'
        ws[f'C{r}'] = f'=COUNTIF({wc},"<=3")'
        ws[f'D{r}'] = f'=COUNTIF({wc},"<=10")'
        ws[f'E{r}'] = f'=IFERROR(AVERAGE({wc}),"")'
        ws[f'F{r}'] = f'=IFERROR(SUM({rk(HC[i])})/SUM({maxc}),"")'
        ws[f'G{r}'] = f'=ROUND(SUM({rk(HC[i])}),0)'
        ws[f'H{r}'] = '=""' if i == 0 else f'=IF(OR(F{r}="",F{r - 1}=""),"",F{r}-F{r - 1})'
        if i in notes:
            ws[f'I{r}'] = notes[i]
    K.style_body(ws, WR_FIRST, WR_FIRST + NW - 1, len(head), formula_cols=(1, 2, 3, 4, 5, 6, 7, 8),
                 number_formats={1: 'dd mmm yyyy', 5: '0.0', 6: '0.0%', 7: '#,##0', 8: '+0.0%;-0.0%;0.0%'}, wrap_cols=(9,))
    ws['A18'] = ('Visibility = estimated clicks from your ranking positions divided by the clicks you would get if every keyword ranked first, using the CTR '
                 'curve on Settings. Average position counts only keywords in the top 100 that week, so it can rise when weak keywords drop out.')
    ws['A18'].font = K.f(9, False, '777777', True)
    ws['A18'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A18:I20')
    t = f'H{WR_FIRST}:H{WR_FIRST + NW - 1}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'AND(ISNUMBER(H{WR_FIRST}),H{WR_FIRST}<0)'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'AND(ISNUMBER(H{WR_FIRST}),H{WR_FIRST}>0)'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
    ws.freeze_panes = 'A5'
    return ws


def RANKINGS_W3(i):
    return f'{RKS}!{WC[i]}3'


def action_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'The top 40 keywords to work on, sorted by priority and then by extra clicks at the target position. It re-sorts itself.')
    ws['A3'] = 'Priority 1: lost or big drops. Priority 2: wrong page or striking distance. Priority 3: new, big gains, page two and not ranking yet. Record your work in the Notes column of Rankings.'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Priority', 'Keyword', 'Group', 'Current position', 'Change this week', 'Extra clicks', 'Alert and next step', 'Target URL']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 10)), widths=[5, 9, 28, 11, 9, 9, 9, 56, 40])
    keys = rk('Action key')
    for k in range(1, AP_N + 1):
        r = AP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        for col, h in (('B', 'Priority (1 = first)'), ('C', 'A'), ('D', 'B'), ('E', 'Current position'), ('F', 'Change this week'),
                       ('G', 'Extra clicks at target position'), ('H', 'Alert and next step'), ('I', 'E')):
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({rk(h)},{m}))'
    K.style_body(ws, AP_FIRST, AP_FIRST + AP_N - 1, len(head), formula_cols=tuple(range(1, 10)),
                 number_formats={1: '0', 2: '0', 6: '+0;-0;0', 7: '#,##0'}, wrap_cols=(3, 8, 9))
    t = f'B{AP_FIRST}:B{AP_FIRST + AP_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['1'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['2'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = f'A{AP_FIRST}'
    return ws


def snapshot_sheet(wb):
    ws = wb.create_sheet('SERP Snapshot')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'SERP snapshot', f'You against 3 competitors for your key terms this week. Rows 5 to {4 + len(SNAP)} are DEMO rows (illustrative). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = '=" Competitors on Settings: 1 = "&' + COMP1 + '&", 2 = "&' + COMP2 + '&", 3 = "&' + COMP3 + '&". Blank = not in the top 100."'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['Keyword', 'Competitor 1', 'Competitor 2', 'Competitor 3', 'AI Overview cites you?', 'Who the AI Overview cites', 'Notes',
            'Your position', 'Best competitor position', 'Leader', 'Places behind the leader', 'Read']
    K.header_row(ws, 4, head, formula_cols=(8, 9, 10, 11, 12), widths=[28, 10, 10, 10, 11, 26, 30, 9, 10, 18, 10, 46])
    for r in range(SN_FIRST, SN_LAST + 1):
        i = r - SN_FIRST
        if i < len(SNAP):
            for col, v in enumerate(SNAP[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ws[f'H{r}'] = f'=IF({e},"",IFERROR(INDEX({rk("Current position")},MATCH(A{r},{rk("A")},0)),""))'
        ws[f'I{r}'] = f'=IF(OR({e},COUNT(B{r}:D{r})=0),"",MIN(B{r}:D{r}))'
        ws[f'J{r}'] = (f'=IF({e},"",IF(AND(H{r}="",I{r}=""),"Nobody tracked",IF(OR(I{r}="",AND(H{r}<>"",N(H{r})<=N(I{r}))),"You",'
                       f'IF(B{r}=I{r},{COMP1},IF(C{r}=I{r},{COMP2},{COMP3})))))')
        ws[f'K{r}'] = f'=IF(OR({e},J{r}="You",J{r}="Nobody tracked"),"",IF(H{r}="","Not ranking",H{r}-I{r}))'
        ws[f'L{r}'] = (f'=IF({e},"",IF(J{r}="You",IF(E{r}="No","You lead but the AI Overview cites others: add a clear answer and data","You lead: protect it"),'
                       f'IF(E{r}="Yes","Cited in the AI Overview though behind in the rankings: keep the cited section sharp",'
                       f'"Behind "&J{r}&": compare their page with yours section by section")))')
    K.style_body(ws, SN_FIRST, SN_LAST, len(head), formula_cols=(8, 9, 10, 11, 12), number_formats={2: '0', 3: '0', 4: '0', 8: '0', 9: '0'}, wrap_cols=(1, 6, 7, 12))
    K.dropdown(ws, f'A{SN_FIRST}:A{SN_LAST}', rk('A'), 'Keywords from the Rankings tab.')
    K.whole_number(ws, f'B{SN_FIRST}:D{SN_LAST}', 1, 100, 'Positions are 1 to 100. Leave blank when not in the top 100.')
    K.dropdown(ws, f'E{SN_FIRST}:E{SN_LAST}', '"Yes,No,Not checked"')
    ws.conditional_formatting.add(f'J{SN_FIRST}:J{SN_LAST}', CellIsRule(operator='equal', formula=['"You"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'B5'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


GR_T = 16


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [48, 12, 3, 16, 10, 10, 10, 10, 10, 3]):
        ws.column_dimensions[col].width = w
    cur = rk('Current position')
    al = rk('Alert and next step')
    last = WR_FIRST + NW - 1
    kpis = [
        ('Keywords tracked', f'=COUNTIF({rk("A")},"?*")', '0'),
        ('In the top 100 this week', f'=COUNT({cur})', '0'),
        ('Top 3', f'=COUNTIF({cur},"<=3")', '0'),
        ('Top 10', f'=COUNTIF({cur},"<=10")', '0'),
        ('Striking distance (alert)', f'=COUNTIF({al},"Striking*")', '0'),
        ('Average position (ranking keywords)', f'=IFERROR(AVERAGE({cur}),"")', '0.0'),
        ('Visibility this week', f'={WRS}!F{last}', '0.0%'),
        ('Visibility 4 weeks ago', f'={WRS}!F{last - 4}', '0.0%'),
        ('Estimated clicks a month now', f'=SUM({rk("Estimated clicks a month")})', '#,##0'),
        ('Extra clicks a month if all reach the target position', f'=SUM({rk("Extra clicks at target position")})', '#,##0'),
        ('Lost or big drops this week', f'=COUNTIF({al},"Lost*")+COUNTIF({al},"Big drop*")', '0'),
        ('Wrong page ranks', f'=COUNTIF({rk("Page match")},"Wrong page ranks")', '0'),
        ('Volatile keywords', f'=COUNTIF({al},"Volatile*")', '0'),
        ('Keywords with an AI Overview', f'=IFERROR(COUNTIF({rk("H")},"Yes")/COUNTIF({rk("A")},"?*"),"")', '0%'),
        ('Data checks to fix', f'=COUNTIFS({rk("A")},"?*",{rk("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'RANK BANDS THIS WEEK'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Band', 'Keywords'])
    for i, b in enumerate(BANDS):
        r = 6 + i
        ws.cell(row=r, column=4, value=b)
        ws.cell(row=r, column=5, value=f'=COUNTIF({rk("Rank band")},D{r})')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=GR_T - 1, column=4, value='BY GROUP').font = K.f(10, True, K.DEEP)
    head_cells(ws, GR_T, 4, ['Group', 'Keywords', 'Top 10', 'Average position', 'Estimated clicks', 'Extra clicks'])
    ws.row_dimensions[GR_T].height = 30
    for i in range(len(GROUPS)):
        r = GR_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{5 + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({rk("B")},D{r})')
        ws.cell(row=r, column=6, value=f'=COUNTIFS({rk("B")},D{r},{cur},"<=10")')
        ws.cell(row=r, column=7, value=f'=IFERROR(AVERAGEIF({rk("B")},D{r},{cur}),"")').number_format = '0.0'
        ws.cell(row=r, column=8, value=f'=SUMIF({rk("B")},D{r},{rk("Estimated clicks a month")})').number_format = '#,##0'
        ws.cell(row=r, column=9, value=f'=SUMIF({rk("B")},D{r},{rk("Extra clicks at target position")})').number_format = '#,##0'
        for cc in range(4, 10):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = LineChart()
    ch.title = 'Visibility by week'
    ch.add_data(Reference(wb['Weekly Review'], min_col=6, min_row=WR_FIRST, max_row=last), titles_from_data=False)
    ch.set_categories(Reference(wb['Weekly Review'], min_col=1, min_row=WR_FIRST, max_row=last))
    ch.legend = None
    ch.height, ch.width = 7.5, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.number_format = 'dd mmm'
    ch.y_axis.number_format = '0%'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.line.solidFill = K.DEEP
    ch.series[0].graphicalProperties.line.width = 28000
    ws.add_chart(ch, 'K4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Keywords by rank band'
    ch2.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + len(BANDS)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + len(BANDS)))
    ch2.legend = None
    ch2.height, ch2.width = 7.5, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch2, 'K20')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    rankings_sheet(wb)
    weekly_sheet(wb)
    action_sheet(wb)
    snapshot_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'TrailMint, its competitors, every keyword, search volume, URL, position and note in the demo are fictional and illustrative.', ''),
        ('Average position', 'Search Console reports the topmost position your site held in each search and averages it, so one number can hide a first '
                             'place for a rare query and a twentieth place for a common one. Track rankings by device and location for the same reason.',
         'https://support.google.com/webmasters/answer/7042828'),
        ('AI in the Performance report', 'Clicks, impressions and positions from AI Overviews and AI Mode count in the Search Console Performance report. '
                                         'All links in an AI Overview get the one position the AI Overview holds.',
         'https://support.google.com/webmasters/answer/7042828'),
        ('AI features', 'Google says its generative AI features are rooted in its core Search ranking and quality systems.',
         'https://developers.google.com/search/docs/fundamentals/ai-optimization-guide'),
        ('AI clicks report', 'Google announced on 1 December 2026 that sites can see clicks and CTR from Search AI features. The generative AI '
                             'performance report shows clicks, impressions and CTR for AI Overviews and AI Mode.',
         'https://support.google.com/webmasters/answer/16984139'),
        ('AI Overviews and CTR', 'Ahrefs found that an AI Overview correlates with a 58% lower average CTR for the top ranking page (December 2025, '
                                 'desktop data, against a forecast). Its first study, for March 2025, found 34.5%. The 0.65 multiplier matches the '
                                 'older figure and is a kit assumption.',
         'https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/'),
        ('Assumptions', 'The CTR curve, the AI Overview multiplier (0.65), the alert limits, the striking distance range (4 to 15), the target position '
                        '(3) and the visibility formula are assumptions of this kit. Replace the CTR curve with your own from Search Console.', ''),
    ])
    K.start_here(
        wb, 'Ranking Tracker Kit',
        [
            'This workbook tracks keyword positions week by week in one sheet and turns them into decisions: what moved, why it might have moved, '
            'which page is ranking, how many clicks a better position could bring, and what to work on first.',
            f'A worked demo for a fictional outdoor shop ({len(KW)} keywords over 12 weeks, 3 competitors) shows every change, alert, estimate and chart '
            'working. Replace it with your own keywords.',
        ],
        [
            ('Rankings', 'One row per keyword, device and location, 500 rows ready. 12 weekly positions, changes, best, trend, band, estimated clicks, page match, alert and priority.'),
            ('Weekly Review', 'Twelve weeks of ranking keywords, top 3, top 10, average position, visibility and clicks, plus your notes.'),
            ('Action Plan', 'The top 40 keywords to work on, sorted by priority and extra clicks.'),
            ('SERP Snapshot', 'You against 3 competitors for key terms, and who the AI Overview cites.'),
            ('Dashboard', '15 key numbers, rank bands, results by group and two charts.'),
            ('Settings', 'Your rules, the editable CTR curve, competitors and dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to explain moves, plan fixes and report, including a 5 prompt chained workflow.'),
            ('Checklist', 'The weekly ranking routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Rankings, Weekly Review and SERP Snapshot.',
            'On Settings, set Today, your brand, domain and competitors. Replace the CTR curve with your own from Search Console when you can.',
            'List 20 to 200 keywords that matter, with group, intent, monthly searches, target URL, device and location.',
            'Paste up to 12 weeks of positions from Search Console or one rank tracker. Leave a week blank when the keyword is not in the top 100.',
            'Each Monday, move the weeks one column left and add this week in the Week 12 column, with the ranking URL.',
            'Work the Action Plan from the top. Note what you changed in Rankings and in the Weekly Review.',
            'Read the Dashboard and the visibility chart once a week. Judge trends over 4 weeks, not single days.',
        ],
        url,
    )
    order = ['Start Here', 'Rankings', 'Weekly Review', 'Action Plan', 'SERP Snapshot', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Rankings', 'header_row': 4, 'rows': 12,
           'cols': [1, RK_IN.index('Week 12 (this week)') + 1, len(RK_IN) + 3, len(RK_IN) + 13, len(RK_IN) + 15],
           'formula_idx': [2, 3, 4]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, RKS, RK_HEAD, RK_FIRST, len(KW), RC)):
        print(i, row['Keyword'], '|', row['Current position'], row['Change this week'], row['Change over 4 weeks'], row['Change over 12 weeks'], row['Best position'],
              row['Weeks ranked'], row['Range in the 4 weeks before'], row['Trend'], row['Rank band'], '|', row['Estimated CTR'], row['Estimated clicks a month'],
              row['Extra clicks at target position'], row['Page match'], '|', row['Alert and next step'], '|', row['Priority (1 = first)'], row['Data check'])
    w = wb['Weekly Review']
    for r in range(WR_FIRST, WR_FIRST + NW):
        print([w.cell(row=r, column=c).value for c in range(1, 9)])
    a = wb['Action Plan']
    for r in range(AP_FIRST, AP_FIRST + 12):
        print([a.cell(row=r, column=c).value for c in range(1, 8)])
    s = wb['SERP Snapshot']
    for r in range(SN_FIRST, SN_FIRST + len(SNAP)):
        print([s.cell(row=r, column=c).value for c in range(8, 13)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 20)})
    print([[dsh.cell(row=r, column=c).value for c in range(4, 10)] for r in range(GR_T + 1, GR_T + 1 + len(GROUPS))])


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, RKS, RK_HEAD, RK_FIRST, len(KW), RC)
    v = {r['Keyword']: r for r in rows}
    for r in rows:
        assert r['Data check'] == 'OK', (r['Keyword'], r['Data check'])
    b = v['waterproof hiking boots']
    assert (b['Current position'], b['Change this week'], b['Change over 4 weeks'], b['Change over 12 weeks'], b['Trend'], b['Rank band']) == (3, 1, 2, 6, 'Up', 'Top 3'), b
    assert abs(b['Estimated CTR'] - 0.09) < 1e-9 and b['Estimated clicks a month'] == 729 and b['Extra clicks at target position'] == 0, b
    assert b['Alert and next step'] == 'Top 3: protect it and keep the page fresh', b
    p = v['best hiking backpack']
    assert p['Current position'] == 5 and abs(p['Estimated CTR'] - 0.045 * 0.65) < 1e-9 and p['Estimated clicks a month'] == 193, p
    assert p['Extra clicks at target position'] == 193 and p['Alert and next step'] == 'Striking distance: improve the page to reach the top 3', p
    lay = v['how to layer for hiking']
    assert lay['Change this week'] == -6 and lay['Alert and next step'] == 'Big drop: down 6 places this week. Check the page and the results page', lay
    assert lay['Priority (1 = first)'] == 1, lay
    assert v['trail running shoes women']['Alert and next step'] == 'Wrong page ranks: point internal links to the target URL', v['trail running shoes women']
    assert v['tent footprint']['Alert and next step'] == 'Lost: dropped out of the top 100. Check the page, stock and redirects', v['tent footprint']
    assert v['camping stove']['Alert and next step'] == 'New: started ranking at 27. Add internal links', v['camping stove']
    assert v['hiking gaiters']['Range in the 4 weeks before'] == 9 and v['hiking gaiters']['Alert and next step'] == 'Volatile: moved 9 places in 4 weeks. Wait before changing the page'
    t = v['trekking poles']
    assert t['Change this week'] == 5 and t['Alert and next step'] == 'Big gain: up 5 places. Find out why and repeat it', t
    assert v['merino base layer']['Alert and next step'].startswith('Striking') and v['hydration pack']['Alert and next step'].startswith('Page two')
    assert v['rain jacket']['Alert and next step'].startswith('Deep') and v['best headlamp for hiking']['Alert and next step'].startswith('Not ranking yet')
    ap = wb['Action Plan']
    top = [(ap[f'B{r}'].value, ap[f'C{r}'].value) for r in range(AP_FIRST, AP_FIRST + 5)]
    assert top[0][0] == 1 and {top[0][1], top[1][1]} == {'how to layer for hiking', 'tent footprint'}, top
    assert top[2] == (2, 'trail running shoes women') and top[3] == (2, 'best hiking backpack'), top
    s = wb['SERP Snapshot']
    assert s['J5'].value == 'RidgeLine Outfitters' and s['K5'].value == 4, (s['J5'].value, s['K5'].value)
    assert s['J8'].value == 'CampCraft' and s['L8'].value.startswith('Cited in the AI Overview'), (s['J8'].value, s['L8'].value)
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 20)}
    assert kk['Keywords tracked'] == 16 and kk['In the top 100 this week'] == 14 and kk['Top 3'] == 3 and kk['Top 10'] == 5, kk
    assert kk['Estimated clicks a month now'] == 1704 and kk['Extra clicks a month if all reach the target position'] == 3174, kk
    assert round(kk['Visibility this week'], 3) == 0.135 and round(kk['Visibility 4 weeks ago'], 3) == 0.106 and round(kk['Average position (ranking keywords)'], 1) == 14.8, kk
    assert v['trail running shoes women']['Extra clicks at target position'] == 432 and lay['Extra clicks at target position'] == 151 and lay['Estimated clicks a month'] == 19
    assert kk['Lost or big drops this week'] == 2 and kk['Wrong page ranks'] == 1 and kk['Volatile keywords'] == 1, kk
    return rows
