"""SEO Reporting Kit workbook (asset 34).

Monthly Data (36 rows): one row per month from Search Console, GA4 and your backlink tool: clicks, impressions, position,
branded clicks, AI feature impressions and clicks, organic sessions, key events, revenue or pipeline value, AI assistant
referral sessions, referring domains and indexed pages. The sheet adds CTR, non branded clicks, key event rate, month on
month and year on year change and a data check.
KPI Scorecard: 14 KPIs for the report month with last month, last year, change, target, status and an automatic summary
sentence for each.
Page Report (500 rows): one row per landing page for the report month. The sheet works out CTR, change, trend, position
band, the site's own band CTR, the first opportunity (lost clicks, striking distance, low CTR, converts poorly, stale),
a priority score and a one line report note.
Summary and Plan: an executive summary written by formulas, top wins, top losses, top priorities and next month's plan.
Dashboard: KPI tiles, two charts and pages by opportunity.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

MD_FIRST, MD_LAST = 5, 40      # Monthly Data (36 months)
PR_FIRST, PR_LAST = 5, 504     # Page Report (500 rows)
SC_FIRST = 6                   # KPI Scorecard first KPI row
PL_FIRST, PL_N = 35, 12        # plan rows on Summary and Plan
S = 'Settings'
MDS, PRS, SCS, SPS = "'Monthly Data'", "'Page Report'", "'KPI Scorecard'", "'Summary and Plan'"

RULES = [
    ('Your brand name', 'BrightDesk', '@'),
    ('Your website domain (no https, no www)', 'brightdesk.example', '@'),
    ('Today (set it to the day you write the report)', datetime.date(2026, 12, 9), 'dd mmm yyyy'),
    ('Report month (the first day of the month you report on)', datetime.date(2026, 11, 1), 'mmm yyyy'),
    ('A page is Growing or Declining when clicks change by at least', 0.10, '0%'),
    ('Lost clicks when a page is down by at least', 0.20, '0%'),
    ('... and had at least this many clicks last month', 50, '0'),
    ('Too small to judge below this many clicks (both months)', 20, '0'),
    ('Striking distance starts at average position', 4, '0'),
    ('Striking distance ends at average position', 15, '0'),
    ('Least impressions for striking distance and low CTR checks', 1000, '#,##0'),
    ('Low CTR when CTR is below this share of the site band average', 0.5, '0%'),
    ('Converts poorly: least organic sessions', 300, '#,##0'),
    ('Converts poorly: key event rate below this share of the site rate', 0.5, '0%'),
    ('Stale when the page was last updated more than this many days ago', 365, '0'),
    ('Impressions that earn full search demand marks', 50000, '#,##0'),
    ('Key events that earn full conversion marks', 50, '0'),
    ('P1 when the priority score is at least', 60, '0'),
    ('P2 when at least (below = P3)', 40, '0'),
    ('Watch when the KPI reaches at least this share of target (below = Off track)', 0.9, '0%'),
]
(BRAND, SITE, DATE, RM, TREND, LOSTP, LOSTMIN, SMALLC, SD_LO, SD_HI, MINIMP, LOWCTR, CPSESS, CPRATE, STALE, IMPFULL, KEFULL,
 T_P1, T_P2, WATCH) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
WEIGHTS = [('Search demand (impressions)', 35), ('Business value (page type)', 30), ('Conversions (key events)', 20), ('Size of the problem', 15)]
FW = [f'{S}!$E${5 + i}' for i in range(len(WEIGHTS))]
BANDS = [('1 to 3', 1, 3.999), ('4 to 10', 4, 10.999), ('11 to 20', 11, 20.999), ('21 and beyond', 21, 1000)]
BD_F = 13                       # band table first row on Settings (columns D to H)
SITE_KER = f'{S}!$E$19'         # site key event rate for the report month
PTYPES = [('Home', 3), ('Pricing', 5), ('Feature', 4), ('Comparison', 5), ('Integration', 3), ('Template or tool', 3),
          ('Blog', 2), ('Help article', 1), ('Case study', 3)]
PT_F = 6
PT_L = PT_F + len(PTYPES) + 3
PT_N, PT_V = f'{S}!$J${PT_F}:$J${PT_L}', f'{S}!$K${PT_F}:$K${PT_L}'
PLAN_ST = ['Planned', 'In progress', 'Done', 'Blocked']
OPPS = ['Lost clicks', 'Striking distance', 'Low CTR', 'Converts poorly', 'Stale', 'No issue found']

# Demo: BrightDesk, a fictional B2B help desk software company (brightdesk.example). All numbers are illustrative.
M0 = datetime.date(2024, 12, 1)
MONTHS = [datetime.date(2024 + (11 + i) // 12, (11 + i) % 12 + 1, 1) for i in range(24)]
CLICKS = [9200, 9800, 10100, 10600, 10900, 11200, 10800, 10400, 11600, 12300, 13100, 15200,
          14100, 15400, 15900, 16500, 17100, 17600, 17000, 15900, 16300, 17200, 17400, 18450]
IMPR = [400000, 430000, 445000, 470000, 485000, 500000, 485000, 470000, 528000, 565000, 607000, 710000,
        662000, 728000, 756000, 790000, 824000, 853000, 828000, 778000, 801000, 850000, 868000, 912000]
POS = [18.4, 18.1, 17.9, 17.6, 17.4, 17.2, 17.5, 17.8, 17.3, 17.1, 16.9, 16.9,
       16.6, 16.3, 16.0, 15.8, 15.5, 15.3, 15.6, 16.2, 15.7, 15.0, 14.6, 14.2]
BRANDED = [2580, 2700, 2770, 2880, 2930, 2990, 2870, 2750, 3040, 3190, 3360, 3860,
           3560, 3850, 3940, 4060, 4170, 4260, 4100, 3820, 3900, 4100, 4140, 4370]
AI_IMP = [None] * 18 + [48000, 61000, 74000, 92000, 118000, 141000]
AI_CLK = [None] * 23 + [2950]
SESS = [10800, 11500, 11900, 12500, 12800, 13200, 12700, 12200, 13700, 14500, 15500, 18100,
        16700, 18200, 18800, 19500, 20200, 20800, 20100, 18800, 19300, 20300, 20600, 21700]
KEV = [190, 205, 212, 224, 230, 238, 228, 220, 248, 263, 282, 330,
       304, 333, 344, 357, 370, 381, 368, 345, 353, 372, 398, 412]
REV = [27400, 29500, 30500, 32300, 33100, 34300, 32800, 31700, 35700, 37900, 40600, 47500,
       43800, 48000, 49500, 51400, 53300, 54900, 53000, 49700, 50800, 53600, 58900, 61800]
AIREF = [None, 40, 55, 70, 90, 110, 130, 150, 190, 240, 300, 420,
         470, 520, 580, 640, 700, 760, 810, 860, 920, 990, 1080, 1310]
RD = [610, 618, 627, 635, 644, 652, 660, 667, 676, 688, 701, 731,
      742, 750, 759, 768, 776, 785, 793, 801, 812, 824, 835, 842]
IDX = [410, 414, 418, 421, 425, 428, 431, 434, 438, 443, 447, 452,
       455, 459, 463, 466, 470, 474, 478, 482, 487, 490, 492, 486]
NOTES = {7: 'Summer slowdown', 11: 'Help desk metrics study published', 19: 'Core update, 3 blog posts dropped',
         21: 'Generative AI report live for all sites', 23: '6 thin tag pages noindexed'}

U = 'https://brightdesk.example'
PAGES = [
    # url, type, cluster, clicks, clicks last month, impressions, position, position last month, sessions, key events, AI impressions, updated, notes
    (U + '/', 'Home', 'Brand', 3900, 3700, 61000, 1.4, 1.5, 4600, 96, 3200, '2026-10-01', ''),
    (U + '/features/ticket-routing/', 'Feature', 'Features', 2140, 1810, 58000, 3.2, 4.1, 2480, 61, 9400, '2026-09-15', 'New screenshots in October'),
    (U + '/pricing/', 'Pricing', 'Brand', 1320, 1290, 21000, 2.1, 2.2, 1710, 88, 800, '2026-11-02', ''),
    (U + '/blog/help-desk-metrics/', 'Blog', 'Metrics', 1980, 2610, 120000, 4.8, 3.1, 2240, 9, 31000, '2025-06-10', 'AI Overview shows for the main query'),
    (U + '/compare/brightdesk-vs-zendesk/', 'Comparison', 'Comparisons', 640, 590, 38000, 7.4, 8.0, 720, 31, 5200, '2026-07-20', ''),
    (U + '/blog/customer-service-email-templates/', 'Blog', 'Templates', 1450, 1380, 142000, 6.1, 6.3, 1690, 22, 18000, '2026-03-04', ''),
    (U + '/blog/what-is-a-help-desk/', 'Blog', 'Basics', 880, 860, 96000, 2.6, 2.7, 1010, 14, 28000, '2026-05-12', 'Definition query, AI Overview above us'),
    (U + '/integrations/slack/', 'Integration', 'Integrations', 410, 395, 9800, 3.9, 4.0, 520, 2, 0, '2026-06-30', ''),
    (U + '/blog/sla-guide/', 'Blog', 'Metrics', 520, 505, 16000, 2.8, 2.9, 600, 9, 7600, '2024-11-20', ''),
    (U + '/features/ai-assistant/', 'Feature', 'Features', 310, 0, 12000, 9.2, None, 380, 12, 2100, '2026-10-28', 'Launched 28 October'),
    (U + '/blog/ticketing-system-small-business/', 'Blog', 'Buying guides', 760, 640, 47000, 5.3, 6.0, 880, 18, 9100, '2026-08-18', ''),
    (U + '/templates/sla-policy-template/', 'Template or tool', 'Templates', 1050, 870, 18500, 1.9, 2.0, 1200, 44, 1500, '2026-08-01', ''),
    (U + '/blog/omnichannel-support/', 'Blog', 'Basics', 180, 290, 26000, 11.5, 8.9, 210, 3, 4300, '2025-09-09', 'Dropped in the July core update'),
    (U + '/help/setup-email-forwarding/', 'Help article', 'Help', 2300, 2240, 31000, 1.6, 1.6, 2600, 3, 900, '2026-04-14', 'Customers looking for setup steps'),
    (U + '/blog/csat-vs-nps/', 'Blog', 'Metrics', 15, 12, 2400, 24.0, 26.0, 18, 0, 0, '2026-10-05', ''),
    (U + '/customers/', 'Case study', 'Brand', 95, 110, 2100, 3.0, 3.1, 140, 4, 0, '2026-02-10', ''),
    (U + '/features/reporting/', 'Feature', 'Features', 420, 400, 7600, 3.4, 3.4, 480, 19, 1200, '2026-09-01', ''),
    (U + '/blog/help-desk-software/', 'Blog', 'Buying guides', 990, 940, 88000, 8.6, 9.1, 1150, 24, 15000, '2026-06-02', ''),
]

MD_IN = ['Month', 'Clicks (Search Console)', 'Impressions', 'Average position', 'Branded clicks', 'AI feature impressions', 'AI feature clicks',
         'Organic sessions (GA4)', 'Organic key events', 'Organic revenue or pipeline value', 'AI assistant referral sessions', 'Referring domains',
         'Indexed pages', 'What happened (annotation)']
MD_FH = ['CTR', 'Non branded clicks', 'Key event rate', 'Clicks vs last month', 'Clicks vs last year', 'Data check']
MD_HEAD = MD_IN + MD_FH
MC = {h: L(i + 1) for i, h in enumerate(MD_HEAD)}
MD_F = tuple(range(len(MD_IN) + 1, len(MD_HEAD) + 1))

# KPI name, monthly data column header, kind, better, number format, target
KPIS = [
    ('Organic clicks', 'Clicks (Search Console)', 'count', 'Higher', '#,##0', 18000),
    ('Non branded clicks', 'Non branded clicks', 'count', 'Higher', '#,##0', 13500),
    ('Impressions', 'Impressions', 'count', 'Higher', '#,##0', 900000),
    ('CTR', 'CTR', 'rate', 'Higher', '0.00%', 0.021),
    ('Average position', 'Average position', 'position', 'Lower', '0.0', 14.0),
    ('AI feature impressions', 'AI feature impressions', 'count', 'Higher', '#,##0', 130000),
    ('AI feature clicks', 'AI feature clicks', 'count', 'Higher', '#,##0', 3000),
    ('Organic sessions', 'Organic sessions (GA4)', 'count', 'Higher', '#,##0', 21000),
    ('Organic key events', 'Organic key events', 'count', 'Higher', '#,##0', 480),
    ('Key event rate', 'Key event rate', 'rate', 'Higher', '0.00%', 0.022),
    ('Organic revenue or pipeline value', 'Organic revenue or pipeline value', 'count', 'Higher', '#,##0', 65000),
    ('AI assistant referral sessions', 'AI assistant referral sessions', 'count', 'Higher', '#,##0', 1000),
    ('Referring domains', 'Referring domains', 'count', 'Higher', '#,##0', 850),
    ('Indexed pages', 'Indexed pages', 'count', 'Higher', '#,##0', 500),
]

PR_IN = ['Page URL', 'Page type', 'Topic cluster', 'Clicks this month', 'Clicks last month', 'Impressions', 'Average position', 'Position last month',
         'Organic sessions', 'Key events', 'AI feature impressions', 'Last updated', 'Notes']
PR_FH = ['CTR', 'Click change', 'Click change %', 'Positions gained', 'Key event rate', 'Trend', 'Position band', 'Site CTR for the band',
         'Opportunity', 'Priority score', 'Priority', 'Report note', 'Win key', 'Loss key', 'Priority key', 'Data check']
PR_HEAD = PR_IN + PR_FH
PC = {h: L(i + 1) for i, h in enumerate(PR_HEAD)}
PR_F = tuple(range(len(PR_IN) + 1, len(PR_HEAD) + 1))


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def md(h):
    return rng(MDS, MC.get(h, h), MD_FIRST, MD_LAST)


def pr(h):
    return rng(PRS, PC.get(h, h), PR_FIRST, PR_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your report month, rules, priority weights, page types and lists. Change a blue value and every tab updates.')
    for c, w in zip('ABCDEFGHIJKLMN', [66, 14, 3, 26, 10, 10, 12, 12, 3, 20, 10, 3, 16, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A27'] = ('Priority score = search demand weight x impressions / full marks (up to 1) + business value weight x page type value / 5 + '
                 'conversion weight x key events / full marks (up to 1) + problem weight x the size of the click change (a 50% change or more earns '
                 'full marks). Pages with no issue get no priority. Site CTR for each position band is worked out from your own Page Report, never '
                 'from an industry table. Every threshold, weight and page type value here is an assumption of this kit for you to change.')
    ws['A27'].font = K.f(9, False, '777777', True)
    ws['A27'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A27:B38')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'PRIORITY WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(WEIGHTS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D9'], ws['E9'] = 'Total', '=SUM(E5:E8)'
    ws['E9'].fill, ws['E9'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=BD_F - 2, column=4, value='SITE CTR BY POSITION BAND (from the Page Report, pages with 100+ impressions)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Band', 'From', 'To', 'Clicks', 'Impressions', 'Site CTR']):
        ws.cell(row=BD_F - 1, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, lo, hi) in enumerate(BANDS):
        r = BD_F + i
        ws.cell(row=r, column=4, value=n)
        ws.cell(row=r, column=5, value=lo)
        ws.cell(row=r, column=6, value=hi)
        ws.cell(row=r, column=7, value=f'=SUMIFS({pr("D")},{pr("G")},">="&E{r},{pr("G")},"<="&F{r},{pr("F")},">=100")')
        ws.cell(row=r, column=8, value=f'=SUMIFS({pr("F")},{pr("G")},">="&E{r},{pr("G")},"<="&F{r},{pr("F")},">=100")')
        ws.cell(row=r, column=9, value=f'=IF(H{r}=0,"",G{r}/H{r})')
        for col in range(4, 10):
            c = ws.cell(row=r, column=col)
            c.border, c.font = K.BORDER, K.f(10)
            c.fill = K.FORMULA_FILL if col >= 7 else K.INPUT_FILL
        ws.cell(row=r, column=7).number_format = '#,##0'
        ws.cell(row=r, column=8).number_format = '#,##0'
        ws.cell(row=r, column=9).number_format = '0.00%'
    ws.column_dimensions['I'].width = 10
    ws['D19'] = 'Site key event rate (report month)'
    ws['D19'].font = K.f(10, True)
    ws['E19'] = f'=IFERROR(INDEX({md("Key event rate")},MATCH({RM},{md("A")},0)),"")'
    ws['E19'].number_format, ws['E19'].fill, ws['E19'].border = '0.00%', K.FORMULA_FILL, K.BORDER
    ws.cell(row=PT_F - 2, column=10, value='PAGE TYPES (value 1 to 5: assumptions)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Page type', 'Value']):
        ws.cell(row=PT_F - 1, column=10 + j, value=h).font = K.f(9, True, '555555')
    for i in range(PT_L - PT_F + 1):
        n, v = PTYPES[i] if i < len(PTYPES) else (None, None)
        cell(PT_F + i, 10, n)
        cell(PT_F + i, 11, v, True, '0')
    ws['M4'] = 'Plan status'
    ws['M4'].font = K.f(9, True, '555555')
    for i in range(6):
        cc = ws[f'M{5 + i}']
        cc.value = PLAN_ST[i] if i < len(PLAN_ST) else None
        cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def monthly_sheet(wb):
    ws = wb.create_sheet('Monthly Data')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Monthly data', f'One row per month. Rows 5 to {4 + len(MONTHS)} are DEMO rows for BrightDesk, a fictional help desk app (illustrative). 36 months ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Type each month\'s totals: Search Console (Performance and the generative AI report), GA4 (Organic Search channel and your AI '
                'referral channel), and one backlink tool. Leave a cell blank when you have no data. Search Console keeps about 16 months, so add a row every month.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [10, 11, 12, 9, 10, 11, 10, 11, 10, 12, 11, 10, 9, 30, 8, 11, 9, 10, 10, 30]
    K.header_row(ws, 4, MD_HEAD, formula_cols=MD_F, widths=widths)
    cols = [CLICKS, IMPR, POS, BRANDED, AI_IMP, AI_CLK, SESS, KEV, REV, AIREF, RD, IDX]
    for r in range(MD_FIRST, MD_LAST + 1):
        i = r - MD_FIRST
        if i < len(MONTHS):
            ws.cell(row=r, column=1, value=MONTHS[i])
            for k, series in enumerate(cols):
                if series[i] is not None:
                    ws.cell(row=r, column=2 + k, value=series[i])
            if i in NOTES:
                ws.cell(row=r, column=14, value=NOTES[i])
        e = f'A{r}=""'
        ws[f'O{r}'] = f'=IF(OR({e},N(C{r})=0),"",B{r}/C{r})'
        ws[f'P{r}'] = f'=IF(OR({e},B{r}=""),"",B{r}-N(E{r}))'
        ws[f'Q{r}'] = f'=IF(OR({e},N(H{r})=0,I{r}=""),"",I{r}/H{r})'
        prev = f'INDEX($B${MD_FIRST}:$B${MD_LAST},MATCH(EDATE(A{r},{{n}}),$A${MD_FIRST}:$A${MD_LAST},0))'
        ws[f'R{r}'] = f'=IF(OR({e},B{r}=""),"",IFERROR(B{r}/{prev.format(n=-1)}-1,""))'
        ws[f'S{r}'] = f'=IF(OR({e},B{r}=""),"",IFERROR(B{r}/{prev.format(n=-12)}-1,""))'
        ws[f'T{r}'] = (f'=IF({e},"",IF(DAY(A{r})<>1,"Use the first day of the month",IF(COUNTIF($A${MD_FIRST}:$A${MD_LAST},A{r})>1,"Same month twice",'
                       f'IF(B{r}="","Add the clicks",IF(N(E{r})>B{r},"Branded clicks above total clicks",IF(N(G{r})>N(F{r}),"AI clicks above AI impressions",'
                       f'IF(AND(D{r}<>"",OR(D{r}<1,D{r}>100)),"Average position must be 1 to 100",IF(N(I{r})>N(H{r}),"Key events above sessions","OK"))))))))')
    nf = {1: 'mmm yyyy', 2: '#,##0', 3: '#,##0', 4: '0.0', 5: '#,##0', 6: '#,##0', 7: '#,##0', 8: '#,##0', 9: '#,##0', 10: '#,##0', 11: '#,##0',
          12: '#,##0', 13: '#,##0', 15: '0.00%', 16: '#,##0', 17: '0.00%', 18: '+0.0%;-0.0%;0.0%', 19: '+0.0%;-0.0%;0.0%'}
    K.style_body(ws, MD_FIRST, MD_LAST, len(MD_HEAD), formula_cols=MD_F, number_formats=nf, wrap_cols=(14, 20))
    K.whole_number(ws, f'B{MD_FIRST}:C{MD_LAST}', 0, 1000000000, 'Whole numbers only.')
    for col in ('R', 'S'):
        t = f'{col}{MD_FIRST}:{col}{MD_LAST}'
        ws.conditional_formatting.add(t, FormulaRule(formula=[f'AND(ISNUMBER({col}{MD_FIRST}),{col}{MD_FIRST}>0)'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
        ws.conditional_formatting.add(t, FormulaRule(formula=[f'AND(ISNUMBER({col}{MD_FIRST}),{col}{MD_FIRST}<0)'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'A{MD_FIRST}:A{MD_LAST}', FormulaRule(formula=[f'A{MD_FIRST}={RM}'], fill=PatternFill('solid', fgColor='D9F2C4'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(f'T{MD_FIRST}:T{MD_LAST}', FormulaRule(formula=[f'AND(T{MD_FIRST}<>"",T{MD_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    return ws


def scorecard_sheet(wb):
    ws = wb.create_sheet('KPI Scorecard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'KPI scorecard', 'The report month from Settings against last month, the same month last year and your targets. Type targets in the yellow column.')
    ws['A3'] = f'="Report month: "&TEXT({RM},"mmmm yyyy")&"   |   "&{BRAND}&" ("&{SITE}&")"'
    ws['A3'].font = K.f(11, True, K.DEEP)
    head = ['KPI', 'Better when', 'This month', 'Last month', 'Same month last year', 'Change vs last month', 'Change vs last year', 'Target',
            'vs target', 'Status', 'Summary sentence (copy into the report)']
    K.header_row(ws, SC_FIRST - 1, head, formula_cols=(3, 4, 5, 6, 7, 9, 10, 11), widths=[30, 9, 12, 12, 12, 12, 12, 12, 9, 10, 100])
    mo = lambda n: f'IFERROR(INDEX({{rng}},MATCH(EDATE({RM},{n}),{md("A")},0))&"","")'
    for i, (name, col, kind, better, fmt, target) in enumerate(KPIS):
        r = SC_FIRST + i
        src = md(col)
        ws[f'A{r}'], ws[f'B{r}'], ws[f'H{r}'] = name, better, target
        for c_, n in (('C', 0), ('D', -1), ('E', -12)):
            mm = f'MATCH(EDATE({RM},{n}),{md("A")},0)'
            ws[f'{c_}{r}'] = f'=IFERROR(IF(INDEX({src},{mm})="","",INDEX({src},{mm})+0),"")'
        if kind == 'count':
            ws[f'F{r}'] = f'=IF(OR(C{r}="",D{r}="",N(D{r})=0),"",C{r}/D{r}-1)'
            ws[f'G{r}'] = f'=IF(OR(C{r}="",E{r}="",N(E{r})=0),"",C{r}/E{r}-1)'
            chg = '+0.0%;-0.0%;0.0%'
        else:
            ws[f'F{r}'] = f'=IF(OR(C{r}="",D{r}=""),"",C{r}-D{r})'
            ws[f'G{r}'] = f'=IF(OR(C{r}="",E{r}=""),"",C{r}-E{r})'
            chg = '+0.00%;-0.00%;0.00%' if kind == 'rate' else '+0.0;-0.0;0.0'
        ws[f'I{r}'] = f'=IF(OR(C{r}="",H{r}="",N(C{r})=0),"",IF(B{r}="Lower",H{r}/C{r},C{r}/H{r}))'
        ws[f'J{r}'] = f'=IF(C{r}="","No data",IF(H{r}="","No target",IF(I{r}>=1,"On track",IF(I{r}>={WATCH},"Watch","Off track"))))'
        mth = f'TEXT({RM},"mmm yyyy")'
        tgt = f'IF(H{r}="","",", target "&TEXT(H{r},"{fmt}"))'
        tail = f'&". "&J{r}&{tgt}&"."'
        if kind == 'count':
            body = (f'A{r}&": "&TEXT(C{r},"{fmt}")&" in "&{mth}&IF(F{r}="","",", "&IF(F{r}>=0,"up ","down ")&TEXT(ABS(F{r}),"0.0%")&" on last month")'
                    f'&IF(G{r}="","",IF(F{r}="",", "," and ")&IF(G{r}>=0,"up ","down ")&TEXT(ABS(G{r}),"0.0%")&" on last year"){tail}')
        elif kind == 'rate':
            body = (f'A{r}&": "&TEXT(C{r},"{fmt}")&" in "&{mth}&IF(F{r}="","",", "&IF(F{r}>=0,"up ","down ")&TEXT(ABS(F{r})*100,"0.00")&" points on last month")'
                    f'&IF(G{r}="","",IF(F{r}="",", "," and ")&IF(G{r}>=0,"up ","down ")&TEXT(ABS(G{r})*100,"0.00")&" points on last year"){tail}')
        else:
            body = (f'A{r}&": "&TEXT(C{r},"{fmt}")&" in "&{mth}&" (last month "&IF(D{r}="","no data",TEXT(D{r},"{fmt}"))&", last year "'
                    f'&IF(E{r}="","no data",TEXT(E{r},"{fmt}"))&"). Lower is better"{tail}')
        ws[f'K{r}'] = f'=IF(C{r}="",A{r}&": no data for "&{mth}&".",{body})'
        for c_ in 'CDEH':
            ws[f'{c_}{r}'].number_format = fmt
        ws[f'F{r}'].number_format = chg
        ws[f'G{r}'].number_format = chg
        ws[f'I{r}'].number_format = '0%'
    last = SC_FIRST + len(KPIS) - 1
    for r in range(SC_FIRST, last + 1):
        for col in range(1, 12):
            c = ws.cell(row=r, column=col)
            c.border = K.BORDER
            c.font = K.f(10, col == 1)
            c.fill = K.INPUT_FILL if col in (1, 2, 8) else K.FORMULA_FILL
            c.alignment = Alignment(vertical='top', wrap_text=col == 11)
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'B{SC_FIRST}:B{last}', '"Higher,Lower"')
    t = f'J{SC_FIRST}:J{last}'
    for v, fill, fc_ in (('On track', 'B7E4A0', '1F1F1F'), ('Watch', 'FFF4CC', '1F1F1F'), ('Off track', 'F8D7D3', '9B2C1F')):
        ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for col in ('F', 'G'):
        tt = f'{col}{SC_FIRST}:{col}{last}'
        ws.conditional_formatting.add(tt, FormulaRule(formula=[f'AND(ISNUMBER({col}{SC_FIRST}),OR(AND($B{SC_FIRST}="Higher",{col}{SC_FIRST}>0),AND($B{SC_FIRST}="Lower",{col}{SC_FIRST}<0)))'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
        ws.conditional_formatting.add(tt, FormulaRule(formula=[f'AND(ISNUMBER({col}{SC_FIRST}),OR(AND($B{SC_FIRST}="Higher",{col}{SC_FIRST}<0),AND($B{SC_FIRST}="Lower",{col}{SC_FIRST}>0)))'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    r = last + 2
    ws[f'A{r}'] = 'KPIs on track'
    ws[f'C{r}'] = f'=COUNTIF({t},"On track")'
    ws[f'A{r + 1}'] = 'KPIs to watch'
    ws[f'C{r + 1}'] = f'=COUNTIF({t},"Watch")'
    ws[f'A{r + 2}'] = 'KPIs off track'
    ws[f'C{r + 2}'] = f'=COUNTIF({t},"Off track")'
    for k in range(3):
        ws[f'A{r + k}'].font = K.f(10, True)
        ws[f'C{r + k}'].fill, ws[f'C{r + k}'].font, ws[f'C{r + k}'].border = K.FORMULA_FILL, K.f(11, True), K.BORDER
    ws[f'A{r + 4}'] = ('Changes for CTR and key event rate are in percentage points. The status compares this month with your target: On track at 100% or '
                       'more, Watch from the share on Settings, Off track below it. For average position, lower is better, so the sheet divides target by actual.')
    ws[f'A{r + 4}'].font = K.f(9, False, '777777', True)
    ws.freeze_panes = f'B{SC_FIRST}'
    return ws


def page_sheet(wb):
    ws = wb.create_sheet('Page Report')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Page report', f'One row per landing page for the report month. Rows 5 to {4 + len(PAGES)} are DEMO rows for BrightDesk (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Export Pages from Search Console (this month and last month), add sessions and key events from GA4 landing pages and AI feature impressions '
                'from the generative AI report. The grey columns find the trend, the first opportunity, a priority and a one line note for the report.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [42, 14, 14, 10, 10, 11, 9, 9, 10, 8, 10, 11, 26,
              8, 9, 9, 9, 8, 16, 11, 9, 40, 8, 8, 70, 8, 8, 8, 26]
    K.header_row(ws, 4, PR_HEAD, formula_cols=PR_F, widths=widths)
    c = PC
    for r in range(PR_FIRST, PR_LAST + 1):
        i = r - PR_FIRST
        if i < len(PAGES):
            row = list(PAGES[i])
            row[11] = d(row[11])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['CTR'] = f'=IF(OR({e},N(F{r})=0),"",N(D{r})/F{r})'
        f['Click change'] = f'=IF({e},"",N(D{r})-N(E{r}))'
        f['Click change %'] = f'=IF(OR({e},N(E{r})=0),"",N(D{r})/E{r}-1)'
        f['Positions gained'] = f'=IF(OR({e},G{r}="",H{r}=""),"",H{r}-G{r})'
        f['Key event rate'] = f'=IF(OR({e},N(I{r})=0),"",N(J{r})/I{r})'
        cp = g('Click change %')
        f['Trend'] = (f'=IF({e},"",IF(AND(N(E{r})=0,N(D{r})>0),"New",IF(MAX(N(D{r}),N(E{r}))<{SMALLC},"Too small to judge",'
                      f'IF({cp}>={TREND},"Growing",IF({cp}<=-{TREND},"Declining","Stable")))))')
        f['Position band'] = f'=IF(OR({e},G{r}=""),"",IF(G{r}<4,"1 to 3",IF(G{r}<11,"4 to 10",IF(G{r}<21,"11 to 20","21 and beyond"))))'
        f['Site CTR for the band'] = f'=IF({g("Position band")}="","",IFERROR(INDEX({S}!$I${BD_F}:$I${BD_F + 3},MATCH({g("Position band")},{S}!$D${BD_F}:$D${BD_F + 3},0))+0,""))'
        band = g('Site CTR for the band')
        ctr = g('CTR')
        ker = g('Key event rate')
        f['Opportunity'] = (f'=IF({e},"",IF(AND(N(E{r})>={LOSTMIN},{cp}<>"",N({cp})<=-{LOSTP}),"Lost clicks: check rankings, AI features and the page",'
                            f'IF(AND(G{r}>={SD_LO},G{r}<={SD_HI},N(F{r})>={MINIMP}),"Striking distance: improve it to reach the top 3",'
                            f'IF(AND(N(F{r})>={MINIMP},{band}<>"",{ctr}<>"",N({ctr})<N({band})*{LOWCTR}),"Low CTR: rewrite the title and description",'
                            f'IF(AND(N(I{r})>={CPSESS},{SITE_KER}<>"",N({ker})<{SITE_KER}*{CPRATE}),"Converts poorly: improve the offer and call to action",'
                            f'IF(AND(L{r}<>"",{DATE}-L{r}>{STALE}),"Stale: refresh it","No issue found: keep it fresh"))))))')
        op = g('Opportunity')
        tv = f'IFERROR(INDEX({PT_V},MATCH(B{r},{PT_N},0))+0,0)'
        sc = (f'{FW[0]}*MIN(1,N(F{r})/{IMPFULL})+{FW[1]}*{tv}/5+{FW[2]}*MIN(1,N(J{r})/{KEFULL})'
              f'+{FW[3]}*IF({cp}="",IF(AND(N(E{r})=0,N(D{r})>0),1,0),MIN(1,ABS(N({cp}))/0.5))')
        f['Priority score'] = f'=IF(OR({e},LEFT({op},2)="No"),"",ROUND({sc},0))'
        ps = g('Priority score')
        f['Priority'] = f'=IF({ps}="","",IF({ps}>={T_P1},"P1",IF({ps}>={T_P2},"P2","P3")))'
        path = f'IFERROR(MID(A{r},FIND("/",A{r},9),300),A{r})'
        f['Report note'] = (f'=IF({e},"",{path}&": "&TEXT(N(D{r}),"#,##0")&" clicks ("&IF({g("Trend")}="New","new this month",IF({cp}="","no data last month",'
                            f'IF(N({cp})>=0,"up ","down ")&TEXT(ABS(N({cp})),"0%")&" on last month"))&")"&IF(G{r}="","",", position "&TEXT(G{r},"0.0"))'
                            f'&IF(LEFT({op},2)="No",".",". "&LEFT({op},FIND(":",{op}&":")-1)&"."))')
        f['Win key'] = f'=IF(OR({e},N({g("Click change")})<=0),"",N({g("Click change")})*1000+(1000-ROW()))'
        f['Loss key'] = f'=IF(OR({e},N({g("Click change")})>=0),"",-N({g("Click change")})*1000+(1000-ROW()))'
        f['Priority key'] = f'=IF({ps}="","",{ps}*1000+(1000-ROW()))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({pr("A")},A{r})>1,"Same URL twice",IF(ISERROR(MATCH(B{r},{PT_N},0)),"Page type not on Settings",'
                           f'IF(N(D{r})>N(F{r}),"Clicks above impressions",IF(AND(G{r}<>"",OR(G{r}<1,G{r}>100)),"Position must be 1 to 100",'
                           f'IF(N(J{r})>N(I{r}),"Key events above sessions",IF(AND(L{r}<>"",L{r}>{DATE}),"Updated date is after Today","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PR_HEAD.index(h) + 1
    nf = {4: '#,##0', 5: '#,##0', 6: '#,##0', 7: '0.0', 8: '0.0', 9: '#,##0', 10: '#,##0', 11: '#,##0', 12: 'dd mmm yyyy',
          idx('CTR'): '0.00%', idx('Click change'): '+#,##0;-#,##0;0', idx('Click change %'): '+0%;-0%;0%', idx('Positions gained'): '+0.0;-0.0;0.0',
          idx('Key event rate'): '0.00%', idx('Site CTR for the band'): '0.00%', idx('Priority score'): '0', idx('Win key'): '0', idx('Loss key'): '0', idx('Priority key'): '0'}
    K.style_body(ws, PR_FIRST, PR_LAST, len(PR_HEAD), formula_cols=PR_F, number_formats=nf,
                 wrap_cols=(1, 13, idx('Opportunity'), idx('Report note'), idx('Data check')))
    for r in range(PR_FIRST, PR_FIRST + len(PAGES)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'B{PR_FIRST}:B{PR_LAST}', PT_N, 'Page types from Settings.')
    K.whole_number(ws, f'D{PR_FIRST}:F{PR_LAST}', 0, 1000000000, 'Whole numbers only.')
    oc = PC['Opportunity']
    for start, fill, fc_ in (('Lost', 'F8D7D3', '9B2C1F'), ('Stri', 'FFF4CC', '1F1F1F'), ('Low ', 'FCE5CD', '9B2C1F'), ('Conv', 'FCE5CD', '9B2C1F'),
                             ('Stal', 'EEEEEE', '555555'), ('No i', 'D9F2C4', '1F1F1F')):
        ws.conditional_formatting.add(f'{oc}{PR_FIRST}:{oc}{PR_LAST}', FormulaRule(formula=[f'LEFT({oc}{PR_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    tc = PC['Trend']
    for v, fill in (('Growing', 'D9F2C4'), ('Declining', 'F8D7D3'), ('New', 'DDEBF7')):
        ws.conditional_formatting.add(f'{tc}{PR_FIRST}:{tc}{PR_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    pc_ = PC['Priority']
    for v, fill in (('P1', 'F8D7D3'), ('P2', 'FCE5CD'), ('P3', 'FFF4CC')):
        ws.conditional_formatting.add(f'{pc_}{PR_FIRST}:{pc_}{PR_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    sc_ = PC['Priority score']
    ws.conditional_formatting.add(f'{sc_}{PR_FIRST}:{sc_}{PR_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=100, end_color='F4A79D'))
    cc = PC['Click change %']
    ws.conditional_formatting.add(f'{cc}{PR_FIRST}:{cc}{PR_LAST}', FormulaRule(formula=[f'AND(ISNUMBER({cc}{PR_FIRST}),{cc}{PR_FIRST}<0)'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{cc}{PR_FIRST}:{cc}{PR_LAST}', FormulaRule(formula=[f'AND(ISNUMBER({cc}{PR_FIRST}),{cc}{PR_FIRST}>0)'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
    dc = PC['Data check']
    ws.conditional_formatting.add(f'{dc}{PR_FIRST}:{dc}{PR_LAST}', FormulaRule(formula=[f'AND({dc}{PR_FIRST}<>"",{dc}{PR_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{PC["Data check"]}{PR_LAST}'
    return ws


SUM_T = 5      # executive summary rows
WIN_T = 11     # top wins table header row
LOS_T = 18     # top losses header row
PRI_T = 25     # top priorities header row


def summary_sheet(wb):
    ws = wb.create_sheet('Summary and Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Summary and plan', 'The executive summary, wins, losses and priorities write themselves. Type next month\'s plan at the bottom.')
    for col, w in zip('ABCDEFG', [6, 46, 12, 12, 70, 14, 14]):
        ws.column_dimensions[col].width = w
    ws['A4'] = 'EXECUTIVE SUMMARY (copy into the report, then add the why in your own words)'
    ws['A4'].font = K.f(10, True, K.DEEP)
    sc = lambda col, k: f"{SCS}!${col}${SC_FIRST + k}"
    lines = [
        f'={sc("K", 0)}',
        f'="Of "&COUNTA({SCS}!$A${SC_FIRST}:$A${SC_FIRST + len(KPIS) - 1})&" KPIs, "&{SCS}!$C${SC_FIRST + len(KPIS) + 1}&" are on track, "&{SCS}!$C${SC_FIRST + len(KPIS) + 2}'
        f'&" need watching and "&{SCS}!$C${SC_FIRST + len(KPIS) + 3}&" are off track."',
        f'="AI features in Google showed the site "&TEXT(N({sc("C", 5)}),"#,##0")&" times and sent "&TEXT(N({sc("C", 6)}),"#,##0")&" clicks. AI assistants sent "'
        f'&TEXT(N({sc("C", 11)}),"#,##0")&" sessions."',
        f'=IFERROR("Biggest win: "&INDEX({pr("Report note")},MATCH(LARGE({pr("Win key")},1),{pr("Win key")},0)),"Biggest win: none this month.")',
        f'=IFERROR("Biggest loss: "&INDEX({pr("Report note")},MATCH(LARGE({pr("Loss key")},1),{pr("Loss key")},0)),"Biggest loss: none this month.")',
    ]
    for k, fml in enumerate(lines):
        r = SUM_T + k
        ws[f'A{r}'] = k + 1
        ws[f'B{r}'] = fml
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=7)
        ws[f'B{r}'].fill, ws[f'B{r}'].font = K.FORMULA_FILL, K.f(10)
        ws[f'B{r}'].alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 30

    def ranked(top, title, key, cols, n=5):
        ws.cell(row=top - 1, column=1, value=title).font = K.f(10, True, K.DEEP)
        heads = ['#'] + [h for h, _ in cols]
        for j, h in enumerate(heads):
            cell = ws.cell(row=top, column=1 + j, value=h)
            cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
            cell.alignment = Alignment(wrap_text=True, vertical='center')
        for k in range(1, n + 1):
            r = top + k
            m = f'MATCH(LARGE({pr(key)},{k}),{pr(key)},0)'
            ws.cell(row=r, column=1, value=f'=IF(COUNT({pr(key)})<{k},"",{k})')
            for j, (_, src) in enumerate(cols):
                ws.cell(row=r, column=2 + j, value=f'=IF($A{r}="","",INDEX({pr(src)},{m}))')
            for j in range(1 + len(cols)):
                cell = ws.cell(row=r, column=1 + j)
                cell.fill, cell.font, cell.border = K.FORMULA_FILL, K.f(10), K.BORDER
                cell.alignment = Alignment(wrap_text=True, vertical='top')
    ranked(WIN_T, 'TOP 5 WINS (largest click gains)', 'Win key', [('Page', 'A'), ('Click change', 'Click change'), ('Clicks', 'D'), ('Report note', 'Report note')])
    ranked(LOS_T, 'TOP 5 LOSSES (largest click drops)', 'Loss key', [('Page', 'A'), ('Click change', 'Click change'), ('Clicks', 'D'), ('Report note', 'Report note')])
    ranked(PRI_T, 'TOP 5 PRIORITIES FOR NEXT MONTH', 'Priority key', [('Page', 'A'), ('Priority', 'Priority'), ('Score', 'Priority score'), ('Opportunity', 'Opportunity')])
    for top in (WIN_T, LOS_T):
        for k in range(1, 6):
            ws[f'C{top + k}'].number_format = '+#,##0;-#,##0;0'
            ws[f'D{top + k}'].number_format = '#,##0'
    ws.cell(row=PL_FIRST - 2, column=1, value='NEXT MONTH PLAN (type it)').font = K.f(10, True, K.DEEP)
    heads = ['#', 'Action', 'Owner', 'Due', 'Page or area', 'Status', 'Check']
    K.header_row(ws, PL_FIRST - 1, heads, formula_cols=(7,))
    plan = [
        ('Refresh the help desk metrics study with 2026 data and a clear answer at the top', 'Asha', '2026-12-18', '/blog/help-desk-metrics/', 'In progress'),
        ('Rewrite the title and description of the help desk definition page', 'Sam', '2026-12-12', '/blog/what-is-a-help-desk/', 'Planned'),
        ('Add a comparison table and customer proof to the Zendesk comparison', 'Asha', '2026-12-22', '/compare/brightdesk-vs-zendesk/', 'Planned'),
        ('Add a free trial call to action to the Slack integration page', 'Ravi', '2026-12-05', '/integrations/slack/', 'Planned'),
        ('Set up an AI assistants channel group in GA4', 'Ravi', '2026-11-28', 'GA4', 'Done'),
    ]
    for k in range(PL_N):
        r = PL_FIRST + k
        ws[f'A{r}'] = k + 1
        if k < len(plan):
            a, o, du, p, st = plan[k]
            ws[f'B{r}'], ws[f'C{r}'], ws[f'D{r}'], ws[f'E{r}'], ws[f'F{r}'] = a, o, d(du), p, st
        ws[f'G{r}'] = f'=IF(B{r}="","",IF(F{r}="Done","Done",IF(D{r}="","Add a due date",IF(D{r}<{DATE},"Overdue","Due in "&(D{r}-{DATE})&" days"))))'
    K.style_body(ws, PL_FIRST, PL_FIRST + PL_N - 1, len(heads), formula_cols=(7,), number_formats={4: 'dd mmm yyyy'}, wrap_cols=(2, 5))
    K.dropdown(ws, f'F{PL_FIRST}:F{PL_FIRST + PL_N - 1}', f'{S}!$M$5:$M$8')
    t = f'G{PL_FIRST}:G{PL_FIRST + PL_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Done"'], fill=PatternFill('solid', fgColor='B7E4A0')))
    return ws


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHI', [30, 14, 12, 3, 34, 10, 3, 3, 3]):
        ws.column_dimensions[col].width = w
    ws['A4'] = 'KPI TILES (report month)'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['KPI', 'This month', 'Status']):
        cell = ws.cell(row=5, column=1 + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for k, (name, _, _, _, fmt, _) in enumerate(KPIS):
        r = 6 + k
        ws[f'A{r}'] = f'={SCS}!A{SC_FIRST + k}'
        ws[f'B{r}'] = f'={SCS}!C{SC_FIRST + k}'
        ws[f'C{r}'] = f'={SCS}!J{SC_FIRST + k}'
        ws[f'B{r}'].number_format = fmt
        for cc in 'ABC':
            ws[f'{cc}{r}'].fill, ws[f'{cc}{r}'].border, ws[f'{cc}{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10, cc == 'B')
    t = f'C6:C{5 + len(KPIS)}'
    for v, fill in (('On track', 'B7E4A0'), ('Watch', 'FFF4CC'), ('Off track', 'F8D7D3')):
        ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    ws['E4'] = 'PAGES BY OPPORTUNITY'
    ws['E4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Opportunity', 'Pages']):
        cell = ws.cell(row=5, column=5 + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for k, o in enumerate(OPPS):
        r = 6 + k
        ws[f'E{r}'] = o
        ws[f'F{r}'] = f'=COUNTIF({pr("Opportunity")},E{r}&"*")'
        for cc in 'EF':
            ws[f'{cc}{r}'].fill, ws[f'{cc}{r}'].border, ws[f'{cc}{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10, cc == 'E')
    r0 = 6 + len(OPPS) + 1
    extra = [('Pages in the report', f'=COUNTIF({pr("A")},"?*")', '0'), ('P1 pages', f'=COUNTIF({pr("Priority")},"P1")', '0'),
             ('Growing pages', f'=COUNTIF({pr("Trend")},"Growing")', '0'), ('Declining pages', f'=COUNTIF({pr("Trend")},"Declining")', '0'),
             ('Share of report clicks from P1 pages', f'=IFERROR(SUMIF({pr("Priority")},"P1",{pr("D")})/SUM({pr("D")}),"")', '0%')]
    for k, (lab, fml, fmt) in enumerate(extra):
        r = r0 + k
        ws[f'E{r}'], ws[f'F{r}'] = lab, fml
        ws[f'F{r}'].number_format = fmt
        for cc in 'EF':
            ws[f'{cc}{r}'].fill, ws[f'{cc}{r}'].border, ws[f'{cc}{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10, cc == 'E')
    mdw = wb['Monthly Data']
    ch = LineChart()
    ch.title = 'Clicks and branded clicks by month'
    ch.add_data(Reference(mdw, min_col=2, min_row=4, max_row=MD_FIRST + len(MONTHS) - 1), titles_from_data=True)
    ch.add_data(Reference(mdw, min_col=5, min_row=4, max_row=MD_FIRST + len(MONTHS) - 1), titles_from_data=True)
    ch.set_categories(Reference(mdw, min_col=1, min_row=MD_FIRST, max_row=MD_FIRST + len(MONTHS) - 1))
    ch.height, ch.width = 8, 18
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.number_format = 'mmm yy'
    ch.legend.position = 'b'
    ch.legend.overlay = False
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.line.solidFill = K.GREEN
    ch.series[1].graphicalProperties.line.solidFill = '2B2B2B'
    ws.add_chart(ch, 'H4')
    ch2 = BarChart()
    ch2.title = 'AI feature impressions by month'
    ch2.add_data(Reference(mdw, min_col=6, min_row=MD_FIRST + 12, max_row=MD_FIRST + len(MONTHS) - 1), titles_from_data=False)
    ch2.set_categories(Reference(mdw, min_col=1, min_row=MD_FIRST + 12, max_row=MD_FIRST + len(MONTHS) - 1))
    ch2.legend = None
    ch2.height, ch2.width = 7, 18
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.number_format = 'mmm yy'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'H21')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    monthly_sheet(wb)
    scorecard_sheet(wb)
    page_sheet(wb)
    summary_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'BrightDesk, every page, .example URL, monthly number, target, owner and date in the demo are fictional and illustrative.', ''),
        ('Search Console data', 'Search Console keeps about 16 months of Performance data, the last 2 to 3 days are often incomplete, and the interface '
                                'exports up to 1,000 rows. Very rare queries are left out of the table for privacy.', 'https://developers.google.com/search/blog/2022/10/performance-data-deep-dive'),
        ('AI feature data', 'The generative AI performance report shows impressions of links to your site in AI Overviews and AI Mode. Google says it '
                            'reached all properties worldwide on 31 August 2026 and added clicks and CTR on 1 December 2026. The demo assumes November clicks are visible; '
                            'leave older months blank if your report has no history.', 'https://support.google.com/webmasters/answer/16984139'),
        ('Key events', 'GA4 calls the events you mark as important key events. Google Ads still uses the word conversions.', 'https://support.google.com/analytics/answer/13965727'),
        ('Assumptions', 'The trend, lost click, striking distance, low CTR, converts poorly and stale rules, the priority weights, page type values, '
                        'full marks, P1 and P2 thresholds, the Watch share and every target are assumptions of this kit. Tune them on Settings and the KPI Scorecard.', ''),
    ])
    K.start_here(
        wb, 'SEO Reporting Kit',
        [
            'This workbook writes most of a monthly SEO report for you: it compares every KPI with last month, last year and your target, writes a summary '
            'sentence for each, finds the pages that won and lost, names the first opportunity on every page and ranks next month\'s priorities.',
            f'A worked demo for a fictional help desk app ({len(MONTHS)} months of data, 14 KPIs, {len(PAGES)} pages and a 5 item plan) shows every number and '
            'sentence working. Replace it with your own data.',
        ],
        [
            ('Monthly Data', 'One row per month, 36 rows ready: Search Console, AI features, GA4, AI referrals, links and indexing, with CTR, non branded clicks and changes.'),
            ('KPI Scorecard', '14 KPIs for the report month with last month, last year, target, status and a summary sentence each.'),
            ('Page Report', 'One row per landing page, 500 rows ready: trend, band CTR, opportunity, priority and a report note.'),
            ('Summary and Plan', 'The executive summary, top 5 wins, losses and priorities, and next month\'s plan with due dates.'),
            ('Dashboard', 'KPI tiles, pages by opportunity and two charts.'),
            ('Settings', 'Report month, rules, priority weights, page type values and the site CTR by position band.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to explain changes, write the summary and plan, including a 5 prompt chained workflow.'),
            ('Checklist', 'The monthly reporting routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Monthly Data, Page Report and the plan.',
            'On Settings, set Today, your brand, domain and the report month (the first day of the month).',
            'Fill Monthly Data with at least 13 months so year on year works. Add one row every month.',
            'Type your targets on the KPI Scorecard once a quarter.',
            'Paste this month\'s and last month\'s page data into the Page Report.',
            'Read the Summary and Plan, add the why behind each change in your own words, and type next month\'s plan.',
            'Send the report with the Dashboard, then review the plan in the next month\'s report.',
        ],
        url,
    )
    order = ['Start Here', 'Monthly Data', 'KPI Scorecard', 'Page Report', 'Summary and Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'KPI Scorecard', 'header_row': SC_FIRST - 1, 'rows': len(KPIS),
           'cols': [1, 3, 4, 6, 8, 10],
           'formula_idx': [1, 2, 3, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    sc = wb['KPI Scorecard']
    for r in range(SC_FIRST, SC_FIRST + len(KPIS)):
        print([sc.cell(row=r, column=c).value for c in range(1, 11)])
        print('   ', sc.cell(row=r, column=11).value)
    for r in range(SC_FIRST + len(KPIS) + 1, SC_FIRST + len(KPIS) + 4):
        print(sc[f'A{r}'].value, sc[f'C{r}'].value)
    for row in table(wb, 'Page Report', PR_HEAD, PR_FIRST, len(PAGES), PC):
        print(row['Page URL'][27:], '|', row['CTR'], row['Click change %'], row['Trend'], row['Position band'], row['Site CTR for the band'], '|', row['Opportunity'],
              '|', row['Priority score'], row['Priority'], '|', row['Report note'], '|', row['Data check'])
    st = wb[S]
    print('bands', [(st[f'D{r}'].value, st[f'G{r}'].value, st[f'H{r}'].value, st[f'I{r}'].value) for r in range(BD_F, BD_F + 4)], 'site KER', st['E19'].value)
    sp = wb['Summary and Plan']
    for r in range(SUM_T, SUM_T + 5):
        print('SUM', sp[f'B{r}'].value)
    for top in (WIN_T, LOS_T, PRI_T):
        print([[sp.cell(row=top + k, column=c).value for c in range(1, 5)] for k in range(1, 6)])
    print([sp[f'G{r}'].value for r in range(PL_FIRST, PL_FIRST + 5)])
    mdw = wb['Monthly Data']
    print([[mdw.cell(row=r, column=c).value for c in range(15, 21)] for r in range(MD_FIRST + 20, MD_FIRST + 24)])
    dsh = wb['Dashboard']
    print([(dsh[f'E{r}'].value, dsh[f'F{r}'].value) for r in range(6, 6 + len(OPPS) + 6)])


def check(wb):
    """Assert the worked examples used in the guide."""
    sc = wb['KPI Scorecard']
    k = {sc[f'A{r}'].value: [sc.cell(row=r, column=c).value for c in range(1, 12)] for r in range(SC_FIRST, SC_FIRST + len(KPIS))}
    clk = k['Organic clicks']
    assert clk[2:5] == [18450, 17400, 15200] and round(clk[5], 3) == 0.060 and round(clk[6], 3) == 0.214 and round(clk[8], 3) == 1.025 and clk[9] == 'On track', clk
    assert clk[10] == 'Organic clicks: 18,450 in Nov 2026, up 6.0% on last month and up 21.4% on last year. On track, target 18,000.', clk[10]
    nb = k['Non branded clicks']
    assert nb[2] == 14080 and nb[9] == 'On track', nb
    ctr = k['CTR']
    assert ctr[10] == 'CTR: 2.02% in Nov 2026, up 0.02 points on last month and down 0.12 points on last year. Watch, target 2.10%.', ctr[10]
    pos = k['Average position']
    assert pos[9] == 'Watch' and pos[10] == 'Average position: 14.2 in Nov 2026 (last month 14.6, last year 16.9). Lower is better. Watch, target 14.0.', pos[10]
    ke = k['Organic key events']
    assert ke[2] == 412 and round(ke[8], 3) == 0.858 and ke[9] == 'Off track', ke
    ker = k['Key event rate']
    assert ker[9] == 'Off track' and abs(ker[2] - 412 / 21700) < 1e-9, ker
    aic = k['AI feature clicks']
    assert aic[10] == 'AI feature clicks: 2,950 in Nov 2026. Watch, target 3,000.', aic[10]
    air = k['AI assistant referral sessions']
    assert air[2] == 1310 and round(air[6], 3) == 2.119 and air[9] == 'On track', air
    counts = [sc[f'C{r}'].value for r in range(SC_FIRST + len(KPIS) + 1, SC_FIRST + len(KPIS) + 4)]
    assert counts == [6, 6, 2], counts
    rows = table(wb, 'Page Report', PR_HEAD, PR_FIRST, len(PAGES), PC)
    for row in rows:
        assert row['Data check'] == 'OK', (row['Page URL'], row['Data check'])
    p = {row['Page URL'].replace(U, ''): row for row in rows}
    m = p['/blog/help-desk-metrics/']
    assert m['Opportunity'].startswith('Lost clicks') and m['Priority score'] == 58 and m['Priority'] == 'P2', m
    assert m['Report note'] == '/blog/help-desk-metrics/: 1,980 clicks (down 24% on last month), position 4.8. Lost clicks.', m['Report note']
    assert p['/compare/brightdesk-vs-zendesk/']['Opportunity'].startswith('Striking distance') and p['/compare/brightdesk-vs-zendesk/']['Priority score'] == 72 and p['/compare/brightdesk-vs-zendesk/']['Priority'] == 'P1', p['/compare/brightdesk-vs-zendesk/']
    w = p['/blog/what-is-a-help-desk/']
    assert w['Opportunity'].startswith('Low CTR') and w['Position band'] == '1 to 3', w
    s = p['/integrations/slack/']
    assert s['Opportunity'].startswith('Converts poorly') and abs(s['Key event rate'] - 2 / 520) < 1e-9, s
    assert p['/blog/sla-guide/']['Opportunity'].startswith('Stale'), p['/blog/sla-guide/']
    assert p['/features/ai-assistant/']['Trend'] == 'New' and p['/blog/csat-vs-nps/']['Trend'] == 'Too small to judge'
    assert p['/features/ticket-routing/']['Trend'] == 'Growing' and p['/features/ticket-routing/']['Priority'] in ('', None)
    st = wb[S]
    band = {st[f'D{r}'].value: st[f'I{r}'].value for r in range(BD_F, BD_F + 4)}
    assert round(band['1 to 3'], 4) == round(w['Site CTR for the band'], 4) and abs(band['1 to 3'] - 13035 / 321000) < 1e-9, band
    sp = wb['Summary and Plan']
    assert sp[f'B{SUM_T + 1}'].value == 'Of 14 KPIs, 6 are on track, 6 need watching and 2 are off track.', sp[f'B{SUM_T + 1}'].value
    assert sp[f'B{SUM_T + 2}'].value == 'AI features in Google showed the site 141,000 times and sent 2,950 clicks. AI assistants sent 1,310 sessions.'
    assert sp[f'B{SUM_T + 3}'].value == 'Biggest win: /features/ticket-routing/: 2,140 clicks (up 18% on last month), position 3.2.', sp[f'B{SUM_T + 3}'].value
    assert sp[f'B{SUM_T + 4}'].value == 'Biggest loss: /blog/help-desk-metrics/: 1,980 clicks (down 24% on last month), position 4.8. Lost clicks.', sp[f'B{SUM_T + 4}'].value
    assert abs(wb[S]['E19'].value - 412 / 21700) < 1e-9 and p['/blog/help-desk-metrics/']['Positions gained'] == -1.7
    assert p['/blog/what-is-a-help-desk/']['Priority score'] == 53 and abs(w['CTR'] - 880 / 96000) < 1e-9
    assert sp[f'B{WIN_T + 1}'].value.endswith('/features/ticket-routing/') and sp[f'C{WIN_T + 1}'].value == 330, sp[f'B{WIN_T + 1}'].value
    assert sp[f'B{LOS_T + 1}'].value.endswith('/blog/help-desk-metrics/') and sp[f'C{LOS_T + 1}'].value == -630
    assert sp[f'B{PRI_T + 1}'].value.endswith('/compare/brightdesk-vs-zendesk/') and sp[f'D{PRI_T + 1}'].value == 72
    assert sp[f'B{PRI_T + 2}'].value.endswith('/blog/help-desk-metrics/')
    assert [sp[f'G{r}'].value for r in range(PL_FIRST, PL_FIRST + 5)] == ['Due in 9 days', 'Due in 3 days', 'Due in 13 days', 'Overdue', 'Done']
    dsh = wb['Dashboard']
    opp = {dsh[f'E{r}'].value: dsh[f'F{r}'].value for r in range(6, 6 + len(OPPS))}
    assert opp == {'Lost clicks': 2, 'Striking distance': 5, 'Low CTR': 1, 'Converts poorly': 2, 'Stale': 1, 'No issue found': 7}, opp
    assert k['AI feature impressions'][4] in ('', None), k['AI feature impressions']
    assert wb[S]['E9'].value == 100
    return rows
