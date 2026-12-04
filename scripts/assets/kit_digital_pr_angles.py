"""Digital PR Angles Kit workbook (asset 28).

Angle Bank (500 rows): one row per story idea. The sheet rates credibility from the data behind it, scores the angle
0 to 100 (news value, surprise, reader relevance, credibility, brand fit), gives a verdict, names the first thing to fix,
works out the pitch by date from the hook date and the lead time of the angle type, says whether the angle is citable
(an original number, a source and a method on a page), picks the pitch template and counts journalists, coverage and
linked coverage from the Media List.
Media List (300 rows): one row per journalist, with beat match, freshness of their last article, fit, status from the
dates, next action and date, and what to do with coverage that has no link.
Pitch Templates: 8 pitches with live word counts against the word limit on Settings.
Campaign Plan: 16 dated tasks counted back from the launch date of one chosen angle. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

AB_FIRST, AB_LAST = 5, 504     # Angle Bank (500 rows)
ML_FIRST, ML_LAST = 5, 304     # Media List (300 rows)
S = 'Settings'
ABS, MLS, TPS, CPS = "'Angle Bank'", "'Media List'", "'Pitch Templates'", "'Campaign Plan'"

RULES = [
    ('Your brand name', 'GreenNest', '@'),
    ('Your website domain (no https, no www)', 'greennest.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 4), 'dd mmm yyyy'),
    ('Smallest survey sample you will publish', 1000, '#,##0'),
    ('Send the follow up this many days after the pitch', 4, '0'),
    ('Close as no reply this many days after the follow up', 7, '0'),
    ('A journalist counts as active on the beat if their last article is this recent (days)', 90, '0'),
    ('Reactive window: pitch breaking news within this many days', 1, '0'),
    ('Pitch it when the Angle Score is at least', 70, '0'),
    ('Strengthen first when at least (below = Park)', 50, '0'),
    ('Most words in a pitch email', 200, '0'),
]
(BRAND, SITE, DATE, MINSAMPLE, FU, CLOSE, ACTIVE, REACT, T_PITCH, T_STR, MAXW) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [('News value (new and timely)', 25), ('Surprise or emotion', 20), ('Reader relevance', 20), ('Credibility (from the data)', 20), ('Brand fit', 15)]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
TYPES = [
    # type, lead days before the hook, template, needs a method?, what makes it work
    ('Proprietary data study', 21, 'P1', 'Yes', 'Numbers only you have, with a clear method. Journalists cannot get them anywhere else.'),
    ('Survey', 28, 'P1', 'Yes', 'A big enough sample, neutral questions and the full question wording on the page.'),
    ('Public data analysis', 14, 'P1', 'Yes', 'Official or public data turned into a new finding, with the source linked.'),
    ('Index or ranking', 21, 'P5', 'Yes', 'Places, products or habits ranked on clear factors. Easy to localise.'),
    ('Local data cut', 14, 'P4', 'Yes', 'Your national data broken down by city or region for regional media.'),
    ('Experiment', 21, 'P1', 'Yes', 'A real test you ran: what you did, for how long and what changed.'),
    ('Tool or calculator', 14, 'P5', 'No', 'A free tool that answers a question readers have right now.'),
    ('Reactive comment', 0, 'P2', 'No', 'A fast, quotable expert view on breaking news, sent within hours.'),
    ('Expert commentary', 7, 'P3', 'No', 'An expert who explains a topic clearly and is available on deadline.'),
    ('Human interest story', 14, 'P3', 'No', 'A real person and a real change, told with their permission.'),
]
TY_F = 16
TY_L = TY_F + len(TYPES) + 4
TY_N, TY_LD, TY_T, TY_M, TY_W = (f'{S}!${c}${TY_F}:${c}${TY_L}' for c in 'HIJKL')
BEATS = ['Personal finance', 'Energy and climate', 'Home and property', 'Technology', 'Consumer', 'Business', 'Regional news']
HOOKS = ['Fresh data', 'Seasonal moment', 'Breaking news', 'Trend', 'Evergreen']
STATUSES = ['Idea', 'Validating', 'Approved', 'Pitching', 'Coverage won', 'Parked']
OUTLETS = ['National news', 'Trade or industry', 'Regional news', 'Blog or newsletter', 'Podcast or video']
LINKS = ['Follow', 'nofollow', 'sponsored', 'ugc', 'No link']
MSTAT = ['Not pitched', 'Pitched', 'Followed up', 'Replied', 'Covered', 'No reply', 'Asked to stop']
BEAT_R, HOOK_R, STAT_R, OUT_R, LINK_R = (f'{S}!${c}$5:${c}$14' for c in 'NOPQR')

# Demo: GreenNest, a fictional smart home energy app (greennest.example). All data is illustrative.
U = 'https://greennest.example/'
ANGLES = [
    # angle, headline, type, beat, hook, hook date, data source, own data, sample, method, news, surprise, relevance, brand fit, effort,
    # expert, visual, landing page, status, notes
    ('Winter heating in empty homes', 'Heating left on in empty homes adds a fifth to winter bills, data from 40,000 smart homes shows',
     'Proprietary data study', 'Personal finance', 'Seasonal moment', '2027-01-05', 'GreenNest app data, 40,000 homes, Nov 2025 to Feb 2026',
     'Yes', 40000, 'Yes', 5, 4, 5, 5, 3, 'Yes', 'Yes', U + 'research/winter-heating-2026/', 'Approved', 'January bills land in the first week'),
    ('Standby power survey', 'Most people think standby power costs nothing, survey finds', 'Survey', 'Consumer', 'Trend', None,
     'Online survey of 600 adults', 'Yes', 600, 'Yes', 3, 4, 4, 4, 2, 'No', 'No', None, 'Validating', 'Sample too small for national claims'),
    ('Price cap reaction', 'What the new energy price cap means for a typical home this winter', 'Reactive comment', 'Personal finance',
     'Breaking news', '2026-12-03', 'Regulator announcement', 'No', None, 'No', 5, 3, 5, 4, 1, 'Yes', 'No', U + 'experts/', 'Pitching',
     'Our energy analyst is free today'),
    ('Cheapest hour to run appliances', 'The cheapest hour of the day to run a washing machine, from a year of public grid prices',
     'Public data analysis', 'Energy and climate', 'Fresh data', None, 'Public hourly grid price data, 2025', 'No', None, 'Yes',
     3, 3, 4, 5, 2, 'Yes', 'Yes', None, 'Validating', ''),
    ('City energy waste ranking', 'The 20 cities wasting the most energy on empty homes', 'Local data cut', 'Regional news', 'Fresh data', None,
     'GreenNest app data, 40,000 homes in 20 cities', 'Yes', 40000, 'Yes', 4, 4, 4, 5, 2, 'Yes', 'Yes', U + 'research/city-ranking/', 'Pitching', ''),
    ('Smart plug test', 'We unplugged 10 homes for 30 days: here is what standby really costs', 'Experiment', 'Technology', 'Evergreen', None,
     'Our own test, 10 homes, 30 days', 'Yes', 10, 'Yes', 2, 3, 3, 5, 3, 'Yes', 'No', None, 'Idea', ''),
    ('Founder story', 'Why a former electrician built an energy app', 'Human interest story', 'Business', 'Evergreen', None,
     None, 'No', None, 'No', 2, 2, 2, 3, 2, 'Yes', 'No', None, 'Idea', ''),
    ('Heat pump myths', 'Five heat pump myths an engineer hears every week', 'Expert commentary', 'Home and property', 'Evergreen', None,
     'Certified engineer on staff', 'No', None, 'No', 2, 3, 4, 4, 1, 'Yes', 'No', U + 'experts/', 'Idea', ''),
    ('Free bill calculator', 'Free calculator shows what each appliance costs a year', 'Tool or calculator', 'Consumer', 'Evergreen', None,
     'Public tariff data', 'No', None, 'Yes', 2, 2, 4, 5, 3, 'No', 'Yes', U + 'tools/bill-calculator/', 'Approved', ''),
    ('Valentine dinner energy cost', 'What a candlelit dinner at home costs in energy', 'Public data analysis', 'Consumer', 'Seasonal moment',
     '2027-02-14', 'Appliance wattage tables', 'No', None, 'No', 3, 4, 3, 2, 1, 'No', 'No', None, 'Idea', 'Light, fun story'),
    ('Halloween fright bills', 'The scariest appliances on your bill', 'Index or ranking', 'Consumer', 'Seasonal moment', '2026-10-31',
     'GreenNest app data', 'Yes', 40000, 'Yes', 3, 3, 3, 4, 2, 'No', 'No', None, 'Idea', 'Thought of too late'),
    ('Black Friday smart device spend', 'How much shoppers plan to spend on smart home devices this Black Friday', 'Survey', 'Consumer',
     'Seasonal moment', '2026-11-27', 'Online survey of 2,000 adults', 'Yes', 2000, 'No', 3, 3, 3, 3, 3, 'No', 'No', None, 'Parked', 'Missed the window'),
]
A1, A2, A3, A4, A5 = (a[0] for a in ANGLES[:5])
MEDIA = [
    # journalist, outlet, outlet type, beat, email, recent article, its date, angle, exclusive?, pitched, followed up, replied, coverage on,
    # coverage url, link in coverage, asked to stop, notes
    ('Asha Rao', 'Money Daily', 'National news', 'Personal finance', 'asha@moneydaily.example', 'How to cut your heating bill this winter', '2026-11-20',
     A1, 'Yes', None, None, None, None, None, None, 'No', 'Offer the first look'),
    ('Ben Hart', 'Family Finance', 'Blog or newsletter', 'Personal finance', 'ben@familyfinance.example', 'Winter budget checklist', '2026-11-28',
     A1, 'No', None, None, None, None, None, None, 'No', ''),
    ('Chris Lee', 'Gadget Wire', 'National news', 'Technology', 'chris@gadgetwire.example', 'Best smart thermostats', '2026-11-30',
     A1, 'No', None, None, None, None, None, None, 'No', ''),
    ('Dana Patel', 'Home Weekly', 'National news', 'Personal finance', 'dana@homeweekly.example', 'Saving tips for renters', '2026-06-01',
     A1, 'No', None, None, None, None, None, None, 'No', ''),
    ('Eli Moss', 'Savings Hub', 'Blog or newsletter', 'Personal finance', 'eli@savingshub.example', None, None,
     A1, 'No', None, None, None, None, None, None, 'No', ''),
    ('Farah Khan', 'The Morning Post', 'National news', 'Personal finance', 'farah@morningpost.example', 'Energy bills to rise in January', '2026-12-02',
     A3, 'No', '2026-12-04', None, None, None, None, None, 'No', 'Pitched at 9am'),
    ('Greg Oduya', 'North City News', 'Regional news', 'Regional news', 'greg@northcity.example', 'Council energy grants open', '2026-11-25',
     A5, 'No', '2026-11-28', None, None, None, None, None, 'No', ''),
    ('Hana Ito', 'Bay Herald', 'Regional news', 'Regional news', 'hana@bayherald.example', 'Cold homes in the bay area', '2026-11-18',
     A5, 'No', '2026-12-02', None, None, None, None, None, 'No', ''),
    ('Ivan Cole', 'Midlands Today', 'Regional news', 'Regional news', 'ivan@midlandstoday.example', 'Local bill support schemes', '2026-11-10',
     A5, 'No', '2026-11-20', '2026-11-24', None, None, None, None, 'No', ''),
    ('Jade Wu', 'Harbour Gazette', 'Regional news', 'Regional news', 'jade@harbourgazette.example', 'Winter fuel advice', '2026-11-22',
     A5, 'No', '2026-11-26', None, '2026-12-03', None, None, None, 'No', 'Wants the full city table'),
    ('Kofi Mensah', 'East Valley Times', 'Regional news', 'Regional news', 'kofi@eastvalley.example', 'Insulation scheme expands', '2026-11-12',
     A5, 'No', '2026-11-19', None, '2026-11-20', '2026-11-26', 'https://eastvalley.example/news/energy-waste-ranking/', 'Follow', 'No', ''),
    ('Lena Brook', 'South Coast Live', 'Regional news', 'Regional news', 'lena@southcoast.example', 'Energy advice drop in sessions', '2026-11-14',
     A5, 'No', '2026-11-19', None, '2026-11-21', '2026-11-27', 'https://southcoast.example/energy-waste-cities/', 'No link', 'No', 'Named us, no link'),
    ('Mo Ahmed', 'Green Living', 'Trade or industry', 'Regional news', 'mo@greenliving.example', 'Grid prices hit a low at night', '2026-11-29',
     A5, 'No', '2026-11-21', None, '2026-11-22', '2026-11-30', 'https://greenliving.example/city-waste/', 'nofollow', 'No', ''),
    ('Nia Grant', 'West Post', 'Regional news', 'Regional news', 'nia@westpost.example', 'City budget update', '2026-11-05',
     A5, 'No', '2026-11-19', None, None, None, None, None, 'Yes', 'Asked us not to email again'),
    ('Omar Said', 'Energy Insider', 'Trade or industry', 'Energy and climate', 'omar@energyinsider.example', 'Peak and off peak pricing explained', '2026-11-26',
     A4, 'No', None, None, None, None, None, None, 'No', ''),
    ('Ben Hart', 'Family Finance', 'Blog or newsletter', 'Personal finance', 'ben@familyfinance.example', 'Winter budget checklist', '2026-11-28',
     A3, 'No', None, None, None, None, None, None, 'No', 'Second row for the same person'),
]
TEMPLATES = [
    ('P1', 'Data story', 'Proprietary data, surveys, public data analysis, experiments',
     '[Number] [finding] for [audience], new data shows',
     'Hi [first name],\n\nYour piece on [their recent article] made me think you might want this before anyone else.\n\n'
     '[One sentence finding with the number].\n\nTwo more findings:\n[Finding 2]\n[Finding 3]\n\n'
     'Method: [sample, dates, how it was collected]. Full data, charts and the method: [URL].\n\n'
     '[Expert name, title] can comment today or tomorrow. Happy to send a cut for [their region or audience].\n\n[Your name]\n[Role], [Company], [phone]'),
    ('P2', 'Reactive comment', 'Breaking news, sent within hours',
     'Comment on [news]: [the one line view]',
     'Hi [first name],\n\nOn today\'s [news]: [expert name], [title] at [company], says:\n\n"[Quote of 2 or 3 sentences with one fact or number]"\n\n'
     'Why they can speak to this: [one line of real experience]. They are free until [time] for a call.\n\n[Your name]\n[Phone]'),
    ('P3', 'Expert or human story', 'Expert commentary and human interest stories',
     'Expert for your stories on [topic]',
     'Hi [first name],\n\nI read your piece on [their recent article]. If you cover [topic] again, [expert name] can help.\n\n'
     '[He or she] has [real experience in one line] and can explain [3 things readers ask, short].\n\n'
     'No story to sell today. Keep this for your next piece, and I will only get in touch when we have something useful.\n\n[Your name]\n[Role], [Company]'),
    ('P4', 'Local data cut', 'Regional media: your data for their area',
     '[Place] ranks [rank] of [total] for [finding]',
     'Hi [first name],\n\n[Place] ranks [rank] of [total] cities for [finding], our data shows. That is [number] compared with [national figure] across the country.\n\n'
     'The table for all [total] cities and the method: [URL]. I can send the [place] figures as a short table or chart.\n\n'
     '[Expert name] can comment on what it means for local homes.\n\n[Your name]\n[Role], [Company]'),
    ('P5', 'Index, ranking or tool', 'Rankings, indexes, free tools and calculators',
     'New: [index or tool name] for [audience]',
     'Hi [first name],\n\nYour readers often ask [question], so this may help a future piece.\n\n'
     'We built [index or tool name]. It [what it does, one line], and it is free with no sign up: [URL].\n\n'
     'Top finding: [one result]. How it works: [method in one line].\n\nHappy to send a screenshot or the full table.\n\n[Your name]\n[Role], [Company]'),
    ('P6', 'Exclusive first look', 'One outlet gets the story first, under embargo',
     'Exclusive for [outlet]: [finding]',
     'Hi [first name],\n\nI would like to offer [outlet] an exclusive first look at [study name] before it goes to anyone else.\n\n'
     'Headline finding: [number and finding]. Method: [one line]. Embargo: [date and time].\n\n'
     'If you want it, I will hold it for you until [date]. If not, no problem, and thank you for reading.\n\n[Your name]\n[Phone]'),
    ('P7', 'Follow up (send once)', 'Every pitch with no reply after the follow up wait on Settings',
     'Re: [original subject]',
     'Hi [first name],\n\nOne new detail in case it helps: [a fresh number, a local cut or an expert slot].\n\n'
     'If it is not a fit, no worries at all. I will not send more emails about this one.\n\n[Your name]'),
    ('P8', 'Thank you and link request', 'Coverage that names you without a link to the data',
     'Thank you for covering [study]',
     'Hi [first name],\n\nThank you for including [study] in [article title]. [One line on what they did well].\n\n'
     'Would you consider linking to the method page, [URL]? It lets readers check the numbers for themselves. '
     'If not, no problem at all.\n\n[Your name]'),
]

AB_IN = ['Angle', 'Headline a journalist could run', 'Angle type', 'Target beat', 'News hook', 'Hook date', 'Data source', 'Your own data?',
         'Sample size', 'Method written up?', 'News value (1 to 5)', 'Surprise or emotion (1 to 5)', 'Reader relevance (1 to 5)', 'Brand fit (1 to 5)',
         'Effort (1 to 5)', 'Expert available?', 'Chart or local cut ready?', 'Landing page URL', 'Status', 'Notes']
AB_FH = ['Credibility (1 to 5)', 'Angle Score (0 to 100)', 'Verdict', 'Fix first', 'Pitch by', 'Timing', 'Citable?', 'Template',
         'Journalists pitched', 'Coverage', 'Linked coverage', 'Next step', 'Data check']
AB_HEAD = AB_IN + AB_FH
AC = {h: L(i + 1) for i, h in enumerate(AB_HEAD)}
AB_F = tuple(range(len(AB_IN) + 1, len(AB_HEAD) + 1))

ML_IN = ['Journalist', 'Outlet', 'Outlet type', 'Their beat', 'Email', 'Their recent article on the beat', 'Article date', 'Angle to pitch',
         'Exclusive offer?', 'Pitched on', 'Followed up on', 'Replied on', 'Coverage on', 'Coverage URL', 'Link in coverage', 'Asked to stop?', 'Notes']
ML_FH = ['Angle beat', 'Beat match', 'Days since their article', 'Fit', 'Template', 'Status', 'Next action', 'Next date', 'Data check']
ML_HEAD = ML_IN + ML_FH
MC = {h: L(i + 1) for i, h in enumerate(ML_HEAD)}
ML_F = tuple(range(len(ML_IN) + 1, len(ML_HEAD) + 1))
DATA_TYPES = [t[0] for t in TYPES if t[3] == 'Yes']

PLAN = [
    # offset from launch, task, owner, done
    (-42, 'Test the angle with the five questions (journalist, reader, brand, placement, headline)', 'Priya', 'Yes'),
    (-35, 'Pull and clean the data. Keep a copy of the raw export', 'Sam', 'Yes'),
    (-28, 'Write the method note: sample, dates, how the data was collected, limits', 'Sam', 'Yes'),
    (-24, 'Build the landing page: headline number, method, chart, table, FAQ, author', 'Priya', 'Yes'),
    (-21, 'Make 3 cuts: by city, by home type and by season', 'Sam', 'Yes'),
    (-18, 'Line up the expert and write 3 ready to use quotes', 'Priya', 'Yes'),
    (-14, 'Build the Media List: 20 to 40 journalists on the beat with a recent article', 'Priya', 'No'),
    (-12, 'Write the pitch (under the word limit) and a short press release', 'Priya', 'No'),
    (-10, 'Write 3 subject lines with the number in them and pick one', 'Priya', 'No'),
    (-7, 'Offer one outlet an exclusive first look under embargo', 'Priya', 'No'),
    (0, 'Launch: send personal one to one pitches before noon', 'Priya', 'No'),
    (4, 'Send one follow up with one new detail, then stop', 'Priya', 'No'),
    (7, 'Pitch the city cuts to regional media', 'Sam', 'No'),
    (10, 'Thank every outlet and ask once for a link where coverage has none', 'Priya', 'No'),
    (14, 'Report coverage, links and lessons on the Dashboard', 'Priya', 'No'),
    (30, 'Ask AI assistants about the topic and note whether the number is cited. Recheck links', 'Sam', 'No'),
]
CP_FIRST = 9


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def ab(h):
    return rng(ABS, AC.get(h, h), AB_FIRST, AB_LAST)


def ml(h):
    return rng(MLS, MC.get(h, h), ML_FIRST, ML_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def words(x):
    t = f'TRIM(SUBSTITUTE(SUBSTITUTE({x},CHAR(10)," "),CHAR(13)," "))'
    return f'IF({t}="",0,LEN({t})-LEN(SUBSTITUTE({t}," ",""))+1)'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, angle types and lists. Change a blue value and every score and date updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQR', [62, 16, 3, 28, 9, 3, 3, 24, 10, 10, 10, 62, 3, 18, 16, 14, 18, 12]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A18'] = ('Angle Score = news value weight x news value / 5 + surprise weight x surprise / 5 + relevance weight x relevance / 5 + credibility '
                 'weight x credibility / 5 + brand fit weight x brand fit / 5. Credibility is worked out from the data: 1 with no source, 3 with a '
                 'public or third party source, 4 with your own data, plus 1 when the method is written up, capped at 2 for a survey below the smallest '
                 'sample. Every weight, lead time, wait, threshold and the smallest sample are assumptions of this kit for you to change. They are not '
                 'rules from Google or from any journalist survey.')
    ws['A18'].font = K.f(9, False, '777777', True)
    ws['A18'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A18:B32')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'ANGLE SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D10'], ws['E10'] = 'Total', '=SUM(E5:E9)'
    ws['E10'].fill, ws['E10'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=TY_F - 2, column=8, value='ANGLE TYPES (lead time = days before the hook date to start pitching; all assumptions: edit them)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Angle type', 'Lead days', 'Template', 'Needs a method?', 'What makes it work']):
        c = ws.cell(row=TY_F - 1, column=8 + j, value=h)
        c.font = K.f(9, True, '555555')
        c.alignment = Alignment(wrap_text=True)
    ws.row_dimensions[TY_F - 1].height = 26
    for i in range(TY_L - TY_F + 1):
        r = TY_F + i
        n, ld, t, m, w = TYPES[i] if i < len(TYPES) else (None,) * 5
        cell(r, 8, n)
        cell(r, 9, ld, True, '0')
        cell(r, 10, t)
        cell(r, 11, m)
        cell(r, 12, w)
    ws['N3'] = 'LISTS (used by the dropdowns)'
    ws['N3'].font = K.f(10, True, K.DEEP)
    for col, h, vals in (('N', 'Beats', BEATS), ('O', 'News hooks', HOOKS), ('P', 'Angle status', STATUSES), ('Q', 'Outlet types', OUTLETS), ('R', 'Link in coverage', LINKS)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(10):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def angle_sheet(wb):
    ws = wb.create_sheet('Angle Bank')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Angle bank', f'One row per story idea. Rows 5 to {4 + len(ANGLES)} are DEMO rows for GreenNest, a fictional energy app (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Write the headline a journalist would run, say where the data comes from and rate the angle honestly from 1 to 5. The grey columns '
                'score it, say what to fix first, when to pitch and which template to use, and count coverage from the Media List.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [26, 44, 20, 16, 14, 11, 30, 8, 9, 9, 8, 8, 8, 8, 8, 8, 9, 30, 12, 24,
              10, 10, 18, 34, 11, 30, 26, 8, 9, 9, 9, 34, 26]
    K.header_row(ws, 4, AB_HEAD, formula_cols=AB_F, widths=widths)
    c = AC
    for r in range(AB_FIRST, AB_LAST + 1):
        i = r - AB_FIRST
        if i < len(ANGLES):
            row = list(ANGLES[i])
            row[5] = d(row[5])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        tm = f'MATCH(C{r},{TY_N},0)'
        f = {}
        base = f'IF(TRIM(G{r})="",1,IF(H{r}="Yes",4,3))+IF(J{r}="Yes",1,0)'
        f['Credibility (1 to 5)'] = f'=IF({e},"",IF(AND(C{r}="Survey",N(I{r})<{MINSAMPLE}),MIN(2,{base}),MIN(5,{base})))'
        cr = g('Credibility (1 to 5)')
        raw = f'{FW[0]}*N(K{r})/5+{FW[1]}*N(L{r})/5+{FW[2]}*N(M{r})/5+{FW[3]}*{cr}/5+{FW[4]}*N(N{r})/5'
        f['Angle Score (0 to 100)'] = f'=IF({e},"",ROUND({raw},0))'
        sc = g('Angle Score (0 to 100)')
        f['Verdict'] = (f'=IF({e},"",IF(N(N{r})<=1,"Park: no link to your brand",IF({sc}>={T_PITCH},"Pitch it",IF({sc}>={T_STR},"Strengthen first","Park"))))')
        meth = f'IFERROR(INDEX({TY_M},{tm}),"No")'
        f['Fix first'] = (f'=IF({e},"",IF(TRIM(B{r})="","Write the headline a journalist would run",IF(TRIM(G{r})="","Add a source or proof",'
                          f'IF(AND(C{r}="Survey",N(I{r})<{MINSAMPLE}),"Sample below "&TEXT({MINSAMPLE},"#,##0")&": grow it or narrow the claim",'
                          f'IF(AND(J{r}<>"Yes",{meth}="Yes"),"Write up the method",IF(AND(P{r}<>"Yes",OR(C{r}="Reactive comment",C{r}="Expert commentary")),"Line up an expert",'
                          f'IF(AND({meth}="Yes",TRIM(R{r})=""),"Build the landing page: number, method, chart",'
                          f'IF(AND(Q{r}<>"Yes",{meth}="Yes"),"Make a chart or a local cut","Ready"))))))))')
        lead = f'IFERROR(INDEX({TY_LD},{tm})+0,0)'
        f['Pitch by'] = f'=IF(OR({e},F{r}=""),"",IF(E{r}="Breaking news",F{r}+{REACT},F{r}-{lead}))'
        pb = g('Pitch by')
        f['Timing'] = (f'=IF({e},"",IF(OR(S{r}="Coverage won",S{r}="Parked"),"",IF({pb}="","No date: pitch when it is ready",'
                       f'IF({pb}<{DATE},IF(E{r}="Breaking news","Too late: the news has moved on","Missed: the window closed "&TEXT({pb},"dd mmm yyyy")),'
                       f'IF({pb}={DATE},"Pitch today","Pitch by "&TEXT({pb},"dd mmm yyyy")&" ("&({pb}-{DATE})&IF({pb}-{DATE}=1," day)"," days)"))))))')
        f['Citable?'] = (f'=IF({e},"",IF({meth}<>"Yes","Not a data story",IF(AND(TRIM(G{r})<>"",J{r}="Yes",TRIM(R{r})<>"",{cr}>=4),'
                         f'"Yes: number, source and method on a page",IF(TRIM(R{r})="","Partly: no page to cite yet","Partly: method or sample is weak"))))')
        f['Template'] = f'=IF({e},"",IFERROR(INDEX({TY_T},{tm}),""))'
        f['Journalists pitched'] = f'=IF({e},"",COUNTIFS({ml("H")},A{r},{ml("J")},"<>"))'
        f['Coverage'] = f'=IF({e},"",COUNTIFS({ml("H")},A{r},{ml("M")},"<>"))'
        f['Linked coverage'] = (f'=IF({e},"",COUNTIFS({ml("H")},A{r},{ml("M")},"<>",{ml("O")},"<>No link",{ml("O")},"<>"))')
        fx = g('Fix first')
        vd = g('Verdict')
        f['Next step'] = (f'=IF({e},"",IF(S{r}="Parked","Parked: revisit in 3 months",IF(S{r}="Coverage won","Pitch a local cut or a follow up story",'
                          f'IF(LEFT({vd},4)="Park","Park it or find a stronger hook",IF(LEFT(g_tim,6)="Missed","Save it for next year or find a new hook",'
                          f'IF(LEFT(g_tim,8)="Too late","Too late: wait for the next news moment",'
                          f'IF({fx}<>"Ready",{fx},IF({vd}="Strengthen first","Sharpen the hook: score below "&{T_PITCH},'
                          f'IF(OR(S{r}="Idea",S{r}="Validating"),"Approve it and build the Media List",IF(S{r}="Approved","Add 20 to 40 matched journalists, then pitch",'
                          f'IF({g("Coverage")}>{g("Linked coverage")},"Ask once for links on coverage without one","Work the Media List next actions")))))))))))')
        f['Next step'] = f['Next step'].replace('g_tim', g('Timing'))
        f['Data check'] = (f'=IF({e},"",IF(ISERROR({tm}),"Angle type not on Settings",IF(COUNTIF({ab("A")},A{r})>1,"Same angle name twice",'
                           f'IF(OR(N(K{r})<1,N(K{r})>5,N(L{r})<1,N(L{r})>5,N(M{r})<1,N(M{r})>5,N(N{r})<1,N(N{r})>5),"Ratings must be 1 to 5",'
                           f'IF(AND(OR(E{r}="Seasonal moment",E{r}="Breaking news"),F{r}=""),"Add the hook date",'
                           f'IF(AND(C{r}="Survey",N(I{r})=0),"Add the sample size","OK"))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: AB_HEAD.index(h) + 1
    nf = {6: 'dd mmm yyyy', 9: '#,##0', idx('Credibility (1 to 5)'): '0', idx('Angle Score (0 to 100)'): '0', idx('Pitch by'): 'dd mmm yyyy'}
    for k in range(11, 16):
        nf[k] = '0'
    K.style_body(ws, AB_FIRST, AB_LAST, len(AB_HEAD), formula_cols=AB_F, number_formats=nf,
                 wrap_cols=(1, 2, 7, 18, 20, idx('Verdict'), idx('Fix first'), idx('Timing'), idx('Citable?'), idx('Next step'), idx('Data check')))
    for r in range(AB_FIRST, AB_FIRST + len(ANGLES)):
        ws.row_dimensions[r].height = 44
    K.dropdown(ws, f'C{AB_FIRST}:C{AB_LAST}', TY_N, 'Angle types from Settings.')
    K.dropdown(ws, f'D{AB_FIRST}:D{AB_LAST}', BEAT_R, 'The beat of the journalists you will pitch.')
    K.dropdown(ws, f'E{AB_FIRST}:E{AB_LAST}', HOOK_R, 'Why now? Seasonal and breaking news hooks need a hook date.')
    K.dropdown(ws, f'H{AB_FIRST}:H{AB_LAST}', '"Yes,No"')
    K.dropdown(ws, f'J{AB_FIRST}:J{AB_LAST}', '"Yes,No"', 'Yes when the sample, dates and method are written on a page.')
    K.dropdown(ws, f'K{AB_FIRST}:O{AB_LAST}', '"1,2,3,4,5"', '5 = very strong, 1 = weak. Effort: 5 = a lot of work.')
    K.dropdown(ws, f'P{AB_FIRST}:Q{AB_LAST}', '"Yes,No"')
    K.dropdown(ws, f'S{AB_FIRST}:S{AB_LAST}', STAT_R)
    sc = AC['Angle Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{AB_FIRST}:{sc}{AB_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=60, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    vc = AC['Verdict']
    for start, fill, fc_ in (('Pitc', 'B7E4A0', '1F1F1F'), ('Stre', 'FFF4CC', '1F1F1F'), ('Park', 'EEEEEE', '9B2C1F')):
        ws.conditional_formatting.add(f'{vc}{AB_FIRST}:{vc}{AB_LAST}', FormulaRule(formula=[f'LEFT({vc}{AB_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    fx = AC['Fix first']
    ws.conditional_formatting.add(f'{fx}{AB_FIRST}:{fx}{AB_LAST}', FormulaRule(formula=[f'AND({fx}{AB_FIRST}<>"",{fx}{AB_FIRST}<>"Ready")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{fx}{AB_FIRST}:{fx}{AB_LAST}', CellIsRule(operator='equal', formula=['"Ready"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    tc = AC['Timing']
    for start, fill in (('Pitch t', 'F8D7D3'), ('Missed:', 'EEEEEE'), ('Too lat', 'EEEEEE')):
        ws.conditional_formatting.add(f'{tc}{AB_FIRST}:{tc}{AB_LAST}', FormulaRule(formula=[f'LEFT({tc}{AB_FIRST},7)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True)))
    cc = AC['Citable?']
    ws.conditional_formatting.add(f'{cc}{AB_FIRST}:{cc}{AB_LAST}', FormulaRule(formula=[f'LEFT({cc}{AB_FIRST},3)="Yes"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    dc = AC['Data check']
    ws.conditional_formatting.add(f'{dc}{AB_FIRST}:{dc}{AB_LAST}', FormulaRule(formula=[f'AND({dc}{AB_FIRST}<>"",{dc}{AB_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{AC["Data check"]}{AB_LAST}'
    return ws


def media_sheet(wb):
    ws = wb.create_sheet('Media List')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Media list', f'One row per journalist and angle. Rows 5 to {4 + len(MEDIA)} are DEMO rows (fictional people and outlets). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Add journalists who wrote about the beat recently. Fill the dates as you go; the status, next action and next date work themselves out. '
                'Pitch one person at a time with a one to one email. Never pitch someone who asked you to stop.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [16, 18, 16, 16, 28, 32, 11, 26, 9, 11, 11, 11, 11, 32, 10, 9, 24,
              16, 10, 10, 30, 8, 12, 40, 12, 26]
    K.header_row(ws, 4, ML_HEAD, formula_cols=ML_F, widths=widths)
    c = MC
    for r in range(ML_FIRST, ML_LAST + 1):
        i = r - ML_FIRST
        if i < len(MEDIA):
            row = list(MEDIA[i])
            for k in (6, 9, 10, 11, 12):
                row[k] = d(row[k])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        am = f'MATCH(H{r},{ab("A")},0)'
        f = {}
        f['Angle beat'] = f'=IF(OR({e},H{r}=""),"",IFERROR(INDEX({ab("D")},{am})&"",""))'
        f['Beat match'] = f'=IF(OR({e},{g("Angle beat")}=""),"",IF(D{r}={g("Angle beat")},"Match","Off beat"))'
        f['Days since their article'] = f'=IF(OR({e},G{r}=""),"",{DATE}-G{r})'
        ds = g('Days since their article')
        f['Fit'] = (f'=IF({e},"",IF(P{r}="Yes","Asked to stop",IF({g("Beat match")}="Off beat","Do not pitch: off beat",IF(TRIM(F{r})="","Find a recent article first",'
                    f'IF(G{r}="","Add the article date",IF({ds}>{ACTIVE},"Check they still cover this: last article "&{ds}&" days ago","Good fit"))))))')
        f['Template'] = f'=IF(OR({e},H{r}=""),"",IF(I{r}="Yes","P6",IFERROR(INDEX({ab("Template")},{am}),"")))'
        f['Status'] = (f'=IF({e},"",IF(P{r}="Yes","Asked to stop",IF(M{r}<>"","Covered",IF(L{r}<>"","Replied",IF(K{r}<>"",IF({DATE}-K{r}>={CLOSE},"No reply","Followed up"),'
                       f'IF(J{r}<>"","Pitched","Not pitched"))))))')
        st = g('Status')
        fit = g('Fit')
        f['Next action'] = (f'=IF({e},"",IF({st}="Asked to stop","Do not contact again",IF({st}="Covered",IF(O{r}="","Add the link type",'
                            f'IF(O{r}="No link","Thank them and ask once for a link to the method page (P8)","Thank them, log it and share the story")),'
                            f'IF({st}="Replied","Answer the same day",IF({st}="No reply","Close it: no reply",IF({st}="Followed up","Wait until "&TEXT(K{r}+{CLOSE},"dd mmm yyyy"),'
                            f'IF({st}="Pitched",IF({DATE}-J{r}>={FU},"Send follow up P7 today","Follow up on "&TEXT(J{r}+{FU},"dd mmm yyyy")),'
                            f'IF({fit}<>"Good fit",{fit},IF(TRIM(E{r})="","Find the email","Send pitch "&{g("Template")})))))))))')
        f['Next date'] = (f'=IF({e},"",IF({st}="Pitched",MAX({DATE},J{r}+{FU}),IF({st}="Followed up",MAX({DATE},K{r}+{CLOSE}),IF({st}="Replied",{DATE},'
                          f'IF(AND({st}="Not pitched",{fit}="Good fit"),{DATE},"")))))')
        f['Data check'] = (f'=IF({e},"",IF(AND(H{r}<>"",ISERROR({am})),"Angle not on the Angle Bank",IF(AND(TRIM(E{r})<>"",COUNTIFS({ml("E")},E{r},{ml("H")},H{r})>1),'
                           f'"Same person twice for one angle",IF(AND(K{r}<>"",J{r}=""),"Add the pitch date",IF(AND(K{r}<>"",K{r}<J{r}),"Follow up is before the pitch",'
                           f'IF(AND(M{r}<>"",TRIM(N{r})=""),"Add the coverage URL",IF(OR(J{r}>{DATE},M{r}>{DATE}),"Date is after Today on Settings",'
                           f'IF(AND(TRIM(E{r})<>"",COUNTIF({ml("E")},E{r})>1),"OK: also on another row for a different angle","OK"))))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: ML_HEAD.index(h) + 1
    nf = {7: 'dd mmm yyyy', 10: 'dd mmm yyyy', 11: 'dd mmm yyyy', 12: 'dd mmm yyyy', 13: 'dd mmm yyyy', idx('Days since their article'): '0', idx('Next date'): 'dd mmm yyyy'}
    K.style_body(ws, ML_FIRST, ML_LAST, len(ML_HEAD), formula_cols=ML_F, number_formats=nf,
                 wrap_cols=(6, 8, 14, 17, idx('Fit'), idx('Next action'), idx('Data check')))
    for r in range(ML_FIRST, ML_FIRST + len(MEDIA)):
        ws.row_dimensions[r].height = 32
    K.dropdown(ws, f'C{ML_FIRST}:C{ML_LAST}', OUT_R)
    K.dropdown(ws, f'D{ML_FIRST}:D{ML_LAST}', BEAT_R, 'The beat this journalist really covers, from their recent articles.')
    K.dropdown(ws, f'H{ML_FIRST}:H{ML_LAST}', ab('A'), 'Angles from the Angle Bank.')
    K.dropdown(ws, f'I{ML_FIRST}:I{ML_FIRST + 299}', '"Yes,No"', 'Offer one outlet the story first, under embargo.')
    K.dropdown(ws, f'O{ML_FIRST}:O{ML_LAST}', LINK_R, 'Check the coverage page: a normal link (Follow), rel nofollow, sponsored or ugc, or no link.')
    K.dropdown(ws, f'P{ML_FIRST}:P{ML_LAST}', '"Yes,No"', 'Yes if they asked you not to email again. The sheet will never suggest them again.')
    fc = MC['Fit']
    ws.conditional_formatting.add(f'{fc}{ML_FIRST}:{fc}{ML_LAST}', CellIsRule(operator='equal', formula=['"Good fit"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.conditional_formatting.add(f'{fc}{ML_FIRST}:{fc}{ML_LAST}', FormulaRule(formula=[f'OR(LEFT({fc}{ML_FIRST},6)="Do not",LEFT({fc}{ML_FIRST},5)="Asked")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    sc = MC['Status']
    for v, fill in (('Covered', 'B7E4A0'), ('Replied', 'FCE5CD'), ('No reply', 'EEEEEE'), ('Asked to stop', 'EEEEEE')):
        ws.conditional_formatting.add(f'{sc}{ML_FIRST}:{sc}{ML_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    na = MC['Next action']
    for start, fill, fc_ in (('Send', 'FFF4CC', '1F1F1F'), ('Answ', 'FCE5CD', '9B2C1F'), ('Than', 'D9F2C4', '1F1F1F'), ('Do n', 'EEEEEE', '9B2C1F'), ('Clos', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{na}{ML_FIRST}:{na}{ML_LAST}', FormulaRule(formula=[f'LEFT({na}{ML_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    dc = MC['Data check']
    ws.conditional_formatting.add(f'{dc}{ML_FIRST}:{dc}{ML_LAST}', FormulaRule(formula=[f'AND({dc}{ML_FIRST}<>"",LEFT({dc}{ML_FIRST},2)<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{MC["Data check"]}{ML_LAST}'
    return ws


def templates_sheet(wb):
    ws = wb.create_sheet('Pitch Templates')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Pitch templates', 'Eight short pitches. Replace every [square bracket] with real details. The word count checks each one against the limit on Settings.')
    K.header_row(ws, 4, ['#', 'Template', 'Use it for', 'Subject line', 'Email (copy this)', 'Words', 'Length check'], formula_cols=(6, 7), widths=[6, 20, 28, 34, 90, 8, 16])
    for i, (code, name, use, subj, body) in enumerate(TEMPLATES):
        r = 5 + i
        for col, v in enumerate([code, name, use, subj, body], 1):
            cell = ws.cell(row=r, column=col, value=v)
            cell.font = K.f(10, col in (1, 2))
            cell.alignment = Alignment(wrap_text=True, vertical='top')
            cell.border = K.BORDER
        ws[f'F{r}'] = f'={words(f"E{r}")}'
        ws[f'G{r}'] = f'=IF(F{r}<={MAXW},"OK: under "&{MAXW},"Too long: cut "&(F{r}-{MAXW})&" words")'
        for col in ('F', 'G'):
            ws[f'{col}{r}'].fill, ws[f'{col}{r}'].border, ws[f'{col}{r}'].font = K.FORMULA_FILL, K.BORDER, K.f(10)
            ws[f'{col}{r}'].alignment = Alignment(vertical='top', wrap_text=True)
        ws.row_dimensions[r].height = 15 * (body.count('\n') + 2 + len(body) // 95)
    ws.conditional_formatting.add('G5:G12', FormulaRule(formula=['LEFT(G5,3)="Too"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.cell(row=15, column=2, value='Rules for every pitch').font = K.f(11, True, K.DEEP)
    for i, t in enumerate([
        'One journalist, one email, one story. Mention their recent article so they see why it is for them. Never send to someone off the beat.',
        'Put the number in the subject line and the first sentence. Write the method in one line and link to the page with the full data.',
        'Stay under the word limit on Settings. In Muck Rack\'s State of Journalism 2026, 69% of journalists said they prefer pitches under 200 words.',
        'Send one follow up (P7) with one new detail, then stop. Honour every request to stop and mark it on the Media List.',
        'Never pay for coverage that carries a followed link, and never ask for keyword rich anchor text. Paid placements need rel="sponsored".',
        'Have the expert ready before you pitch. A reply you cannot answer the same day is a lost story.',
    ]):
        ws.cell(row=16 + i, column=2, value=f'{i + 1}.').font = K.f(10, True)
        cc = ws.cell(row=16 + i, column=3, value=t)
        cc.font = K.f(10)
        cc.alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells(start_row=16 + i, start_column=3, end_row=16 + i, end_column=5)
        ws.row_dimensions[16 + i].height = 28
    ws.freeze_panes = 'A5'
    return ws


def plan_sheet(wb):
    ws = wb.create_sheet('Campaign Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Campaign plan', 'Choose one angle. Every task date counts back from its launch date. Mark tasks done as you go.')
    for col, w in zip('ABCDEFG', [14, 70, 12, 14, 10, 24, 30]):
        ws.column_dimensions[col].width = w
    labels = [('Angle for this campaign', A1, True), ('Pitch by date from the Angle Bank', None, False), ('Launch date override (optional)', None, True), ('Launch date used', None, False)]
    for i, (lab, val, inp) in enumerate(labels):
        r = 4 + i
        ws.cell(row=r, column=1, value=lab).font = K.f(10, True)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        cc = ws.cell(row=r, column=3, value=val)
        cc.fill = K.INPUT_FILL if inp else K.FORMULA_FILL
        cc.border = K.BORDER
        cc.font = K.f(10, True)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=4)
    ws['C5'] = f'=IFERROR(INDEX({ab("Pitch by")},MATCH(C4,{ab("A")},0)),"")'
    ws['C7'] = f'=IF(C6<>"",C6,IF(C5="",{DATE},C5))'
    for a in ('C5', 'C6', 'C7'):
        ws[a].number_format = 'dd mmm yyyy'
    K.dropdown(ws, 'C4', ab('A'), 'Angles from the Angle Bank.')
    ws['F4'] = f'=IFERROR("Angle Score "&INDEX({ab("Angle Score (0 to 100)")},MATCH(C4,{ab("A")},0))&": "&INDEX({ab("Verdict")},MATCH(C4,{ab("A")},0)),"")'
    ws['F5'] = f'=IFERROR("Fix first: "&INDEX({ab("Fix first")},MATCH(C4,{ab("A")},0)),"")'
    ws['F4'].font = ws['F5'].font = K.f(10, True, K.DEEP)
    head = ['Days from launch', 'Task', 'Owner', 'Due', 'Done?', 'Status', 'Notes']
    K.header_row(ws, CP_FIRST - 1, head, formula_cols=(4, 6))
    for i, (off, task, own, done) in enumerate(PLAN):
        r = CP_FIRST + i
        ws[f'A{r}'], ws[f'B{r}'], ws[f'C{r}'], ws[f'E{r}'] = off, task, own, done
        ws[f'D{r}'] = f'=IF(B{r}="","",$C$7+A{r})'
        ws[f'F{r}'] = (f'=IF(B{r}="","",IF(E{r}="Yes","Done",IF(D{r}<{DATE},"Overdue by "&({DATE}-D{r})&IF({DATE}-D{r}=1," day"," days"),'
                       f'IF(D{r}={DATE},"Due today","Due in "&(D{r}-{DATE})&IF(D{r}-{DATE}=1," day"," days")))))')
    last = CP_FIRST + len(PLAN) + 4
    K.style_body(ws, CP_FIRST, last, len(head), formula_cols=(4, 6), number_formats={1: '0', 4: 'dd mmm yyyy'}, wrap_cols=(2, 6, 7))
    for r in range(CP_FIRST + len(PLAN), last + 1):
        ws[f'D{r}'] = f'=IF(B{r}="","",$C$7+A{r})'
        ws[f'F{r}'] = (f'=IF(B{r}="","",IF(E{r}="Yes","Done",IF(D{r}<{DATE},"Overdue by "&({DATE}-D{r})&" days","Due in "&(D{r}-{DATE})&" days")))')
    K.dropdown(ws, f'E{CP_FIRST}:E{last}', '"Yes,No"')
    t = f'F{CP_FIRST}:F{last}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Done"'], fill=PatternFill('solid', fgColor='B7E4A0')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(F{CP_FIRST},7)="Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(F{CP_FIRST}="Due today",F{CP_FIRST}="Due in 1 day")'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.cell(row=last + 2, column=1, value='Offsets are a suggested rhythm, not a rule. Change the days, tasks and owners to fit your team. Add tasks in the empty yellow rows.').font = K.f(9, False, '777777', True)
    ws.freeze_panes = f'A{CP_FIRST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


TYPE_T = 15


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [46, 12, 3, 26, 11, 11, 11, 11, 11, 3]):
        ws.column_dimensions[col].width = w
    st = ml('Status')
    pitched = f'COUNTIF({ml("J")},"<>")'
    replied = f'COUNTIF({st},"Replied")+COUNTIF({st},"Covered")'
    kpis = [
        ('Angles in the bank', f'=COUNTIF({ab("A")},"?*")', '0'),
        ('Angles scored Pitch it', f'=COUNTIF({ab("Verdict")},"Pitch it")', '0'),
        ('Angles to strengthen first', f'=COUNTIF({ab("Verdict")},"Strengthen first")', '0'),
        ('Average Angle Score', f'=IFERROR(AVERAGE({ab("Angle Score (0 to 100)")}),"")', '0'),
        ('Angles with something to fix', f'=COUNTIFS({ab("A")},"?*",{ab("Fix first")},"<>Ready")', '0'),
        ('Data stories citable (number, source and method on a page)', f'=COUNTIF({ab("Citable?")},"Yes*")', '0'),
        ('Angles with a pitch window closing in 14 days', f'=COUNTIFS({ab("Pitch by")},">="&{DATE},{ab("Pitch by")},"<="&({DATE}+14),{ab("S")},"<>Parked",{ab("S")},"<>Coverage won")', '0'),
        ('Journalists on the Media List', f'=COUNTIF({ml("A")},"?*")', '0'),
        ('Pitches sent', f'={pitched}', '0'),
        ('Reply rate', f'=IFERROR(({replied})/{pitched},"")', '0%'),
        ('Pieces of coverage', f'=COUNTIF({ml("M")},"<>")', '0'),
        ('Coverage with a followed link', f'=COUNTIFS({ml("M")},"<>",{ml("O")},"Follow")', '0'),
        ('Coverage with any link', f'=COUNTIFS({ml("M")},"<>",{ml("O")},"<>No link",{ml("O")},"<>")', '0'),
        ('Coverage with no link (ask once)', f'=COUNTIFS({ml("M")},"<>",{ml("O")},"No link")', '0'),
        ('Follow ups due today', f'=COUNTIF({ml("Next action")},"Send follow up*")', '0'),
        ('Replies waiting for you', f'=COUNTIF({ml("Next action")},"Answer*")', '0'),
        ('Contacts flagged off beat', f'=COUNTIF({ml("Fit")},"Do not pitch*")', '0'),
        ('Campaign tasks overdue', f'=COUNTIF({CPS}!$F${CP_FIRST}:$F${CP_FIRST + len(PLAN) + 4},"Overdue*")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'MEDIA PIPELINE'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, 5, 4, ['Status', 'Journalists'])
    for i, s in enumerate(MSTAT):
        r = 6 + i
        ws.cell(row=r, column=4, value=s)
        ws.cell(row=r, column=5, value=f'=COUNTIF({st},D{r})')
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=TYPE_T - 1, column=4, value='RESULTS BY ANGLE TYPE').font = K.f(10, True, K.DEEP)
    head_cells(ws, TYPE_T, 4, ['Angle type', 'Angles', 'Average score', 'Pitched', 'Coverage', 'Linked coverage'])
    ws.row_dimensions[TYPE_T].height = 30
    for i in range(len(TYPES)):
        r = TYPE_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!H{TY_F + i}')
        ws.cell(row=r, column=5, value=f'=COUNTIF({ab("C")},D{r})')
        ws.cell(row=r, column=6, value=f'=IFERROR(AVERAGEIF({ab("C")},D{r},{ab("Angle Score (0 to 100)")}),"")').number_format = '0'
        ws.cell(row=r, column=7, value=f'=SUMIF({ab("C")},D{r},{ab("Journalists pitched")})')
        ws.cell(row=r, column=8, value=f'=SUMIF({ab("C")},D{r},{ab("Coverage")})')
        ws.cell(row=r, column=9, value=f'=SUMIF({ab("C")},D{r},{ab("Linked coverage")})')
        for cc in range(4, 10):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.conditional_formatting.add(f'F{TYPE_T + 1}:F{TYPE_T + len(TYPES)}', ColorScaleRule(start_type='num', start_value=30, start_color='FFFFFF', end_type='num', end_value=100, end_color='8BC34A'))
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Media pipeline'
    ch.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + len(MSTAT)), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + len(MSTAT)))
    ch.legend = None
    ch.height, ch.width = 7.5, 16
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'K4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Average Angle Score by type'
    ch2.add_data(Reference(ws, min_col=6, min_row=TYPE_T + 1, max_row=TYPE_T + len(TYPES)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=TYPE_T + 1, max_row=TYPE_T + len(TYPES)))
    ch2.legend = None
    ch2.height, ch2.width = 8.5, 16
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'K20')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    angle_sheet(wb)
    media_sheet(wb)
    templates_sheet(wb)
    plan_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'GreenNest, every journalist, outlet, email address, .example URL, number, score and date in the demo are fictional and illustrative.', ''),
        ('Journalist survey numbers', 'Cision 2025 State of the Media (3,000+ journalists, 19 markets): 86% reject a pitch not aligned with their beat or '
                                      'audience; half receive over 50 pitches a week; 72% call press releases the most useful resource. Muck Rack State of '
                                      'Journalism 2026: 69% prefer pitches under 200 words.', 'https://www.cision.com/about/press-releases/2025-press-releases/cisions-2025-state-of-the-media-report-reveals-a-tipping-point-for-trust-technology-and-pr-journalist-partnerships-302448410/'),
        ('Links in coverage', 'Google\'s spam policies list optimised anchor text in press releases distributed on other sites, and advertorials that pass '
                              'ranking credit, as link spam. Paid placements are fine with rel="sponsored" or rel="nofollow".', 'https://developers.google.com/search/docs/essentials/spam-policies'),
        ('Assumptions', 'The Angle Score weights, the credibility rule, the smallest survey sample, the lead days per angle type, the 4 day follow up, the 7 '
                        'day close, the 90 day active window, the 1 day reactive window, the thresholds and the campaign plan offsets are assumptions of this kit. '
                        'Tune them on Settings and the Campaign Plan.', ''),
    ])
    K.start_here(
        wb, 'Digital PR Angles Kit',
        [
            'This workbook takes a story idea from rough angle to coverage: it scores every angle, says what to fix before you pitch, works out when to '
            'pitch, matches journalists to the beat, tells you the next action for every contact and tracks coverage and links.',
            f'A worked demo for a fictional energy app ({len(ANGLES)} angles, {len(MEDIA)} media rows, 8 pitch templates, a 16 task plan) shows every score, '
            'date and check working. Replace it with your own ideas.',
        ],
        [
            ('Angle Bank', 'One row per story idea, 500 rows ready. Credibility, Angle Score, verdict, fix first, pitch by date, timing, citable check, template and results.'),
            ('Media List', 'One row per journalist and angle, 300 rows ready. Beat match, fit, status, next action, next date and coverage follow up.'),
            ('Pitch Templates', 'Eight short pitches with live word counts, plus the rules for every pitch.'),
            ('Campaign Plan', 'Sixteen dated tasks counted back from the launch date of the angle you choose.'),
            ('Dashboard', '18 key numbers, the media pipeline, results by angle type and two charts.'),
            ('Settings', 'Your rules, score weights, angle types with lead times and templates, and the dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to find, test and pitch angles, including a 5 prompt chained workflow.'),
            ('Checklist', 'The digital PR routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on the Angle Bank, Media List and Campaign Plan.',
            'On Settings, set Today, your brand, domain, the smallest survey sample you will publish and the waits.',
            'Add 10 to 20 angles to the Angle Bank with the headline a journalist would run, the data source and honest 1 to 5 ratings.',
            'Fix what the Fix first column names, then approve the angles marked Pitch it.',
            'For each approved angle, add 20 to 40 journalists who wrote about the beat recently. Pitch only rows marked Good fit.',
            'Choose the angle on the Campaign Plan and work the tasks. Send pitches, one follow up, then stop.',
            'Log coverage and the link type. Ask once for a link where coverage has none. Review the Dashboard every week.',
        ],
        url,
    )
    order = ['Start Here', 'Angle Bank', 'Media List', 'Pitch Templates', 'Campaign Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:6] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Angle Bank', 'header_row': 4, 'rows': 12,
           'cols': [1, 3, len(AB_IN) + 2, len(AB_IN) + 3, len(AB_IN) + 4, len(AB_IN) + 6],
           'formula_idx': [2, 3, 4, 5]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Angle Bank', AB_HEAD, AB_FIRST, len(ANGLES), AC)):
        print(i, row['Angle'], '|', row['Credibility (1 to 5)'], row['Angle Score (0 to 100)'], row['Verdict'], '|', row['Fix first'], '|', row['Timing'],
              '|', row['Citable?'], row['Template'], row['Journalists pitched'], row['Coverage'], row['Linked coverage'], '|', row['Next step'], '|', row['Data check'])
    for i, row in enumerate(table(wb, 'Media List', ML_HEAD, ML_FIRST, len(MEDIA), MC)):
        print(i, row['Journalist'], '|', row['Beat match'], row['Days since their article'], row['Fit'], row['Template'], row['Status'], '|', row['Next action'], '|', row['Next date'], '|', row['Data check'])
    t = wb['Pitch Templates']
    print([(t[f'A{r}'].value, t[f'F{r}'].value, t[f'G{r}'].value) for r in range(5, 13)])
    p = wb['Campaign Plan']
    print(p['C5'].value, p['C7'].value, p['F4'].value, p['F5'].value)
    print([(p[f'A{r}'].value, p[f'D{r}'].value, p[f'F{r}'].value) for r in range(CP_FIRST, CP_FIRST + len(PLAN))])
    dsh = wb['Dashboard']
    print({dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)})
    print([[dsh.cell(row=r, column=c).value for c in range(4, 10)] for r in range(TYPE_T + 1, TYPE_T + 1 + len(TYPES))])


def check(wb):
    """Assert the worked examples used in the guide."""
    av = table(wb, 'Angle Bank', AB_HEAD, AB_FIRST, len(ANGLES), AC)
    for row in av:
        assert row['Data check'] == 'OK', (row['Angle'], row['Data check'])
    a = {r['Angle']: r for r in av}
    w = a['Winter heating in empty homes']
    assert (w['Credibility (1 to 5)'], w['Angle Score (0 to 100)'], w['Verdict'], w['Fix first'], w['Timing'], w['Template']) == \
        (5, 96, 'Pitch it', 'Ready', 'Pitch by 15 Dec 2026 (11 days)', 'P1'), w
    assert w['Citable?'] == 'Yes: number, source and method on a page' and w['Next step'] == 'Add 20 to 40 matched journalists, then pitch', w
    s = a['Standby power survey']
    assert (s['Credibility (1 to 5)'], s['Angle Score (0 to 100)'], s['Verdict'], s['Fix first']) == (2, 67, 'Strengthen first', 'Sample below 1,000: grow it or narrow the claim'), s
    p = a['Price cap reaction']
    assert (p['Credibility (1 to 5)'], p['Angle Score (0 to 100)'], p['Verdict'], p['Timing'], p['Template'], p['Citable?']) == (3, 81, 'Pitch it', 'Pitch today', 'P2', 'Not a data story'), p
    c = a['Cheapest hour to run appliances']
    assert (c['Angle Score (0 to 100)'], c['Fix first'], c['Citable?']) == (74, 'Build the landing page: number, method, chart', 'Partly: no page to cite yet'), c
    cr = a['City energy waste ranking']
    assert (cr['Angle Score (0 to 100)'], cr['Template'], cr['Journalists pitched'], cr['Coverage'], cr['Linked coverage']) == (87, 'P4', 8, 3, 2), cr
    assert cr['Next step'] == 'Ask once for links on coverage without one', cr
    assert a['Smart plug test']['Angle Score (0 to 100)'] == 69 and a['Smart plug test']['Verdict'] == 'Strengthen first', a['Smart plug test']
    assert a['Heat pump myths']['Angle Score (0 to 100)'] == 62 and a['Heat pump myths']['Next step'] == 'Sharpen the hook: score below 70', a['Heat pump myths']
    assert a['Founder story']['Verdict'] == 'Park' and a['Founder story']['Angle Score (0 to 100)'] == 39, a['Founder story']
    v = a['Valentine dinner energy cost']
    assert v['Fix first'] == 'Write up the method' and v['Timing'] == 'Pitch by 31 Jan 2027 (58 days)', v
    assert a['Halloween fright bills']['Timing'] == 'Missed: the window closed 10 Oct 2026', a['Halloween fright bills']
    assert a['Black Friday smart device spend']['Timing'] in ('', None), a['Black Friday smart device spend']
    mv = table(wb, 'Media List', ML_HEAD, ML_FIRST, len(MEDIA), MC)
    want = {
        0: ('Good fit', 'Send pitch P6'), 1: ('Good fit', 'Send pitch P1'), 2: ('Do not pitch: off beat', 'Do not pitch: off beat'),
        3: ('Check they still cover this: last article 186 days ago', 'Check they still cover this: last article 186 days ago'),
        4: ('Find a recent article first', 'Find a recent article first'),
        6: (None, 'Send follow up P7 today'), 7: (None, 'Follow up on 06 Dec 2026'), 8: (None, 'Close it: no reply'), 9: (None, 'Answer the same day'),
        10: (None, 'Thank them, log it and share the story'), 11: (None, 'Thank them and ask once for a link to the method page (P8)'),
        13: ('Asked to stop', 'Do not contact again'),
    }
    for i, (fit, act) in want.items():
        if fit:
            assert mv[i]['Fit'] == fit, (i, mv[i]['Fit'])
        assert mv[i]['Next action'] == act, (i, mv[i]['Next action'], act)
    assert mv[5]['Status'] == 'Pitched' and mv[5]['Next action'] == 'Follow up on 08 Dec 2026', mv[5]
    for i, row in enumerate(mv):
        assert row['Data check'].startswith('OK'), (i, row['Data check'])
    assert mv[1]['Data check'] == 'OK: also on another row for a different angle', mv[1]
    t = wb['Pitch Templates']
    for r in range(5, 13):
        assert t[f'G{r}'].value.startswith('OK'), (r, t[f'F{r}'].value)
    pl = wb['Campaign Plan']
    assert pl['C7'].value == datetime.datetime(2026, 12, 15), pl['C7'].value
    st = [pl[f'F{r}'].value for r in range(CP_FIRST, CP_FIRST + len(PLAN))]
    assert st[6] == 'Overdue by 3 days' and st[7] == 'Overdue by 1 day' and st[8] == 'Due in 1 day' and st[10] == 'Due in 11 days', st
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)}
    assert kk['Angles in the bank'] == 12 and kk['Angles scored Pitch it'] == 5 and kk['Pieces of coverage'] == 3, kk
    assert kk['Coverage with no link (ask once)'] == 1 and kk['Pitches sent'] == 9 and abs(kk['Reply rate'] - 4 / 9) < 1e-9, kk
    assert kk['Campaign tasks overdue'] == 2 and kk['Follow ups due today'] == 1 and kk['Contacts flagged off beat'] == 1, kk
    assert mv[6]['Next date'] == datetime.datetime(2026, 12, 4), mv[6]
    assert wb[S]['E10'].value == 100
    return av
