"""Backlink Audit Kit workbook (asset 29).

Link Audit (500 rows): one row per referring domain from Search Console or a backlink tool. The sheet finds the root
domain and anchor type, adds spam signal points, scores link quality 0 to 100, and gives a verdict that follows
Google's guidance: keep good links, ignore spam you did not create (Google says it ignores links like that), remove or
qualify links you placed or paid for, disavow only those you could not remove (or spam while a manual action is open),
reclaim lost links and links that point to dead pages. It also ranks every action and builds disavow lines.
Target Pages: your linked pages with their link counts and a fix. Action Plan: the top 60 actions, sorted by itself.
Disavow Builder: a ready to copy disavow file with Google's format rules checked. Monthly Tracker: referring domains
gained and lost, with spike and loss flags. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

LA_FIRST, LA_LAST = 5, 504     # Link Audit (500 rows)
TP_FIRST, TP_LAST = 5, 104     # Target Pages (100 rows)
AP_FIRST, AP_N = 6, 60         # Action Plan
DB_FIRST, DB_N = 9, 300        # Disavow Builder lines
MT_FIRST, MT_N = 5, 24         # Monthly Tracker
S = 'Settings'
LAS, TPS, APS, DBS, MTS = "'Link Audit'", "'Target Pages'", "'Action Plan'", "'Disavow Builder'", "'Monthly Tracker'"

RULES = [
    ('Your brand name', 'Crumbly', '@'),
    ('Your website domain (no https, no www)', 'crumbly.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 4), 'dd mmm yyyy'),
    ('Is a manual action for unnatural links open in Search Console? (Yes or No)', 'No', '@'),
    ('Spam signal points that mark a link as likely spam (at least)', 3, '0'),
    ('Wait this many days for an answer to a removal request', 30, '0'),
    ('Authority score that earns full marks (any tool, 0 to 100)', 50, '0'),
    ('Site traffic a month that earns full marks', 5000, '#,##0'),
    ('Strong link when the Quality Score is at least', 70, '0'),
    ('A lost link is worth reclaiming when the Quality Score is at least', 50, '0'),
    ('Look closer when exact match anchors pass this share of live links', 0.10, '0%'),
    ('Flag a month when new referring domains pass this many times the 3 month average', 3, '0.0'),
]
(BRAND, SITE, DATE, MANUAL, SPAMMIN, WAIT, AFULL, TFULL, T_STRONG, T_RECLAIM, EXACTMAX, SPIKE) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [('Topic relevance', 40), ('Authority', 25), ('Site traffic', 15), ('Followed link (no rel value)', 10), ('Natural anchor (not exact match)', 10)]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
SIGNALS = [('Sells links or paid posts', 2), ('Mostly unrelated outbound links', 2), ('Auto generated or scraped content', 2),
           ('Sitewide footer or widget link', 1), ('Low quality directory or bookmark site', 1)]
SG = [f'{S}!$E${14 + i}' for i in range(len(SIGNALS))]
ORIGINS = ['Earned', 'Built by us', 'Paid or gifted', 'Link swap', 'Unknown']
PLACED = ORIGINS[1:4]
RELS = ['Follow', 'nofollow', 'sponsored', 'ugc']
LSTAT = ['Live', 'Lost', 'Not checked']
CODES = ['200', '301', '302', '404', '410']
REMOVAL = ['Not needed', 'Asked', 'Removed', 'No answer', 'Refused']
MONEY = ['baking supplies', 'buy baking supplies online', 'cake decorating supplies', 'baking tools', 'cheap bakeware']
BRANDS = ['crumbly']
GENERIC = ['click here', 'here', 'read more', 'this', 'website', 'link', 'this site', 'more info']
MK_RNG, BR_RNG, GN_RNG = f'{S}!$R$5:$R$16', f'{S}!$S$5:$S$10', f'{S}!$T$5:$T$14'
ANCHORS = ['Branded', 'URL', 'Descriptive', 'Generic', 'Exact match keyword', 'Empty or image']
VERDICTS = [
    # prefix used by COUNTIF, label on the Dashboard
    ('Keep: strong*', 'Keep: strong link'),
    ('Keep: normal*', 'Keep: normal link'),
    ('Ignore*', 'Ignore: likely spam you did not create'),
    ('OK: paid*', 'OK: paid link is qualified'),
    ('Fix:*', 'Fix: remove or qualify a link you placed'),
    ('Waiting*', 'Waiting for a removal answer'),
    ('Disavow*', 'Disavow: could not remove'),
    ('Done*', 'Done: removed'),
    ('Reclaim: 301*', 'Reclaim: redirect a dead target'),
    ('Reclaim: ask*', 'Reclaim: ask for a lost link back'),
    ('Let it go*', 'Let it go: low value lost link'),
    ('Optional*', 'Optional: update a redirected link'),
    ('Check*', 'Check: link not checked yet'),
]

# Demo: Crumbly, a fictional online baking supplies shop (crumbly.example). All data is illustrative.
LINKS = [
    # referring domain, linking page, target, anchor, links, rel, authority, traffic, relevance, first seen, status, target code, origin,
    # sells, unrelated, auto, sitewide, directory, removal, asked on, notes
    ('bakingworld.example', 'https://bakingworld.example/best-baking-supply-shops/', 'https://crumbly.example/', 'Crumbly', 3, 'Follow', 62, 40000, 5,
     '2025-03-02', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Editorial list'),
    ('homebakerblog.example', 'https://homebakerblog.example/sourdough-tips/', 'https://crumbly.example/guides/sourdough-starter/', 'this sourdough starter guide', 1,
     'Follow', 28, 1200, 5, '2026-02-11', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, ''),
    ('cakeforum.example', 'https://cakeforum.example/thread/where-to-buy-tips/', 'https://crumbly.example/', 'crumbly.example', 4, 'ugc', 30, 8000, 3,
     '2026-05-20', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Forum thread'),
    ('cheaplinks4u.example', 'https://cheaplinks4u.example/casino-baking-bonus/', 'https://crumbly.example/', 'baking supplies', 1, 'Follow', 12, 50, 1,
     '2026-09-14', 'Live', '200', 'Unknown', 'Yes', 'Yes', 'Yes', 'No', 'No', 'Not needed', None, 'Nobody here built it'),
    ('seodirectorylist.example', 'https://seodirectorylist.example/shopping/page-88/', 'https://crumbly.example/', 'Crumbly', 1, 'Follow', 8, 30, 1,
     '2026-01-05', 'Live', '200', 'Unknown', 'No', 'Yes', 'No', 'No', 'Yes', 'Not needed', None, ''),
    ('scraperfeed.example', 'https://scraperfeed.example/copy-of-our-macaron-guide/', 'https://crumbly.example/guides/macaron-shells/', 'macaron shells', 1, 'Follow', 5, 0, 2,
     '2026-10-01', 'Live', '200', 'Unknown', 'No', 'Yes', 'Yes', 'No', 'No', 'Not needed', None, 'Copied our guide'),
    ('guestpostnet-a.example', 'https://guestpostnet-a.example/best-baking-gear/', 'https://crumbly.example/shop/', 'buy baking supplies online', 1, 'Follow', 20, 400, 2,
     '2019-06-10', 'Live', '200', 'Built by us', 'Yes', 'Yes', 'No', 'No', 'No', 'No answer', '2026-10-15', 'Old agency post'),
    ('guestpostnet-b.example', 'https://guestpostnet-b.example/kitchen-ideas/', 'https://crumbly.example/shop/', 'cake decorating supplies', 1, 'Follow', 18, 300, 2,
     '2019-06-12', 'Live', '200', 'Built by us', 'Yes', 'No', 'No', 'No', 'No', 'Asked', '2026-11-20', 'Old agency post'),
    ('partnerrecipes.example', 'https://partnerrecipes.example/sponsored-christmas-bakes/', 'https://crumbly.example/', 'Crumbly', 1, 'sponsored', 40, 15000, 5,
     '2026-11-10', 'Live', '200', 'Paid or gifted', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Paid feature, correctly marked'),
    ('foodiegiftguide.example', 'https://foodiegiftguide.example/gifts-for-bakers/', 'https://crumbly.example/shop/gift-sets/', 'baking gift sets', 1, 'Follow', 35, 6000, 4,
     '2026-11-25', 'Live', '200', 'Paid or gifted', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'We sent free products'),
    ('pastrychefnews.example', 'https://pastrychefnews.example/tools-pros-use/', 'https://crumbly.example/', 'Crumbly', 1, 'Follow', 55, 20000, 5,
     '2024-08-19', 'Lost', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Page updated, our mention cut'),
    ('randomblog.example', 'https://randomblog.example/links/', 'https://crumbly.example/', 'Crumbly', 1, 'Follow', 10, 100, 2,
     '2023-04-01', 'Lost', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, ''),
    ('dessertdaily.example', 'https://dessertdaily.example/macaron-troubleshooting/', 'https://crumbly.example/guides/macarons/', 'macaron guide', 2, 'Follow', 45, 12000, 5,
     '2025-11-03', 'Live', '404', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'We deleted the old guide'),
    ('kitchenreview.example', 'https://kitchenreview.example/best-cake-tins/', 'https://crumbly.example/old-shop/cake-tins/', 'Crumbly cake tins', 1, 'Follow', 38, 9000, 5,
     '2024-02-14', 'Live', '301', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, ''),
    ('bakersassociation.example', 'https://bakersassociation.example/member-suppliers/', 'https://crumbly.example/', 'Crumbly', 1, 'Follow', 48, 3000, 5,
     '2022-09-01', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Member list'),
    ('citynews.example', 'https://citynews.example/business/local-shop-awards/', 'https://crumbly.example/', 'Crumbly', 1, 'nofollow', 70, 90000, 3,
     '2026-06-30', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Local news story'),
    ('freethemes.example', 'https://freethemes.example/demo/recipe-theme/', 'https://crumbly.example/', 'Theme by Crumbly', 240, 'Follow', 15, 200, 1,
     '2021-03-03', 'Live', '200', 'Unknown', 'No', 'Yes', 'No', 'Yes', 'No', 'Not needed', None, 'Old theme credit in footers'),
    ('newfind.example', 'https://newfind.example/blog/holiday-baking/', 'https://crumbly.example/', 'Crumbly', 1, 'Follow', 25, 1500, 4,
     '2026-12-01', 'Not checked', '200', 'Unknown', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'New in the latest export'),
    ('glutenfreehub.example', 'https://glutenfreehub.example/gluten-free-flour-guide/', 'https://crumbly.example/guides/gluten-free-flour/', 'click here', 1, 'Follow', 22, 900, 4,
     '2026-07-07', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, ''),
    ('swappartner.example', 'https://swappartner.example/friends/', 'https://crumbly.example/', 'baking tools', 1, 'Follow', 20, 700, 3,
     '2020-05-05', 'Live', '200', 'Link swap', 'No', 'No', 'No', 'No', 'No', 'Removed', '2026-11-02', 'Swap removed on request'),
    ('bakingworld.example', 'https://bakingworld.example/christmas-cookies/', 'https://crumbly.example/guides/cookie-cutters/', 'cookie cutter guide', 1, 'Follow', 62, 40000, 5,
     '2026-11-28', 'Live', '200', 'Earned', 'No', 'No', 'No', 'No', 'No', 'Not needed', None, 'Second page from the same site'),
]
PAGES = [
    # URL, status code, page type
    ('https://crumbly.example/', '200', 'Home'),
    ('https://crumbly.example/shop/', '200', 'Category'),
    ('https://crumbly.example/shop/gift-sets/', '200', 'Category'),
    ('https://crumbly.example/guides/sourdough-starter/', '200', 'Guide'),
    ('https://crumbly.example/guides/macarons/', '404', 'Guide (deleted)'),
    ('https://crumbly.example/old-shop/cake-tins/', '301', 'Old URL'),
    ('https://crumbly.example/guides/gluten-free-flour/', '200', 'Guide'),
    ('https://crumbly.example/guides/cookie-cutters/', '200', 'Guide'),
    ('https://crumbly.example/tools/oven-temperature-converter/', '200', 'Tool'),
]
MONTHS = [
    # month, referring domains (tool total), new, lost, notes
    ('2026-07-01', 182, 9, 4, ''),
    ('2026-08-01', 186, 7, 3, ''),
    ('2026-09-01', 191, 8, 3, ''),
    ('2026-10-01', 193, 6, 4, ''),
    ('2026-11-01', 230, 41, 4, 'Spam links from one network'),
    ('2026-12-01', 226, 5, 9, 'Audit month'),
]

LA_IN = ['Referring domain', 'Example linking page', 'Target URL on your site', 'Anchor text', 'Links from this domain', 'Link rel', 'Authority (0 to 100)',
         'Site traffic a month', 'Topic relevance (1 to 5)', 'First seen', 'Link status', 'Target status code', 'How the link came',
         'Sells links?', 'Mostly unrelated links?', 'Auto or scraped content?', 'Sitewide or widget?', 'Low quality directory?',
         'Removal request', 'Asked on', 'Notes']
LA_FH = ['Root domain', 'Anchor type', 'Spam points', 'Quality Score (0 to 100)', 'Verdict', 'Priority (1 = first)', 'Next date', 'Action key',
         'Disavow line', 'Disavow #', 'Data check']
LA_HEAD = LA_IN + LA_FH
LC = {h: L(i + 1) for i, h in enumerate(LA_HEAD)}
LA_F = tuple(range(len(LA_IN) + 1, len(LA_HEAD) + 1))

TP_IN = ['Your page URL', 'Status code', 'Page type']
TP_FH = ['Referring domains', 'Live', 'Live and followed', 'Lost', 'Strong links', 'Share of live links', 'Fix']
TP_HEAD = TP_IN + TP_FH


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def la(h):
    return rng(LAS, LC.get(h, h), LA_FIRST, LA_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def any_in(lst, text):
    return f'SUMPRODUCT(({lst}<>"")*ISNUMBER(SEARCH({lst},{text})))'


def eq_any(lst, text):
    return f'SUMPRODUCT(({lst}<>"")*(LOWER(TRIM({lst}))=LOWER(TRIM({text}))))'


def root(x):
    y = f'LOWER(TRIM({x}))'
    for a in ('https://', 'http://', 'www.'):
        y = f'SUBSTITUTE({y},"{a}","")'
    return f'LEFT({y},FIND("/",{y}&"/")-1)'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, spam signal points and lists. Change a blue value and every verdict updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRST', [66, 14, 3, 36, 9, 3, 3, 3, 3, 3, 3, 3, 18, 12, 12, 14, 3, 30, 14, 14]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    K.dropdown(ws, 'B8', '"Yes,No"', 'Check Security and Manual Actions > Manual actions in Search Console.')
    ws['A19'] = ('Quality Score = relevance weight x relevance / 5 + authority weight x authority / full marks (up to 1) + traffic weight x traffic / full '
                 'marks (up to 1) + the followed link weight when the link has no rel value + the anchor weight when the anchor is not an exact match '
                 'keyword. Spam points add up the signals you mark Yes. Every weight, point, wait and threshold here is an assumption for you to '
                 'change. Google does not publish link weights and has no "toxic" score. Its disavow help page says most sites do not need the tool, '
                 'and to disavow only when you have a considerable number of spammy, artificial or low quality links that have caused, or likely will '
                 'cause, a manual action.')
    ws['A19'].font = K.f(9, False, '777777', True)
    ws['A19'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A19:B34')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'QUALITY SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D10'], ws['E10'] = 'Total', '=SUM(E5:E9)'
    ws['E10'].fill, ws['E10'].font = K.FORMULA_FILL, K.f(10, True)
    ws['D12'] = 'SPAM SIGNAL POINTS (assumptions)'
    ws['D12'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Signal', 'Points']):
        ws.cell(row=13, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(SIGNALS):
        cell(14 + i, 4, n)
        cell(14 + i, 5, w, True, '0')
    ws['M3'] = 'LISTS (used by the dropdowns)'
    ws['M3'].font = K.f(10, True, K.DEEP)
    for col, h, vals in (('M', 'How the link came', ORIGINS), ('N', 'Link rel', RELS), ('O', 'Link status', LSTAT), ('P', 'Removal request', REMOVAL)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        ws[f'{col}4'].alignment = Alignment(wrap_text=True)
        for i in range(6):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws['R3'] = 'ANCHOR TEXT LISTS (edit freely)'
    ws['R3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('R', 'Money keywords (exact match anchors)', MONEY, 12), ('S', 'Brand terms', BRANDS, 6), ('T', 'Generic anchors', GENERIC, 10)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        ws[f'{col}4'].alignment = Alignment(wrap_text=True)
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws.row_dimensions[4].height = 30
    return ws


def audit_sheet(wb):
    ws = wb.create_sheet('Link Audit')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Link audit', f'One row per referring domain. Rows 5 to {4 + len(LINKS)} are DEMO rows for Crumbly, a fictional baking shop (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Paste referring domains from Search Console (Links > Top linking sites) or one backlink tool. Open each linking page, then fill the yellow '
                'columns. The grey columns score the link, give a verdict that follows Google\'s guidance and build disavow lines only where they belong.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [24, 34, 32, 22, 8, 10, 9, 10, 9, 11, 10, 9, 13, 8, 9, 9, 9, 9, 11, 11, 24,
              22, 16, 7, 9, 36, 8, 11, 10, 26, 7, 30]
    K.header_row(ws, 4, LA_HEAD, formula_cols=LA_F, widths=widths)
    c = LC
    for r in range(LA_FIRST, LA_LAST + 1):
        i = r - LA_FIRST
        if i < len(LINKS):
            row = list(LINKS[i])
            row[9], row[19] = d(row[9]), d(row[19])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Root domain'] = f'=IF({e},"",{root(f"A{r}")})'
        f['Anchor type'] = (f'=IF({e},"",IF(OR(TRIM(D{r})="",LOWER(TRIM(D{r}))="(empty)"),"Empty or image",IF({any_in(BR_RNG, f"D{r}")}>0,'
                            f'IF(ISNUMBER(SEARCH({SITE},D{r})),"URL","Branded"),IF(OR(ISNUMBER(SEARCH("http",D{r})),ISNUMBER(SEARCH("www.",D{r}))),"URL",'
                            f'IF({eq_any(MK_RNG, f"D{r}")}>0,"Exact match keyword",IF({eq_any(GN_RNG, f"D{r}")}>0,"Generic","Descriptive"))))))')
        f['Spam points'] = '=IF({e},"",{p})'.format(e=e, p='+'.join(f'({col}{r}="Yes")*{SG[k]}' for k, col in enumerate('NOPQR')))
        an = g('Anchor type')
        q = (f'{FW[0]}*N(I{r})/5+{FW[1]}*MIN(1,N(G{r})/{AFULL})+{FW[2]}*MIN(1,N(H{r})/{TFULL})+{FW[3]}*(F{r}="Follow")'
             f'+{FW[4]}*({an}<>"Exact match keyword")')
        f['Quality Score (0 to 100)'] = f'=IF({e},"",ROUND({q},0))'
        qs = g('Quality Score (0 to 100)')
        sp = g('Spam points')
        placed = f'OR(M{r}="Built by us",M{r}="Paid or gifted",M{r}="Link swap")'
        spam = f'{sp}>={SPAMMIN}'
        removal = f'AND(K{r}="Live",F{r}="Follow",OR({placed},AND({MANUAL}="Yes",{spam})))'
        dead = f'OR(L{r}="404",L{r}="410")'
        f['Verdict'] = (f'=IF({e},"",IF(K{r}<>"Live",IF(K{r}="Lost",IF({qs}>={T_RECLAIM},"Reclaim: ask for the link back","Let it go: low value lost link"),'
                        f'"Check the link: open the page and set the status"),'
                        f'IF({removal},IF(S{r}="Removed","Done: removed. Recheck that it is gone",IF(OR(S{r}="No answer",S{r}="Refused",AND(S{r}="Asked",T{r}<>"",{DATE}-T{r}>={WAIT})),'
                        f'"Disavow: you tried and could not remove it",IF(S{r}="Asked","Waiting for removal until "&TEXT(T{r}+{WAIT},"dd mmm yyyy"),'
                        f'IF({placed},"Fix: ask them to remove it or add rel sponsored","Fix: manual action open, ask them to remove it")))),'
                        f'IF(AND({placed},F{r}<>"Follow"),"OK: paid or placed link is qualified",'
                        f'IF({spam},"Ignore: Google says it ignores links like this. No action",'
                        f'IF({dead},"Reclaim: 301 redirect the dead target page",IF(OR(L{r}="301",L{r}="302"),"Optional: ask them to update the link to the final URL",'
                        f'IF({qs}>={T_STRONG},"Keep: strong link. Build the relationship","Keep: normal link"))))))))')
        vd = g('Verdict')
        f['Priority (1 = first)'] = (f'=IF({e},"",IF(OR(LEFT({vd},7)="Disavow",LEFT({vd},4)="Fix:"),1,IF(LEFT({vd},7)="Reclaim",2,'
                                     f'IF(OR(LEFT({vd},5)="Check",LEFT({vd},8)="Optional",LEFT({vd},7)="Waiting"),3,""))))')
        pr = g('Priority (1 = first)')
        f['Next date'] = (f'=IF({e},"",IF(LEFT({vd},7)="Waiting",T{r}+{WAIT},IF({pr}="","",{DATE})))')
        f['Action key'] = f'=IF(OR({e},{pr}=""),"",(5-{pr})*1000000+N({qs})*1000+(1000-ROW()))'
        f['Disavow line'] = f'=IF({e},"",IF(LEFT({vd},7)="Disavow","domain:"&{g("Root domain")},""))'
        f['Disavow #'] = f'=IF({g("Disavow line")}="","",COUNTIF(${c["Disavow line"]}${LA_FIRST}:{c["Disavow line"]}{r},"domain:*"))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({la("Root domain")},{g("Root domain")})>1,"Same domain on another row: keep one row per domain",'
                           f'IF(OR(N(I{r})<1,N(I{r})>5),"Relevance must be 1 to 5",IF(AND(K{r}="Live",F{r}=""),"Add the link rel",'
                           f'IF(TRIM(M{r})="","Choose how the link came",IF(AND(OR(S{r}="Asked",S{r}="No answer",S{r}="Refused",S{r}="Removed"),T{r}=""),"Add the date you asked",'
                           f'IF(TRIM(C{r})="","Add the target URL",IF(OR(AND(J{r}<>"",J{r}>{DATE}),AND(T{r}<>"",T{r}>{DATE})),"Date is after Today on Settings","OK"))))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: LA_HEAD.index(h) + 1
    nf = {5: '0', 7: '0', 8: '#,##0', 9: '0', 10: 'dd mmm yyyy', 20: 'dd mmm yyyy', idx('Spam points'): '0', idx('Quality Score (0 to 100)'): '0',
          idx('Priority (1 = first)'): '0', idx('Next date'): 'dd mmm yyyy', idx('Action key'): '0', idx('Disavow #'): '0'}
    K.style_body(ws, LA_FIRST, LA_LAST, len(LA_HEAD), formula_cols=LA_F, number_formats=nf,
                 wrap_cols=(1, 2, 3, 4, 21, idx('Verdict'), idx('Data check')))
    for r in range(LA_FIRST, LA_LAST + 1):
        ws[f'L{r}'].number_format = '@'
    for r in range(LA_FIRST, LA_FIRST + len(LINKS)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'F{LA_FIRST}:F{LA_LAST}', f'{S}!$N$5:$N$8', 'Check the page source: rel="nofollow", "sponsored" or "ugc", or none (Follow).')
    K.whole_number(ws, f'G{LA_FIRST}:G{LA_LAST}', 0, 100, 'Authority is a 0 to 100 score from one tool.')
    K.dropdown(ws, f'I{LA_FIRST}:I{LA_LAST}', '"1,2,3,4,5"', '5 = exactly your topic, 1 = nothing to do with it.')
    K.dropdown(ws, f'K{LA_FIRST}:K{LA_LAST}', f'{S}!$O$5:$O$7', 'Open the linking page. Live = the link is there now.')
    K.dropdown(ws, f'L{LA_FIRST}:L{LA_LAST}', '"200,301,302,404,410"', 'What your target URL returns now.')
    K.dropdown(ws, f'M{LA_FIRST}:M{LA_LAST}', f'{S}!$M$5:$M$9', 'Built by us, Paid or gifted and Link swap mean you or someone working for you placed it.')
    K.dropdown(ws, f'N{LA_FIRST}:R{LA_LAST}', '"Yes,No"')
    K.dropdown(ws, f'S{LA_FIRST}:S{LA_LAST}', f'{S}!$P$5:$P$9')
    qc = LC['Quality Score (0 to 100)']
    ws.conditional_formatting.add(f'{qc}{LA_FIRST}:{qc}{LA_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    vc = LC['Verdict']
    for start, fill, fc_ in (('Keep', 'D9F2C4', '1F1F1F'), ('Igno', 'EEEEEE', '555555'), ('Fix:', 'F8D7D3', '9B2C1F'), ('Disa', 'F8D7D3', '9B2C1F'),
                             ('Recl', 'FCE5CD', '9B2C1F'), ('Wait', 'FFF4CC', '1F1F1F'), ('Chec', 'FFF4CC', '1F1F1F'), ('OK: ', 'D9F2C4', '1F1F1F'), ('Done', 'D9F2C4', '1F1F1F')):
        ws.conditional_formatting.add(f'{vc}{LA_FIRST}:{vc}{LA_LAST}', FormulaRule(formula=[f'LEFT({vc}{LA_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    spc = LC['Spam points']
    ws.conditional_formatting.add(f'{spc}{LA_FIRST}:{spc}{LA_LAST}', FormulaRule(formula=[f'AND({spc}{LA_FIRST}<>"",{spc}{LA_FIRST}>={SPAMMIN})'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ac = LC['Anchor type']
    ws.conditional_formatting.add(f'{ac}{LA_FIRST}:{ac}{LA_LAST}', CellIsRule(operator='equal', formula=['"Exact match keyword"'], font=Font(name=K.FONT, bold=True, color='B45309')))
    dc = LC['Data check']
    ws.conditional_formatting.add(f'{dc}{LA_FIRST}:{dc}{LA_LAST}', FormulaRule(formula=[f'AND({dc}{LA_FIRST}<>"",{dc}{LA_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for h in ('Action key', 'Disavow #'):
        ws.column_dimensions[LC[h]].hidden = False
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{LC["Data check"]}{LA_LAST}'
    return ws


def pages_sheet(wb):
    ws = wb.create_sheet('Target Pages')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Target pages', f'One row per page on your site that has links. Rows 5 to {4 + len(PAGES)} are DEMO rows (illustrative). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Paste your top linked pages from Search Console (Links > Top linked pages) with the status code each one returns now. The sheet counts '
                'links from the Link Audit and says what to fix. A dead page with links is the easiest win in any audit.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, TP_HEAD, formula_cols=tuple(range(4, 11)), widths=[48, 9, 16, 11, 8, 10, 8, 8, 10, 46])
    tgt, st, rel, qs = la('C'), la('K'), la('F'), la('Quality Score (0 to 100)')
    for r in range(TP_FIRST, TP_LAST + 1):
        i = r - TP_FIRST
        if i < len(PAGES):
            for col, v in enumerate(PAGES[i], 1):
                ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ws[f'D{r}'] = f'=IF({e},"",COUNTIF({tgt},A{r}))'
        ws[f'E{r}'] = f'=IF({e},"",COUNTIFS({tgt},A{r},{st},"Live"))'
        ws[f'F{r}'] = f'=IF({e},"",COUNTIFS({tgt},A{r},{st},"Live",{rel},"Follow"))'
        ws[f'G{r}'] = f'=IF({e},"",COUNTIFS({tgt},A{r},{st},"Lost"))'
        ws[f'H{r}'] = f'=IF({e},"",COUNTIFS({tgt},A{r},{st},"Live",{qs},">="&{T_STRONG}))'
        ws[f'I{r}'] = f'=IF(OR({e},COUNTIF({st},"Live")=0),"",E{r}/COUNTIF({st},"Live"))'
        ws[f'J{r}'] = (f'=IF({e},"",IF(AND(OR(B{r}="404",B{r}="410"),E{r}>0),"301 redirect it to the closest live page: "&IF(E{r}=1,"1 live link points here",E{r}&" live links point here"),'
                       f'IF(AND(OR(B{r}="301",B{r}="302"),E{r}>0),"Redirect works. Ask the best sites to update the link",IF(G{r}>0,"Check the lost links to this page",'
                       f'IF(D{r}=0,"No links in the audit yet: a candidate for outreach",IF(H{r}>0,"Keep it updated: it holds strong links","OK"))))))')
    K.style_body(ws, TP_FIRST, TP_LAST, len(TP_HEAD), formula_cols=tuple(range(4, 11)), number_formats={4: '0', 5: '0', 6: '0', 7: '0', 8: '0', 9: '0%'}, wrap_cols=(1, 10))
    for r in range(TP_FIRST, TP_LAST + 1):
        ws[f'B{r}'].number_format = '@'
    K.dropdown(ws, f'B{TP_FIRST}:B{TP_LAST}', '"200,301,302,404,410"')
    ws.conditional_formatting.add(f'J{TP_FIRST}:J{TP_LAST}', FormulaRule(formula=[f'LEFT(J{TP_FIRST},3)="301"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'J{TP_FIRST}:J{TP_LAST}', FormulaRule(formula=[f'LEFT(J{TP_FIRST},5)="Check"'], fill=PatternFill('solid', fgColor='FCE5CD')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:J{TP_LAST}'
    return ws


def action_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'The top 60 actions from the Link Audit, sorted by priority and then by Quality Score. It re-sorts itself.')
    ws['A3'] = 'Record progress in the Removal request and Link status columns of the Link Audit, not here: this list is all formulas.'
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['#', 'Priority', 'Referring domain', 'Verdict', 'Quality Score', 'Target URL', 'Example linking page', 'Next date']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 9)), widths=[5, 9, 24, 50, 9, 40, 44, 12])
    keys = la('Action key')
    for k in range(1, AP_N + 1):
        r = AP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        for col, h in (('B', 'Priority (1 = first)'), ('C', 'A'), ('D', 'Verdict'), ('E', 'Quality Score (0 to 100)'), ('F', 'C'), ('G', 'B'), ('H', 'Next date')):
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({la(h)},{m}))'
    K.style_body(ws, AP_FIRST, AP_FIRST + AP_N - 1, len(head), formula_cols=tuple(range(1, 9)), number_formats={1: '0', 2: '0', 5: '0', 8: 'dd mmm yyyy'}, wrap_cols=(3, 4, 6, 7))
    t = f'B{AP_FIRST}:B{AP_FIRST + AP_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['1'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['2'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['3'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws['J5'] = 'Priority 1'
    ws['K5'] = 'Remove, qualify or disavow links you placed.'
    ws['J6'] = 'Priority 2'
    ws['K6'] = 'Reclaim: 301 redirect dead target pages, ask for lost strong links back.'
    ws['J7'] = 'Priority 3'
    ws['K7'] = 'Check new links, wait for removal answers, ask sites to update redirected links.'
    ws['J8'] = 'No priority'
    ws['K8'] = 'Keep, ignore, let go, OK and done rows need no action.'
    for r in range(5, 9):
        ws[f'J{r}'].font = K.f(10, True)
        ws[f'K{r}'].font = K.f(10)
    ws.column_dimensions['J'].width = 12
    ws.column_dimensions['K'].width = 60
    ws.freeze_panes = f'A{AP_FIRST}'
    return ws


def disavow_sheet(wb):
    ws = wb.create_sheet('Disavow Builder')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Disavow builder', 'Most sites never need this. Lines appear only for links you placed or paid for and could not remove (or spam while a manual action is open).')
    ws.column_dimensions['A'].width = 70
    ws.column_dimensions['B'].width = 3
    ws.column_dimensions['C'].width = 40
    ws.column_dimensions['D'].width = 60
    lines = f'$A${DB_FIRST}:$A${DB_FIRST + DB_N - 1}'
    n = f'COUNTIF({lines},"domain:*")'
    ws['A4'] = (f'=IF({n}=0,"Nothing to disavow. Leave the disavow tool alone.",IF({MANUAL}="Yes",IF({n}=1,"1 line",{n}&" lines")&" ready. Upload them only after real removal work, '
                f'with your reconsideration request.",IF({n}=1,"1 line",{n}&" lines")&" ready for links you placed and could not remove. Google says disavow only for a considerable number '
                f'of such links that caused or will likely cause a manual action. Decide before you upload."))')
    ws['A4'].font = K.f(11, True, '9B2C1F')
    ws['A4'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[4].height = 48
    ws['A6'] = 'COPY FROM HERE into a plain text file saved as UTF-8, with a name ending in .txt'
    ws['A6'].font = K.f(9, True, K.DEEP)
    ws['A7'] = f'="# Disavow file for "&{SITE}&", made "&TEXT({DATE},"dd mmm yyyy")&" with the Brandella Backlink Audit Kit"'
    ws['A8'] = '# Links we placed or paid for. Removal was requested first and is logged in the audit.'
    dn = la('Disavow #')
    dl = la('Disavow line')
    for k in range(1, DB_N + 1):
        r = DB_FIRST + k - 1
        ws[f'A{r}'] = f'=IFERROR(INDEX({dl},MATCH({k},{dn},0)),"")'
    for r in range(7, DB_FIRST + DB_N):
        ws[f'A{r}'].font = Font(name='Consolas', size=10)
        ws[f'A{r}'].fill = K.FORMULA_FILL
    ws['C6'] = 'GOOGLE\'S FORMAT RULES'
    ws['C6'].font = K.f(10, True, K.DEEP)
    checks = [
        ('Lines in this file (including the 2 comments)', f'={n}+2', '0'),
        ('Within the 100,000 line limit?', f'=IF({n}+2<=100000,"Yes","No: split or trim it")', '@'),
        ('Rough size in KB (limit 2,048 KB)', f'=ROUND(SUMPRODUCT(LEN({lines})+1)/1024+(LEN(A7)+LEN(A8)+2)/1024,1)', '0.0'),
        ('Same domain twice?', f'=IF(SUMPRODUCT(({lines}<>"")/COUNTIF({lines},{lines}&""))<{n},"Yes: remove duplicates","No")', '@'),
    ]
    for i, (lab, fml, fmt) in enumerate(checks):
        r = 7 + i
        ws[f'C{r}'] = lab
        ws[f'C{r}'].font = K.f(10)
        ws[f'D{r}'] = fml
        ws[f'D{r}'].fill, ws[f'D{r}'].font, ws[f'D{r}'].border, ws[f'D{r}'].number_format = K.FORMULA_FILL, K.f(10, True), K.BORDER, fmt
    notes = [
        'One URL or domain per line. A domain line starts with domain: (for example domain:spam.example).',
        'Lines that start with # are comments and Google ignores them.',
        'Text file, UTF-8 or 7-bit ASCII, name ending in .txt. Up to 100,000 lines and 2MB.',
        'One list per property. A new upload replaces the old list. Domain properties are not supported: use a URL prefix property.',
        'It can take a few weeks to take effect. Disavowed links still show in the Links report.',
        'Ask for removal first. Google says blindly adding all backlinks is not a good faith effort.',
    ]
    ws['C13'] = 'BEFORE YOU UPLOAD'
    ws['C13'].font = K.f(10, True, K.DEEP)
    for i, t in enumerate(notes):
        cc = ws.cell(row=14 + i, column=3, value=f'{i + 1}. {t}')
        cc.font = K.f(10)
        cc.alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells(start_row=14 + i, start_column=3, end_row=14 + i, end_column=4)
        ws.row_dimensions[14 + i].height = 28
    ws.freeze_panes = 'A7'
    return ws


def monthly_sheet(wb):
    ws = wb.create_sheet('Monthly Tracker')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Monthly tracker', f'One row per month from your backlink tool. Rows 5 to {4 + len(MONTHS)} are DEMO rows (illustrative). 24 months ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    head = ['Month', 'Referring domains', 'New this month', 'Lost this month', 'Net change', 'Lost share', '3 month average new', 'Flag', 'Notes']
    K.header_row(ws, 4, head, formula_cols=(5, 6, 7, 8), widths=[12, 12, 10, 10, 10, 9, 12, 52, 30])
    for i in range(MT_N):
        r = MT_FIRST + i
        if i < len(MONTHS):
            m, rd, nw, lo, nt = MONTHS[i]
            ws[f'A{r}'], ws[f'B{r}'], ws[f'C{r}'], ws[f'D{r}'] = d(m), rd, nw, lo
            if nt:
                ws[f'I{r}'] = nt
        e = f'A{r}=""'
        ws[f'E{r}'] = f'=IF(OR({e},C{r}=""),"",C{r}-D{r})'
        ws[f'F{r}'] = f'=IF(OR({e},N(B{r})=0),"",D{r}/B{r})'
        ws[f'G{r}'] = f'=IF(OR({e},{r - MT_FIRST}<3),"",AVERAGE(C{max(MT_FIRST, r - 3)}:C{r - 1}))' if r - MT_FIRST >= 3 else f'=""'
        ws[f'H{r}'] = (f'=IF(OR({e},C{r}=""),"",IF(AND(N(G{r})>0,C{r}>N(G{r})*{SPIKE}),"Spike: check the new domains (a story that spread, or spam to ignore)",'
                       f'IF(D{r}>C{r},"Lost more than you gained: check Lost rows and dead target pages","OK")))')
    K.style_body(ws, MT_FIRST, MT_FIRST + MT_N - 1, len(head), formula_cols=(5, 6, 7, 8), number_formats={1: 'mmm yyyy', 2: '#,##0', 3: '0', 4: '0', 5: '0', 6: '0.0%', 7: '0.0'}, wrap_cols=(8, 9))
    t = f'H{MT_FIRST}:H{MT_FIRST + MT_N - 1}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(H{MT_FIRST},5)="Spike"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(H{MT_FIRST},4)="Lost"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'A5'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


AN_T = 22


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGH', [50, 12, 3, 40, 10, 10, 10, 3]):
        ws.column_dimensions[col].width = w
    st, rel = la('K'), la('F')
    live = f'COUNTIF({st},"Live")'
    kpis = [
        ('Referring domains audited', f'=COUNTIF({la("A")},"?*")', '0'),
        ('Live', f'={live}', '0'),
        ('Lost', f'=COUNTIF({st},"Lost")', '0'),
        ('Not checked yet', f'=COUNTIF({st},"Not checked")', '0'),
        ('Live links that are followed (no rel value)', f'=IFERROR(COUNTIFS({st},"Live",{rel},"Follow")/{live},"")', '0%'),
        ('Average Quality Score of live links', f'=IFERROR(AVERAGEIF({st},"Live",{la("Quality Score (0 to 100)")}),"")', '0'),
        ('Strong live links', f'=COUNTIF({la("Verdict")},"Keep: strong*")', '0'),
        ('Likely spam you did not create (ignored)', f'=COUNTIF({la("Verdict")},"Ignore*")', '0'),
        ('Links you placed that still need fixing', f'=COUNTIF({la("Verdict")},"Fix:*")+COUNTIF({la("Verdict")},"Waiting*")', '0'),
        ('Disavow lines', f'=COUNTIF({la("Disavow line")},"domain:*")', '0'),
        ('Live links pointing to dead pages (404 or 410)', f'=COUNTIF({la("Verdict")},"Reclaim: 301*")', '0'),
        ('Lost links worth reclaiming', f'=COUNTIF({la("Verdict")},"Reclaim: ask*")', '0'),
        ('Exact match anchors, share of live links', f'=IFERROR(COUNTIFS({st},"Live",{la("Anchor type")},"Exact match keyword")/{live},"")', '0%'),
        ('Anchor check', f'=IF(B17="","",IF(B17>{EXACTMAX},"Look closer: exact match share is above "&TEXT({EXACTMAX},"0%"),"OK"))', '@'),
        ('Manual action for unnatural links open?', f'={MANUAL}', '@'),
        ('Actions with priority 1', f'=COUNTIF({la("Priority (1 = first)")},1)', '0'),
        ('Data checks to fix', f'=COUNTIFS({la("A")},"?*",{la("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right', wrap_text=True)
    ws.row_dimensions[18].height = 30
    ws['D4'] = 'VERDICTS'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Verdict', 'Domains'])
    for i, (pat, lab) in enumerate(VERDICTS):
        r = 6 + i
        ws.cell(row=r, column=4, value=lab)
        ws.cell(row=r, column=5, value=f'=COUNTIF({la("Verdict")},"{pat}")')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=AN_T - 1, column=4, value='ANCHOR MIX (live links)').font = K.f(10, True, K.DEEP)
    head_cells(ws, AN_T, 4, ['Anchor type', 'Live', 'Share', 'Followed'])
    for i, a in enumerate(ANCHORS):
        r = AN_T + 1 + i
        ws.cell(row=r, column=4, value=a)
        ws.cell(row=r, column=5, value=f'=COUNTIFS({la("Anchor type")},D{r},{st},"Live")')
        ws.cell(row=r, column=6, value=f'=IFERROR(E{r}/{live},"")').number_format = '0%'
        ws.cell(row=r, column=7, value=f'=COUNTIFS({la("Anchor type")},D{r},{st},"Live",{rel},"Follow")')
        for cc in range(4, 8):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    rr = AN_T + len(ANCHORS) + 2
    ws.cell(row=rr, column=4, value='LINK REL MIX (live links)').font = K.f(10, True, K.DEEP)
    head_cells(ws, rr + 1, 4, ['Link rel', 'Live', 'Share'])
    for i, rv in enumerate(RELS):
        r = rr + 2 + i
        ws.cell(row=r, column=4, value=rv)
        ws.cell(row=r, column=5, value=f'=COUNTIFS({rel},D{r},{st},"Live")')
        ws.cell(row=r, column=6, value=f'=IFERROR(E{r}/{live},"")').number_format = '0%'
        for cc in range(4, 7):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Verdicts'
    ch.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + len(VERDICTS)), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + len(VERDICTS)))
    ch.legend = None
    ch.height, ch.width = 9, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'I4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Anchor mix of live links'
    ch2.add_data(Reference(ws, min_col=5, min_row=AN_T + 1, max_row=AN_T + len(ANCHORS)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=AN_T + 1, max_row=AN_T + len(ANCHORS)))
    ch2.legend = None
    ch2.height, ch2.width = 7, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'I23')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    audit_sheet(wb)
    pages_sheet(wb)
    action_sheet(wb)
    disavow_sheet(wb)
    monthly_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Crumbly, every referring site, page, .example URL, score, date and monthly number in the demo are fictional and illustrative.', ''),
        ('When to disavow', 'Google: most sites will not need the disavow tool. Disavow only if you have a considerable number of spammy, artificial or '
                            'low quality links pointing to your site AND they have caused, or likely will cause, a manual action. Remove links first.',
         'https://support.google.com/webmasters/answer/2648487'),
        ('Toxic scores', 'John Mueller of Google, April 2025: "internally we don\'t have a notion of toxic backlinks", and the disavow tool is "not a part of '
                         'normal site maintenance". Third party toxic scores are tool estimates, not Google signals.',
         'https://www.searchenginejournal.com/google-says-disavow-tool-not-part-of-normal-site-maintenance/543861'),
        ('Links report limits', 'Search Console tables show up to 1,000 rows, the report is a sample, and the export gives up to 100,000 rows of latest or '
                                'sample links. It does not say whether a link is nofollow.', 'https://support.google.com/webmasters/answer/9049606'),
        ('Assumptions', 'The Quality Score weights, the spam signal points, the spam threshold, the 30 day removal wait, full marks for authority and traffic, '
                        'the strong and reclaim thresholds, the 10% exact match check and the spike multiple are assumptions of this kit. Tune them on Settings.', ''),
    ])
    K.start_here(
        wb, 'Backlink Audit Kit',
        [
            'This workbook audits the sites that link to you the way Google describes it: keep good links, ignore spam you did not create, fix or remove '
            'links you placed, disavow only what you could not remove, and win back lost links and links to dead pages.',
            f'A worked demo for a fictional baking shop ({len(LINKS)} referring domains, {len(PAGES)} target pages, 6 months of history) shows every score, '
            'verdict, action and disavow line working. Replace it with your own export.',
        ],
        [
            ('Link Audit', 'One row per referring domain, 500 rows ready. Root domain, anchor type, spam points, Quality Score, verdict, priority, next date and disavow line.'),
            ('Target Pages', 'Your linked pages with live, followed, lost and strong link counts and the fix for each.'),
            ('Action Plan', 'The top 60 actions, sorted by priority and Quality Score automatically.'),
            ('Disavow Builder', 'A ready to copy disavow file with Google\'s format limits checked. Usually empty, and that is good.'),
            ('Monthly Tracker', 'Referring domains gained and lost each month, with spike and loss flags.'),
            ('Dashboard', '17 key numbers, verdicts, anchor mix, link rel mix and two charts.'),
            ('Settings', 'Your rules, Quality Score weights, spam signal points, anchor lists and dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to review links, spot spam, write removal requests and report, including a 5 prompt chained workflow.'),
            ('Checklist', 'The backlink audit routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Link Audit, Target Pages and Monthly Tracker.',
            'On Settings, set Today, your brand, domain and whether Search Console shows a manual action for unnatural links.',
            'Export Top linking sites and Top linked pages from Search Console (or one backlink tool) and paste them into Link Audit and Target Pages.',
            'Open each linking page and fill the yellow columns: rel, status, relevance, how the link came and the spam signals you can see.',
            'Work the Action Plan from the top: fix links you placed, 301 redirect dead target pages, ask for strong lost links back.',
            'Leave spam you did not create alone. Use the Disavow Builder only for the lines it creates, and only after removal requests.',
            'Add a row to the Monthly Tracker each month and rerun the audit every quarter.',
        ],
        url,
    )
    order = ['Start Here', 'Link Audit', 'Target Pages', 'Action Plan', 'Disavow Builder', 'Monthly Tracker', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Link Audit', 'header_row': 4, 'rows': 13,
           'cols': [1, 11, 13, len(LA_IN) + 3, len(LA_IN) + 4, len(LA_IN) + 5],
           'formula_idx': [3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Link Audit', LA_HEAD, LA_FIRST, len(LINKS), LC)):
        print(i, row['Referring domain'], '|', row['Anchor type'], row['Spam points'], row['Quality Score (0 to 100)'], '|', row['Verdict'], '|',
              row['Priority (1 = first)'], row['Next date'], row['Disavow line'], row['Disavow #'], '|', row['Data check'])
    t = wb['Target Pages']
    for r in range(TP_FIRST, TP_FIRST + len(PAGES)):
        print([t.cell(row=r, column=c).value for c in range(1, 11)])
    a = wb['Action Plan']
    for r in range(AP_FIRST, AP_FIRST + 12):
        print([a.cell(row=r, column=c).value for c in range(1, 6)])
    db = wb['Disavow Builder']
    print(db['A4'].value, [db[f'A{r}'].value for r in range(7, 13)], [db[f'D{r}'].value for r in range(7, 11)])
    m = wb['Monthly Tracker']
    print([[m.cell(row=r, column=c).value for c in range(5, 9)] for r in range(MT_FIRST, MT_FIRST + 6)])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)})
    print([(dsh.cell(row=r, column=4).value, dsh.cell(row=r, column=5).value) for r in range(6, 6 + len(VERDICTS))])
    print([[dsh.cell(row=r, column=c).value for c in range(4, 8)] for r in range(AN_T + 1, AN_T + 1 + len(ANCHORS))])


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, 'Link Audit', LA_HEAD, LA_FIRST, len(LINKS), LC)
    v = {}
    for row in rows:
        v.setdefault(row['Referring domain'], row)
    dup = 'Same domain on another row: keep one row per domain'
    for i, row in enumerate(rows):
        want = dup if row['Referring domain'] == 'bakingworld.example' else 'OK'
        assert row['Data check'] == want, (i, row['Data check'])
    exp = {
        'bakingworld.example': (100, 'Keep: strong link. Build the relationship'),
        'homebakerblog.example': (78, 'Keep: strong link. Build the relationship'),
        'cakeforum.example': (64, 'Keep: normal link'),
        'cheaplinks4u.example': (24, 'Ignore: Google says it ignores links like this. No action'),
        'guestpostnet-a.example': (37, 'Disavow: you tried and could not remove it'),
        'guestpostnet-b.example': (None, 'Waiting for removal until 20 Dec 2026'),
        'partnerrecipes.example': (None, 'OK: paid or placed link is qualified'),
        'foodiegiftguide.example': (None, 'Fix: ask them to remove it or add rel sponsored'),
        'pastrychefnews.example': (100, 'Reclaim: ask for the link back'),
        'randomblog.example': (41, 'Let it go: low value lost link'),
        'dessertdaily.example': (None, 'Reclaim: 301 redirect the dead target page'),
        'kitchenreview.example': (None, 'Optional: ask them to update the link to the final URL'),
        'citynews.example': (74, 'Keep: strong link. Build the relationship'),
        'freethemes.example': (None, 'Ignore: Google says it ignores links like this. No action'),
        'newfind.example': (None, 'Check the link: open the page and set the status'),
        'swappartner.example': (None, 'Done: removed. Recheck that it is gone'),
    }
    for dom, (q, vd) in exp.items():
        if q is not None:
            assert v[dom]['Quality Score (0 to 100)'] == q, (dom, v[dom]['Quality Score (0 to 100)'])
        assert v[dom]['Verdict'] == vd, (dom, v[dom]['Verdict'])
    assert v['cheaplinks4u.example']['Spam points'] == 6 and v['cheaplinks4u.example']['Anchor type'] == 'Exact match keyword'
    assert v['glutenfreehub.example']['Anchor type'] == 'Generic' and v['cakeforum.example']['Anchor type'] == 'URL'
    assert v['guestpostnet-a.example']['Disavow line'] == 'domain:guestpostnet-a.example'
    ap = wb['Action Plan']
    top = [(ap[f'B{r}'].value, ap[f'C{r}'].value) for r in range(AP_FIRST, AP_FIRST + 7)]
    assert top[0] == (1, 'foodiegiftguide.example') and top[1] == (1, 'guestpostnet-a.example') and top[2] == (2, 'pastrychefnews.example'), top
    assert top[3] == (2, 'dessertdaily.example'), top
    db = wb['Disavow Builder']
    assert db['A9'].value == 'domain:guestpostnet-a.example' and db['A10'].value in ('', None) and db['D7'].value == 3, (db['A9'].value, db['A10'].value, db['D7'].value)
    assert db['A4'].value.startswith('1 line ready for links you placed'), db['A4'].value
    tp = wb['Target Pages']
    assert tp['J9'].value == '301 redirect it to the closest live page: 1 live link points here', tp['J9'].value
    assert tp['D5'].value == 12 and tp['E5'].value == 9, (tp['D5'].value, tp['E5'].value)
    mt = wb['Monthly Tracker']
    assert mt['H9'].value.startswith('Spike') and mt['H10'].value.startswith('Lost more'), (mt['H9'].value, mt['H10'].value)
    assert mt['G9'].value == 7, mt['G9'].value
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 22)}
    assert kk['Referring domains audited'] == 21 and kk['Live'] == 18 and kk['Lost'] == 2 and kk['Disavow lines'] == 1, kk
    assert kk['Likely spam you did not create (ignored)'] == 4 and kk['Links you placed that still need fixing'] == 2, kk
    assert kk['Strong live links'] == 5 and kk['Anchor check'] == 'Look closer: exact match share is above 10%'
    assert kk['Data checks to fix'] == 2 and kk['Manual action for unnatural links open?'] == 'No', kk
    assert wb[S]['E10'].value == 100
    return rows
