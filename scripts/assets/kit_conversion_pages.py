"""Conversion Pages Kit workbook (asset 33).

Page Audit (500 rows): one row per money page. You enter traffic, key events, value per conversion, 12 Yes or No
structure checks, the number of form fields and the three Core Web Vitals. The sheet works out the conversion rate, a
Conversion Score from 16 weighted checks, a grade, the biggest gap and its fix, a Core Web Vitals verdict, the target
rate for the page goal, extra conversions and value a month at target, a priority, and whether the page has enough
traffic for an A/B test (sample size per variant from the baseline rate, the smallest lift worth finding, confidence
and power on Settings).
Fix Plan: the top 40 pages by extra value, sorted by itself. Test Planner: 30 tests with sample size, weeks needed,
end date and result. Channels: conversion rate by traffic source, including AI assistants. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

PA_FIRST, PA_LAST = 5, 504     # Page Audit (500 rows)
FP_FIRST, FP_N = 6, 40         # Fix Plan
TP_FIRST, TP_LAST = 5, 34      # Test Planner (30 rows)
CH_FIRST = 5                   # Channels
S = 'Settings'
PAS, FPS, TPS, CHS = "'Page Audit'", "'Fix Plan'", "'Test Planner'", 'Channels'

RULES = [
    ('Your brand name', 'FitForge', '@'),
    ('Your website domain (no https, no www)', 'fitforge.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 8), 'dd mmm yyyy'),
    ('Grade A when the Conversion Score is at least', 85, '0'),
    ('Grade B when at least', 70, '0'),
    ('Grade C when at least (below = Fix now)', 50, '0'),
    ('High priority when extra value a month is at least', 25000, '#,##0'),
    ('Medium priority when at least', 5000, '#,##0'),
    ('Good LCP: at most this many seconds', 2.5, '0.0'),
    ('Good INP: at most this many milliseconds', 200, '0'),
    ('Good CLS: at most', 0.1, '0.00'),
    ('A/B test confidence level', 0.95, '0%'),
    ('A/B test power', 0.8, '0%'),
    ('Smallest lift worth finding (relative)', 0.2, '0%'),
    ('Longest test you will run (weeks)', 6, '0'),
]
(BRAND, SITE, DATE, G_A, G_B, G_C, P_HIGH, P_MED, LCPMAX, INPMAX, CLSMAX, CONF, POWER, MDE, MAXWK) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))

CHECKS = [
    # label, weight, fix
    ('Message match: headline matches the search or ad promise', 10, 'Rewrite the headline so it repeats the promise of the query or ad that brought the visitor.'),
    ('Value proposition clear in the first screen', 10, 'Say what it is, who it is for and why it is better in one short line above the fold.'),
    ('One primary CTA visible without scrolling', 10, 'Put one primary button in the first screen. Turn competing buttons into plain links.'),
    ('CTA text says what happens next', 5, 'Replace "Submit" or "Learn more" with the outcome, such as "Get my free plan".'),
    ('Proof near the CTA (reviews, ratings, numbers)', 8, 'Add real reviews, a rating or a customer number next to the main button.'),
    ('Price or cost of the next step is clear', 6, 'Show the price, the financing or "free, no card needed" before the click.'),
    ('Objections answered (delivery, returns, guarantee, FAQ)', 6, 'Add a short block on delivery, returns and guarantee, plus 3 to 5 real FAQs.'),
    ('Trust and contact details visible', 5, 'Show a phone number or chat, the business address and secure payment marks.'),
    ('Form labels above fields (no placeholder only labels)', 4, 'Put a visible label above every field. Keep placeholders for examples only.'),
    ('Works well on mobile (tap targets, nothing covering the CTA)', 8, 'Test on a phone: big tap targets, no pop up covering the button, sticky CTA if long.'),
    ('Key event tracked in GA4', 6, 'Mark the goal event as a key event in GA4 so you can measure the page.'),
    ('Answer block for AI and search visitors (specs, Q and A)', 4, 'Add a short answer first block: key specs, who it suits, price and 3 quick answers.'),
    ('Form fields at or under the limit for the goal', 6, 'Cut every field you do not need now. Ask the rest after the first conversion.'),
    ('LCP is good', 4, 'Speed up the main image or headline: compress, preload and avoid lazy loading it.'),
    ('INP is good', 4, 'Cut heavy scripts and third party tags that slow taps and clicks.'),
    ('CLS is good', 4, 'Reserve space for images, ads and banners so the page does not jump.'),
]
NCH = len(CHECKS)
CK_F = 5
CK_L = CK_F + NCH - 1
CK_LAB, CK_W, CK_FIX = (f'{S}!${c}${CK_F}:${c}${CK_L}' for c in 'DEF')
CKW = [f'{S}!$E${CK_F + i}' for i in range(NCH)]

GOALS = [
    # goal, target conversion rate (your target, an assumption), most form fields
    ('Purchase', 0.025, 12),
    ('Lead form', 0.05, 5),
    ('Demo or quote', 0.03, 6),
    ('Sign up', 0.06, 3),
    ('Call', 0.04, 3),
    ('Add to cart', 0.08, 0),
]
GL_F = 25
GL_L = GL_F + len(GOALS) + 3
GL_N, GL_T, GL_M = (f'{S}!${c}${GL_F}:${c}${GL_L}' for c in 'DEF')
PTYPES = ['Product page', 'Category page', 'Landing page (ads)', 'Lead form page', 'Pricing page', 'Service page', 'Blog post with offer', 'Home page']
TSTAT = ['Planned', 'Running', 'Won', 'Lost', 'Inconclusive', 'Parked']
CHANNELS = ['Organic search', 'AI assistants (ChatGPT, Gemini, Copilot, Perplexity)', 'Paid search', 'Email', 'Social', 'Referral', 'Direct']

# Demo: FitForge, a fictional home gym equipment shop (fitforge.example). All data is illustrative.
U = 'https://fitforge.example/'
PAGES = [
    # url, type, goal, sessions, key events, value, mobile share, 12 checks, form fields, LCP, INP, CLS, notes
    (U + 'products/adjustable-dumbbells/', 'Product page', 'Purchase', 60000, 900, 320, 0.68,
     'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'Yes', 'Yes', 'No form', 'Yes', 'Yes', 'No', 0, 3.4, 180, 0.05, 'Reviews sit at the bottom'),
    (U + 'products/folding-treadmill/', 'Product page', 'Purchase', 12000, 300, 650, 0.61,
     'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No form', 'Yes', 'Yes', 'Yes', 0, 2.1, 150, 0.04, 'Best page'),
    (U + 'collections/home-gym-bundles/', 'Category page', 'Purchase', 9000, 90, 900, 0.64,
     'Yes', 'No', 'No', 'No', 'Yes', 'Yes', 'No', 'Yes', 'No form', 'Yes', 'Yes', 'No', 0, 2.9, 240, 0.18, ''),
    (U + 'free-workout-plan/', 'Lead form page', 'Lead form', 6000, 180, 15, 0.74,
     'Yes', 'Yes', 'Yes', 'No', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'Yes', 'No', 9, 1.9, 120, 0.02, 'Asks for 9 fields'),
    (U + 'home-gym-design/', 'Service page', 'Demo or quote', 2400, 24, 1200, 0.52,
     'Yes', 'Yes', 'No', 'No', 'Yes', 'No', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 6, 2.3, 160, 0.06, 'Quote button only at the bottom'),
    (U + 'lp/black-friday-racks/', 'Landing page (ads)', 'Purchase', 5000, 40, 450, 0.71,
     'No', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No form', 'No', 'Yes', 'No', 0, 2.6, 210, 0.12, 'Ad says 40% off, page says up to 30%'),
    (U + 'blog/best-home-gym-equipment/', 'Blog post with offer', 'Add to cart', 25000, 125, 12, 0.70,
     'Yes', 'Yes', 'No', 'Yes', 'No', 'No', 'Yes', 'Yes', 'No form', 'Yes', 'Yes', 'Yes', 0, 2.4, 170, 0.08, 'Product boxes deep in the article'),
    (U + 'financing/', 'Pricing page', 'Lead form', 3000, 150, 40, 0.58,
     'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 4, 1.8, 110, 0.03, ''),
    (U + 'contact/', 'Lead form page', 'Lead form', 300, 6, 150, 0.55,
     'Yes', 'No', 'Yes', 'No', 'No', 'Yes', 'No', 'Yes', 'No', 'No', 'No', 'No', 8, 2.2, 140, 0.03, 'Form submit not tracked yet'),
    (U + 'products/smart-rower/', 'Product page', 'Purchase', 7000, 140, 1100, 0.60,
     'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'Yes', 'No form', 'Yes', 'Yes', 'Yes', 0, 2.2, 190, 0.05, 'Price hidden behind "See options"'),
    (U + 'club/sign-up/', 'Landing page (ads)', 'Sign up', 4000, 160, 25, 0.80,
     'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 5, 4.1, 320, 0.21, 'Cookie banner covers the button on phones'),
    (U + 'products/kettlebell-set/', 'Product page', 'Purchase', 1500, 45, 140, 0.66,
     'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No form', 'Yes', 'Yes', 'Yes', 0, 2.0, 130, 0.02, ''),
]
TESTS = [
    # name, page, hypothesis, change, MDE override, status, start, variant rate, notes
    ('Reviews next to Add to cart', U + 'products/adjustable-dumbbells/', 'Proof at the decision point lifts add to carts', 'Move the star rating and 3 reviews beside the button',
     None, 'Running', '2026-11-30', None, ''),
    ('Shorter plan form', U + 'free-workout-plan/', 'Fewer fields means more sign ups', 'Cut the form from 9 fields to 3', None, 'Planned', None, None, ''),
    ('Quote button in hero', U + 'home-gym-design/', 'A visible next step lifts quote requests', 'Add "Get my free design" in the first screen', None, 'Planned', None, None, ''),
    ('Price on the rower page', U + 'products/smart-rower/', 'Showing the price removes a click and a doubt', 'Show price and monthly financing above the fold', 0.3, 'Won', '2026-10-05', 0.026, 'Lift held for 4 weeks'),
]
CHDATA = [(CHANNELS[0], 52000, 780), (CHANNELS[1], 900, 36), (CHANNELS[2], 21000, 420), (CHANNELS[3], 6000, 180), (CHANNELS[4], 8000, 56), (CHANNELS[5], 3000, 45), (CHANNELS[6], 10000, 230)]

PA_IN = ['Page URL', 'Page type', 'Primary goal', 'Sessions a month', 'Key events a month', 'Value per conversion', 'Mobile share of sessions',
         'Message match?', 'Value proposition in first screen?', 'One primary CTA above the fold?', 'CTA says what happens next?', 'Proof near the CTA?',
         'Price or cost clear?', 'Objections answered?', 'Trust and contact visible?', 'Labels above fields?', 'Works well on mobile?',
         'Key event tracked in GA4?', 'Answer block for AI and search?', 'Form fields', 'LCP (seconds)', 'INP (ms)', 'CLS', 'Notes']
PA_FH = ['Conversion rate', 'Conversion Score (0 to 100)', 'Grade', 'Gaps found', 'Biggest gap', 'Fix first', 'Core Web Vitals', 'Target rate',
         'Extra conversions a month', 'Extra value a month', 'Priority', 'Weeks for a test', 'Test or fix?', 'Sort key', 'Data check']
PA_HL = [f'Points lost: {c[0]}' for c in CHECKS]
PA_HEAD = PA_IN + PA_FH + PA_HL
PC = {h: L(i + 1) for i, h in enumerate(PA_HEAD)}
PA_F = tuple(range(len(PA_IN) + 1, len(PA_HEAD) + 1))
HL1, HLN = PC[PA_HL[0]], PC[PA_HL[-1]]

TP_IN = ['Test name', 'Page URL', 'Hypothesis', 'Change', 'Smallest lift (blank = Settings)', 'Status', 'Start date', 'Variant conversion rate', 'Notes']
TP_FH = ['Baseline rate', 'Sessions a week', 'Visitors per variant', 'Weeks needed', 'End date', 'Observed lift', 'Verdict']
TP_HEAD = TP_IN + TP_FH
TC = {h: L(i + 1) for i, h in enumerate(TP_HEAD)}
TP_F = tuple(range(len(TP_IN) + 1, len(TP_HEAD) + 1))


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def pa(h):
    return rng(PAS, PC.get(h, h), PA_FIRST, PA_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def zsum():
    return f'(NORMSINV(1-(1-{CONF})/2)+NORMSINV({POWER}))'


def n_per_variant(p1, mde):
    p2 = f'({p1})*(1+{mde})'
    return f'({zsum()}^2*(({p1})*(1-({p1}))+{p2}*(1-{p2}))/({p2}-({p1}))^2)'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, check weights, fixes, goal targets and lists. Change a blue value and every score updates.')
    for c, w in zip('ABCDEFGHIJ', [56, 14, 3, 58, 10, 70, 3, 26, 16, 26]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A22'] = ('Conversion Score = 100 x (all weights minus the weights of the checks the page fails) / all weights. A blank check counts as failed '
                 'until you answer it. Core Web Vitals "good" limits (LCP 2.5 s, INP 200 ms, CLS 0.1) come from Google. The check weights, grade '
                 'thresholds, goal target rates, form field limits and priority values are assumptions of this kit, not industry benchmarks: set '
                 'targets from your own history. A/B test sample size uses the standard two proportion formula with the confidence, power and '
                 'smallest lift set here.')
    ws['A22'].font = K.f(9, False, '777777', True)
    ws['A22'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A22:B36')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'CHECKS, WEIGHTS AND FIXES (weights are assumptions; the order matches the Points lost columns)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Check', 'Weight', 'How to fix it']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (lab, w, fx) in enumerate(CHECKS):
        r = CK_F + i
        cell(r, 4, lab)
        cell(r, 5, w, True, '0')
        cell(r, 6, fx)
        ws.row_dimensions[r].height = 26
    ws.cell(row=CK_L + 1, column=4, value='Total')
    ws.cell(row=CK_L + 1, column=5, value=f'=SUM(E{CK_F}:E{CK_L})')
    ws.cell(row=CK_L + 1, column=5).fill = K.FORMULA_FILL
    ws.cell(row=CK_L + 1, column=5).font = K.f(10, True)
    ws.cell(row=GL_F - 2, column=4, value='GOALS (target rates and field limits are YOUR targets: assumptions, not benchmarks)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Primary goal', 'Target rate', 'Most form fields']):
        ws.cell(row=GL_F - 1, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i in range(GL_L - GL_F + 1):
        r = GL_F + i
        g, t, m = GOALS[i] if i < len(GOALS) else (None, None, None)
        cell(r, 4, g)
        cell(r, 5, t, True, '0.0%')
        cell(r, 6, m, True, '0')
    ws['H3'] = 'LISTS (used by the dropdowns)'
    ws['H3'].font = K.f(10, True, K.DEEP)
    for col, h, vals in (('H', 'Page types', PTYPES), ('I', 'Test status', TSTAT)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(12):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def audit_sheet(wb):
    ws = wb.create_sheet('Page Audit')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Page audit', f'One row per money page. Rows 5 to {4 + len(PAGES)} are DEMO rows for FitForge, a fictional home gym shop (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Take sessions and key events from GA4 (same date range for every row), open the page on a phone and answer each check honestly. '
                'Core Web Vitals come from PageSpeed Insights or the Search Console report. The grey columns score the page, name the biggest gap and the fix, and size the prize.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [38, 16, 13, 10, 10, 10, 9] + [10] * 12 + [8, 8, 8, 7, 26] + \
             [10, 10, 8, 8, 34, 44, 18, 9, 11, 11, 16, 9, 30, 10, 30] + [9] * NCH
    K.header_row(ws, 4, PA_HEAD, formula_cols=PA_F, widths=widths)
    c = PC
    first_check = 8
    for r in range(PA_FIRST, PA_LAST + 1):
        i = r - PA_FIRST
        if i < len(PAGES):
            for col, v in enumerate(PAGES[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        gm = f'MATCH(C{r},{GL_N},0)'
        maxf = f'IFERROR(INDEX({GL_M},{gm})+0,0)'
        for k in range(NCH):
            col = L(first_check + k) if k < 12 else None
            if k < 12:
                fail = f'{col}{r}="No"' if k == 8 else f'{col}{r}<>"Yes"'
                if k == 8:
                    fail = f'OR({col}{r}="No",{col}{r}="")'
            elif k == 12:
                fail = f'N(T{r})>{maxf}'
            elif k == 13:
                fail = f'OR(U{r}="",N(U{r})>{LCPMAX})'
            elif k == 14:
                fail = f'OR(V{r}="",N(V{r})>{INPMAX})'
            else:
                fail = f'OR(W{r}="",N(W{r})>{CLSMAX})'
            f[PA_HL[k]] = f'=IF({e},"",IF({fail},{CKW[k]},0))'
        hl = f'{HL1}{r}:{HLN}{r}'
        f['Conversion rate'] = f'=IF(OR({e},N(D{r})=0,E{r}=""),"",E{r}/D{r})'
        f['Conversion Score (0 to 100)'] = f'=IF({e},"",ROUND(100*(SUM({CK_W})-SUM({hl}))/SUM({CK_W}),0))'
        sc = g('Conversion Score (0 to 100)')
        f['Grade'] = f'=IF({e},"",IF({sc}>={G_A},"A",IF({sc}>={G_B},"B",IF({sc}>={G_C},"C","Fix now"))))'
        f['Gaps found'] = f'=IF({e},"",COUNTIF({hl},">0"))'
        f['Biggest gap'] = f'=IF({e},"",IF(MAX({hl})=0,"None: test new ideas",INDEX({CK_LAB},MATCH(MAX({hl}),{hl},0))))'
        f['Fix first'] = f'=IF({e},"",IF(MAX({hl})=0,"Keep it. Run an A/B test on the offer or the proof",INDEX({CK_FIX},MATCH(MAX({hl}),{hl},0))))'
        bad = f'TRIM(IF(OR(U{r}="",N(U{r})>{LCPMAX}),"LCP ","")&IF(OR(V{r}="",N(V{r})>{INPMAX}),"INP ","")&IF(OR(W{r}="",N(W{r})>{CLSMAX}),"CLS",""))'
        f['Core Web Vitals'] = f'=IF({e},"",IF({bad}="","Good","Fix: "&{bad}))'
        f['Target rate'] = f'=IF({e},"",IFERROR(INDEX({GL_T},{gm})+0,""))'
        cr, tr = g('Conversion rate'), g('Target rate')
        f['Extra conversions a month'] = f'=IF(OR({e},{cr}="",{tr}=""),"",ROUND(MAX(0,D{r}*{tr}-E{r}),0))'
        xc = g('Extra conversions a month')
        f['Extra value a month'] = f'=IF(OR({e},{xc}=""),"",{xc}*N(F{r}))'
        xv = g('Extra value a month')
        f['Priority'] = (f'=IF({e},"",IF({xc}="","Track the key event first",IF({xc}=0,"Keep: at or above target",'
                         f'IF({xv}>={P_HIGH},"High",IF({xv}>={P_MED},"Medium","Low")))))')
        f['Weeks for a test'] = (f'=IF(OR({e},{cr}="",N({cr})=0,N(D{r})=0),"",ROUNDUP(2*{n_per_variant(cr, MDE)}/(D{r}*12/52),0))')
        wk = g('Weeks for a test')
        f['Test or fix?'] = (f'=IF({e},"",IF({wk}="","Track the key event first",IF({wk}<={MAXWK},"A/B test it: about "&{wk}&" weeks",'
                             f'"Just fix it: a test needs "&{wk}&" weeks")))')
        f['Sort key'] = f'=IF(OR({e},N({xv})=0),"",ROUND({xv},0)*1000+(1000-ROW()))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({pa("A")},A{r})>1,"Same page twice",IF(ISERROR({gm}),"Goal not on Settings",'
                           f'IF(ISERROR(MATCH(B{r},{S}!$H$5:$H$16,0)),"Page type not on Settings",IF(N(D{r})=0,"Add sessions",'
                           f'IF(AND(E{r}<>"",N(E{r})>N(D{r})),"More key events than sessions",IF(COUNTBLANK(H{r}:S{r})>0,"Answer every Yes or No check",'
                           f'IF(OR(U{r}="",V{r}="",W{r}=""),"Add the Core Web Vitals",IF(AND(R{r}<>"Yes",E{r}<>""),"Key events entered but not tracked: check the source","OK")))))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PA_HEAD.index(h) + 1
    nf = {4: '#,##0', 5: '#,##0', 6: '#,##0', 7: '0%', 20: '0', 21: '0.0', 22: '0', 23: '0.00',
          idx('Conversion rate'): '0.00%', idx('Conversion Score (0 to 100)'): '0', idx('Gaps found'): '0', idx('Target rate'): '0.0%',
          idx('Extra conversions a month'): '#,##0', idx('Extra value a month'): '#,##0', idx('Weeks for a test'): '0', idx('Sort key'): '0'}
    for h in PA_HL:
        nf[idx(h)] = '0'
    K.style_body(ws, PA_FIRST, PA_LAST, len(PA_HEAD), formula_cols=PA_F, number_formats=nf,
                 wrap_cols=(1, 24, idx('Biggest gap'), idx('Fix first'), idx('Test or fix?'), idx('Data check')))
    for r in range(PA_FIRST, PA_FIRST + len(PAGES)):
        ws.row_dimensions[r].height = 44
    K.dropdown(ws, f'B{PA_FIRST}:B{PA_LAST}', f'{S}!$H$5:$H$16', 'Page types from Settings.')
    K.dropdown(ws, f'C{PA_FIRST}:C{PA_LAST}', GL_N, 'The one action this page exists for.')
    K.dropdown(ws, f'H{PA_FIRST}:O{PA_LAST}', '"Yes,No"', 'Answer as a first time visitor on a phone would see it.')
    K.dropdown(ws, f'P{PA_FIRST}:P{PA_LAST}', '"Yes,No,No form"', 'No form on the page counts as a pass.')
    K.dropdown(ws, f'Q{PA_FIRST}:S{PA_LAST}', '"Yes,No"')
    K.whole_number(ws, f'T{PA_FIRST}:T{PA_LAST}', 0, 60, 'Count every field the visitor must fill on this page (0 if no form).')
    sc = PC['Conversion Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{PA_FIRST}:{sc}{PA_LAST}', ColorScaleRule(start_type='num', start_value=30, start_color='F8D7D3', mid_type='num', mid_value=70, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    gc = PC['Grade']
    for v, fill, fc_ in (('A', 'B7E4A0', '1F1F1F'), ('B', 'D9F2C4', '1F1F1F'), ('C', 'FFF4CC', '1F1F1F'), ('Fix now', 'F8D7D3', '9B2C1F')):
        ws.conditional_formatting.add(f'{gc}{PA_FIRST}:{gc}{PA_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.conditional_formatting.add(f'H{PA_FIRST}:S{PA_LAST}', CellIsRule(operator='equal', formula=['"No"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, color='9B2C1F')))
    cw = PC['Core Web Vitals']
    ws.conditional_formatting.add(f'{cw}{PA_FIRST}:{cw}{PA_LAST}', FormulaRule(formula=[f'LEFT({cw}{PA_FIRST},3)="Fix"'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{cw}{PA_FIRST}:{cw}{PA_LAST}', CellIsRule(operator='equal', formula=['"Good"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    pc = PC['Priority']
    for v, fill in (('High', 'F8D7D3'), ('Medium', 'FCE5CD'), ('Low', 'FFF4CC')):
        ws.conditional_formatting.add(f'{pc}{PA_FIRST}:{pc}{PA_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    xvc = PC['Extra value a month']
    ws.conditional_formatting.add(f'{xvc}{PA_FIRST}:{xvc}{PA_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='max', end_color='F4B183'))
    dc = PC['Data check']
    ws.conditional_formatting.add(f'{dc}{PA_FIRST}:{dc}{PA_LAST}', FormulaRule(formula=[f'AND({dc}{PA_FIRST}<>"",{dc}{PA_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{HLN}{PA_LAST}'
    return ws


def fixplan_sheet(wb):
    ws = wb.create_sheet('Fix Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Fix plan', 'The top 40 pages by extra value a month at your target rate. It sorts itself as you update the Page Audit.')
    ws['A3'] = 'Work from the top. Fix the biggest gap, then decide: test it (enough traffic) or just ship the fix (not enough traffic for a fair test).'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Page URL', 'Grade', 'Score', 'Conversion rate', 'Target rate', 'Extra conversions a month', 'Extra value a month', 'Priority', 'Biggest gap', 'Fix first', 'Test or fix?']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 13)), widths=[5, 40, 8, 7, 10, 9, 11, 11, 10, 34, 50, 28])
    keys = pa('Sort key')
    src = {'B': 'A', 'C': 'Grade', 'D': 'Conversion Score (0 to 100)', 'E': 'Conversion rate', 'F': 'Target rate', 'G': 'Extra conversions a month',
           'H': 'Extra value a month', 'I': 'Priority', 'J': 'Biggest gap', 'K': 'Fix first', 'L': 'Test or fix?'}
    for k in range(1, FP_N + 1):
        r = FP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        for col, h in src.items():
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({pa(h)},{m}))'
    K.style_body(ws, FP_FIRST, FP_FIRST + FP_N - 1, len(head), formula_cols=tuple(range(1, 13)),
                 number_formats={1: '0', 4: '0', 5: '0.00%', 6: '0.0%', 7: '#,##0', 8: '#,##0'}, wrap_cols=(2, 10, 11, 12))
    t = f'I{FP_FIRST}:I{FP_FIRST + FP_N - 1}'
    for v, fill in (('High', 'F8D7D3'), ('Medium', 'FCE5CD'), ('Low', 'FFF4CC')):
        ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = f'A{FP_FIRST}'
    return ws


def tests_sheet(wb):
    ws = wb.create_sheet('Test Planner')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Test planner', f'One row per A/B test. Rows 5 to {4 + len(TESTS)} are DEMO rows (illustrative). 30 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Pick a page from the Page Audit. The sheet takes its baseline rate and traffic, works out the visitors each variant needs and how many '
                'weeks the test will take. Run one test per page at a time, and never stop a test early because it looks like it is winning.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, TP_HEAD, formula_cols=TP_F, widths=[26, 36, 34, 36, 11, 12, 11, 11, 22, 10, 10, 11, 9, 11, 10, 40])
    c = TC
    for r in range(TP_FIRST, TP_LAST + 1):
        i = r - TP_FIRST
        if i < len(TESTS):
            row = list(TESTS[i])
            row[6] = d(row[6])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        m = f'MATCH(B{r},{pa("A")},0)'
        f = {}
        f['Baseline rate'] = f'=IF({e},"",IFERROR(INDEX({pa("Conversion rate")},{m})+0,""))'
        f['Sessions a week'] = f'=IF({e},"",IFERROR(ROUND(INDEX({pa("D")},{m})*12/52,0),""))'
        br, sw = g('Baseline rate'), g('Sessions a week')
        mde = f'IF(E{r}="",{MDE},E{r})'
        f['Visitors per variant'] = f'=IF(OR({e},N({br})=0),"",ROUNDUP({n_per_variant(br, mde)},0))'
        vp = g('Visitors per variant')
        f['Weeks needed'] = f'=IF(OR({vp}="",N({sw})=0),"",ROUNDUP(2*{vp}/{sw},0))'
        wk = g('Weeks needed')
        f['End date'] = f'=IF(OR(G{r}="",{wk}=""),"",G{r}+7*{wk})'
        f['Observed lift'] = f'=IF(OR(H{r}="",N({br})=0),"",H{r}/{br}-1)'
        ed, ol = g('End date'), g('Observed lift')
        f['Verdict'] = (f'=IF({e},"",IF({br}="","Page not in the audit or no key events",IF(F{r}="Won","Ship the variant and log what you learned",'
                        f'IF(OR(F{r}="Lost",F{r}="Inconclusive"),"Keep the original. Try a bolder change",IF({wk}>{MAXWK},"Too slow: "&{wk}&" weeks. Just fix it or test a bigger change",'
                        f'IF(F{r}="Running",IF({DATE}>={ed},"Ready to read: check the result","Running: read it on "&TEXT({ed},"dd mmm yyyy")),'
                        f'"Ready to run: "&{vp}&" visitors per variant, about "&{wk}&" weeks"))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: TP_HEAD.index(h) + 1
    K.style_body(ws, TP_FIRST, TP_LAST, len(TP_HEAD), formula_cols=TP_F,
                 number_formats={5: '0%', 7: 'dd mmm yyyy', 8: '0.00%', idx('Baseline rate'): '0.00%', idx('Sessions a week'): '#,##0', idx('Visitors per variant'): '#,##0',
                                 idx('Weeks needed'): '0', idx('End date'): 'dd mmm yyyy', idx('Observed lift'): '0%'},
                 wrap_cols=(1, 2, 3, 4, 9, idx('Verdict')))
    for r in range(TP_FIRST, TP_FIRST + len(TESTS)):
        ws.row_dimensions[r].height = 40
    K.dropdown(ws, f'B{TP_FIRST}:B{TP_LAST}', pa('A'), 'Pages from the Page Audit.')
    K.dropdown(ws, f'F{TP_FIRST}:F{TP_LAST}', f'{S}!$I$5:$I$10')
    vc = TC['Verdict']
    for start, fill in (('Ship', 'B7E4A0'), ('Too ', 'F8D7D3'), ('Read', 'FFF4CC'), ('Runn', 'D9F2C4')):
        ws.conditional_formatting.add(f'{vc}{TP_FIRST}:{vc}{TP_LAST}', FormulaRule(formula=[f'LEFT({vc}{TP_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'B5'
    return ws


def channels_sheet(wb):
    ws = wb.create_sheet(CHS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Channels', 'Conversion rate by traffic source from GA4 (Reports > Acquisition > Traffic acquisition, same dates). Demo numbers are illustrative.')
    ws['A2'].font = K.f(10, True, 'B45309')
    head = ['Channel', 'Sessions', 'Key events', 'Conversion rate', 'Share of sessions', 'Share of key events', 'Versus site average', 'What it means']
    K.header_row(ws, 4, head, formula_cols=(4, 5, 6, 7, 8), widths=[44, 11, 10, 11, 10, 10, 11, 60])
    last = CH_FIRST + len(CHANNELS) + 2
    tot = last + 1
    for i in range(last - CH_FIRST + 1):
        r = CH_FIRST + i
        if i < len(CHDATA):
            ws[f'A{r}'], ws[f'B{r}'], ws[f'C{r}'] = CHDATA[i]
        e = f'A{r}=""'
        ws[f'D{r}'] = f'=IF(OR({e},N(B{r})=0),"",C{r}/B{r})'
        ws[f'E{r}'] = f'=IF(OR({e},N($B${tot})=0),"",B{r}/$B${tot})'
        ws[f'F{r}'] = f'=IF(OR({e},N($C${tot})=0),"",C{r}/$C${tot})'
        ws[f'G{r}'] = f'=IF(OR(D{r}="",N($D${tot})=0),"",D{r}/$D${tot})'
        ws[f'H{r}'] = (f'=IF(G{r}="","",IF(G{r}>=1.5,"Converts "&TEXT(G{r},"0.0")&"x the site average: give these visitors a fast answer and one clear next step",'
                       f'IF(G{r}<0.67,"Converts well below average: check the landing pages and the intent of this traffic","Close to the site average")))')
    ws[f'A{tot}'] = 'All channels'
    ws[f'B{tot}'] = f'=SUM(B{CH_FIRST}:B{last})'
    ws[f'C{tot}'] = f'=SUM(C{CH_FIRST}:C{last})'
    ws[f'D{tot}'] = f'=IF(N(B{tot})=0,"",C{tot}/B{tot})'
    K.style_body(ws, CH_FIRST, tot, len(head), formula_cols=(4, 5, 6, 7, 8),
                 number_formats={2: '#,##0', 3: '#,##0', 4: '0.00%', 5: '0.0%', 6: '0.0%', 7: '0.0"x"'}, wrap_cols=(1, 8))
    for col in 'ABCD':
        ws[f'{col}{tot}'].font = K.f(10, True)
        ws[f'{col}{tot}'].fill = K.FORMULA_FILL
    ws.conditional_formatting.add(f'G{CH_FIRST}:G{last}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=1, mid_color='FFFFFF', end_type='num', end_value=3, end_color='8BC34A'))
    ws[f'A{tot + 2}'] = ('GA4 shows visits from ChatGPT, Gemini, Copilot and similar assistants in the AI Assistant channel of its default channel group. '
                         'Check Referral too for assistants it does not recognise. Small numbers swing a lot: judge the rate over a quarter, not a week.')
    ws[f'A{tot + 2}'].font = K.f(9, False, '777777', True)
    ws.merge_cells(start_row=tot + 2, start_column=1, end_row=tot + 2, end_column=8)
    ws[f'A{tot + 2}'].alignment = Alignment(wrap_text=True)
    ws.row_dimensions[tot + 2].height = 30
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


GAP_T = 5
TYPE_T = GAP_T + NCH + 3


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGH', [48, 14, 3, 56, 10, 10, 10, 3]):
        ws.column_dimensions[col].width = w
    tot = CH_FIRST + len(CHANNELS) + 3
    kpis = [
        ('Pages audited', f'=COUNTIF({pa("A")},"?*")', '0'),
        ('Average Conversion Score', f'=IFERROR(AVERAGE({pa("Conversion Score (0 to 100)")}),"")', '0'),
        ('Pages graded A', f'=COUNTIF({pa("Grade")},"A")', '0'),
        ('Pages graded Fix now', f'=COUNTIF({pa("Grade")},"Fix now")', '0'),
        ('Sessions a month (audited pages)', f'=SUM({pa("D")})', '#,##0'),
        ('Key events a month (audited pages)', f'=SUM({pa("E")})', '#,##0'),
        ('Conversion rate (audited pages)', f'=IFERROR(SUM({pa("E")})/SUM({pa("D")}),"")', '0.00%'),
        ('Extra conversions a month at target', f'=SUM({pa("Extra conversions a month")})', '#,##0'),
        ('Extra value a month at target', f'=SUM({pa("Extra value a month")})', '#,##0'),
        ('High priority pages', f'=COUNTIF({pa("Priority")},"High")', '0'),
        ('Pages failing Core Web Vitals', f'=COUNTIF({pa("Core Web Vitals")},"Fix*")', '0'),
        ('Pages without a tracked key event', f'=COUNTIFS({pa("A")},"?*",{pa("R")},"<>Yes")', '0'),
        ('Pages with enough traffic to A/B test', f'=COUNTIF({pa("Test or fix?")},"A/B*")', '0'),
        ('Tests running', f'=COUNTIF({rng(TPS, "F", TP_FIRST, TP_LAST)},"Running")', '0'),
        ('Most common biggest gap', f'=IFERROR(INDEX($D${GAP_T + 1}:$D${GAP_T + NCH},MATCH(MAX($F${GAP_T + 1}:$F${GAP_T + NCH}),$F${GAP_T + 1}:$F${GAP_T + NCH},0)),"")', '@'),
        ('AI assistants: conversion rate versus site average', f'=IFERROR({CHS}!G{CH_FIRST + 1},"")', '0.0"x"'),
        ('Data checks to fix', f'=COUNTIFS({pa("A")},"?*",{pa("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right', wrap_text=True)
    ws.row_dimensions[19].height = 44
    ws.cell(row=GAP_T - 1, column=4, value='PAGES FAILING EACH CHECK').font = K.f(10, True, K.DEEP)
    head_cells(ws, GAP_T, 4, ['Check', 'Pages failing', 'Share', 'Biggest gap on'])
    n = f'COUNTIF({pa("A")},"?*")'
    for i in range(NCH):
        r = GAP_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!D{CK_F + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({pa(PA_HL[i])},">0")')
        ws.cell(row=r, column=6, value=f'=IFERROR(E{r}/{n},"")').number_format = '0%'
        ws.cell(row=r, column=7, value=f'=COUNTIF({pa("Biggest gap")},D{r})')
        for cc in range(4, 8):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    # the KPI "most common biggest gap" uses column F (share); rewrite to use counts in E for robustness
    ws['B19'] = f'=IF(MAX($E${GAP_T + 1}:$E${GAP_T + NCH})=0,"None",INDEX($D${GAP_T + 1}:$D${GAP_T + NCH},MATCH(MAX($E${GAP_T + 1}:$E${GAP_T + NCH}),$E${GAP_T + 1}:$E${GAP_T + NCH},0)))'
    ws['A19'] = 'Check failed on the most pages'
    ws.conditional_formatting.add(f'F{GAP_T + 1}:F{GAP_T + NCH}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=1, end_color='F4B183'))
    ws.cell(row=TYPE_T - 1, column=4, value='BY PAGE TYPE').font = K.f(10, True, K.DEEP)
    head_cells(ws, TYPE_T, 4, ['Page type', 'Pages', 'Average score', 'Extra value a month'])
    for i in range(len(PTYPES)):
        r = TYPE_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{5 + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({pa("B")},D{r})')
        ws.cell(row=r, column=6, value=f'=IFERROR(AVERAGEIF({pa("B")},D{r},{pa("Conversion Score (0 to 100)")}),"")').number_format = '0'
        ws.cell(row=r, column=7, value=f'=SUMIF({pa("B")},D{r},{pa("Extra value a month")})').number_format = '#,##0'
        for cc in range(4, 8):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Pages failing each check'
    ch.add_data(Reference(ws, min_col=5, min_row=GAP_T + 1, max_row=GAP_T + NCH), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=GAP_T + 1, max_row=GAP_T + NCH))
    ch.legend = None
    ch.height, ch.width = 11, 18
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'I4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Extra value a month by page type'
    ch2.add_data(Reference(ws, min_col=7, min_row=TYPE_T + 1, max_row=TYPE_T + len(PTYPES)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=TYPE_T + 1, max_row=TYPE_T + len(PTYPES)))
    ch2.legend = None
    ch2.height, ch2.width = 8, 18
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'I27')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    audit_sheet(wb)
    fixplan_sheet(wb)
    tests_sheet(wb)
    channels_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'FitForge, every page, .example URL, traffic number, key event count, value, test and channel row in the demo are fictional and illustrative.', ''),
        ('Core Web Vitals', 'Google treats LCP up to 2.5 seconds, INP up to 200 milliseconds and CLS up to 0.1 as good, measured at the 75th percentile of page loads.', 'https://web.dev/articles/vitals'),
        ('Key events', 'In GA4, you mark an event that measures an important user action as a key event, and then you can report on it. Mark the goal event of each page so its conversion rate can be measured.', 'https://support.google.com/analytics/answer/13128484'),
        ('Sample size', 'Visitors per variant use the standard two proportion formula: (z for the confidence + z for the power) squared x (p1(1 minus p1) + p2(1 minus p2)) / (p2 minus p1) squared, '
                        'where p1 is the baseline rate and p2 the rate after the smallest lift worth finding.', ''),
        ('Assumptions', 'The check weights, the grade thresholds, the goal target rates, the form field limits per goal, the priority values, the 95% confidence, the 80% power, '
                        'the 20% smallest lift and the 6 week test limit are assumptions of this kit. Set target rates from your own history, not from someone else\'s benchmark.', ''),
    ])
    K.start_here(
        wb, 'Conversion Pages Kit',
        [
            'This workbook audits every page that should turn visitors into buyers or leads: it scores 16 checks, names the biggest gap and its fix, '
            'checks Core Web Vitals, sizes the prize at your target rate and tells you whether to A/B test or just fix it.',
            f'A worked demo for a fictional home gym shop ({len(PAGES)} pages, {len(TESTS)} tests, {len(CHANNELS)} channels) shows every score, gap, '
            'priority and sample size working. Replace it with your own pages.',
        ],
        [
            ('Page Audit', 'One row per money page, 500 rows ready. Conversion rate, Conversion Score, grade, biggest gap, fix, Core Web Vitals, extra conversions and value, priority and test or fix.'),
            ('Fix Plan', 'The top 40 pages by extra value, sorted automatically, with the fix for each.'),
            ('Test Planner', 'A/B tests with baseline rate, visitors per variant, weeks needed, end date, observed lift and a verdict.'),
            ('Channels', 'Conversion rate by traffic source, including AI assistants, compared with the site average.'),
            ('Dashboard', '17 key numbers, pages failing each check, results by page type and two charts.'),
            ('Settings', 'Your rules, check weights and fixes, goal targets and form field limits, test settings and dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to review pages, rewrite headlines and CTAs, cut forms and plan tests, including a 5 prompt chained workflow.'),
            ('Checklist', 'The conversion page routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Page Audit, Test Planner and Channels.',
            'On Settings, set Today, your brand and domain, and your own target rate and form field limit for each goal.',
            'In GA4, mark the goal of every money page as a key event, then copy sessions and key events for the last full month.',
            'Open each page on a phone and answer the 12 Yes or No checks. Add form fields and the three Core Web Vitals.',
            'Work the Fix Plan from the top: ship the fix for each page\'s biggest gap.',
            'For pages marked A/B test it, add a test to the Test Planner and let it run the full length.',
            'Repeat the audit every month and watch the Dashboard and the Channels tab.',
        ],
        url,
    )
    order = ['Start Here', 'Page Audit', 'Fix Plan', 'Test Planner', 'Channels', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Page Audit', 'header_row': 4, 'rows': 12,
           'cols': [1, 3, len(PA_IN) + 1, len(PA_IN) + 2, len(PA_IN) + 5, len(PA_IN) + 10],
           'formula_idx': [2, 3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Page Audit', PA_HEAD, PA_FIRST, len(PAGES), PC)):
        print(i, row['Page URL'].replace(U, '/'), '|', row['Conversion rate'], row['Conversion Score (0 to 100)'], row['Grade'], row['Gaps found'], '|', row['Biggest gap'],
              '|', row['Core Web Vitals'], row['Target rate'], row['Extra conversions a month'], row['Extra value a month'], row['Priority'], '|', row['Weeks for a test'],
              row['Test or fix?'], '|', row['Data check'])
    fp = wb['Fix Plan']
    for r in range(FP_FIRST, FP_FIRST + 10):
        print([fp.cell(row=r, column=c).value for c in (1, 2, 4, 8, 9)])
    for row in table(wb, 'Test Planner', TP_HEAD, TP_FIRST, len(TESTS), TC):
        print(row['Test name'], '|', row['Baseline rate'], row['Sessions a week'], row['Visitors per variant'], row['Weeks needed'], row['End date'], row['Observed lift'], '|', row['Verdict'])
    ch = wb['Channels']
    for r in range(CH_FIRST, CH_FIRST + len(CHANNELS) + 4):
        print([ch.cell(row=r, column=c).value for c in range(1, 9)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)})
    print([(dsh.cell(row=r, column=4).value, dsh.cell(row=r, column=5).value, dsh.cell(row=r, column=7).value) for r in range(GAP_T + 1, GAP_T + 1 + NCH)])
    print([[dsh.cell(row=r, column=c).value for c in range(4, 8)] for r in range(TYPE_T + 1, TYPE_T + 1 + len(PTYPES))])


DB, BU, PL, HD, LP, BL, CT, RW = ('/products/adjustable-dumbbells/', '/collections/home-gym-bundles/', '/free-workout-plan/', '/home-gym-design/',
                                  '/lp/black-friday-racks/', '/blog/best-home-gym-equipment/', '/contact/', '/products/smart-rower/')
EXPECT = {
    (DB, 'Conversion rate'): 0.015, (DB, 'Conversion Score (0 to 100)'): 84, (DB, 'Grade'): 'B', (DB, 'Gaps found'): 3,
    (DB, 'Biggest gap'): 'Proof near the CTA (reviews, ratings, numbers)', (DB, 'Core Web Vitals'): 'Fix: LCP', (DB, 'Extra conversions a month'): 600,
    (DB, 'Extra value a month'): 192000, (DB, 'Priority'): 'High', (DB, 'Weeks for a test'): 5, (DB, 'Test or fix?'): 'A/B test it: about 5 weeks',
    (BU, 'Conversion Score (0 to 100)'): 53, (BU, 'Grade'): 'C', (BU, 'Gaps found'): 8, (BU, 'Biggest gap'): 'Value proposition clear in the first screen',
    (BU, 'Core Web Vitals'): 'Fix: LCP INP CLS', (BU, 'Extra conversions a month'): 135, (BU, 'Extra value a month'): 121500,
    (PL, 'Conversion Score (0 to 100)'): 81, (PL, 'Biggest gap'): 'Form fields at or under the limit for the goal', (PL, 'Extra conversions a month'): 120,
    (PL, 'Priority'): 'Low', (PL, 'Test or fix?'): 'Just fix it: a test needs 21 weeks',
    (HD, 'Biggest gap'): 'One primary CTA visible without scrolling', (HD, 'Extra value a month'): 57600, (HD, 'Test or fix?'): 'Just fix it: a test needs 155 weeks',
    (LP, 'Conversion Score (0 to 100)'): 60, (LP, 'Biggest gap'): 'Message match: headline matches the search or ad promise',
    (BL, 'Extra conversions a month'): 1875, (BL, 'Priority'): 'Medium',
    (CT, 'Conversion Score (0 to 100)'): 43, (CT, 'Grade'): 'Fix now', (CT, 'Gaps found'): 9,
    (RW, 'Conversion Score (0 to 100)'): 94, (RW, 'Grade'): 'A', (RW, 'Biggest gap'): 'Price or cost of the next step is clear',
    ('/club/sign-up/', 'Core Web Vitals'): 'Fix: LCP INP CLS',
    ('/products/folding-treadmill/', 'Conversion Score (0 to 100)'): 100, ('/products/folding-treadmill/', 'Priority'): 'Keep: at or above target',
}


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, 'Page Audit', PA_HEAD, PA_FIRST, len(PAGES), PC)
    v = {r['Page URL'].replace(U, '/'): r for r in rows}
    for k, row in v.items():
        want = 'Key events entered but not tracked: check the source' if k == CT else 'OK'
        assert row['Data check'] == want, (k, row['Data check'])
    for (page, key), want in EXPECT.items():
        got = v[page][key]
        if isinstance(want, float):
            assert got is not None and abs(got - want) < 1e-6, (page, key, got, want)
        else:
            assert got == want, (page, key, got, want)
    fp = wb['Fix Plan']
    assert [fp[f'B{r}'].value.replace(U, '/') for r in range(FP_FIRST, FP_FIRST + 3)] == [DB, BU, HD], [fp[f'B{r}'].value for r in range(FP_FIRST, FP_FIRST + 3)]
    assert fp[f'A{FP_FIRST + 9}'].value in ('', None) and fp[f'A{FP_FIRST + 8}'].value == 9
    tv = {r['Test name']: r for r in table(wb, 'Test Planner', TP_HEAD, TP_FIRST, len(TESTS), TC)}
    t1 = tv['Reviews next to Add to cart']
    assert (t1['Visitors per variant'], t1['Sessions a week'], t1['Weeks needed'], t1['Verdict']) == (28301, 13846, 5, 'Running: read it on 04 Jan 2027'), t1
    t2 = tv['Price on the rower page']
    assert (t2['Visitors per variant'], t2['Weeks needed'], t2['Verdict']) == (9795, 13, 'Ship the variant and log what you learned') and abs(t2['Observed lift'] - 0.3) < 1e-9, t2
    assert tv['Shorter plan form']['Verdict'] == 'Too slow: 21 weeks. Just fix it or test a bigger change', tv['Shorter plan form']
    ch = wb[CHS]
    assert abs(ch[f'D{CH_FIRST + 1}'].value - 0.04) < 1e-9 and round(ch[f'G{CH_FIRST + 1}'].value, 1) == 2.3, ch[f'G{CH_FIRST + 1}'].value
    assert abs(ch[f'D{CH_FIRST + len(CHANNELS) + 3}'].value - 1747 / 100900) < 1e-9
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)}
    assert kk['Pages audited'] == 12 and kk['Pages graded A'] == 4 and kk['Pages graded Fix now'] == 1 and kk['High priority pages'] == 5, kk
    assert kk['Pages failing Core Web Vitals'] == 4 and kk['Pages with enough traffic to A/B test'] == 1 and kk['Data checks to fix'] == 1, kk
    assert kk['Check failed on the most pages'] == 'Answer block for AI and search visitors (specs, Q and A)' and kk['Extra conversions a month at target'] == 2987, kk
    assert dsh[f'E{GAP_T + 12}'].value == 7, dsh[f'E{GAP_T + 12}'].value
    assert wb[S][f'E{CK_L + 1}'].value == 100
    return rows
