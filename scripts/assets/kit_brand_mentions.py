"""Brand Mentions Kit workbook (asset 22).

Mentions Log: one row per page that mentions your brand, product or people (1,000 rows): where you found it, the site
and mention type, sentiment, link status, site authority, traffic, relevance, page date and rivals named. The sheet
finds the domain, page age, links you already have from that site, an opportunity type (unlinked, broken link, misspelt
name, data without credit, image without credit, directory, forum, negative, rival page, linked), ease, hours, a
reclaim score, a priority and a data check.
Share of Voice: monthly web mentions for you and 4 rivals plus AI answer mention rates, with trend and status.
Outreach Tracker: who to contact with which template, one follow up only, link checks and a weekly hours check.
Email Templates: 7 short, honest outreach templates.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

ML_FIRST, ML_LAST = 5, 1004      # Mentions Log (1,000 rows)
SV_FIRST, SV_LAST = 5, 28        # Share of Voice (24 months)
OT_FIRST, OT_LAST = 5, 154       # Outreach Tracker (150 rows)
TP_FIRST = 5                     # Email Templates
S = 'Settings'
MLS, SVS, OTS, TPS = "'Mentions Log'", "'Share of Voice'", "'Outreach Tracker'", "'Email Templates'"

RULES = [
    ('Your brand name', 'Kettlewise', '@'),
    ('Other spelling or product name 1 (optional)', 'Kettle Wise', '@'),
    ('Other spelling or product name 2 (optional)', 'KettleClub', '@'),
    ('Your website domain (no https, no www)', 'kettlewise.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 1), 'dd mmm yyyy'),
    ('Monthly visits to a page that earn full traffic marks', 5000, '#,##0'),
    ('A page counts as fresh for this many days after it was published', 90, '0'),
    ('Pages older than this many days score 0 for freshness', 365, '0'),
    ('P1: work on it now when the score is at least', 60, '0'),
    ('P2: this month when at least', 40, '0'),
    ('P3: this quarter when at least (below = P4: later)', 25, '0'),
    ('Follow up once after (days)', 7, '0'),
    ('Outreach hours available per week', 3, '0.0'),
]
(BRAND, ALIAS1, ALIAS2, SITE, DATE, FULLTRAF, FRESH, OLD, P1, P2, P3, FOLLOW, HOURS) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
RIVALS = [('Leafloop', 'leafloop.example'), ('ChaiCrate', 'chaicrate.example'), ('BrewNest', 'brewnest.example'), ('TeaTrail', 'teatrail.example')]
RIV = [f'{S}!$E${6 + k}' for k in range(4)]
RIVNAMES = f'{S}!$E$6:$E$9'
RDOM = f'{S}!$F$6:$F$9'
WEIGHTS = [('Site authority (any tool, 0 to 100)', 25), ('Page traffic', 20), ('Relevance to you', 20), ('Freshness of the page', 10),
           ('Ease of the fix', 15), ('New linking site (no link from it yet)', 10)]
W_AUTH, W_TRAF, W_REL, W_FRESH, W_EASE, W_NEW = (f'{S}!$E${r}' for r in range(14, 20))
OPPS = [
    ('Your own site: skip', 'Your own pages are not outreach targets. Keep them accurate.', None, 0),
    ('Not checked: open the page', 'Open the page, check whether it links to you and choose the link status.', None, 0),
    ('Negative: reply or correct first', 'Fix the real problem, reply as yourself, or send a factual correction. Never ask for a link here.', None, 2),
    ('Rival page: publish your own comparison', 'A competitor wrote about you. Read it, then publish your own fair comparison with proof.', None, 6),
    ('Forum or social: reply as yourself', 'Join the conversation as yourself, say where you work and help. Do not ask for links.', None, 1),
    ('Linked: thank and keep', 'The page already links to you. Say thanks and keep your facts there current.', None, 0),
    ('Linked (nofollow or sponsored): leave it', 'The page links to you with a qualified link. That is correct for paid or user content. Leave it.', None, 0),
    ('Broken link: ask for a fix', 'The page links to a wrong or dead URL on your site. Send the right URL; it helps their readers too.', 3, 0.5),
    ('Misspelt name or URL: ask to correct', 'The page misspells your name or URL. Ask for the correction and suggest the right link.', 3, 0.5),
    ('Data cited, no link: ask for a source link', 'The page uses your data or study without a link. Ask for a source link so readers can check it.', 3, 0.5),
    ('Directory: claim or update the listing', 'Claim or update your listing with current facts and your website.', 3, 0.5),
    ('Image without credit: ask for credit', 'The page uses your image or logo without credit. Ask politely for a credit link.', 2, 0.5),
    ('Unlinked: ask for a link', 'The page names you without a link. If a link helps its readers, ask for one, once, politely.', 2, 0.5),
]
OPP_FIRST = 25
OPP_N = f'{S}!$D${OPP_FIRST}:$D${OPP_FIRST + len(OPPS) - 1}'
OPP_EASE = f'{S}!$G${OPP_FIRST}:$G${OPP_FIRST + len(OPPS) - 1}'
OPP_HRS = f'{S}!$H${OPP_FIRST}:$H${OPP_FIRST + len(OPPS) - 1}'
OPP_DO = f'{S}!$E${OPP_FIRST}:$E${OPP_FIRST + len(OPPS) - 1}'
FOUND = ['Google Alerts', 'Search operator', 'Mention monitoring tool', 'Backlink tool', 'Social listening', 'AI answer citation', 'Customer or team']
SITETYPES = ['Blog or media', 'News', 'Directory or review site', 'Forum or social', 'Video or podcast', 'Competitor site', 'Your own site']
MTYPES = ['Brand name', 'Product name', 'Founder or team member', 'Data or study', 'Image or logo', 'Misspelt name or URL', 'Review']
SENT = ['Positive', 'Neutral', 'Negative']
LSTAT = ['Linked', 'Linked nofollow or sponsored', 'Unlinked', 'Link broken or wrong URL', 'Not checked']
OSTAT = ['To do', 'Sent', 'Followed up', 'Link added', 'Replied', 'Declined', 'No reply']
OWNERS = ['Meera (PR)', 'Asha (founder)', 'Support team', 'Content writer', 'SEO']
WEEKS = [f'Week {i}' for i in range(1, 9)]
RELS = ['Followed (no rel)', 'nofollow', 'sponsored', 'ugc']

TEMPLATES = [
    ('Unlinked mention', 'A page names you without a link and a link would help its readers.',
     'Thanks for mentioning [brand] in "[article title]"',
     'Hi [name],\n\nThank you for including [brand] in "[article title]". [One specific, true line about what you liked in the piece].\n\n'
     'If you think it helps your readers, would you consider linking our name to [exact URL]? It goes to [what the page shows], so readers can check [the detail you mentioned].\n\n'
     'Either way, thanks again for the mention.\n\n[Your name], [role] at [brand]'),
    ('Broken link', 'A page links to a dead or wrong URL on your site.',
     'A link to [brand] in "[article title]" goes to a broken page',
     'Hi [name],\n\nYour article "[article title]" links to [brand] at [broken URL], which now shows [error or wrong page]. The right page is [exact URL].\n\n'
     'Sharing in case you want to update it for your readers. Thank you for the mention!\n\n[Your name], [role] at [brand]'),
    ('Misspelt name or URL', 'The page misspells your brand or your web address.',
     'Small correction for "[article title]"',
     'Hi [name],\n\nThanks for writing about us in "[article title]". Our name is spelt [correct name] (the article says [wrong spelling]), and our site is [exact URL].\n\n'
     'If you have a moment to correct it, a link to [exact URL] would help readers find us. Thank you!\n\n[Your name], [role] at [brand]'),
    ('Data or study source', 'The page uses your survey, data or study without a link to it.',
     'Source link for the [study name] figures in "[article title]"',
     'Hi [name],\n\nThank you for using figures from our [study name] in "[article title]". The full method and data are here: [exact URL].\n\n'
     'Would you consider adding it as the source link, so readers can check the numbers? Happy to answer any questions about the data.\n\n[Your name], [role] at [brand]'),
    ('Image credit', 'The page uses your image, chart or logo without credit.',
     'Credit for the [image] in "[article title]"',
     'Hi [name],\n\nWe noticed our [image or chart] in "[article title]" and are glad it was useful. Would you add a short credit, "Image: [brand]", linked to [exact URL]?\n\n'
     'Thank you!\n\n[Your name], [role] at [brand]'),
    ('Reply to a complaint', 'A negative mention: a forum thread, review or post about a real problem.',
     '(Public reply, no subject)',
     'Hi [name], I am [your name] and I work at [brand]. Sorry about [the problem in their words]. [What you have done or will do, with a date].\n\n'
     'If you are happy to, message us at [support route] with your order number and we will sort it out. [No link requests, no marketing.]'),
    ('Thank you for linking', 'A page already links to you, or just added a link.',
     'Thank you for the link in "[article title]"',
     'Hi [name],\n\nThank you for linking to [brand] in "[article title]". If anything about us changes, such as [pricing or a feature], I will let you know so the page stays accurate.\n\n[Your name], [role] at [brand]'),
]

# Demo: Kettlewise, a fictional speciality tea subscription brand in India (kettlewise.example). All data is illustrative.
# date found, found via, URL, title, site type, mention type, sentiment, link status, authority, visits, relevance, page date, rivals named, notes
MENTIONS = [
    ('2026-11-14', 'Google Alerts', 'https://teatalk.example/best-tea-subscriptions-india/', 'Best tea subscriptions in India (2026)', 'Blog or media', 'Brand name', 'Positive', 'Unlinked', 58, 4200, 3, '2026-11-12', 'Leafloop, ChaiCrate', 'Worked example in the guide'),
    ('2026-10-07', 'Mention monitoring tool', 'https://newsdaily.example/2026/10/indian-tea-drinking-survey/', 'Indians are drinking more speciality tea, survey finds', 'News', 'Data or study', 'Neutral', 'Unlinked', 82, 12000, 2, '2026-10-05', '', 'Uses our 2026 tea habits survey'),
    ('2026-08-22', 'Google Alerts', 'https://newsdaily.example/2026/08/d2c-brands-to-watch/', 'D2C brands to watch this year', 'News', 'Brand name', 'Positive', 'Linked', 82, 6000, 2, '2026-08-20', 'Leafloop', ''),
    ('2026-11-03', 'Backlink tool', 'https://foodiesofindia.example/tea-gift-ideas/', 'Tea gift ideas for every budget', 'Blog or media', 'Brand name', 'Positive', 'Link broken or wrong URL', 45, 1500, 2, '2025-06-10', 'ChaiCrate', 'Links to our old /shop page'),
    ('2026-11-26', 'Social listening', 'https://www.reddit.com/r/india/comments/x1/kettlewise_delivery_late/', 'Kettlewise delivery late again?', 'Forum or social', 'Brand name', 'Negative', 'Unlinked', 91, 800, 2, '2026-11-25', '', 'Real delay in Pune, reply as Asha'),
    ('2026-11-04', 'Social listening', 'https://www.reddit.com/r/tea/comments/x2/best_indian_subscription/', 'Best Indian tea subscription?', 'Forum or social', 'Brand name', 'Positive', 'Unlinked', 91, 2500, 3, '2026-11-02', 'Leafloop', ''),
    ('2026-09-12', 'Search operator', 'https://brewblog.example/chai-vs-green-tea/', 'Chai vs green tea', 'Blog or media', 'Brand name', 'Neutral', 'Unlinked', 22, 300, 1, '2024-02-14', '', ''),
    ('2026-11-21', 'Google Alerts', 'https://homecafe.example/cosy-winter-drinks/', 'Cosy winter drinks to make at home', 'Blog or media', 'Misspelt name or URL', 'Positive', 'Unlinked', 38, 900, 2, '2026-11-20', '', 'Spelt Ketlewise'),
    ('2026-10-01', 'Search operator', 'https://designmag.example/tea-packaging-design/', 'Beautiful tea packaging from India', 'Blog or media', 'Image or logo', 'Positive', 'Unlinked', 64, 3000, 2, '2026-09-28', 'TeaTrail', 'Uses our box photo'),
    ('2026-10-16', 'Backlink tool', 'https://giftguide.example/diwali-gift-hampers/', 'Diwali gift hampers 2026', 'Blog or media', 'Brand name', 'Positive', 'Linked nofollow or sponsored', 50, 5000, 2, '2026-10-15', 'ChaiCrate, BrewNest', 'Paid placement, correctly sponsored'),
    ('2026-11-09', 'Customer or team', 'https://kettlewise.example/press/', 'Kettlewise press page', 'Your own site', 'Brand name', 'Positive', 'Linked', None, None, 3, '2026-11-01', '', ''),
    ('2026-11-18', 'Mention monitoring tool', 'https://leafloop.example/compare/leafloop-vs-kettlewise/', 'Leafloop vs Kettlewise', 'Competitor site', 'Brand name', 'Neutral', 'Unlinked', 40, 1200, 3, '2026-11-15', 'Leafloop', 'Says our price is higher; it is out of date'),
    ('2026-11-27', 'Google Alerts', 'https://teatalk.example/how-to-brew-masala-chai/', 'How to brew masala chai', 'Blog or media', 'Brand name', 'Neutral', 'Not checked', 58, 2200, 2, '2026-11-25', '', ''),
    ('2026-07-30', 'Google Alerts', 'https://startupwire.example/funding/kettlewise-seed-round/', 'Kettlewise raises a seed round', 'News', 'Brand name', 'Positive', 'Linked', 70, 3500, 2, '2026-07-29', '', ''),
    ('2026-11-06', 'Search operator', 'https://localdir.example/mumbai/tea-shops/', 'Tea shops and brands in Mumbai', 'Directory or review site', 'Brand name', 'Neutral', 'Unlinked', 30, 400, 2, '2025-12-01', 'Leafloop', 'Old listing, no website field'),
    ('2026-07-05', 'Mention monitoring tool', 'https://wellnessjournal.example/antioxidants-in-tea/', 'Antioxidants in tea: what the numbers say', 'Blog or media', 'Data or study', 'Positive', 'Unlinked', 55, 2000, 3, '2026-07-01', '', 'Quotes our brewing test'),
    ('2026-08-11', 'Search operator', 'https://cityfoodie.example/best-cafes-pune/', 'Best cafes in Pune', 'Blog or media', 'Brand name', 'Neutral', 'Unlinked', 18, 200, 1, '2023-05-01', '', 'Passing mention'),
    ('2026-11-29', 'Google Alerts', 'https://healthyhabits.example/morning-routines/', 'Morning routines that stick', 'Blog or media', 'Product name', 'Positive', 'Unlinked', 47, 2600, 2, '2026-11-28', '', 'Names KettleClub'),
    ('2026-10-22', 'Customer or team', 'https://podcastindia.example/episode-42-asha-menon/', 'Episode 42: building a tea brand', 'Video or podcast', 'Founder or team member', 'Positive', 'Unlinked', 35, 700, 3, '2026-10-20', '', 'Show notes have no link'),
    ('2026-06-20', 'Search operator', 'https://marketingmint.example/d2c-email-examples/', 'D2C email examples we love', 'Blog or media', 'Brand name', 'Positive', 'Unlinked', 61, 1000, 1, '2026-06-15', 'BrewNest', ''),
    ('2026-11-12', 'Social listening', 'https://www.quora.com/What-is-the-best-tea-subscription-in-India', 'What is the best tea subscription in India?', 'Forum or social', 'Brand name', 'Positive', 'Unlinked', 93, 1800, 3, '2026-11-10', 'Leafloop, ChaiCrate', ''),
    ('2026-09-05', 'AI answer citation', 'https://teaguide.example/best-darjeeling-teas/', 'Best Darjeeling teas to buy online', 'Blog or media', 'Brand name', 'Positive', 'Linked nofollow or sponsored', 44, 2400, 3, '2026-09-01', 'Leafloop, TeaTrail', 'Affiliate link, nofollow'),
    ('2026-11-24', 'Social listening', 'https://bloggerchai.example/my-tea-subscription-review/', 'My honest tea subscription review', 'Blog or media', 'Review', 'Negative', 'Linked', 26, 600, 3, '2026-11-22', 'Leafloop', 'Says the box arrived damaged'),
    ('2026-10-28', 'AI answer citation', 'https://chaicorner.example/tea-subscription-boxes/', 'Tea subscription boxes compared', 'Blog or media', 'Brand name', 'Positive', 'Linked', 49, 3100, 3, '2026-10-25', 'Leafloop, ChaiCrate, BrewNest', 'Cited by Perplexity'),
]
# month, your web mentions, rival 1 to 4, prompts tested, answers naming you, answers naming your top rival
SOV = [
    ('2026-07-01', 18, 40, 25, 12, 8, 20, 3, 14),
    ('2026-08-01', 22, 41, 24, 14, 9, 20, 4, 14),
    ('2026-09-01', 25, 43, 26, 13, 9, 20, 4, 15),
    ('2026-10-01', 31, 44, 27, 15, 10, 20, 6, 15),
    ('2026-11-01', 38, 46, 25, 16, 11, 20, 7, 14),
]
# page URL, contact, template, owner, week, status, sent on, link added on, rel found
OUTREACH = [
    ('https://teatalk.example/best-tea-subscriptions-india/', 'Editor, contact form', 'Unlinked mention', 'Meera (PR)', 'Week 1', 'Sent', '2026-11-20', None, None),
    ('https://homecafe.example/cosy-winter-drinks/', 'Author email on the about page', 'Misspelt name or URL', 'Meera (PR)', 'Week 1', 'Link added', '2026-11-21', '2026-11-24', 'Followed (no rel)'),
    ('https://foodiesofindia.example/tea-gift-ideas/', 'Contact form', 'Broken link', 'Meera (PR)', 'Week 1', 'Sent', '2026-11-28', None, None),
    ('https://www.reddit.com/r/india/comments/x1/kettlewise_delivery_late/', 'Reply in the thread as Asha, with disclosure', 'Reply to a complaint', 'Asha (founder)', 'Week 1', 'To do', None, None, None),
    ('https://newsdaily.example/2026/10/indian-tea-drinking-survey/', 'News desk email', 'Data or study source', 'Asha (founder)', 'Week 2', 'To do', None, None, None),
    ('https://designmag.example/tea-packaging-design/', 'Editor email', 'Image credit', 'Meera (PR)', 'Week 2', 'Followed up', '2026-11-10', None, None),
    ('https://healthyhabits.example/morning-routines/', 'Author on LinkedIn', 'Unlinked mention', 'Meera (PR)', 'Week 2', 'To do', None, None, None),
    ('https://wellnessjournal.example/antioxidants-in-tea/', 'Contact form', 'Data or study source', 'Meera (PR)', 'Week 3', 'Declined', '2026-10-20', None, None),
]

ML_IN = ['Date found', 'Found via', 'Page URL', 'Page title', 'Site type', 'Mention type', 'Sentiment', 'Link status',
         'Site authority (0 to 100, any tool)', 'Monthly visits to the page (estimate)', 'Relevance to you (1 to 3)',
         'Page published or updated', 'Rivals named on the page (commas)', 'Notes']
ML_FH = ['Domain', 'Own site?', 'Rivals named', 'Page age (days)', 'Links from this site', 'Mentions on this site', 'Opportunity type',
         'Ease (1 to 3)', 'Hours', 'Reclaim score (0 to 100)', 'Priority', 'Data check', 'Rank (helper)'] + [f'Rival {k + 1} named' for k in range(4)]
ML_HEAD = ML_IN + ML_FH
MC = {h: L(i + 1) for i, h in enumerate(ML_HEAD)}
ML_F = tuple(range(len(ML_IN) + 1, len(ML_HEAD) + 1))
RFC = [MC[f'Rival {k + 1} named'] for k in range(4)]


def ml(h):
    c = MC.get(h, h)
    return f'{MLS}!${c}${ML_FIRST}:${c}${ML_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your brand, rivals, rules, weights, opportunity types and lists. Change a blue value and every score and priority updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRS', [52, 18, 3, 34, 20, 40, 9, 9, 3, 22, 22, 13, 24, 22, 13, 15, 9, 16, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR BRAND AND RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A20'] = ('Reclaim score = authority weight x site authority / 100 + traffic weight x (visits / full marks, up to 1) + relevance weight '
                 'x relevance / 3 + freshness weight x (1 when the page is fresh, 0.5 when it is under the old limit or has no date, 0 when older) '
                 '+ ease weight x ease / 3 + new site weight x (1 when that site does not link to you yet). Only reclaim types get a score. '
                 'The weights, ease, hours and limits are assumptions of this kit for you to tune.')
    ws['A20'].font = K.f(9, False, '777777', True)
    ws['A20'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A20:B30')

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

    head(4, 5, 'RIVALS (as pages and AI answers write them)', ['#', 'Rival', 'Their domain'])
    for k, (n, dm) in enumerate(RIVALS):
        cell(6 + k, 4, f'Rival {k + 1}')
        cell(6 + k, 5, n, True)
        cell(6 + k, 6, dm, True)
    head(4, 13, 'RECLAIM SCORE WEIGHTS (add up to 100)', ['Factor', 'Weight'])
    for i, (n, w) in enumerate(WEIGHTS):
        cell(14 + i, 4, n)
        cell(14 + i, 5, w, True, '0')
    ws['D20'] = 'Total'
    ws['E20'] = '=SUM(E14:E19)'
    ws['E20'].fill, ws['E20'].font = K.FORMULA_FILL, K.f(10, True)
    head(4, OPP_FIRST - 1, 'OPPORTUNITY TYPES: WHAT TO DO, EASE AND HOURS (assumptions)', ['Opportunity type', 'What to do', '', 'Ease (1 to 3)', 'Hours'])
    for i, (n, todo, ease, hrs) in enumerate(OPPS):
        r = OPP_FIRST + i
        cell(r, 4, n)
        cell(r, 5, todo)
        ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=6)
        cell(r, 7, ease, ease is not None, '0')
        cell(r, 8, hrs, True, '0.0')
        ws.row_dimensions[r].height = 30
    lists = [('J', 'Found via', FOUND, 9), ('K', 'Site type', SITETYPES, 9), ('L', 'Sentiment', SENT, 3), ('M', 'Mention type', MTYPES, 9),
             ('N', 'Link status', LSTAT, 5), ('O', 'Outreach status', OSTAT, 7), ('P', 'Owner', OWNERS, 8), ('Q', 'Week', WEEKS, 8),
             ('R', 'Link found (rel)', RELS, 4)]
    ws['J4'] = 'LISTS (used by the dropdowns; add your own in the empty cells)'
    ws['J4'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in lists:
        ws[f'{col}5'] = h
        ws[f'{col}5'].font = K.f(9, True, '555555')
        for i in range(n):
            c = ws[f'{col}{6 + i}']
            c.value = vals[i] if i < len(vals) else None
            c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def log_sheet(wb):
    ws = wb.create_sheet('Mentions Log')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Mentions log', f'One row per page that mentions you. Rows 5 to {4 + len(MENTIONS)} are DEMO mentions for Kettlewise, a fictional tea brand (illustrative). 1,000 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Paste every mention you find: alerts, search operators, your monitoring or backlink tool, social listening, pages AI answers cite. '
                'Open each page once and choose the link status. The grey columns find the opportunity, score it and check the row.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [11, 16, 46, 32, 17, 17, 10, 17, 10, 10, 9, 11, 22, 26, 22, 8, 8, 8, 8, 8, 34, 8, 7, 10, 14, 30, 8] + [6] * 4
    K.header_row(ws, 4, ML_HEAD, formula_cols=ML_F, widths=widths)
    c = MC
    for r in range(ML_FIRST, ML_LAST + 1):
        i = r - ML_FIRST
        if i < len(MENTIONS):
            row = list(MENTIONS[i])
            row[0], row[11] = d(row[0]), d(row[11])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'C{r}=""'
        g = lambda h: f'{c[h]}{r}'
        x = f'SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(LOWER(TRIM(C{r})),"https://",""),"http://",""),"www.","")'
        f = {}
        f['Domain'] = f'=IF({e},"",LEFT({x},FIND("/",{x}&"/")-1))'
        dm = g('Domain')
        f['Own site?'] = f'=IF({e},"",IF(OR({dm}={SITE},E{r}="Your own site"),"Yes","No"))'
        for k in range(4):
            f[f'Rival {k + 1} named'] = f'=IF(OR({e},TRIM(M{r})="",{RIV[k]}=""),0,IF(ISNUMBER(SEARCH({RIV[k]},M{r})),1,0))'
        f['Rivals named'] = f'=IF({e},"",SUM({RFC[0]}{r}:{RFC[-1]}{r}))'
        f['Page age (days)'] = f'=IF(OR({e},L{r}=""),"",MAX(0,{DATE}-L{r}))'
        f['Links from this site'] = f'=IF({e},"",COUNTIFS({ml("Domain")},{dm},{ml("H")},"Linked")+COUNTIFS({ml("Domain")},{dm},{ml("H")},"Linked nofollow or sponsored"))'
        f['Mentions on this site'] = f'=IF({e},"",COUNTIF({ml("Domain")},{dm}))'
        f['Opportunity type'] = (
            f'=IF({e},"",IF({g("Own site?")}="Yes","{OPPS[0][0]}",IF(OR(H{r}="",H{r}="Not checked"),"{OPPS[1][0]}",'
            f'IF(G{r}="Negative","{OPPS[2][0]}",IF(OR(E{r}="Competitor site",COUNTIF({RDOM},{dm})>0),"{OPPS[3][0]}",'
            f'IF(H{r}="Linked","{OPPS[5][0]}",IF(H{r}="Linked nofollow or sponsored","{OPPS[6][0]}",'
            f'IF(E{r}="Forum or social","{OPPS[4][0]}",IF(H{r}="Link broken or wrong URL","{OPPS[7][0]}",'
            f'IF(F{r}="Misspelt name or URL","{OPPS[8][0]}",IF(F{r}="Data or study","{OPPS[9][0]}",'
            f'IF(E{r}="Directory or review site","{OPPS[10][0]}",IF(F{r}="Image or logo","{OPPS[11][0]}","{OPPS[12][0]}")))))))))))))')
        ot = g('Opportunity type')
        mt = f'MATCH({ot},{OPP_N},0)'
        f['Ease (1 to 3)'] = f'=IF({e},"",IFERROR(IF(INDEX({OPP_EASE},{mt})="","",INDEX({OPP_EASE},{mt})),""))'
        f['Hours'] = f'=IF({e},"",IFERROR(INDEX({OPP_HRS},{mt})+0,0))'
        ea, age = g('Ease (1 to 3)'), g('Page age (days)')
        fresh = f'IF(L{r}="",0.5,IF({age}<={FRESH},1,IF({age}<={OLD},0.5,0)))'
        f['Reclaim score (0 to 100)'] = (f'=IF(OR({e},NOT(ISNUMBER({ea}))),"",ROUND({W_AUTH}*MIN(100,N(I{r}))/100+{W_TRAF}*MIN(1,N(J{r})/{FULLTRAF})'
                                         f'+{W_REL}*N(K{r})/3+{W_FRESH}*{fresh}+{W_EASE}*{ea}/3+{W_NEW}*IF(N({g("Links from this site")})=0,1,0),0))')
        sc = g('Reclaim score (0 to 100)')
        f['Priority'] = (f'=IF({e},"",IF(ISNUMBER({sc}),IF({sc}>={P1},"P1: now",IF({sc}>={P2},"P2: this month",IF({sc}>={P3},"P3: this quarter","P4: later"))),'
                         f'IF(LEFT({ot},3)="You","Skip",IF(LEFT({ot},3)="Not","Check",IF(LEFT({ot},3)="Neg","Respond",IF(LEFT({ot},3)="Riv","Watch",'
                         f'IF(LEFT({ot},3)="For","Engage","Done")))))))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(FIND(".",{dm})),"Check the URL",IF(COUNTIF({ml("C")},C{r})>1,"Duplicate URL",IF(A{r}="","Add the date found",'
                           f'IF(A{r}>{DATE},"Date is after Today on Settings",IF(H{r}="","Choose the link status",IF(E{r}="","Choose the site type",'
                           f'IF(AND(ISNUMBER({sc}),K{r}=""),"Add the relevance",IF(AND(I{r}<>"",OR(N(I{r})<0,N(I{r})>100)),"Authority must be 0 to 100","OK")))))))))')
        f['Rank (helper)'] = f'=IF(ISNUMBER({sc}),{sc}-ROW()/100000,"")'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: ML_HEAD.index(h) + 1
    K.style_body(ws, ML_FIRST, ML_LAST, len(ML_HEAD), formula_cols=ML_F,
                 number_formats={1: 'dd mmm yyyy', 9: '0', 10: '#,##0', 11: '0', 12: 'dd mmm yyyy', idx('Page age (days)'): '0',
                                 idx('Hours'): '0.0', idx('Reclaim score (0 to 100)'): '0', idx('Rank (helper)'): '0.00000'},
                 wrap_cols=(3, 4, 13, 14, idx('Opportunity type'), idx('Data check')))
    K.dropdown(ws, f'B{ML_FIRST}:B{ML_LAST}', f'{S}!$J$6:$J$14')
    K.dropdown(ws, f'E{ML_FIRST}:E{ML_LAST}', f'{S}!$K$6:$K$14')
    K.dropdown(ws, f'F{ML_FIRST}:F{ML_LAST}', f'{S}!$M$6:$M$14')
    K.dropdown(ws, f'G{ML_FIRST}:G{ML_LAST}', f'{S}!$L$6:$L$8')
    K.dropdown(ws, f'H{ML_FIRST}:H{ML_LAST}', f'{S}!$N$6:$N$10', 'Open the page once. Linked means a normal link to your site.')
    K.whole_number(ws, f'I{ML_FIRST}:I{ML_LAST}', 0, 100, 'Use any 0 to 100 site score (DR, DA, Authority Score). Leave blank if unknown.')
    K.dropdown(ws, f'K{ML_FIRST}:K{ML_LAST}', '"1,2,3"', '3 a page your buyers read, 2 related, 1 passing mention.')
    ot = MC['Opportunity type']
    rng = f'{ot}{ML_FIRST}:{ot}{ML_LAST}'
    for start, fill, fc_ in (('Unl', 'F8D7D3', '9B2C1F'), ('Bro', 'F8D7D3', '9B2C1F'), ('Mis', 'F8D7D3', '9B2C1F'), ('Dat', 'F8D7D3', '9B2C1F'),
                             ('Ima', 'FCE5CD', '1F1F1F'), ('Dir', 'FCE5CD', '1F1F1F'), ('Neg', '9B2C1F', 'FFFFFF'), ('Lin', 'B7E4A0', '1F1F1F'),
                             ('For', 'FFF4CC', '1F1F1F'), ('Riv', 'FFF4CC', '1F1F1F'), ('Not', 'EEEEEE', '555555'), ('You', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(rng, FormulaRule(formula=[f'LEFT({ot}{ML_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    sc = MC['Reclaim score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{ML_FIRST}:{sc}{ML_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    pc = MC['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('P4', 'EEEEEE', '555555'),
                             ('Re', '9B2C1F', 'FFFFFF'), ('Do', 'B7E4A0', '1F1F1F'), ('En', 'FFF4CC', '1F1F1F'), ('Ch', 'FCE5CD', '1F1F1F')):
        ws.conditional_formatting.add(f'{pc}{ML_FIRST}:{pc}{ML_LAST}', FormulaRule(formula=[f'LEFT({pc}{ML_FIRST},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    ws.conditional_formatting.add(f'G{ML_FIRST}:G{ML_LAST}', CellIsRule(operator='equal', formula=['"Negative"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = MC['Data check']
    ws.conditional_formatting.add(f'{dc}{ML_FIRST}:{dc}{ML_LAST}', FormulaRule(formula=[f'AND({dc}{ML_FIRST}<>"",{dc}{ML_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for col in RFC + [MC['Rank (helper)']]:
        ws.column_dimensions[col].hidden = True
    ws.freeze_panes = 'D5'
    ws.auto_filter.ref = f'A4:{MC["Data check"]}{ML_LAST}'
    return ws


def sov_sheet(wb):
    ws = wb.create_sheet('Share of Voice')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Share of voice', f'Web mentions and AI answer mentions, month by month. Rows 5 to {4 + len(SOV)} are DEMO numbers (illustrative). 24 months ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Count web mentions for you and each rival with the same tool and the same search every month, so the months compare. '
                'For AI, run the same set of buyer prompts each month and count answers that name you and your top rival.')
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['Month (first day)', 'Your web mentions'] + [f'Rival {k + 1} web mentions' for k in range(4)] + \
           ['AI prompts tested', 'AI answers naming you', 'AI answers naming your top rival', 'Web share of voice', 'Change vs last month (points)',
            'Top rival on the web', 'AI mention rate (you)', 'AI mention rate (top rival)', 'Mentions logged in this kit', 'Status']
    fc = tuple(range(10, 17))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[12, 10, 10, 10, 10, 10, 9, 10, 11, 10, 11, 14, 10, 10, 10, 40])
    for k in range(4):
        ws.cell(row=4, column=3 + k, value=f'={RIV[k]}&" web mentions"')
    for r in range(SV_FIRST, SV_LAST + 1):
        i = r - SV_FIRST
        if i < len(SOV):
            row = list(SOV[i])
            row[0] = d(row[0])
            for col, v in enumerate(row, 1):
                ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        first = r == SV_FIRST
        ws[f'J{r}'] = f'=IF(OR({e},SUM(B{r}:F{r})=0),"",B{r}/SUM(B{r}:F{r}))'
        ws[f'K{r}'] = '=""' if first else f'=IF(OR({e},J{r}="",N(J{r - 1})=0),"",ROUND((J{r}-J{r - 1})*100,1))'
        ws[f'L{r}'] = f'=IF(OR({e},MAX(C{r}:F{r})=0),"",INDEX({RIVNAMES},MATCH(MAX(C{r}:F{r}),C{r}:F{r},0)))'
        ws[f'M{r}'] = f'=IF(OR({e},N(G{r})=0),"",H{r}/G{r})'
        ws[f'N{r}'] = f'=IF(OR({e},N(G{r})=0),"",I{r}/G{r})'
        ws[f'O{r}'] = f'=IF({e},"",COUNTIFS({ml("A")},">="&A{r},{ml("A")},"<"&DATE(YEAR(A{r}),MONTH(A{r})+1,1)))'
        if first:
            ws[f'P{r}'] = f'=IF({e},"","First month: this is your baseline")'
        else:
            ws[f'P{r}'] = (f'=IF({e},"",IF(OR(J{r}="",J{r - 1}=""),"Add the web counts",IF(J{r}>=J{r - 1},"Web share up","Web share down")&'
                           f'IF(OR(M{r}="",M{r - 1}=""),"",IF(M{r}>=M{r - 1},", AI rate up",", AI rate down"))&IF(AND(M{r}<>"",N{r}<>"",M{r}<N{r}),". Top rival still named more in AI answers","")))')
    K.style_body(ws, SV_FIRST, SV_LAST, len(head), formula_cols=fc, number_formats={1: 'mmm yyyy', 10: '0%', 11: '0.0', 13: '0%', 14: '0%', 15: '0'}, wrap_cols=(16,))
    ws.conditional_formatting.add(f'K{SV_FIRST}:K{SV_LAST}', CellIsRule(operator='greaterThan', formula=['0'], font=Font(name=K.FONT, bold=True, color='3D7F12')))
    ws.conditional_formatting.add(f'K{SV_FIRST}:K{SV_LAST}', CellIsRule(operator='lessThan', formula=['0'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'J{SV_FIRST}:J{SV_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.25, mid_color='FFF4CC', end_type='num', end_value=0.5, end_color='8BC34A'))
    ch = LineChart()
    ch.title = 'Web share of voice and AI mention rate'
    ch.y_axis.title = 'Share'
    ch.y_axis.numFmt = '0%'
    ch.height, ch.width = 8, 18
    for col in (10, 13, 14):
        ch.add_data(Reference(ws, min_col=col, min_row=4, max_row=4 + len(SOV)), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=5, max_row=4 + len(SOV)))
    ch.x_axis.number_format = 'mmm yyyy'
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    for s, col in zip(ch.series, [K.GREEN, '2B2B2B', 'E07A5F']):
        s.graphicalProperties.line.solidFill = col
        s.graphicalProperties.line.width = 28000
        s.smooth = False
    ws.add_chart(ch, 'R4')
    ws.freeze_panes = 'B5'
    return ws


def outreach_sheet(wb):
    ws = wb.create_sheet('Outreach Tracker')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Outreach tracker', 'One row per mention you act on. Pick the page and the template; the type, score, hours, follow up date and next step fill in.')
    head = ['Page URL', 'Contact or route', 'Template', 'Owner', 'Week', 'Status', 'Sent on', 'Link added on', 'Link found (rel)',
            'Domain', 'Opportunity type', 'Reclaim score', 'Priority', 'Hours', 'Follow up on', 'Next step']
    fc = tuple(range(10, 17))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[44, 28, 20, 15, 9, 11, 11, 11, 14, 22, 30, 9, 12, 7, 11, 36])
    m = lambda r: f'MATCH(A{r},{ml("C")},0)'
    for r in range(OT_FIRST, OT_LAST + 1):
        i = r - OT_FIRST
        if i < len(OUTREACH):
            for col, v in enumerate(OUTREACH[i], 1):
                if col in (7, 8):
                    v = d(v)
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        ws[f'J{r}'] = f'=IF({e},"",IFERROR(INDEX({ml("Domain")},{m(r)}),"Page not on the Mentions Log"))'
        ws[f'K{r}'] = f'=IF({e},"",IFERROR(INDEX({ml("Opportunity type")},{m(r)}),""))'
        ws[f'L{r}'] = f'=IF({e},"",IFERROR(INDEX({ml("Reclaim score (0 to 100)")},{m(r)}),""))'
        ws[f'M{r}'] = f'=IF({e},"",IFERROR(INDEX({ml("Priority")},{m(r)}),""))'
        ws[f'N{r}'] = f'=IF({e},"",IFERROR(INDEX({ml("Hours")},{m(r)})+0,0))'
        ws[f'O{r}'] = f'=IF(OR({e},G{r}=""),"",G{r}+{FOLLOW}*IF(F{r}="Followed up",2,1))'
        ws[f'P{r}'] = (f'=IF({e},"",IF(F{r}="To do","Not started",IF(F{r}="Declined","Declined: thank them and move on",'
                       f'IF(F{r}="Replied","Done: check the thread again next month",IF(F{r}="Link added",IF(H{r}="","Add the date the link was added",'
                       f'IF(I{r}="","Check the link and record its rel","Done: "&I{r}&" link added")),IF(G{r}="","Add the sent date",'
                       f'IF(F{r}="No reply","No reply: leave it and try the next page",IF(F{r}="Followed up",IF({DATE}>=O{r},"Close it: mark No reply",'
                       f'"Wait for a reply until "&TEXT(O{r},"dd mmm yyyy")),IF({DATE}>=O{r},"Follow up once now","Wait: follow up on "&TEXT(O{r},"dd mmm yyyy"))))))))))')
    K.style_body(ws, OT_FIRST, OT_LAST, len(head), formula_cols=fc, number_formats={7: 'dd mmm yyyy', 8: 'dd mmm yyyy', 12: '0', 14: '0.0', 15: 'dd mmm yyyy'},
                 wrap_cols=(1, 2, 11, 16))
    for r in range(OT_FIRST, OT_FIRST + len(OUTREACH)):
        ws.row_dimensions[r].height = 42
    K.dropdown(ws, f'A{OT_FIRST}:A{OT_LAST}', ml('C'), 'Page URLs from the Mentions Log.')
    K.dropdown(ws, f'C{OT_FIRST}:C{OT_LAST}', f'{TPS}!$A${TP_FIRST}:$A${TP_FIRST + 11}')
    K.dropdown(ws, f'D{OT_FIRST}:D{OT_LAST}', f'{S}!$P$6:$P$13')
    K.dropdown(ws, f'E{OT_FIRST}:E{OT_LAST}', f'{S}!$Q$6:$Q$13')
    K.dropdown(ws, f'F{OT_FIRST}:F{OT_LAST}', f'{S}!$O$6:$O$12')
    K.dropdown(ws, f'I{OT_FIRST}:I{OT_LAST}', f'{S}!$R$6:$R$9', 'Check the new link: a normal link, or nofollow, sponsored or ugc.')
    t = f'P{OT_FIRST}:P{OT_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(P{OT_FIRST},4)="Done"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(P{OT_FIRST},6)="Follow",LEFT(P{OT_FIRST},5)="Close")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(P{OT_FIRST},4)="Wait",LEFT(P{OT_FIRST},3)="Add",LEFT(P{OT_FIRST},2)="No",LEFT(P{OT_FIRST},8)="Declined",LEFT(P{OT_FIRST},5)="Check")'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws['R4'] = 'WEEKLY OUTREACH HOURS'
    ws['R4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Week', 'Hours planned', 'Capacity', 'Status']):
        cc = ws.cell(row=5, column=18 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(len(WEEKS)):
        r = 6 + i
        ws.cell(row=r, column=18, value=f'={S}!Q{6 + i}')
        ws.cell(row=r, column=19, value=f'=SUMIF($E${OT_FIRST}:$E${OT_LAST},R{r},$N${OT_FIRST}:$N${OT_LAST})').number_format = '0.0'
        ws.cell(row=r, column=20, value=f'={HOURS}').number_format = '0.0'
        ws.cell(row=r, column=21, value=f'=IF(S{r}=0,"Free",IF(S{r}>T{r},"Over capacity by "&TEXT(S{r}-T{r},"0.0")&" hours","OK"))')
        for cc in range(18, 22):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10)
    for col, w in zip(['Q', 'R', 'S', 'T', 'U'], [3, 12, 10, 9, 26]):
        ws.column_dimensions[col].width = w
    ws.conditional_formatting.add('U6:U13', FormulaRule(formula=['LEFT(U6,4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:P{OT_LAST}'
    return ws


def templates_sheet(wb):
    ws = wb.create_sheet('Email Templates')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Email templates', 'Short, honest templates. Replace every [square bracket], add one specific line about their page, and send each one personally.')
    K.header_row(ws, 4, ['Template', 'When to use it', 'Subject line', 'Message'], widths=[22, 34, 40, 100])
    for i, (n, when, subj, body) in enumerate(TEMPLATES):
        r = TP_FIRST + i
        for col, v in enumerate([n, when, subj, body], 1):
            c = ws.cell(row=r, column=col, value=v)
            c.font = K.f(10, col == 1)
            c.alignment = Alignment(wrap_text=True, vertical='top')
            c.border = K.BORDER
            c.fill = K.INPUT_FILL
        ws.row_dimensions[r].height = 15 * (body.count('\n') + 2 + len(body) // 95)
    r = TP_FIRST + len(TEMPLATES) + 1
    for k, line in enumerate([
        'Rules for every message: one specific, true line about their page; one clear request; the exact URL; one follow up at most; never offer money, goods or a link swap for a link.',
        'Paid placements are fine for advertising, but the link must be qualified with rel="sponsored" or rel="nofollow" (Google spam policies).',
        'Add your own templates in the empty rows above row ' + str(TP_FIRST + 12) + '; they appear in the Outreach Tracker dropdown.',
    ]):
        c = ws.cell(row=r + k, column=1, value=line)
        c.font = K.f(9, False, '555555', True)
        ws.merge_cells(start_row=r + k, start_column=1, end_row=r + k, end_column=4)
    ws.freeze_panes = 'A5'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


def bar(ws, title, ytitle, cat_col, val_col, r1, r2, anchor, color, horiz, h=7.5, w=17):
    ch = BarChart()
    ch.type = 'bar' if horiz else 'col'
    ch.title = title
    ch.y_axis.title = ytitle
    ch.add_data(Reference(ws, min_col=val_col, min_row=r1, max_row=r2), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=cat_col, min_row=r1, max_row=r2))
    ch.legend = None
    ch.height, ch.width = h, w
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.series[0].graphicalProperties.solidFill = color
    ws.add_chart(ch, anchor)


OT_TOP = 18


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHI', [46, 14, 3, 40, 34, 9, 12, 3, 3]):
        ws.column_dimensions[col].width = w
    OF, OP = f'{OTS}!$F${OT_FIRST}:$F${OT_LAST}', f'{OTS}!$P${OT_FIRST}:$P${OT_LAST}'
    n = f'COUNTIF({ml("C")},"?*")'
    ot, lk = ml('Opportunity type'), ml('H')
    last = f'MATCH(9.99E+307,{SVS}!$A${SV_FIRST}:$A${SV_LAST})'
    sv = lambda col: f'INDEX({SVS}!${col}${SV_FIRST}:${col}${SV_LAST},{last})'
    checked = f'(COUNTIF({lk},"Linked")+COUNTIF({lk},"Linked nofollow or sponsored")+COUNTIF({lk},"Unlinked")+COUNTIF({lk},"Link broken or wrong URL"))'
    reclaim = '+'.join(f'COUNTIF({ot},"{o[0]}")' for o in OPPS[7:])
    kpis = [
        ('Mentions logged', f'={n}', '0'),
        ('Different sites', f'=SUMPRODUCT(({ml("Domain")}<>"")/COUNTIF({ml("Domain")},{ml("Domain")}&""))', '0'),
        ('Checked mentions that link to you (any link)', f'=IFERROR((COUNTIF({lk},"Linked")+COUNTIF({lk},"Linked nofollow or sponsored"))/{checked},"")', '0%'),
        ('Mentions not checked yet', f'=COUNTIF({ot},"Not checked*")', '0'),
        ('Reclaim opportunities (unlinked, broken, misspelt, data, image, directory)', f'={reclaim}', '0'),
        ('P1 opportunities (work on now)', f'=COUNTIF({ml("Priority")},"P1*")', '0'),
        ('Negative mentions to respond to', f'=COUNTIF({ot},"Negative*")', '0'),
        ('Forum and social threads to join', f'=COUNTIF({ot},"Forum*")', '0'),
        ('Positive share of mentions', f'=IFERROR(COUNTIF({ml("G")},"Positive")/{n},"")', '0%'),
        ('Mentions that also name a rival', f'=COUNTIF({ml("Rivals named")},">0")', '0'),
        ('Outreach not started', f'=COUNTIF({OF},"To do")', '0'),
        ('Outreach sent, waiting', f'=COUNTIF({OF},"Sent")+COUNTIF({OF},"Followed up")', '0'),
        ('Follow ups due now', f'=COUNTIF({OP},"Follow up once now")+COUNTIF({OP},"Close it*")', '0'),
        ('Links added', f'=COUNTIF({OF},"Link added")', '0'),
        ('Link win rate (added / sent)', f'=IFERROR(COUNTIF({OF},"Link added")/(COUNTIF({OF},"Sent")+COUNTIF({OF},"Followed up")+COUNTIF({OF},"Link added")+COUNTIF({OF},"Declined")+COUNTIF({OF},"No reply")),"")', '0%'),
        ('Latest month', f'=IFERROR(INDEX({SVS}!$A${SV_FIRST}:$A${SV_LAST},{last}),"")', 'mmm yyyy'),
        ('Web share of voice, latest month', f'=IFERROR({sv("J")},"")', '0%'),
        ('Change vs last month (points)', f'=IFERROR({sv("K")},"")', '0.0'),
        ('AI mention rate, latest month', f'=IFERROR({sv("M")},"")', '0%'),
        ('Top rival AI mention rate, latest month', f'=IFERROR({sv("N")},"")', '0%'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'TOP 10 MENTIONS TO RECLAIM (by reclaim score)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Page', 'Opportunity type', 'Score', 'Priority'])
    rk = ml('Rank (helper)')
    for k in range(1, 11):
        r = 5 + k
        mt = f'MATCH(LARGE({rk},{k}),{rk},0)'
        for j, col in enumerate(['C', 'Opportunity type', 'Reclaim score (0 to 100)', 'Priority']):
            cell = ws.cell(row=r, column=4 + j, value=f'=IFERROR(INDEX({ml(col)},{mt}),"")')
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, j == 0)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
            cell.number_format = '0' if j == 2 else '@'
        ws.row_dimensions[r].height = 30
    ws.cell(row=OT_TOP - 1, column=4, value='MENTIONS BY OPPORTUNITY TYPE').font = K.f(10, True, K.DEEP)
    head_cells(ws, OT_TOP, 4, ['Opportunity type', 'Mentions'])
    for i in range(len(OPPS)):
        r = OT_TOP + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!D{OPP_FIRST + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({ot},D{r})')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    t2 = OT_TOP + len(OPPS) + 4
    ws.cell(row=t2 - 1, column=4, value='MENTIONS FOUND, LAST 6 MONTHS').font = K.f(10, True, K.DEEP)
    head_cells(ws, t2, 4, ['Month', 'Mentions found'])
    for i in range(6):
        r = t2 + 1 + i
        k = 5 - i
        ws.cell(row=r, column=4, value=f'=DATE(YEAR({DATE}),MONTH({DATE})-{k},1)').number_format = 'mmm yyyy'
        ws.cell(row=r, column=5, value=f'=COUNTIFS({ml("A")},">="&D{r},{ml("A")},"<"&DATE(YEAR(D{r}),MONTH(D{r})+1,1))')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill = K.BORDER, K.FORMULA_FILL
    bar(ws, 'Mentions by opportunity type', 'Mentions', 4, 5, OT_TOP + 1, OT_TOP + len(OPPS), 'H4', 'E07A5F', True, h=10, w=18)
    bar(ws, 'Mentions found per month', 'Mentions', 4, 5, t2 + 1, t2 + 6, 'H26', K.GREEN, False, w=18)
    return ws


def build(path, asset, url):
    wb = K.new_book()
    log_sheet(wb)
    sov_sheet(wb)
    outreach_sheet(wb)
    templates_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Kettlewise, KettleClub, Asha Menon, the rivals (Leafloop, ChaiCrate, BrewNest, TeaTrail), every .example site, URL, mention, '
                      'authority score, traffic figure, share of voice count and outreach result in the demo are fictional and illustrative. Reddit and Quora '
                      'appear only as examples of forum sites, not as real data.', ''),
        ('Weights, ease, hours and limits', 'The reclaim score weights, the ease and hours per opportunity type, the 90 day fresh window, the 365 day old limit, '
                                            'the 5,000 visit full marks, the priority thresholds, the 7 day follow up and the weekly hours are assumptions of this kit. Tune them on Settings.', ''),
        ('Why mentions matter in AI search', 'Ahrefs (75,000 brands, published May 2025) found branded web mentions had the strongest correlation with brand visibility in '
                                             'AI Overviews (0.664), ahead of branded anchors (0.527), branded search volume (0.392) and Domain Rating (0.326). Correlation, not proof of cause.',
         'https://ahrefs.com/blog/ai-overview-brand-correlation/'),
        ('Paid and qualified links', 'Google says paid links for advertising or sponsorship are fine when qualified with rel="nofollow" or rel="sponsored"; '
                                     'buying or selling links for ranking purposes is link spam.', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Fresh pages first', 'Ahrefs notes that authors are often more likely to add your link if you reach out soon after they publish, which is why freshness is a factor.',
         'https://ahrefs.com/blog/unlinked-mentions/'),
    ])
    K.start_here(
        wb, 'Brand Mentions Kit',
        [
            'This workbook turns brand mentions into results. You log every page that names your brand, product or people, open it once and record whether it links to you. '
            'The sheet sorts each mention into an opportunity: unlinked, broken link, misspelt name, data or image used without credit, directory, forum thread, negative mention, rival page or already linked.',
            f'Reclaim types get a score from site authority, traffic, relevance, freshness, ease and whether the site already links to you, then a priority. '
            f'Seven honest email templates, an Outreach Tracker with one follow up and a monthly share of voice tab for web and AI answers complete the kit. '
            f'A worked demo for a fictional tea brand ({len(MENTIONS)} mentions, {len(SOV)} months, {len(OUTREACH)} outreach rows) shows every formula working.',
        ],
        [
            ('Mentions Log', 'One row per page that mentions you, 1,000 rows ready. Domain, page age, links from the site, opportunity type, ease, hours, reclaim score, priority and a data check.'),
            ('Share of Voice', 'Monthly web mentions for you and 4 rivals, and the share of AI answers that name you and your top rival, with trend, status and a chart.'),
            ('Outreach Tracker', 'Who to contact, with which template, one follow up only, link checks after a win and a weekly hours check.'),
            ('Email Templates', '7 short templates: unlinked mention, broken link, misspelt name, data source, image credit, reply to a complaint and thank you.'),
            ('Dashboard', '20 key numbers, the top 10 mentions to reclaim, mentions by opportunity type and per month, with charts.'),
            ('Settings', 'Your brand and 2 other spellings, your domain, 4 rivals, rules, weights, opportunity types with ease and hours, and lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to find, sort and answer mentions, including a 5 prompt chained workflow.'),
            ('Checklist', 'The monthly mention cycle as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab. Then clear the yellow demo cells on Mentions Log, Share of Voice and Outreach Tracker.',
            'On Settings, type your brand, up to 2 other spellings or product names, your domain and 4 rivals. Set today\'s date.',
            'Set up free monitoring: Google Alerts for your brand in quotes, a search operator that leaves out your own site, and your backlink or mention tool if you have one.',
            'Log every mention. Open each page once and choose the site type, mention type, sentiment and link status.',
            'Respond to negative mentions first. Then work from the top of the Dashboard list, using the matching email template.',
            'Track every message on the Outreach Tracker. Follow up once, never more, and record the link and its rel when it is added.',
            'Every month, add your web and AI answer counts on Share of Voice and compare them with your rivals.',
        ],
        url,
    )
    order = ['Start Here', 'Mentions Log', 'Share of Voice', 'Outreach Tracker', 'Email Templates', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Mentions Log', 'header_row': 4, 'rows': 12,
           'cols': [4, 6, 8, len(ML_IN) + 1, len(ML_IN) + 7, len(ML_IN) + 10, len(ML_IN) + 11],
           'formula_idx': [3, 4, 5, 6]}


def check(wb):
    """Assert the worked examples used in the guide."""
    lg = wb['Mentions Log']
    v = {}
    for i in range(len(MENTIONS)):
        r = ML_FIRST + i
        v[MENTIONS[i][2]] = {h: lg[f'{MC[h]}{r}'].value for h in ML_HEAD}
        assert v[MENTIONS[i][2]]['Data check'] == 'OK', (r, v[MENTIONS[i][2]]['Data check'])
    g = lambda part: next(x for u, x in v.items() if part in u)
    t = g('teatalk.example/best')
    assert t['Opportunity type'] == 'Unlinked: ask for a link' and t['Reclaim score (0 to 100)'] == 81 and t['Priority'] == 'P1: now' and t['Page age (days)'] == 19, t
    assert t['Rivals named'] == 2 and t['Links from this site'] == 0 and t['Mentions on this site'] == 2, t
    nd = g('indian-tea-drinking-survey')
    assert nd['Opportunity type'] == 'Data cited, no link: ask for a source link' and nd['Links from this site'] == 1 and nd['Reclaim score (0 to 100)'] == 79, nd
    fo = g('foodiesofindia')
    assert fo['Opportunity type'] == 'Broken link: ask for a fix' and fo['Reclaim score (0 to 100)'] == 56 and fo['Priority'] == 'P2: this month', fo
    hc = g('homecafe')
    assert hc['Opportunity type'] == 'Misspelt name or URL: ask to correct' and hc['Reclaim score (0 to 100)'] == 61, hc
    assert g('designmag')['Reclaim score (0 to 100)'] == 71 and g('designmag')['Opportunity type'] == 'Image without credit: ask for credit'
    assert g('localdir')['Opportunity type'] == 'Directory: claim or update the listing' and g('localdir')['Reclaim score (0 to 100)'] == 52
    assert g('wellnessjournal')['Reclaim score (0 to 100)'] == 72 and g('healthyhabits')['Reclaim score (0 to 100)'] == 65 and g('podcastindia')['Reclaim score (0 to 100)'] == 62
    assert g('brewblog')['Reclaim score (0 to 100)'] == 33 and g('cityfoodie')['Reclaim score (0 to 100)'] == 32 and g('marketingmint')['Reclaim score (0 to 100)'] == 51
    assert g('kettlewise_delivery_late')['Opportunity type'] == 'Negative: reply or correct first' and g('kettlewise_delivery_late')['Priority'] == 'Respond'
    assert g('bloggerchai')['Opportunity type'] == 'Negative: reply or correct first'
    assert g('best_indian_subscription')['Opportunity type'] == 'Forum or social: reply as yourself' and g('best_indian_subscription')['Priority'] == 'Engage'
    assert g('leafloop-vs')['Opportunity type'] == 'Rival page: publish your own comparison' and g('leafloop-vs')['Priority'] == 'Watch'
    assert g('giftguide')['Opportunity type'] == 'Linked (nofollow or sponsored): leave it' and g('giftguide')['Priority'] == 'Done'
    assert g('kettlewise.example/press')['Opportunity type'] == 'Your own site: skip' and g('masala-chai')['Opportunity type'] == 'Not checked: open the page'
    sv = wb['Share of Voice']
    last = SV_FIRST + len(SOV) - 1
    assert round(sv[f'J{last}'].value, 3) == round(38 / 136, 3) and sv[f'K{last}'].value == 3.5 and sv[f'L{last}'].value == 'Leafloop', (sv[f'J{last}'].value, sv[f'K{last}'].value)
    assert sv[f'M{last}'].value == 0.35 and sv[f'N{last}'].value == 0.7 and sv[f'O{last}'].value == 12, (sv[f'M{last}'].value, sv[f'O{last}'].value)
    assert sv[f'P{last}'].value == 'Web share up, AI rate up. Top rival still named more in AI answers', sv[f'P{last}'].value
    o = wb['Outreach Tracker']
    q = [o[f'P{OT_FIRST + i}'].value for i in range(len(OUTREACH))]
    assert q[0] == 'Follow up once now' and q[1] == 'Done: Followed (no rel) link added' and q[2] == 'Wait: follow up on 05 Dec 2026', q
    assert q[3] == 'Not started' and q[5] == 'Close it: mark No reply' and q[7] == 'Declined: thank them and move on', q
    assert o['S6'].value == 3.5 and o['U6'].value == 'Over capacity by 0.5 hours' and o['S7'].value == 1.5, (o['S6'].value, o['U6'].value)
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 25)}
    assert k['Mentions logged'] == len(MENTIONS) and k['P1 opportunities (work on now)'] == 7 and k['Link win rate (added / sent)'] == 0.2, k
    assert dsh['D6'].value == MENTIONS[0][2] and dsh['F6'].value == 81, (dsh['D6'].value, dsh['F6'].value)
    assert wb['Settings']['E20'].value == 100
    return v, k
