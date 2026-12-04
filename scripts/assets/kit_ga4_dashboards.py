"""GA4 Dashboards Kit workbook (asset 30).

Landing Pages (500 rows): one row per organic landing page, with this period and the previous period pasted from GA4
(Organic Search channel), AI assistant sessions and Search Console clicks, impressions and position. The sheet works out
change, engagement rate, key event rate, revenue per session, AI share, AI key event rate, CTR, sessions per Search
Console click, a Value Score, a status, an AI signal, the next action, a priority and a data check.
Channel Trend: 24 months of organic and AI sessions, key events and revenue, comparing GA4's AI Assistant channel with
your own regex channel. Report Recipes: 15 ready GA4 reports and explorations with dimensions, metrics, filters and
build status. Channel Rules: AI assistant, search engine and social source lists, a ready regex and a source tester.
Action Plan: the top 30 pages to work on, sorted by itself. Dashboard sums it all up with two charts.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

LP_FIRST, LP_LAST = 5, 504     # Landing Pages (500 rows)
CT_FIRST, CT_N = 5, 24         # Channel Trend months
RR_FIRST = 5                   # Report Recipes
SR_FIRST, SR_LAST = 26, 125    # Channel Rules source tester (100 rows)
AP_FIRST, AP_N = 6, 30         # Action Plan
S = 'Settings'
LPS, CTS, RRS, CRS, APS = "'Landing Pages'", "'Channel Trend'", "'Report Recipes'", "'Channel Rules'", "'Action Plan'"

RULES = [
    ('Your brand name', 'Pawpath', '@'),
    ('Your website domain (no https, no www)', 'pawpath.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 7), 'dd mmm yyyy'),
    ('This period (label for the numbers you paste)', 'Nov 2026', '@'),
    ('Previous period (label)', 'Oct 2026', '@'),
    ('Ignore pages with fewer sessions than this (both periods)', 100, '#,##0'),
    ('Declining when organic sessions fall by at least', 0.20, '0%'),
    ('Growing when organic sessions rise by at least', 0.20, '0%'),
    ('Leaking when the engagement rate is below', 0.45, '0%'),
    ('Converter when the key event rate is at least', 0.05, '0.0%'),
    ('Low CTR check: average position at or better than', 5, '0.0'),
    ('Low CTR check: CTR below', 0.03, '0.0%'),
    ('Check tracking when GA4 organic sessions are below this share of Search Console clicks', 0.5, '0%'),
    ('Count AI signals from this many AI sessions', 50, '0'),
    ('Organic sessions that earn full traffic marks', 5000, '#,##0'),
    ('Key event rate that earns full conversion marks', 0.04, '0.0%'),
    ('Revenue that earns full revenue marks', 10000, '#,##0'),
    ('AI share that earns full AI marks', 0.10, '0%'),
    ('Flag the regex gap when your regex finds this much more AI traffic than GA4\'s channel', 0.15, '0%'),
]
(BRAND, SITE, DATE, THIS, PREV, MINS, DECL, GROW, LOWENG, HICONV, TOPPOS, LOWCTR, GAPR, AIMIN, TFULL, CFULL, RFULL, AIFULL, RXGAP) = \
    (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [('Traffic (organic sessions)', 30), ('Conversion (key event rate)', 30), ('Revenue', 20), ('Momentum (change vs previous)', 10), ('AI share', 10)]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
PTYPES = ['Home', 'Category', 'Product', 'Blog post', 'Guide', 'Tool', 'Other']
PT_RNG = f'{S}!$H$5:$H$16'
AI_SOURCES = [
    ('chatgpt.com', 'ChatGPT', 'Yes'), ('chat.openai.com', 'ChatGPT (old domain)', 'Yes'), ('perplexity.ai', 'Perplexity', 'Yes'),
    ('gemini.google.com', 'Gemini', 'Yes'), ('copilot.microsoft.com', 'Microsoft Copilot', 'Yes'), ('claude.ai', 'Claude', 'Yes'),
    ('chat.deepseek.com', 'DeepSeek', 'Yes'), ('grok.com', 'Grok', 'Yes'), ('meta.ai', 'Meta AI', 'Yes'), ('you.com', 'You.com', 'Yes'),
    ('poe.com', 'Poe', 'Yes'), ('chat.mistral.ai', 'Mistral Le Chat', 'Yes'),
]
SEARCH = ['google', 'bing', 'duckduckgo', 'yahoo', 'yandex', 'baidu', 'ecosia', 'naver', 'brave', 'google.com', 'bing.com']
SOCIAL = ['facebook.com', 'instagram.com', 'linkedin.com', 'lnkd.in', 't.co', 'x.com', 'reddit.com', 'pinterest.com', 'youtube.com', 'facebook', 'instagram']
AI_F, AI_L = 6, 20             # Channel Rules AI list rows
SE_F, SE_L = 6, 20
SO_F, SO_L = 6, 20
AI_RNG = f'{CRS}!$A${AI_F}:$A${AI_L}'
AI_ON = f'{CRS}!$D${AI_F}:$D${AI_L}'
SE_RNG = f'{CRS}!$G${SE_F}:$G${SE_L}'
SO_RNG = f'{CRS}!$I${SO_F}:$I${SO_L}'

# Demo: Pawpath, a fictional online pet supplies store (pawpath.example). All numbers are illustrative.
PAGES = [
    # landing page, type, org sessions, org prev, engaged, key events, key events prev, revenue, AI sessions, AI prev, AI key events,
    # GSC clicks, GSC impressions, avg position, notes
    ('/', 'Home', 4200, 4000, 2730, 126, 120, 8820, 60, 40, 4, 3100, 52000, 2.1, ''),
    ('/dog-food/', 'Category', 6200, 5100, 4030, 248, 204, 21080, 210, 120, 12, 5400, 98000, 4.3, 'New buying guide block added'),
    ('/cat-litter/', 'Category', 3100, 4300, 1950, 93, 140, 6510, 40, 35, 1, 2900, 61000, 6.8, ''),
    ('/blog/how-much-to-feed-a-puppy/', 'Blog post', 8800, 8300, 3600, 44, 40, 1320, 520, 300, 9, 7600, 240000, 3.2, 'Answer is far down the page'),
    ('/blog/best-dog-harness/', 'Guide', 2400, 2350, 1700, 72, 70, 5040, 0, 0, 0, 2300, 160000, 4.6, ''),
    ('/tools/dog-age-calculator/', 'Tool', 5600, 5200, 4480, 28, 25, 0, 640, 0, 6, 5100, 120000, 2.4, ''),
    ('/cat-food/', 'Category', 1200, 1150, 810, 60, 55, 4800, 15, 10, 1, 2900, 45000, 5.5, 'New filter template in October'),
    ('/blog/why-do-cats-knead/', 'Blog post', 60, 70, 40, 0, 0, 0, 2, 0, 0, 55, 9000, 18.0, ''),
    ('/products/orthopedic-dog-bed/', 'Product', 950, 900, 700, 57, 50, 7980, 45, 20, 5, 900, 30000, 7.2, ''),
    ('/fish-tanks/', 'Category', 800, 1300, 520, 16, 30, 2400, 0, 0, 0, 760, 25000, 9.4, ''),
    ('/blog/puppy-training-schedule/', 'Blog post', 3900, 3000, 2400, 39, 30, 780, 180, 90, 3, 3600, 70000, 3.9, ''),
    ('/bird-cages/', 'Category', 400, 410, 260, 8, 9, 960, 0, 0, 0, 380, 14000, 11.0, ''),
    ('/blog/can-dogs-eat-grapes/', 'Blog post', 6400, 6100, 4100, 32, 30, 640, 900, 700, 3, 6100, 150000, 2.0, ''),
    ('/sale/', 'Other', 1800, 900, 1300, 90, 40, 7200, 0, 0, 0, 1700, 20000, 3.1, 'Black Friday sale'),
]
MONTHS = []
for i in range(12):
    y, m = (2025, 12) if i == 0 else (2026, i)
    org = [41000, 39500, 40200, 42100, 43000, 42500, 41800, 42900, 44100, 45200, 46000, 46800][i]
    ai = [700, 760, 820, 900, 980, 1050, 1130, 1220, 1310, 1400, 1500, 1620][i]
    rx = round(ai * (1.08 + 0.01 * i))
    MONTHS.append((datetime.date(y, m, 1), org, ai, rx, round(org * 0.03), round(rx * 0.04), round(org * 0.03 * 68), round(rx * 0.04 * 75),
                   round(org * 0.92), round(org * 0.92 * 25), 'Black Friday month' if i == 11 else ''))
SOURCES_DEMO = [
    ('google', 38200), ('bing', 2900), ('duckduckgo', 610), ('chatgpt.com', 1480), ('perplexity.ai', 220), ('gemini.google.com', 130),
    ('copilot.microsoft.com', 60), ('claude.ai', 40), ('l.facebook.com', 900), ('reddit.com', 350), ('dogforum.example', 120), ('newsletter', 2100),
]
RECIPES = [
    # name, where, technique, dimensions, metrics, filters or segments, question it answers, feeds, priority, built
    ('Organic landing pages', 'Reports > Engagement > Landing page', 'Standard report with a filter',
     'Landing page + query string', 'Sessions, Engaged sessions, Engagement rate, Key events, Session key event rate, Total revenue',
     'Session default channel group exactly matches Organic Search', 'Which pages bring search visitors, and do they engage and convert?',
     'Landing Pages: this period columns', 'Must have', 'Yes'),
    ('AI assistant landing pages', 'Reports > Engagement > Landing page', 'Standard report with a filter',
     'Landing page + query string, Session source', 'Sessions, Engaged sessions, Key events, Total revenue',
     'Session default channel group exactly matches AI Assistant (or your own AI channel)', 'Which pages do AI assistants send people to?',
     'Landing Pages: AI columns', 'Must have', 'Yes'),
    ('Organic vs AI vs referral by month', 'Explore > Free form', 'Free form', 'Session default channel group (rows), Month (columns)',
     'Sessions, Key events, Session key event rate, Total revenue', 'Channel is one of Organic Search, AI Assistant, Referral',
     'Is AI traffic growing, and does it convert like search?', 'Channel Trend', 'Must have', 'Yes'),
    ('AI source detail', 'Explore > Free form', 'Free form', 'Session source', 'Sessions, Engaged sessions, Key events',
     'Session source matches regex: paste the regex from Channel Rules', 'Which assistants send visits, including ones the default channel may miss?',
     'Channel Rules tester, Channel Trend', 'Must have', 'Yes'),
    ('Search Console queries', 'Reports > Search Console > Google Organic Search Queries','Search Console report (needs the link and the published collection)',
     'Organic Google Search query', 'Organic Google Search clicks, impressions, CTR, average position', 'None, or Country and Device',
     'Which searches show and click your site?', 'Landing Pages: Search Console columns', 'Must have', 'Yes'),
    ('Google organic search traffic by page', 'Reports > Search Console > Google Organic Search Traffic','Search Console report',
     'Landing page + query string', 'Organic Google Search clicks and impressions next to Sessions, Engagement rate, Key events',
     'None', 'Which pages win clicks but fail to engage or convert?', 'Landing Pages: Search Console columns', 'Must have', 'No'),
    ('Organic landing page trend', 'Explore > Free form', 'Free form', 'Landing page + query string (rows), Month (columns)', 'Sessions',
     'Session default channel group exactly matches Organic Search; last 6 months', 'Which pages are rising or sliding month by month?',
     'Landing Pages: previous period columns', 'Must have', 'No'),
    ('Organic checkout funnel', 'Explore > Funnel exploration', 'Funnel exploration', 'Steps: view_item, add_to_cart, begin_checkout, purchase',
     'Active users, completion rate, abandonment rate', 'Segments: organic sessions and AI assistant sessions',
     'Where do search and AI visitors drop out before buying?', 'Dashboard notes', 'Nice to have', 'No'),
    ('Paths from organic landing pages', 'Explore > Path exploration', 'Path exploration', 'Starting point: session_start, then Page title and screen name',
     'Event count, Active users', 'Segment: Session default channel group is Organic Search', 'Where do search visitors go after landing?',
     'Action Plan ideas', 'Nice to have', 'No'),
    ('New and returning organic users', 'Explore > Free form', 'Free form', 'New / established', 'Active users, Sessions, Key events',
     'Session default channel group exactly matches Organic Search', 'Does search bring new customers or mostly returning ones?',
     'Dashboard notes', 'Nice to have', 'No'),
    ('Organic user retention', 'Explore > Cohort exploration', 'Cohort exploration', 'Cohort: first touch, weekly', 'Active users, retention',
     'First user default channel group is Organic Search', 'Do people who first came from search come back?', 'Dashboard notes', 'Nice to have', 'No'),
    ('Organic and AI overlap', 'Explore > Segment overlap', 'Segment overlap', 'Segments: organic users, AI assistant users', 'Active users, Key events',
     'Two user segments by Session default channel group', 'Do the same people use both search and AI assistants to find you?',
     'Dashboard notes', 'Nice to have', 'No'),
    ('Page type performance', 'Explore > Free form', 'Free form', 'Content group (or a page type custom dimension)',
     'Sessions, Engagement rate, Key events, Total revenue', 'Session default channel group exactly matches Organic Search',
     'Which kinds of pages earn search traffic and sales?', 'Dashboard: by page type', 'Nice to have', 'No'),
    ('Device and country for organic', 'Explore > Free form', 'Free form', 'Device category, Country', 'Sessions, Engagement rate, Session key event rate',
     'Session default channel group exactly matches Organic Search', 'Is mobile or one country holding search results back?', 'Action Plan ideas',
     'Nice to have', 'No'),
    ('Unassigned traffic check', 'Explore > Free form', 'Free form', 'Session source / medium', 'Sessions',
     'Session default channel group exactly matches Unassigned', 'Is tagging sending traffic to the wrong channel?', 'Data quality', 'Must have', 'Yes'),
]

LP_IN = ['Landing page', 'Page type', 'Organic sessions', 'Organic sessions (previous)', 'Engaged sessions', 'Key events', 'Key events (previous)',
         'Revenue', 'AI assistant sessions', 'AI assistant sessions (previous)', 'AI key events', 'Search Console clicks', 'Search Console impressions',
         'Average position', 'Notes']
LP_FH = ['Session change', 'Engagement rate', 'Key event rate', 'Key event rate (previous)', 'Revenue per session', 'AI share',
         'AI key event rate', 'CTR', 'Sessions per Search Console click', 'Value Score (0 to 100)', 'Status', 'AI signal', 'Next action',
         'Priority (1 = first)', 'Action key', 'Data check']
LP_HEAD = LP_IN + LP_FH
LC = {h: L(i + 1) for i, h in enumerate(LP_HEAD)}
LP_F = tuple(range(len(LP_IN) + 1, len(LP_HEAD) + 1))
CT_IN = ['Month', 'Organic sessions', 'AI sessions (GA4 AI Assistant channel)', 'AI sessions (your regex channel)', 'Organic key events',
         'AI key events (regex channel)', 'Organic revenue', 'AI revenue (regex channel)', 'Search Console clicks', 'Search Console impressions', 'Notes']
CT_FH = ['Organic key event rate', 'AI key event rate', 'AI share of search plus AI', 'Organic change vs last month', 'Regex gap', 'Flag']
CT_HEAD = CT_IN + CT_FH


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def lp(h):
    return rng(LPS, LC.get(h, h), LP_FIRST, LP_LAST)


def match_any(lst, x):
    """Source equals an entry, or ends with "." plus the entry (a subdomain)."""
    return (f'SUMPRODUCT(({lst}<>"")*(((LOWER(TRIM({x}))=LOWER({lst}))+(RIGHT(LOWER(TRIM({x})),LEN({lst})+1)="."&LOWER({lst})))>0))')


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, Value Score weights and page types. Change a blue value and every status and score updates.')
    for c, w in zip('ABCDEFGH', [74, 14, 3, 32, 9, 3, 3, 18]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A26'] = ('Value Score = traffic weight x sessions / full marks (up to 1) + conversion weight x key event rate / full marks (up to 1) + '
                 'revenue weight x revenue / full marks (up to 1) + momentum weight (full when growing, half when steady or new, none when '
                 'declining) + AI weight x AI share / full marks (up to 1). Every threshold, weight and full mark here is an assumption of this '
                 'kit for you to change to fit your site. They are not Google benchmarks.')
    ws['A26'].font = K.f(9, False, '777777', True)
    ws['A26'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A26:B36')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'VALUE SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D10'], ws['E10'] = 'Total', '=SUM(E5:E9)'
    ws['E10'].fill, ws['E10'].font = K.FORMULA_FILL, K.f(10, True)
    ws['H3'] = 'PAGE TYPES (dropdown list)'
    ws['H3'].font = K.f(10, True, K.DEEP)
    ws['H4'] = 'Page type'
    ws['H4'].font = K.f(9, True, '555555')
    for i in range(12):
        cell(5 + i, 8, PTYPES[i] if i < len(PTYPES) else None)
    return ws


def pages_sheet(wb):
    ws = wb.create_sheet('Landing Pages')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Landing pages', f'One row per organic landing page. Rows 5 to {4 + len(PAGES)} are DEMO rows for Pawpath, a fictional pet store (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = (f'="Paste "&{THIS}&" (this period) and "&{PREV}&" (previous period) from the Organic landing pages and AI assistant landing pages reports '
                f'on Report Recipes, plus Search Console clicks, impressions and position. The grey columns do the rest."')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [34, 11, 10, 10, 10, 9, 9, 10, 10, 10, 9, 10, 11, 9, 22,
              9, 9, 9, 9, 9, 8, 9, 8, 10, 9, 40, 34, 48, 8, 10, 26]
    K.header_row(ws, 4, LP_HEAD, formula_cols=LP_F, widths=widths)
    c = LC
    for r in range(LP_FIRST, LP_LAST + 1):
        i = r - LP_FIRST
        if i < len(PAGES):
            for col, v in enumerate(PAGES[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Session change'] = f'=IF(OR({e},N(D{r})=0),"",C{r}/D{r}-1)'
        f['Engagement rate'] = f'=IF(OR({e},N(C{r})=0),"",E{r}/C{r})'
        f['Key event rate'] = f'=IF(OR({e},N(C{r})=0),"",F{r}/C{r})'
        f['Key event rate (previous)'] = f'=IF(OR({e},N(D{r})=0),"",G{r}/D{r})'
        f['Revenue per session'] = f'=IF(OR({e},N(C{r})=0),"",H{r}/C{r})'
        f['AI share'] = f'=IF(OR({e},N(C{r})+N(I{r})=0),"",N(I{r})/(N(C{r})+N(I{r})))'
        f['AI key event rate'] = f'=IF(OR({e},N(I{r})=0),"",N(K{r})/I{r})'
        f['CTR'] = f'=IF(OR({e},N(M{r})=0),"",N(L{r})/M{r})'
        f['Sessions per Search Console click'] = f'=IF(OR({e},N(L{r})=0),"",N(C{r})/L{r})'
        ch, er, kr, ai = g('Session change'), g('Engagement rate'), g('Key event rate'), g('AI share')
        mom = f'IF({ch}="",0.5,IF({ch}>={GROW},1,IF({ch}<=-{DECL},0,0.5)))'
        vs = (f'{FW[0]}*MIN(1,N(C{r})/{TFULL})+{FW[1]}*MIN(1,N({kr})/{CFULL})+{FW[2]}*MIN(1,N(H{r})/{RFULL})+{FW[3]}*{mom}'
              f'+{FW[4]}*MIN(1,N({ai})/{AIFULL})')
        f['Value Score (0 to 100)'] = f'=IF({e},"",ROUND({vs},0))'
        ctr, spc = g('CTR'), g('Sessions per Search Console click')
        f['Status'] = (f'=IF({e},"",IF(AND(N(C{r})<{MINS},N(D{r})<{MINS}),"Too little data",'
                       f'IF(AND(N(L{r})>={MINS},N({spc})<{GAPR}),"Check tracking: organic sessions are only "&TEXT({spc},"0%")&" of Search Console clicks",'
                       f'IF(AND(N(D{r})>={MINS},{ch}<>"",N({ch})<=-{DECL}),"Declining: organic sessions down "&TEXT(-{ch},"0%"),'
                       f'IF(AND(N(M{r})>0,N(N{r})>0,N(N{r})<={TOPPOS},N({ctr})<{LOWCTR}),"Low CTR: "&TEXT({ctr},"0.0%")&" at position "&TEXT(N{r},"0.0"),'
                       f'IF(AND(N(C{r})>={MINS},N({er})<{LOWENG}),"Leaking: engagement rate "&TEXT({er},"0%"),'
                       f'IF(AND(N(C{r})>={MINS},N({kr})>={HICONV}),"Converter: key event rate "&TEXT({kr},"0.0%"),'
                       f'IF(AND({ch}<>"",N({ch})>={GROW}),"Growing: organic sessions up "&TEXT({ch},"0%"),"Steady"))))))))')
        akr = g('AI key event rate')
        f['AI signal'] = (f'=IF(OR({e},N(I{r})<{AIMIN}),"",IF(N(J{r})=0,"New AI referrals: check which assistants link here",'
                          f'IF(N({akr})>N({kr}),"AI visitors convert better than search visitors","AI share "&TEXT({ai},"0%"))))')
        st = g('Status')
        f['Next action'] = (f'=IF({e},"",IF(LEFT({st},5)="Check","Check consent banner, tags and redirects on this page, then compare with Search Console",'
                            f'IF(LEFT({st},5)="Decli","Compare queries for both periods in Search Console: rankings, AI Overviews, page changes",'
                            f'IF(LEFT({st},5)="Low C","Rewrite the title and description so the result earns the click",'
                            f'IF(LEFT({st},5)="Leaki","Answer the search in the first screen and add a clear next step",'
                            f'IF(LEFT({st},5)="Conve","Protect it: keep it fresh and send more internal links to it",'
                            f'IF(LEFT({st},5)="Growi","Find what grew in Search Console and repeat it on similar pages",'
                            f'IF(LEFT({st},5)="Too l","Wait for more data or group it with similar pages","No action this period"))))))))')
        f['Priority (1 = first)'] = (f'=IF({e},"",IF(OR(LEFT({st},5)="Check",LEFT({st},5)="Decli"),1,IF(OR(LEFT({st},5)="Low C",LEFT({st},5)="Leaki"),2,'
                                     f'IF(OR(LEFT({st},5)="Conve",LEFT({st},5)="Growi"),3,""))))')
        pr = g('Priority (1 = first)')
        f['Action key'] = f'=IF(OR({e},{pr}=""),"",(5-{pr})*1000000+N({g("Value Score (0 to 100)")})*1000+(1000-ROW()))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({lp("A")},A{r})>1,"Same page on another row",IF(ISERROR(MATCH(B{r},{PT_RNG},0)),"Page type not on Settings",'
                           f'IF(N(E{r})>N(C{r}),"Engaged sessions cannot be more than sessions",IF(OR(N(C{r})<0,N(D{r})<0,N(H{r})<0,N(I{r})<0),"Numbers cannot be negative",'
                           f'IF(AND(N(M{r})>0,N(L{r})>N(M{r})),"Clicks cannot be more than impressions",IF(AND(N(L{r})>0,N(N{r})=0),"Add the average position","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: LP_HEAD.index(h) + 1
    nf = {k: '#,##0' for k in (3, 4, 5, 6, 7, 9, 10, 11, 12, 13)}
    nf.update({8: '#,##0', 14: '0.0', idx('Session change'): '+0%;-0%;0%', idx('Engagement rate'): '0%', idx('Key event rate'): '0.0%',
               idx('Key event rate (previous)'): '0.0%', idx('Revenue per session'): '#,##0.00', idx('AI share'): '0.0%', idx('AI key event rate'): '0.0%',
               idx('CTR'): '0.0%', idx('Sessions per Search Console click'): '0.00', idx('Value Score (0 to 100)'): '0', idx('Priority (1 = first)'): '0',
               idx('Action key'): '0'})
    K.style_body(ws, LP_FIRST, LP_LAST, len(LP_HEAD), formula_cols=LP_F, number_formats=nf,
                 wrap_cols=(1, 15, idx('Status'), idx('AI signal'), idx('Next action'), idx('Data check')))
    for r in range(LP_FIRST, LP_FIRST + len(PAGES)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'B{LP_FIRST}:B{LP_LAST}', PT_RNG, 'Page types from Settings.')
    K.whole_number(ws, f'C{LP_FIRST}:M{LP_LAST}', 0, 100000000, 'Whole numbers from GA4 or Search Console, 0 or more.')
    vc = LC['Value Score (0 to 100)']
    ws.conditional_formatting.add(f'{vc}{LP_FIRST}:{vc}{LP_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    cc = LC['Session change']
    ws.conditional_formatting.add(f'{cc}{LP_FIRST}:{cc}{LP_LAST}', FormulaRule(formula=[f'AND({cc}{LP_FIRST}<>"",{cc}{LP_FIRST}<=-{DECL})'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{cc}{LP_FIRST}:{cc}{LP_LAST}', FormulaRule(formula=[f'AND({cc}{LP_FIRST}<>"",{cc}{LP_FIRST}>={GROW})'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
    sc = LC['Status']
    for start, fill, fc_ in (('Check', 'F8D7D3', '9B2C1F'), ('Decli', 'F8D7D3', '9B2C1F'), ('Low C', 'FCE5CD', '9B2C1F'), ('Leaki', 'FCE5CD', '9B2C1F'),
                             ('Conve', 'B7E4A0', '1F1F1F'), ('Growi', 'D9F2C4', '1F1F1F'), ('Too l', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{sc}{LP_FIRST}:{sc}{LP_LAST}', FormulaRule(formula=[f'LEFT({sc}{LP_FIRST},5)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ac = LC['AI signal']
    ws.conditional_formatting.add(f'{ac}{LP_FIRST}:{ac}{LP_LAST}', FormulaRule(formula=[f'OR(LEFT({ac}{LP_FIRST},3)="New",LEFT({ac}{LP_FIRST},10)="AI visitor")'], fill=PatternFill('solid', fgColor='E8F0FE'), font=Font(name=K.FONT, bold=True, color='1A56A8')))
    dc = LC['Data check']
    ws.conditional_formatting.add(f'{dc}{LP_FIRST}:{dc}{LP_LAST}', FormulaRule(formula=[f'AND({dc}{LP_FIRST}<>"",{dc}{LP_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{LC["Data check"]}{LP_LAST}'
    return ws


def trend_sheet(wb):
    ws = wb.create_sheet('Channel Trend')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Channel trend', f'One row per month from the "Organic vs AI vs referral by month" recipe. Rows 5 to {4 + len(MONTHS)} are DEMO rows (illustrative). 24 months ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Put GA4\'s own AI Assistant channel and your regex channel (built from Channel Rules) side by side. A growing gap means the default '
                'channel is missing assistants your visitors use.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, CT_HEAD, formula_cols=tuple(range(12, 18)), widths=[11, 11, 13, 13, 11, 11, 12, 12, 12, 13, 20, 11, 10, 11, 11, 10, 46])
    for i in range(CT_N):
        r = CT_FIRST + i
        if i < len(MONTHS):
            for col, v in enumerate(MONTHS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'OR(A{r}="",N(B{r})=0)'
        ws[f'L{r}'] = f'=IF({e},"",E{r}/B{r})'
        ws[f'M{r}'] = f'=IF(OR(A{r}="",N(D{r})=0),"",F{r}/D{r})'
        ws[f'N{r}'] = f'=IF({e},"",N(D{r})/(B{r}+N(D{r})))'
        ws[f'O{r}'] = f'=IF(OR({e},{r}={CT_FIRST}),"",IF(N(B{r - 1 if r > CT_FIRST else r})=0,"",B{r}/B{r - 1 if r > CT_FIRST else r}-1))'
        ws[f'P{r}'] = f'=IF(OR(A{r}="",N(C{r})=0),"",N(D{r})/C{r}-1)'
        ws[f'Q{r}'] = (f'=IF({e},"",IF(AND(O{r}<>"",N(O{r})<=-{DECL}),"Organic down "&TEXT(-O{r},"0%")&": check the Landing Pages tab",'
                       f'IF(AND(P{r}<>"",N(P{r})>={RXGAP}),"Your regex finds "&TEXT(P{r},"0%")&" more AI sessions than GA4\'s channel: keep your channel",'
                       f'IF(AND(M{r}<>"",N(M{r})>N(L{r})),"OK: AI visitors convert better than organic","OK"))))')
    nf = {1: 'mmm yyyy', 2: '#,##0', 3: '#,##0', 4: '#,##0', 5: '#,##0', 6: '#,##0', 7: '#,##0', 8: '#,##0', 9: '#,##0', 10: '#,##0',
          12: '0.0%', 13: '0.0%', 14: '0.0%', 15: '+0.0%;-0.0%;0.0%', 16: '+0%;-0%;0%'}
    K.style_body(ws, CT_FIRST, CT_FIRST + CT_N - 1, len(CT_HEAD), formula_cols=tuple(range(12, 18)), number_formats=nf, wrap_cols=(11, 17))
    t = f'Q{CT_FIRST}:Q{CT_FIRST + CT_N - 1}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(Q{CT_FIRST},7)="Organic"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(Q{CT_FIRST},4)="Your"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ch = LineChart()
    ch.title = 'Organic and AI sessions by month'
    ch.add_data(Reference(ws, min_col=2, min_row=4, max_row=CT_FIRST + len(MONTHS) - 1), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=CT_FIRST, max_row=CT_FIRST + len(MONTHS) - 1))
    ch.height, ch.width = 7.5, 18
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.number_format = 'mmm yy'
    ch.legend.position = 'b'
    ch.legend.overlay = False
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.line.solidFill = K.GREEN
    ch2 = LineChart()
    ch2.add_data(Reference(ws, min_col=4, min_row=4, max_row=CT_FIRST + len(MONTHS) - 1), titles_from_data=True)
    ch2.y_axis.axId = 200
    ch2.y_axis.title = 'AI sessions'
    ch2.y_axis.crosses = 'max'
    ch2.y_axis.delete = False
    ch2.series[0].graphicalProperties.line.solidFill = '1A56A8'
    ch += ch2
    ws.add_chart(ch, 'A31')
    ws.freeze_panes = 'B5'
    return ws, ch


def recipes_sheet(wb):
    ws = wb.create_sheet('Report Recipes')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Report recipes', '15 ready GA4 reports and explorations for organic and AI traffic. Build each one once, save it, then mark it built.')
    ws['A3'] = ('Standard reports live under Reports and can be added to the left menu from the Library. Explorations live under Explore; they are '
                'private until you share them, and they only see the event data retention period set under Admin.')
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Report or exploration', 'Where in GA4', 'Technique', 'Dimensions', 'Metrics', 'Filters or segments', 'Question it answers',
            'Feeds this kit', 'Priority', 'Built?', 'Owner', 'Status']
    K.header_row(ws, 4, head, formula_cols=(13,), widths=[5, 26, 28, 20, 30, 36, 34, 34, 22, 11, 8, 10, 16])
    for i, rec in enumerate(RECIPES):
        r = RR_FIRST + i
        vals = [i + 1] + list(rec[:9]) + [rec[9], 'Asha' if rec[9] == 'Yes' else None]
        for col, v in enumerate(vals, 1):
            if v is not None:
                ws.cell(row=r, column=col, value=v)
        ws[f'M{r}'] = f'=IF(B{r}="","",IF(K{r}="Yes","Built",IF(J{r}="Must have","Build next","Later")))'
    last = RR_FIRST + len(RECIPES) + 4
    for r in range(RR_FIRST + len(RECIPES), last + 1):
        ws[f'M{r}'] = f'=IF(B{r}="","",IF(K{r}="Yes","Built",IF(J{r}="Must have","Build next","Later")))'
    K.style_body(ws, RR_FIRST, last, len(head), formula_cols=(13,), number_formats={1: '0'}, wrap_cols=(2, 3, 4, 5, 6, 7, 8, 9))
    for r in range(RR_FIRST, RR_FIRST + len(RECIPES)):
        ws.row_dimensions[r].height = 58
    K.dropdown(ws, f'J{RR_FIRST}:J{last}', '"Must have,Nice to have"')
    K.dropdown(ws, f'K{RR_FIRST}:K{last}', '"Yes,No"')
    t = f'M{RR_FIRST}:M{last}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Built"'], fill=PatternFill('solid', fgColor='B7E4A0')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Build next"'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    pr = last + 2
    ws.cell(row=pr, column=2, value='Built').font = K.f(11, True)
    ws.cell(row=pr, column=3, value=f'=COUNTIF(M{RR_FIRST}:M{last},"Built")&" of "&COUNTIF(B{RR_FIRST}:B{last},"?*")').font = K.f(11, True, K.DEEP)
    ws.freeze_panes = 'C5'
    return ws


def rules_sheet(wb):
    ws = wb.create_sheet('Channel Rules')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Channel rules', 'AI assistant, search engine and social source lists, a ready regex for a custom AI channel, and a tester for your real sources.')
    for c, w in zip('ABCDEFGHIJ', [26, 22, 22, 9, 3, 3, 18, 3, 18, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'AI ASSISTANT SOURCES (edit freely; Include = No leaves one out)'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Source domain', 'Assistant', 'Escaped for regex', 'Include?']):
        cc = ws.cell(row=5, column=1 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), (K.HEAD_F if j == 2 else K.HEAD_IN)
    for i in range(AI_L - AI_F + 1):
        r = AI_F + i
        if i < len(AI_SOURCES):
            ws[f'A{r}'], ws[f'B{r}'], ws[f'D{r}'] = AI_SOURCES[i]
        ws[f'C{r}'] = f'=IF(OR(TRIM(A{r})="",D{r}<>"Yes"),"",SUBSTITUTE(LOWER(TRIM(A{r})),".","\\."))'
        for col in 'ABD':
            ws[f'{col}{r}'].fill, ws[f'{col}{r}'].border, ws[f'{col}{r}'].font = K.INPUT_FILL, K.BORDER, K.f(10)
        ws[f'C{r}'].fill, ws[f'C{r}'].border, ws[f'C{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10)
    K.dropdown(ws, f'D{AI_F}:D{AI_L}', '"Yes,No"')
    for col, h, vals in (('G', 'Search engine sources', SEARCH), ('I', 'Social sources', SOCIAL)):
        ws[f'{col}5'] = h
        ws[f'{col}5'].font, ws[f'{col}5'].fill = K.f(10, True, 'FFFFFF'), K.HEAD_IN
        for i in range(15):
            cc = ws[f'{col}{6 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws['A22'] = 'READY REGEX for Session source (custom channel group condition, or an exploration filter)'
    ws['A22'].font = K.f(10, True, K.DEEP)
    ws['A23'] = f'="^(.*\\.)?("&_xlfn.TEXTJOIN("|",TRUE,C{AI_F}:C{AI_L})&")$"'
    ws['A23'].font = Font(name='Consolas', size=10, bold=True)
    ws['A23'].fill = K.FORMULA_FILL
    ws.merge_cells('A23:I23')
    ws['J23'] = '=LEN(A23)&" characters"'
    ws['J23'].font = K.f(9, False, '777777')
    head = ['Session source (paste from GA4)', 'Sessions', 'Class', 'Share']
    for j, h in enumerate(head):
        cc = ws.cell(row=SR_FIRST - 1, column=1 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), (K.HEAD_F if j >= 2 else K.HEAD_IN)
        cc.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[SR_FIRST - 1].height = 30
    tot = f'SUM($B${SR_FIRST}:$B${SR_LAST})'
    for i in range(SR_LAST - SR_FIRST + 1):
        r = SR_FIRST + i
        if i < len(SOURCES_DEMO):
            ws[f'A{r}'], ws[f'B{r}'] = SOURCES_DEMO[i]
        ai = match_any(f'$A${AI_F}:$A${AI_L}', f'A{r}')
        ai_on = (f'SUMPRODUCT(($A${AI_F}:$A${AI_L}<>"")*($D${AI_F}:$D${AI_L}="Yes")*(((LOWER(TRIM(A{r}))=LOWER($A${AI_F}:$A${AI_L}))'
                 f'+(RIGHT(LOWER(TRIM(A{r})),LEN($A${AI_F}:$A${AI_L})+1)="."&LOWER($A${AI_F}:$A${AI_L})))>0))')
        ws[f'C{r}'] = (f'=IF(TRIM(A{r})="","",IF({ai_on}>0,"AI assistant",IF({ai}>0,"AI assistant (left out)",IF({match_any(f"$G${SE_F}:$G${SE_L}", f"A{r}")}>0,"Search engine",'
                       f'IF({match_any(f"$I${SO_F}:$I${SO_L}", f"A{r}")}>0,"Social","Other")))))')
        ws[f'D{r}'] = f'=IF(OR(TRIM(A{r})="",{tot}=0),"",N(B{r})/{tot})'
        for col in 'AB':
            ws[f'{col}{r}'].fill, ws[f'{col}{r}'].border, ws[f'{col}{r}'].font = K.INPUT_FILL, K.BORDER, K.f(10)
        for col in 'CD':
            ws[f'{col}{r}'].fill, ws[f'{col}{r}'].border, ws[f'{col}{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10)
        ws[f'B{r}'].number_format = '#,##0'
        ws[f'D{r}'].number_format = '0.0%'
    t = f'C{SR_FIRST}:C{SR_LAST}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"AI assistant"'], fill=PatternFill('solid', fgColor='E8F0FE'), font=Font(name=K.FONT, bold=True, color='1A56A8')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Search engine"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws['G24'] = 'SESSIONS BY CLASS'
    ws['G24'].font = K.f(10, True, K.DEEP)
    for i, cl in enumerate(['Search engine', 'AI assistant', 'AI assistant (left out)', 'Social', 'Other']):
        r = SR_FIRST + i
        ws[f'G{r}'] = cl
        ws[f'I{r}'] = f'=SUMIF($C${SR_FIRST}:$C${SR_LAST},G{r},$B${SR_FIRST}:$B${SR_LAST})'
        ws[f'G{r}'].font = K.f(10, True)
        ws[f'I{r}'].fill, ws[f'I{r}'].border, ws[f'I{r}'].number_format = K.FORMULA_FILL, K.BORDER, '#,##0'
    ws[f'G{SR_FIRST + 6}'] = 'AI share of search plus AI'
    ws[f'I{SR_FIRST + 6}'] = f'=IFERROR(I{SR_FIRST + 1}/(I{SR_FIRST}+I{SR_FIRST + 1}),"")'
    ws[f'I{SR_FIRST + 6}'].number_format = '0.0%'
    ws[f'I{SR_FIRST + 6}'].fill = K.FORMULA_FILL
    ws[f'G{SR_FIRST + 8}'] = 'Matching rule: the source equals a list entry, or ends with a dot plus the entry (www.perplexity.ai matches perplexity.ai).'
    ws[f'G{SR_FIRST + 8}'].font = K.f(9, False, '777777', True)
    ws.freeze_panes = 'A6'
    return ws


def action_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'The top 30 pages to work on, sorted by priority and Value Score. It re-sorts itself when you paste new numbers.')
    ws['A3'] = 'Priority 1: tracking problems and declining pages. Priority 2: low CTR and leaking pages. Priority 3: converters and growing pages to build on.'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Priority', 'Landing page', 'Status', 'Next action', 'Organic sessions', 'Session change', 'Value Score', 'AI signal', 'Done? (type it)']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 10)), widths=[5, 9, 34, 40, 52, 10, 10, 9, 34, 14])
    keys = lp('Action key')
    for k in range(1, AP_N + 1):
        r = AP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        for col, h in (('B', 'Priority (1 = first)'), ('C', 'A'), ('D', 'Status'), ('E', 'Next action'), ('F', 'C'), ('G', 'Session change'),
                       ('H', 'Value Score (0 to 100)'), ('I', 'AI signal')):
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({lp(h)},{m})&"")' if col in 'CDEI' else f'=IF($A{r}="","",INDEX({lp(h)},{m}))'
    K.style_body(ws, AP_FIRST, AP_FIRST + AP_N - 1, len(head), formula_cols=tuple(range(1, 10)),
                 number_formats={1: '0', 2: '0', 6: '#,##0', 7: '+0%;-0%;0%', 8: '0'}, wrap_cols=(3, 4, 5, 9))
    t = f'B{AP_FIRST}:B{AP_FIRST + AP_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['1'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['2'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['3'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.cell(row=AP_FIRST + AP_N + 1, column=1, value='The Done? column is a scratch note: the list re-sorts when the Landing Pages numbers change, so record lasting notes in Landing Pages.').font = K.f(9, False, '777777', True)
    ws.freeze_panes = f'A{AP_FIRST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


PT_T = 5


def dashboard_sheet(wb, trend_chart_ws):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJKL', [50, 14, 3, 16, 9, 11, 11, 10, 11, 11, 11, 3]):
        ws.column_dimensions[col].width = w
    c, d, ai = lp('C'), lp('D'), lp('I')
    org, orgp = f'SUM({c})', f'SUM({d})'
    lastm = f'INDEX({CTS}!$A${CT_FIRST}:$A${CT_FIRST + CT_N - 1},COUNT({CTS}!$A${CT_FIRST}:$A${CT_FIRST + CT_N - 1}))'
    lastrow = f'COUNT({CTS}!$A${CT_FIRST}:$A${CT_FIRST + CT_N - 1})'
    ctcol = lambda col: f'INDEX({CTS}!${col}${CT_FIRST}:${col}${CT_FIRST + CT_N - 1},{lastrow})'
    kpis = [
        ('Period', f'={THIS}&" vs "&{PREV}', '@'),
        ('Organic sessions, top landing pages', f'={org}', '#,##0'),
        ('Organic sessions, previous period', f'={orgp}', '#,##0'),
        ('Change', f'=IFERROR({org}/{orgp}-1,"")', '+0.0%;-0.0%;0.0%'),
        ('Engagement rate', f'=IFERROR(SUM({lp("E")})/{org},"")', '0.0%'),
        ('Organic key events', f'=SUM({lp("F")})', '#,##0'),
        ('Organic key event rate', f'=IFERROR(SUM({lp("F")})/{org},"")', '0.00%'),
        ('Organic key event rate, previous period', f'=IFERROR(SUM({lp("G")})/{orgp},"")', '0.00%'),
        ('Organic revenue', f'=SUM({lp("H")})', '#,##0'),
        ('AI assistant sessions', f'=SUM({ai})', '#,##0'),
        ('AI share of search plus AI', f'=IFERROR(SUM({ai})/({org}+SUM({ai})),"")', '0.0%'),
        ('AI key event rate', f'=IFERROR(SUM({lp("K")})/SUM({ai}),"")', '0.00%'),
        ('Pages declining', f'=COUNTIF({lp("Status")},"Declining*")', '0'),
        ('Pages growing', f'=COUNTIF({lp("Status")},"Growing*")', '0'),
        ('Pages with low CTR', f'=COUNTIF({lp("Status")},"Low CTR*")', '0'),
        ('Pages leaking visitors', f'=COUNTIF({lp("Status")},"Leaking*")', '0'),
        ('Tracking checks', f'=COUNTIF({lp("Status")},"Check*")', '0'),
        ('Pages with new AI referrals', f'=COUNTIF({lp("AI signal")},"New AI*")', '0'),
        ('Latest month on Channel Trend', f'=IFERROR(TEXT({lastm},"mmm yyyy"),"")', '@'),
        ('Regex gap in the latest month (your channel vs GA4 channel)', f'=IFERROR({ctcol("P")},"")', '+0%;-0%;0%'),
        ('Report recipes built', f'=COUNTIF({RRS}!$M${RR_FIRST}:$M${RR_FIRST + len(RECIPES) + 4},"Built")&" of "&COUNTIF({RRS}!$B${RR_FIRST}:$B${RR_FIRST + len(RECIPES) + 4},"?*")', '@'),
        ('Data checks to fix', f'=COUNTIFS({lp("A")},"?*",{lp("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'BY PAGE TYPE'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, PT_T, 4, ['Page type', 'Pages', 'Sessions', 'Previous', 'Change', 'Key event rate', 'AI sessions', 'Avg Value Score'])
    ws.row_dimensions[PT_T].height = 30
    b = lp('B')
    for i, p in enumerate(PTYPES):
        r = PT_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{5 + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({b},D{r})')
        ws.cell(row=r, column=6, value=f'=SUMIF({b},D{r},{c})')
        ws.cell(row=r, column=7, value=f'=SUMIF({b},D{r},{d})')
        ws.cell(row=r, column=8, value=f'=IF(N(G{r})=0,"",F{r}/G{r}-1)').number_format = '+0%;-0%;0%'
        ws.cell(row=r, column=9, value=f'=IF(N(F{r})=0,"",SUMIF({b},D{r},{lp("F")})/F{r})').number_format = '0.0%'
        ws.cell(row=r, column=10, value=f'=SUMIF({b},D{r},{ai})')
        ws.cell(row=r, column=11, value=f'=IFERROR(AVERAGEIF({b},D{r},{lp("Value Score (0 to 100)")}),"")').number_format = '0'
        for cc in range(4, 12):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
            if cc in (6, 7, 10):
                cell.number_format = '#,##0'
    ws.conditional_formatting.add(f'H{PT_T + 1}:H{PT_T + len(PTYPES)}', FormulaRule(formula=[f'AND(H{PT_T + 1}<>"",H{PT_T + 1}<=-{DECL})'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add('B8', FormulaRule(formula=['AND(B8<>"",B8<0)'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Organic sessions by page type'
    ch.add_data(Reference(ws, min_col=6, max_col=7, min_row=PT_T, max_row=PT_T + len(PTYPES)), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=4, min_row=PT_T + 1, max_row=PT_T + len(PTYPES)))
    ch.height, ch.width = 8, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.legend.position = 'b'
    ch.legend.overlay = False
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ch.series[1].graphicalProperties.solidFill = 'BBBBBB'
    ws.add_chart(ch, 'D15')
    tr = wb[trend_chart_ws]
    lc = LineChart()
    lc.title = 'Organic vs AI sessions (Channel Trend)'
    lc.add_data(Reference(tr, min_col=2, min_row=4, max_row=CT_FIRST + len(MONTHS) - 1), titles_from_data=True)
    lc.set_categories(Reference(tr, min_col=1, min_row=CT_FIRST, max_row=CT_FIRST + len(MONTHS) - 1))
    lc.height, lc.width = 8, 17
    lc.x_axis.delete = False
    lc.y_axis.delete = False
    lc.x_axis.number_format = 'mmm yy'
    lc.legend.position = 'b'
    lc.legend.overlay = False
    lc.roundedCorners = False
    lc.series[0].graphicalProperties.line.solidFill = K.GREEN
    l2 = LineChart()
    l2.add_data(Reference(tr, min_col=3, max_col=4, min_row=4, max_row=CT_FIRST + len(MONTHS) - 1), titles_from_data=True)
    l2.y_axis.axId = 200
    l2.y_axis.crosses = 'max'
    l2.y_axis.delete = False
    l2.series[0].graphicalProperties.line.solidFill = '1A56A8'
    l2.series[1].graphicalProperties.line.solidFill = 'E8A33D'
    lc += l2
    ws.add_chart(lc, 'D32')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    pages_sheet(wb)
    trend_sheet(wb)
    recipes_sheet(wb)
    rules_sheet(wb)
    action_sheet(wb)
    dashboard_sheet(wb, 'Channel Trend')
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Pawpath, every page, number, month and source total in the demo are fictional and illustrative.', ''),
        ('Search Console in GA4', 'Linking Search Console to a GA4 web data stream adds the Google Organic Search Queries and Google Organic Search Traffic reports in a '
                                  'Search Console collection, which is unpublished by default; publish it from the Library.',
         'https://support.google.com/analytics/answer/10737381?hl=en'),
        ('Explorations', 'Only you see a new exploration until you share it; the data retention setting affects explorations (2 months by default, '
                         '14 months available on standard properties); a query with more than 10 million events may be sampled; up to 200 '
                         'explorations per user per property.',
         'https://support.google.com/analytics/answer/7579450?hl=en'),
        ('AI Assistant channel', 'GA4 added an AI Assistant channel to the default channel group in 2026 for referrals from assistants such as ChatGPT, '
                                 'Gemini and Claude. Search Engine Journal has argued it can undercount AI traffic, so this kit keeps its own regex channel too.',
         'https://www.searchenginejournal.com/google-analytics-adds-ai-assistant-as-default-channel-group/574974/'),
        ('Assumptions', 'Every threshold on Settings (decline and growth 20%, leaking below 45% engagement, converter at 5%, low CTR below 3% at '
                        'position 5 or better, tracking check below 50% of Search Console clicks, 50 AI sessions, full marks and weights) and the '
                        'AI source list are assumptions of this kit. Tune them for your site.', ''),
    ])
    K.start_here(
        wb, 'GA4 Dashboards Kit',
        [
            'This workbook turns GA4 exports into an organic and AI traffic dashboard: it compares two periods page by page, flags declining, '
            'leaking, low CTR and tracking problem pages, tracks AI assistant visits next to search, and lists 15 ready reports and explorations to build.',
            f'A worked demo for a fictional pet store ({len(PAGES)} landing pages, 12 months of channel trend, {len(SOURCES_DEMO)} traffic sources) shows '
            'every rate, score, status and chart working. Replace it with your own numbers.',
        ],
        [
            ('Landing Pages', 'One row per organic landing page, 500 rows ready. Change, rates, AI share, CTR, Value Score, status, AI signal, next action and priority.'),
            ('Channel Trend', 'One row per month: organic and AI sessions, key events and revenue, GA4\'s AI channel next to your regex channel, with flags and a chart.'),
            ('Report Recipes', '15 ready GA4 reports and explorations with dimensions, metrics and filters, plus build status and owner.'),
            ('Channel Rules', 'AI assistant, search and social source lists, a ready regex for a custom AI channel and a tester for your real sources.'),
            ('Action Plan', 'The top 30 pages to work on, sorted by priority and Value Score.'),
            ('Dashboard', '22 key numbers, results by page type and two charts.'),
            ('Settings', 'Period labels, thresholds, full marks, Value Score weights and page types.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to read GA4 exports, explain changes and write the monthly update, including a 5 prompt chained workflow.'),
            ('Checklist', 'The GA4 dashboard setup and monthly routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Landing Pages, Channel Trend, Channel Rules tester and Report Recipes owners.',
            'On Settings, set Today, the two period labels and the thresholds that fit your site.',
            'In GA4, link Search Console, publish its collection and build the Must have recipes on Report Recipes.',
            'Copy the regex from Channel Rules into a custom AI channel (or an exploration filter) and test your real sources in the tester.',
            'Each month, paste the Organic and AI landing page numbers and Search Console columns into Landing Pages, and add a Channel Trend row.',
            'Work the Action Plan from the top: tracking and declining pages first, then low CTR and leaking pages.',
            'Share the Dashboard with your team or client and note what you changed for next month.',
        ],
        url,
    )
    order = ['Start Here', 'Landing Pages', 'Channel Trend', 'Report Recipes', 'Channel Rules', 'Action Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Landing Pages', 'header_row': 4, 'rows': 12,
           'cols': [1, 3, len(LP_IN) + 1, len(LP_IN) + 3, len(LP_IN) + 10, len(LP_IN) + 11],
           'formula_idx': [2, 3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Landing Pages', LP_HEAD, LP_FIRST, len(PAGES), LC)):
        print(i, row['Landing page'], '|', row['Session change'], row['Engagement rate'], row['Key event rate'], row['AI share'], row['AI key event rate'],
              row['CTR'], row['Sessions per Search Console click'], '|', row['Value Score (0 to 100)'], '|', row['Status'], '|', row['AI signal'], '|',
              row['Priority (1 = first)'], '|', row['Data check'])
    ct = wb['Channel Trend']
    for r in range(CT_FIRST, CT_FIRST + len(MONTHS)):
        print([ct.cell(row=r, column=c).value for c in (1, 2, 3, 4)] + [ct.cell(row=r, column=c).value for c in range(12, 18)])
    cr = wb['Channel Rules']
    print(cr['A23'].value)
    print([(cr[f'A{r}'].value, cr[f'C{r}'].value) for r in range(SR_FIRST, SR_FIRST + len(SOURCES_DEMO))])
    print([(cr[f'G{r}'].value, cr[f'I{r}'].value) for r in range(SR_FIRST, SR_FIRST + 7)])
    ap = wb['Action Plan']
    print([[ap.cell(row=r, column=cc).value for cc in (1, 2, 3, 8)] for r in range(AP_FIRST, AP_FIRST + 12)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 27)})
    print([[dsh.cell(row=r, column=cc).value for cc in range(4, 12)] for r in range(PT_T + 1, PT_T + 1 + len(PTYPES))])
    rr = wb['Report Recipes']
    print([rr[f'M{r}'].value for r in range(RR_FIRST, RR_FIRST + len(RECIPES))])


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, 'Landing Pages', LP_HEAD, LP_FIRST, len(PAGES), LC)
    for row in rows:
        assert row['Data check'] == 'OK', (row['Landing page'], row['Data check'])
    v = {r['Landing page']: r for r in rows}
    near = lambda a, b: a is not None and abs(a - b) < 1e-6
    df = v['/dog-food/']
    assert near(df['Session change'], 6200 / 5100 - 1) and near(df['Key event rate'], 0.04) and df['Value Score (0 to 100)'] == 93, df
    assert df['Status'] == 'Growing: organic sessions up 22%' and df['AI signal'] == 'AI visitors convert better than search visitors', df
    assert v['/cat-litter/']['Status'] == 'Declining: organic sessions down 28%' and v['/cat-litter/']['Priority (1 = first)'] == 1, v['/cat-litter/']
    pu = v['/blog/how-much-to-feed-a-puppy/']
    assert pu['Status'] == 'Leaking: engagement rate 41%' and near(pu['Engagement rate'], 3600 / 8800), pu
    assert v['/blog/best-dog-harness/']['Status'] == 'Low CTR: 1.4% at position 4.6', v['/blog/best-dog-harness/']
    assert v['/tools/dog-age-calculator/']['AI signal'] == 'New AI referrals: check which assistants link here' and v['/tools/dog-age-calculator/']['Status'] == 'Steady'
    assert v['/cat-food/']['Status'] == 'Check tracking: organic sessions are only 41% of Search Console clicks', v['/cat-food/']
    assert v['/blog/why-do-cats-knead/']['Status'] == 'Too little data' and v['/blog/why-do-cats-knead/']['AI signal'] in ('', None)
    assert v['/products/orthopedic-dog-bed/']['Status'] == 'Converter: key event rate 6.0%', v['/products/orthopedic-dog-bed/']
    assert v['/fish-tanks/']['Status'] == 'Declining: organic sessions down 38%'
    assert v['/sale/']['Status'] == 'Converter: key event rate 5.0%' and v['/blog/puppy-training-schedule/']['Status'] == 'Growing: organic sessions up 30%'
    assert v['/blog/can-dogs-eat-grapes/']['AI signal'] == 'AI share 12%', v['/blog/can-dogs-eat-grapes/']
    ct = wb['Channel Trend']
    last = CT_FIRST + len(MONTHS) - 1
    assert ct[f'D{last}'].value == 1928 and near(ct[f'P{last}'].value, 1928 / 1620 - 1), ct[f'D{last}'].value
    assert ct[f'Q{last}'].value == 'Your regex finds 19% more AI sessions than GA4\'s channel: keep your channel', ct[f'Q{last}'].value
    assert ct[f'Q{CT_FIRST}'].value == 'OK: AI visitors convert better than organic', ct[f'Q{CT_FIRST}'].value
    cr = wb['Channel Rules']
    assert cr['A23'].value.startswith('^(.*\\.)?(chatgpt\\.com|chat\\.openai\\.com|perplexity\\.ai|'), cr['A23'].value
    cls = {cr[f'A{r}'].value: cr[f'C{r}'].value for r in range(SR_FIRST, SR_FIRST + len(SOURCES_DEMO))}
    assert cls['gemini.google.com'] == 'AI assistant' and cls['google'] == 'Search engine' and cls['l.facebook.com'] == 'Social' and cls['newsletter'] == 'Other', cls
    assert cr[f'I{SR_FIRST}'].value == 41710 and cr[f'I{SR_FIRST + 1}'].value == 1930, (cr[f'I{SR_FIRST}'].value, cr[f'I{SR_FIRST + 1}'].value)
    ap = wb['Action Plan']
    top = [(ap[f'B{r}'].value, ap[f'C{r}'].value) for r in range(AP_FIRST, AP_FIRST + 4)]
    assert top == [(1, '/cat-litter/'), (1, '/cat-food/'), (1, '/fish-tanks/'), (2, '/blog/best-dog-harness/')], top
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 27)}
    assert kk['Organic sessions, top landing pages'] == 45810 and kk['Organic sessions, previous period'] == 43080 and abs(kk['Change'] - (45810 / 43080 - 1)) < 1e-9, kk
    assert kk['AI assistant sessions'] == 2612 and kk['Pages declining'] == 2 and kk['Tracking checks'] == 1 and kk['Report recipes built'] == '6 of 15', kk
    assert abs(kk['Engagement rate'] - 28620 / 45810) < 1e-9 and kk['Pages with new AI referrals'] == 1 and kk['Pages growing'] == 2, kk
    assert abs(cr[f'I{SR_FIRST + 6}'].value - 1930 / 43640) < 1e-9
    assert abs(kk['AI share of search plus AI'] - 2612 / (45810 + 2612)) < 1e-9 and abs(kk['AI key event rate'] - 44 / 2612) < 1e-9, kk
    assert abs(kk['Organic key event rate'] - 913 / 45810) < 1e-9 and abs(kk['Organic key event rate, previous period'] - 843 / 43080) < 1e-9, kk
    vals = [ap[f'H{r}'].value for r in range(AP_FIRST, AP_FIRST + 4)]
    assert vals == [55, 53, 25, 52], vals
    assert cr[f'I{SR_FIRST + 3}'].value == 1250 and cr[f'I{SR_FIRST + 4}'].value == 2220, (cr[f'I{SR_FIRST + 3}'].value, cr[f'I{SR_FIRST + 4}'].value)
    assert ct[f'Q{CT_FIRST + 7}'].value.startswith('Your regex finds 15%') and ct[f'Q{CT_FIRST + 6}'].value.startswith('OK'), ct[f'Q{CT_FIRST + 7}'].value
    assert ct[f'C{last}'].value == 1620
    rr = wb['Report Recipes']
    assert sum(1 for r in range(RR_FIRST, RR_FIRST + len(RECIPES)) if rr[f'J{r}'].value == 'Must have') == 8
    assert wb[S]['E10'].value == 100
    return rows
