"""Citation Opportunities Kit workbook (asset 21).

Citation Log: one row per source an AI answer cites (1,000 rows): date, prompt, engine, the cited URL, its position and
the brands that page names. The sheet finds the domain, the source type, whether it is your site or a competitor's,
whether the page names you, how many rivals it names, and checks the row.
Source Targets: one row per cited domain (500 rows). Rolls up citations, share, prompts, engines, pages, how often the
pages name you or only your rivals, the top rival, then gives an opportunity type, a suggested approach, hours, an
opportunity score and a priority.
Prompts: the prompts you test, with citations, domains, your site, rivals and a status per prompt.
Outreach Plan: who to contact, how, follow up and retest dates, a weekly hours check and a next step.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

CL_FIRST, CL_LAST = 5, 1004     # Citation Log (1,000 rows)
ST_FIRST_ROW, ST_LAST_ROW = 5, 504   # Source Targets (500 rows)
PR_FIRST, PR_LAST = 5, 104      # Prompts (100 rows)
OP_FIRST, OP_LAST = 5, 154      # Outreach Plan (150 rows)
S = 'Settings'
CLS, STS, PRS, OPS = "'Citation Log'", "'Source Targets'", 'Prompts', "'Outreach Plan'"

RULES = [
    ('Your brand name', 'LedgerLeaf', '@'),
    ('Other way people write it (optional)', 'Ledger Leaf', '@'),
    ('Your website domain (no https, no www)', 'ledgerleaf.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 11, 30), 'dd mmm yyyy'),
    ('Citations needed before you act on a source', 2, '0'),
    ('Prompts a source must be cited for to earn full marks', 4, '0'),
    ('AI engines you track', 4, '0'),
    ('Names you: share of checked pages that name you', 0.5, '0%'),
    ('P1: work on it now when the score is at least', 60, '0'),
    ('P2: this month when at least', 40, '0'),
    ('P3: this quarter when at least (below = P4: later)', 25, '0'),
    ('Follow up after (days)', 7, '0'),
    ('Retest the prompts this many days after a win', 30, '0'),
    ('Outreach hours available per week', 8, '0'),
]
(BRAND, ALIAS, SITE, DATE, MINCIT, FULLPR, ENGN, NAMED, P1, P2, P3, FOLLOW, RETEST, HOURS) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
COMPS = [('BillBloom', 'billbloom.example'), ('InvoNest', 'invonest.example'), ('TaxTidy', 'taxtidy.example'), ('PaySlate', 'payslate.example'), ('QuickLedge', 'quickledge.example')]
COMP = [f'{S}!$E${6 + k}' for k in range(5)]
CDOM = f'{S}!$F$6:$F$10'
WEIGHTS = [('Citation frequency (vs your most cited source)', 30), ('Prompt reach', 20), ('Engine reach', 15),
           ('Rivals named, not you', 20), ('Ease of getting in', 15)]
W_FREQ, W_PR, W_ENG, W_RIV, W_EASE = (f'{S}!$E${r}' for r in range(14, 19))
TYPES = [
    ('Review site', 'Invite real customers to leave honest reviews and keep your profile complete and current.', 4, 3),
    ('Directory or marketplace', 'Claim or create your listing with current facts, categories and pricing.', 2, 3),
    ('List or comparison article', 'Send the editor a short update request with proof: features, current pricing, screenshots and a trial login.', 3, 2),
    ('How to guide or blog', 'Offer original data, an expert quote or a correction the writer can use.', 4, 2),
    ('News or media', 'Pitch a story built on your own data or a clear expert view.', 6, 1),
    ('Forum or community', 'Answer real questions as yourself, say where you work and follow each community\'s rules on self promotion.', 3, 2),
    ('Video platform', 'Publish a short, useful video that answers the prompt on your own channel.', 8, 2),
    ('Professional network', 'Have real experts at your company post useful explainers under their own names.', 2, 3),
    ('Reference or wiki', 'Do not edit articles about yourself. Earn independent coverage first and suggest changes on the talk page with a disclosure.', 2, 1),
    ('Official or government', 'Make sure your pages match the official facts and link to the official page.', 1, 3),
    ('Your own site', 'Keep the cited page the clearest, most current answer on the topic.', 2, 3),
    ('Competitor site', 'Publish your own honest comparison page with a summary table and a clear verdict.', 6, 1),
]
TY_FIRST = 24
TY_RNG = f'{S}!$D${TY_FIRST}:$G${TY_FIRST + len(TYPES) - 1}'
OPPS = [
    ('Not cited yet', 'No AI answer in your log cites this domain yet. Keep it on the list and check again next month.'),
    ('Your page: keep it the best answer', 'Engines already cite your own page. Keep it accurate, current and easy to crawl.'),
    ('Competitor page: publish your own comparison', 'Engines cite a rival\'s own page. Publish an honest comparison of your own with proof.'),
    ('Official source: match its facts', 'Official pages name no brands. Make sure your facts match them and link to them.'),
    ('Reference: earn coverage, no self editing', 'Never edit about yourself. Earn independent coverage, then suggest changes on the talk page with a disclosure.'),
    ('Too few citations: watch it', 'Cited only once or twice. Watch it before you spend outreach time on it.'),
    ('Not checked: open the page and log brands', 'Open the cited pages and paste the brands they name on the Citation Log.'),
    ('Names you: keep it accurate', 'The cited pages already name you. Check your facts and pricing there every quarter.'),
    ('Rivals named, not you: get included', 'The cited pages name your rivals but not you. This is the core opportunity: use the suggested approach.'),
    ('No brands named: offer expert help', 'The pages name no brands. Offer data, a quote or a correction that makes the page better.'),
]
OPP_FIRST = 40
OPP_RNG = f'{S}!$D${OPP_FIRST}:$E${OPP_FIRST + len(OPPS) - 1}'
ENGINES = ['ChatGPT', 'Perplexity', 'Google AI Mode', 'Gemini', 'Google AI Overview', 'Microsoft Copilot', 'Claude']
APPROACHES = ['Listing or profile update', 'Update request to the editor', 'Correction request', 'Data or expert quote pitch', 'Review invitations',
              'Community answer', 'Own video', 'Own comparison page', 'Expert post']
OSTAT = ['To do', 'Sent', 'Followed up', 'Won', 'Declined', 'No reply']
OWNERS = ['Meera (PR)', 'Karan (founder)', 'Support team', 'Content writer', 'SEO']
WEEKS = [f'Week {i}' for i in range(1, 9)]

# Demo: LedgerLeaf, a fictional GST invoicing app for freelancers in India (ledgerleaf.example). All data is illustrative.
PROMPTS = [
    ('C01', 'What is the best invoicing app for freelancers in India?', 'Invoicing apps', 3, 'Yes'),
    ('C02', 'How do I make a GST invoice as a freelancer?', 'GST invoices', 2, 'Yes'),
    ('C03', 'Is there free GST billing software for a small business?', 'Pricing', 3, 'Yes'),
    ('C04', 'What are the best alternatives to BillBloom?', 'Alternatives', 3, 'Yes'),
    ('C05', 'Do freelancers need to register for GST in India?', 'GST rules', 1, 'Yes'),
    ('C06', 'Which invoicing app has UPI payment links?', 'Features', 3, 'Yes'),
    ('C07', 'How do I invoice a client abroad from India?', 'Export invoices', 2, 'Yes'),
    ('C08', 'Compare invoicing apps for a small agency', 'Comparison', 3, 'Yes'),
    ('C09', 'Is LedgerLeaf good for freelancers?', 'Brand', 2, 'Yes'),
    ('C10', 'Best accounting app for consultants in India', 'Accounting apps', 2, 'Yes'),
    ('C11', 'Cheapest invoicing app in India', 'Pricing', 2, 'No'),
]
# domain, name, type, route, your listing, notes
TARGETS = [
    ('bestappsindia.example', 'Best Apps India: best invoicing apps for freelancers', 'List or comparison article', 'Editor email on the about page', None, 'Worked example in the guide'),
    ('saasreviewhub.example', 'SaaS Review Hub', 'Review site', 'Vendor dashboard', 'https://saasreviewhub.example/product/ledgerleaf/', ''),
    ('reddit.com', 'Reddit', 'Forum or community', 'r/IndiaTax and r/freelance_india', None, 'Answer as Karan, say he is the founder'),
    ('taxguide.example', 'Tax Guide blog', 'How to guide or blog', 'Contact form', None, ''),
    ('youtube.com', 'YouTube', 'Video platform', 'Our channel', None, ''),
    ('gst.gov.in', 'GST portal', 'Official or government', 'None needed', None, 'Match our help pages to it'),
    ('billbloom.example', 'BillBloom (competitor)', 'Competitor site', 'Not applicable', None, ''),
    ('ledgerleaf.example', 'LedgerLeaf (our site)', 'Your own site', 'Not applicable', None, ''),
    ('smallbizlist.example', 'Small Biz List directory', 'Directory or marketplace', 'Add listing form', None, ''),
    ('linkedin.com', 'LinkedIn', 'Professional network', 'Company and founder profiles', None, ''),
    ('en.wikipedia.org', 'Wikipedia', 'Reference or wiki', 'Talk page only, with disclosure', None, 'Never edit directly'),
    ('startupdaily.example', 'Startup Daily', 'News or media', 'News desk email', None, ''),
    ('freelancerindia.example', 'Freelancer India blog', 'How to guide or blog', 'Contact form', None, ''),
    ('quora.com', 'Quora', 'Forum or community', 'Founder profile', None, 'Not cited yet'),
]
ELET = {'C': 'ChatGPT', 'P': 'Perplexity', 'A': 'Google AI Mode', 'G': 'Gemini'}
EDATE = {'C': '2026-11-02', 'P': '2026-11-03', 'A': '2026-11-04', 'G': '2026-11-05'}
# prompt id, [(url, engines, brands named on the page or None if not checked)]
CITES = [
    ('C01', [('https://bestappsindia.example/best-invoicing-apps-freelancers/', 'CPAG', 'BillBloom, InvoNest, TaxTidy'),
             ('https://www.reddit.com/r/IndiaTax/comments/a1/which_invoicing_app/', 'CP', 'BillBloom, LedgerLeaf, PaySlate'),
             ('https://saasreviewhub.example/category/invoicing/', 'PG', 'BillBloom, InvoNest, LedgerLeaf, TaxTidy'),
             ('https://startupdaily.example/2026/10/invoicing-startups-india/', 'A', 'BillBloom, QuickLedge')]),
    ('C02', [('https://www.youtube.com/watch?v=gstinvoice01', 'APG', None),
             ('https://www.reddit.com/r/freelance_india/comments/b2/gst_invoice_format/', 'CPG', 'InvoNest'),
             ('https://taxguide.example/gst-invoice-format/', 'CPAG', 'none'),
             ('https://www.linkedin.com/pulse/gst-invoicing-tips/', 'A', 'TaxTidy')]),
    ('C03', [('https://bestappsindia.example/best-invoicing-apps-freelancers/', 'CP', 'BillBloom, InvoNest, TaxTidy'),
             ('https://smallbizlist.example/software/billing/', 'PG', 'BillBloom, InvoNest, PaySlate, TaxTidy'),
             ('https://ledgerleaf.example/pricing/', 'A', None),
             ('https://startupdaily.example/2026/10/invoicing-startups-india/', 'A', 'BillBloom, QuickLedge')]),
    ('C04', [('https://saasreviewhub.example/category/invoicing/', 'CPAG', 'BillBloom, InvoNest, LedgerLeaf, TaxTidy'),
             ('https://www.reddit.com/r/IndiaTax/comments/c3/billbloom_alternatives/', 'PA', 'InvoNest, QuickLedge'),
             ('https://billbloom.example/compare/billbloom-vs-invonest/', 'CG', 'BillBloom, InvoNest')]),
    ('C05', [('https://www.gst.gov.in/help/registration', 'CPAG', 'none'),
             ('https://en.wikipedia.org/wiki/Goods_and_Services_Tax_(India)', 'CP', 'none'),
             ('https://www.linkedin.com/pulse/gst-invoicing-tips/', 'A', 'TaxTidy')]),
    ('C06', [('https://bestappsindia.example/best-invoicing-apps-freelancers/', 'CPA', 'BillBloom, InvoNest, TaxTidy'),
             ('https://ledgerleaf.example/features/upi-payment-links/', 'PG', None),
             ('https://smallbizlist.example/software/billing/', 'G', 'BillBloom, InvoNest, PaySlate, TaxTidy')]),
    ('C07', [('https://www.youtube.com/watch?v=exportinvoice02', 'AG', None),
             ('https://taxguide.example/export-invoice-without-gst/', 'CP', 'none'),
             ('https://freelancerindia.example/invoice-clients-abroad/', 'G', 'PaySlate')]),
    ('C08', [('https://bestappsindia.example/best-invoicing-apps-freelancers/', 'PA', 'BillBloom, InvoNest, TaxTidy'),
             ('https://billbloom.example/compare/billbloom-vs-invonest/', 'PC', 'BillBloom, InvoNest'),
             ('https://saasreviewhub.example/category/invoicing/', 'C', 'BillBloom, InvoNest, LedgerLeaf, TaxTidy')]),
    ('C09', [('https://ledgerleaf.example/about/', 'CPAG', None),
             ('https://saasreviewhub.example/product/ledgerleaf/', 'CP', 'LedgerLeaf')]),
]
# domain, approach, contact, owner, week, status, sent on, won on, retest cited with you?
OUTREACH = [
    ('bestappsindia.example', 'Update request to the editor', 'Editor email on the about page', 'Meera (PR)', 'Week 1', 'Sent', '2026-11-20', None, None),
    ('smallbizlist.example', 'Listing or profile update', 'Add listing form', 'Meera (PR)', 'Week 1', 'Won', '2026-11-10', '2026-11-12', None),
    ('reddit.com', 'Community answer', 'r/IndiaTax, founder account with disclosure', 'Karan (founder)', 'Week 2', 'To do', None, None, None),
    ('taxguide.example', 'Data or expert quote pitch', 'Contact form', 'Meera (PR)', 'Week 2', 'To do', None, None, None),
    ('linkedin.com', 'Expert post', 'Founder profile', 'Karan (founder)', 'Week 3', 'To do', None, None, None),
    ('youtube.com', 'Own video', 'Our channel', 'Content writer', 'Week 3', 'To do', None, None, None),
    ('startupdaily.example', 'Data or expert quote pitch', 'News desk email', 'Meera (PR)', None, 'Declined', '2026-10-20', None, None),
    ('saasreviewhub.example', 'Review invitations', 'Review invite link in the app', 'Support team', None, 'Won', '2026-10-01', '2026-10-15', 'Yes'),
]

CL_IN = ['Date', 'Prompt ID', 'Engine', 'Cited URL', 'Position in the citations', 'Brands the cited page names (commas; none if it names none)', 'Notes']
CL_FH = ['Prompt', 'Domain', 'Source type', 'Your site?', 'Competitor site?', 'Names you?', 'Rivals named'] + \
        [f'Rival {k + 1} named' for k in range(5)] + ['First for domain and prompt (helper)', 'First for this URL (helper)', 'Data check']
CL_HEAD = CL_IN + CL_FH
GC = {h: L(i + 1) for i, h in enumerate(CL_HEAD)}
CL_F = tuple(range(len(CL_IN) + 1, len(CL_HEAD) + 1))
RF = [GC[f'Rival {k + 1} named'] for k in range(5)]

ST_IN = ['Domain', 'Name or page', 'Source type', 'How to reach them', 'Your listing or profile URL', 'Notes']
ST_FH = ['Citations', 'Share of all citations', 'Prompts cited for', 'Engines citing it', 'Pages cited', 'Checked citations', 'Names you rate',
         'Citations naming rivals, not you', 'Top rival named', 'Last cited', 'Opportunity type', 'Suggested approach', 'Hours (assumption)',
         'Opportunity score (0 to 100)', 'Priority', 'Rank (helper)']
ST_HID = [f'Rival {k + 1} citations' for k in range(5)]
ST_HEAD = ST_IN + ST_FH + ST_HID
TC = {h: L(i + 1) for i, h in enumerate(ST_HEAD)}
ST_F = tuple(range(len(ST_IN) + 1, len(ST_HEAD) + 1))


def cl(h):
    c = GC.get(h, h)
    return f'{CLS}!${c}${CL_FIRST}:${c}${CL_LAST}'


def st(h):
    c = TC.get(h, h)
    return f'{STS}!${c}${ST_FIRST_ROW}:${c}${ST_LAST_ROW}'


def pr(c):
    return f'{PRS}!${c}${PR_FIRST}:${c}${PR_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def named(text):
    return f'OR(ISNUMBER(SEARCH({BRAND},{text})),AND({ALIAS}<>"",ISNUMBER(SEARCH({ALIAS},{text}))))'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your brand, competitors, rules, weights and lists. Change a blue value and every score, type and priority updates.')
    for c, w in zip('ABCDEFGHIJKLMNO', [50, 18, 3, 28, 22, 58, 9, 3, 18, 28, 13, 18, 10, 12, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR BRAND AND RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A21'] = ('Opportunity score = frequency weight x (citations / citations of your most cited source) + prompt weight x (prompts / full marks, '
                 'up to 1) + engine weight x (engines / engines you track, up to 1) + rival weight x (1 when the checked pages name rivals but '
                 'rarely you, 0.5 when nothing is checked yet, 0 otherwise) + ease weight x ease / 3. The ease and hours per source type, the '
                 'thresholds and the weights are assumptions of this kit for you to tune.')
    ws['A21'].font = K.f(9, False, '777777', True)
    ws['A21'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A21:B33')

    def table(col, row, title, heads, vals, fmts=None, blue=(1,)):
        ws.cell(row=row - 1, column=col, value=title).font = K.f(10, True, K.DEEP)
        for j, h in enumerate(heads):
            ws.cell(row=row, column=col + j, value=h).font = K.f(9, True, '555555')
        for i, v in enumerate(vals):
            for j in range(len(heads)):
                c = ws.cell(row=row + 1 + i, column=col + j, value=v[j])
                c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, j in blue, '0000FF' if j in blue else K.INK)
                c.alignment = Alignment(wrap_text=True, vertical='top')
                if fmts and fmts[j]:
                    c.number_format = fmts[j]
    table(4, 5, 'COMPETITORS (as AI answers and cited pages write them)', ['#', 'Competitor', 'Their domain'],
          [(f'Rival {k + 1}', n, dm) for k, (n, dm) in enumerate(COMPS)], blue=(1, 2))
    table(4, 13, 'OPPORTUNITY WEIGHTS (add up to 100)', ['Factor', 'Weight'], WEIGHTS)
    ws['D19'] = 'Total'
    ws['E19'] = '=SUM(E14:E18)'
    ws['E19'].fill, ws['E19'].font = K.FORMULA_FILL, K.f(10, True)
    table(4, TY_FIRST - 1, 'SOURCE TYPES: APPROACH, HOURS AND EASE (assumptions)', ['Source type', 'Suggested approach', 'Hours', 'Ease (1 to 3)'],
          TYPES, ['@', '@', '0', '0'], blue=(2, 3))
    for i in range(len(TYPES)):
        ws.merge_cells(start_row=TY_FIRST + i, start_column=5, end_row=TY_FIRST + i, end_column=6)
        ws.cell(row=TY_FIRST + i, column=7, value=TYPES[i][2])
        ws.cell(row=TY_FIRST + i, column=8, value=None)
    # merged E:F holds the approach, so hours sit in G and ease in H
    for i, t in enumerate(TYPES):
        r = TY_FIRST + i
        for col, v, fmt in ((7, t[2], '0'), (8, t[3], '0')):
            c = ws.cell(row=r, column=col, value=v)
            c.fill, c.border, c.font, c.number_format = K.INPUT_FILL, K.BORDER, K.f(10, True, '0000FF'), fmt
    ws.cell(row=TY_FIRST - 1, column=7, value='Hours').font = K.f(9, True, '555555')
    ws.cell(row=TY_FIRST - 1, column=8, value='Ease (1 to 3)').font = K.f(9, True, '555555')
    ws.cell(row=TY_FIRST - 1, column=6, value=None)
    table(4, OPP_FIRST - 1, 'OPPORTUNITY TYPES AND WHAT TO DO', ['Opportunity type', 'What to do'], OPPS, blue=())
    for i in range(len(OPPS)):
        ws.merge_cells(start_row=OPP_FIRST + i, start_column=5, end_row=OPP_FIRST + i, end_column=8)
    for r in list(range(TY_FIRST, TY_FIRST + len(TYPES))) + list(range(OPP_FIRST, OPP_FIRST + len(OPPS))):
        ws.row_dimensions[r].height = 30
    lists = [('J', 'Engine', ENGINES, 10), ('K', 'Outreach approach', APPROACHES, 9), ('L', 'Outreach status', OSTAT, 6),
             ('M', 'Owner', OWNERS, 8), ('N', 'Week', WEEKS, 8)]
    ws['J4'] = 'LISTS (used by the dropdowns)'
    ws['J4'].font = K.f(10, True, K.DEEP)
    for col, head, vals, n in lists:
        ws[f'{col}5'] = head
        ws[f'{col}5'].font = K.f(9, True, '555555')
        for i in range(n):
            c = ws[f'{col}{6 + i}']
            c.value = vals[i] if i < len(vals) else None
            c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws.column_dimensions['G'].width = 9
    ws.column_dimensions['H'].width = 11
    ws.column_dimensions['I'].width = 3
    return ws


TYPE_HOURS = f'{S}!$G${TY_FIRST}:$G${TY_FIRST + len(TYPES) - 1}'
TYPE_EASE = f'{S}!$H${TY_FIRST}:$H${TY_FIRST + len(TYPES) - 1}'
TYPE_NAME = f'{S}!$D${TY_FIRST}:$D${TY_FIRST + len(TYPES) - 1}'
TYPE_APP = f'{S}!$E${TY_FIRST}:$E${TY_FIRST + len(TYPES) - 1}'


def log_rows():
    rows = []
    for pid, items in CITES:
        for url, engs, brands in items:
            for ch in engs:
                rows.append((EDATE[ch], pid, ELET[ch], url, brands))
    rows.sort(key=lambda x: (x[0], x[1]))
    out, pos = [], {}
    for dt, pid, eng, url, brands in rows:
        k = (pid, eng)
        pos[k] = pos.get(k, 0) + 1
        out.append((dt, pid, eng, url, pos[k], brands))
    return out


def log_sheet(wb):
    ws = wb.create_sheet('Citation Log')
    ws.sheet_view.showGridLines = False
    rows = log_rows()
    K.title_block(ws, 'Citation log', f'One row per source an AI answer cites. Rows 5 to {4 + len(rows)} are DEMO citations for LedgerLeaf, a fictional invoicing app (illustrative). 1,000 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Run each prompt in a fresh chat and log every cited link. Then open each cited page once and paste the brands it names, '
                'or type none. Leave it blank until you have checked. The grey columns find the domain, the type, you and your rivals.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [11, 9, 15, 52, 9, 38, 18, 40, 22, 22, 9, 10, 11, 9] + [7] * 5 + [7, 7, 32]
    K.header_row(ws, 4, CL_HEAD, formula_cols=CL_F, widths=widths)
    c = GC
    for r in range(CL_FIRST, CL_LAST + 1):
        i = r - CL_FIRST
        if i < len(rows):
            dt, pid, eng, url, p, brands = rows[i]
            for col, v in enumerate([d(dt), pid, eng, url, p, brands], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'B{r}=""'
        g = lambda h: f'{c[h]}{r}'
        x = f'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(LOWER(TRIM(D{r})),"https://",""),"http://",""),"www.","")'
        f = {}
        f['Prompt'] = f'=IF({e},"",IFERROR(INDEX({pr("B")},MATCH(B{r},{pr("A")},0)),"Prompt ID not on the Prompts tab"))'
        f['Domain'] = f'=IF(OR({e},D{r}=""),"",LEFT({x},FIND("/",{x}&"/")-1))'
        dm = g('Domain')
        f['Your site?'] = f'=IF({dm}="","",IF({dm}={SITE},"Yes","No"))'
        f['Competitor site?'] = f'=IF({dm}="","",IF(COUNTIF({CDOM},{dm})>0,"Yes","No"))'
        f['Source type'] = (f'=IF({dm}="","",IF({g("Your site?")}="Yes","Your own site",IFERROR(INDEX({st("C")},MATCH({dm},{st("A")},0))&"",'
                            f'"New domain: add it to Source Targets")))')
        f['Names you?'] = f'=IF({e},"",IF({g("Your site?")}="Yes","Your site",IF(TRIM(F{r})="","Not checked",IF({named(f"F{r}")},"Yes","No"))))'
        for k in range(5):
            f[f'Rival {k + 1} named'] = f'=IF(OR({e},TRIM(F{r})="",{COMP[k]}=""),0,IF(ISNUMBER(SEARCH({COMP[k]},F{r})),1,0))'
        f['Rivals named'] = f'=IF({e},"",SUM({RF[0]}{r}:{RF[-1]}{r}))'
        f['First for domain and prompt (helper)'] = f'=IF({dm}="",0,IF(COUNTIFS($B${CL_FIRST}:B{r},B{r},${c["Domain"]}${CL_FIRST}:{dm},{dm})=1,1,0))'
        f['First for this URL (helper)'] = f'=IF(D{r}="",0,IF(COUNTIF($D${CL_FIRST}:D{r},D{r})=1,1,0))'
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(B{r},{pr("A")},0)),"Prompt ID not on the Prompts tab",IF(C{r}="","Choose the engine",'
                           f'IF(D{r}="","Paste the cited URL",IF(ISERROR(FIND(".",{dm})),"Check the URL",IF(LEFT({g("Source type")},10)="New domain","New domain: add it to Source Targets",'
                           f'IF(AND(A{r}<>"",A{r}>{DATE}),"Date is after Today on Settings","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: CL_HEAD.index(h) + 1
    K.style_body(ws, CL_FIRST, CL_LAST, len(CL_HEAD), formula_cols=CL_F, number_formats={1: 'dd mmm yyyy', 5: '0', idx('Rivals named'): '0'},
                 wrap_cols=(4, 6, 7, idx('Prompt'), idx('Data check')))
    K.dropdown(ws, f'B{CL_FIRST}:B{CL_LAST}', pr('A'), 'Prompt IDs from the Prompts tab.')
    K.dropdown(ws, f'C{CL_FIRST}:C{CL_LAST}', f'{S}!$J$6:$J$15')
    K.whole_number(ws, f'E{CL_FIRST}:E{CL_LAST}', 1, 50, 'The position of this link among the cited sources, 1 for the first.')
    ny = c['Names you?']
    ws.conditional_formatting.add(f'{ny}{CL_FIRST}:{ny}{CL_LAST}', FormulaRule(formula=[f'OR({ny}{CL_FIRST}="Yes",{ny}{CL_FIRST}="Your site")'], fill=PatternFill('solid', fgColor='D9F2C4'), font=Font(name=K.FONT, bold=True, color='3D7F12')))
    ws.conditional_formatting.add(f'{ny}{CL_FIRST}:{ny}{CL_LAST}', FormulaRule(formula=[f'AND({ny}{CL_FIRST}="No",{c["Rivals named"]}{CL_FIRST}>0)'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{ny}{CL_FIRST}:{ny}{CL_LAST}', CellIsRule(operator='equal', formula=['"Not checked"'], fill=PatternFill('solid', fgColor='FCE5CD')))
    dc = c['Data check']
    ws.conditional_formatting.add(f'{dc}{CL_FIRST}:{dc}{CL_LAST}', FormulaRule(formula=[f'AND({dc}{CL_FIRST}<>"",{dc}{CL_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for col in RF + [c['First for domain and prompt (helper)'], c['First for this URL (helper)']]:
        ws.column_dimensions[col].hidden = True
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{L(len(CL_HEAD))}{CL_LAST}'
    return ws, rows


def targets_sheet(wb):
    ws = wb.create_sheet('Source Targets')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Source targets', f'One row per domain that AI answers cite. Rows 5 to {4 + len(TARGETS)} are DEMO sources for LedgerLeaf (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Add every domain the Citation Log flags as new, with its source type. Add your own site and your competitors\' sites too. '
                'The grey columns roll up every citation and tell you which sources to work on first and how.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [24, 30, 22, 26, 28, 22, 9, 9, 9, 9, 8, 9, 9, 11, 12, 11, 34, 48, 8, 11, 13, 9] + [6] * 5
    K.header_row(ws, 4, ST_HEAD, formula_cols=ST_F, widths=widths)
    c = TC
    for r in range(ST_FIRST_ROW, ST_LAST_ROW + 1):
        i = r - ST_FIRST_ROW
        if i < len(TARGETS):
            for col, v in enumerate(TARGETS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        dom = cl('Domain')
        f = {}
        f['Citations'] = f'=IF({e},"",COUNTIF({dom},A{r}))'
        ci = g('Citations')
        f['Share of all citations'] = f'=IF(OR({e},COUNTIF({cl("B")},"?*")=0),"",{ci}/COUNTIF({cl("B")},"?*"))'
        f['Prompts cited for'] = f'=IF({e},"",SUMIF({dom},A{r},{cl("First for domain and prompt (helper)")}))'
        f['Engines citing it'] = '=IF({},"",{})'.format(e, '+'.join(f'IF(COUNTIFS({dom},A{r},{cl("C")},{S}!$J${6 + k})>0,1,0)' for k in range(len(ENGINES))))
        f['Pages cited'] = f'=IF({e},"",SUMIF({dom},A{r},{cl("First for this URL (helper)")}))'
        ny = cl('Names you?')
        f['Checked citations'] = f'=IF({e},"",COUNTIFS({dom},A{r},{ny},"Yes")+COUNTIFS({dom},A{r},{ny},"No"))'
        ck = g('Checked citations')
        f['Names you rate'] = f'=IF(OR({e},N({ck})=0),"",COUNTIFS({dom},A{r},{ny},"Yes")/{ck})'
        f['Citations naming rivals, not you'] = f'=IF({e},"",COUNTIFS({dom},A{r},{ny},"No",{cl("Rivals named")},">0"))'
        for k in range(5):
            f[ST_HID[k]] = f'=IF({e},"",SUMIF({dom},A{r},{cl(RF[k])}))'
        hr = f'{c[ST_HID[0]]}{r}:{c[ST_HID[-1]]}{r}'
        f['Top rival named'] = f'=IF({e},"",IF(MAX({hr})=0,"None named",INDEX({S}!$E$6:$E$10,MATCH(MAX({hr}),{hr},0))))'
        f['Last cited'] = f'=IF(OR({e},N({ci})=0),"",_xlfn.MAXIFS({cl("A")},{dom},A{r}))'
        nr, rv = g('Names you rate'), g('Citations naming rivals, not you')
        f['Opportunity type'] = (f'=IF({e},"",IF(N({ci})=0,"Not cited yet",IF(OR(C{r}="Your own site",A{r}={SITE}),"Your page: keep it the best answer",'
                                 f'IF(C{r}="Competitor site","Competitor page: publish your own comparison",IF(C{r}="Official or government","Official source: match its facts",'
                                 f'IF(C{r}="Reference or wiki","Reference: earn coverage, no self editing",IF({ci}<{MINCIT},"Too few citations: watch it",'
                                 f'IF(N({ck})=0,"Not checked: open the page and log brands",IF(N({nr})>={NAMED},"Names you: keep it accurate",'
                                 f'IF(N({rv})>0,"Rivals named, not you: get included","No brands named: offer expert help"))))))))))')
        tm = f'MATCH(C{r},{TYPE_NAME},0)'
        f['Suggested approach'] = f'=IF(OR({e},C{r}=""),"",IFERROR(INDEX({TYPE_APP},{tm}),""))'
        f['Hours (assumption)'] = f'=IF(OR({e},C{r}=""),"",IFERROR(INDEX({TYPE_HOURS},{tm}),0))'
        mx = f'MAX({c["Citations"]}${ST_FIRST_ROW}:{c["Citations"]}${ST_LAST_ROW})'
        riv = f'IF(N({ck})=0,0.5,IF(AND(N({rv})>0,N({nr})<{NAMED}),1,0))'
        f['Opportunity score (0 to 100)'] = (f'=IF(OR({e},N({ci})=0),"",ROUND({W_FREQ}*{ci}/{mx}+{W_PR}*MIN(1,{g("Prompts cited for")}/{FULLPR})'
                                             f'+{W_ENG}*MIN(1,{g("Engines citing it")}/{ENGN})+{W_RIV}*{riv}+{W_EASE}*IFERROR(INDEX({TYPE_EASE},{tm}),2)/3,0))')
        ot, sc = g('Opportunity type'), g('Opportunity score (0 to 100)')
        f['Priority'] = (f'=IF({e},"",IF({ot}="Not cited yet","Not cited",IF(OR(LEFT({ot},9)="Your page",LEFT({ot},9)="Names you"),"Protect",'
                         f'IF(LEFT({ot},8)="Official","Align",IF(LEFT({ot},3)="Too","Watch",IF({sc}>={P1},"P1: now",IF({sc}>={P2},"P2: this month",IF({sc}>={P3},"P3: this quarter","P4: later"))))))))')
        pv = g('Priority')
        f['Rank (helper)'] = f'=IF(OR({e},LEFT({pv},1)<>"P",{pv}="Protect"),"",{sc}-ROW()/100000)'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: ST_HEAD.index(h) + 1
    nf = {idx('Citations'): '0', idx('Share of all citations'): '0%', idx('Prompts cited for'): '0', idx('Engines citing it'): '0', idx('Pages cited'): '0',
          idx('Checked citations'): '0', idx('Names you rate'): '0%', idx('Citations naming rivals, not you'): '0', idx('Last cited'): 'dd mmm yyyy',
          idx('Hours (assumption)'): '0', idx('Opportunity score (0 to 100)'): '0', idx('Rank (helper)'): '0.00000'}
    K.style_body(ws, ST_FIRST_ROW, ST_LAST_ROW, len(ST_HEAD), formula_cols=ST_F, number_formats=nf,
                 wrap_cols=(2, 4, 5, 6, idx('Opportunity type'), idx('Suggested approach')))
    K.dropdown(ws, f'C{ST_FIRST_ROW}:C{ST_LAST_ROW}', TYPE_NAME)
    sc = c['Opportunity score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{ST_FIRST_ROW}:{sc}{ST_LAST_ROW}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    oc = c['Opportunity type']
    for start, fill, fc_ in (('Riv', 'F8D7D3', '9B2C1F'), ('Nam', 'B7E4A0', '1F1F1F'), ('You', 'B7E4A0', '1F1F1F'), ('Not', 'FCE5CD', '1F1F1F'),
                             ('Com', 'FFF4CC', '1F1F1F'), ('No ', 'FFF4CC', '1F1F1F'), ('Too', 'EEEEEE', '555555'), ('Off', 'EEF8E6', '3D7F12'), ('Ref', 'EEF8E6', '3D7F12')):
        ws.conditional_formatting.add(f'{oc}{ST_FIRST_ROW}:{oc}{ST_LAST_ROW}', FormulaRule(formula=[f'LEFT({oc}{ST_FIRST_ROW},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    pc = c['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('P4', 'EEEEEE', '555555'),
                             ('Pr', 'B7E4A0', '1F1F1F'), ('Al', 'EEF8E6', '3D7F12'), ('Wa', 'EEEEEE', '555555'), ('No', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{pc}{ST_FIRST_ROW}:{pc}{ST_LAST_ROW}', FormulaRule(formula=[f'LEFT({pc}{ST_FIRST_ROW},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for h in ST_HID + ['Rank (helper)']:
        ws.column_dimensions[c[h]].hidden = True
    for r in range(ST_FIRST_ROW, ST_FIRST_ROW + len(TARGETS)):
        ws.row_dimensions[r].height = 42
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{c["Priority"]}{ST_LAST_ROW}'
    return ws


def prompts_tab(wb):
    ws = wb.create_sheet(PRS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Prompts', f'The prompts you run to find citations. Rows 5 to {4 + len(PROMPTS)} are DEMO prompts (illustrative). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Use the prompts buyers really ask, mostly unbranded. If you use the AEO Prompt Library kit, reuse its prompt IDs here.')
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['Prompt ID', 'Prompt', 'Topic', 'Business value (1 to 3)', 'Active?', 'Branded?', 'Citations logged', 'Engines', 'Domains cited',
            'Citations to your site', 'Citations to rival sites', 'Checked citations', 'Cited pages that name you', 'Share that name you',
            'Citations naming rivals, not you', 'Status']
    fc = tuple(range(6, 17))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[9, 50, 16, 9, 8, 10, 9, 8, 8, 9, 9, 9, 9, 9, 10, 34])
    for r in range(PR_FIRST, PR_LAST + 1):
        i = r - PR_FIRST
        if i < len(PROMPTS):
            for col, v in enumerate(PROMPTS[i], 1):
                ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ids = cl('B')
        ws[f'F{r}'] = f'=IF({e},"",IF({named(f"B{r}")},"Branded","Unbranded"))'
        ws[f'G{r}'] = f'=IF({e},"",COUNTIF({ids},A{r}))'
        ws[f'H{r}'] = '=IF({},"",{})'.format(e, '+'.join(f'IF(COUNTIFS({ids},A{r},{cl("C")},{S}!$J${6 + k})>0,1,0)' for k in range(len(ENGINES))))
        ws[f'I{r}'] = f'=IF({e},"",SUMIF({ids},A{r},{cl("First for domain and prompt (helper)")}))'
        ws[f'J{r}'] = f'=IF({e},"",COUNTIFS({ids},A{r},{cl("Your site?")},"Yes"))'
        ws[f'K{r}'] = f'=IF({e},"",COUNTIFS({ids},A{r},{cl("Competitor site?")},"Yes"))'
        ny = cl('Names you?')
        ws[f'L{r}'] = f'=IF({e},"",COUNTIFS({ids},A{r},{ny},"Yes")+COUNTIFS({ids},A{r},{ny},"No"))'
        ws[f'M{r}'] = f'=IF({e},"",COUNTIFS({ids},A{r},{ny},"Yes"))'
        ws[f'N{r}'] = f'=IF(OR({e},N(L{r})=0),"",M{r}/L{r})'
        ws[f'O{r}'] = f'=IF({e},"",COUNTIFS({ids},A{r},{ny},"No",{cl("Rivals named")},">0"))'
        ws[f'P{r}'] = (f'=IF({e},"",IF(E{r}="No","Paused",IF(N(G{r})=0,"No citations logged",IF(N(L{r})=0,IF(N(J{r})>0,"Your site cited: check the other pages","Check the cited pages"),'
                       f'IF(N(N{r})>={NAMED},IF(N(J{r})>0,"Strong: your site and sources","Sources name you"),'
                       f'IF(N(O{r})>0,IF(N(J{r})>0,"Your site cited, but rivals win the sources","Rivals win the sources"),"Open field: no brands named"))))))')
    K.style_body(ws, PR_FIRST, PR_LAST, len(head), formula_cols=fc, number_formats={14: '0%'}, wrap_cols=(2, 16))
    K.dropdown(ws, f'D{PR_FIRST}:D{PR_LAST}', '"1,2,3"', '3 close to a sale or lead, 2 builds trust, 1 loosely related.')
    K.dropdown(ws, f'E{PR_FIRST}:E{PR_LAST}', '"Yes,No"')
    ws.conditional_formatting.add(f'N{PR_FIRST}:N{PR_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='8BC34A'))
    ws.conditional_formatting.add(f'P{PR_FIRST}:P{PR_LAST}', FormulaRule(formula=[f'ISNUMBER(SEARCH("rivals win",P{PR_FIRST}))'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'P{PR_FIRST}:P{PR_LAST}', FormulaRule(formula=[f'OR(LEFT(P{PR_FIRST},6)="Strong",LEFT(P{PR_FIRST},7)="Sources")'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:P{PR_LAST}'
    return ws


def outreach_sheet(wb):
    ws = wb.create_sheet('Outreach Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Outreach plan', 'One row per source you will work on. Pick the domain and the approach; the type, score, hours and dates fill in.')
    head = ['Domain', 'Approach', 'Contact or route', 'Owner', 'Week', 'Status', 'Sent on', 'Won on', 'Retest: cited with you?',
            'Source type', 'Opportunity type', 'Opportunity score', 'Suggested approach', 'Hours (assumption)', 'Follow up on', 'Retest on', 'Next step']
    fc = tuple(range(10, 18))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[22, 24, 28, 16, 9, 11, 11, 11, 11, 20, 30, 10, 44, 9, 11, 11, 36])
    for r in range(OP_FIRST, OP_LAST + 1):
        i = r - OP_FIRST
        if i < len(OUTREACH):
            for col, v in enumerate(OUTREACH[i], 1):
                if col in (7, 8):
                    v = d(v)
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        m = f'MATCH(A{r},{st("A")},0)'
        ws[f'J{r}'] = f'=IF({e},"",IFERROR(INDEX({st("C")},{m})&"","Domain not on Source Targets"))'
        ws[f'K{r}'] = f'=IF({e},"",IFERROR(INDEX({st("Opportunity type")},{m}),""))'
        ws[f'L{r}'] = f'=IF({e},"",IFERROR(INDEX({st("Opportunity score (0 to 100)")},{m}),""))'
        ws[f'M{r}'] = f'=IF({e},"",IFERROR(INDEX({st("Suggested approach")},{m}),""))'
        ws[f'N{r}'] = f'=IF({e},"",IFERROR(INDEX({TYPE_HOURS},MATCH(J{r},{TYPE_NAME},0)),0))'
        ws[f'O{r}'] = f'=IF(OR({e},G{r}=""),"",G{r}+{FOLLOW}*IF(F{r}="Followed up",2,1))'
        ws[f'P{r}'] = f'=IF(OR({e},H{r}=""),"",H{r}+{RETEST})'
        ws[f'Q{r}'] = (f'=IF({e},"",IF(F{r}="To do","Not started",IF(F{r}="Declined","Declined: try the next source",IF(F{r}="Won",'
                       f'IF(H{r}="","Add the date you won",IF({DATE}<P{r},"Won: retest in "&(P{r}-{DATE})&" days",IF(I{r}="Yes","Won and cited with you: keep it accurate",'
                       f'IF(I{r}="No","Won, not cited yet: retest next month","Retest the prompts now")))),'
                       f'IF(G{r}="","Add the sent date",IF(F{r}="No reply","No reply: try another contact or route",IF({DATE}>=O{r},"Follow up now",'
                       f'"Wait: follow up on "&TEXT(O{r},"dd mmm yyyy"))))))))')
    K.style_body(ws, OP_FIRST, OP_LAST, len(head), formula_cols=fc, number_formats={7: 'dd mmm yyyy', 8: 'dd mmm yyyy', 12: '0', 14: '0', 15: 'dd mmm yyyy', 16: 'dd mmm yyyy'},
                 wrap_cols=(2, 3, 11, 13, 17))
    for r in range(OP_FIRST, OP_FIRST + len(OUTREACH)):
        ws.row_dimensions[r].height = 45
    K.dropdown(ws, f'A{OP_FIRST}:A{OP_LAST}', st('A'), 'Domains from Source Targets.')
    K.dropdown(ws, f'B{OP_FIRST}:B{OP_LAST}', f'{S}!$K$6:$K$14')
    K.dropdown(ws, f'D{OP_FIRST}:D{OP_LAST}', f'{S}!$M$6:$M$13')
    K.dropdown(ws, f'E{OP_FIRST}:E{OP_LAST}', f'{S}!$N$6:$N$13')
    K.dropdown(ws, f'F{OP_FIRST}:F{OP_LAST}', f'{S}!$L$6:$L$11')
    K.dropdown(ws, f'I{OP_FIRST}:I{OP_LAST}', '"Yes,No,Not checked"', 'After a win, do AI answers to the same prompts now cite a page that names you?')
    t = f'Q{OP_FIRST}:Q{OP_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(Q{OP_FIRST},3)="Won"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(Q{OP_FIRST},6)="Follow",LEFT(Q{OP_FIRST},6)="Retest")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(Q{OP_FIRST},4)="Wait",LEFT(Q{OP_FIRST},3)="Add",LEFT(Q{OP_FIRST},2)="No",LEFT(Q{OP_FIRST},8)="Declined")'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws['S4'] = 'WEEKLY OUTREACH HOURS'
    ws['S4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Week', 'Hours planned', 'Capacity', 'Status']):
        cc = ws.cell(row=5, column=19 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(len(WEEKS)):
        r = 6 + i
        ws.cell(row=r, column=19, value=f'={S}!N{6 + i}')
        ws.cell(row=r, column=20, value=f'=SUMIF($E${OP_FIRST}:$E${OP_LAST},S{r},$N${OP_FIRST}:$N${OP_LAST})')
        ws.cell(row=r, column=21, value=f'={HOURS}')
        ws.cell(row=r, column=22, value=f'=IF(T{r}=0,"Free",IF(T{r}>U{r},"Over capacity by "&(T{r}-U{r})&" hours","OK"))')
        for cc in range(19, 23):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10)
    for col, w in zip(['R', 'S', 'T', 'U', 'V'], [3, 12, 10, 9, 24]):
        ws.column_dimensions[col].width = w
    ws.conditional_formatting.add('V6:V13', FormulaRule(formula=['LEFT(V6,4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:Q{OP_LAST}'
    return ws


def chart(ws, title, ytitle, cat_col, val_cols, r1, r2, anchor, colors, horiz, h=7.5, w=16, pct=False):
    ch = BarChart()
    ch.type = 'bar' if horiz else 'col'
    ch.title = title
    ch.y_axis.title = ytitle
    for vc in val_cols:
        ch.add_data(Reference(ws, min_col=vc, min_row=r1, max_row=r2), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=cat_col, min_row=r1, max_row=r2))
    ch.legend = None
    ch.height, ch.width = h, w
    ch.roundedCorners = False
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    if pct:
        ch.y_axis.numFmt = '0%'
    ch.title.overlay = False
    ch.y_axis.title.overlay = False
    for s, col in zip(ch.series, colors):
        s.graphicalProperties.solidFill = col
    ws.add_chart(ch, anchor)
    return ch


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


TYPE_TOP = 28


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [50, 14, 3, 24, 30, 36, 9, 12, 3, 3]):
        ws.column_dimensions[col].width = w
    OPF, OPQ, OPI = f'{OPS}!$F${OP_FIRST}:$F${OP_LAST}', f'{OPS}!$Q${OP_FIRST}:$Q${OP_LAST}', f'{OPS}!$I${OP_FIRST}:$I${OP_LAST}'
    n = f'COUNTIF({cl("B")},"?*")'
    ny = cl('Names you?')
    other = f'(COUNTIF({ny},"Yes")+COUNTIF({ny},"No")+COUNTIF({ny},"Not checked"))'
    kpis = [
        ('Prompts tracked (active)', f'=COUNTIF({pr("E")},"Yes")', '0'),
        ('Citations logged', f'={n}', '0'),
        ('Different domains cited', f'=COUNTIF({st("Citations")},">0")', '0'),
        ('Engines covered', '=' + '+'.join(f'IF(COUNTIF({cl("C")},{S}!$J${6 + k})>0,1,0)' for k in range(len(ENGINES))), '0'),
        ('Citations to your own site (share)', f'=IFERROR(COUNTIF({cl("Your site?")},"Yes")/{n},"")', '0%'),
        ('Citations to competitor sites (share)', f'=IFERROR(COUNTIF({cl("Competitor site?")},"Yes")/{n},"")', '0%'),
        ('Third party citations checked for brands', f'=IFERROR((COUNTIF({ny},"Yes")+COUNTIF({ny},"No"))/{other},"")', '0%'),
        ('Checked pages that name you', f'=IFERROR(COUNTIF({ny},"Yes")/(COUNTIF({ny},"Yes")+COUNTIF({ny},"No")),"")', '0%'),
        ('Citations naming rivals, not you', f'=COUNTIFS({ny},"No",{cl("Rivals named")},">0")', '0'),
        ('Sources where rivals are named, not you', f'=COUNTIF({st("Opportunity type")},"Rivals*")', '0'),
        ('Sources that already name you', f'=COUNTIF({st("Opportunity type")},"Names you*")', '0'),
        ('Sources still to check', f'=COUNTIF({st("Opportunity type")},"Not checked*")', '0'),
        ('Most cited domain', f'=INDEX({st("A")},MATCH(MAX({st("Citations")}),{st("Citations")},0))', '@'),
        ('Most cited source type', f'=INDEX($D${TYPE_TOP + 1}:$D${TYPE_TOP + len(TYPES)},MATCH(MAX($E${TYPE_TOP + 1}:$E${TYPE_TOP + len(TYPES)}),$E${TYPE_TOP + 1}:$E${TYPE_TOP + len(TYPES)},0))', '@'),
        ('P1 sources (work on now)', f'=COUNTIF({st("Priority")},"P1*")', '0'),
        ('Outreach not started', f'=COUNTIF({OPF},"To do")', '0'),
        ('Outreach sent, waiting', f'=COUNTIF({OPF},"Sent")+COUNTIF({OPF},"Followed up")', '0'),
        ('Follow ups due now', f'=COUNTIF({OPQ},"Follow up now")', '0'),
        ('Outreach won', f'=COUNTIF({OPF},"Won")', '0'),
        ('Wins now cited with you', f'=COUNTIFS({OPF},"Won",{OPI},"Yes")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'TOP 10 SOURCES TO WORK ON (by opportunity score)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    heads = ['Domain', 'Opportunity type', 'Suggested approach', 'Score', 'Priority']
    cols = ['A', 'Opportunity type', 'Suggested approach', 'Opportunity score (0 to 100)', 'Priority']
    head_cells(ws, 5, 4, heads)
    rk = st('Rank (helper)')
    for k in range(1, 11):
        r = 5 + k
        mt = f'MATCH(LARGE({rk},{k}),{rk},0)'
        for j, col in enumerate(cols):
            cell = ws.cell(row=r, column=4 + j, value=f'=IFERROR(INDEX({st(col)},{mt}),"")')
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, j == 0)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
            cell.number_format = {3: '0'}.get(j, '@')
        ws.row_dimensions[r].height = 40
    ws.cell(row=TYPE_TOP - 1, column=4, value='CITATIONS BY SOURCE TYPE').font = K.f(10, True, K.DEEP)
    head_cells(ws, TYPE_TOP, 4, ['Source type', 'Citations'])
    for i in range(len(TYPES)):
        r = TYPE_TOP + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!D{TY_FIRST + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({cl("Source type")},D{r})')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    t2 = TYPE_TOP + len(TYPES) + 4
    ws.cell(row=t2 - 1, column=4, value='CITATIONS BY ENGINE').font = K.f(10, True, K.DEEP)
    head_cells(ws, t2, 4, ['Engine', 'Citations'])
    for i in range(len(ENGINES)):
        r = t2 + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!J{6 + i}').border = K.BORDER
        cell = ws.cell(row=r, column=5, value=f'=COUNTIF({cl("C")},D{r})')
        cell.border, cell.fill = K.BORDER, K.FORMULA_FILL
    chart(ws, 'Citations by source type', 'Citations', 4, [5], TYPE_TOP + 1, TYPE_TOP + len(TYPES), 'G27', ['E07A5F'], True, h=9, w=17)
    chart(ws, 'Citations by engine', 'Citations', 4, [5], t2 + 1, t2 + len(ENGINES), 'G46', [K.GREEN], False, w=17)
    return ws


def build(path, asset, url):
    wb = K.new_book()
    targets_sheet(wb)
    _, rows = log_sheet(wb)
    prompts_tab(wb)
    outreach_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'LedgerLeaf, its competitors (BillBloom, InvoNest, TaxTidy, PaySlate, QuickLedge), every .example site, URL, citation, brand list and outreach result in the demo are fictional and illustrative. Real platforms (Reddit, YouTube, LinkedIn, Wikipedia, the GST portal) appear only as examples of source types, not as real citation data.', ''),
        ('Ease, hours, thresholds and weights', 'The ease and hours per source type, the 2 citation minimum, the 50 percent names you rule, the opportunity weights, the priority thresholds and the follow up and retest days are assumptions of this kit. Tune them on Settings.', ''),
        ('Citations change', 'A Semrush study of weekly citations for more than 230,000 prompts in ChatGPT search, Google AI Mode and Perplexity (July to October 2025) found the most cited domains shifted a lot over 13 weeks, so the kit logs citations by date and asks you to retest.', 'https://www.semrush.com/blog/most-cited-domains-ai/'),
        ('Beyond the top 10', 'Ahrefs (March 2026, 863,000 keyword SERPs, 4 million AI Overview URLs) found 38 percent of AI Overview citations also ranked in the top 10, and about 31 percent were not in the top 100.', 'https://ahrefs.com/blog/ai-overview-citations-top-10/'),
        ('Paid placements', 'Google allows paid links for advertising or sponsorship when they are qualified with rel="sponsored" or rel="nofollow"; buying links for ranking purposes is link spam.', 'https://developers.google.com/search/docs/essentials/spam-policies'),
    ])
    K.start_here(
        wb, 'Citation Opportunities Kit',
        [
            'This workbook finds the sources AI answers cite for the prompts your buyers ask, and shows which of them name your rivals but not you. You log every cited link from ChatGPT, Perplexity, Google AI Mode, Gemini or any engine, then open each cited page once and note the brands it names.',
            f'The sheet rolls citations up by domain: how often, for how many prompts and engines, whether the pages name you or only your rivals. Every source gets an opportunity type, a suggested approach, hours, a score and a priority, and the Outreach Plan tracks the work. A worked demo for a fictional invoicing app ({len(PROMPTS)} prompts, {len(rows)} citations, {len(TARGETS)} sources, {len(OUTREACH)} outreach rows) shows every formula working.',
        ],
        [
            ('Source Targets', 'One row per cited domain, 500 rows ready. Citations, share, prompts, engines, pages, names you rate, rivals, top rival, opportunity type, approach, hours, score and priority.'),
            ('Citation Log', 'One row per cited source, 1,000 rows ready. Paste the URL and the brands the page names; the sheet finds the domain, type, you and your rivals and checks the row.'),
            ('Prompts', 'The prompts you test, 100 rows ready, with citations, engines, domains, your site, rivals and a status per prompt.'),
            ('Outreach Plan', 'Who to contact and how, with hours, follow up and retest dates, a weekly hours check and the next step.'),
            ('Dashboard', '20 key numbers, the top 10 sources to work on, citations by source type and by engine, with charts.'),
            ('Settings', 'Your brand and site, 5 competitors and their domains, rules, weights, source types with approach, hours and ease, and lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to extract citations, classify sources and draft honest outreach.'),
            ('Checklist', 'The whole citation cycle as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab. Then clear the yellow demo cells on Prompts, Citation Log, Source Targets and Outreach Plan.',
            'On Settings, type your brand, your domain and up to 5 competitors with their domains. Set today\'s date.',
            'Add 10 to 30 buyer prompts on the Prompts tab. Run each one in a fresh chat in every engine you track.',
            'Log every cited link on the Citation Log. Add each new domain to Source Targets with its source type.',
            'Open each cited page once and paste the brands it names, or type none. The sheet now knows where rivals win.',
            'Work from the top of the Dashboard list. Plan each source on the Outreach Plan within your weekly hours.',
            'Follow up when the sheet says so. After a win, retest the prompts and record whether you are now cited.',
        ],
        url,
    )
    order = ['Start Here', 'Source Targets', 'Citation Log', 'Prompts', 'Outreach Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Source Targets', 'header_row': 4, 'rows': 12,
           'cols': [1, 3, len(ST_IN) + 1, len(ST_IN) + 3, len(ST_IN) + 7, len(ST_IN) + 11, len(ST_IN) + 14, len(ST_IN) + 15],
           'formula_idx': [2, 3, 4, 5, 6, 7]}


def values(wb):
    t = wb['Source Targets']
    out = {}
    for i in range(len(TARGETS)):
        r = ST_FIRST_ROW + i
        out[TARGETS[i][0]] = {h: t[f'{TC[h]}{r}'].value for h in ST_HEAD}
    return out


def check(wb):
    """Assert the worked examples used in the guide."""
    v = values(wb)
    b = v['bestappsindia.example']
    assert b['Citations'] == 11 and b['Prompts cited for'] == 4 and b['Engines citing it'] == 4 and b['Pages cited'] == 1, b
    assert b['Checked citations'] == 11 and b['Names you rate'] == 0 and b['Citations naming rivals, not you'] == 11 and b['Top rival named'] == 'BillBloom', b
    assert b['Opportunity type'] == 'Rivals named, not you: get included' and b['Opportunity score (0 to 100)'] == 95 and b['Priority'] == 'P1: now', b
    assert round(b['Share of all citations'], 3) == round(11 / 63, 3), b['Share of all citations']
    sb = v['smallbizlist.example']
    assert sb['Citations'] == 3 and sb['Opportunity score (0 to 100)'] == 61 and sb['Priority'] == 'P1: now', sb
    rd = v['reddit.com']
    assert rd['Citations'] == 7 and rd['Pages cited'] == 3 and round(rd['Names you rate'], 2) == 0.29 and rd['Opportunity type'] == 'Rivals named, not you: get included' and rd['Opportunity score (0 to 100)'] == 79, rd
    assert v['saasreviewhub.example']['Opportunity type'] == 'Names you: keep it accurate' and v['saasreviewhub.example']['Priority'] == 'Protect'
    assert v['youtube.com']['Opportunity type'] == 'Not checked: open the page and log brands'
    assert v['taxguide.example']['Opportunity type'] == 'No brands named: offer expert help'
    assert v['gst.gov.in']['Opportunity type'] == 'Official source: match its facts' and v['gst.gov.in']['Priority'] == 'Align'
    assert v['billbloom.example']['Opportunity type'] == 'Competitor page: publish your own comparison'
    assert v['ledgerleaf.example']['Opportunity type'] == 'Your page: keep it the best answer' and v['ledgerleaf.example']['Citations'] == 7
    assert v['en.wikipedia.org']['Opportunity type'] == 'Reference: earn coverage, no self editing'
    assert v['freelancerindia.example']['Opportunity type'] == 'Too few citations: watch it' and v['quora.com']['Opportunity type'] == 'Not cited yet'
    lg = wb['Citation Log']
    for r in range(CL_FIRST, CL_LAST + 1):
        if lg[f'B{r}'].value is None:
            break
        assert lg[f'{GC["Data check"]}{r}'].value == 'OK', (r, lg[f'{GC["Data check"]}{r}'].value)
    p = wb['Prompts']
    ps = {p[f'A{r}'].value: p[f'P{r}'].value for r in range(PR_FIRST, PR_FIRST + len(PROMPTS))}
    assert ps['C01'] == 'Rivals win the sources' and ps['C10'] == 'No citations logged' and ps['C11'] == 'Paused', ps
    o = wb['Outreach Plan']
    q = [o[f'Q{OP_FIRST + i}'].value for i in range(len(OUTREACH))]
    assert q[0] == 'Follow up now' and q[1] == 'Won: retest in 12 days' and q[2] == 'Not started' and q[6] == 'Declined: try the next source' and q[7] == 'Won and cited with you: keep it accurate', q
    assert o['T6'].value == 5 and o['T7'].value == 7 and o['T8'].value == 10 and o['V8'].value == 'Over capacity by 2 hours', (o['T6'].value, o['T7'].value, o['T8'].value)
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 25)}
    assert k['Citations logged'] == 63 and k['Most cited domain'] == 'bestappsindia.example' and k['Engines covered'] == 4, k
    assert wb['Settings']['E19'].value == 100
    return v, k, ps
