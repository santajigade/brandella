"""Google Business Profile Kit workbook (asset 26).

Profiles: one row per location with its signage name, rating and recent reviews. It scores each profile 0 to 100 on
5 factors (field completeness, freshness, reviews and replies, guideline safety, interaction trend), gives a stage,
the factor with the most points to gain and a suggested first task.
Field Audit (500 rows): one row per profile field per location. The sheet weights each field, counts characters,
checks Google's rules it can check in a spreadsheet (keywords in the name, links or offers in the description, a
social page as the website, untracked links, short phone numbers, too many categories) and gives points, a priority,
an action and a recheck date.
Posts and Photos (300 rows): every update, offer, event, photo and video with its status (live, ended, archived).
Performance (300 rows): monthly metrics from the Performance report with interactions, rate and trend.
Search Terms (300 rows): monthly search terms split into branded and discovery, with service gaps.
Action Plan and Dashboard sum it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

PR_FIRST, PR_LAST = 5, 29       # Profiles (25 rows)
FA_FIRST, FA_LAST = 5, 504      # Field Audit (500 rows)
PO_FIRST, PO_LAST = 5, 304      # Posts and Photos (300 rows)
PF_FIRST, PF_LAST = 5, 304      # Performance (300 rows)
ST_FIRST, ST_LAST = 5, 304      # Search Terms (300 rows)
AP_FIRST, AP_LAST = 5, 104      # Action Plan (100 rows)
S = 'Settings'
PRS, FAS, POS, PFS, STS, APS = 'Profiles', "'Field Audit'", "'Posts and Photos'", 'Performance', "'Search Terms'", "'Action Plan'"

RULES = [
    ('Your brand name', 'Pinecone Cafe', '@'),
    ('Your website domain (no https, no www)', 'pinecone.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 3), 'dd mmm yyyy'),
    ('Posts (updates, offers, events) per profile in 30 days for full marks', 4, '0'),
    ('Photos and videos per profile in 30 days for full marks', 6, '0'),
    ('New reviews per profile in 30 days for full marks', 10, '0'),
    ('Rating that earns zero rating marks', 3.5, '0.0'),
    ('Rating that earns full rating marks', 4.8, '0.0'),
    ('Description character limit (Google: 750)', 750, '0'),
    ('Posts without an end date are archived after this many days (Google: 6 months)', 183, '0'),
    ('Recheck each profile field every this many days', 90, '0'),
    ('Trend counts as Up or Down beyond this change', 0.10, '0%'),
    ('Stage Strong when the Profile Score is at least', 80, '0'),
    ('Stage Solid when at least', 50, '0'),
    ('Stage Weak when at least (below = At risk)', 35, '0'),
]
(BRAND, SITE, DATE, FULLP, FULLM, FULLR, RLOW, RHIGH, DLIM, ARCH, RECHK, TRND, ST_S, ST_O, ST_W) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [
    ('Field completeness', 45, 'Fix the P1 rows on the Field Audit tab, then fill every Missing field'),
    ('Freshness', 15, 'Post one update a week and add new photos of real work every month'),
    ('Reviews and replies', 20, 'Ask every customer for a review and reply to every review within 2 days'),
    ('Guideline safety', 10, 'Fix the rule problems on the Field Audit tab before anything else'),
    ('Interaction trend', 10, 'Check hours, buttons and photos, then compare search terms with your services'),
]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
F_NAMES, F_TASKS = f'{S}!$D$5:$D$9', f'{S}!$F$5:$F$9'

# Profile fields: name, section, weight, character limit, how to fix
FIELDS = [
    ('Business name', 'Identity', 10, None, 'Use your real world name exactly as on your signage. No keywords, taglines or locations.'),
    ('Primary category', 'Identity', 10, None, 'Choose the most specific category that completes "This business IS a". Check what top local rivals use.'),
    ('Additional categories', 'Identity', 5, None, 'Add only categories that are true. Google allows up to 9 more. Fewer and more specific is better.'),
    ('Address or service area', 'Identity', 6, None, 'Use the precise address. No P.O. boxes or virtual offices. Service area businesses hide the address.'),
    ('Phone', 'Contact', 6, None, 'Use a local number that reaches this location and is under your direct control.'),
    ('Website link', 'Contact', 6, None, 'Link to this location\'s own page on your site and add UTM tags so visits show in analytics.'),
    ('Chat (WhatsApp or text)', 'Contact', 3, None, 'Link WhatsApp or a text number under Contact, and decide who answers and how fast.'),
    ('Booking or ordering link', 'Contact', 4, None, 'Add the booking, appointment or ordering link customers really use.'),
    ('Hours', 'Hours', 8, None, 'Enter regular customer facing hours and check them against the door sign.'),
    ('Special hours', 'Hours', 4, None, 'Add holiday and festival hours before each holiday.'),
    ('Description', 'About', 6, 750, 'Write what you do, for whom and where, in plain words. No links, offers or prices.'),
    ('Opening date', 'About', 1, None, 'Add the month and year you opened.'),
    ('Attributes', 'About', 4, None, 'Tick every attribute that is true: accessibility, payments, amenities, service options.'),
    ('Services or menu', 'Offer', 7, None, 'List every service or menu item with a short plain description. No prices or phone numbers in names.'),
    ('Products', 'Offer', 3, None, 'Add your main products with photos, where Google offers the products editor.'),
    ('Logo and cover photo', 'Photos', 4, None, 'Upload a clear logo and a cover photo that shows the place.'),
    ('Photos by type', 'Photos', 6, None, 'Add at least 3 each of exterior, interior, product and at work photos, plus team photos. Real, well lit, no heavy filters.'),
    ('Videos', 'Photos', 2, None, 'Add short real videos of the place, the team or the work.'),
    ('Social profile links', 'Contact', 2, None, 'Add one link per social platform you really use.'),
    ('Questions customers ask', 'About', 3, None, 'Answer parking, payment, booking and access questions in the description, services, updates and on your website FAQ.'),
]
FT_F = 5
FT_L = FT_F + len(FIELDS) + 4   # room for 5 more fields
FL_N, FL_SEC, FL_W, FL_LIM, FL_FIX = (f'{S}!${c}${FT_F}:${c}${FT_L}' for c in 'HIJKL')
SECTIONS = ['Identity', 'Contact', 'Hours', 'About', 'Offer', 'Photos']
FSTAT = ['Complete', 'Needs update', 'Missing', 'Not available']
BTYPE = ['Storefront', 'Service area', 'Hybrid']
PTYPE = ['Update', 'Offer', 'Event', 'Photo', 'Video']
ASTAT = ['To do', 'In progress', 'Done']
OWNERS = ['Store manager', 'Marketing', 'SEO', 'Owner']
NAME_WORDS = ['best', 'cheap', 'near me', '24/7', 'no. 1', 'top rated', 'number one', 'open now', 'offer', 'sale', 'discount', '#1']
PROMO_WORDS = ['% off', 'discount', 'offer', 'sale', 'cheapest', 'free delivery', 'coupon', 'call now']
BRAND_TERMS = ['pinecone', 'pine cone']
SERVICE_TERMS = ['coffee', 'cafe', 'breakfast', 'brunch', 'bakery', 'croissant', 'cold brew', 'sandwich', 'cake', 'tea']
NW_RNG, PW_RNG, BT_RNG, SV_RNG = f'{S}!$T$5:$T$20', f'{S}!$U$5:$U$16', f'{S}!$V$5:$V$12', f'{S}!$W$5:$W$34'

# Demo: Pinecone Cafe, a fictional chain of 3 cafes in Bengaluru (pinecone.example). All data is illustrative.
U = 'https://pinecone.example/'
NAME = 'Pinecone Cafe'
LOCS = [
    # location, name on signage, profile link, business type, verified, rating, review count, reviews 30 days, replied, notes
    ('Indiranagar', NAME, 'https://maps.example/pinecone-indiranagar', 'Storefront', 'Yes', 4.6, 412, 11, 11, 'Flagship, open since 2019'),
    ('Koramangala', NAME, 'https://maps.example/pinecone-koramangala', 'Storefront', 'Yes', 4.4, 268, 6, 3, 'Name edited by an old agency'),
    ('HSR Layout', NAME, 'https://maps.example/pinecone-hsr', 'Storefront', 'Yes', 4.3, 37, 4, 1, 'Opened August 2026'),
]
K1, K2, K3 = (l[0] for l in LOCS)
C, NU, MI, NA = 'Complete', 'Needs update', 'Missing', 'Not available'
DESC1 = ('Pinecone Cafe in Indiranagar serves single origin coffee, fresh croissants, all day breakfast and brunch on 100 Feet Road. '
         'We roast our beans in Bengaluru, bake every morning and keep a quiet upstairs room with power sockets for people who work from the cafe. '
         'Vegetarian and vegan options are marked on the menu. Book a table online or walk in from 8 am. Families, students and remote workers are welcome, '
         'and our team speaks English, Kannada and Hindi.')
DESC2 = ('Pinecone Cafe Koramangala serves specialty coffee, cold brew, cakes and sandwiches near Sony World Signal. '
         'Get 20% off on weekday mornings. Order online for delivery or visit us for brunch.')
# field values per location: (value shown, status, last checked, notes)
FA = {
    'Business name': [(NAME, C, '2026-11-20', ''), ('Pinecone Cafe Best Coffee Koramangala', C, '2026-11-20', 'Changed by an old agency in 2024'), (NAME, C, '2026-11-21', '')],
    'Primary category': [('Cafe', C, '2026-11-20', ''), ('Coffee shop', C, '2026-11-20', ''), ('Cafe', C, '2026-11-21', '')],
    'Additional categories': [('Coffee shop, Breakfast restaurant, Bakery', C, '2026-11-20', ''), ('Cafe, Bakery', C, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Address or service area': [('12, 100 Feet Road, Indiranagar, Bengaluru 560038', C, '2026-11-20', ''), ('8, 80 Feet Road, Koramangala 4th Block, Bengaluru 560034', C, '2026-11-20', ''),
                                ('21, 27th Main, HSR Layout Sector 1, Bengaluru 560102', C, '2026-11-21', '')],
    'Phone': [('+91 80 4000 1201', C, '2026-11-20', ''), ('+91 80 4000 1202', C, '2026-11-20', ''), ('80 4000 12', C, '2026-11-21', 'Two digits missing')],
    'Website link': [(U + 'indiranagar/?utm_source=google&utm_medium=organic&utm_campaign=gbp', C, '2026-11-20', ''), (U + 'koramangala/', C, '2026-11-20', ''),
                     ('https://instagram.com/pineconehsr', C, '2026-11-21', 'Set by the opening team')],
    'Chat (WhatsApp or text)': [('WhatsApp click to chat link', C, '2026-11-20', ''), (None, MI, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Booking or ordering link': [('Table booking link', C, '2026-11-20', ''), ('Delivery ordering link', C, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Hours': [('8 am to 11 pm daily', C, '2026-11-20', ''), ('8 am to 10 pm daily', C, '2026-11-20', ''), ('9 am to 10 pm daily', C, '2026-11-21', '')],
    'Special hours': [('Christmas and New Year set', C, '2026-11-20', ''), (None, MI, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Description': [(DESC1, C, '2026-11-20', ''), (DESC2, C, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Opening date': [('June 2019', C, '2026-11-20', ''), ('March 2022', C, '2026-11-20', ''), ('August 2026', C, '2026-11-21', '')],
    'Attributes': [('Free WiFi, outdoor seating, vegetarian and vegan options, wheelchair accessible entrance', C, '2026-11-20', ''),
                   ('Free WiFi, delivery', NU, '2026-11-20', 'Seating and accessibility missing'), (None, MI, '2026-11-21', '')],
    'Services or menu': [('Menu with 42 items and photos', C, '2026-11-20', ''), ('Menu from 2025, old prices', NU, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Products': [(None, NA, '2026-11-20', 'Products editor not offered here'), (None, NA, '2026-11-20', ''), (None, NA, '2026-11-21', '')],
    'Logo and cover photo': [('Logo and terrace cover', C, '2026-11-20', ''), ('Logo and storefront cover', C, '2026-11-20', ''), ('Logo only', NU, '2026-11-21', '')],
    'Photos by type': [('64 photos: exterior, interior, food, team', C, '2026-11-20', ''), ('18 photos, no interior or team', NU, '2026-11-20', ''),
                       ('5 photos, all from customers', NU, '2026-11-21', '')],
    'Videos': [('2 short videos', C, '2026-11-20', ''), (None, MI, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Social profile links': [('Instagram only', NU, '2026-11-20', 'Facebook link missing'), ('Instagram, Facebook', C, '2026-11-20', ''), (None, MI, '2026-11-21', '')],
    'Questions customers ask': [('Parking, WiFi and pets answered on the site', NU, '2026-11-20', 'Add them to updates too'), (None, MI, '2026-08-15', 'Not checked since August'),
                                (None, MI, '2026-11-21', '')],
}
FA_ORDER = [1, 0, 2]   # Koramangala first, so the preview shows rule checks and missing fields
FA_ROWS = [(LOCS[i][0], fname, *FA[fname][i]) for i in FA_ORDER for fname in [f[0] for f in FIELDS]]
POSTS = [
    # location, type, date, topic, button, link, end date, notes
    (K1, 'Update', '2026-11-05', 'New winter coffee menu', 'Learn more', U + 'indiranagar/menu/?utm_source=google&utm_medium=organic&utm_campaign=gbp_post', None, ''),
    (K1, 'Photo', '2026-11-06', 'Winter menu drinks', None, None, None, ''),
    (K1, 'Photo', '2026-11-06', 'Barista team', None, None, None, ''),
    (K1, 'Update', '2026-11-12', 'Work friendly upstairs room', 'Book', U + 'indiranagar/book/?utm_source=google&utm_medium=organic&utm_campaign=gbp_post', None, ''),
    (K1, 'Photo', '2026-11-13', 'Upstairs room', None, None, None, ''),
    (K1, 'Event', '2026-11-19', 'Latte art workshop', 'Sign up', U + 'events/latte-art/?utm_source=google&utm_medium=organic&utm_campaign=gbp_post', '2026-11-30', ''),
    (K1, 'Photo', '2026-11-20', 'Latte art workshop', None, None, None, ''),
    (K1, 'Video', '2026-11-21', 'Workshop clip', None, None, None, ''),
    (K1, 'Update', '2026-11-26', 'Christmas and New Year hours', 'Call', None, None, ''),
    (K1, 'Photo', '2026-11-28', 'Christmas cakes', None, None, None, ''),
    (K1, 'Photo', '2026-12-01', 'Terrace at night', None, None, None, ''),
    (K2, 'Update', '2026-05-10', 'Summer cold brew', 'Order online', U + 'koramangala/order/', None, 'No end date'),
    (K2, 'Offer', '2026-10-01', 'Weekday breakfast offer', 'View offer', U + 'koramangala/', '2026-10-31', ''),
    (K2, 'Photo', '2026-10-14', 'Cold brew', None, None, None, ''),
    (K2, 'Update', '2026-11-18', 'New cake counter', 'Order online', U + 'koramangala/order/', None, ''),
    (K2, 'Photo', '2026-11-18', 'Cake counter', None, None, None, ''),
    (K2, 'Photo', '2026-11-25', 'Storefront', None, None, None, ''),
    (K3, 'Update', '2026-08-20', 'Now open in HSR Layout', 'Call', None, None, ''),
    (K3, 'Photo', '2026-11-08', 'Opening week', None, None, None, ''),
]
MONTHS = [datetime.date(2026, m, 1) for m in range(6, 12)]
PERF = {
    # views, searches, calls, messages, bookings, directions, website clicks
    K1: [(4200, 2600, 60, 10, 40, 380, 150), (4350, 2650, 62, 12, 42, 390, 155), (4500, 2700, 64, 14, 45, 410, 160),
         (4700, 2800, 66, 15, 48, 420, 170), (4900, 2900, 70, 16, 52, 440, 175), (5200, 3050, 74, 18, 56, 470, 190)],
    K2: [(3100, 1900, 45, 0, 30, 320, 110), (3150, 1950, 46, 0, 31, 325, 112), (3200, 1980, 44, 0, 30, 330, 116),
         (3150, 1960, 43, 0, 29, 325, 113), (3100, 1940, 42, 0, 28, 320, 110), (2950, 1850, 38, 0, 24, 280, 98)],
    K3: [None, None, (600, 420, 8, 0, 0, 60, 4), (900, 610, 11, 0, 0, 85, 6), (1150, 790, 13, 0, 0, 104, 7), (1300, 880, 15, 0, 0, 118, 8)],
}
PF_ROWS = [(loc, MONTHS[i], *PERF[loc][i]) for loc in (K1, K2, K3) for i in range(len(MONTHS)) if PERF[loc][i]]
NOV = datetime.date(2026, 11, 1)
TERMS = [
    (K1, NOV, 'pinecone cafe', 820), (K1, NOV, 'cafe near me', 640), (K1, NOV, 'coffee shop indiranagar', 310), (K1, NOV, 'breakfast near me', 220),
    (K1, NOV, 'pet friendly places indiranagar', 95), (K1, NOV, 'pinecone indiranagar', 80),
    (K2, NOV, 'pinecone koramangala', 400), (K2, NOV, 'cafe near me', 520), (K2, NOV, 'cold brew near me', 150), (K2, NOV, 'dessert places koramangala', 130),
    (K2, NOV, 'late night food koramangala', 60),
    (K3, NOV, 'cafe in hsr layout', 210), (K3, NOV, 'brunch near me', 90), (K3, NOV, 'pinecone hsr', 60), (K3, NOV, 'quiet place to work hsr', 45),
]
ACTIONS = [
    # location, section, task, owner, due, status, done on, notes
    (K2, 'Identity', 'Change the business name back to Pinecone Cafe', 'SEO', '2026-12-04', 'To do', None, 'Guideline risk'),
    (K2, 'About', 'Rewrite the description without the 20% offer', 'Marketing', '2026-12-05', 'To do', None, ''),
    (K3, 'Contact', 'Correct the phone number', 'Store manager', '2026-12-02', 'In progress', None, ''),
    (K3, 'Contact', 'Replace the Instagram link with the HSR page on the website', 'SEO', '2026-12-04', 'To do', None, ''),
    (K3, 'Offer', 'Add the full menu with photos', 'Store manager', '2026-12-10', 'To do', None, ''),
    (K2, 'Hours', 'Add Christmas and New Year hours', 'Store manager', '2026-12-01', 'To do', None, ''),
    (K1, 'Contact', 'Add the Facebook page link', 'Marketing', '2026-11-28', 'Done', '2026-11-27', ''),
]

PR_IN = ['Location', 'Name on your signage', 'Profile link', 'Business type', 'Verified?', 'Google rating', 'Google review count',
         'New reviews, last 30 days', 'Of those, replied', 'Notes']
PR_FH = ['Fields audited', 'Points possible', 'Points earned', 'Field completeness', 'Fields missing', 'Fields to update', 'Rule problems',
         'Posts, last 30 days', 'Days since last post', 'Photos and videos, last 30 days', 'Freshness', 'Reply rate, last 30 days',
         'Reviews and replies', 'Guideline safety', 'Interactions, last month', 'Change vs 3 month average', 'Interaction trend',
         'Profile Score (0 to 100)', 'Stage', 'Biggest gain', 'Points to gain there', 'Suggested first task', 'P1 fixes open', 'Data check']
PR_HID = [f'Points lost {k + 1} (helper)' for k in range(len(FACTORS))] + ['Signage name (normalised)']
PR_HEAD = PR_IN + PR_FH + PR_HID
OC = {h: L(i + 1) for i, h in enumerate(PR_HEAD)}
PR_F = tuple(range(len(PR_IN) + 1, len(PR_HEAD) + 1))

FA_IN = ['Location', 'Field', 'What the profile shows now', 'Status', 'Last checked', 'Notes']
FA_FH = ['Section', 'Weight', 'Characters', 'Length check', 'Rule check', 'Points possible', 'Points earned', 'Points lost', 'Priority', 'Action', 'Recheck', 'Data check']
FA_HEAD = FA_IN + FA_FH
FC = {h: L(i + 1) for i, h in enumerate(FA_HEAD)}
FA_F = tuple(range(len(FA_IN) + 1, len(FA_HEAD) + 1))

PO_IN = ['Location', 'Type', 'Date published', 'Topic or service', 'Button', 'Link', 'End date (offers and events)', 'Notes']
PO_FH = ['Kind', 'Last 30 days?', 'Link tracked?', 'Status', 'Data check']
PO_HEAD = PO_IN + PO_FH
QC = {h: L(i + 1) for i, h in enumerate(PO_HEAD)}
PO_F = tuple(range(len(PO_IN) + 1, len(PO_HEAD) + 1))

PF_IN = ['Location', 'Month', 'Profile views', 'Searches', 'Calls', 'Messages', 'Bookings', 'Directions', 'Website clicks', 'Notes']
PF_FH = ['Interactions', 'Interaction rate', 'Previous 3 month average', 'Change vs 3 month average', 'Trend', 'Data check']
PF_HEAD = PF_IN + PF_FH
MC = {h: L(i + 1) for i, h in enumerate(PF_HEAD)}
PF_F = tuple(range(len(PF_IN) + 1, len(PF_HEAD) + 1))

ST_IN = ['Location', 'Month', 'Search term', 'Searches', 'Notes']
ST_FH = ['Type', 'Matches a service term', 'Share of the month', 'What to do', 'Data check']
ST_HEAD = ST_IN + ST_FH
TC = {h: L(i + 1) for i, h in enumerate(ST_HEAD)}
ST_F = tuple(range(len(ST_IN) + 1, len(ST_HEAD) + 1))


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def pr(h):
    return rng(PRS, OC.get(h, h), PR_FIRST, PR_LAST)


def fa(h):
    return rng(FAS, FC.get(h, h), FA_FIRST, FA_LAST)


def po(h):
    return rng(POS, QC.get(h, h), PO_FIRST, PO_LAST)


def pf(h):
    return rng(PFS, MC.get(h, h), PF_FIRST, PF_LAST)


def stt(h):
    return rng(STS, TC.get(h, h), ST_FIRST, ST_LAST)


def d(s):
    return datetime.date.fromisoformat(s) if isinstance(s, str) and s else s


def strip(x, chars=(' ', '.', ',', '-', "'", '(', ')', '/', '#', '&', ':', '|')):
    for ch in chars:
        x = f'SUBSTITUTE({x},"{ch}","")'
    return x


def norm_name(x):
    return strip(f'LOWER(TRIM({x}))')


def any_in(lst, text):
    return f'SUMPRODUCT(({lst}<>"")*ISNUMBER(SEARCH({lst},{text})))'


def first_in(lst, text):
    return f'LOOKUP(2,1/(({lst}<>"")*ISNUMBER(SEARCH({lst},{text}))),{lst})'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, profile fields, word lists and dropdown lists. Change a blue value and every score updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQRSTUVW', [58, 18, 3, 22, 9, 60, 3, 28, 11, 8, 10, 70, 3, 16, 14, 12, 14, 14, 3, 16, 16, 14, 16]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A22'] = ('Profile Score = completeness weight x points earned / points possible on the Field Audit + freshness weight x (half posts in 30 days / '
                 'full marks, half photos and videos in 30 days / full marks) + reviews weight x (half rating position between the zero and full marks '
                 'ratings, a quarter new reviews in 30 days / full marks, a quarter reply rate) + guideline weight x (1 with no rule problems, half with 1, '
                 'zero with 2 or more) + trend weight x (0.5 + change in interactions vs the 3 month average, between 0 and 1). Google says local results '
                 'are mainly based on relevance, distance and prominence and has not published weights, so every weight, target and threshold here is an '
                 'assumption for you to change. The 750 character description limit, the up to 9 additional categories and the 6 month post archive come from '
                 'Google\'s help pages.')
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

    ws['D3'] = 'PROFILE SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight', 'Suggested first task when this is the biggest gain']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w, task) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
        cell(5 + i, 6, task)
    ws['D10'], ws['E10'] = 'Total', '=SUM(E5:E9)'
    ws['E10'].fill, ws['E10'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=FT_F - 2, column=8, value='PROFILE FIELDS (weights add up to 100 and are assumptions; limits from Google)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Field', 'Section', 'Weight', 'Character limit', 'How to fix it']):
        ws.cell(row=FT_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i in range(FT_L - FT_F + 1):
        r = FT_F + i
        n, sec, w, lim, fix = FIELDS[i] if i < len(FIELDS) else (None, None, None, None, None)
        cell(r, 8, n)
        cell(r, 9, sec)
        cell(r, 10, w, True, '0')
        cell(r, 11, lim, True, '0')
        cell(r, 12, fix)
    ws.cell(row=FT_L + 1, column=8, value='Total')
    c = ws.cell(row=FT_L + 1, column=10, value=f'=SUM(J{FT_F}:J{FT_L})')
    c.fill, c.font = K.FORMULA_FILL, K.f(10, True)
    ws['N3'] = 'LISTS (used by the dropdowns)'
    ws['N3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('N', 'Field status', FSTAT, 4), ('O', 'Business type', BTYPE, 3), ('P', 'Post or media type', PTYPE, 5),
                            ('Q', 'Action status', ASTAT, 3), ('R', 'Owner', OWNERS, 8)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws['N15'] = 'Section'
    ws['N15'].font = K.f(9, True, '555555')
    for i, a in enumerate(SECTIONS):
        cc = ws[f'N{16 + i}']
        cc.value, cc.fill, cc.border, cc.font = a, K.INPUT_FILL, K.BORDER, K.f(10)
    ws['T3'] = 'WORD LISTS (edit freely)'
    ws['T3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('T', 'Words that do not belong in a business name', NAME_WORDS, 16), ('U', 'Promotional words for the description', PROMO_WORDS, 12),
                            ('V', 'Brand terms (branded searches)', BRAND_TERMS, 8), ('W', 'Service and product terms you offer', SERVICE_TERMS, 30)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        ws[f'{col}4'].alignment = Alignment(wrap_text=True)
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws.row_dimensions[4].height = 42
    return ws


def profiles_sheet(wb):
    ws = wb.create_sheet(PRS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Profiles', f'One row per Business Profile. Rows 5 to {4 + len(LOCS)} are DEMO rows for Pinecone Cafe, fictional cafes (illustrative numbers). 25 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Type each location, the name on its signage, rating, review count and last 30 days of reviews from your Business Profile. '
                'The grey columns pull in the Field Audit, Posts and Photos and Performance tabs, score the profile and name the biggest gain.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = ([14, 18, 30, 11, 9, 8, 9, 9, 9, 22] +
              [8, 8, 8, 10, 8, 8, 8, 8, 8, 9, 9, 9, 10, 9, 10, 10, 10, 10, 20, 18, 9, 42, 8, 26] + [12] * len(PR_HID))
    K.header_row(ws, 4, PR_HEAD, formula_cols=PR_F, widths=widths)
    c = OC
    lastm = f'DATE(YEAR({DATE}),MONTH({DATE})-1,1)'
    for r in range(PR_FIRST, PR_LAST + 1):
        i = r - PR_FIRST
        if i < len(LOCS):
            for col, v in enumerate(LOCS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Signage name (normalised)'] = f'=IF({e},"",{norm_name(f"B{r}")})'
        f['Fields audited'] = f'=IF({e},"",COUNTIF({fa("A")},A{r}))'
        f['Points possible'] = f'=IF({e},"",SUMIF({fa("A")},A{r},{fa("Points possible")}))'
        f['Points earned'] = f'=IF({e},"",SUMIF({fa("A")},A{r},{fa("Points earned")}))'
        f['Field completeness'] = f'=IF({e},"",IF(N({g("Points possible")})=0,0,{g("Points earned")}/{g("Points possible")}))'
        f['Fields missing'] = f'=IF({e},"",COUNTIFS({fa("A")},A{r},{fa("D")},"Missing"))'
        f['Fields to update'] = f'=IF({e},"",COUNTIFS({fa("A")},A{r},{fa("D")},"Needs update"))'
        rcr = fa('Rule check')
        f['Rule problems'] = f'=IF({e},"",SUMPRODUCT(({fa("A")}=A{r})*({rcr}<>"")*({rcr}<>"OK")*(LEFT({rcr},3)<>"Tip")))'
        f['Posts, last 30 days'] = f'=IF({e},"",COUNTIFS({po("A")},A{r},{po("Kind")},"Post",{po("Last 30 days?")},"Yes"))'
        f['Days since last post'] = f'=IF({e},"",IF(COUNTIFS({po("A")},A{r},{po("Kind")},"Post")=0,"No posts",{DATE}-_xlfn.MAXIFS({po("C")},{po("A")},A{r},{po("Kind")},"Post")))'
        f['Photos and videos, last 30 days'] = f'=IF({e},"",COUNTIFS({po("A")},A{r},{po("Kind")},"Media",{po("Last 30 days?")},"Yes"))'
        f['Freshness'] = f'=IF({e},"",0.5*MIN(1,{g("Posts, last 30 days")}/{FULLP})+0.5*MIN(1,{g("Photos and videos, last 30 days")}/{FULLM}))'
        f['Reply rate, last 30 days'] = f'=IF(OR({e},N(H{r})=0),"",MIN(1,N(I{r})/H{r}))'
        rr = g('Reply rate, last 30 days')
        f['Reviews and replies'] = (f'=IF({e},"",0.5*IF(F{r}="",0,MAX(0,MIN(1,(F{r}-{RLOW})/({RHIGH}-{RLOW}))))+0.25*MIN(1,N(H{r})/{FULLR})'
                                    f'+0.25*IF({rr}="",1,{rr}))')
        f['Guideline safety'] = f'=IF({e},"",IF({g("Rule problems")}=0,1,IF({g("Rule problems")}=1,0.5,0)))'
        f['Interactions, last month'] = f'=IF({e},"",IF(COUNTIFS({pf("A")},A{r},{pf("B")},{lastm})=0,"",SUMIFS({pf("Interactions")},{pf("A")},A{r},{pf("B")},{lastm})))'
        pavg = f'SUMIFS({pf("Previous 3 month average")},{pf("A")},A{r},{pf("B")},{lastm})'
        f['Change vs 3 month average'] = f'=IF(OR({e},{g("Interactions, last month")}=""),"",IF({pavg}=0,"",{g("Interactions, last month")}/{pavg}-1))'
        ch = g('Change vs 3 month average')
        f['Interaction trend'] = f'=IF({e},"",IF({ch}="",0.5,MAX(0,MIN(1,0.5+{ch}))))'
        fac = [g('Field completeness'), g('Freshness'), g('Reviews and replies'), g('Guideline safety'), g('Interaction trend')]
        f['Profile Score (0 to 100)'] = '=IF({},"",ROUND({},0))'.format(e, '+'.join(f'{FW[k]}*{fac[k]}' for k in range(len(FACTORS))))
        sc = g('Profile Score (0 to 100)')
        f['Stage'] = (f'=IF({e},"",IF({sc}>={ST_S},"Strong: keep it fresh",IF({sc}>={ST_O},"Solid: fix the gaps",IF({sc}>={ST_W},"Weak: focus here","At risk: start with the basics"))))')
        for k in range(len(FACTORS)):
            f[PR_HID[k]] = f'=IF({e},"",{FW[k]}*(1-{fac[k]})+{k}/1000)'
        hr = f'{c[PR_HID[0]]}{r}:{c[PR_HID[len(FACTORS) - 1]]}{r}'
        mx = f'MATCH(MAX({hr}),{hr},0)'
        f['Biggest gain'] = f'=IF({e},"",INDEX({F_NAMES},{mx}))'
        f['Points to gain there'] = f'=IF({e},"",ROUND(MAX({hr}),1))'
        f['Suggested first task'] = f'=IF({e},"",INDEX({F_TASKS},{mx}))'
        f['P1 fixes open'] = f'=IF({e},"",COUNTIFS({fa("A")},A{r},{fa("Priority")},"P1*"))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({pr("A")},A{r})>1,"Same location on two rows",IF(TRIM(B{r})="","Add the name on your signage",'
                           f'IF(E{r}<>"Yes","Verify the profile first: performance data needs a verified profile",IF(AND(F{r}<>"",OR(F{r}<1,F{r}>5)),"Rating must be 1 to 5",'
                           f'IF(N(I{r})>N(H{r}),"Replied cannot be more than new reviews",IF({g("Fields audited")}=0,"Audit the fields on the Field Audit tab","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PR_HEAD.index(h) + 1
    nf = {6: '0.0', 7: '#,##0', 8: '0', 9: '0'}
    for h in ['Field completeness', 'Freshness', 'Reply rate, last 30 days', 'Reviews and replies', 'Guideline safety', 'Change vs 3 month average', 'Interaction trend']:
        nf[idx(h)] = '0%'
    for h in ['Fields audited', 'Points possible', 'Fields missing', 'Fields to update', 'Rule problems', 'Posts, last 30 days', 'Days since last post',
              'Photos and videos, last 30 days', 'Interactions, last month', 'Profile Score (0 to 100)', 'P1 fixes open']:
        nf[idx(h)] = '#,##0'
    nf[idx('Points earned')] = '0.0'
    nf[idx('Points to gain there')] = '0.0'
    for h in PR_HID[:len(FACTORS)]:
        nf[idx(h)] = '0.000'
    K.style_body(ws, PR_FIRST, PR_LAST, len(PR_HEAD), formula_cols=PR_F, number_formats=nf,
                 wrap_cols=(2, 3, 10, idx('Stage'), idx('Biggest gain'), idx('Suggested first task'), idx('Data check')))
    K.dropdown(ws, f'D{PR_FIRST}:D{PR_LAST}', f'{S}!$O$5:$O$7', 'Service area businesses hide their address on Google.')
    K.dropdown(ws, f'E{PR_FIRST}:E{PR_LAST}', '"Yes,No"')
    sc = OC['Profile Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{PR_FIRST}:{sc}{PR_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    stc = OC['Stage']
    for start, fill, fc_ in (('Str', 'B7E4A0', '1F1F1F'), ('Sol', 'FFF4CC', '1F1F1F'), ('Wea', 'FCE5CD', '1F1F1F'), ('At ', 'F8D7D3', '9B2C1F')):
        ws.conditional_formatting.add(f'{stc}{PR_FIRST}:{stc}{PR_LAST}', FormulaRule(formula=[f'LEFT({stc}{PR_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for h in ['Field completeness', 'Freshness', 'Reviews and replies', 'Guideline safety', 'Interaction trend']:
        cc = OC[h]
        ws.conditional_formatting.add(f'{cc}{PR_FIRST}:{cc}{PR_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='B7E4A0'))
    rp = OC['Rule problems']
    ws.conditional_formatting.add(f'{rp}{PR_FIRST}:{rp}{PR_LAST}', CellIsRule(operator='greaterThan', formula=['0'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = OC['Data check']
    ws.conditional_formatting.add(f'{dc}{PR_FIRST}:{dc}{PR_LAST}', FormulaRule(formula=[f'AND({dc}{PR_FIRST}<>"",{dc}{PR_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for h in PR_HID:
        ws.column_dimensions[OC[h]].hidden = True
    for r in range(PR_FIRST, PR_FIRST + len(LOCS)):
        ws.row_dimensions[r].height = 44
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{OC["Data check"]}{PR_LAST}'
    return ws


def field_audit_sheet(wb):
    ws = wb.create_sheet('Field Audit')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Field audit', f'One row per profile field per location. Rows 5 to {4 + len(FA_ROWS)} are DEMO rows (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Open each profile as a customer would, in Search and in the Maps app, and copy what each field shows. Choose a status. '
                'The sheet checks the rules a spreadsheet can check, scores each field and tells you what to fix first. Fields and weights are on Settings.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, FA_HEAD, formula_cols=FA_F, widths=[14, 24, 46, 13, 11, 24, 10, 8, 10, 14, 30, 9, 9, 9, 20, 46, 22, 26])
    c = FC
    for r in range(FA_FIRST, FA_LAST + 1):
        i = r - FA_FIRST
        if i < len(FA_ROWS):
            row = list(FA_ROWS[i])
            row[4] = d(row[4])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        fm = f'MATCH(B{r},{FL_N},0)'
        f = {}
        f['Section'] = f'=IF({e},"",IFERROR(INDEX({FL_SEC},{fm}),""))'
        f['Weight'] = f'=IF({e},"",IFERROR(INDEX({FL_W},{fm})+0,0))'
        f['Characters'] = f'=IF(OR({e},C{r}=""),"",LEN(C{r}))'
        lim = f'INDEX({FL_LIM},{fm})'
        f['Length check'] = (f'=IF(OR({e},C{r}=""),"",IFERROR(IF({lim}="","",IF(LEN(C{r})>{lim},"Over by "&(LEN(C{r})-{lim}),"Within "&{lim})),""))')
        signage = f'INDEX({pr("Signage name (normalised)")},MATCH(A{r},{pr("A")},0))'
        digits = strip(f'C{r}', (' ', '-', '(', ')', '+', '.'))
        name_rule = (f'IF({any_in(NW_RNG, f"C{r}")}>0,"Name has \'"&{first_in(NW_RNG, f"C{r}")}&"\': use your real world name",'
                     f'IF(IFERROR({norm_name(f"C{r}")}<>{signage},FALSE),"Name differs from your signage","OK"))')
        desc_rule = (f'IF(LEN(C{r})>{DLIM},"Over the description character limit",IF(OR(ISNUMBER(SEARCH("http",C{r})),ISNUMBER(SEARCH("www.",C{r}))),'
                     f'"Remove links from the description",IF({any_in(PW_RNG, f"C{r}")}>0,"Remove offers or prices: \'"&{first_in(PW_RNG, f"C{r}")}&"\'","OK")))')
        web_rule = (f'IF(OR(ISNUMBER(SEARCH("facebook.com",C{r})),ISNUMBER(SEARCH("instagram.com",C{r})),ISNUMBER(SEARCH("linktr.ee",C{r}))),'
                    f'"Link your own site, not a social page",IF(ISNUMBER(SEARCH("utm_",C{r})),"OK","Tip: add UTM tags"))')
        cats = f'(LEN(C{r})-LEN(SUBSTITUTE(C{r},",",""))+1)'
        f['Rule check'] = (f'=IF(OR({e},C{r}=""),"",IF(B{r}="Business name",{name_rule},IF(B{r}="Description",{desc_rule},IF(B{r}="Website link",{web_rule},'
                           f'IF(B{r}="Phone",IF(LEN({digits})<10,"Check the number: fewer than 10 digits","OK"),'
                           f'IF(B{r}="Additional categories",IF({cats}>9,"More than 9 additional categories","OK"),"OK"))))))')
        rc = g('Rule check')
        flag = f'AND({rc}<>"",{rc}<>"OK",LEFT({rc},3)<>"Tip")'
        f['Points possible'] = f'=IF({e},"",IF(D{r}="Not available",0,{g("Weight")}))'
        f['Points earned'] = (f'=IF({e},"",{g("Points possible")}*IF(D{r}="Complete",1,IF(D{r}="Needs update",0.5,0))*IF({flag},0.5,1))')
        f['Points lost'] = f'=IF({e},"",{g("Points possible")}-{g("Points earned")})'
        w = g('Weight')
        f['Priority'] = (f'=IF({e},"",IF(D{r}="Not available","N/A",IF({flag},"P1: fix now",IF(D{r}="Missing",IF({w}>=6,"P1: this week","P2: this month"),'
                         f'IF(D{r}="Needs update",IF({w}>=6,"P2: this month","P3: when you can"),IF(D{r}="Complete",IF(LEFT({rc},3)="Tip","P3: when you can","Done"),"Check it"))))))')
        fix = f'IFERROR(INDEX({FL_FIX},{fm}),"")'
        f['Action'] = (f'=IF({e},"",IF(D{r}="Not available","Nothing to do",IF({flag},{rc}&". "&{fix},IF(D{r}="Complete",IF(LEFT({rc},3)="Tip",'
                       f'"Add UTM tags to the link so profile visits show in analytics","Keep it"),{fix}))))')
        f['Recheck'] = (f'=IF(OR({e},E{r}=""),"",IF({DATE}-E{r}>{RECHK},"Recheck now: "&({DATE}-E{r})&" days old","Due "&TEXT(E{r}+{RECHK},"dd mmm yyyy")))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(A{r},{pr("A")},0)),"Location not on the Profiles tab",IF(ISERROR({fm}),"Field not on the Settings list",'
                           f'IF(D{r}="","Choose a status",IF(COUNTIFS({fa("A")},A{r},{fa("B")},B{r})>1,"Same field twice for this location",'
                           f'IF(AND(OR(D{r}="Complete",D{r}="Needs update"),TRIM(C{r})=""),"Copy what the profile shows",'
                           f'IF(AND(E{r}<>"",E{r}>{DATE}),"Date is after Today on Settings","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: FA_HEAD.index(h) + 1
    K.style_body(ws, FA_FIRST, FA_LAST, len(FA_HEAD), formula_cols=FA_F,
                 number_formats={5: 'dd mmm yyyy', idx('Weight'): '0', idx('Characters'): '0', idx('Points possible'): '0', idx('Points earned'): '0.0', idx('Points lost'): '0.0'},
                 wrap_cols=(2, 3, 6, idx('Rule check'), idx('Action'), idx('Recheck'), idx('Data check')))
    for r in range(FA_FIRST, FA_FIRST + len(FA_ROWS)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'A{FA_FIRST}:A{FA_LAST}', pr('A'), 'Locations from the Profiles tab.')
    K.dropdown(ws, f'B{FA_FIRST}:B{FA_LAST}', FL_N, 'Fields from Settings.')
    K.dropdown(ws, f'D{FA_FIRST}:D{FA_LAST}', f'{S}!$N$5:$N$8', 'Not available = Google does not offer this field for your category or country.')
    stc = 'D'
    for v, fill in (('Complete', 'D9F2C4'), ('Needs update', 'FFF4CC'), ('Missing', 'F8D7D3'), ('Not available', 'EEEEEE')):
        ws.conditional_formatting.add(f'{stc}{FA_FIRST}:{stc}{FA_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    rc = FC['Rule check']
    ws.conditional_formatting.add(f'{rc}{FA_FIRST}:{rc}{FA_LAST}', FormulaRule(formula=[f'AND({rc}{FA_FIRST}<>"",{rc}{FA_FIRST}<>"OK",LEFT({rc}{FA_FIRST},3)<>"Tip")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'{rc}{FA_FIRST}:{rc}{FA_LAST}', FormulaRule(formula=[f'LEFT({rc}{FA_FIRST},3)="Tip"'], fill=PatternFill('solid', fgColor='FFF4CC')))
    lc = FC['Length check']
    ws.conditional_formatting.add(f'{lc}{FA_FIRST}:{lc}{FA_LAST}', FormulaRule(formula=[f'LEFT({lc}{FA_FIRST},4)="Over"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    pc = FC['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('Do', 'B7E4A0', '1F1F1F')):
        ws.conditional_formatting.add(f'{pc}{FA_FIRST}:{pc}{FA_LAST}', FormulaRule(formula=[f'LEFT({pc}{FA_FIRST},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    rk = FC['Recheck']
    ws.conditional_formatting.add(f'{rk}{FA_FIRST}:{rk}{FA_LAST}', FormulaRule(formula=[f'LEFT({rk}{FA_FIRST},7)="Recheck"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = FC['Data check']
    ws.conditional_formatting.add(f'{dc}{FA_FIRST}:{dc}{FA_LAST}', FormulaRule(formula=[f'AND({dc}{FA_FIRST}<>"",{dc}{FA_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{FC["Data check"]}{FA_LAST}'
    return ws


def posts_sheet(wb):
    ws = wb.create_sheet('Posts and Photos')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Posts and photos', f'One row per update, offer, event, photo or video you add. Rows 5 to {4 + len(POSTS)} are DEMO rows (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Log each post and media upload on the day you add it. The sheet counts the last 30 days for the Freshness factor, checks links for UTM tags '
                'and shows when offers and events have ended or a post without an end date has been archived (Google archives posts older than 6 months).')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, PO_HEAD, formula_cols=PO_F, widths=[14, 10, 11, 30, 13, 44, 12, 20, 8, 9, 14, 26, 30])
    c = QC
    for r in range(PO_FIRST, PO_LAST + 1):
        i = r - PO_FIRST
        if i < len(POSTS):
            row = list(POSTS[i])
            row[2], row[6] = d(row[2]), d(row[6])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Kind'] = f'=IF(OR({e},B{r}=""),"",IF(OR(B{r}="Photo",B{r}="Video"),"Media","Post"))'
        f['Last 30 days?'] = f'=IF(OR({e},C{r}=""),"",IF(AND({DATE}-C{r}<=30,C{r}<={DATE}),"Yes","No"))'
        f['Link tracked?'] = f'=IF(OR({e},F{r}=""),"",IF(ISNUMBER(SEARCH("utm_",F{r})),"Yes","Add UTM tags"))'
        f['Status'] = (f'=IF(OR({e},C{r}=""),"",IF({g("Kind")}="Media","Added",IF(G{r}<>"",IF(G{r}<{DATE},"Ended "&TEXT(G{r},"dd mmm yyyy"),"Live until "&TEXT(G{r},"dd mmm yyyy")),'
                       f'IF({DATE}-C{r}>{ARCH},"Archived: older than 6 months","Live, archives "&TEXT(C{r}+{ARCH},"dd mmm yyyy")))))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(A{r},{pr("A")},0)),"Location not on the Profiles tab",IF(B{r}="","Choose a type",IF(C{r}="","Add the date",'
                           f'IF(C{r}>{DATE},"Date is after Today on Settings",IF(AND(OR(B{r}="Offer",B{r}="Event"),G{r}=""),"Offers and events need an end date",'
                           f'IF(AND(G{r}<>"",G{r}<C{r}),"End date is before the start","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PO_HEAD.index(h) + 1
    K.style_body(ws, PO_FIRST, PO_LAST, len(PO_HEAD), formula_cols=PO_F, number_formats={3: 'dd mmm yyyy', 7: 'dd mmm yyyy'},
                 wrap_cols=(4, 6, 8, idx('Status'), idx('Data check')))
    K.dropdown(ws, f'A{PO_FIRST}:A{PO_LAST}', pr('A'))
    K.dropdown(ws, f'B{PO_FIRST}:B{PO_LAST}', f'{S}!$P$5:$P$9')
    sc = QC['Status']
    for start, fill, fc_ in (('Live', 'D9F2C4', '1F1F1F'), ('Ende', 'EEEEEE', '555555'), ('Arch', 'FCE5CD', '9B2C1F')):
        ws.conditional_formatting.add(f'{sc}{PO_FIRST}:{sc}{PO_LAST}', FormulaRule(formula=[f'LEFT({sc}{PO_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, color=fc_)))
    lt = QC['Link tracked?']
    ws.conditional_formatting.add(f'{lt}{PO_FIRST}:{lt}{PO_LAST}', CellIsRule(operator='equal', formula=['"Add UTM tags"'], fill=PatternFill('solid', fgColor='FFF4CC')))
    dc = QC['Data check']
    ws.conditional_formatting.add(f'{dc}{PO_FIRST}:{dc}{PO_LAST}', FormulaRule(formula=[f'AND({dc}{PO_FIRST}<>"",{dc}{PO_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{QC["Data check"]}{PO_LAST}'
    return ws


def performance_sheet(wb):
    ws = wb.create_sheet(PFS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Performance', f'One row per location per month, copied from the Performance report. Rows 5 to {4 + len(PF_ROWS)} are DEMO rows (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('In your Business Profile, open Performance, choose one month and copy the numbers. Use the first day of the month in column B. '
                'Interactions here = calls + messages + bookings + directions + website clicks. Performance data is only available for verified profiles.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, PF_HEAD, formula_cols=PF_F, widths=[14, 11, 10, 10, 8, 9, 9, 10, 10, 20, 11, 11, 12, 12, 10, 26])
    c = MC
    for r in range(PF_FIRST, PF_LAST + 1):
        i = r - PF_FIRST
        if i < len(PF_ROWS):
            for col, v in enumerate(PF_ROWS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'OR(A{r}="",B{r}="")'
        g = lambda h: f'{c[h]}{r}'
        prev = (f'{pf("A")},A{r},{pf("B")},">="&DATE(YEAR(B{r}),MONTH(B{r})-3,1),{pf("B")},"<"&B{r}')
        f = {}
        f['Interactions'] = f'=IF({e},"",N(E{r})+N(F{r})+N(G{r})+N(H{r})+N(I{r}))'
        f['Interaction rate'] = f'=IF(OR({e},N(C{r})=0),"",{g("Interactions")}/C{r})'
        f['Previous 3 month average'] = f'=IF({e},"",IF(COUNTIFS({prev})=0,"",SUMIFS({pf("Interactions")},{prev})/COUNTIFS({prev})))'
        pa = g('Previous 3 month average')
        f['Change vs 3 month average'] = f'=IF(OR({e},{pa}="",N({pa})=0),"",{g("Interactions")}/{pa}-1)'
        chg = g('Change vs 3 month average')
        f['Trend'] = f'=IF(OR({e},{chg}=""),"",IF({chg}>{TRND},"Up",IF({chg}<-{TRND},"Down: check the profile","Flat")))'
        f['Data check'] = (f'=IF(A{r}="","",IF(ISERROR(MATCH(A{r},{pr("A")},0)),"Location not on the Profiles tab",IF(B{r}="","Add the month",'
                           f'IF(DAY(B{r})<>1,"Use the first day of the month",IF(COUNTIFS({pf("A")},A{r},{pf("B")},B{r})>1,"Same month twice",'
                           f'IF(B{r}>{DATE},"Month is after Today on Settings","OK"))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: PF_HEAD.index(h) + 1
    nf = {2: 'mmm yyyy'}
    for k in range(3, 10):
        nf[k] = '#,##0'
    nf[idx('Interactions')] = '#,##0'
    nf[idx('Interaction rate')] = '0.0%'
    nf[idx('Previous 3 month average')] = '#,##0'
    nf[idx('Change vs 3 month average')] = '0%'
    K.style_body(ws, PF_FIRST, PF_LAST, len(PF_HEAD), formula_cols=PF_F, number_formats=nf, wrap_cols=(10, idx('Trend'), idx('Data check')))
    K.dropdown(ws, f'A{PF_FIRST}:A{PF_LAST}', pr('A'))
    for col in 'CDEFGHI':
        K.whole_number(ws, f'{col}{PF_FIRST}:{col}{PF_LAST}', 0, 100000000, 'Type a whole number from the Performance report.')
    tc = MC['Trend']
    ws.conditional_formatting.add(f'{tc}{PF_FIRST}:{tc}{PF_LAST}', CellIsRule(operator='equal', formula=['"Up"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.conditional_formatting.add(f'{tc}{PF_FIRST}:{tc}{PF_LAST}', FormulaRule(formula=[f'LEFT({tc}{PF_FIRST},4)="Down"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = MC['Data check']
    ws.conditional_formatting.add(f'{dc}{PF_FIRST}:{dc}{PF_LAST}', FormulaRule(formula=[f'AND({dc}{PF_FIRST}<>"",{dc}{PF_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{MC["Data check"]}{PF_LAST}'
    return ws


def terms_sheet(wb):
    ws = wb.create_sheet('Search Terms')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Search terms', f'One row per search term per location per month. Rows 5 to {4 + len(TERMS)} are DEMO rows (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Copy the search terms from the Performance report (Google updates them at the start of each month). Brand terms and the services you '
                'offer are on Settings. A discovery term that matches none of your services is a gap: add the service, attribute or category only if it is true.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, ST_HEAD, formula_cols=ST_F, widths=[14, 11, 32, 10, 20, 11, 16, 10, 48, 26])
    c = TC
    for r in range(ST_FIRST, ST_LAST + 1):
        i = r - ST_FIRST
        if i < len(TERMS):
            for col, v in enumerate(TERMS[i], 1):
                ws.cell(row=r, column=col, value=v)
        e = f'OR(A{r}="",C{r}="")'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Type'] = f'=IF({e},"",IF({any_in(BT_RNG, f"C{r}")}>0,"Branded","Discovery"))'
        f['Matches a service term'] = f'=IF({e},"",IF({any_in(SV_RNG, f"C{r}")}>0,{first_in(SV_RNG, f"C{r}")},"None"))'
        f['Share of the month'] = f'=IF(OR({e},N(D{r})=0),"",D{r}/SUMIFS({stt("D")},{stt("A")},A{r},{stt("B")},B{r}))'
        f['What to do'] = (f'=IF({e},"",IF({g("Type")}="Branded","Branded: keep name, hours and links exact",IF({g("Matches a service term")}="None",'
                           f'"Gap: if you offer this, add it as a service, attribute or post topic","Covered: use \'"&{g("Matches a service term")}&"\' in posts and photo captions")))')
        f['Data check'] = (f'=IF(A{r}="","",IF(ISERROR(MATCH(A{r},{pr("A")},0)),"Location not on the Profiles tab",IF(B{r}="","Add the month",'
                           f'IF(COUNTIFS({stt("A")},A{r},{stt("B")},B{r},{stt("C")},C{r})>1,"Same term twice this month","OK"))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: ST_HEAD.index(h) + 1
    K.style_body(ws, ST_FIRST, ST_LAST, len(ST_HEAD), formula_cols=ST_F, number_formats={2: 'mmm yyyy', 4: '#,##0', idx('Share of the month'): '0%'},
                 wrap_cols=(3, 5, idx('What to do'), idx('Data check')))
    K.dropdown(ws, f'A{ST_FIRST}:A{ST_LAST}', pr('A'))
    tc = TC['Type']
    ws.conditional_formatting.add(f'{tc}{ST_FIRST}:{tc}{ST_LAST}', CellIsRule(operator='equal', formula=['"Branded"'], fill=PatternFill('solid', fgColor='EEEEEE')))
    ws.conditional_formatting.add(f'{tc}{ST_FIRST}:{tc}{ST_LAST}', CellIsRule(operator='equal', formula=['"Discovery"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    wc = TC['What to do']
    ws.conditional_formatting.add(f'{wc}{ST_FIRST}:{wc}{ST_LAST}', FormulaRule(formula=[f'LEFT({wc}{ST_FIRST},3)="Gap"'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'D5'
    ws.auto_filter.ref = f'A4:{TC["Data check"]}{ST_LAST}'
    return ws


def actions_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'One row per fix. The profile score, biggest gain and next step fill in. The box on the right suggests where to start for each location.')
    head = ['Location', 'Section', 'Task', 'Owner', 'Due date', 'Status', 'Done on', 'Notes', 'Profile score', 'Biggest gain', 'Next step']
    fc = (9, 10, 11)
    K.header_row(ws, 4, head, formula_cols=fc, widths=[14, 11, 46, 14, 11, 11, 11, 18, 9, 20, 30])
    for r in range(AP_FIRST, AP_LAST + 1):
        i = r - AP_FIRST
        if i < len(ACTIONS):
            row = list(ACTIONS[i])
            row[4], row[6] = d(row[4]), d(row[6])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        lm = f'MATCH(A{r},{pr("A")},0)'
        ws[f'I{r}'] = f'=IF({e},"",IFERROR(INDEX({pr("Profile Score (0 to 100)")},{lm}),"Location not on Profiles"))'
        ws[f'J{r}'] = f'=IF({e},"",IFERROR(INDEX({pr("Biggest gain")},{lm}),""))'
        ws[f'K{r}'] = (f'=IF({e},"",IF(F{r}="Done",IF(G{r}="","Add the done date","Done on "&TEXT(G{r},"dd mmm yyyy")),IF(E{r}="","Set a due date",'
                       f'IF({DATE}>E{r},"Overdue by "&({DATE}-E{r})&IF({DATE}-E{r}=1," day"," days"),IF(F{r}="","Choose a status",F{r}&": due "&TEXT(E{r},"dd mmm yyyy"))))))')
    K.style_body(ws, AP_FIRST, AP_LAST, len(head), formula_cols=fc, number_formats={5: 'dd mmm yyyy', 7: 'dd mmm yyyy', 9: '0'}, wrap_cols=(3, 8, 10, 11))
    for r in range(AP_FIRST, AP_FIRST + len(ACTIONS)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'A{AP_FIRST}:A{AP_LAST}', pr('A'))
    K.dropdown(ws, f'B{AP_FIRST}:B{AP_LAST}', f'{S}!$N$16:$N$21')
    K.dropdown(ws, f'D{AP_FIRST}:D{AP_LAST}', f'{S}!$R$5:$R$12')
    K.dropdown(ws, f'F{AP_FIRST}:F{AP_LAST}', f'{S}!$Q$5:$Q$7')
    t = f'K{AP_FIRST}:K{AP_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(K{AP_FIRST},4)="Done"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(K{AP_FIRST},7)="Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws['M4'] = 'WHERE TO START, BY LOCATION'
    ws['M4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Location', 'Score', 'Stage', 'Biggest gain', 'Points', 'Suggested first task', 'P1 fixes', 'Open actions']):
        cc = ws.cell(row=5, column=13 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(10):
        r = 6 + i
        lr = PR_FIRST + i
        ws.cell(row=r, column=13, value=f'=IF({PRS}!A{lr}="","",{PRS}!A{lr})')
        for j, h in enumerate(['Profile Score (0 to 100)', 'Stage', 'Biggest gain', 'Points to gain there', 'Suggested first task', 'P1 fixes open']):
            ws.cell(row=r, column=14 + j, value=f'=IF(M{r}="","",{PRS}!{OC[h]}{lr})')
        ws.cell(row=r, column=20, value=f'=IF(M{r}="","",COUNTIFS($A${AP_FIRST}:$A${AP_LAST},M{r},$F${AP_FIRST}:$F${AP_LAST},"<>Done"))')
        for cc in range(13, 21):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, cc == 13)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        ws.cell(row=r, column=14).number_format = '0'
        ws.cell(row=r, column=17).number_format = '0.0'
        ws.row_dimensions[r].height = 44 if i < len(LOCS) else 15
    for col, w in zip('LMNOPQRST', [3, 14, 7, 18, 18, 7, 42, 8, 9]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:K{AP_LAST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


SEC_T = 19   # field status by section table on the Dashboard
TR_T = 30    # interactions by month table


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJKLM', [44, 12, 3, 16, 9, 11, 11, 11, 11, 11, 11, 20, 3]):
        ws.column_dimensions[col].width = w
    scr = pr('Profile Score (0 to 100)')
    lastm = f'DATE(YEAR({DATE}),MONTH({DATE})-1,1)'
    kpis = [
        ('Profiles', f'=COUNTIF({pr("A")},"?*")', '0'),
        ('Average Profile Score', f'=IFERROR(AVERAGE({scr}),"")', '0'),
        ('Strongest profile', f'=IFERROR(INDEX({pr("A")},MATCH(MAX({scr}),{scr},0)),"")', '@'),
        ('Weakest profile', f'=IFERROR(INDEX({pr("A")},MATCH(MIN({scr}),{scr},0)),"")', '@'),
        ('Field completeness, all profiles', f'=IFERROR(SUM({fa("Points earned")})/SUM({fa("Points possible")}),"")', '0%'),
        ('Fields missing', f'=COUNTIF({fa("D")},"Missing")', '0'),
        ('Rule problems (guideline risk)', f'=SUM({pr("Rule problems")})', '0'),
        ('P1 field fixes', f'=COUNTIF({fa("Priority")},"P1*")', '0'),
        ('Fields to recheck now', f'=COUNTIF({fa("Recheck")},"Recheck now*")', '0'),
        ('Posts, last 30 days (all profiles)', f'=COUNTIFS({po("Kind")},"Post",{po("Last 30 days?")},"Yes")', '0'),
        ('Photos and videos, last 30 days', f'=COUNTIFS({po("Kind")},"Media",{po("Last 30 days?")},"Yes")', '0'),
        ('Post links without UTM tags', f'=COUNTIF({po("Link tracked?")},"Add UTM tags")', '0'),
        ('New reviews, last 30 days', f'=SUM({pr("H")})', '0'),
        ('Reply rate, last 30 days', f'=IFERROR(SUM({pr("I")})/SUM({pr("H")}),"")', '0%'),
        ('Interactions, last month', f'=SUMIFS({pf("Interactions")},{pf("B")},{lastm})', '#,##0'),
        ('Profile views, last month', f'=SUMIFS({pf("C")},{pf("B")},{lastm})', '#,##0'),
        ('Discovery share of searches, last month', f'=IFERROR(SUMIFS({stt("D")},{stt("B")},{lastm},{stt("Type")},"Discovery")/SUMIFS({stt("D")},{stt("B")},{lastm}),"")', '0%'),
        ('Search term gaps, last month', f'=COUNTIFS({stt("B")},{lastm},{stt("What to do")},"Gap*")', '0'),
        ('Open actions', f'=COUNTIF({APS}!$A${AP_FIRST}:$A${AP_LAST},"?*")-COUNTIF({APS}!$F${AP_FIRST}:$F${AP_LAST},"Done")', '0'),
        ('Overdue actions', f'=COUNTIF({APS}!$K${AP_FIRST}:$K${AP_LAST},"Overdue*")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'PROFILES: SCORE AND FACTORS'
    ws['D4'].font = K.f(10, True, K.DEEP)
    heads = ['Location', 'Score', 'Fields', 'Freshness', 'Reviews', 'Guidelines', 'Trend', 'Rule problems', 'Biggest gain']
    head_cells(ws, 5, 4, heads)
    ws.row_dimensions[5].height = 30
    cols = ['A', 'Profile Score (0 to 100)', 'Field completeness', 'Freshness', 'Reviews and replies', 'Guideline safety', 'Interaction trend', 'Rule problems', 'Biggest gain']
    for i in range(10):
        r = 6 + i
        lr = PR_FIRST + i
        ws.cell(row=r, column=4, value=f'=IF({PRS}!A{lr}="","",{PRS}!A{lr})')
        for j, h in enumerate(cols[1:], 1):
            cell = ws.cell(row=r, column=4 + j, value=f'=IF(D{r}="","",{PRS}!{OC[h]}{lr})')
            cell.number_format = '0' if h in ('Profile Score (0 to 100)', 'Rule problems') else ('@' if h == 'Biggest gain' else '0%')
        for cc in range(4, 13):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=SEC_T - 1, column=4, value='FIELDS BY SECTION (all profiles)').font = K.f(10, True, K.DEEP)
    head_cells(ws, SEC_T, 4, ['Section', 'Complete', 'Needs update', 'Missing', 'Points lost'])
    for i, s in enumerate(SECTIONS):
        r = SEC_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!N{16 + i}')
        for j, st in enumerate(['Complete', 'Needs update', 'Missing']):
            ws.cell(row=r, column=5 + j, value=f'=COUNTIFS({fa("Section")},D{r},{fa("D")},"{st}")')
        ws.cell(row=r, column=8, value=f'=SUMIF({fa("Section")},D{r},{fa("Points lost")})').number_format = '0.0'
        for cc in range(4, 9):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=TR_T - 1, column=4, value='INTERACTIONS BY MONTH (all profiles, last 6 months)').font = K.f(10, True, K.DEEP)
    head_cells(ws, TR_T, 4, ['Month', 'Views', 'Interactions', 'Calls', 'Directions', 'Website clicks', 'Bookings', 'Messages'])
    for i in range(6):
        r = TR_T + 1 + i
        m = ws.cell(row=r, column=4, value=f'=DATE(YEAR({DATE}),MONTH({DATE})-{6 - i},1)')
        m.number_format = 'mmm yyyy'
        for j, col in enumerate(['C', 'Interactions', 'E', 'H', 'I', 'G', 'F']):
            ws.cell(row=r, column=5 + j, value=f'=SUMIFS({pf(col)},{pf("B")},D{r})').number_format = '#,##0'
        for cc in range(4, 12):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.conditional_formatting.add('E6:E15', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    ws.conditional_formatting.add('F6:J15', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='B7E4A0'))
    n = len(LOCS)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Profile Score by location'
    ch.add_data(Reference(ws, min_col=5, min_row=6, max_row=5 + n), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=6, max_row=5 + n))
    ch.legend = None
    ch.height, ch.width = 7, 16
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.y_axis.scaling.min, ch.y_axis.scaling.max = 0, 100
    ch.x_axis.scaling.orientation = 'maxMin'
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'N4')
    ch2 = LineChart()
    ch2.title = 'Interactions by month (all profiles)'
    ch2.add_data(Reference(ws, min_col=6, min_row=TR_T, max_row=TR_T + 6), titles_from_data=True)
    ch2.set_categories(Reference(ws, min_col=4, min_row=TR_T + 1, max_row=TR_T + 6))
    ch2.legend = None
    ch2.height, ch2.width = 8, 16
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.number_format = 'mmm yy'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.line.solidFill = K.DEEP
    ch2.series[0].graphicalProperties.line.width = 28000
    ws.add_chart(ch2, 'N20')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    profiles_sheet(wb)
    field_audit_sheet(wb)
    posts_sheet(wb)
    performance_sheet(wb)
    terms_sheet(wb)
    actions_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Pinecone Cafe, its cafes, addresses, phone numbers, every .example URL, rating, review count, post, metric and search term in the '
                      'demo are fictional and illustrative.', ''),
        ('Profile rules', 'Google\'s guidelines ask for your real world name with no added keywords, a precise address (no P.O. boxes or virtual offices), '
                          'a phone number under your direct control, a website for the individual location and as few, as specific categories as possible.',
         'https://support.google.com/business/answer/3038177?hl=en'),
        ('Field limits', 'Google\'s edit page says not to exceed 750 characters in the description, not to include URLs or HTML, and that you can select up '
                         'to 9 more categories after the primary one.', 'https://support.google.com/business/answer/7032839?hl=en'),
        ('Posts', 'Google\'s posts help page says posts older than 6 months are archived unless a date range is set, and that offers and events need dates.',
         'https://support.google.com/business/answer/7342169?hl=en'),
        ('Assumptions', 'The score weights, the field weights, the 4 posts, 6 photos and 10 reviews per 30 days full marks, the 3.5 and 4.8 rating marks, '
                        'the 90 day recheck, the 10% trend band, the stage thresholds and the word lists are assumptions of this kit. Google has not '
                        'published local ranking weights. Tune them on Settings.', ''),
        ('Rule checks', 'The sheet checks names against a word list, descriptions for links and promotional words, websites for social pages and UTM tags, '
                        'phones for at least 10 digits and the number of additional categories. A spreadsheet cannot see everything: read each field yourself.', ''),
    ])
    K.start_here(
        wb, 'Google Business Profile Kit',
        [
            'This workbook audits and runs one or many Google Business Profiles: every profile field against Google\'s rules, your posts and photos, '
            'reviews and replies, monthly performance and the search terms people used. Each profile gets a Profile Score from 0 to 100, a stage and the factor with the most points to gain.',
            f'A worked demo for a fictional chain of cafes ({len(LOCS)} profiles, {len(FA_ROWS)} audited fields, {len(POSTS)} posts and uploads, '
            f'{len(PF_ROWS)} months of metrics, {len(TERMS)} search terms, {len(ACTIONS)} actions) shows every check and score working. Replace it with your own business.',
        ],
        [
            ('Profiles', 'One row per profile, 25 rows ready. Signage name, rating and recent reviews, then 5 factor scores, the Profile Score, stage, biggest gain and a suggested first task.'),
            ('Field Audit', 'One row per field per location, 500 rows ready. Weight, characters, rule check, points, priority, action and recheck date.'),
            ('Posts and Photos', 'One row per post or upload, 300 rows ready. Last 30 days, UTM check and live, ended or archived status.'),
            ('Performance', 'One row per location per month, 300 rows ready. Interactions, interaction rate and the trend against the 3 month average.'),
            ('Search Terms', 'One row per search term, 300 rows ready. Branded or discovery, matched service and gaps to fill.'),
            ('Action Plan', 'Dated fixes with owners and next steps, plus where to start for each location.'),
            ('Dashboard', '20 key numbers, a profile table, fields by section, interactions by month and two charts.'),
            ('Settings', 'Your rules, score weights, the 20 profile fields with weights and fixes, word lists and dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to write descriptions, posts, service lists and review replies, including a 5 prompt chained workflow.'),
            ('Checklist', 'The monthly Business Profile routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Profiles, Field Audit, Posts and Photos, Performance, Search Terms and Action Plan.',
            'On Settings, set Today, your brand name, brand terms and the services you offer. Check the field weights and word lists.',
            'On Profiles, add each location with the name on its signage, rating, review count and the last 30 days of reviews.',
            'On Field Audit, open each profile and record all 20 fields. Fix every P1 row first: they break a rule or leave out an important field.',
            'Log every post, photo and video on Posts and Photos as you add it. Copy last month\'s Performance numbers and search terms.',
            'Read the scores, biggest gains and search term gaps, then plan dated fixes on the Action Plan.',
            'Repeat monthly: new posts and photos weekly, metrics and search terms at the start of each month, a full field audit every quarter.',
        ],
        url,
    )
    order = ['Start Here', 'Profiles', 'Field Audit', 'Posts and Photos', 'Performance', 'Search Terms', 'Action Plan', 'Dashboard', 'Settings',
             'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:8] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Field Audit', 'header_row': 4, 'rows': 11,
           'cols': [1, 2, 3, 4, len(FA_IN) + 2, len(FA_IN) + 5, len(FA_IN) + 7, len(FA_IN) + 9],
           'formula_idx': [4, 5, 6, 7]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    """Print the computed demo numbers (used while writing the guide)."""
    for row in table(wb, PRS, PR_HEAD, PR_FIRST, len(LOCS), OC):
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items() if k in PR_IN[:1] + PR_FH})
    for i, row in enumerate(table(wb, 'Field Audit', FA_HEAD, FA_FIRST, len(FA_ROWS), FC)):
        if row['Priority'] not in ('Done', 'N/A'):
            print(i, row['A' if False else 'Location'], row['Field'], row['Status'], row['Rule check'], row['Points earned'], row['Priority'], '|', row['Recheck'])


EXPECT = {
    (K1, 'Profile Score (0 to 100)'): 93, (K1, 'Stage'): 'Strong: keep it fresh', (K1, 'Points earned'): 94.5, (K1, 'Points possible'): 97,
    (K1, 'Freshness'): 1, (K1, 'Reviews and replies'): 0.5 * 1.1 / 1.3 + 0.5, (K1, 'Interactions, last month'): 808,
    (K1, 'Change vs 3 month average'): 808 / ((693 + 719 + 753) / 3) - 1, (K1, 'Biggest gain'): 'Interaction trend', (K1, 'Points to gain there'): 3.8,
    (K2, 'Profile Score (0 to 100)'): 52, (K2, 'Stage'): 'Solid: fix the gaps', (K2, 'Points earned'): 68.5, (K2, 'Rule problems'): 2,
    (K2, 'Fields missing'): 4, (K2, 'Fields to update'): 3, (K2, 'Guideline safety'): 0, (K2, 'Posts, last 30 days'): 1, (K2, 'Photos and videos, last 30 days'): 2,
    (K2, 'Freshness'): 0.5 * 0.25 + 0.5 * 2 / 6, (K2, 'Reviews and replies'): 0.5 * 0.9 / 1.3 + 0.25 * 0.6 + 0.25 * 0.5,
    (K2, 'Change vs 3 month average'): 440 / 510 - 1, (K2, 'Biggest gain'): 'Field completeness', (K2, 'Points to gain there'): 13.2, (K2, 'P1 fixes open'): 2,
    (K3, 'Profile Score (0 to 100)'): 41, (K3, 'Stage'): 'Weak: focus here', (K3, 'Points earned'): 46, (K3, 'Fields missing'): 10, (K3, 'Rule problems'): 2,
    (K3, 'Days since last post'): 105, (K3, 'Change vs 3 month average'): 141 / ((72 + 102 + 124) / 3) - 1, (K3, 'Biggest gain'): 'Field completeness',
    (K3, 'Points to gain there'): 23.7, (K3, 'P1 fixes open'): 4,
}
EXPECT_FA = {
    0: ('Rule check', "Name has 'best': use your real world name"), 5: ('Rule check', 'Tip: add UTM tags'),
    10: ('Rule check', "Remove offers or prices: '% off'"), 19: ('Recheck', 'Recheck now: 110 days old'), 44: ('Rule check', 'Check the number: fewer than 10 digits'),
    45: ('Rule check', 'Link your own site, not a social page'), 50: ('Priority', 'P1: this week'), 34: ('Status', 'Not available'),
}


def check(wb):
    """Assert the worked examples used in the guide."""
    pv = {r['Location']: r for r in table(wb, PRS, PR_HEAD, PR_FIRST, len(LOCS), OC)}
    fv = table(wb, 'Field Audit', FA_HEAD, FA_FIRST, len(FA_ROWS), FC)
    qv = table(wb, 'Posts and Photos', PO_HEAD, PO_FIRST, len(POSTS), QC)
    mv = table(wb, PFS, PF_HEAD, PF_FIRST, len(PF_ROWS), MC)
    tv = table(wb, 'Search Terms', ST_HEAD, ST_FIRST, len(TERMS), TC)
    for name, rows in (('profiles', pv.values()), ('fields', fv), ('posts', qv), ('perf', mv), ('terms', tv)):
        for row in rows:
            assert row['Data check'] == 'OK', (name, row)
    for (loc, key), want in EXPECT.items():
        got = pv[loc][key]
        if isinstance(want, float):
            assert round(got, 3) == round(want, 3), (loc, key, got, want)
        else:
            assert got == want, (loc, key, got, want)
    for i, (k, want) in EXPECT_FA.items():
        assert fv[i][k] == want, (i, k, fv[i][k], want)
    assert fv[0]['Priority'] == 'P1: fix now' and fv[0]['Points earned'] == 5 and fv[34]['Points possible'] == 0 and fv[30]['Length check'] == 'Within 750', (fv[0], fv[30]['Length check'])
    assert qv[11]['Status'] == 'Archived: older than 6 months' and qv[12]['Status'] == 'Ended 31 Oct 2026' and qv[14]['Link tracked?'] == 'Add UTM tags', qv[11:15]
    assert [mv[i]['Trend'] for i in (5, 11, 15)] == ['Up', 'Down: check the profile', 'Up'], [m['Trend'] for m in mv]
    tw = {(t['Location'], t['Search term']): t for t in tv}
    assert tw[(K1, 'pet friendly places indiranagar')]['What to do'].startswith('Gap') and tw[(K2, 'dessert places koramangala')]['What to do'].startswith('Gap'), tv
    assert tw[(K1, 'pinecone cafe')]['Type'] == 'Branded' and tw[(K2, 'cold brew near me')]['Matches a service term'] == 'cold brew', tv
    dsh = wb['Dashboard']
    kk = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 25)}
    assert kk['Rule problems (guideline risk)'] == 4 and kk['P1 field fixes'] == 6 and kk['Fields missing'] == 14, kk
    assert kk['Posts, last 30 days (all profiles)'] == 5 and kk['Interactions, last month'] == 808 + 440 + 141, kk
    assert kk['Search term gaps, last month'] == 4 and kk['Overdue actions'] == 2, kk
    assert round(kk['Discovery share of searches, last month'], 3) == round(1 - (820 + 80 + 400 + 60) / 3830, 3), kk
    assert wb[S]['E10'].value == 100 and wb[S][f'J{FT_L + 1}'].value == 100
    return pv, fv, qv, mv, tv
