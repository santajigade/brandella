"""Link Building Kit workbook (asset 27).

Prospects (500 rows): one row per page you could earn a link from. The sheet finds the root domain, scores the
prospect 0 to 100 (topic relevance, authority, traffic, ease of the link type, fit of the asset you pitch), skips sites
that sell links, picks the email template, works out the next action and its date from the pitch, follow up and reply
dates, and checks live links (rel value, paid or swapped links, keyword rich anchors in guest posts, recheck dates).
Link Gap (300 rows): domains that link to competitors but not to you, with a gap label and whether they are prospects.
Linkable Assets: what you pitch, with an asset score, a verdict and its track record.
Templates: 8 outreach emails. Outreach Plan: 12 weeks of pitches against a weekly target. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

PS_FIRST, PS_LAST = 5, 504     # Prospects (500 rows)
GP_FIRST, GP_LAST = 5, 304     # Link Gap (300 rows)
AS_FIRST, AS_LAST = 5, 29      # Linkable Assets (25 rows)
WK_FIRST, WK_N = 5, 12         # Outreach Plan weeks
S = 'Settings'
PSS, GPS, ASS, TPS, WKS = 'Prospects', "'Link Gap'", "'Linkable Assets'", 'Templates', "'Outreach Plan'"

RULES = [
    ('Your brand name', 'ShiftPal', '@'),
    ('Your website domain (no https, no www)', 'shiftpal.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 3), 'dd mmm yyyy'),
    ('Send the follow up this many days after the pitch', 5, '0'),
    ('Close as No reply this many days after the follow up', 7, '0'),
    ('Recheck live links every this many days', 90, '0'),
    ('Authority score that earns full marks (any tool, 0 to 100)', 60, '0'),
    ('Organic traffic a month that earns full marks', 20000, '#,##0'),
    ('Assets not updated for this many days lose 20 points', 365, '0'),
    ('Tier A when the Prospect Score is at least', 70, '0'),
    ('Tier B when at least', 50, '0'),
    ('Tier C when at least (below = Skip)', 35, '0'),
    ('Pitches planned per week', 3, '0'),
    ('Competitor 1', 'RotaRight', '@'),
    ('Competitor 2', 'CrewClock', '@'),
    ('Competitor 3', 'TimeSheetHQ', '@'),
]
(BRAND, SITE, DATE, FU, CLOSE, RECHK, AFULL, TFULL, STALE, T_A, T_B, T_C, PLAN, COMP1, COMP2, COMP3) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [('Topic relevance', 35), ('Authority', 20), ('Organic traffic', 10), ('Ease of the link type', 20), ('Asset fit', 15)]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
TYPES = [
    # type, ease 1 to 5, template, what usually works
    ('Resource page', 4, 'T1', 'A genuinely useful free tool, template or guide that fills a gap on their list'),
    ('Broken link', 4, 'T2', 'Point out the dead link and offer your page as a working replacement'),
    ('Unlinked mention', 5, 'T3', 'Thank them for the mention and ask for a link that helps their readers'),
    ('Guest article', 2, 'T4', 'Original expertise for their audience, with a brand or descriptive link'),
    ('Journalist or expert quote', 3, 'T5', 'Fresh data or a quotable expert view, sent before their deadline'),
    ('Partner or supplier', 5, 'T6', 'A real business relationship: integration, customer or supplier page'),
    ('Industry association', 3, 'T6', 'Member resources, sponsorships (qualified) or data for members'),
    ('Podcast or interview', 3, 'T7', 'A specific story or data point their listeners have not heard'),
]
TY_F = 15
TY_L = TY_F + len(TYPES) + 3
TY_N, TY_E, TY_T, TY_W = (f'{S}!${c}${TY_F}:${c}${TY_L}' for c in 'HIJK')
ATYPES = [('Data study', 85), ('Free tool', 85), ('Calculator', 80), ('Template', 70), ('Expert roundup', 65), ('Guide', 55), ('Product page', 30)]
AT_F = 30
AT_L = AT_F + len(ATYPES) + 2
AT_N, AT_S = f'{S}!$H${AT_F}:$H${AT_L}', f'{S}!$I${AT_F}:$I${AT_L}'
STATUSES = ['Not contacted', 'Pitched', 'Followed up', 'Replied', 'Negotiating', 'Link live', 'Declined', 'No reply']
CONTACTED = STATUSES[1:]
RELS = ['Follow', 'nofollow', 'sponsored', 'ugc']
MONEY = ['staff scheduling software', 'employee scheduling app', 'rota software', 'shift planner app', 'restaurant scheduling software']
BRANDS = ['shiftpal', 'shift pal']
GENERIC = ['click here', 'here', 'read more', 'this', 'website', 'link', 'this site']
MK_RNG, BR_RNG, GN_RNG = f'{S}!$R$5:$R$16', f'{S}!$S$5:$S$10', f'{S}!$T$5:$T$14'

# Demo: ShiftPal, a fictional staff scheduling app for restaurants and cafes (shiftpal.example). All data is illustrative.
U = 'https://shiftpal.example/'
ASSETS = [
    # asset, url, type, unique data or tool, last updated, who would link, notes
    ('Restaurant Staffing Report 2026', U + 'research/restaurant-staffing-2026/', 'Data study', 'Yes', '2026-10-15', 'Hospitality trade news, associations, HR writers', 'Survey of 600 fictional venues'),
    ('Free shift schedule template', U + 'templates/shift-schedule/', 'Template', 'Yes', '2026-06-01', 'Resource pages for cafe and restaurant owners', 'Excel and Google Sheets'),
    ('Overtime cost calculator', U + 'tools/overtime-calculator/', 'Calculator', 'Yes', '2026-09-01', 'Payroll and kitchen management blogs', ''),
    ('Guide to rota planning', U + 'blog/rota-planning-guide/', 'Guide', 'No', '2025-08-10', 'Small business blogs', 'Needs fresh examples'),
    ('ShiftPal features page', U + 'features/', 'Product page', 'No', '2026-11-01', 'Review sites, partners', ''),
]
A1, A2, A3, A4, A5 = (a[0] for a in ASSETS)
PROS = [
    # url, site, type, relevance, authority, traffic, asset, contact, email, sells links, unrelated links, status, pitched, followed up, replied, live, anchor, rel, payment, notes
    ('https://hospitalitytoolkit.example/resources/staffing-tools/', 'Hospitality Toolkit', 'Resource page', 5, 48, 12000, A2, 'Priya', 'priya@hospitalitytoolkit.example', 'No', 'No',
     'Link live', '2026-11-02', None, '2026-11-04', '2026-11-10', 'free shift schedule template', 'Follow', 'No', ''),
    ('https://cafeownersclub.example/blog/rota-tips/', 'Cafe Owners Club', 'Broken link', 4, 35, 6000, A3, 'Marco', 'marco@cafeownersclub.example', 'No', 'No',
     'Pitched', '2026-11-26', None, None, None, None, None, None, 'Links to a dead overtime calculator'),
    ('https://restaurantnews.example/staffing-shortage-2026/', 'Restaurant News Daily', 'Journalist or expert quote', 5, 72, 90000, A1, 'Ananya', 'ananya@restaurantnews.example', 'No', 'No',
     'Replied', '2026-11-24', None, '2026-11-27', None, None, None, None, 'Wants the survey method'),
    ('https://smallbizplaybook.example/shift-planning/', 'Small Biz Playbook', 'Guest article', 4, 40, 15000, A1, 'Tom', 'tom@smallbizplaybook.example', 'No', 'No',
     'Link live', '2026-10-05', '2026-10-10', '2026-10-12', '2026-11-15', 'staff scheduling software', 'Follow', 'No', 'Editor chose the anchor'),
    ('https://hrtoolsreview.example/write-for-us/', 'HR Tools Review', 'Guest article', 4, 52, 25000, A1, 'Sales team', 'sales@hrtoolsreview.example', 'Yes', 'Yes',
     'Not contacted', None, None, None, None, None, None, None, 'Price list for dofollow posts'),
    ('https://kitchenmanager.example/news/best-scheduling-apps/', 'Kitchen Manager', 'Unlinked mention', 5, 30, 4000, A5, 'Leah', 'leah@kitchenmanager.example', 'No', 'No',
     'Link live', '2026-08-12', None, '2026-08-14', '2026-08-20', 'ShiftPal', 'Follow', 'No', ''),
    ('https://posintegrations.example/partners/', 'POS Integrations', 'Partner or supplier', 4, 55, 20000, A5, 'Dev', 'dev@posintegrations.example', 'No', 'No',
     'Negotiating', '2026-11-20', None, '2026-11-21', None, None, None, 'Yes', 'Asked for a link swap'),
    ('https://hospitalityassociation.example/members/resources/', 'Hospitality Association', 'Industry association', 4, 62, 9000, A1, 'Office', 'office@hospitalityassociation.example', 'No', 'No',
     'Followed up', '2026-11-18', '2026-11-24', None, None, None, None, None, ''),
    ('https://restaurantgrowthpodcast.example/guests/', 'Restaurant Growth Podcast', 'Podcast or interview', 3, 25, 2500, A1, 'Sam', 'sam@restaurantgrowthpodcast.example', 'No', 'No',
     'Not contacted', None, None, None, None, None, None, None, ''),
    ('https://foodtruckhub.example/resources/', 'Food Truck Hub', 'Resource page', 4, 22, 1800, A2, 'Kim', 'kim@foodtruckhub.example', 'No', 'No',
     'Declined', '2026-11-10', None, '2026-11-12', None, None, None, None, 'Only lists free tools without sign up'),
    ('https://barmanagement.example/tools/', 'Bar Management', 'Broken link', 5, 38, 7000, A3, 'Rhys', 'rhys@barmanagement.example', 'No', 'No',
     'Followed up', '2026-11-25', '2026-11-30', None, None, None, None, None, ''),
    ('https://randomguestposts.example/write-for-us/', 'Random Guest Posts', 'Guest article', 1, 15, 300, A4, 'Admin', 'admin@randomguestposts.example', 'No', 'Yes',
     'Not contacted', None, None, None, None, None, None, None, 'Casino and crypto links everywhere'),
    ('https://hospitalitytoolkit.example/resources/templates/', 'Hospitality Toolkit', 'Resource page', 5, 48, 12000, A2, 'Priya', 'priya@hospitalitytoolkit.example', 'No', 'No',
     'Not contacted', None, None, None, None, None, None, None, 'Second page on the same site'),
    ('https://hoteltrade.example/news/', 'Hotel Trade Weekly', 'Journalist or expert quote', 4, 65, 40000, A1, 'Grace', 'grace@hoteltrade.example', 'No', 'No',
     'Pitched', '2026-11-30', None, None, None, None, None, None, ''),
    ('https://saasreviews.example/shiftpal-review/', 'SaaS Reviews', 'Unlinked mention', 5, 45, 11000, A5, 'Owen', 'owen@saasreviews.example', 'No', 'No',
     'Link live', '2026-11-14', None, '2026-11-16', '2026-11-20', 'shiftpal.example', 'nofollow', 'No', ''),
    ('https://cheflife.example/gift-guide-2026/', 'Chef Life', 'Partner or supplier', 3, 42, 14000, A5, 'Ads desk', 'ads@cheflife.example', 'No', 'No',
     'Link live', '2026-11-01', None, '2026-11-02', '2026-11-25', 'ShiftPal scheduling app', 'sponsored', 'Yes', 'Paid placement, clearly marked'),
    ('https://coffeeshopowners.example/resources/', 'Coffee Shop Owners', 'Resource page', 4, 28, 3000, A2, None, None, 'No', 'No',
     'Not contacted', None, None, None, None, None, None, None, ''),
    ('https://localbizjournal.example/news/', 'Local Biz Journal', 'Journalist or expert quote', 3, 50, 18000, A1, 'Nina', 'nina@localbizjournal.example', 'No', 'No',
     'No reply', '2026-10-20', '2026-10-25', None, None, None, None, None, ''),
    ('https://diningops.example/guides/labour-costs/', 'Dining Ops', 'Broken link', 5, 36, 8000, A3, 'Ivy', 'ivy@diningops.example', 'No', 'No',
     'Link live', '2026-11-19', '2026-11-24', '2026-11-26', '2026-11-28', 'overtime cost calculator', 'Follow', 'No', ''),
    ('https://restaurantmarketingtips.example/contribute/', 'Restaurant Marketing Tips', 'Guest article', 4, 33, 5000, A1, 'Joy', 'joy@restaurantmarketingtips.example', 'No', 'No',
     'Not contacted', None, None, None, None, None, None, None, ''),
]
GAP = [
    # referring domain, comp1, comp2, comp3, you, authority, likely type, notes
    ('restaurantnews.example', 'Yes', 'Yes', 'No', 'No', 72, 'Journalist or expert quote', ''),
    ('staffingweekly.example', 'Yes', 'Yes', 'Yes', 'No', 58, 'Journalist or expert quote', 'Covers every rota tool launch'),
    ('hospitalitytoolkit.example', 'Yes', 'No', 'No', 'Yes', 48, 'Resource page', ''),
    ('payrollhelp.example', 'No', 'Yes', 'No', 'No', 44, 'Resource page', ''),
    ('cafecareers.example', 'Yes', 'No', 'Yes', 'No', 31, 'Resource page', 'Jobs board with a tools page'),
    ('kitchenmanager.example', 'Yes', 'Yes', 'No', 'Yes', 30, 'Unlinked mention', ''),
    ('hoteltrade.example', 'No', 'Yes', 'No', 'No', 65, 'Journalist or expert quote', ''),
    ('saasdirectory.example', 'Yes', 'Yes', 'Yes', 'No', 20, 'Resource page', 'Paid directory'),
    ('chefsforum.example', 'No', 'No', 'No', 'No', 26, 'Unlinked mention', 'Mentions us in a thread'),
    ('foodservicepodcast.example', 'Yes', 'No', 'No', 'No', 18, 'Podcast or interview', 'Interviewed RotaRight founder'),
]
TEMPLATES = [
    ('T1', 'Resource page', 'Resource pages that list tools, templates or guides',
     'A free [asset type] for your [page title] list',
     'Hi [first name],\n\nI was reading your [page title] page and found [specific resource they list] really useful for [audience].\n\n'
     'We made a free [asset name] that [one line on what it does], with no sign up: [URL]. It covers [gap on their list], which none of the '
     'current links do.\n\nIf you think it helps your readers, it might be a good fit for the list. Either way, thanks for keeping the page so useful.\n\n[Your name]\n[Role], [Company]'),
    ('T2', 'Broken link', 'Pages that link to a dead page on your topic',
     'A broken link on your [page title] page',
     'Hi [first name],\n\nQuick heads up: on your [page title] page, the link to [dead resource name] ([dead URL]) now returns an error.\n\n'
     'If you want a working replacement, our [asset name] covers the same thing and is kept up to date: [URL]. No problem at all if you '
     'prefer another source. I just thought you would want to know about the broken link.\n\n[Your name]\n[Role], [Company]'),
    ('T3', 'Unlinked mention', 'Pages that name your brand without a link',
     'Thanks for mentioning [brand] in [article title]',
     'Hi [first name],\n\nThank you for including [brand] in [article title]. [One specific line about what they got right].\n\n'
     'Would you consider linking the mention to [URL]? It would save readers a search and take them straight to [what they get there]. '
     'If anything in the article about us needs updating, I am happy to send the latest details.\n\n[Your name]\n[Role], [Company]'),
    ('T4', 'Guest article', 'Sites that publish expert contributions in your field',
     'Article idea for [site]: [working title]',
     'Hi [first name],\n\nI read [recent article they published] and noticed your readers ask a lot about [topic].\n\n'
     'I would like to write an original piece for [site]: [working title]. It would cover [3 short points] with [first hand data or examples you have].\n\n'
     'I have written about this for [1 or 2 relevant links]. I would only link to our site where it genuinely helps the reader, using our brand name. '
     'Happy to follow your guidelines.\n\n[Your name]\n[Role], [Company]'),
    ('T5', 'Journalist or expert quote', 'Reporters and editors covering your topic',
     'Data for your story on [topic]: [one line finding]',
     'Hi [first name],\n\nI saw your piece on [their recent story]. In case it helps a follow up: our [asset name] found [one clear finding with the number].\n\n'
     'Method: [sample, dates, how it was collected]. Full data and charts: [URL]. [Expert name, title] is available for a short quote before [deadline].\n\n'
     'Thanks for your time.\n\n[Your name]\n[Role], [Company]'),
    ('T6', 'Partner, supplier or association', 'Businesses and associations you really work with',
     'Adding [brand] to your [partners or members] page',
     'Hi [first name],\n\nWe have [worked with you, integrated with you or been members] since [date]. I noticed your [partners, customers or member resources] '
     'page lists [examples], but not [brand].\n\nCould you add us, with a short description and a link to [URL]? Here is a 40 word description and our logo: [text and link]. '
     'If you list partners in return, we are happy to do the same where it is genuinely useful to our users.\n\n[Your name]\n[Role], [Company]'),
    ('T7', 'Podcast or interview', 'Shows and interview series for your audience',
     'Guest idea for [show]: [specific story or data point]',
     'Hi [first name],\n\nI enjoyed your episode with [guest] on [topic], especially [specific moment].\n\n'
     'I could share [specific story or data point your listeners have not heard], plus practical steps for [audience]. A few talking points: [3 points].\n\n'
     'Here is a short bio and past interviews: [link]. Happy to work around your schedule.\n\n[Your name]\n[Role], [Company]'),
    ('T8', 'Follow up (send once)', 'Every pitch with no reply after the follow up wait on Settings',
     'Re: [original subject]',
     'Hi [first name],\n\nJust bringing this to the top of your inbox in case it got buried. [One new line: a fresh detail, data point or reason it helps now].\n\n'
     'If it is not a fit, no worries at all and I will not send more emails about it.\n\n[Your name]'),
]

PS_IN = ['Page URL', 'Site name', 'Prospect type', 'Topic relevance (1 to 5)', 'Authority (0 to 100)', 'Organic traffic a month', 'Asset to pitch',
         'Contact name', 'Contact email', 'Sells links?', 'Mostly unrelated outbound links?', 'Status', 'Pitched on', 'Followed up on', 'Replied on',
         'Link live on', 'Anchor text', 'Link rel', 'Any payment, gift or swap?', 'Notes']
PS_FH = ['Root domain', 'Ease (1 to 5)', 'Asset score', 'Prospect Score (0 to 100)', 'Tier', 'Template', 'Days to reply', 'Anchor type', 'Link check',
         'Next action', 'Next date', 'Data check']
PS_HEAD = PS_IN + PS_FH
PC = {h: L(i + 1) for i, h in enumerate(PS_HEAD)}
PS_F = tuple(range(len(PS_IN) + 1, len(PS_HEAD) + 1))

GP_IN = ['Referring domain', 'Links to competitor 1', 'Links to competitor 2', 'Links to competitor 3', 'Links to you', 'Authority (0 to 100)', 'Likely prospect type', 'Notes']
GP_FH = ['Competitors linked', 'Gap', 'Already a prospect?', 'Gap score (0 to 100)', 'Next step']
GP_HEAD = GP_IN + GP_FH
GC = {h: L(i + 1) for i, h in enumerate(GP_HEAD)}
GP_F = tuple(range(len(GP_IN) + 1, len(GP_HEAD) + 1))

AS_IN = ['Asset', 'URL', 'Asset type', 'Unique data, tool or method?', 'Last updated', 'Who would link to it', 'Notes']
AS_FH = ['Base score', 'Asset score (0 to 100)', 'Verdict', 'Prospects pitched', 'Links live', 'Win rate', 'Data check']
AS_HEAD = AS_IN + AS_FH
AC = {h: L(i + 1) for i, h in enumerate(AS_HEAD)}
AS_F = tuple(range(len(AS_IN) + 1, len(AS_HEAD) + 1))


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def ps(h):
    return rng(PSS, PC.get(h, h), PS_FIRST, PS_LAST)


def gp(h):
    return rng(GPS, GC.get(h, h), GP_FIRST, GP_LAST)


def asr(h):
    return rng(ASS, AC.get(h, h), AS_FIRST, AS_LAST)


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
    K.title_block(ws, 'Settings', 'Your rules, score weights, prospect types, asset types and lists. Change a blue value and every score updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRST', [54, 18, 3, 24, 9, 3, 3, 28, 11, 10, 62, 3, 16, 12, 3, 3, 3, 30, 14, 14]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A23'] = ('Prospect Score = relevance weight x relevance / 5 + authority weight x authority / full marks (up to 1) + traffic weight x traffic / full '
                 'marks (up to 1) + ease weight x ease of the prospect type / 5 + asset weight x asset score / 100, halved when the site mostly links to '
                 'unrelated sites, and 0 when it sells links. Authority can be any tool\'s 0 to 100 site score; use the same tool for every row. Every weight, '
                 'ease, base score, wait and threshold here is an assumption for you to change. Google does not publish link value weights. Its spam '
                 'policies treat buying or selling links that pass ranking credit, excessive link exchanges and keyword rich anchors in guest posts as link spam.')
    ws['A23'].font = K.f(9, False, '777777', True)
    ws['A23'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A23:B38')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'PROSPECT SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D10'], ws['E10'] = 'Total', '=SUM(E5:E9)'
    ws['E10'].fill, ws['E10'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=TY_F - 2, column=8, value='PROSPECT TYPES (ease and template are assumptions: edit them)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Prospect type', 'Ease (1 to 5)', 'Template', 'What usually earns the link']):
        ws.cell(row=TY_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i in range(TY_L - TY_F + 1):
        r = TY_F + i
        n, e, t, w = TYPES[i] if i < len(TYPES) else (None, None, None, None)
        cell(r, 8, n)
        cell(r, 9, e, True, '0')
        cell(r, 10, t)
        cell(r, 11, w)
    ws.cell(row=AT_F - 2, column=8, value='ASSET TYPES (base scores are assumptions)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Asset type', 'Base score']):
        ws.cell(row=AT_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i in range(AT_L - AT_F + 1):
        r = AT_F + i
        n, b = ATYPES[i] if i < len(ATYPES) else (None, None)
        cell(r, 8, n)
        cell(r, 9, b, True, '0')
    ws['M3'] = 'LISTS (used by the dropdowns)'
    ws['M3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('M', 'Status', STATUSES, 8), ('N', 'Link rel', RELS, 4)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(n):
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


def prospects_sheet(wb):
    ws = wb.create_sheet(PSS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Prospects', f'One row per page you could earn a link from. Rows 5 to {4 + len(PROS)} are DEMO rows for ShiftPal, a fictional app (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Add each page with its type, relevance, authority and traffic from one tool, the asset you will pitch and the contact. Update the status and dates '
                'as you go. The grey columns score the prospect, pick the template and tell you what to do next and when.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [36, 18, 16, 9, 9, 10, 22, 11, 26, 8, 10, 12, 11, 11, 11, 11, 22, 10, 10, 24,
              22, 7, 8, 10, 14, 8, 8, 14, 34, 34, 12, 28]
    K.header_row(ws, 4, PS_HEAD, formula_cols=PS_F, widths=widths)
    c = PC
    for r in range(PS_FIRST, PS_LAST + 1):
        i = r - PS_FIRST
        if i < len(PROS):
            row = list(PROS[i])
            for k in (12, 13, 14, 15):
                row[k] = d(row[k])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        tm = f'MATCH(C{r},{TY_N},0)'
        f = {}
        f['Root domain'] = f'=IF({e},"",{root(f"A{r}")})'
        f['Ease (1 to 5)'] = f'=IF({e},"",IFERROR(INDEX({TY_E},{tm})+0,0))'
        f['Asset score'] = f'=IF(OR({e},G{r}=""),0,IFERROR(INDEX({asr("Asset score (0 to 100)")},MATCH(G{r},{asr("A")},0))+0,0))'
        raw = (f'{FW[0]}*N(D{r})/5+{FW[1]}*MIN(1,N(E{r})/{AFULL})+{FW[2]}*MIN(1,N(F{r})/{TFULL})+{FW[3]}*{g("Ease (1 to 5)")}/5'
               f'+{FW[4]}*{g("Asset score")}/100')
        f['Prospect Score (0 to 100)'] = f'=IF({e},"",IF(J{r}="Yes",0,ROUND(({raw})*IF(K{r}="Yes",0.5,1),0)))'
        sc = g('Prospect Score (0 to 100)')
        f['Tier'] = f'=IF({e},"",IF(J{r}="Yes","Skip: sells links",IF({sc}>={T_A},"A",IF({sc}>={T_B},"B",IF({sc}>={T_C},"C","Skip: low fit")))))'
        f['Template'] = f'=IF({e},"",IFERROR(INDEX({TY_T},{tm}),""))'
        f['Days to reply'] = f'=IF(OR({e},M{r}="",O{r}=""),"",O{r}-M{r})'
        f['Anchor type'] = (f'=IF(OR({e},TRIM(Q{r})=""),"",IF({any_in(BR_RNG, f"Q{r}")}>0,IF(ISNUMBER(SEARCH({SITE},Q{r})),"URL","Branded"),'
                            f'IF(OR(ISNUMBER(SEARCH("http",Q{r})),ISNUMBER(SEARCH("www.",Q{r}))),"URL",IF({eq_any(MK_RNG, f"Q{r}")}>0,"Exact match keyword",'
                            f'IF({eq_any(GN_RNG, f"Q{r}")}>0,"Generic","Descriptive")))))')
        an = g('Anchor type')
        f['Link check'] = (f'=IF(OR({e},L{r}<>"Link live"),"",IF(R{r}="","Add the rel value",IF(AND(S{r}="Yes",R{r}="Follow"),'
                           f'"Risk: paid or swapped link without rel sponsored. Ask them to add it",IF(AND({an}="Exact match keyword",C{r}="Guest article"),'
                           f'"Risk: keyword rich anchor in a guest post. Ask for your brand name",IF(P{r}="","Add the date it went live",'
                           f'IF({DATE}-P{r}>{RECHK},"Recheck now: "&({DATE}-P{r})&" days since it went live","OK: recheck by "&TEXT(P{r}+{RECHK},"dd mmm yyyy")))))))')
        tier = g('Tier')
        f['Next action'] = (f'=IF({e},"",IF(LEFT({tier},4)="Skip",IF(J{r}="Yes","Do not contact: never pay for a followed link","Skip: low fit, park it"),'
                            f'IF(L{r}="","Choose a status",IF(L{r}="Not contacted",IF(TRIM(I{r})="","Find the contact email","Send pitch "&{g("Template")}),'
                            f'IF(L{r}="Pitched",IF(M{r}="","Add the date you pitched",IF({DATE}-M{r}>={FU},"Send follow up T8 today","Follow up on "&TEXT(M{r}+{FU},"dd mmm yyyy"))),'
                            f'IF(L{r}="Followed up",IF(N{r}="","Add the follow up date",IF({DATE}-N{r}>={CLOSE},"Close it: mark No reply","Wait until "&TEXT(N{r}+{CLOSE},"dd mmm yyyy"))),'
                            f'IF(L{r}="Replied","Answer within 1 working day",IF(L{r}="Negotiating",IF(S{r}="Yes","Paid or swapped: the link must carry rel sponsored",'
                            f'"Agree the page, anchor and date"),IF(L{r}="Link live",{g("Link check")},IF(L{r}="Declined","Closed: thank them, try a new asset in 6 months",'
                            f'"Closed: no reply"))))))))))')
        f['Next date'] = (f'=IF(OR({e},LEFT({tier},4)="Skip"),"",IF(L{r}="Not contacted",{DATE},IF(AND(L{r}="Pitched",M{r}<>""),M{r}+{FU},'
                          f'IF(AND(L{r}="Followed up",N{r}<>""),N{r}+{CLOSE},IF(AND(L{r}="Replied",O{r}<>""),O{r}+1,IF(AND(L{r}="Link live",P{r}<>""),P{r}+{RECHK},""))))))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR({tm}),"Prospect type not on the Settings list",IF(OR(N(D{r})<1,N(D{r})>5),"Relevance must be 1 to 5",'
                           f'IF(COUNTIF({ps("Root domain")},{g("Root domain")})>1,"Same site on another row: pitch one page and one contact",'
                           f'IF(AND(G{r}<>"",ISERROR(MATCH(G{r},{asr("A")},0))),"Asset not on the Linkable Assets tab",'
                           f'IF(AND(L{r}<>"",L{r}<>"Not contacted",M{r}=""),"Add the date you pitched",IF(AND(N{r}<>"",N{r}<M{r}),"Follow up is before the pitch",'
                           f'IF(OR(AND(M{r}<>"",M{r}>{DATE}),AND(P{r}<>"",P{r}>{DATE})),"Date is after Today on Settings","OK"))))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PS_HEAD.index(h) + 1
    nf = {4: '0', 5: '0', 6: '#,##0', 13: 'dd mmm yyyy', 14: 'dd mmm yyyy', 15: 'dd mmm yyyy', 16: 'dd mmm yyyy',
          idx('Ease (1 to 5)'): '0', idx('Asset score'): '0', idx('Prospect Score (0 to 100)'): '0', idx('Days to reply'): '0', idx('Next date'): 'dd mmm yyyy'}
    K.style_body(ws, PS_FIRST, PS_LAST, len(PS_HEAD), formula_cols=PS_F, number_formats=nf,
                 wrap_cols=(1, 2, 7, 17, 20, idx('Tier'), idx('Link check'), idx('Next action'), idx('Data check')))
    for r in range(PS_FIRST, PS_FIRST + len(PROS)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'C{PS_FIRST}:C{PS_LAST}', TY_N, 'Prospect types from Settings.')
    K.dropdown(ws, f'D{PS_FIRST}:D{PS_LAST}', '"1,2,3,4,5"', '5 = exactly your topic, 1 = barely related.')
    K.whole_number(ws, f'E{PS_FIRST}:E{PS_LAST}', 0, 100, 'Authority is a 0 to 100 score from one tool.')
    K.dropdown(ws, f'G{PS_FIRST}:G{PS_LAST}', asr('A'), 'Assets from the Linkable Assets tab.')
    K.dropdown(ws, f'J{PS_FIRST}:K{PS_LAST}', '"Yes,No"')
    K.dropdown(ws, f'L{PS_FIRST}:L{PS_LAST}', f'{S}!$M$5:$M$12')
    K.dropdown(ws, f'R{PS_FIRST}:R{PS_LAST}', f'{S}!$N$5:$N$8', 'Check the page source: rel="nofollow", "sponsored" or "ugc", or none (Follow).')
    K.dropdown(ws, f'S{PS_FIRST}:S{PS_LAST}', '"Yes,No"', 'Yes if money, a free product, a service or a link swap was part of the deal.')
    sc = PC['Prospect Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{PS_FIRST}:{sc}{PS_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    tc = PC['Tier']
    for v, fill, fc_ in (('A', 'B7E4A0', '1F1F1F'), ('B', 'FFF4CC', '1F1F1F'), ('C', 'FCE5CD', '1F1F1F')):
        ws.conditional_formatting.add(f'{tc}{PS_FIRST}:{tc}{PS_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.conditional_formatting.add(f'{tc}{PS_FIRST}:{tc}{PS_LAST}', FormulaRule(formula=[f'LEFT({tc}{PS_FIRST},4)="Skip"'], fill=PatternFill('solid', fgColor='EEEEEE'), font=Font(name=K.FONT, color='9B2C1F')))
    lc = PC['Link check']
    ws.conditional_formatting.add(f'{lc}{PS_FIRST}:{lc}{PS_LAST}', FormulaRule(formula=[f'OR(LEFT({lc}{PS_FIRST},4)="Risk",LEFT({lc}{PS_FIRST},7)="Recheck")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{lc}{PS_FIRST}:{lc}{PS_LAST}', FormulaRule(formula=[f'LEFT({lc}{PS_FIRST},2)="OK"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    na = PC['Next action']
    for start, fill, fc_ in (('Send', 'FFF4CC', '1F1F1F'), ('Answ', 'FCE5CD', '9B2C1F'), ('Do n', 'EEEEEE', '9B2C1F'), ('Risk', 'F8D7D3', '9B2C1F'), ('Clos', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{na}{PS_FIRST}:{na}{PS_LAST}', FormulaRule(formula=[f'LEFT({na}{PS_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    sv = 'L'
    for v, fill in (('Link live', 'B7E4A0'), ('Replied', 'FCE5CD'), ('Negotiating', 'FCE5CD'), ('Declined', 'EEEEEE'), ('No reply', 'EEEEEE')):
        ws.conditional_formatting.add(f'{sv}{PS_FIRST}:{sv}{PS_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    dc = PC['Data check']
    ws.conditional_formatting.add(f'{dc}{PS_FIRST}:{dc}{PS_LAST}', FormulaRule(formula=[f'AND({dc}{PS_FIRST}<>"",{dc}{PS_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{PC["Data check"]}{PS_LAST}'
    return ws


def gap_sheet(wb):
    ws = wb.create_sheet('Link Gap')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Link gap', f'One row per referring domain from your backlink tool. Rows 5 to {4 + len(GAP)} are DEMO rows (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = f'="Export the domains that link to your competitors (on Settings: 1 = "&{COMP1}&", 2 = "&{COMP2}&", 3 = "&{COMP3}&"). Mark Yes where each one links. Strong gaps that are not yet prospects go to the Prospects tab."'
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, GP_HEAD, formula_cols=GP_F, widths=[28, 11, 11, 11, 9, 10, 24, 26, 11, 20, 11, 11, 40])
    c = GC
    for r in range(GP_FIRST, GP_LAST + 1):
        i = r - GP_FIRST
        if i < len(GAP):
            for col, v in enumerate(GAP[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Competitors linked'] = f'=IF({e},"",(B{r}="Yes")+(C{r}="Yes")+(D{r}="Yes"))'
        n = g('Competitors linked')
        f['Gap'] = f'=IF({e},"",IF(E{r}="Yes","Already links to you",IF({n}>=2,"Strong gap",IF({n}=1,"Gap","No signal"))))'
        f['Already a prospect?'] = f'=IF({e},"",IF(COUNTIF({ps("Root domain")},{root(f"A{r}")})>0,"Yes","No"))'
        f['Gap score (0 to 100)'] = f'=IF({e},"",IF(E{r}="Yes",0,ROUND({n}/3*60+MIN(40,N(F{r})/{AFULL}*40),0)))'
        f['Next step'] = (f'=IF({e},"",IF(E{r}="Yes","Keep the relationship warm",IF({n}=0,"Check the page by hand before adding",IF({g("Already a prospect?")}="Yes",'
                          f'"Already on Prospects","Add to Prospects as "&IF(G{r}="","a prospect",G{r})))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: GP_HEAD.index(h) + 1
    K.style_body(ws, GP_FIRST, GP_LAST, len(GP_HEAD), formula_cols=GP_F, number_formats={6: '0', idx('Competitors linked'): '0', idx('Gap score (0 to 100)'): '0'},
                 wrap_cols=(1, 7, 8, idx('Next step')))
    K.dropdown(ws, f'B{GP_FIRST}:E{GP_LAST}', '"Yes,No"')
    K.dropdown(ws, f'G{GP_FIRST}:G{GP_LAST}', TY_N)
    gc = GC['Gap']
    for v, fill in (('Strong gap', 'B7E4A0'), ('Gap', 'D9F2C4'), ('Already links to you', 'EEEEEE')):
        ws.conditional_formatting.add(f'{gc}{GP_FIRST}:{gc}{GP_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    sc = GC['Gap score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{GP_FIRST}:{sc}{GP_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=100, end_color='8BC34A'))
    ns = GC['Next step']
    ws.conditional_formatting.add(f'{ns}{GP_FIRST}:{ns}{GP_LAST}', FormulaRule(formula=[f'LEFT({ns}{GP_FIRST},3)="Add"'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{GC["Next step"]}{GP_LAST}'
    return ws


def assets_sheet(wb):
    ws = wb.create_sheet('Linkable Assets')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Linkable assets', f'One row per page you can pitch. Rows 5 to {4 + len(ASSETS)} are DEMO rows (illustrative). 25 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('People link to pages that help their readers: original data, free tools, calculators, templates. The score starts from the asset type, adds 10 for '
                'unique data, a tool or a method, and takes off 20 when the page is stale. Pitch only assets marked Ready to pitch.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, AS_HEAD, formula_cols=AS_F, widths=[30, 40, 14, 12, 11, 36, 24, 8, 10, 30, 10, 9, 9, 26])
    c = AC
    for r in range(AS_FIRST, AS_LAST + 1):
        i = r - AS_FIRST
        if i < len(ASSETS):
            row = list(ASSETS[i])
            row[4] = d(row[4])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Base score'] = f'=IF({e},"",IFERROR(INDEX({AT_S},MATCH(C{r},{AT_N},0))+0,0))'
        f['Asset score (0 to 100)'] = f'=IF({e},"",MAX(0,MIN(100,{g("Base score")}+IF(D{r}="Yes",10,0)-IF(OR(E{r}="",{DATE}-E{r}>{STALE}),20,0))))'
        sc = g('Asset score (0 to 100)')
        f['Verdict'] = f'=IF({e},"",IF({sc}>=75,"Ready to pitch",IF({sc}>=55,"Improve it first: add data or update it","Do not pitch yet")))'
        cont = '+'.join(f'COUNTIFS({ps("G")},A{r},{ps("L")},"{s}")' for s in CONTACTED)
        f['Prospects pitched'] = f'=IF({e},"",{cont})'
        f['Links live'] = f'=IF({e},"",COUNTIFS({ps("G")},A{r},{ps("L")},"Link live"))'
        f['Win rate'] = f'=IF(OR({e},N({g("Prospects pitched")})=0),"",{g("Links live")}/{g("Prospects pitched")})'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({asr("A")},A{r})>1,"Same asset twice",IF(ISERROR(MATCH(C{r},{AT_N},0)),"Asset type not on Settings",'
                           f'IF(TRIM(B{r})="","Add the URL",IF(AND(E{r}<>"",E{r}>{DATE}),"Date is after Today on Settings","OK")))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: AS_HEAD.index(h) + 1
    K.style_body(ws, AS_FIRST, AS_LAST, len(AS_HEAD), formula_cols=AS_F,
                 number_formats={5: 'dd mmm yyyy', idx('Base score'): '0', idx('Asset score (0 to 100)'): '0', idx('Win rate'): '0%'},
                 wrap_cols=(1, 2, 6, 7, idx('Verdict'), idx('Data check')))
    for r in range(AS_FIRST, AS_FIRST + len(ASSETS)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'C{AS_FIRST}:C{AS_LAST}', AT_N)
    K.dropdown(ws, f'D{AS_FIRST}:D{AS_LAST}', '"Yes,No"')
    vc = AC['Verdict']
    for start, fill in (('Read', 'B7E4A0'), ('Impr', 'FFF4CC'), ('Do n', 'F8D7D3')):
        ws.conditional_formatting.add(f'{vc}{AS_FIRST}:{vc}{AS_LAST}', FormulaRule(formula=[f'LEFT({vc}{AS_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'B5'
    return ws


def templates_sheet(wb):
    ws = wb.create_sheet(TPS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Email templates', 'Eight outreach emails. Replace every [square bracket] with real, specific details. Send one follow up (T8), then stop.')
    K.header_row(ws, 4, ['#', 'Template', 'Use it for', 'Subject line', 'Email (copy this)'], widths=[6, 22, 30, 36, 100])
    for i, (code, name, use, subj, body) in enumerate(TEMPLATES):
        r = 5 + i
        for col, v in enumerate([code, name, use, subj, body], 1):
            cell = ws.cell(row=r, column=col, value=v)
            cell.font = K.f(10, col in (1, 2))
            cell.alignment = Alignment(wrap_text=True, vertical='top')
            cell.border = K.BORDER
        ws.row_dimensions[r].height = 15 * (body.count('\n') + 2 + len(body) // 110)
    ws.cell(row=15, column=2, value='Rules for every email').font = K.f(11, True, K.DEEP)
    for i, t in enumerate([
        'Write to one named person about one specific page. Mention something real from their page.',
        'Offer something useful to their readers. Never offer money, gifts or a link swap for a followed link.',
        'Keep it short: why open it, why read it, why link. One follow up only.',
        'If they ask for payment, the link must carry rel="sponsored" or rel="nofollow". Mark it on the Prospects tab.',
        'Send from your own business address, honour every request to stop, and keep a record of replies.',
    ]):
        ws.cell(row=16 + i, column=2, value=f'{i + 1}.').font = K.f(10, True)
        cc = ws.cell(row=16 + i, column=3, value=t)
        cc.font = K.f(10)
        ws.merge_cells(start_row=16 + i, start_column=3, end_row=16 + i, end_column=5)
    ws.freeze_panes = 'A5'
    return ws


def plan_sheet(wb):
    ws = wb.create_sheet('Outreach Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Outreach plan', 'Twelve weeks around Today (Monday start). Pitches, follow ups, replies and live links count themselves from the Prospects dates.')
    head = ['Week starting', 'Planned pitches', 'Pitches sent', 'Follow ups sent', 'Replies', 'Links live', 'Pitch target', 'Focus this week (type it)']
    K.header_row(ws, 4, head, formula_cols=(1, 3, 4, 5, 6, 7), widths=[14, 11, 10, 10, 9, 9, 22, 50])
    focus = {4: 'Follow ups for the staffing report pitches', 5: 'Pitch resource pages with the schedule template', 6: 'Refresh the rota planning guide before pitching it'}
    for i in range(WK_N):
        r = WK_FIRST + i
        ws[f'A{r}'] = f'={DATE}-WEEKDAY({DATE},2)+1+7*({i}-4)'
        ws[f'B{r}'] = f'={PLAN}'
        for col, src in (('C', 'M'), ('D', 'N'), ('E', 'O'), ('F', 'P')):
            ws[f'{col}{r}'] = f'=COUNTIFS({ps(src)},">="&A{r},{ps(src)},"<"&(A{r}+7))'
        ws[f'G{r}'] = (f'=IF(A{r}>{DATE},"Planned",IF(A{r}+7>{DATE},"This week: "&C{r}&" of "&B{r},IF(C{r}>=B{r},"Met","Short by "&(B{r}-C{r}))))')
        if i in focus:
            ws[f'H{r}'] = focus[i]
    K.style_body(ws, WK_FIRST, WK_FIRST + WK_N - 1, len(head), formula_cols=(1, 3, 4, 5, 6, 7), number_formats={1: 'dd mmm yyyy', 2: '0'}, wrap_cols=(7, 8))
    for r in range(WK_FIRST, WK_FIRST + WK_N):
        ws[f'B{r}'].fill = K.INPUT_FILL
    ws['A18'] = 'Planned pitches start from Settings. Type over a week\'s number to plan a lighter or heavier week.'
    ws['A18'].font = K.f(9, False, '777777', True)
    t = f'G{WK_FIRST}:G{WK_FIRST + WK_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Met"'], fill=PatternFill('solid', fgColor='B7E4A0')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(G{WK_FIRST},5)="Short"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(G{WK_FIRST},4)="This"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = 'A5'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


TYPE_T = 18   # by type table


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJK', [44, 12, 3, 26, 11, 11, 11, 11, 11, 3, 3]):
        ws.column_dimensions[col].width = w
    st = ps('L')
    contacted = '+'.join(f'COUNTIF({st},"{s}")' for s in CONTACTED)
    replies = '+'.join(f'COUNTIF({st},"{s}")' for s in ('Replied', 'Negotiating', 'Link live', 'Declined'))
    wk = f'{DATE}-WEEKDAY({DATE},2)+1'
    kpis = [
        ('Prospects', f'=COUNTIF({ps("A")},"?*")', '0'),
        ('Tier A prospects', f'=COUNTIF({ps("Tier")},"A")', '0'),
        ('Skipped: sells links', f'=COUNTIF({ps("Tier")},"Skip: sells links")', '0'),
        ('Contacted', f'={contacted}', '0'),
        ('Replies', f'={replies}', '0'),
        ('Reply rate', f'=IFERROR(({replies})/({contacted}),"")', '0%'),
        ('Links live', f'=COUNTIF({st},"Link live")', '0'),
        ('Win rate (links live / contacted)', f'=IFERROR(COUNTIF({st},"Link live")/({contacted}),"")', '0%'),
        ('Average days to reply', f'=IFERROR(AVERAGE({ps("Days to reply")}),"")', '0.0'),
        ('Pitches ready to send', f'=COUNTIF({ps("Next action")},"Send pitch*")', '0'),
        ('Follow ups due now', f'=COUNTIF({ps("Next action")},"Send follow up*")', '0'),
        ('Replies waiting for you', f'=COUNTIF({ps("Next action")},"Answer*")', '0'),
        ('Live links that pass no ranking credit (nofollow, sponsored, ugc)', f'=COUNTIFS({st},"Link live",{ps("R")},"<>Follow",{ps("R")},"?*")', '0'),
        ('Link risks to fix', f'=COUNTIF({ps("Link check")},"Risk*")', '0'),
        ('Live links to recheck now', f'=COUNTIF({ps("Link check")},"Recheck now*")', '0'),
        ('Strong gaps not yet prospects', f'=COUNTIFS({gp("Gap")},"Strong gap",{gp("Already a prospect?")},"No")', '0'),
        ('Assets ready to pitch', f'=COUNTIF({asr("Verdict")},"Ready*")', '0'),
        ('Pitches sent this week', f'=COUNTIFS({ps("M")},">="&({wk}),{ps("M")},"<"&({wk}+7))', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'PIPELINE BY STATUS'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Status', 'Prospects', 'Tier A'])
    for i, s in enumerate(STATUSES):
        r = 6 + i
        ws.cell(row=r, column=4, value=f'={S}!M{5 + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({st},D{r})')
        ws.cell(row=r, column=6, value=f'=COUNTIFS({st},D{r},{ps("Tier")},"A")')
        for cc in range(4, 7):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=TYPE_T - 1, column=4, value='RESULTS BY PROSPECT TYPE').font = K.f(10, True, K.DEEP)
    head_cells(ws, TYPE_T, 4, ['Prospect type', 'Prospects', 'Contacted', 'Replies', 'Links live', 'Win rate'])
    ws.row_dimensions[TYPE_T].height = 30
    for i in range(len(TYPES)):
        r = TYPE_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{TY_F + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({ps("C")},D{r})')
        ws.cell(row=r, column=6, value='=' + '+'.join(f'COUNTIFS({ps("C")},D{r},{st},"{s}")' for s in CONTACTED))
        ws.cell(row=r, column=7, value='=' + '+'.join(f'COUNTIFS({ps("C")},D{r},{st},"{s}")' for s in ('Replied', 'Negotiating', 'Link live', 'Declined')))
        ws.cell(row=r, column=8, value=f'=COUNTIFS({ps("C")},D{r},{st},"Link live")')
        ws.cell(row=r, column=9, value=f'=IF(F{r}=0,"",H{r}/F{r})').number_format = '0%'
        for cc in range(4, 10):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.conditional_formatting.add(f'I{TYPE_T + 1}:I{TYPE_T + len(TYPES)}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=1, end_color='8BC34A'))
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Pipeline by status'
    ch.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + len(STATUSES)), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + len(STATUSES)))
    ch.legend = None
    ch.height, ch.width = 7.5, 16
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'K4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Links live by prospect type'
    ch2.add_data(Reference(ws, min_col=8, min_row=TYPE_T + 1, max_row=TYPE_T + len(TYPES)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=TYPE_T + 1, max_row=TYPE_T + len(TYPES)))
    ch2.legend = None
    ch2.height, ch2.width = 7.5, 16
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'K20')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    prospects_sheet(wb)
    gap_sheet(wb)
    assets_sheet(wb)
    templates_sheet(wb)
    plan_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'ShiftPal, its competitors, every site, contact, email address, .example URL, score, date and link in the demo are fictional and '
                      'illustrative.', ''),
        ('Link spam', 'Google\'s spam policies list buying or selling links for ranking purposes, excessive link exchanges, large scale guest posting with '
                      'keyword rich anchor text, automated link building, and advertorials or text ads that pass ranking credit as link spam. Paid links '
                      'are fine when qualified with rel="nofollow" or rel="sponsored".', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Rel values', 'rel="sponsored" for paid or sponsored links, rel="ugc" for user generated content such as comments and forum posts, rel="nofollow" '
                       'for other links you do not want to vouch for.', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links'),
        ('Reply rates', 'Backlinko and Pitchbox analysed 12 million outreach emails (published 2019) and found 8.5% received a reply; one follow up '
                        'raised replies by 65.8%. Ahrefs suggests one follow up is enough. Treat these as context, not targets.', 'https://backlinko.com/email-outreach-study'),
        ('Assumptions', 'The score weights, ease per prospect type, asset base scores, full marks for authority and traffic, the 5 day follow up, the 7 day '
                        'close, the 90 day recheck, the 365 day stale rule, the tier thresholds and the weekly plan are assumptions of this kit. Tune them on Settings.', ''),
    ])
    K.start_here(
        wb, 'Link Building Kit',
        [
            'This workbook runs a link building campaign from prospect to live link: it scores every prospect, skips sites that sell links, picks the right email '
            'template, tells you when to follow up and when to stop, finds competitor link gaps and checks every live link for rel values and risky anchors.',
            f'A worked demo for a fictional scheduling app ({len(PROS)} prospects, {len(GAP)} gap domains, {len(ASSETS)} assets, 8 templates) shows every score, '
            'date and check working. Replace it with your own campaign.',
        ],
        [
            ('Prospects', 'One row per prospect page, 500 rows ready. Root domain, Prospect Score, tier, template, anchor type, link check, next action and next date.'),
            ('Link Gap', 'One row per domain linking to your competitors, 300 rows ready. Gap label, gap score and whether it is already a prospect.'),
            ('Linkable Assets', 'What you pitch, with an asset score, a verdict and the links each asset has won.'),
            ('Templates', 'Eight outreach emails with subject lines, plus the rules for every email.'),
            ('Outreach Plan', 'Twelve weeks of pitches, follow ups, replies and live links against your weekly target.'),
            ('Dashboard', '18 key numbers, the pipeline by status, results by prospect type and two charts.'),
            ('Settings', 'Your rules, score weights, prospect types with ease and template, asset base scores, anchor lists and dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to find prospects, judge sites, personalise pitches and plan assets, including a 5 prompt chained workflow.'),
            ('Checklist', 'The link building routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Prospects, Link Gap, Linkable Assets and the Outreach Plan focus column.',
            'On Settings, set Today, your brand, domain, competitors, money keywords and the weekly pitch target.',
            'On Linkable Assets, list the pages you could pitch. Improve anything that is not Ready to pitch before you use it.',
            'Fill Link Gap from your backlink tool, then add Strong gaps and other good pages to Prospects with relevance, authority and traffic.',
            'Work the Next action column every day: send pitches with the named template, one follow up, then close.',
            'When a link goes live, record the anchor text and rel value. Fix every row marked Risk.',
            'Review the Dashboard and Outreach Plan every Monday. Recheck live links every quarter.',
        ],
        url,
    )
    order = ['Start Here', 'Prospects', 'Link Gap', 'Linkable Assets', 'Templates', 'Outreach Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Prospects', 'header_row': 4, 'rows': 12,
           'cols': [2, 3, 12, len(PS_IN) + 4, len(PS_IN) + 5, len(PS_IN) + 10],
           'formula_idx': [3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, PSS, PS_HEAD, PS_FIRST, len(PROS), PC)):
        print(i, row['Site name'], row['Status'], '|', row['Asset score'], row['Prospect Score (0 to 100)'], row['Tier'], row['Template'], row['Anchor type'], '|', row['Link check'], '|', row['Next action'], '|', row['Next date'], '|', row['Data check'])
    for row in table(wb, 'Link Gap', GP_HEAD, GP_FIRST, len(GAP), GC):
        print(row['Referring domain'], row['Gap'], row['Already a prospect?'], row['Gap score (0 to 100)'], row['Next step'])
    for row in table(wb, 'Linkable Assets', AS_HEAD, AS_FIRST, len(ASSETS), AC):
        print(row['Asset'], row['Asset score (0 to 100)'], row['Verdict'], row['Prospects pitched'], row['Links live'], row['Win rate'])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)})
    pl = wb['Outreach Plan']
    print([[pl.cell(row=r, column=c).value for c in range(1, 8)] for r in range(5, 17)])


DUP = 'Same site on another row: pitch one page and one contact'
EXPECT = {
    (0, 'Prospect Score (0 to 100)'): 85, (0, 'Tier'): 'A', (0, 'Template'): 'T1', (0, 'Anchor type'): 'Descriptive', (0, 'Data check'): DUP, (12, 'Data check'): DUP,
    (1, 'Next action'): 'Send follow up T8 today', (2, 'Next action'): 'Answer within 1 working day', (2, 'Days to reply'): 3,
    (3, 'Anchor type'): 'Exact match keyword', (3, 'Link check'): 'Risk: keyword rich anchor in a guest post. Ask for your brand name',
    (4, 'Prospect Score (0 to 100)'): 0, (4, 'Tier'): 'Skip: sells links', (4, 'Next action'): 'Do not contact: never pay for a followed link',
    (5, 'Link check'): 'Recheck now: 105 days since it went live', (6, 'Next action'): 'Paid or swapped: the link must carry rel sponsored',
    (7, 'Next action'): 'Close it: mark No reply', (8, 'Next action'): 'Send pitch T7', (10, 'Next action'): 'Wait until 07 Dec 2026',
    (11, 'Prospect Score (0 to 100)'): 13, (11, 'Tier'): 'Skip: low fit', (13, 'Next action'): 'Follow up on 05 Dec 2026', (14, 'Anchor type'): 'URL',
    (15, 'Link check'): 'OK: recheck by 23 Feb 2027', (16, 'Next action'): 'Find the contact email',
}


def check(wb):
    """Assert the worked examples used in the guide."""
    pv = table(wb, PSS, PS_HEAD, PS_FIRST, len(PROS), PC)
    for i, row in enumerate(pv):
        if i not in (0, 12):
            assert row['Data check'] == 'OK', (i, row['Data check'])
    for (i, key), want in EXPECT.items():
        assert pv[i][key] == want, (i, key, pv[i][key], want)
    gv = {r['Referring domain']: r for r in table(wb, 'Link Gap', GP_HEAD, GP_FIRST, len(GAP), GC)}
    assert gv['staffingweekly.example']['Gap'] == 'Strong gap' and gv['staffingweekly.example']['Gap score (0 to 100)'] == 99, gv['staffingweekly.example']
    assert gv['restaurantnews.example']['Next step'] == 'Already on Prospects' and gv['hospitalitytoolkit.example']['Gap'] == 'Already links to you'
    av = {r['Asset']: r for r in table(wb, 'Linkable Assets', AS_HEAD, AS_FIRST, len(ASSETS), AC)}
    assert av[A1]['Asset score (0 to 100)'] == 95 and av[A4]['Asset score (0 to 100)'] == 35 and av[A4]['Verdict'] == 'Do not pitch yet', av
    assert av[A1]['Prospects pitched'] == 5 and av[A1]['Links live'] == 1, av[A1]
    for a in av.values():
        assert a['Data check'] == 'OK', a
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)}
    assert kk['Prospects'] == 20 and kk['Tier A prospects'] == 13 and kk['Contacted'] == 14 and kk['Replies'] == 9 and kk['Links live'] == 6, kk
    assert kk['Link risks to fix'] == 1 and kk['Strong gaps not yet prospects'] == 3 and kk['Pitches ready to send'] == 3, kk
    pl = wb['Outreach Plan']
    assert [pl.cell(row=r, column=7).value for r in range(5, 10)] == ['Short by 2', 'Short by 1', 'Met', 'Met', 'This week: 1 of 3'], [pl.cell(row=r, column=7).value for r in range(5, 10)]
    assert wb[S]['E10'].value == 100
    return pv
