"""Content Repurposing Kit workbook (asset 24).

Source Library: one row per original piece (article, guide, webinar, research). It scores how worth repurposing each
source is (proven traffic, conversions, evergreen, business value, unique assets, rest since last repurposed), gives a
status (repurpose now, refresh first, resting, queue, low priority, skip) and rolls up the pieces made from it.
Repurpose Plan (500 rows): one row per derivative piece (LinkedIn post, carousel, thread, Short, newsletter...).
It counts characters against each channel's limit, checks the link back and UTM tags, pulls hours, works out
engagement and click rates, judges the result against a channel target and gives the next step.
Calendar: weekly hours against capacity and the next pieces to publish. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

SL_FIRST, SL_LAST = 5, 104       # Source Library (100 rows)
RP_FIRST, RP_LAST = 5, 504       # Repurpose Plan (500 rows)
S = 'Settings'
SLS, RPS = "'Source Library'", "'Repurpose Plan'"

RULES = [
    ('Your brand name', 'PayNest', '@'),
    ('Your website domain (no https, no www)', 'paynest.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 2), 'dd mmm yyyy'),
    ('Organic clicks in the last 3 months that earn full traffic marks', 1500, '#,##0'),
    ('Conversions in the last 3 months that earn full marks', 15, '0'),
    ('Unique assets that earn full marks', 4, '0'),
    ('Rest days after a source was last repurposed', 60, '0'),
    ('A source counts as fresh for this many days after its last update', 365, '0'),
    ('Repurpose now when the score is at least', 70, '0'),
    ('Queue for this quarter when at least (below = Low priority)', 50, '0'),
    ('Days after publishing before you judge the result', 7, '0'),
    ('Winner when the engagement rate is at least this many times the target', 1.5, '0.0'),
    ('First week of the calendar starts on (a Monday)', datetime.date(2026, 11, 30), 'dd mmm yyyy'),
    ('Hours available for repurposing per week', 6, '0.0'),
]
(BRAND, SITE, DATE, FULLC, FULLV, FULLA, REST, FRESHD, P1, P2, RESD, WIN, START, HOURS) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
W = [('Proven traffic', 25), ('Conversions', 20), ('Evergreen', 20), ('Business value', 15), ('Unique assets', 10), ('Rest since last repurposed', 10)]
WC = [f'{S}!$E${5 + i}' for i in range(len(W))]
CF = 15  # first channel row on Settings
# channel, format, hard limit, suggested max (assumption), link rule, hours (assumption), target engagement rate (assumption), note
CHANNELS = [
    ('LinkedIn post', 'Text post', 3000, 1300, 'In post', 1, 0.03, 'Limit 3,000 characters for pages and profiles (Buffer).'),
    ('LinkedIn carousel (PDF)', 'Document post', 3000, 600, 'In post', 3, 0.04, 'Caption limit as a LinkedIn post. Slides carry the content.'),
    ('X post', 'Short text', 280, 240, 'In post', 0.5, 0.01, '280 for free accounts, 25,000 for paid accounts (Buffer).'),
    ('X thread (first post)', 'Thread', 280, 260, 'In post', 1.5, 0.01, 'Paste the first post. Each post has its own 280 limit.'),
    ('Threads post', 'Short text', 500, 400, 'In post', 0.5, 0.02, 'Limit 500 (Buffer).'),
    ('Bluesky post', 'Short text', 300, 260, 'In post', 0.5, 0.02, 'Limit 300 (Buffer).'),
    ('Instagram carousel', 'Image slides', 2200, 125, 'In bio or stories', 3, 0.04, 'Caption 2,200; shows about 3 lines before more, so 125 suggested (HubSpot).'),
    ('Instagram Reel', 'Short video', 2200, 125, 'In bio or stories', 4, 0.05, 'Caption 2,200. Buffer counts each line break as 2 on Instagram.'),
    ('Facebook post', 'Text or image post', 63206, 250, 'In post', 0.5, 0.02, 'Status limit 63,206 (HubSpot).'),
    ('YouTube Short', 'Vertical video up to 3 min', 5000, 300, 'In description', 4, 0.04, 'Up to 3 minutes, square or vertical (YouTube Help). Title 100.'),
    ('YouTube video', 'Long video', 5000, 1500, 'In description', 10, 0.03, 'Description 5,000, title 100 (Buffer).'),
    ('Pinterest pin', 'Image pin', 500, 300, 'In post', 1, 0.01, 'Description 500, title 100 (Buffer).'),
    ('Email newsletter', 'Email', None, 2500, 'In post', 2, 0.05, 'Type opens as impressions and clicks as engagements.'),
    ('Community answer (Reddit, Quora)', 'Answer', None, 1500, 'Only if allowed', 1, 0.02, 'Follow each community\'s rules on links.'),
    ('Infographic or slides', 'Image or deck', None, None, 'In post', 3, 0.03, 'Shared on your site and in posts.'),
]
CL = CF + len(CHANNELS) - 1
CH_N, CH_FMT, CH_HARD, CH_SUG, CH_LINK, CH_HRS, CH_TGT = (f'{S}!${c}${CF}:${c}${CL}' for c in 'DEFGHIJ')
TYPES = ['Blog post', 'Guide', 'Checklist', 'Webinar', 'Podcast', 'Case study', 'Research report', 'News']
EVER = ['Yes', 'Partly', 'No']
PSTAT = ['Idea', 'Drafting', 'Ready', 'Scheduled', 'Published']
OWNERS = ['Asha (content)', 'Rohan (social)', 'Meera (video)', 'Freelancer']

# Demo: PayNest, a fictional payroll app for small businesses in India (paynest.example). All numbers are illustrative.
U = 'https://paynest.example/'
SOURCES = [
    # title, url, type, topic, published, last updated, clicks, conversions, evergreen, value, assets, last repurposed, notes
    ('CTC to in hand salary guide', U + 'ctc-to-in-hand-salary/', 'Guide', 'Salary', '2025-04-10', '2026-08-10', 2400, 12, 'Yes', 3, 4, None, 'Top traffic page'),
    ('PF and ESI rules for small businesses', U + 'pf-esi-rules/', 'Guide', 'Compliance', '2024-09-01', '2025-06-01', 1300, 9, 'Partly', 3, 3, None, 'Rates and limits may have changed'),
    ('Month end payroll checklist', U + 'month-end-payroll-checklist/', 'Checklist', 'Payroll process', '2025-02-01', '2026-10-02', 900, 12, 'Yes', 3, 3, '2026-11-10', ''),
    ('Form 16 explained', U + 'form-16-explained/', 'Guide', 'Tax', '2024-12-01', '2026-05-15', 1800, 6, 'Partly', 2, 2, '2026-06-01', ''),
    ('Webinar: payroll mistakes we see every month', U + 'webinars/payroll-mistakes/', 'Webinar', 'Payroll process', '2026-09-20', None, 150, 4, 'Yes', 3, 5, None, '45 minutes, 7 mistakes, live Q and A'),
    ('Freelancer vs employee payroll', U + 'freelancer-vs-employee/', 'Blog post', 'Hiring', '2026-03-05', None, 300, 1, 'Yes', 2, 1, None, ''),
    ('2026 small business salary survey', U + 'salary-survey-2026/', 'Research report', 'Salary', '2026-07-01', None, 1100, 8, 'Partly', 3, 5, None, 'Our own data from 1,200 businesses (demo)'),
    ('New labour codes: what changes', U + 'news/labour-codes/', 'News', 'Compliance', '2025-11-25', None, 200, 0, 'No', 1, 1, None, ''),
]
T1, T2, T3, T4, T5, T6, T7, T8 = (s[0] for s in SOURCES)
UTM = '?utm_source={}&utm_medium={}&utm_campaign=repurpose'
DRAFT_LI = ('Most people read only one number on their payslip. Then they wonder why it is smaller than the offer letter.\n\n'
            'Here is what sits between your CTC and your in hand salary:\n\n'
            '1. Employer PF is part of CTC but never reaches your account.\n'
            '2. Gratuity is often counted in CTC but paid only when you leave.\n'
            '3. Your own PF, professional tax and TDS come out of gross pay.\n\n'
            'So a 9 lakh CTC can mean a monthly credit far below 75,000.\n\n'
            'We wrote a full guide with a worked example and a calculator. Link below.')
DRAFT_X = ('Your CTC is not your salary. Employer PF, gratuity and variable pay sit inside it, and PF, professional tax and TDS come '
           'out of what is left. A thread on reading your payslip in 2 minutes:')
DRAFT_SHORT = ('CTC vs in hand salary in under a minute. We break a 9 lakh offer into what you actually get each month. '
               'Full guide and calculator: link below.')
DRAFT_MAIL = ('Subject: The payslip line that confuses every new hire\n\n'
              'Hi there,\n\nEvery month our support team gets the same question from new employees: why is my salary lower than my offer?\n\n'
              'The answer is almost always the gap between CTC and in hand pay. Employer PF, gratuity and variable pay are counted in CTC. '
              'Employee PF, professional tax and TDS come out of gross pay.\n\n'
              'Send this to your team before the next payroll run. It saves a lot of awkward messages.\n\n'
              'Read the full guide (with a worked example): link\n\nTeam PayNest')
DRAFT_X2 = ('We asked 1,200 small businesses what salary hike they plan for 2026. The most common answer surprised us: it was lower '
            'than 2025 for most service businesses but higher for manufacturing. Full numbers, charts and the method are in our 2026 '
            'salary survey. Here is the one chart every founder should see:')
DRAFT_YT = ('Seven payroll mistakes we see every month at small businesses, and how to avoid each one. Recorded live with Q and A.\n\n'
            'Chapters\n00:00 Why payroll mistakes cost more than you think\n03:10 Mistake 1: paying overtime late\n'
            '09:45 Mistake 2: wrong PF wage base\n15:20 Mistake 3: missing professional tax slabs\n21:05 Mistake 4: no final settlement checklist\n'
            '27:30 Mistake 5: TDS on bonuses\n33:00 Mistake 6: leave encashment errors\n38:40 Mistake 7: no audit trail\n42:00 Q and A\n\n'
            'Get the month end payroll checklist: link')
DRAFT_REEL = ('Mistake 3: missing professional tax slabs. Each state sets its own slabs, so a team spread across states needs a check every '
              'payroll run. Save this for your next run.')
PLAN = [
    # source, channel, angle, key point, draft, link, owner, status, planned, published, post url, impressions, engagements, clicks, notes
    (T1, 'LinkedIn post', '3 lines on a payslip most people misread', 'CTC vs gross vs net', DRAFT_LI, U + 'ctc-to-in-hand-salary/' + UTM.format('linkedin', 'social'),
     'Rohan (social)', 'Published', '2026-11-03', '2026-11-03', 'https://linkedin.example/posts/paynest-101', 8200, 410, 96, ''),
    (T1, 'Instagram carousel', 'CTC to in hand in 6 slides', 'Worked example: 9 lakh CTC', None, None, 'Rohan (social)', 'Published', '2026-11-06', '2026-11-06',
     'https://instagram.example/p/paynest-6', 5400, 190, None, 'Link in bio'),
    (T1, 'X thread (first post)', 'Why your in hand salary is lower than you think', 'Deductions explained', DRAFT_X, U + 'ctc-to-in-hand-salary/' + UTM.format('x', 'social'),
     'Rohan (social)', 'Published', '2026-11-12', '2026-11-12', 'https://x.example/paynest/status/88', 3100, 25, 22, ''),
    (T1, 'YouTube Short', 'CTC vs in hand in 60 seconds', 'Worked example: 9 lakh CTC', DRAFT_SHORT, U + 'ctc-to-in-hand-salary/' + UTM.format('youtube', 'video'),
     'Meera (video)', 'Scheduled', '2026-12-04', None, None, None, None, None, 'Vertical, 58 seconds'),
    (T1, 'Email newsletter', 'The payslip line that confuses new hires', 'CTC vs gross vs net', DRAFT_MAIL, U + 'ctc-to-in-hand-salary/',
     'Asha (content)', 'Ready', '2026-12-08', None, None, None, None, None, ''),
    (T1, 'Pinterest pin', 'CTC breakdown infographic', 'Salary components', None, None, 'Freelancer', 'Idea', None, None, None, None, None, None, ''),
    (T7, 'LinkedIn carousel (PDF)', '5 charts from our 2026 salary survey', 'Hikes by industry', None, U + 'salary-survey-2026/' + UTM.format('linkedin', 'social'),
     'Asha (content)', 'Drafting', '2026-11-27', None, None, None, None, None, 'Waiting for chart files'),
    (T7, 'X post', 'One number from our survey', 'Planned hikes 2026', DRAFT_X2, U + 'salary-survey-2026/' + UTM.format('x', 'social'),
     'Rohan (social)', 'Drafting', '2026-12-10', None, None, None, None, None, ''),
    (T7, 'Community answer (Reddit, Quora)', 'Answer: what is a fair salary hike in 2026', 'Planned hikes 2026', None, None, 'Asha (content)', 'Idea', '2026-12-15',
     None, None, None, None, None, 'Answer the question first, cite the survey only if useful'),
    (T7, 'Infographic or slides', 'Survey one page summary', 'All key findings', None, U + 'salary-survey-2026/' + UTM.format('site', 'infographic'),
     'Freelancer', 'Scheduled', '2026-12-03', None, None, None, None, None, ''),
    (T5, 'YouTube video', 'Full webinar recording with chapters', 'All 7 mistakes', DRAFT_YT, U + 'webinars/payroll-mistakes/' + UTM.format('youtube', 'video'),
     'Meera (video)', 'Published', '2026-10-01', '2026-10-01', 'https://youtube.example/watch?v=pn7', 2600, 104, 58, ''),
    (T5, 'LinkedIn post', 'Mistake 1: paying overtime late', 'Overtime rules', None, U + 'webinars/payroll-mistakes/' + UTM.format('linkedin', 'social'),
     'Rohan (social)', 'Published', '2026-11-28', '2026-11-28', 'https://linkedin.example/posts/paynest-131', None, None, None, ''),
    (T5, 'Instagram Reel', 'Mistake 3 in 45 seconds', 'Professional tax slabs', DRAFT_REEL, None, 'Meera (video)', 'Published', '2026-10-20', '2026-10-20',
     'https://instagram.example/reel/paynest-3', 9800, 640, None, ''),
    (T5, 'Email newsletter', '5 payroll mistakes, one email', 'Top 5 mistakes', None, U + 'webinars/payroll-mistakes/' + UTM.format('newsletter', 'email'),
     'Asha (content)', 'Published', '2026-10-08', '2026-10-08', None, 1450, 120, 120, 'Opens as impressions, clicks as engagements'),
    (T3, 'LinkedIn post', 'Month end checklist in 7 steps', 'The 7 steps', None, U + 'month-end-payroll-checklist/' + UTM.format('linkedin', 'social'),
     'Rohan (social)', 'Published', '2026-11-10', '2026-11-10', 'https://linkedin.example/posts/paynest-140', 6100, 150, 40, ''),
    (T4, 'Threads post', 'Form 16 Part A vs Part B', 'Part A and Part B', None, None, 'Rohan (social)', 'Idea', '2026-12-18', None, None, None, None, None, ''),
    (T1, 'Facebook post', 'Salary calculator walkthrough', 'Calculator', None, U + 'ctc-to-in-hand-salary/' + UTM.format('facebook', 'social'),
     'Rohan (social)', 'Published', '2026-11-20', '2026-11-20', 'https://facebook.example/paynest/posts/22', 1900, 30, 15, ''),
    (T2, 'LinkedIn post', 'PF rules quick guide', 'PF wage ceiling', None, None, 'Asha (content)', 'Idea', '2026-12-01', None, None, None, None, None, ''),
]

SL_IN = ['Source title', 'URL', 'Type', 'Topic', 'Published', 'Last updated', 'Organic clicks, last 3 months', 'Conversions, last 3 months',
         'Evergreen?', 'Business value (1 to 3)', 'Unique assets (0 to 5)', 'Last repurposed on', 'Notes']
SL_FH = ['Days since last change', 'Fresh?', 'Days since repurposed', 'Repurpose Score (0 to 100)', 'Status', 'Next step', 'Pieces planned',
         'Pieces published', 'Clicks back from pieces', 'Best piece so far', 'Data check', 'Rank (helper)']
SL_HEAD = SL_IN + SL_FH
SC = {h: L(i + 1) for i, h in enumerate(SL_HEAD)}
SL_F = tuple(range(len(SL_IN) + 1, len(SL_HEAD) + 1))

RP_IN = ['Source', 'Channel', 'Angle or hook', 'Key point used', 'Draft text (paste it here)', 'Link back (with UTM tags)', 'Owner', 'Status',
         'Planned date', 'Published on', 'Post URL', 'Impressions (opens for email)', 'Engagements (clicks for email)', 'Clicks to your site', 'Notes']
RP_FH = ['Source score', 'Format', 'Characters', 'Limit', 'Length check', 'Link check', 'Hours', 'Engagement rate', 'Click rate', 'Result',
         'Next step', 'Data check', 'Clicks (helper)', 'Due (helper)']
RP_HEAD = RP_IN + RP_FH
RC = {h: L(i + 1) for i, h in enumerate(RP_HEAD)}
RP_F = tuple(range(len(RP_IN) + 1, len(RP_HEAD) + 1))


def sl(h):
    c = SC.get(h, h)
    return f'{SLS}!${c}${SL_FIRST}:${c}${SL_LAST}'


def rp(h):
    c = RC.get(h, h)
    return f'{RPS}!${c}${RP_FIRST}:${c}${RP_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, channels and lists. Change a blue value and every score, check and result updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQ', [58, 16, 3, 30, 22, 10, 11, 18, 8, 11, 52, 3, 16, 10, 12, 16, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A21'] = ('Repurpose Score = traffic weight x (clicks / full marks, up to 1) + conversions weight x (conversions / full marks, up to 1) '
                 '+ evergreen weight x (1 for Yes, 0.5 for Partly, 0 for No) + value weight x value / 3 + assets weight x (assets / full marks, up to 1) '
                 '+ rest weight x (1 if never repurposed, otherwise days since / rest days, up to 1). Result: engagement rate = engagements / impressions, '
                 'compared with the channel target below. Winner at the winner multiple or more, On target at 1x or more. Hard limits come from the '
                 'sources on the Sources tab. Suggested lengths, hours and targets are assumptions of this kit: replace them with your own averages '
                 'once you have 3 months of results.')
    ws['A21'].font = K.f(9, False, '777777', True)
    ws['A21'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A21:B32')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D4'] = 'REPURPOSE SCORE WEIGHTS (add up to 100)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    for i, (n, w) in enumerate(W):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D11'], ws['E11'] = 'Total', '=SUM(E5:E10)'
    ws['E11'].fill, ws['E11'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=CF - 2, column=4, value='CHANNELS (limits from sources; suggested length, hours and targets are assumptions)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Channel', 'Format', 'Hard limit (characters)', 'Suggested max (assumption)', 'Link goes', 'Hours to make',
                           'Target engagement rate', 'Note and source']):
        c = ws.cell(row=CF - 1, column=4 + j, value=h)
        c.font = K.f(9, True, '555555')
        c.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[CF - 1].height = 30
    for i, (n, fm, hard, sug, link, hrs, tgt, note) in enumerate(CHANNELS):
        r = CF + i
        cell(r, 4, n)
        cell(r, 5, fm)
        cell(r, 6, hard, True, '#,##0')
        cell(r, 7, sug, True, '#,##0')
        cell(r, 8, link, True)
        cell(r, 9, hrs, True, '0.0')
        cell(r, 10, tgt, True, '0.0%')
        cell(r, 11, note)
    ws['M4'] = 'LISTS (used by the dropdowns)'
    ws['M4'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('M', 'Source type', TYPES, 10), ('N', 'Evergreen', EVER, 3), ('O', 'Plan status', PSTAT, 5), ('P', 'Owner', OWNERS, 8)):
        ws[f'{col}5'] = h
        ws[f'{col}5'].font = K.f(9, True, '555555')
        for i in range(n):
            c = ws[f'{col}{6 + i}']
            c.value = vals[i] if i < len(vals) else None
            c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws.freeze_panes = 'A5'
    return ws


def library_sheet(wb):
    ws = wb.create_sheet('Source Library')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Source library', f'One row per original piece you could repurpose. Rows 5 to {4 + len(SOURCES)} are DEMO rows for PayNest, a fictional payroll app (illustrative numbers). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Add your best articles, guides, webinars and research. Clicks and conversions come from Search Console and your analytics for the last 3 months. '
                'Unique assets = how many of these the source has: original data, real examples, expert quotes, own visuals, step by step method.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [34, 34, 13, 14, 11, 11, 11, 11, 9, 9, 9, 11, 24, 9, 8, 9, 10, 26, 30, 8, 8, 9, 22, 26, 8]
    K.header_row(ws, 4, SL_HEAD, formula_cols=SL_F, widths=widths)
    c = SC
    for r in range(SL_FIRST, SL_LAST + 1):
        i = r - SL_FIRST
        if i < len(SOURCES):
            row = list(SOURCES[i])
            for k in (4, 5, 11):
                row[k] = d(row[k])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Days since last change'] = f'=IF(OR({e},AND(E{r}="",F{r}="")),"",MAX(0,{DATE}-IF(F{r}<>"",F{r},E{r})))'
        age = g('Days since last change')
        f['Fresh?'] = f'=IF(OR({e},{age}=""),"",IF({age}<={FRESHD},"Yes","No"))'
        f['Days since repurposed'] = f'=IF(OR({e},L{r}=""),"",MAX(0,{DATE}-L{r}))'
        rs = g('Days since repurposed')
        ev = f'IF(I{r}="Yes",1,IF(I{r}="Partly",0.5,0))'
        f['Repurpose Score (0 to 100)'] = (f'=IF({e},"",ROUND({WC[0]}*MIN(1,N(G{r})/{FULLC})+{WC[1]}*MIN(1,N(H{r})/{FULLV})+{WC[2]}*{ev}'
                                           f'+{WC[3]}*N(J{r})/3+{WC[4]}*MIN(1,N(K{r})/{FULLA})+{WC[5]}*IF(L{r}="",1,MIN(1,N({rs})/{REST})),0))')
        sc = g('Repurpose Score (0 to 100)')
        f['Status'] = (f'=IF({e},"",IF(I{r}="No","Skip: news or time bound",IF(AND(L{r}<>"",N({rs})<{REST}),"Resting: repurposed recently",'
                       f'IF({g("Fresh?")}="No","Refresh first, then repurpose",IF({sc}>={P1},"Repurpose now",IF({sc}>={P2},"Queue: this quarter","Low priority"))))))')
        st = g('Status')
        pp = g('Pieces planned')
        f['Pieces planned'] = f'=IF({e},"",COUNTIF({rp("A")},A{r}))'
        f['Pieces published'] = f'=IF({e},"",COUNTIFS({rp("A")},A{r},{rp("H")},"Published"))'
        f['Clicks back from pieces'] = f'=IF({e},"",SUMIF({rp("A")},A{r},{rp("N")}))'
        mx = f'_xlfn.MAXIFS({rp("Clicks (helper)")},{rp("A")},A{r})'
        f['Best piece so far'] = (f'=IF({e},"",IF({mx}=0,"No clicks yet",INDEX({rp("B")},MATCH({mx},{rp("Clicks (helper)")},0))&": "'
                                  f'&INDEX({rp("N")},MATCH({mx},{rp("Clicks (helper)")},0))&" clicks"))')
        f['Next step'] = (f'=IF({e},"",IF(LEFT({st},4)="Skip","Leave it: link to it from fresher pieces instead",IF(LEFT({st},4)="Rest",'
                          f'"Rest until "&TEXT(L{r}+{REST},"dd mmm yyyy"),IF(LEFT({st},4)="Refr","Update facts, numbers and dates, then plan pieces",'
                          f'IF({st}="Repurpose now",IF(N({pp})=0,"Plan 4 to 6 pieces on the Repurpose Plan",{pp}&" pieces planned: publish and track them"),'
                          f'IF(LEFT({st},4)="Queu","Plan pieces for this quarter","Leave it for now"))))))')
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({sl("A")},A{r})>1,"Same title on two rows",IF(TRIM(B{r})="","Add the URL",IF(I{r}="","Choose Evergreen",'
                           f'IF(J{r}="","Choose the business value",IF(E{r}="","Add the published date",IF(OR(E{r}>{DATE},AND(F{r}<>"",F{r}>{DATE}),AND(L{r}<>"",L{r}>{DATE})),'
                           f'"Date is after Today on Settings",IF(AND(F{r}<>"",F{r}<E{r}),"Updated before published","OK"))))))))')
        f['Rank (helper)'] = f'=IF(ISNUMBER({sc}),{sc}-ROW()/100000,"")'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: SL_HEAD.index(h) + 1
    K.style_body(ws, SL_FIRST, SL_LAST, len(SL_HEAD), formula_cols=SL_F,
                 number_formats={5: 'dd mmm yyyy', 6: 'dd mmm yyyy', 7: '#,##0', 8: '0', 10: '0', 11: '0', 12: 'dd mmm yyyy',
                                 idx('Days since last change'): '0', idx('Days since repurposed'): '0', idx('Repurpose Score (0 to 100)'): '0',
                                 idx('Pieces planned'): '0', idx('Pieces published'): '0', idx('Clicks back from pieces'): '#,##0', idx('Rank (helper)'): '0.00000'},
                 wrap_cols=(1, 2, 13, idx('Status'), idx('Next step'), idx('Best piece so far'), idx('Data check')))
    K.dropdown(ws, f'C{SL_FIRST}:C{SL_LAST}', f'{S}!$M$6:$M$15')
    K.dropdown(ws, f'I{SL_FIRST}:I{SL_LAST}', f'{S}!$N$6:$N$8', 'Yes: true for years. Partly: numbers or rules change. No: news or a time bound offer.')
    K.dropdown(ws, f'J{SL_FIRST}:J{SL_LAST}', '"1,2,3"', '3 close to a sale or lead, 2 builds trust, 1 loosely related.')
    K.whole_number(ws, f'K{SL_FIRST}:K{SL_LAST}', 0, 5, 'Type a whole number from 0 to 5.')
    st = SC['Status']
    for start, fill, fc_ in (('Repurpose', 'B7E4A0', '1F1F1F'), ('Queue', 'FFF4CC', '1F1F1F'), ('Refresh', 'FCE5CD', '1F1F1F'), ('Resting', 'EEF8E6', '3D7F12'),
                             ('Low', 'EEEEEE', '555555'), ('Skip', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{st}{SL_FIRST}:{st}{SL_LAST}', FormulaRule(formula=[f'LEFT({st}{SL_FIRST},{len(start)})="{start}"'],
                                      fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    sc = SC['Repurpose Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{SL_FIRST}:{sc}{SL_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    dc = SC['Data check']
    ws.conditional_formatting.add(f'{dc}{SL_FIRST}:{dc}{SL_LAST}', FormulaRule(formula=[f'AND({dc}{SL_FIRST}<>"",{dc}{SL_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.column_dimensions[SC['Rank (helper)']].hidden = True
    for r in range(SL_FIRST, SL_FIRST + len(SOURCES)):
        ws.row_dimensions[r].height = 32
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{SC["Data check"]}{SL_LAST}'
    return ws


def plan_sheet(wb):
    ws = wb.create_sheet('Repurpose Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Repurpose plan', f'One row per new piece made from a source. Rows 5 to {4 + len(PLAN)} are DEMO rows for PayNest (illustrative numbers). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Pick the source and channel, write the angle, paste the draft to count its characters, and add the link back with UTM tags. '
                'After publishing, add impressions, engagements and clicks. The grey columns check length and links and judge each result.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [28, 22, 30, 20, 46, 36, 14, 11, 11, 11, 24, 11, 11, 10, 22, 8, 16, 9, 9, 22, 16, 7, 10, 9, 28, 30, 26, 8, 8]
    K.header_row(ws, 4, RP_HEAD, formula_cols=RP_F, widths=widths)
    c = RC
    for r in range(RP_FIRST, RP_LAST + 1):
        i = r - RP_FIRST
        if i < len(PLAN):
            row = list(PLAN[i])
            row[8], row[9] = d(row[8]), d(row[9])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        cm = f'MATCH(B{r},{CH_N},0)'
        f = {}
        f['Source score'] = f'=IF({e},"",IFERROR(INDEX({sl("Repurpose Score (0 to 100)")},MATCH(A{r},{sl("A")},0)),""))'
        f['Format'] = f'=IF({e},"",IFERROR(INDEX({CH_FMT},{cm}),""))'
        f['Characters'] = f'=IF(OR({e},E{r}=""),"",LEN(E{r}))'
        f['Limit'] = f'=IF({e},"",IFERROR(IF(INDEX({CH_HARD},{cm})="","No limit",INDEX({CH_HARD},{cm})),""))'
        ch, lim = g('Characters'), g('Limit')
        sug = f'INDEX({CH_SUG},{cm})'
        f['Length check'] = (f'=IF({e},"",IF(E{r}="","No draft pasted",IF(AND(ISNUMBER({lim}),{ch}>N({lim})),"Over the limit by "&({ch}-{lim}),'
                             f'IF(AND(ISNUMBER({sug}),{sug}<>"",{ch}>N({sug})),"Longer than suggested","OK"))))')
        rule = f'IFERROR(INDEX({CH_LINK},{cm}),"")'
        f['Link check'] = (f'=IF({e},"",IF(TRIM(F{r})="",IF(OR({rule}="In post",{rule}="In description"),"Add a link back","OK"),'
                           f'IF(ISERROR(SEARCH("utm_",F{r})),"Add UTM tags","OK")))')
        f['Hours'] = f'=IF({e},"",IFERROR(INDEX({CH_HRS},{cm})+0,0))'
        f['Engagement rate'] = f'=IF(OR({e},N(L{r})=0,M{r}=""),"",M{r}/L{r})'
        f['Click rate'] = f'=IF(OR({e},N(L{r})=0,N{r}=""),"",N{r}/L{r})'
        er = g('Engagement rate')
        tgt = f'INDEX({CH_TGT},{cm})'
        f['Result'] = (f'=IF(OR({e},H{r}<>"Published",J{r}=""),"",IF({DATE}-J{r}<{RESD},"Too early: check on "&TEXT(J{r}+{RESD},"dd mmm yyyy"),'
                       f'IF(NOT(ISNUMBER({er})),"Add the results",IFERROR(IF({er}>={tgt}*{WIN},"Winner: reuse this angle",IF({er}>={tgt},"On target",'
                       f'"Below target: try a new hook")),"Add a channel target"))))')
        res = g('Result')
        f['Next step'] = (f'=IF({e},"",IF(H{r}="Published",IF(J{r}="","Add the published date",IF(LEFT({res},3)="Too","Wait for results",'
                          f'IF({res}="Add the results","Add impressions, engagements and clicks",IF(LEFT({res},6)="Winner","Reuse this angle on another channel",IF(LEFT({res},5)="Below","Try a new hook on the next piece","Done"))))),'
                          f'IF(I{r}="","Set a planned date",IF({DATE}>I{r},"Overdue by "&({DATE}-I{r})&IF({DATE}-I{r}=1," day"," days"),IF(LEFT({g("Length check")},4)="Over",'
                          f'"Cut "&({ch}-{lim})&" characters",IF({g("Link check")}<>"OK",{g("Link check")},H{r}&": planned "&TEXT(I{r},"dd mmm yyyy")))))))')
        srcst = f'INDEX({sl("Status")},MATCH(A{r},{sl("A")},0))'
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(A{r},{sl("A")},0)),"Source not in the Source Library",IF(ISERROR({cm}),"Choose a channel from the list",'
                           f'IF(H{r}="","Choose a status",IF(COUNTIFS({rp("A")},A{r},{rp("B")},B{r},{rp("C")},C{r})>1,"Same angle twice on this channel",'
                           f'IF(AND(J{r}<>"",J{r}>{DATE}),"Published date is after Today",IF(AND(H{r}<>"Published",LEFT({srcst},4)="Refr"),"Refresh the source before publishing","OK")))))))')
        f['Clicks (helper)'] = f'=IF(OR({e},NOT(ISNUMBER(N{r}))),"",N{r}+ROW()/100000)'
        f['Due (helper)'] = f'=IF(OR({e},H{r}="Published",NOT(ISNUMBER(I{r}))),"",I{r}+ROW()/100000)'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: RP_HEAD.index(h) + 1
    K.style_body(ws, RP_FIRST, RP_LAST, len(RP_HEAD), formula_cols=RP_F,
                 number_formats={9: 'dd mmm yyyy', 10: 'dd mmm yyyy', 12: '#,##0', 13: '#,##0', 14: '#,##0', idx('Source score'): '0',
                                 idx('Characters'): '#,##0', idx('Limit'): '#,##0', idx('Hours'): '0.0', idx('Engagement rate'): '0.0%',
                                 idx('Click rate'): '0.0%', idx('Clicks (helper)'): '0.00000', idx('Due (helper)'): '0.00000'},
                 wrap_cols=(1, 2, 3, 4, 6, 15, idx('Result'), idx('Next step'), idx('Data check'), idx('Length check')))
    for r in range(RP_FIRST, RP_LAST + 1):
        ws.cell(row=r, column=5).alignment = Alignment(wrap_text=False, vertical='top')
    for r in range(RP_FIRST, RP_FIRST + len(PLAN)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'A{RP_FIRST}:A{RP_LAST}', sl('A'), 'Sources from the Source Library.')
    K.dropdown(ws, f'B{RP_FIRST}:B{RP_LAST}', CH_N, 'Channels from Settings.')
    K.dropdown(ws, f'G{RP_FIRST}:G{RP_LAST}', f'{S}!$P$6:$P$13')
    K.dropdown(ws, f'H{RP_FIRST}:H{RP_LAST}', f'{S}!$O$6:$O$10')
    lc = RC['Length check']
    ws.conditional_formatting.add(f'{lc}{RP_FIRST}:{lc}{RP_LAST}', FormulaRule(formula=[f'LEFT({lc}{RP_FIRST},4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{lc}{RP_FIRST}:{lc}{RP_LAST}', FormulaRule(formula=[f'LEFT({lc}{RP_FIRST},6)="Longer"'], fill=PatternFill('solid', fgColor='FFF4CC')))
    kc = RC['Link check']
    ws.conditional_formatting.add(f'{kc}{RP_FIRST}:{kc}{RP_LAST}', FormulaRule(formula=[f'LEFT({kc}{RP_FIRST},3)="Add"'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True)))
    rc = RC['Result']
    for start, fill, fc_ in (('Winner', 'B7E4A0', '1F1F1F'), ('On tar', 'EEF8E6', '3D7F12'), ('Below ', 'F8D7D3', '9B2C1F'), ('Too ea', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{rc}{RP_FIRST}:{rc}{RP_LAST}', FormulaRule(formula=[f'LEFT({rc}{RP_FIRST},6)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    nc = RC['Next step']
    ws.conditional_formatting.add(f'{nc}{RP_FIRST}:{nc}{RP_LAST}', FormulaRule(formula=[f'LEFT({nc}{RP_FIRST},7)="Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = RC['Data check']
    ws.conditional_formatting.add(f'{dc}{RP_FIRST}:{dc}{RP_LAST}', FormulaRule(formula=[f'AND({dc}{RP_FIRST}<>"",{dc}{RP_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for h in ('Clicks (helper)', 'Due (helper)'):
        ws.column_dimensions[RC[h]].hidden = True
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{RC["Data check"]}{RP_LAST}'
    return ws


NWEEKS = 12


def calendar_sheet(wb):
    ws = wb.create_sheet('Calendar')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Calendar', 'Weekly hours against your capacity, and the next pieces to publish. Everything here calculates from the Repurpose Plan.')
    for col, w in zip('ABCDEFGHIJKLMNOP', [10, 12, 12, 10, 10, 10, 10, 26, 3, 6, 30, 22, 12, 14, 30, 3]):
        ws.column_dimensions[col].width = w
    ws['A4'] = 'WEEKLY HOURS (pieces not yet published, by planned date)'
    ws['A4'].font = K.f(10, True, K.DEEP)
    head = ['Week', 'Starts', 'Ends', 'Pieces planned', 'Published that week', 'Hours planned', 'Capacity', 'Status']
    for j, h in enumerate(head):
        cc = ws.cell(row=5, column=1 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cc.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[5].height = 30
    I_, J_, H_, V_ = rp('I'), rp('J'), rp('H'), rp('Hours')
    for i in range(NWEEKS):
        r = 6 + i
        ws.cell(row=r, column=1, value=f'Week {i + 1}')
        ws.cell(row=r, column=2, value=f'={START}+{7 * i}').number_format = 'dd mmm yyyy'
        ws.cell(row=r, column=3, value=f'=B{r}+6').number_format = 'dd mmm yyyy'
        ws.cell(row=r, column=4, value=f'=COUNTIFS({I_},">="&B{r},{I_},"<="&C{r},{H_},"<>Published")')
        ws.cell(row=r, column=5, value=f'=COUNTIFS({J_},">="&B{r},{J_},"<="&C{r})')
        ws.cell(row=r, column=6, value=f'=SUMIFS({V_},{I_},">="&B{r},{I_},"<="&C{r},{H_},"<>Published")').number_format = '0.0'
        ws.cell(row=r, column=7, value=f'={HOURS}').number_format = '0.0'
        ws.cell(row=r, column=8, value=f'=IF(F{r}=0,"Free",IF(F{r}>G{r},"Over capacity by "&TEXT(F{r}-G{r},"0.0")&" hours","OK"))')
        for cc in range(1, 9):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 1)
    ws.conditional_formatting.add(f'H6:H{5 + NWEEKS}', FormulaRule(formula=['LEFT(H6,4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'H6:H{5 + NWEEKS}', FormulaRule(formula=['H6="OK"'], fill=PatternFill('solid', fgColor='EEF8E6')))
    ws['J4'] = 'NEXT 15 PIECES TO PUBLISH (by planned date)'
    ws['J4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['#', 'Angle', 'Channel', 'Planned', 'Owner', 'Next step']):
        cc = ws.cell(row=5, column=10 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    du = rp('Due (helper)')
    for k in range(1, 16):
        r = 5 + k
        mt = f'MATCH(SMALL({du},{k}),{du},0)'
        ws.cell(row=r, column=10, value=k)
        for j, col in enumerate(['C', 'B', 'I', 'G', 'Next step']):
            cell = ws.cell(row=r, column=11 + j, value=f'=IFERROR(INDEX({rp(col)},{mt}),"")')
            cell.number_format = 'dd mmm yyyy' if col == 'I' else '@'
        for cc in range(10, 16):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, cc == 11)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 28
    ws.conditional_formatting.add('O6:O20', FormulaRule(formula=['LEFT(O6,7)="Overdue"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'A6'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


CH_T = 17  # channel table header row on Dashboard


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJKL', [44, 12, 3, 30, 11, 10, 12, 12, 24, 12, 10, 3]):
        ws.column_dimensions[col].width = w
    st, res = sl('Status'), rp('Result')
    kpis = [
        ('Sources in the library', f'=COUNTIF({sl("A")},"?*")', '0'),
        ('Sources to repurpose now', f'=COUNTIF({st},"Repurpose now")', '0'),
        ('Sources to refresh first', f'=COUNTIF({st},"Refresh*")', '0'),
        ('Pieces planned', f'=COUNTIF({rp("A")},"?*")', '0'),
        ('Pieces published', f'=COUNTIF({rp("H")},"Published")', '0'),
        ('Channels used', f'=SUMPRODUCT(--(COUNTIF({rp("B")},{CH_N})>0))', '0'),
        ('Impressions from published pieces', f'=SUM({rp("L")})', '#,##0'),
        ('Engagements', f'=SUM({rp("M")})', '#,##0'),
        ('Clicks back to your site', f'=SUM({rp("N")})', '#,##0'),
        ('Engagement rate, all pieces', f'=IFERROR(SUM({rp("M")})/SUMIFS({rp("L")},{rp("M")},"<>"),"")', '0.0%'),
        ('Winners (reuse the angle)', f'=COUNTIF({res},"Winner*")', '0'),
        ('Below target', f'=COUNTIF({res},"Below*")', '0'),
        ('Waiting for results', f'=COUNTIF({res},"Too early*")+COUNTIF({res},"Add the results")', '0'),
        ('Overdue pieces', f'=COUNTIF({rp("Next step")},"Overdue*")', '0'),
        ('Drafts over the channel limit', f'=COUNTIF({rp("Length check")},"Over*")', '0'),
        ('Links missing or without UTM tags', f'=COUNTIF({rp("Link check")},"Add*")', '0'),
        ('Hours planned, next 4 weeks', '=SUM(Calendar!F6:F9)', '0.0'),
        ('Best channel by clicks', f'=IFERROR(INDEX(D{CH_T + 1}:D{CH_T + len(CHANNELS)},MATCH(MAX(J{CH_T + 1}:J{CH_T + len(CHANNELS)}),J{CH_T + 1}:J{CH_T + len(CHANNELS)},0)),"")', '@'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'TOP 8 SOURCES (by Repurpose Score)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Source', 'Score', 'Planned', 'Published', 'Clicks back', 'Status'])
    rk = sl('Rank (helper)')
    for k in range(1, 9):
        r = 5 + k
        mt = f'MATCH(LARGE({rk},{k}),{rk},0)'
        for j, col in [(0, 'A'), (1, 'Repurpose Score (0 to 100)'), (2, 'Pieces planned'), (3, 'Pieces published'), (4, 'Clicks back from pieces'), (5, 'Status')]:
            cell = ws.cell(row=r, column=4 + j, value=f'=IFERROR(INDEX({sl(col)},{mt}),"")')
            cell.number_format = '@' if j in (0, 5) else '0'
        for j in range(6):
            cell = ws.cell(row=r, column=4 + j)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, j == 0)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 28
    ws.cell(row=CH_T - 1, column=4, value='CHANNELS: WHAT YOU MADE AND WHAT IT EARNED').font = K.f(10, True, K.DEEP)
    head_cells(ws, CH_T, 4, ['Channel', 'Planned', 'Published', 'Impressions', 'Engagements', 'Engagement rate', 'Clicks to site', 'Winners'])
    ws.row_dimensions[CH_T].height = 30
    for i in range(len(CHANNELS)):
        r = CH_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!D{CF + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({rp("B")},D{r})')
        ws.cell(row=r, column=6, value=f'=COUNTIFS({rp("B")},D{r},{rp("H")},"Published")')
        ws.cell(row=r, column=7, value=f'=SUMIF({rp("B")},D{r},{rp("L")})').number_format = '#,##0'
        ws.cell(row=r, column=8, value=f'=SUMIF({rp("B")},D{r},{rp("M")})').number_format = '#,##0'
        ws.cell(row=r, column=9, value=f'=IF(G{r}=0,"",H{r}/G{r})').number_format = '0.0%'
        ws.cell(row=r, column=10, value=f'=SUMIF({rp("B")},D{r},{rp("N")})').number_format = '#,##0'
        ws.cell(row=r, column=11, value=f'=COUNTIFS({rp("B")},D{r},{res},"Winner*")')
        for cc in range(4, 12):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Repurpose Score, top sources'
    ch.add_data(Reference(ws, min_col=5, min_row=6, max_row=13), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=6, max_row=13))
    ch.legend = None
    ch.height, ch.width = 8, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.y_axis.scaling.min, ch.y_axis.scaling.max = 0, 100
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'M4')
    ch2 = BarChart()
    ch2.type = 'col'
    ch2.title = 'Clicks to your site by channel'
    ch2.add_data(Reference(ws, min_col=10, min_row=CH_T + 1, max_row=CH_T + len(CHANNELS)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=CH_T + 1, max_row=CH_T + len(CHANNELS)))
    ch2.legend = None
    ch2.height, ch2.width = 9, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = 'E07A5F'
    ws.add_chart(ch2, 'M21')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    library_sheet(wb)
    plan_sheet(wb)
    calendar_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'PayNest, every .example URL, click, conversion, impression and engagement number, and every draft in the demo are fictional '
                      'and illustrative. The salary survey is invented for the demo.', ''),
        ('Character limits', 'Hard limits on Settings come from Buffer\'s character limit guide, HubSpot\'s character count guide and YouTube Help. '
                             'Platforms change limits: check them once a quarter. Excel LEN counts each line break as 1; Buffer notes Instagram counts it as 2.', ''),
        ('Assumptions', 'The Repurpose Score weights, the full marks for clicks, conversions and assets, the 60 day rest, the 365 day fresh window, '
                        'the suggested lengths, hours per channel, engagement targets and the 1.5x winner multiple are assumptions of this kit. '
                        'Replace them with your own averages after 3 months.', ''),
        ('Scaled content', 'Google\'s spam policies list using generative AI tools to generate many pages without adding value for users as an example of '
                           'scaled content abuse. Repurpose for people on other channels, and adapt rather than copy.',
         'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Multimodal content', 'Google\'s May 2025 guidance on AI experiences in Search advises supporting text with high quality images and videos.',
         'https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search'),
    ])
    K.start_here(
        wb, 'Content Repurposing Kit',
        [
            'This workbook turns your best articles, guides and webinars into posts, carousels, threads, Shorts and newsletters without losing track. '
            'The Source Library scores which sources are worth repurposing now. The Repurpose Plan checks every draft against the channel limit and the link back, '
            'and judges each result against a channel target.',
            f'A worked demo for a fictional payroll app ({len(SOURCES)} sources, {len(PLAN)} pieces on {len(set(p[1] for p in PLAN))} channels) shows every '
            'score, check and result working. Replace it with your own content.',
        ],
        [
            ('Source Library', 'One row per original piece, 100 rows ready. Freshness, Repurpose Score, status, next step, pieces planned and published, clicks back and the best piece.'),
            ('Repurpose Plan', 'One row per new piece, 500 rows ready. Format, characters against the limit, link and UTM check, hours, engagement and click rates, result, next step and a data check.'),
            ('Calendar', '12 weeks of planned hours against your capacity, and the next 15 pieces to publish.'),
            ('Dashboard', '18 key numbers, the top 8 sources, a channel table and two charts.'),
            ('Settings', 'Your rules, score weights, 15 channels with limits, suggested lengths, hours and targets, and the dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to pull key points, write each format in your voice and review results, including a 5 prompt chained workflow.'),
            ('Checklist', 'The repurposing routine for each source as a tick list with automatic progress.'),
            ('Sources', 'Where the limits and facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Source Library and Repurpose Plan.',
            'On Settings, set Today, your weekly hours and the channels you really use. Keep the default weights at first.',
            'Add 10 to 20 of your best sources to the Source Library with clicks and conversions for the last 3 months.',
            'Pick the sources marked Repurpose now. Refresh the ones marked Refresh first before you use them.',
            'Plan 4 to 6 pieces per source on the Repurpose Plan. Paste each draft and fix every Length check and Link check.',
            'After publishing, add impressions, engagements and clicks once the result window has passed.',
            'Reuse the angles marked Winner on other channels, and change the hook on pieces below target.',
        ],
        url,
    )
    order = ['Start Here', 'Source Library', 'Repurpose Plan', 'Calendar', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:5] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Repurpose Plan', 'header_row': 4, 'rows': 12,
           'cols': [1, 2, 3, len(RP_IN) + 3, len(RP_IN) + 5, len(RP_IN) + 6, len(RP_IN) + 10, len(RP_IN) + 11],
           'formula_idx': [3, 4, 5, 6, 7]}


def lib(wb):
    t = wb['Source Library']
    return {SOURCES[i][0]: {h: t[f'{SC[h]}{SL_FIRST + i}'].value for h in SL_HEAD} for i in range(len(SOURCES))}


def plan(wb):
    t = wb['Repurpose Plan']
    return [{h: t[f'{RC[h]}{RP_FIRST + i}'].value for h in RP_HEAD} for i in range(len(PLAN))]


EXPECT_LIB = {
    (T1, 'Repurpose Score (0 to 100)'): 96, (T1, 'Status'): 'Repurpose now', (T1, 'Pieces planned'): 7, (T1, 'Pieces published'): 4,
    (T1, 'Clicks back from pieces'): 133, (T1, 'Best piece so far'): 'LinkedIn post: 96 clicks',
    (T2, 'Repurpose Score (0 to 100)'): 76, (T2, 'Status'): 'Refresh first, then repurpose', (T2, 'Days since last change'): 549,
    (T3, 'Repurpose Score (0 to 100)'): 77, (T3, 'Status'): 'Resting: repurposed recently', (T3, 'Next step'): 'Rest until 09 Jan 2027',
    (T4, 'Repurpose Score (0 to 100)'): 68, (T4, 'Status'): 'Queue: this quarter',
    (T5, 'Repurpose Score (0 to 100)'): 63, (T5, 'Status'): 'Queue: this quarter', (T5, 'Clicks back from pieces'): 178,
    (T5, 'Best piece so far'): 'Email newsletter: 120 clicks',
    (T6, 'Repurpose Score (0 to 100)'): 49, (T6, 'Status'): 'Low priority',
    (T7, 'Repurpose Score (0 to 100)'): 74, (T7, 'Status'): 'Repurpose now', (T7, 'Next step'): '4 pieces planned: publish and track them',
    (T8, 'Repurpose Score (0 to 100)'): 21, (T8, 'Status'): 'Skip: news or time bound',
}


def check(wb):
    """Assert the worked examples used in the guide."""
    lv, pv = lib(wb), plan(wb)
    for k, row in lv.items():
        assert row['Data check'] == 'OK', (k, row['Data check'])
    for (src, key), want in EXPECT_LIB.items():
        assert lv[src][key] == want, (src, key, lv[src][key], want)
    for i, row in enumerate(pv):
        want = 'Refresh the source before publishing' if i == 17 else 'OK'
        assert row['Data check'] == want, (i, row['Data check'])
    p = pv
    assert p[0]['Characters'] == len(DRAFT_LI) and p[0]['Length check'] == 'OK' and p[0]['Link check'] == 'OK', p[0]
    assert round(p[0]['Engagement rate'], 4) == 0.05 and p[0]['Result'] == 'Winner: reuse this angle', p[0]
    assert p[0]['Next step'] == 'Reuse this angle on another channel', p[0]
    assert p[1]['Result'] == 'Below target: try a new hook' and p[1]['Link check'] == 'OK', p[1]
    assert p[2]['Result'] == 'Below target: try a new hook', p[2]
    assert p[4]['Link check'] == 'Add UTM tags' and p[4]['Next step'] == 'Add UTM tags', p[4]
    assert p[5]['Next step'] == 'Set a planned date', p[5]
    assert p[6]['Next step'] == 'Overdue by 5 days', p[6]
    assert p[7]['Characters'] == len(DRAFT_X2) and p[7]['Length check'] == f'Over the limit by {len(DRAFT_X2) - 280}', p[7]
    assert p[7]['Next step'] == f'Cut {len(DRAFT_X2) - 280} characters', p[7]
    assert p[8]['Link check'] == 'OK' and p[8]['Next step'] == 'Idea: planned 15 Dec 2026', p[8]
    assert p[10]['Result'] == 'On target' and p[11]['Result'] == 'Too early: check on 05 Dec 2026', (p[10], p[11])
    assert p[12]['Length check'] == 'Longer than suggested' and p[12]['Result'] == 'On target', p[12]
    assert p[13]['Result'] == 'Winner: reuse this angle', p[13]
    assert p[14]['Result'] == 'Below target: try a new hook' and p[16]['Result'] == 'Below target: try a new hook', (p[14], p[16])
    assert p[17]['Next step'] == 'Overdue by 1 day', p[17]
    cal = wb['Calendar']
    assert cal['F6'].value == 8 and cal['H6'].value == 'Over capacity by 2.0 hours', (cal['F6'].value, cal['H6'].value)
    assert cal['L6'].value == 'LinkedIn carousel (PDF)' and cal['K7'].value == 'PF rules quick guide', (cal['L6'].value, cal['K7'].value)
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)}
    assert k['Pieces planned'] == 18 and k['Pieces published'] == 9 and k['Clicks back to your site'] == 351, k
    assert k['Winners (reuse the angle)'] == 2 and k['Overdue pieces'] == 2 and k['Best channel by clicks'] == 'LinkedIn post', k
    assert dsh['D6'].value == T1 and dsh['D7'].value == T3, (dsh['D6'].value, dsh['D7'].value)
    assert wb['Settings']['E11'].value == 100
    return lv, pv, k
