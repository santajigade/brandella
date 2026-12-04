"""Weekly Learnings Kit workbook (asset 36): an SEO experiment tracker.

Test Log (500 rows): one row per SEO test or change. The sheet works out the end date and status, the change on the
changed pages and on the control pages, the net lift (changed pages against control pages), a confidence label from plain
rules (control group, pages, clicks, other events in the window, size of the change, length of the window), the result,
a suggested decision, a check on your own decision and lesson, and the week the test was read.
Idea Backlog (200 rows): ICE scores, past results for the same change type, a rank among open ideas and a next step.
Weekly Journal: one row per week with tests started, read and won, and a check that every past week has a lesson.
Playbook: what works on this site, by change type, with the latest lesson. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

TL_FIRST, TL_LAST = 5, 504     # Test Log (500 rows)
IB_FIRST, IB_LAST = 5, 204     # Idea Backlog (200 rows)
WJ_FIRST, WJ_N = 5, 52         # Weekly Journal (52 weeks)
PB_FIRST = 5                   # Playbook
S = 'Settings'
TLS, IBS, WJS, PBS = "'Test Log'", "'Idea Backlog'", "'Weekly Journal'", 'Playbook'

RULES = [
    ('Your brand name', 'Lumen Lane', '@'),
    ('Your website domain (no https, no www)', 'lumenlane.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 10), 'dd mmm yyyy'),
    ('Measure each test for this many days when the row leaves it blank', 28, '0'),
    ('Shortest window for High confidence (days)', 28, '0'),
    ('Fewest pages in each group (changed and control)', 20, '0'),
    ('Fewest clicks to the changed pages in the before window', 1000, '#,##0'),
    ('Smallest net lift that counts as a win or a loss', 0.05, '0%'),
    ('ICE method (Average or Multiply)', 'Average', '@'),
    ('Ideas to plan next (top N open ideas)', 3, '0'),
]
(BRAND, SITE, DATE, DEFDAYS, HIGHDAYS, MINP, MINVOL, MINLIFT, ICEM, TOPN) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
CHANGES = ['Title tag', 'Meta description', 'Internal links', 'Content refresh', 'FAQ or answer block', 'Schema markup', 'Page speed',
           'Image alt and media', 'Template layout', 'Other']
DESIGNS = ['Split test (control group)', 'Before and after', 'Rollout to all pages']
SPLIT = DESIGNS[0]
METRICS = ['Clicks', 'Impressions', 'CTR', 'Average position', 'Conversions', 'AI clicks']
EVENTS = ['None', 'Core update', 'Other Google update', 'Seasonality', 'Site change', 'Campaign or PR']
DECISIONS = ['Roll out', 'Revert', 'Retest', 'Keep watching']
ISTAT = ['Idea', 'Planned', 'In test', 'Done', 'Dropped']
TAGS = ['Titles and snippets', 'Content', 'Links', 'Technical', 'AI search', 'Tracking', 'Process']
CH_R, DS_R, MT_R, EV_R, DC_R, IS_R, TG_R = (f'{S}!${c}$5:${c}$16' for c in 'MNOPQRS')

# Demo: Lumen Lane, a fictional home lighting store (lumenlane.example). All data is illustrative.
TESTS = [
    # id, name, change type, hypothesis, design, pages, control pages, start, days, metric, changed before, changed after,
    # control before, control after, clicks before, other event, decision, lesson, owner, notes
    ('T01', 'Benefit and year in category titles', 'Title tag',
     'We believe adding the main benefit and the year to category titles will lift clicks because searchers compare fresh options.',
     SPLIT, 40, 40, '2026-09-07', None, 'Clicks', 4000, 4600, 4100, 4182, 4000, 'None', 'Roll out',
     'Benefit first titles beat plain product names on category pages.', 'Asha', ''),
    ('T02', 'FAQ blocks on product guides', 'FAQ or answer block',
     'We believe a 5 question FAQ on each guide will lift clicks because it answers follow up questions.',
     SPLIT, 30, 30, '2026-09-14', None, 'Clicks', 2400, 2520, 2500, 2575, 2400, 'None', None, None, 'Ravi', ''),
    ('T03', 'Blog to category internal links', 'Internal links',
     'We believe 3 links from each blog post to its category will lift category clicks because Google finds them more important.',
     'Before and after', 25, None, '2026-09-14', None, 'Clicks', 1800, 2250, None, None, 1800, 'None', 'Roll out',
     'Links looked good, but there was no control group to prove it.', 'Asha', ''),
    ('T04', 'AI written meta descriptions', 'Meta description',
     'We believe AI rewritten meta descriptions will lift clicks because they are shorter and more direct.',
     SPLIT, 50, 50, '2026-09-21', None, 'Clicks', 5000, 4600, 5100, 5151, 5000, 'None', 'Revert',
     'Generic AI descriptions lost clicks. Keep the product details people search for.', 'Ravi', ''),
    ('T05', 'Product schema on lamp pages', 'Schema markup',
     'We believe complete Product markup will lift clicks because results can show price and availability.',
     SPLIT, 30, 30, '2026-10-26', None, 'Clicks', 3000, 3600, 3100, 3255, 3000, 'Core update', 'Retest',
     'The November core update ran through the window. Retest in a quiet month.', 'Mei', ''),
    ('T06', 'Compressed hero images', 'Page speed',
     'We believe lighter hero images will lift clicks because faster pages keep mobile visitors.',
     SPLIT, 20, 20, '2026-11-25', 21, 'Clicks', 1500, None, 1550, None, 1500, 'None', None, None, 'Mei', ''),
    ('T07', 'Refresh 2024 buying guides', 'Content refresh',
     'We believe updated prices, photos and steps will lift clicks because the guides look out of date.',
     SPLIT, 20, 20, '2026-10-05', None, 'Clicks', 2200, None, 2300, None, 2200, 'None', None, None, 'Ravi', 'After numbers not pulled yet'),
    ('T08', 'New category page layout', 'Template layout',
     'We believe filters above the product grid will lift clicks and conversions because shoppers find lamps faster.',
     SPLIT, 25, 25, None, None, 'Conversions', None, None, None, None, None, 'None', None, None, 'Asha', 'Waiting for design'),
    ('T09', 'Short answer at the top of guides', 'FAQ or answer block',
     'We believe a 40 word answer under the H1 will lift clicks because it matches how people ask questions in AI search.',
     SPLIT, 30, 30, '2026-09-28', 21, 'Clicks', 1500, 1800, 1600, 1680, 1500, 'None', 'Roll out',
     'Direct answers first helped. Keep the detail below them.', 'Mei', ''),
    ('T10', 'Benefit titles on product pages', 'Title tag',
     'We believe benefit first titles will work on product pages too.',
     SPLIT, 20, 20, '2026-10-05', None, 'Clicks', 1200, 1320, 1250, 1250, 1200, 'None', 'Roll out', None, 'Asha', ''),
    ('T11', 'Descriptive alt text on room photos', 'Image alt and media',
     'We believe descriptive alt text will lift image and web clicks.',
     SPLIT, 8, 8, '2026-09-21', None, 'Clicks', 800, 880, 820, 820, 800, 'None', 'Retest',
     'Too few pages to trust. Retest on 40 pages.', 'Mei', ''),
    ('T12', 'Related product links in guides', 'Internal links',
     'We believe links from guides to related products will lift the products\' positions because they gain internal links.',
     SPLIT, 25, 25, '2026-09-28', None, 'Average position', 12.0, 9.6, 11.5, 11.27, 2000, 'None', 'Roll out',
     'Contextual links from guides moved product pages up.', 'Ravi', ''),
]
IDEAS = [
    # idea, change type, pages affected, impact, confidence, ease, evidence, status, notes
    ('Benefit and year in every category title', 'Title tag', 120, 8, 9, 9, 'T01 and T10 won', 'Planned', ''),
    ('40 word answer on the top 50 guides', 'FAQ or answer block', 50, 7, 6, 7, 'T09 won with medium confidence', 'Idea', ''),
    ('Rewrite meta descriptions with AI again', 'Meta description', 200, 4, 2, 8, 'T04 lost', 'Idea', ''),
    ('Compress hero images on all pages', 'Page speed', 300, 5, 5, 6, 'T06 running', 'In test', ''),
    ('Link related products from every guide', 'Internal links', 80, 7, 7, 6, 'T12 won', 'Idea', ''),
    ('Product schema on accessories', 'Schema markup', 60, 5, 3, 5, 'T05 unclear', 'Idea', ''),
    ('Refresh all 2024 guides', 'Content refresh', 45, 8, 6, 4, 'Guides look dated', 'Idea', ''),
    ('Filters above the grid on category pages', 'Template layout', 30, 9, 4, 2, 'User tests liked it', 'Idea', ''),
    ('Alt text on every room photo', 'Image alt and media', 400, 3, 5, 8, 'T11 too small to read', 'Idea', ''),
    ('Video on lamp guides', 'Other', 20, 6, 3, 3, 'No data yet', 'Dropped', 'Too costly for now'),
]
JOURNAL = {
    # week index: (biggest win, lesson, tag, next action, owner)
    0: ('Launched T01 on 40 category pages', 'Write the hypothesis before the change, not after', 'Process', 'Pick the control pages for T02', 'Asha'),
    1: ('Two tests started the same week', 'Split pages by template so groups are alike', 'Process', 'Check the control group is not linked from the test pages', 'Ravi'),
    2: ('T04 and T11 started', 'Eight pages is too few for a fair group', 'Process', 'Use 20 or more pages a group', 'Mei'),
    3: ('T09 and T12 started', 'Answer first works in AI era guides too', 'AI search', 'Note AI Overview presence for T09 queries', 'Mei'),
    4: ('T01 read: benefit titles won', 'Benefit first titles lift clicks on category pages', 'Titles and snippets', 'Plan the same change on product pages (T10)', 'Asha'),
    5: ('T03 read: links up 25% but no control', 'A before and after result is a lead, not proof', 'Links', 'Retest internal links with a control group', 'Asha'),
    6: ('T09 won, T04 lost', 'Generic AI meta descriptions lose to specific product details', 'Titles and snippets', 'Revert T04 on all 50 pages', 'Ravi'),
    7: ('T12 read: positions up', 'Contextual links beat footer links', 'Links', 'Add related product links to all guides', 'Ravi'),
    8: ('T10 read: benefit titles won again', 'A pattern that wins twice can go into the playbook', 'Titles and snippets', 'Roll out to every category title', 'Asha'),
    9: ('Core update started on 10 Nov', 'Do not read tests while a core update rolls out', 'Process', 'Mark 10 Nov and 24 Nov in GA4 and the tracker', 'Mei'),
    12: ('Search Console now shows AI clicks', 'Track AI clicks as their own metric from now on', 'AI search', 'Add AI clicks to the next answer block test', 'Mei'),
}

TL_IN = ['Test ID', 'Test name', 'Change type', 'Hypothesis', 'Test design', 'Pages changed', 'Control pages', 'Start date', 'Measure for (days)',
         'Metric', 'Changed pages: before', 'Changed pages: after', 'Control pages: before', 'Control pages: after',
         'Clicks to changed pages (before window)', 'Something else in the window?', 'Your decision', 'Lesson learned', 'Owner', 'Notes']
TL_FH = ['End date', 'Status', 'Changed pages change', 'Control change', 'Net lift', 'Confidence', 'Result', 'Suggested decision', 'Decision check',
         'Read in week', 'Lesson key', 'Data check']
TL_HEAD = TL_IN + TL_FH
TC = {h: L(i + 1) for i, h in enumerate(TL_HEAD)}
TL_F = tuple(range(len(TL_IN) + 1, len(TL_HEAD) + 1))

IB_IN = ['Idea', 'Change type', 'Pages affected', 'Impact (1 to 10)', 'Confidence (1 to 10)', 'Ease (1 to 10)', 'Evidence', 'Status', 'Notes']
IB_FH = ['ICE score', 'Past results for this change type', 'Rank (open ideas)', 'Next step', 'Data check']
IB_HEAD = IB_IN + IB_FH
IC = {h: L(i + 1) for i, h in enumerate(IB_HEAD)}
IB_F = tuple(range(len(IB_IN) + 1, len(IB_HEAD) + 1))

PB_HEAD = ['Change type', 'Tests', 'Read', 'Wins', 'Losses', 'Flat', 'Reliable wins (High or Medium)', 'Reliable losses', 'Win rate',
           'Average lift of wins', 'What we know', 'Latest lesson']


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def tl(h):
    return rng(TLS, TC.get(h, h), TL_FIRST, TL_LAST)


def ib(h):
    return rng(IBS, IC.get(h, h), IB_FIRST, IB_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules and the lists behind every dropdown. Change a blue value and every label updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRS', [60, 14, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 22, 24, 16, 18, 14, 10, 20]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    K.dropdown(ws, 'B13', '"Average,Multiply"', 'Average keeps ICE on a 1 to 10 scale. Multiply gives 1 to 1,000.')
    ws['A17'] = ('Net lift = (1 + change on the changed pages) / (1 + change on the control pages) - 1, so a general rise or fall that hits both groups '
                 'cancels out. For Average position, lower is better, so the change is (before - after) / before. Without a control group the net '
                 'lift is the raw change. Confidence is a plain rule label, not a statistical test: Low when something else happened in the window, '
                 'there is no control group, a group has too few pages, the pages had too few clicks, or the change is smaller than the smallest '
                 'lift; Medium when the window is shorter than the High window; otherwise High. Every number on this tab is an assumption of this '
                 'kit for you to change. Google does not publish thresholds for SEO tests.')
    ws['A17'].font = K.f(9, False, '777777', True)
    ws['A17'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A17:B32')
    ws['M3'] = 'LISTS (used by the dropdowns; add your own in the empty cells)'
    ws['M3'].font = K.f(10, True, K.DEEP)
    for col, h, vals in (('M', 'Change types', CHANGES), ('N', 'Test designs', DESIGNS), ('O', 'Metrics', METRICS), ('P', 'Other events', EVENTS),
                         ('Q', 'Decisions', DECISIONS), ('R', 'Idea status', ISTAT), ('S', 'Journal tags', TAGS)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(12):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def test_sheet(wb):
    ws = wb.create_sheet('Test Log')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Test log', f'One row per SEO test or change. Rows 5 to {4 + len(TESTS)} are DEMO rows for Lumen Lane, a fictional lighting store (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Write the hypothesis before you change anything. Compare windows of the same length before and after, for the changed pages and for '
                'a control group of similar pages you did not change. The grey columns read the result and suggest what to do.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [7, 30, 18, 46, 20, 8, 8, 11, 9, 12, 10, 10, 10, 10, 11, 14, 12, 40, 10, 22,
              11, 20, 10, 10, 9, 28, 8, 30, 34, 11, 6, 30]
    K.header_row(ws, 4, TL_HEAD, formula_cols=TL_F, widths=widths)
    c = TC
    for r in range(TL_FIRST, TL_LAST + 1):
        i = r - TL_FIRST
        if i < len(TESTS):
            row = list(TESTS[i])
            row[7] = d(row[7])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        win = f'IF(N(I{r})>0,I{r},{DEFDAYS})'
        f = {}
        f['End date'] = f'=IF(OR({e},H{r}=""),"",H{r}+{win})'
        end = g('End date')
        f['Status'] = (f'=IF({e},"",IF(H{r}="","Planned",IF(H{r}>{DATE},"Scheduled: starts "&TEXT(H{r},"dd mmm yyyy"),IF({DATE}<{end},'
                       f'"Running: "&({end}-{DATE})&IF({end}-{DATE}=1," day left"," days left"),IF(OR(K{r}="",L{r}=""),"Add the after numbers",'
                       f'IF(AND(E{r}="{SPLIT}",OR(M{r}="",N{r}="")),"Add the control numbers","Read"))))))')
        st = g('Status')
        f['Changed pages change'] = f'=IF(OR({e},{st}<>"Read"),"",IF(N(K{r})=0,"",IF(J{r}="Average position",(K{r}-L{r})/K{r},(L{r}-K{r})/K{r})))'
        f['Control change'] = (f'=IF(OR({e},{st}<>"Read",E{r}<>"{SPLIT}"),"",IF(N(M{r})=0,"",IF(J{r}="Average position",(M{r}-N{r})/M{r},(N{r}-M{r})/M{r})))')
        cw, cc = g('Changed pages change'), g('Control change')
        f['Net lift'] = f'=IF({cw}="","",IF({cc}="",{cw},(1+{cw})/(1+{cc})-1))'
        nl = g('Net lift')
        f['Confidence'] = (f'=IF({nl}="","",IF(AND(P{r}<>"",P{r}<>"None"),"Low: "&LOWER(P{r})&" in the window",IF(E{r}<>"{SPLIT}","Low: no control group",'
                           f'IF(OR(N(F{r})<{MINP},N(G{r})<{MINP}),"Low: too few pages",IF(N(O{r})<{MINVOL},"Low: too few clicks",'
                           f'IF(ABS({nl})<{MINLIFT},"Low: change smaller than noise",IF({win}<{HIGHDAYS},"Medium: short window","High")))))))')
        cf = g('Confidence')
        f['Result'] = f'=IF({nl}="","",IF({nl}>={MINLIFT},"Win",IF({nl}<=-{MINLIFT},"Loss","Flat")))'
        rs = g('Result')
        f['Suggested decision'] = (f'=IF({rs}="","",IF({rs}="Win",IF(LEFT({cf},4)="High","Roll out to similar pages",IF(LEFT({cf},6)="Medium","Roll out, keep watching",'
                                   f'IF({cf}="Low: no control group","Retest with a control group","Retest: the result is not reliable yet"))),'
                                   f'IF({rs}="Loss",IF(LEFT({cf},3)="Low","Retest before you revert","Revert the change"),"Flat: keep the cheaper version, log the lesson")))')
        f['Decision check'] = (f'=IF(OR({e},{st}<>"Read"),"",IF(Q{r}="","Decide and log it",IF(AND(Q{r}="Roll out",{rs}="Loss"),"Check: you are rolling out a loss",'
                               f'IF(AND(Q{r}="Roll out",LEFT({cf},3)="Low"),"Check: rolling out a low confidence result",IF(TRIM(R{r})="","Write the lesson","OK")))))')
        f['Read in week'] = f'=IF(OR({e},{end}=""),"",{end}-WEEKDAY({end},2)+1)'
        f['Lesson key'] = f'=IF(OR({e},TRIM(R{r})=""),0,ROW())'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({tl("A")},A{r})>1,"Same Test ID twice",IF(ISERROR(MATCH(C{r},{CH_R},0)),"Change type not on Settings",'
                           f'IF(TRIM(D{r})="","Write the hypothesis first",IF(N(F{r})=0,"Add the pages changed",IF(AND(E{r}="{SPLIT}",N(G{r})=0),"Add the control pages",'
                           f'IF(AND(H{r}<>"",K{r}="",{DATE}>=H{r}),"Add the before numbers","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: TL_HEAD.index(h) + 1
    nf = {6: '0', 7: '0', 8: 'dd mmm yyyy', 9: '0', 11: '#,##0.##', 12: '#,##0.##', 13: '#,##0.##', 14: '#,##0.##', 15: '#,##0',
          idx('End date'): 'dd mmm yyyy', idx('Changed pages change'): '0%', idx('Control change'): '0%', idx('Net lift'): '0%', idx('Read in week'): 'dd mmm yyyy',
          idx('Lesson key'): '0'}
    K.style_body(ws, TL_FIRST, TL_LAST, len(TL_HEAD), formula_cols=TL_F, number_formats=nf,
                 wrap_cols=(2, 4, 18, 20, idx('Status'), idx('Confidence'), idx('Suggested decision'), idx('Decision check'), idx('Data check')))
    for r in range(TL_FIRST, TL_FIRST + len(TESTS)):
        ws.row_dimensions[r].height = 46
    K.dropdown(ws, f'C{TL_FIRST}:C{TL_LAST}', CH_R, 'Change types from Settings.')
    K.dropdown(ws, f'E{TL_FIRST}:E{TL_LAST}', DS_R, 'A split test compares changed pages with similar pages you did not change.')
    K.dropdown(ws, f'J{TL_FIRST}:J{TL_LAST}', MT_R, 'One main metric per test. For Average position, lower is better.')
    K.dropdown(ws, f'P{TL_FIRST}:P{TL_LAST}', EV_R, 'Check the Google Search Status Dashboard and your own calendar for the test window.')
    K.dropdown(ws, f'Q{TL_FIRST}:Q{TL_LAST}', DC_R)
    nlc = TC['Net lift']
    ws.conditional_formatting.add(f'{nlc}{TL_FIRST}:{nlc}{TL_LAST}', ColorScaleRule(start_type='num', start_value=-0.2, start_color='F8D7D3', mid_type='num', mid_value=0, mid_color='FFFFFF', end_type='num', end_value=0.2, end_color='8BC34A'))
    rc = TC['Result']
    for v, fill, fc_ in (('Win', 'B7E4A0', '1F1F1F'), ('Loss', 'F8D7D3', '9B2C1F'), ('Flat', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{rc}{TL_FIRST}:{rc}{TL_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    cfc = TC['Confidence']
    for start, fill in (('High', 'D9F2C4'), ('Medi', 'FFF4CC'), ('Low:', 'FCE5CD')):
        ws.conditional_formatting.add(f'{cfc}{TL_FIRST}:{cfc}{TL_LAST}', FormulaRule(formula=[f'LEFT({cfc}{TL_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill)))
    sc = TC['Status']
    for start, fill in (('Runn', 'FFF4CC'), ('Add ', 'F8D7D3'), ('Read', 'D9F2C4'), ('Plan', 'EEEEEE'), ('Sche', 'EEEEEE')):
        ws.conditional_formatting.add(f'{sc}{TL_FIRST}:{sc}{TL_LAST}', FormulaRule(formula=[f'LEFT({sc}{TL_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill)))
    for h in ('Decision check', 'Data check'):
        col = TC[h]
        ws.conditional_formatting.add(f'{col}{TL_FIRST}:{col}{TL_LAST}', FormulaRule(formula=[f'AND({col}{TL_FIRST}<>"",{col}{TL_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{TC["Data check"]}{TL_LAST}'
    return ws


def backlog_sheet(wb):
    ws = wb.create_sheet('Idea Backlog')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Idea backlog', f'One row per test idea, scored with ICE (Impact, Confidence, Ease, each 1 to 10). Rows 5 to {4 + len(IDEAS)} are DEMO rows. 200 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Confidence should come from evidence: a past test, Search Console data, a competitor pattern or user research. The sheet checks the '
                'Playbook, so a change type that already lost on your site is flagged and one that won twice can be rolled out without another test.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, IB_HEAD, formula_cols=IB_F, widths=[40, 20, 9, 9, 10, 8, 30, 10, 22, 9, 30, 9, 46, 26])
    c = IC
    for r in range(IB_FIRST, IB_LAST + 1):
        i = r - IB_FIRST
        if i < len(IDEAS):
            for col, v in enumerate(IDEAS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['ICE score'] = f'=IF({e},"",IF({ICEM}="Multiply",N(D{r})*N(E{r})*N(F{r}),ROUND((N(D{r})+N(E{r})+N(F{r}))/3,1)))'
        f['Past results for this change type'] = f'=IF({e},"",IFERROR(INDEX({PBS}!$K${PB_FIRST}:$K${PB_FIRST + 11},MATCH(B{r},{PBS}!$A${PB_FIRST}:$A${PB_FIRST + 11},0)),"No tests yet"))'
        sc = g('ICE score')
        if r == IB_FIRST:
            prior = '0'
        else:
            prior = (f'COUNTIFS($H${IB_FIRST}:H{r - 1},"Idea",${c["ICE score"]}${IB_FIRST}:{c["ICE score"]}{r - 1},{sc})'
                     f'+COUNTIFS($H${IB_FIRST}:H{r - 1},"Planned",${c["ICE score"]}${IB_FIRST}:{c["ICE score"]}{r - 1},{sc})')
        f['Rank (open ideas)'] = (f'=IF(OR({e},AND(H{r}<>"Idea",H{r}<>"Planned")),"",1+COUNTIFS({ib("H")},"Idea",{ib("ICE score")},">"&{sc})'
                                  f'+COUNTIFS({ib("H")},"Planned",{ib("ICE score")},">"&{sc})+{prior})')
        pr = g('Past results for this change type')
        f['Next step'] = (f'=IF({e},"",IF(H{r}="Done","Done: see the Test Log",IF(H{r}="Dropped","Dropped",IF(H{r}="In test","In test: read it on the Test Log",'
                          f'IF(LEFT({pr},6)="Proven","Proven on this site: roll it out, then check in 4 weeks",IF(LEFT({pr},3)="Not","Lost before: skip it or change the angle",'
                          f'IF(N(E{r})<=3,"Find evidence first: confidence is low",IF(N({g("Rank (open ideas)")})<={TOPN},"Plan this test next","Keep in the backlog"))))))))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(B{r},{CH_R},0)),"Change type not on Settings",IF(OR(N(D{r})<1,N(D{r})>10,N(E{r})<1,N(E{r})>10,N(F{r})<1,N(F{r})>10),'
                           f'"Scores must be 1 to 10",IF(TRIM(G{r})="","Add the evidence behind the confidence score","OK"))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: IB_HEAD.index(h) + 1
    K.style_body(ws, IB_FIRST, IB_LAST, len(IB_HEAD), formula_cols=IB_F, number_formats={3: '#,##0', 4: '0', 5: '0', 6: '0', idx('ICE score'): '0.0', idx('Rank (open ideas)'): '0'},
                 wrap_cols=(1, 7, 9, idx('Past results for this change type'), idx('Next step'), idx('Data check')))
    for r in range(IB_FIRST, IB_FIRST + len(IDEAS)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'B{IB_FIRST}:B{IB_LAST}', CH_R)
    for col in 'DEF':
        K.whole_number(ws, f'{col}{IB_FIRST}:{col}{IB_LAST}', 1, 10, 'Score from 1 (low) to 10 (high).')
    K.dropdown(ws, f'H{IB_FIRST}:H{IB_LAST}', IS_R)
    sc = IC['ICE score']
    ws.conditional_formatting.add(f'{sc}{IB_FIRST}:{sc}{IB_LAST}', ColorScaleRule(start_type='num', start_value=1, start_color='FFFFFF', end_type='num', end_value=10, end_color='8BC34A'))
    ns = IC['Next step']
    for start, fill, fc_ in (('Plan', 'B7E4A0', '1F1F1F'), ('Prov', 'D9F2C4', '1F1F1F'), ('Lost', 'F8D7D3', '9B2C1F'), ('Find', 'FFF4CC', '1F1F1F')):
        ws.conditional_formatting.add(f'{ns}{IB_FIRST}:{ns}{IB_LAST}', FormulaRule(formula=[f'LEFT({ns}{IB_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{IC["Data check"]}{IB_LAST}'
    return ws


def journal_sheet(wb):
    ws = wb.create_sheet('Weekly Journal')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Weekly journal', 'One row per week. Type the first Monday in A5; the other weeks follow. Ten minutes every Friday: the biggest win, one lesson, the next action.')
    ws['A2'].font = K.f(10, True, 'B45309')
    head = ['Week starting', 'Biggest win this week', 'Lesson learned', 'Tag', 'Next action', 'Owner', 'Tests started', 'Tests read', 'Wins read', 'Status']
    fcols = (7, 8, 9, 10)
    K.header_row(ws, 4, head, formula_cols=fcols, widths=[12, 34, 44, 18, 40, 9, 9, 9, 9, 22])
    for i in range(WJ_N):
        r = WJ_FIRST + i
        ws[f'A{r}'] = datetime.date(2026, 9, 7) if i == 0 else f'=A{r - 1}+7'
        if i in JOURNAL:
            for col, v in zip('BCDEF', JOURNAL[i]):
                ws[f'{col}{r}'] = v
        ws[f'G{r}'] = f'=IF(A{r}="","",COUNTIFS({tl("H")},">="&A{r},{tl("H")},"<"&(A{r}+7)))'
        ws[f'H{r}'] = f'=IF(A{r}="","",COUNTIFS({tl("Read in week")},A{r},{tl("Status")},"Read"))'
        ws[f'I{r}'] = f'=IF(A{r}="","",COUNTIFS({tl("Read in week")},A{r},{tl("Result")},"Win"))'
        ws[f'J{r}'] = f'=IF(A{r}="","",IF(A{r}>{DATE},"Upcoming",IF(A{r}+7>{DATE},"This week",IF(TRIM(C{r})="","Missing: write the lesson","Done"))))'
    K.style_body(ws, WJ_FIRST, WJ_FIRST + WJ_N - 1, len(head), formula_cols=fcols, number_formats={1: 'dd mmm yyyy', 7: '0', 8: '0', 9: '0'}, wrap_cols=(2, 3, 5, 10))
    for r in range(WJ_FIRST + 1, WJ_FIRST + WJ_N):
        ws[f'A{r}'].fill = K.FORMULA_FILL
    K.dropdown(ws, f'D{WJ_FIRST}:D{WJ_FIRST + WJ_N - 1}', TG_R)
    t = f'J{WJ_FIRST}:J{WJ_FIRST + WJ_N - 1}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(J{WJ_FIRST},7)="Missing"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"This week"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Done"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.conditional_formatting.add(f'I{WJ_FIRST}:I{WJ_FIRST + WJ_N - 1}', CellIsRule(operator='greaterThan', formula=['0'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'B5'
    return ws


def playbook_sheet(wb):
    ws = wb.create_sheet(PBS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Playbook: what we know', 'What works on this site, by change type. Counts come from the Test Log. Reliable means High or Medium confidence.')
    K.header_row(ws, 4, PB_HEAD, formula_cols=tuple(range(2, 13)), widths=[22, 7, 7, 7, 8, 7, 12, 10, 9, 11, 40, 60])
    ct, st, rs, cf, nl = tl('C'), tl('Status'), tl('Result'), tl('Confidence'), tl('Net lift')
    for i in range(12):
        r = PB_FIRST + i
        ws[f'A{r}'] = f'=IF({S}!M{5 + i}="","",{S}!M{5 + i})'
        e = f'A{r}=""'
        ws[f'B{r}'] = f'=IF({e},"",COUNTIF({ct},A{r}))'
        ws[f'C{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{st},"Read"))'
        ws[f'D{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{rs},"Win"))'
        ws[f'E{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{rs},"Loss"))'
        ws[f'F{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{rs},"Flat"))'
        ws[f'G{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{rs},"Win",{cf},"High")+COUNTIFS({ct},A{r},{rs},"Win",{cf},"Medium*"))'
        ws[f'H{r}'] = f'=IF({e},"",COUNTIFS({ct},A{r},{rs},"Loss",{cf},"High")+COUNTIFS({ct},A{r},{rs},"Loss",{cf},"Medium*"))'
        ws[f'I{r}'] = f'=IF(OR({e},N(C{r})=0),"",D{r}/C{r})'
        ws[f'J{r}'] = f'=IF(OR({e},N(D{r})=0),"",AVERAGEIFS({nl},{ct},A{r},{rs},"Win"))'
        ws[f'K{r}'] = (f'=IF({e},"",IF(B{r}=0,"Not tested yet",IF(C{r}=0,"Waiting for results",IF(G{r}>=2,"Proven: roll it out widely",IF(G{r}=1,"Promising: test it again",'
                       f'IF(H{r}>=1,"Not working for us: try another angle","Unclear: retest with a control group"))))))')
        key = f'_xlfn.MAXIFS({tl("Lesson key")},{ct},A{r})'
        ws[f'L{r}'] = f'=IF({e},"",IF({key}=0,"",INDEX({TLS}!$R:$R,{key})))'
    K.style_body(ws, PB_FIRST, PB_FIRST + 11, len(PB_HEAD), formula_cols=tuple(range(2, 13)), number_formats={i: '0' for i in range(2, 9)} | {9: '0%', 10: '0%'}, wrap_cols=(11, 12))
    for r in range(PB_FIRST, PB_FIRST + 12):
        ws.row_dimensions[r].height = 30
    t = f'K{PB_FIRST}:K{PB_FIRST + 11}'
    for start, fill, fc_ in (('Prov', 'B7E4A0', '1F1F1F'), ('Prom', 'D9F2C4', '1F1F1F'), ('Not w', 'F8D7D3', '9B2C1F'), ('Uncl', 'FFF4CC', '1F1F1F')):
        ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(K{PB_FIRST},{len(start)})="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.freeze_panes = 'B5'
    return ws


STAT_ROWS = [('Planned', 'Planned'), ('Scheduled', 'Scheduled*'), ('Running', 'Running*'), ('Waiting for numbers', 'Add*'), ('Read', 'Read')]


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGH', [48, 14, 3, 22, 10, 10, 12, 3]):
        ws.column_dimensions[col].width = w
    st, rs, cf = tl('Status'), tl('Result'), tl('Confidence')
    read = f'COUNTIF({st},"Read")'
    reliable = f'(COUNTIFS({rs},"Win",{cf},"High")+COUNTIFS({rs},"Win",{cf},"Medium*"))'
    top = f'INDEX({ib("A")},MATCH(1,{ib("Rank (open ideas)")},0))'
    kpis = [
        ('Tests logged', f'=COUNTIF({tl("A")},"?*")', '0'),
        ('Running now', f'=COUNTIF({st},"Running*")', '0'),
        ('Waiting for numbers', f'=COUNTIF({st},"Add*")', '0'),
        ('Tests read', f'={read}', '0'),
        ('Wins', f'=COUNTIF({rs},"Win")', '0'),
        ('Losses', f'=COUNTIF({rs},"Loss")', '0'),
        ('Flat', f'=COUNTIF({rs},"Flat")', '0'),
        ('Win rate (wins / tests read)', f'=IFERROR(COUNTIF({rs},"Win")/{read},"")', '0%'),
        ('Reliable wins (High or Medium confidence)', f'={reliable}', '0'),
        ('Reliable win rate', f'=IFERROR({reliable}/{read},"")', '0%'),
        ('Average net lift of reliable wins', f'=IFERROR((SUMIFS({tl("Net lift")},{rs},"Win",{cf},"High")+SUMIFS({tl("Net lift")},{rs},"Win",{cf},"Medium*"))/{reliable},"")', '0.0%'),
        ('Results with something else in the window', f'=COUNTIFS({cf},"Low:*window")', '0'),
        ('Decisions to log', f'=COUNTIF({tl("Decision check")},"Decide*")', '0'),
        ('Lessons to write', f'=COUNTIF({tl("Decision check")},"Write*")', '0'),
        ('Decisions to double check', f'=COUNTIF({tl("Decision check")},"Check*")', '0'),
        ('Open ideas in the backlog', f'=COUNTIF({ib("H")},"Idea")+COUNTIF({ib("H")},"Planned")', '0'),
        ('Top idea to test next', f'=IFERROR({top},"")', '@'),
        ('Journal weeks missing a lesson', f'=COUNTIF({WJS}!$J${WJ_FIRST}:$J${WJ_FIRST + WJ_N - 1},"Missing*")', '0'),
        ('Change types proven on this site', f'=COUNTIF({PBS}!$K${PB_FIRST}:$K${PB_FIRST + 11},"Proven*")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right', wrap_text=True)
    ws.row_dimensions[21].height = 30
    ws['D4'] = 'TESTS BY STATUS'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Status', 'Tests'])
    for i, (lab, pat) in enumerate(STAT_ROWS):
        r = 6 + i
        ws.cell(row=r, column=4, value=lab)
        ws.cell(row=r, column=5, value=f'=COUNTIF({st},"{pat}")')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws['D13'] = 'RESULTS BY CHANGE TYPE'
    ws['D13'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 14, 4, ['Change type', 'Wins', 'Reliable wins', 'Losses'])
    ws.row_dimensions[14].height = 30
    for i in range(len(CHANGES)):
        r = 15 + i
        ws.cell(row=r, column=4, value=f'={PBS}!A{PB_FIRST + i}')
        ws.cell(row=r, column=5, value=f'={PBS}!D{PB_FIRST + i}')
        ws.cell(row=r, column=6, value=f'={PBS}!G{PB_FIRST + i}')
        ws.cell(row=r, column=7, value=f'={PBS}!E{PB_FIRST + i}')
        for cc in range(4, 8):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Wins and reliable wins by change type'
    ch.add_data(Reference(ws, min_col=5, max_col=6, min_row=14, max_row=14 + len(CHANGES)), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=4, min_row=15, max_row=14 + len(CHANGES)))
    ch.height, ch.width = 9, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.legend.position = 'b'
    ch.legend.overlay = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ch.series[1].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch, 'I4')
    ch2 = BarChart()
    ch2.type = 'col'
    ch2.title = 'Tests by status'
    ch2.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + len(STAT_ROWS)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + len(STAT_ROWS)))
    ch2.legend = None
    ch2.height, ch2.width = 7, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'I23')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    test_sheet(wb)
    backlog_sheet(wb)
    journal_sheet(wb)
    playbook_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Lumen Lane, every test, page count, click number, idea, person and journal entry in the demo are fictional and illustrative.', ''),
        ('Testing without hurting search', 'Google\'s A/B testing guidance: do not cloak, use rel="canonical" on variant URLs, use 302 (temporary) redirects '
                                           'rather than 301 when you redirect to a variant, and run the experiment only as long as necessary.',
         'https://developers.google.com/search/docs/crawling-indexing/website-testing'),
        ('How long to wait', 'Google\'s SEO Starter Guide says some changes take effect in hours and others take several months, and that you likely want '
                             'to wait a few weeks before you judge whether your work helped.', 'https://developers.google.com/search/docs/fundamentals/seo-starter-guide'),
        ('Core updates', 'Google lists ranking updates on the Search Status Dashboard and advises waiting until an update is complete plus at least a week '
                         'of post rollout data before judging changes. Mark them in the test window column.', 'https://developers.google.com/search/docs/ranking/stay-informed'),
        ('Assumptions', 'The 28 day window, the High confidence window, 20 pages per group, 1,000 clicks, the 5% smallest lift, the confidence rules, '
                        'the ICE method and the top 3 rule are assumptions of this kit. The confidence label is a plain rule, not a statistical test.', ''),
    ])
    K.start_here(
        wb, 'Weekly Learnings Kit',
        [
            'This workbook is an SEO experiment tracker: log every change as a test with a hypothesis and a control group, read the net lift, get a '
            'confidence label and a suggested decision, keep a weekly journal of lessons and build a playbook of what works on your site.',
            f'A worked demo for a fictional lighting store ({len(TESTS)} tests, {len(IDEAS)} ideas, 13 weeks of journal) shows every lift, label, decision '
            'and count working. Replace it with your own tests.',
        ],
        [
            ('Test Log', 'One row per test, 500 rows ready. End date, status, changed and control change, net lift, confidence, result, suggested decision and checks.'),
            ('Idea Backlog', 'Test ideas scored with ICE, checked against past results, ranked, with a next step. 200 rows ready.'),
            ('Weekly Journal', 'One row per week: biggest win, lesson, tag, next action, plus tests started, read and won.'),
            ('Playbook', 'What works on this site by change type: wins, reliable wins, losses, win rate, average lift, a verdict and the latest lesson.'),
            ('Dashboard', '19 key numbers, tests by status, results by change type and two charts.'),
            ('Settings', 'Your rules (windows, pages, clicks, smallest lift, ICE method) and every dropdown list.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to write hypotheses, pick control groups, read results and write the weekly summary, including a 5 prompt chained workflow.'),
            ('Checklist', 'The weekly testing routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on the Test Log, Idea Backlog and Weekly Journal.',
            'On Settings, set Today, your brand and domain, and check the window, pages, clicks and smallest lift rules.',
            'Fill the Idea Backlog and score each idea with ICE. Plan the top ideas the sheet marks.',
            'For each test, write the hypothesis, pick the changed pages and a control group of similar pages, and log the start date.',
            'When the Status says Read, add the before and after numbers for both groups from Search Console. Mark anything else that happened in the window.',
            'Read the confidence and suggested decision, log your decision and one lesson.',
            'Every Friday, fill the Weekly Journal row. Every month, read the Playbook and the Dashboard.',
        ],
        url,
    )
    order = ['Start Here', 'Test Log', 'Idea Backlog', 'Weekly Journal', 'Playbook', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Test Log', 'header_row': 4, 'rows': 12,
           'cols': [2, 3, len(TL_IN) + 2, len(TL_IN) + 5, len(TL_IN) + 6, len(TL_IN) + 7, len(TL_IN) + 8],
           'formula_idx': [2, 3, 4, 5, 6]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for row in table(wb, 'Test Log', TL_HEAD, TL_FIRST, len(TESTS), TC):
        print(row['Test ID'], '|', row['End date'], row['Status'], '|', row['Changed pages change'], row['Control change'], row['Net lift'], '|',
              row['Confidence'], row['Result'], '|', row['Suggested decision'], '|', row['Decision check'], row['Read in week'], '|', row['Data check'])
    for row in table(wb, 'Idea Backlog', IB_HEAD, IB_FIRST, len(IDEAS), IC):
        print(row['Idea'], '|', row['ICE score'], row['Past results for this change type'], row['Rank (open ideas)'], '|', row['Next step'], '|', row['Data check'])
    j = wb['Weekly Journal']
    print([[j.cell(row=r, column=c).value for c in (1, 7, 8, 9, 10)] for r in range(WJ_FIRST, WJ_FIRST + 15)])
    p = wb[PBS]
    for r in range(PB_FIRST, PB_FIRST + 10):
        print([p.cell(row=r, column=c).value for c in range(1, 13)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 24)})


def close(a, b):
    return abs(a - b) < 1e-6


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = {r['Test ID']: r for r in table(wb, 'Test Log', TL_HEAD, TL_FIRST, len(TESTS), TC)}
    for t, r in rows.items():
        assert r['Data check'] == 'OK', (t, r['Data check'])
    t1 = rows['T01']
    assert close(t1['Changed pages change'], 0.15) and close(t1['Control change'], 0.02) and round(t1['Net lift'], 4) == 0.1275, t1
    assert (t1['Confidence'], t1['Result'], t1['Suggested decision'], t1['Decision check']) == ('High', 'Win', 'Roll out to similar pages', 'OK'), t1
    assert t1['End date'] == datetime.datetime(2026, 10, 5) and t1['Read in week'] == datetime.datetime(2026, 10, 5), t1
    t2 = rows['T02']
    assert round(t2['Net lift'], 4) == 0.0194 and t2['Confidence'] == 'Low: change smaller than noise' and t2['Result'] == 'Flat', t2
    assert t2['Suggested decision'] == 'Flat: keep the cheaper version, log the lesson' and t2['Decision check'] == 'Decide and log it', t2
    t3 = rows['T03']
    assert close(t3['Net lift'], 0.25) and t3['Confidence'] == 'Low: no control group' and t3['Suggested decision'] == 'Retest with a control group', t3
    assert t3['Decision check'] == 'Check: rolling out a low confidence result', t3
    t4 = rows['T04']
    assert round(t4['Net lift'], 4) == -0.0891 and (t4['Confidence'], t4['Result'], t4['Suggested decision']) == ('High', 'Loss', 'Revert the change'), t4
    t5 = rows['T05']
    assert round(t5['Net lift'], 4) == 0.1429 and t5['Confidence'] == 'Low: core update in the window' and t5['Suggested decision'] == 'Retest: the result is not reliable yet', t5
    assert t5['End date'] == datetime.datetime(2026, 11, 23), t5
    assert rows['T06']['Status'] == 'Running: 6 days left' and rows['T06']['End date'] == datetime.datetime(2026, 12, 16), rows['T06']
    assert rows['T07']['Status'] == 'Add the after numbers' and rows['T08']['Status'] == 'Planned', (rows['T07'], rows['T08'])
    t9 = rows['T09']
    assert round(t9['Net lift'], 4) == 0.1429 and t9['Confidence'] == 'Medium: short window' and t9['Suggested decision'] == 'Roll out, keep watching', t9
    t10 = rows['T10']
    assert close(t10['Net lift'], 0.10) and t10['Confidence'] == 'High' and t10['Decision check'] == 'Write the lesson', t10
    assert rows['T11']['Confidence'] == 'Low: too few pages' and close(rows['T11']['Net lift'], 0.10), rows['T11']
    t12 = rows['T12']
    assert close(t12['Changed pages change'], 0.2) and close(t12['Control change'], 0.02) and round(t12['Net lift'], 4) == 0.1765 and t12['Confidence'] == 'High', t12
    ideas = {r['Idea']: r for r in table(wb, 'Idea Backlog', IB_HEAD, IB_FIRST, len(IDEAS), IC)}
    for k, r in ideas.items():
        assert r['Data check'] == 'OK', (k, r['Data check'])
    i1 = ideas['Benefit and year in every category title']
    assert (i1['ICE score'], i1['Rank (open ideas)'], i1['Next step']) == (8.7, 1, 'Proven on this site: roll it out, then check in 4 weeks'), i1
    i2 = ideas['40 word answer on the top 50 guides']
    assert (i2['ICE score'], i2['Rank (open ideas)'], i2['Next step']) == (6.7, 2, 'Plan this test next'), i2
    i5 = ideas['Link related products from every guide']
    assert (i5['ICE score'], i5['Rank (open ideas)'], i5['Next step']) == (6.7, 3, 'Plan this test next'), i5
    assert ideas['Refresh all 2024 guides']['Rank (open ideas)'] == 4 and ideas['Refresh all 2024 guides']['Next step'] == 'Keep in the backlog'
    assert ideas['Rewrite meta descriptions with AI again']['Next step'] == 'Lost before: skip it or change the angle'
    assert ideas['Product schema on accessories']['Next step'] == 'Find evidence first: confidence is low' and ideas['Product schema on accessories']['ICE score'] == 4.3
    j = wb['Weekly Journal']
    status = {j[f'A{r}'].value.date(): j[f'J{r}'].value for r in range(WJ_FIRST, WJ_FIRST + 16)}
    assert status[datetime.date(2026, 11, 16)] == 'Missing: write the lesson' and status[datetime.date(2026, 11, 23)] == 'Missing: write the lesson', status
    assert status[datetime.date(2026, 12, 7)] == 'This week' and status[datetime.date(2026, 12, 14)] == 'Upcoming', status
    wk = {j[f'A{r}'].value.date(): (j[f'G{r}'].value, j[f'H{r}'].value, j[f'I{r}'].value) for r in range(WJ_FIRST, WJ_FIRST + 16)}
    assert wk[datetime.date(2026, 10, 19)] == (0, 3, 2) and wk[datetime.date(2026, 9, 14)] == (2, 0, 0), wk
    p = wb[PBS]
    pb = {p[f'A{r}'].value: [p.cell(row=r, column=c).value for c in range(1, 13)] for r in range(PB_FIRST, PB_FIRST + 10)}
    assert pb['Title tag'][6] == 2 and pb['Title tag'][10] == 'Proven: roll it out widely' and round(pb['Title tag'][9], 4) == 0.1137, pb['Title tag']
    assert pb['Title tag'][11] == 'Benefit first titles beat plain product names on category pages.', pb['Title tag']
    assert pb['Internal links'][10] == 'Promising: test it again' and pb['FAQ or answer block'][10] == 'Promising: test it again'
    assert pb['Meta description'][10] == 'Not working for us: try another angle' and pb['Schema markup'][10] == 'Unclear: retest with a control group'
    assert pb['Page speed'][10] == 'Waiting for results' and pb['Other'][10] == 'Not tested yet', (pb['Page speed'], pb['Other'])
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 24)}
    assert kk['Tests logged'] == 12 and kk['Tests read'] == 9 and kk['Wins'] == 7 and kk['Losses'] == 1 and kk['Flat'] == 1, kk
    assert kk['Reliable wins (High or Medium confidence)'] == 4 and round(kk['Reliable win rate'], 4) == 0.4444 and round(kk['Win rate (wins / tests read)'], 4) == 0.7778, kk
    assert round(kk['Average net lift of reliable wins'], 4) == 0.1367, kk
    assert kk['Top idea to test next'] == 'Benefit and year in every category title' and kk['Journal weeks missing a lesson'] == 2, kk
    assert kk['Decisions to log'] == 1 and kk['Lessons to write'] == 1 and kk['Decisions to double check'] == 1 and kk['Change types proven on this site'] == 1, kk
    assert kk['Running now'] == 1 and kk['Waiting for numbers'] == 1 and kk['Open ideas in the backlog'] == 8, kk
    return rows
