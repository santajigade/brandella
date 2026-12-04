"""Search Console Insights Kit workbook (asset 31).

Query Data (500 rows): one row per query and page from a Search Console export, this period and the previous one. The
sheet works out CTR, branded or non branded, the query type (question, comparison, commercial, template or tool, topic),
the expected CTR for the position (an editable assumption curve on Settings), the CTR gap, how many pages share the query,
click and position change, the opportunity (cannibalisation, decline, low CTR, striking distance, question gap, long shot,
branded, hold), potential extra clicks, an Opportunity Score, a priority, the fix and a data check.
Pages: page level totals and the main issue. Regex Library: 22 ready patterns plus patterns built from your Settings lists.
Action Plan: the top 40 actions, sorted by itself. Change Log: what you changed and whether it worked after the wait.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

QD_FIRST, QD_LAST = 5, 504     # Query Data (500 rows)
PG_FIRST, PG_LAST = 5, 104     # Pages (100 rows)
AP_FIRST, AP_N = 6, 40         # Action Plan
CL_FIRST, CL_LAST = 5, 104     # Change Log (100 rows)
S = 'Settings'
QDS, PGS, APS, CLS = "'Query Data'", 'Pages', "'Action Plan'", "'Change Log'"

RULES = [
    ('Your brand name', 'LedgerLeaf', '@'),
    ('Your website domain (no https, no www)', 'ledgerleaf.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 7), 'dd mmm yyyy'),
    ('Ignore rows with fewer impressions than this', 100, '#,##0'),
    ('Striking distance starts at position', 4, '0'),
    ('Striking distance ends at position', 20, '0'),
    ('Target position for striking distance and question gaps', 3, '0'),
    ('Low CTR when CTR is below this share of the expected CTR (positions 1 to 10)', 0.6, '0%'),
    ('Decline when clicks fell by at least', 0.3, '0%'),
    ('Only check declines when previous clicks were at least', 20, '0'),
    ('Potential extra clicks that earn full marks', 500, '#,##0'),
    ('P1 when the Opportunity Score is at least', 75, '0'),
    ('P2 when at least', 60, '0'),
    ('P3 when at least (below = P4)', 40, '0'),
    ('Review a change after this many days', 28, '0'),
    ('A change is a win when clicks rose by at least', 0.2, '0%'),
]
(BRAND, SITE, DATE, MINIMP, SLOW, SHIGH, TPOS, LOWRATIO, DECL, MINPREV, FULL, T_P1, T_P2, T_P3, WAITD, WIN) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [('Potential extra clicks', 40), ('Business value of the page', 25), ('Closeness to the top 3', 20), ('Non branded query', 15)]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
# Expected CTR by position: kit ASSUMPTIONS, not Google data. Replace with your own non branded curve (shown next to it).
CURVE = [(1, '1', 0.25), (2, '2', 0.14), (3, '3', 0.10), (4, '4', 0.07), (5, '5', 0.05), (6, '6', 0.04), (7, '7', 0.03),
         (8, '8', 0.025), (9, '9', 0.02), (10, '10', 0.018), (11, '11 to 20', 0.01), (21, '21 and lower', 0.005)]
CV_F = 15
CV_L = CV_F + len(CURVE) - 1
CV_LOW, CV_CTR = f'{S}!$H${CV_F}:$H${CV_L}', f'{S}!$J${CV_F}:$J${CV_L}'
OPPS = [
    ('Cannibalisation', 'Two or more of your pages show for this query. Pick one page, make it the best answer, and merge or link the other to it.'),
    ('Decline', 'Compare the two periods: position, page changes, new SERP features or an AI Overview, seasonality. Fix the cause, not the symptom.'),
    ('Low CTR', 'Rewrite the title and meta description around the query, check rich results and the date shown, and make the result worth the click.'),
    ('Striking distance', 'Improve the page for this query: answer it early, add depth and examples, add internal links with descriptive anchors.'),
    ('Question gap', 'Add a clear, direct answer under a question heading on the best page, or write a focused new page if none fits.'),
    ('Long shot', 'Not in reach yet. Needs a stronger, dedicated page. Park it unless the business value is high.'),
    ('Branded: monitor', 'Your brand query. Keep brand pages accurate and fast. Watch for drops, they can mean a site or reputation problem.'),
    ('Hold: performing', 'Ranking and CTR look healthy for the position. No action now.'),
    ('Too little data', 'Too few impressions to judge. Wait for more data or widen the date range.'),
]
OP_F = 31
OP_L = OP_F + len(OPPS) - 1
OP_N, OP_T = f'{S}!$H${OP_F}:$H${OP_L}', f'{S}!$I${OP_F}:$I${OP_L}'
ZERO = ['Too little data', 'Branded: monitor', 'Hold: performing', 'Long shot']
BRANDS = ['ledgerleaf', 'ledger leaf', 'ledgerleef']
QWORDS = ['how', 'what', 'why', 'when', 'where', 'who', 'which', 'can', 'does', 'do', 'is', 'are', 'should', 'will']
COMPW = ['vs', 'versus', 'alternative', 'alternatives', 'best', 'top', 'compare', 'comparison', 'review', 'reviews']
COMMW = ['price', 'pricing', 'cost', 'buy', 'cheap', 'discount', 'free trial', 'software', 'app']
TOOLW = ['template', 'calculator', 'checker', 'generator', 'tool', 'spreadsheet', 'example']
PTYPES = ['Home', 'Feature', 'Pricing', 'Template', 'Tool', 'Guide', 'Blog', 'Comparison', 'Other']
STATUSES = ['New', 'Planned', 'In progress', 'Done', 'Ignore']
COMPS = ['quickbooks', 'xero', 'freshbooks']
CHANGES = ['Title and meta', 'Content update', 'New section', 'Internal links', 'Merged pages', 'Redirect', 'Schema']
BR_R, QW_R, CO_R, CM_R, TL_R = (f'{S}!${c}$5:${c}$20' for c in 'MNOPQ')
PT_R, ST_R, CP_R, CH_R = f'{S}!$R$5:$R$16', f'{S}!$S$5:$S$12', f'{S}!$T$5:$T$12', f'{S}!$U$5:$U$14'

# Demo: LedgerLeaf, a fictional accounting app for small businesses (ledgerleaf.example). All numbers are illustrative.
U = 'https://ledgerleaf.example/'
ROWS = [
    # query, page, clicks, impressions, position, prev clicks, prev impressions, prev position, page type, business value, status, notes
    ('ledgerleaf', U, 900, 2000, 1.1, 880, 1950, 1.1, 'Home', 3, 'New', ''),
    ('ledgerleaf login', U + 'login/', 400, 900, 1.0, 410, 920, 1.0, 'Other', 2, 'New', ''),
    ('small business accounting software', U + 'features/', 120, 9000, 6.4, 130, 8800, 6.2, 'Feature', 5, 'New', 'Main money query'),
    ('accounting software for freelancers', U + 'blog/freelancer-accounting/', 60, 3000, 11.5, 55, 2900, 12.0, 'Blog', 4, 'New', ''),
    ('how to do bookkeeping for a small business', U + 'guides/bookkeeping-basics/', 250, 5000, 4.8, 240, 4800, 5.0, 'Guide', 3, 'New', ''),
    ('invoice template', U + 'templates/invoice/', 300, 12000, 8.2, 280, 11500, 8.5, 'Template', 4, 'Planned', ''),
    ('invoice template', U + 'blog/how-to-write-an-invoice/', 40, 6000, 14.3, 45, 5800, 14.0, 'Blog', 2, 'New', ''),
    ('payroll software uk', U + 'payroll/', 30, 2500, 18.6, 35, 2400, 17.9, 'Feature', 5, 'New', ''),
    ('quickbooks alternative', U + 'compare/quickbooks-alternative/', 80, 4000, 5.2, 160, 4200, 3.1, 'Comparison', 5, 'New', 'Dropped after a rival update'),
    ('what is double entry bookkeeping', U + 'blog/double-entry/', 20, 1500, 24.0, 18, 1400, 25.0, 'Blog', 2, 'New', ''),
    ('vat return deadline', U + 'blog/vat-deadlines/', 5, 60, 9.0, 4, 50, 10.0, 'Blog', 2, 'New', ''),
    ('ledgerleaf pricing', U + 'pricing/', 220, 600, 1.4, 200, 560, 1.4, 'Pricing', 5, 'New', ''),
    ('best accounting app for small business', U + 'features/', 45, 3500, 9.6, 50, 3400, 9.1, 'Feature', 5, 'New', ''),
    ('receipt scanner app', U + 'features/receipt-scanning/', 300, 4000, 2.1, 290, 3900, 2.2, 'Feature', 4, 'New', ''),
    ('cash flow forecast template', U + 'templates/cash-flow/', 700, 7000, 2.8, 650, 6800, 2.9, 'Template', 4, 'New', ''),
    ('how to calculate gross profit', U + 'tools/gross-profit-calculator/', 150, 2000, 3.4, 140, 1900, 3.5, 'Tool', 3, 'New', ''),
    ('expense tracking for contractors', U + 'blog/contractor-expenses/', 12, 1800, 33.0, 10, 1700, 35.0, 'Blog', 3, 'New', ''),
    ('ledger leaf reviews', U + 'reviews/', 60, 300, 3.9, 55, 280, 4.0, 'Other', 4, 'New', ''),
    ('sole trader tax deductions', U + 'blog/sole-trader-deductions/', 100, 2600, 7.5, 140, 2500, 6.1, 'Blog', 3, 'New', ''),
    ('chart of accounts template', U + 'templates/chart-of-accounts/', 0, 150, 45.0, 0, 120, 48.0, 'Template', 3, 'New', ''),
    ('accounting software for freelancers', U + 'features/', 10, 900, 15.2, 12, 850, 15.0, 'Feature', 5, 'New', ''),
]
PAGES = [
    U, U + 'features/', U + 'templates/invoice/', U + 'blog/how-to-write-an-invoice/', U + 'compare/quickbooks-alternative/',
    U + 'guides/bookkeeping-basics/', U + 'payroll/', U + 'blog/freelancer-accounting/', U + 'features/receipt-scanning/', U + 'pricing/',
]
CHANGELOG = [
    # date changed, page, main query, what changed, clicks before, position before, clicks after, position after, notes
    ('2026-10-12', U + 'templates/cash-flow/', 'cash flow forecast template', 'Title and meta', 520, 3.0, 700, 2.8, 'Added "free" and the format to the title'),
    ('2026-10-20', U + 'blog/sole-trader-deductions/', 'sole trader tax deductions', 'Content update', 150, 6.0, 100, 7.5, 'Cut the long examples section'),
    ('2026-11-02', U + 'guides/bookkeeping-basics/', 'how to do bookkeeping for a small business', 'New section', 230, 5.1, 250, 4.8, ''),
    ('2026-11-20', U + 'features/', 'small business accounting software', 'Internal links', 125, 6.3, None, None, 'Linked from 12 guides'),
]

QD_IN = ['Query', 'Page', 'Clicks', 'Impressions', 'Average position', 'Clicks (previous)', 'Impressions (previous)', 'Position (previous)',
         'Page type', 'Business value (1 to 5)', 'Status', 'Notes']
QD_FH = ['CTR', 'Branded?', 'Query type', 'Expected CTR', 'CTR vs expected', 'Pages for this query', 'Click change', 'Position change',
         'Opportunity', 'Potential extra clicks', 'Opportunity Score (0 to 100)', 'Priority', 'Fix', 'Action key', 'Data check']
QD_HEAD = QD_IN + QD_FH
QC = {h: L(i + 1) for i, h in enumerate(QD_HEAD)}
QD_F = tuple(range(len(QD_IN) + 1, len(QD_HEAD) + 1))

PG_FH = ['Queries', 'Clicks', 'Impressions', 'CTR', 'Average position', 'Branded share of clicks', 'Opportunities', 'Potential extra clicks', 'Main issue']
PG_HEAD = ['Page URL'] + PG_FH

CL_IN = ['Date changed', 'Page', 'Main query', 'What you changed', 'Clicks before (28 days)', 'Position before', 'Clicks after (28 days)', 'Position after', 'Notes']
CL_FH = ['Review on', 'Click change', 'Result']
CL_HEAD = CL_IN + CL_FH


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def qd(h):
    return rng(QDS, QC.get(h, h), QD_FIRST, QD_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def any_in(lst, text):
    return f'SUMPRODUCT(({lst}<>"")*ISNUMBER(SEARCH({lst},{text})))'


def any_word(lst, text):
    return f'SUMPRODUCT(({lst}<>"")*ISNUMBER(SEARCH(" "&{lst}&" "," "&LOWER(TRIM({text}))&" ")))'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, the expected CTR curve, fixes and word lists. Change a blue value and every row updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRSTU', [64, 14, 3, 30, 9, 3, 3, 16, 70, 11, 13, 3, 14, 12, 14, 14, 14, 14, 13, 13, 16]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A23'] = ('Opportunity Score = potential clicks weight x potential extra clicks / full marks (up to 1) + business value weight x value / 5 + '
                 'closeness weight x how close the position is to the top 3 (1 at position 4 or better, 0 below position 20) + the non branded weight '
                 'for non branded queries. Rows marked Too little data, Branded, Hold or Long shot score 0. The expected CTR curve is an ASSUMPTION of '
                 'this kit, not Google data: click through rates differ a lot by query, SERP features and AI Overviews. Replace it with your own non '
                 'branded CTR by position, which the sheet works out next to it. Every weight, threshold and wait here is an assumption to tune.')
    ws['A23'].font = K.f(9, False, '777777', True)
    ws['A23'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A23:B40')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'OPPORTUNITY SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D9'], ws['E9'] = 'Total', '=SUM(E5:E8)'
    ws['E9'].fill, ws['E9'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=CV_F - 2, column=8, value='EXPECTED CTR BY POSITION (an assumption: replace it with your own curve)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['From position', 'Positions', 'Assumed CTR', 'Your non branded CTR']):
        c = ws.cell(row=CV_F - 1, column=8 + j, value=h)
        c.font = K.f(9, True, '555555')
        c.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[CV_F - 1].height = 26
    for i, (lo, lab, ctr) in enumerate(CURVE):
        r = CV_F + i
        cell(r, 8, lo, False, '0')
        cell(r, 9, lab)
        cell(r, 10, ctr, True, '0.0%')
        hi = f'H{r + 1}' if i < len(CURVE) - 1 else '1000'
        clicks = f'SUMIFS({qd("C")},{qd("E")},">="&H{r},{qd("E")},"<"&{hi},{qd("Branded?")},"Non branded",{qd("D")},">="&{MINIMP})'
        imps = f'SUMIFS({qd("D")},{qd("E")},">="&H{r},{qd("E")},"<"&{hi},{qd("Branded?")},"Non branded",{qd("D")},">="&{MINIMP})'
        c = ws.cell(row=r, column=11, value=f'=IF({imps}=0,"",{clicks}/{imps})')
        c.fill, c.border, c.font, c.number_format = K.FORMULA_FILL, K.BORDER, K.f(10), '0.0%'
    ws.cell(row=OP_F - 2, column=8, value='OPPORTUNITY TYPES AND FIXES (edit the fix text freely)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Opportunity', 'Fix']):
        ws.cell(row=OP_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, t) in enumerate(OPPS):
        cell(OP_F + i, 8, n)
        cell(OP_F + i, 9, t)
        ws.row_dimensions[OP_F + i].height = 28
    ws['M3'] = 'WORD LISTS (used by the formulas and the Regex Library)'
    ws['M3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('M', 'Brand terms', BRANDS, 16), ('N', 'Question words', QWORDS, 16), ('O', 'Comparison words', COMPW, 16),
                            ('P', 'Commercial words', COMMW, 16), ('Q', 'Template or tool words', TOOLW, 16), ('R', 'Page types', PTYPES, 12),
                            ('S', 'Status', STATUSES, 8), ('T', 'Competitor names', COMPS, 8), ('U', 'Change types', CHANGES, 10)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        ws[f'{col}4'].alignment = Alignment(wrap_text=True)
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws.row_dimensions[4].height = 30
    return ws


def query_sheet(wb):
    ws = wb.create_sheet('Query Data')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Query data', f'One row per query and page. Rows 5 to {4 + len(ROWS)} are DEMO rows for LedgerLeaf, a fictional accounting app (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Paste a query and page export for this period and the previous one (Search Console compare mode, Looker Studio or the API). '
                'Add the page type and a business value from 1 to 5. The grey columns find the opportunity, estimate the extra clicks and name the fix.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [34, 36, 8, 10, 9, 9, 10, 9, 11, 9, 11, 22,
              7, 11, 14, 9, 9, 8, 8, 8, 18, 10, 10, 8, 44, 9, 26]
    K.header_row(ws, 4, QD_HEAD, formula_cols=QD_F, widths=widths)
    c = QC
    tgt_ctr = f'INDEX({CV_CTR},MATCH({TPOS},{CV_LOW},1))'
    for r in range(QD_FIRST, QD_LAST + 1):
        i = r - QD_FIRST
        if i < len(ROWS):
            for col, v in enumerate(ROWS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['CTR'] = f'=IF(OR({e},N(D{r})=0),"",C{r}/D{r})'
        f['Branded?'] = f'=IF({e},"",IF({any_in(BR_R, f"A{r}")}>0,"Branded","Non branded"))'
        fw = f'LOWER(LEFT(TRIM(A{r}),FIND(" ",TRIM(A{r})&" ")-1))'
        f['Query type'] = (f'=IF({e},"",IF(OR(COUNTIF({QW_R},{fw})>0,ISNUMBER(FIND("?",A{r}))),"Question",IF({any_word(CO_R, f"A{r}")}>0,"Comparison",'
                           f'IF({any_word(TL_R, f"A{r}")}>0,"Template or tool",IF({any_word(CM_R, f"A{r}")}>0,"Commercial","Topic")))))')
        f['Expected CTR'] = f'=IF(OR({e},N(E{r})<1),"",IFERROR(INDEX({CV_CTR},MATCH(E{r},{CV_LOW},1)),""))'
        f['CTR vs expected'] = f'=IF(OR({g("CTR")}="",{g("Expected CTR")}=""),"",{g("CTR")}-{g("Expected CTR")})'
        f['Pages for this query'] = f'=IF({e},"",COUNTIF({qd("A")},A{r}))'
        f['Click change'] = f'=IF(OR({e},F{r}=""),"",C{r}-F{r})'
        f['Position change'] = f'=IF(OR({e},H{r}=""),"",ROUND(H{r}-E{r},1))'
        ctr, exp = g('CTR'), g('Expected CTR')
        top = f'_xlfn.MAXIFS({qd("C")},{qd("A")},A{r})'
        f['Opportunity'] = (f'=IF({e},"",IF(N(D{r})<{MINIMP},"Too little data",IF(AND({g("Pages for this query")}>1,N(C{r})<{top}),"Cannibalisation",'
                            f'IF({g("Branded?")}="Branded","Branded: monitor",IF(AND(N(F{r})>={MINPREV},N(F{r})>0),IF((N(C{r})-F{r})/F{r}<=-{DECL},"Decline",'
                            f'IF(AND(E{r}<=10,{ctr}<{exp}*{LOWRATIO}),"Low CTR",IF(AND(E{r}>={SLOW},E{r}<={SHIGH}),"Striking distance",'
                            f'IF(AND({g("Query type")}="Question",E{r}>{SHIGH}),"Question gap",IF(E{r}>{SHIGH},"Long shot","Hold: performing"))))),'
                            f'IF(AND(E{r}<=10,{ctr}<{exp}*{LOWRATIO}),"Low CTR",IF(AND(E{r}>={SLOW},E{r}<={SHIGH}),"Striking distance",'
                            f'IF(AND({g("Query type")}="Question",E{r}>{SHIGH}),"Question gap",IF(E{r}>{SHIGH},"Long shot","Hold: performing")))))))))')
        op = g('Opportunity')
        f['Potential extra clicks'] = (f'=IF({e},"",ROUND(IF({op}="Decline",F{r}-C{r},IF({op}="Low CTR",D{r}*({exp}-{ctr}),'
                                       f'IF(OR({op}="Striking distance",{op}="Question gap"),MAX(0,D{r}*({tgt_ctr}-{ctr})),0))),0))')
        pot = g('Potential extra clicks')
        zero = 'OR(' + ','.join(f'{op}="{z}"' for z in ZERO) + ')'
        sc = (f'{FW[0]}*MIN(1,{pot}/{FULL})+{FW[1]}*N(J{r})/5+{FW[2]}*MAX(0,MIN(1,(21-E{r})/17))+{FW[3]}*({g("Branded?")}="Non branded")')
        f['Opportunity Score (0 to 100)'] = f'=IF({e},"",IF({zero},0,ROUND({sc},0)))'
        osc = g('Opportunity Score (0 to 100)')
        f['Priority'] = f'=IF(OR({e},N({osc})=0),"",IF({osc}>={T_P1},"P1",IF({osc}>={T_P2},"P2",IF({osc}>={T_P3},"P3","P4"))))'
        f['Fix'] = f'=IF({e},"",IFERROR(INDEX({OP_T},MATCH({op},{OP_N},0)),""))'
        f['Action key'] = f'=IF(OR({e},N({osc})=0),"",{osc}*1000+(1000-ROW()))'
        f['Data check'] = (f'=IF({e},"",IF(TRIM(B{r})="","Add the page",IF(N(C{r})>N(D{r}),"Clicks above impressions",IF(N(E{r})<1,"Position must be 1 or more",'
                           f'IF(COUNTIFS({qd("A")},A{r},{qd("B")},B{r})>1,"Same query and page twice",IF(AND(F{r}<>"",N(F{r})>N(G{r})),"Previous clicks above previous impressions",'
                           f'IF(OR(N(J{r})<1,N(J{r})>5),"Business value must be 1 to 5","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: QD_HEAD.index(h) + 1
    nf = {3: '#,##0', 4: '#,##0', 5: '0.0', 6: '#,##0', 7: '#,##0', 8: '0.0', 10: '0', idx('CTR'): '0.0%', idx('Expected CTR'): '0.0%',
          idx('CTR vs expected'): '+0.0%;-0.0%;0.0%', idx('Pages for this query'): '0', idx('Click change'): '+#,##0;-#,##0;0',
          idx('Position change'): '+0.0;-0.0;0.0', idx('Potential extra clicks'): '#,##0', idx('Opportunity Score (0 to 100)'): '0', idx('Action key'): '0'}
    K.style_body(ws, QD_FIRST, QD_LAST, len(QD_HEAD), formula_cols=QD_F, number_formats=nf, wrap_cols=(1, 2, 12, idx('Opportunity'), idx('Fix'), idx('Data check')))
    for r in range(QD_FIRST, QD_FIRST + len(ROWS)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'I{QD_FIRST}:I{QD_LAST}', PT_R, 'Page types from Settings.')
    K.dropdown(ws, f'J{QD_FIRST}:J{QD_LAST}', '"1,2,3,4,5"', '5 = a page that makes money (product, pricing, demo), 1 = little business value.')
    K.dropdown(ws, f'K{QD_FIRST}:K{QD_LAST}', ST_R)
    oc = QC['Opportunity']
    for start, fill, fc_ in (('Cann', 'F8D7D3', '9B2C1F'), ('Decl', 'F8D7D3', '9B2C1F'), ('Low ', 'FCE5CD', '9B2C1F'), ('Stri', 'FFF4CC', '1F1F1F'),
                             ('Ques', 'FFF4CC', '1F1F1F'), ('Bran', 'EEEEEE', '555555'), ('Hold', 'D9F2C4', '1F1F1F'), ('Too ', 'EEEEEE', '777777'), ('Long', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{oc}{QD_FIRST}:{oc}{QD_LAST}', FormulaRule(formula=[f'LEFT({oc}{QD_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    sc = QC['Opportunity Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{QD_FIRST}:{sc}{QD_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=100, end_color='8BC34A'))
    gc = QC['CTR vs expected']
    ws.conditional_formatting.add(f'{gc}{QD_FIRST}:{gc}{QD_LAST}', FormulaRule(formula=[f'AND({gc}{QD_FIRST}<>"",{gc}{QD_FIRST}<0)'], font=Font(name=K.FONT, color='9B2C1F')))
    ws.conditional_formatting.add(f'{gc}{QD_FIRST}:{gc}{QD_LAST}', FormulaRule(formula=[f'AND({gc}{QD_FIRST}<>"",{gc}{QD_FIRST}>0)'], font=Font(name=K.FONT, color='3D7F12')))
    pc = QC['Priority']
    for v, fill in (('P1', 'F8D7D3'), ('P2', 'FCE5CD'), ('P3', 'FFF4CC')):
        ws.conditional_formatting.add(f'{pc}{QD_FIRST}:{pc}{QD_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    dc = QC['Data check']
    ws.conditional_formatting.add(f'{dc}{QD_FIRST}:{dc}{QD_LAST}', FormulaRule(formula=[f'AND({dc}{QD_FIRST}<>"",{dc}{QD_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{QC["Data check"]}{QD_LAST}'
    return ws


def pages_sheet(wb):
    ws = wb.create_sheet('Pages')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Pages', f'One row per page. Rows 5 to {4 + len(PAGES)} are DEMO rows (illustrative). 100 rows ready. Totals come from Query Data.')
    ws['A2'].font = K.f(10, True, 'B45309')
    K.header_row(ws, 4, PG_HEAD, formula_cols=tuple(range(2, 11)), widths=[46, 9, 10, 12, 8, 10, 11, 12, 12, 28])
    pg, cl, im, ps, br, sc, pt, op = qd('B'), qd('C'), qd('D'), qd('E'), qd('Branded?'), qd('Opportunity Score (0 to 100)'), qd('Potential extra clicks'), qd('Opportunity')
    for r in range(PG_FIRST, PG_LAST + 1):
        i = r - PG_FIRST
        if i < len(PAGES):
            ws.cell(row=r, column=1, value=PAGES[i])
        e = f'A{r}=""'
        ws[f'B{r}'] = f'=IF({e},"",COUNTIF({pg},A{r}))'
        ws[f'C{r}'] = f'=IF({e},"",SUMIF({pg},A{r},{cl}))'
        ws[f'D{r}'] = f'=IF({e},"",SUMIF({pg},A{r},{im}))'
        ws[f'E{r}'] = f'=IF(OR({e},N(D{r})=0),"",C{r}/D{r})'
        ws[f'F{r}'] = f'=IF(OR({e},N(D{r})=0),"",SUMPRODUCT(({pg}=A{r})*{ps}*{im})/D{r})'
        ws[f'G{r}'] = f'=IF(OR({e},N(C{r})=0),"",SUMIFS({cl},{pg},A{r},{br},"Branded")/C{r})'
        ws[f'H{r}'] = f'=IF({e},"",COUNTIFS({pg},A{r},{sc},">0"))'
        ws[f'I{r}'] = f'=IF({e},"",SUMIF({pg},A{r},{pt}))'
        ws[f'J{r}'] = (f'=IF({e},"",IF(B{r}=0,"Not in Query Data",IF(COUNTIFS({pg},A{r},{op},"Cannibalisation")>0,"Shares a query with another page",'
                       f'IF(COUNTIFS({pg},A{r},{op},"Decline")>0,"Losing clicks",IF(COUNTIFS({pg},A{r},{op},"Low CTR")>0,"Low CTR: fix the snippet",'
                       f'IF(COUNTIFS({pg},A{r},{op},"Striking distance")>0,"Close to the top 3: improve it",IF(G{r}>0.5,"Mostly branded traffic","OK")))))))')
    K.style_body(ws, PG_FIRST, PG_LAST, len(PG_HEAD), formula_cols=tuple(range(2, 11)),
                 number_formats={2: '0', 3: '#,##0', 4: '#,##0', 5: '0.0%', 6: '0.0', 7: '0%', 8: '0', 9: '#,##0'}, wrap_cols=(1, 10))
    ws.conditional_formatting.add(f'J{PG_FIRST}:J{PG_LAST}', FormulaRule(formula=[f'OR(LEFT(J{PG_FIRST},5)="Share",LEFT(J{PG_FIRST},6)="Losing")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'J{PG_FIRST}:J{PG_LAST}', FormulaRule(formula=[f'OR(LEFT(J{PG_FIRST},3)="Low",LEFT(J{PG_FIRST},5)="Close")'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws.conditional_formatting.add(f'I{PG_FIRST}:I{PG_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='max', end_color='8BC34A'))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:J{PG_LAST}'
    return ws


REGEX = [
    # name, filter, match type, pattern, what it finds, example match
    ('Questions', 'Query', 'Matches regex', '^(who|what|when|where|why|how|which|can|does|do|is|are|should|will)\\b', 'Queries that start with a question word', 'how to do bookkeeping'),
    ('Definitions', 'Query', 'Matches regex', '^(what is|what are|meaning of|define)\\b', 'People asking what something is', 'what is double entry bookkeeping'),
    ('How to', 'Query', 'Matches regex', '^how (to|do|does|can)\\b', 'Task queries that suit step by step pages', 'how to calculate gross profit'),
    ('Long queries (5+ words)', 'Query', 'Matches regex', '^(\\S+\\s){4,}\\S+$', 'Longer, more specific searches', 'accounting software for small business owners'),
    ('Very long queries (8+ words)', 'Query', 'Matches regex', '^(\\S+\\s){7,}\\S+$', 'Conversational searches, often full questions', 'what is the best way to track expenses as a contractor'),
    ('Comparisons', 'Query', 'Matches regex', '\\b(vs|versus|alternative|alternatives|compare|comparison)\\b', 'People comparing options', 'quickbooks alternative'),
    ('Best and top lists', 'Query', 'Matches regex', '^(best|top)\\b', 'List and shortlist searches', 'best accounting app for small business'),
    ('Price intent', 'Query', 'Matches regex', '\\b(price|pricing|cost|costs|cheap|free|discount|deal)\\b', 'Commercial searches close to buying', 'accounting software cost'),
    ('Templates and tools', 'Query', 'Matches regex', '\\b(template|calculator|checker|generator|tool|spreadsheet)\\b', 'Searches for something to use', 'invoice template'),
    ('Reviews', 'Query', 'Matches regex', '\\b(review|reviews|rating|ratings|complaints)\\b', 'Reputation searches to watch', 'ledger leaf reviews'),
    ('Troubleshooting', 'Query', 'Matches regex', '\\b(not working|error|fix|problem|issue|cannot|cant)\\b', 'Support needs your help pages can answer', 'bank feed not working'),
    ('Navigational', 'Query', 'Matches regex', '\\b(login|log in|sign in|sign up|download|app)\\b', 'People looking for a place to go', 'ledgerleaf login'),
    ('Audience modifiers', 'Query', 'Matches regex', '\\bfor (small business|small businesses|freelancers|contractors|startups|sole traders)\\b', 'Who the searcher is', 'accounting software for freelancers'),
    ('Year in the query', 'Query', 'Matches regex', '\\b20[0-9]{2}\\b', 'Searches that want fresh pages', 'tax deadlines 2027'),
    ('Contains a number', 'Query', 'Matches regex', '[0-9]', 'Prices, years, sizes, codes', 'form 1099'),
    ('Exact query', 'Query', 'Matches regex', '^invoice template$', 'One query only, no variants', 'invoice template'),
    ('Near me and local', 'Query', 'Matches regex', '\\b(near me|nearby|in my area)\\b', 'Local intent', 'accountant near me'),
    ('Blog pages', 'Page', 'Matches regex', '/blog/', 'Every blog URL', 'https://ledgerleaf.example/blog/double-entry/'),
    ('Money pages', 'Page', 'Matches regex', '/(features|pricing|payroll|compare)/', 'Product, pricing and comparison pages', 'https://ledgerleaf.example/pricing/'),
    ('Templates folder', 'Page', 'Matches regex', '/templates/', 'Free templates', 'https://ledgerleaf.example/templates/invoice/'),
    ('URLs with parameters', 'Page', 'Matches regex', '\\?', 'URLs with ? parameters that may need a canonical', 'https://ledgerleaf.example/features/?ref=nav'),
    ('Everything except the blog', 'Page', "Doesn't match regex", '/blog/', 'Every URL outside the blog', 'https://ledgerleaf.example/features/'),
]


def regex_sheet(wb):
    ws = wb.create_sheet('Regex Library')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Regex library', 'Copy a pattern into Search Console: Performance > + Add filter > Query or Page > Custom (regex). Test it first with a few real queries.')
    ws['A3'] = 'Search Console uses RE2 syntax and ignores upper and lower case by default. Start a pattern with (?-i) to make it case sensitive. Use "Doesn\'t match regex" to exclude.'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Pattern name', 'Filter', 'Match type', 'Regex (copy this)', 'What it finds', 'Example that matches']
    K.header_row(ws, 5, head, widths=[5, 26, 9, 18, 56, 40, 44])
    r = 6
    ws.cell(row=r, column=2, value='BUILT FROM YOUR SETTINGS (they update when you edit the lists)').font = K.f(10, True, K.DEEP)
    r += 1
    built = [
        ('Your brand (branded)', 'Query', 'Matches regex', f'="(?i)("&_xlfn.TEXTJOIN("|",TRUE,{BR_R})&")"', 'Every query with your brand or a misspelling', 'ledgerleaf pricing'),
        ('Not your brand (non branded)', 'Query', "Doesn't match regex", f'="(?i)("&_xlfn.TEXTJOIN("|",TRUE,{BR_R})&")"', 'Discovery searches by people who may not know you', 'invoice template'),
        ('Competitor names', 'Query', 'Matches regex', f'="(?i)("&_xlfn.TEXTJOIN("|",TRUE,{CP_R})&")"', 'Searches that name a competitor', 'quickbooks alternative'),
        ('Your question words', 'Query', 'Matches regex', f'="(?i)^("&_xlfn.TEXTJOIN("|",TRUE,{QW_R})&")\\b"', 'Questions, using your Settings list', 'can i claim mileage'),
        ('Your site only', 'Page', 'Matches regex', f'="^https://(www\\.)?"&SUBSTITUTE({SITE},".","\\.")&"/"', 'Every URL on your domain (useful for Domain properties)', 'https://ledgerleaf.example/'),
    ]
    for i, row in enumerate(built, 1):
        ws.cell(row=r, column=1, value=f'B{i}')
        for j, v in enumerate(row, 2):
            ws.cell(row=r, column=j, value=v)
        for col in range(1, 8):
            cc = ws.cell(row=r, column=col)
            cc.border = K.BORDER
            cc.font = Font(name='Consolas', size=10) if col == 5 else K.f(10, col == 2)
            cc.fill = K.FORMULA_FILL if col == 5 else PatternFill()
            cc.alignment = Alignment(wrap_text=True, vertical='top')
        r += 1
    r += 1
    ws.cell(row=r, column=2, value='READY PATTERNS (edit the words to fit your site)').font = K.f(10, True, K.DEEP)
    r += 1
    for i, row in enumerate(REGEX, 1):
        ws.cell(row=r, column=1, value=i)
        for j, v in enumerate(row, 2):
            ws.cell(row=r, column=j, value=v)
        for col in range(1, 8):
            cc = ws.cell(row=r, column=col)
            cc.border = K.BORDER
            cc.font = Font(name='Consolas', size=10) if col == 5 else K.f(10, col == 2)
            cc.fill = K.INPUT_FILL if col == 5 else PatternFill()
            cc.alignment = Alignment(wrap_text=True, vertical='top')
        r += 1
    r += 1
    for t in ['Tips: ^ means "starts with", $ means "ends with", | means "or", \\b is a word boundary, \\S+ is one word, {4,} means 4 or more times.',
              'Test a pattern on a small date range first and check a few rows by hand. A pattern that matches nothing usually has a typo or a missing escape (\\. for a dot).',
              'Our free GA4 regex tester has a Search Console mode and flags syntax RE2 does not support, so you can try a pattern on sample queries first.']:
        ws.cell(row=r, column=2, value=t).font = K.f(9, False, '666666', True)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=7)
        r += 1
    ws.freeze_panes = 'A6'
    return ws


def action_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'The top 40 opportunities from Query Data, sorted by Opportunity Score. It re-sorts itself as the data changes.')
    ws['A3'] = 'Track progress in the Status column of Query Data and log each change on the Change Log. This list is all formulas.'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Priority', 'Query', 'Page', 'Opportunity', 'Potential extra clicks', 'Score', 'Fix']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 9)), widths=[5, 8, 34, 40, 18, 11, 7, 70])
    keys = qd('Action key')
    for k in range(1, AP_N + 1):
        r = AP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        for col, h in (('B', 'Priority'), ('C', 'A'), ('D', 'B'), ('E', 'Opportunity'), ('F', 'Potential extra clicks'), ('G', 'Opportunity Score (0 to 100)'), ('H', 'Fix')):
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({qd(h)},{m}))'
    K.style_body(ws, AP_FIRST, AP_FIRST + AP_N - 1, len(head), formula_cols=tuple(range(1, 9)), number_formats={1: '0', 6: '#,##0', 7: '0'}, wrap_cols=(3, 4, 8))
    t = f'B{AP_FIRST}:B{AP_FIRST + AP_N - 1}'
    for v, fill in (('P1', 'F8D7D3'), ('P2', 'FCE5CD'), ('P3', 'FFF4CC')):
        ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = f'A{AP_FIRST}'
    return ws


def changelog_sheet(wb):
    ws = wb.create_sheet('Change Log')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Change log', f'One row per change you make. Rows 5 to {4 + len(CHANGELOG)} are DEMO rows (illustrative). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = 'Record clicks and position for the 28 days before the change, then the 28 days after it once the review date has passed. Compare like for like days.'
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, CL_HEAD, formula_cols=(10, 11, 12), widths=[11, 40, 32, 16, 10, 9, 10, 9, 30, 12, 9, 36])
    for r in range(CL_FIRST, CL_LAST + 1):
        i = r - CL_FIRST
        if i < len(CHANGELOG):
            row = list(CHANGELOG[i])
            row[0] = d(row[0])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ws[f'J{r}'] = f'=IF({e},"",A{r}+{WAITD})'
        ws[f'K{r}'] = f'=IF(OR({e},G{r}="",N(E{r})=0),"",(G{r}-E{r})/E{r})'
        ws[f'L{r}'] = (f'=IF({e},"",IF(G{r}="",IF({DATE}>=J{r},"Review now: add the after numbers","Wait until "&TEXT(J{r},"dd mmm yyyy")),'
                       f'IF(K{r}="","Add clicks before",IF(K{r}>={WIN},"Win: keep it and repeat on similar pages",IF(K{r}<=-{WIN},"Loss: check what changed and consider undoing it","Flat: give it more time or try a bigger change")))))')
    K.style_body(ws, CL_FIRST, CL_LAST, len(CL_HEAD), formula_cols=(10, 11, 12),
                 number_formats={1: 'dd mmm yyyy', 5: '#,##0', 6: '0.0', 7: '#,##0', 8: '0.0', 10: 'dd mmm yyyy', 11: '+0%;-0%;0%'}, wrap_cols=(2, 3, 9, 12))
    K.dropdown(ws, f'D{CL_FIRST}:D{CL_LAST}', CH_R)
    t = f'L{CL_FIRST}:L{CL_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(L{CL_FIRST},3)="Win"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(L{CL_FIRST},4)="Loss"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(L{CL_FIRST},6)="Review"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'A5'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


OP_T_ROW = 5
BK_T = 19
BUCKETS = [('1 to 3', 1, 4), ('4 to 10', 4, 11), ('11 to 20', 11, 21), ('21 and lower', 21, 1000)]


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGH', [46, 12, 3, 22, 10, 12, 12, 10]):
        ws.column_dimensions[col].width = w
    cl, im, pc, pi = qd('C'), qd('D'), qd('F'), qd('G')
    br, op = qd('Branded?'), qd('Opportunity')
    kpis = [
        ('Query and page rows', f'=COUNTIF({qd("A")},"?*")', '0'),
        ('Clicks this period', f'=SUM({cl})', '#,##0'),
        ('Clicks previous period', f'=SUM({pc})', '#,##0'),
        ('Click change', f'=IFERROR(B6/B7-1,"")', '+0.0%;-0.0%;0.0%'),
        ('Impressions this period', f'=SUM({im})', '#,##0'),
        ('CTR this period', f'=IFERROR(B6/B9,"")', '0.0%'),
        ('Average position (weighted by impressions)', f'=IFERROR(SUMPRODUCT({qd("E")},{im})/B9,"")', '0.0'),
        ('Non branded share of clicks', f'=IFERROR(SUMIF({br},"Non branded",{cl})/B6,"")', '0%'),
        ('Non branded click change', f'=IFERROR(SUMIF({br},"Non branded",{cl})/SUMIF({br},"Non branded",{pc})-1,"")', '+0.0%;-0.0%;0.0%'),
        ('Question queries', f'=COUNTIF({qd("Query type")},"Question")', '0'),
        ('Opportunities (score above 0)', f'=COUNTIF({qd("Opportunity Score (0 to 100)")},">0")', '0'),
        ('P1 actions', f'=COUNTIF({qd("Priority")},"P1")', '0'),
        ('Potential extra clicks (all opportunities)', f'=SUM({qd("Potential extra clicks")})', '#,##0'),
        ('Queries shared by two or more pages', f'=SUMPRODUCT(({qd("A")}<>"")*({qd("Pages for this query")}>1)/COUNTIF({qd("A")},{qd("A")}&""))', '0'),
        ('Changes waiting for review', f"=COUNTIF('Change Log'!$L${CL_FIRST}:$L${CL_LAST},\"Review now*\")+COUNTIF('Change Log'!$L${CL_FIRST}:$L${CL_LAST},\"Wait*\")", '0'),
        ('Changes that won', f"=COUNTIF('Change Log'!$L${CL_FIRST}:$L${CL_LAST},\"Win*\")", '0'),
        ('Data checks to fix', f'=COUNTIFS({qd("A")},"?*",{qd("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'OPPORTUNITIES'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, OP_T_ROW, 4, ['Opportunity', 'Rows', 'Extra clicks'])
    for i in range(len(OPPS)):
        r = OP_T_ROW + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{OP_F + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({op},D{r})')
        ws.cell(row=r, column=6, value=f'=SUMIF({op},D{r},{qd("Potential extra clicks")})').number_format = '#,##0'
        for cc in range(4, 7):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=BK_T - 1, column=4, value='BY POSITION').font = K.f(10, True, K.DEEP)
    head_cells(ws, BK_T, 4, ['Positions', 'Rows', 'Clicks', 'Impressions', 'CTR'])
    for i, (lab, lo, hi) in enumerate(BUCKETS):
        r = BK_T + 1 + i
        ws.cell(row=r, column=4, value=lab)
        ws.cell(row=r, column=5, value=f'=COUNTIFS({qd("E")},">="&{lo},{qd("E")},"<"&{hi})')
        ws.cell(row=r, column=6, value=f'=SUMIFS({cl},{qd("E")},">="&{lo},{qd("E")},"<"&{hi})').number_format = '#,##0'
        ws.cell(row=r, column=7, value=f'=SUMIFS({im},{qd("E")},">="&{lo},{qd("E")},"<"&{hi})').number_format = '#,##0'
        ws.cell(row=r, column=8, value=f'=IF(G{r}=0,"",F{r}/G{r})').number_format = '0.0%'
        for cc in range(4, 9):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Potential extra clicks by opportunity'
    ch.add_data(Reference(ws, min_col=6, min_row=OP_T_ROW + 1, max_row=OP_T_ROW + len(OPPS)), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=OP_T_ROW + 1, max_row=OP_T_ROW + len(OPPS)))
    ch.legend = None
    ch.height, ch.width = 8, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'J4')
    ch2 = BarChart()
    ch2.type = 'col'
    ch2.title = 'Impressions by position'
    ch2.add_data(Reference(ws, min_col=7, min_row=BK_T + 1, max_row=BK_T + len(BUCKETS)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=BK_T + 1, max_row=BK_T + len(BUCKETS)))
    ch2.legend = None
    ch2.height, ch2.width = 7, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'J21')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    query_sheet(wb)
    pages_sheet(wb)
    regex_sheet(wb)
    action_sheet(wb)
    changelog_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'LedgerLeaf, its pages, queries and every click, impression, position and date in the demo are fictional and illustrative.', ''),
        ('Expected CTR curve', 'The CTR by position on Settings is an assumption of this kit, not a Google figure. Replace it with your own non branded CTR '
                               'by position, which the Settings tab works out from your data.', ''),
        ('Regex syntax', 'Search Console regex filters use RE2 syntax. "Doesn\'t match regex" was added in 2021 so you can exclude patterns.',
         'https://developers.google.com/search/blog/2021/06/regex-negative-match'),
        ('Regex case', 'Search Console regex matching is not case sensitive by default. Start a pattern with (?-i) to make it case sensitive.',
         'https://support.google.com/webmasters/answer/17011165'),
        ('Branded queries filter', 'Search Console\'s own branded filter (announced November 2025) finds brand queries with an AI assisted system, '
                                   'including misspellings and unique product names. It is only on top level properties with enough queries.',
         'https://developers.google.com/search/blog/2025/11/search-console-branded-filter'),
        ('Assumptions', 'The score weights, minimum impressions, striking distance range, target position, low CTR share, decline threshold, '
                        'full marks, priority thresholds, review wait and win threshold are assumptions of this kit. Tune them on Settings.', ''),
    ])
    K.start_here(
        wb, 'Search Console Insights Kit',
        [
            'This workbook turns a Search Console export into a ranked list of quick wins: striking distance queries, low CTR snippets, questions you do '
            'not answer yet, pages competing for the same query and declines between two periods, each with an estimate of the extra clicks and the fix.',
            f'A worked demo for a fictional accounting app ({len(ROWS)} query and page rows, {len(PAGES)} pages, 27 regex patterns, 4 logged changes) shows '
            'every formula working. Replace it with your own export.',
        ],
        [
            ('Query Data', 'One row per query and page, 500 rows ready. CTR, branded, query type, expected CTR, opportunity, potential clicks, score, priority and fix.'),
            ('Pages', 'Page totals, impression weighted position, branded share, opportunities and the main issue.'),
            ('Regex Library', '22 ready patterns plus 5 built from your Settings lists (brand, non brand, competitors, questions, your site).'),
            ('Action Plan', 'The top 40 opportunities, sorted by Opportunity Score automatically.'),
            ('Change Log', 'What you changed, when to review it and whether it won, lost or stayed flat.'),
            ('Dashboard', '17 key numbers, opportunities, results by position and two charts.'),
            ('Settings', 'Your rules, score weights, the expected CTR curve (an assumption) next to your real curve, fixes and word lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to read exports, write regex, rewrite snippets and plan fixes, including a 5 prompt chained workflow.'),
            ('Checklist', 'The monthly Search Console routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Query Data, Pages and Change Log.',
            'On Settings, set Today, your brand and domain, your brand terms and competitor names, and the thresholds.',
            'In Search Console, compare the last 28 days or 3 months with the previous period and export queries with their pages.',
            'Paste the export into Query Data and add a page type and business value from 1 to 5.',
            'Work the Action Plan from the top. Use the Regex Library to dig into each group in Search Console.',
            'Log every change on the Change Log and review it after the wait on Settings.',
            'Compare your real non branded CTR curve on Settings with the assumed one, and replace the assumption with your own numbers.',
        ],
        url,
    )
    order = ['Start Here', 'Query Data', 'Pages', 'Regex Library', 'Action Plan', 'Change Log', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Query Data', 'header_row': 4, 'rows': 12,
           'cols': [1, 3, 5, len(QD_IN) + 1, len(QD_IN) + 9, len(QD_IN) + 10],
           'formula_idx': [3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Query Data', QD_HEAD, QD_FIRST, len(ROWS), QC)):
        print(i, row['Query'], '|', row['CTR'], row['Branded?'], row['Query type'], row['Expected CTR'], row['Pages for this query'], '|',
              row['Opportunity'], row['Potential extra clicks'], row['Opportunity Score (0 to 100)'], row['Priority'], '|', row['Data check'])
    p = wb['Pages']
    for r in range(PG_FIRST, PG_FIRST + len(PAGES)):
        print([p.cell(row=r, column=c).value for c in range(1, 11)])
    a = wb['Action Plan']
    for r in range(AP_FIRST, AP_FIRST + 14):
        print([a.cell(row=r, column=c).value for c in range(1, 8)])
    c = wb['Change Log']
    print([[c.cell(row=r, column=k).value for k in (10, 11, 12)] for r in range(CL_FIRST, CL_FIRST + len(CHANGELOG))])
    rx = wb['Regex Library']
    print([rx.cell(row=r, column=5).value for r in range(7, 12)])
    s = wb[S]
    print([(s.cell(row=r, column=9).value, s.cell(row=r, column=11).value) for r in range(CV_F, CV_L + 1)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)})
    print([[dsh.cell(row=r, column=k).value for k in range(4, 7)] for r in range(OP_T_ROW + 1, OP_T_ROW + 1 + len(OPPS))])
    print([[dsh.cell(row=r, column=k).value for k in range(4, 9)] for r in range(BK_T + 1, BK_T + 1 + len(BUCKETS))])


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, 'Query Data', QD_HEAD, QD_FIRST, len(ROWS), QC)
    for i, row in enumerate(rows):
        assert row['Data check'] == 'OK', (i, row['Data check'])
    v = {(r['Query'], r['Page'].replace(U, '/')): r for r in rows}

    def at(q, p):
        return v[(q, p)]
    exp = {
        ('small business accounting software', '/features/'): ('Low CTR', 240),
        ('invoice template', '/templates/invoice/'): ('Striking distance', 900),
        ('invoice template', '/blog/how-to-write-an-invoice/'): ('Cannibalisation', 0),
        ('how to do bookkeeping for a small business', '/guides/bookkeeping-basics/'): ('Striking distance', 250),
        ('quickbooks alternative', '/compare/quickbooks-alternative/'): ('Decline', 80),
        ('what is double entry bookkeeping', '/blog/double-entry/'): ('Question gap', 130),
        ('receipt scanner app', '/features/receipt-scanning/'): ('Low CTR', 260),
        ('vat return deadline', '/blog/vat-deadlines/'): ('Too little data', 0),
        ('ledgerleaf pricing', '/pricing/'): ('Branded: monitor', 0),
        ('cash flow forecast template', '/templates/cash-flow/'): ('Hold: performing', 0),
        ('expense tracking for contractors', '/blog/contractor-expenses/'): ('Long shot', 0),
        ('accounting software for freelancers', '/features/'): ('Cannibalisation', 0),
        ('sole trader tax deductions', '/blog/sole-trader-deductions/'): ('Striking distance', 160),
    }
    for k, (opp, pot) in exp.items():
        assert at(*k)['Opportunity'] == opp and at(*k)['Potential extra clicks'] == pot, (k, at(*k)['Opportunity'], at(*k)['Potential extra clicks'])
    sb = at('small business accounting software', '/features/')
    assert abs(sb['CTR'] - 120 / 9000) < 1e-9 and sb['Expected CTR'] == 0.04 and sb['Opportunity Score (0 to 100)'] == 76 and sb['Priority'] == 'P1', sb
    inv = at('invoice template', '/templates/invoice/')
    assert inv['Opportunity Score (0 to 100)'] == 90 and inv['Priority'] == 'P1' and inv['Pages for this query'] == 2, inv
    hb = at('how to do bookkeeping for a small business', '/guides/bookkeeping-basics/')
    assert hb['Query type'] == 'Question' and hb['Opportunity Score (0 to 100)'] == 69 and hb['Priority'] == 'P2', hb
    assert at('quickbooks alternative', '/compare/quickbooks-alternative/')['Query type'] == 'Comparison'
    assert at('ledger leaf reviews', '/reviews/')['Branded?'] == 'Branded'
    assert at('invoice template', '/templates/invoice/')['Query type'] == 'Template or tool'
    ap = wb['Action Plan']
    top3 = [(ap[f'C{r}'].value, ap[f'G{r}'].value) for r in range(AP_FIRST, AP_FIRST + 3)]
    assert top3 == [('invoice template', 90), ('best accounting app for small business', 78), ('small business accounting software', 76)], top3
    assert at('what is double entry bookkeeping', '/blog/double-entry/')['Opportunity Score (0 to 100)'] == 35
    assert at('invoice template', '/blog/how-to-write-an-invoice/')['Opportunity Score (0 to 100)'] == 33
    pg = wb['Pages']
    assert pg['A6'].value == U + 'features/' and pg['H6'].value == 3 and pg['I6'].value == 545 and pg['J6'].value == 'Shares a query with another page', [pg.cell(row=6, column=k).value for k in range(1, 11)]
    cl = wb['Change Log']
    res = [cl[f'L{r}'].value for r in range(CL_FIRST, CL_FIRST + len(CHANGELOG))]
    assert res[0].startswith('Win') and res[1].startswith('Loss') and res[2].startswith('Flat') and res[3] == 'Wait until 18 Dec 2026', res
    rx = wb['Regex Library']
    assert rx['E7'].value == '(?i)(ledgerleaf|ledger leaf|ledgerleef)' and rx['E9'].value == '(?i)(quickbooks|xero|freshbooks)', (rx['E7'].value, rx['E9'].value)
    assert rx['E11'].value == '^https://(www\\.)?ledgerleaf\\.example/', rx['E11'].value
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)}
    assert kk['Query and page rows'] == 21 and kk['Clicks this period'] == 3802 and kk['Queries shared by two or more pages'] == 2, kk
    assert kk['P1 actions'] == 4 and kk['Potential extra clicks (all opportunities)'] == 2785 and kk['Data checks to fix'] == 0, kk
    assert round(kk['Non branded share of clicks'], 2) == 0.58 and kk['Opportunities (score above 0)'] == 12, kk
    assert abs(wb[S]['K16'].value - 1000 / 11000) < 1e-9 and abs(wb[S]['K25'].value - 140 / 12400) < 1e-9, (wb[S]['K16'].value, wb[S]['K25'].value)
    assert [round(wb[S][f'K{r}'].value, 3) for r in (17, 18, 20)] == [0.075, 0.05, 0.013], [wb[S][f'K{r}'].value for r in (17, 18, 20)]
    assert wb[S]['E9'].value == 100
    return rows

