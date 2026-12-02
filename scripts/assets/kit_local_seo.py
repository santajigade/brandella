"""Local SEO Kit workbook (asset 25).

Locations: one row per location with its official name, address, phone and website (NAP), Business Profile basics,
rating, review count and local links. It scores each location 0 to 100 on 6 factors (profile completeness, rating and
review count, fresh reviews and replies, citation consistency, local landing page, local links), gives a stage and the
factor with the most points to gain.
Citations (500 rows): one row per directory listing. The sheet normalises the listed name, address, phone and website
and compares them with the location's NAP, then gives a status, action, priority and recheck date.
Reviews (300 rows): every review with its rating, theme and reply, with reply status and sentiment.
Local Pages: a 12 point audit of each location landing page. Action Plan: dated fixes with next steps and a suggested
first task per location. Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

LO_FIRST, LO_LAST = 5, 29        # Locations (25 rows)
CI_FIRST, CI_LAST = 5, 504       # Citations (500 rows)
RV_FIRST, RV_LAST = 5, 304       # Reviews (300 rows)
LP_FIRST, LP_LAST = 5, 29        # Local Pages (25 rows)
AP_FIRST, AP_LAST = 5, 104       # Action Plan (100 rows)
S = 'Settings'
LOS, CIS, RVS, LPS, APS = 'Locations', 'Citations', 'Reviews', "'Local Pages'", "'Action Plan'"

RULES = [
    ('Your brand name', 'BrightSmile Dental', '@'),
    ('Your website domain (no https, no www)', 'brightsmile.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 2), 'dd mmm yyyy'),
    ('Google review count that earns full marks', 200, '#,##0'),
    ('Rating that earns zero rating marks', 3.5, '0.0'),
    ('Rating that earns full rating marks', 4.8, '0.0'),
    ('New reviews per location in 90 days that earn full marks', 15, '0'),
    ('Reply to every review within this many days', 2, '0'),
    ('Local links and mentions that earn full marks', 10, '0'),
    ('Recheck each listing every this many days', 180, '0'),
    ('Stage Strong when the Local SEO Score is at least', 75, '0'),
    ('Stage Solid when at least', 55, '0'),
    ('Stage Weak when at least (below = At risk)', 35, '0'),
]
(BRAND, SITE, DATE, FULLR, RLOW, RHIGH, FULL90, REPLY, FULLL, RECHK, ST_S, ST_O, ST_W) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
FACTORS = [
    ('Profile completeness', 25, 'Complete the Business Profile: category, hours and special hours, services, attributes, description, photos'),
    ('Rating and review count', 20, 'Ask every customer for a review with your review link or QR code'),
    ('Fresh reviews and replies', 15, 'Reply to every review within the reply window and keep asking every week'),
    ('Citation consistency', 20, 'Fix the P1 and P2 listings on the Citations tab'),
    ('Local landing page', 15, 'Fix the biggest gap on the Local Pages tab'),
    ('Local links and mentions', 5, 'Earn local mentions: associations, events, local news, partner sites'),
]
FW = [f'{S}!$E${5 + i}' for i in range(len(FACTORS))]
F_NAMES, F_TASKS = f'{S}!$D$5:$D$10', f'{S}!$F$5:$F$10'
DF = 15  # first directory row
DIRS = [
    ('Google Business Profile', 1, 'Maps and Search'),
    ('Bing Places', 1, 'Maps and Search'),
    ('Apple Business Connect', 1, 'Apple Maps'),
    ('Your website', 1, 'Your site'),
    ('Justdial', 1, 'Local directory (India)'),
    ('Practo', 1, 'Industry site (health)'),
    ('Facebook Page', 2, 'Social'),
    ('Sulekha', 2, 'Local directory (India)'),
    ('Lybrate', 2, 'Industry site (health)'),
    ('Local association or chamber', 2, 'Local authority'),
    ('Foursquare', 3, 'Data and apps'),
    ('Yelp', 3, 'Review site'),
    ('IndiaMART', 3, 'B2B directory'),
]
DL = DF + len(DIRS) + 6   # room for 6 more directories
D_N, D_T, D_TY = (f'{S}!${c}${DF}:${c}${DL}' for c in 'DEF')
LSTAT = ['Live', 'Not found', 'Duplicate found', 'Not checked']
BTYPE = ['Storefront', 'Service area', 'Hybrid']
PLATFORMS = ['Google', 'Practo', 'Justdial', 'Facebook', 'Other']
THEMES = ['Staff', 'Treatment results', 'Wait time', 'Price', 'Cleanliness', 'Booking', 'Other']
ASTAT = ['To do', 'In progress', 'Done']
AREAS = ['Profile', 'Reviews', 'Citations', 'Landing page', 'Links']
OWNERS = ['Front desk', 'Clinic manager', 'SEO', 'Content']

# Demo: BrightSmile Dental, a fictional chain of 3 dental clinics in Pune (brightsmile.example). All data is illustrative.
U = 'https://brightsmile.example/clinics/'
NAME = 'BrightSmile Dental'
LOCS = [
    # label, name, street, area, city, pin, phone, url, type, verified, primary category, hours ok, services ok, description ok, photos 30d, updates 30d, rating, reviews, local links, notes
    ('Kothrud', NAME, 'Shop 4, Paud Road', 'Kothrud', 'Pune', '411038', '+91 20 4123 4501', U + 'kothrud/', 'Storefront', 'Yes', 'Dental clinic', 'Yes', 'Yes', 'Yes', 6, 2, 4.7, 236, 12, 'Oldest clinic'),
    ('Baner', NAME, '2nd Floor, Baner Road', 'Baner', 'Pune', '411045', '+91 20 4123 4502', U + 'baner/', 'Storefront', 'Yes', 'Dental clinic', 'No', 'Yes', 'Yes', 0, 1, 4.5, 118, 4, 'Moved from 1st to 2nd floor in 2025'),
    ('Viman Nagar', NAME, 'Unit 12, Lane 5', 'Viman Nagar', 'Pune', '411014', '+91 20 4123 4503', U + 'viman-nagar/', 'Storefront', 'Yes', 'Dental clinic', 'Yes', 'No', 'No', 2, 0, 4.2, 41, 1, 'Opened March 2026'),
]
K1, K2, K3 = (l[0] for l in LOCS)
CIT = [
    # location, directory, listing url, status, name, address, phone, website, last checked, notes
    (K1, 'Google Business Profile', 'https://maps.example/brightsmile-kothrud', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '+91 20 4123 4501', U + 'kothrud/', '2026-11-20', ''),
    (K1, 'Bing Places', 'https://bing.example/brightsmile-kothrud', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '020 4123 4501', U + 'kothrud/', '2026-11-20', ''),
    (K1, 'Apple Business Connect', 'https://apple.example/brightsmile-kothrud', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '+91 20 4123 4501', U + 'kothrud/', '2026-11-20', ''),
    (K1, 'Your website', U + 'kothrud/', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '+91 20 4123 4501', U + 'kothrud/', '2026-11-20', ''),
    (K1, 'Justdial', 'https://justdial.example/brightsmile-kothrud', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '+91 20 4123 4599', 'https://brightsmile.example', '2026-11-21', 'Old number from 2023'),
    (K1, 'Practo', 'https://practo.example/brightsmile-kothrud', 'Live', 'Brightsmile Dental', 'Shop 4, Paud Rd, Kothrud, Pune 411038', '020-41234501', U + 'kothrud/', '2026-11-21', 'Rd and Road count as the same'),
    (K1, 'Facebook Page', 'https://facebook.example/brightsmiledental', 'Live', NAME, 'Shop 4, Paud Road, Kothrud, Pune 411038', '+91 20 4123 4501', 'https://www.brightsmile.example/', '2026-11-21', ''),
    (K1, 'Sulekha', None, 'Not found', None, None, None, None, '2026-11-21', ''),
    (K2, 'Google Business Profile', 'https://maps.example/brightsmile-baner', 'Live', NAME, '2nd Floor, Baner Road, Baner, Pune 411045', '+91 20 4123 4502', U + 'baner/', '2026-11-22', ''),
    (K2, 'Bing Places', 'https://bing.example/brightsmile-baner', 'Live', NAME, '1st Floor, Baner Road, Baner, Pune 411045', '+91 20 4123 4502', U + 'baner/', '2026-11-22', 'Still shows the old floor'),
    (K2, 'Apple Business Connect', None, 'Not checked', None, None, None, None, None, ''),
    (K2, 'Your website', U + 'baner/', 'Live', NAME, '2nd Floor, Baner Road, Baner, Pune 411045', '+91 20 4123 4502', U + 'baner/', '2026-11-22', ''),
    (K2, 'Justdial', 'https://justdial.example/brightsmile-baner', 'Live', NAME, '2nd Floor, Baner Road, Baner, Pune 411045', '+91 20 4123 4502', U + 'baner/', '2026-11-22', ''),
    (K2, 'Justdial', 'https://justdial.example/bright-smile-baner-old', 'Duplicate found', 'Bright Smile Dental Clinic', '1st Floor, Baner Road, Pune', '98220 00000', None, '2026-11-22', 'Created by someone else in 2024'),
    (K2, 'Practo', 'https://practo.example/brightsmile-baner', 'Live', 'Bright Smile Dental Clinic', '2nd Floor, Baner Road, Baner, Pune 411045', '98220 00000', U + 'baner/', '2026-11-22', ''),
    (K2, 'Facebook Page', 'https://facebook.example/brightsmiledental', 'Live', NAME, '2nd Floor, Baner Road, Baner, Pune 411045', '+91 20 4123 4502', U + 'baner/', '2026-05-10', 'Checked in May'),
    (K3, 'Google Business Profile', 'https://maps.example/brightsmile-viman-nagar', 'Live', NAME, 'Unit 12, Lane 5, Viman Nagar, Pune 411014', '+91 20 4123 4503', U + 'viman-nagar/', '2026-11-25', ''),
    (K3, 'Bing Places', None, 'Not found', None, None, None, None, '2026-11-25', ''),
    (K3, 'Apple Business Connect', None, 'Not found', None, None, None, None, '2026-11-25', ''),
    (K3, 'Your website', U + 'viman-nagar/', 'Live', NAME, 'Unit 12, Lane 5, Viman Nagar, Pune 411014', '+91 20 4123 4503', U + 'viman-nagar/', '2026-11-25', ''),
    (K3, 'Justdial', 'https://justdial.example/brightsmile-viman-nagar', 'Live', NAME, 'Unit 12, Lane 5, Viman Nagar, Pune 411014', '+91 20 4123 4503', 'brightsmile.example', '2026-11-25', 'Lists the home page: fine'),
    (K3, 'Practo', 'https://practo.example/brightsmile-viman-nagar', 'Live', NAME, 'Lane 5, Viman Nagar, Pune 411014', '+91 20 4123 4503', U + 'viman-nagar/', '2026-11-25', 'Unit number missing'),
    (K3, 'Facebook Page', None, 'Not checked', None, None, None, None, None, ''),
]
# location, platform, date, rating, reviewer, theme, summary, reply date
REV = [
    (K1, 'Google', '2026-07-15', 5, 'Anil', 'Staff', 'Friendly team', '2026-07-16'),
    (K1, 'Google', '2026-08-20', 4, 'Priya', 'Treatment results', 'Good cleaning', '2026-08-21'),
    (K1, 'Google', '2026-09-10', 5, 'Rahul', 'Treatment results', 'Painless root canal', '2026-09-11'),
    (K1, 'Practo', '2026-09-18', 5, 'Sneha', 'Staff', 'Explained everything', '2026-09-18'),
    (K1, 'Google', '2026-09-29', 4, 'Vikram', 'Cleanliness', 'Very clean clinic', '2026-09-30'),
    (K1, 'Google', '2026-10-05', 5, 'Meena', 'Booking', 'Easy WhatsApp booking', '2026-10-06'),
    (K1, 'Google', '2026-10-14', 5, 'Karan', 'Treatment results', 'Great braces result', '2026-10-15'),
    (K1, 'Google', '2026-10-22', 3, 'Farah', 'Wait time', 'Waited 30 minutes', '2026-10-23'),
    (K1, 'Practo', '2026-10-30', 5, 'Joseph', 'Staff', 'Kind with my kids', '2026-10-31'),
    (K1, 'Google', '2026-11-06', 5, 'Divya', 'Treatment results', 'Implant went well', '2026-11-07'),
    (K1, 'Google', '2026-11-13', 4, 'Sameer', 'Price', 'Fair price', '2026-11-14'),
    (K1, 'Google', '2026-11-19', 5, 'Leena', 'Staff', 'Calm and patient', '2026-11-20'),
    (K1, 'Google', '2026-11-26', 5, 'Omkar', 'Cleanliness', 'Spotless', '2026-11-27'),
    (K1, 'Google', '2026-11-30', 5, 'Tanvi', 'Booking', 'Same day slot', None),
    (K2, 'Google', '2026-07-02', 4, 'Ajay', 'Treatment results', 'Good filling', '2026-07-03'),
    (K2, 'Google', '2026-08-11', 5, 'Ritu', 'Staff', 'Helpful staff', '2026-08-12'),
    (K2, 'Google', '2026-09-08', 5, 'Nikhil', 'Treatment results', 'Whitening worked', '2026-09-09'),
    (K2, 'Google', '2026-09-21', 2, 'Pooja', 'Wait time', 'Waited 50 minutes', '2026-09-27'),
    (K2, 'Practo', '2026-10-03', 4, 'Imran', 'Staff', 'Good doctor', '2026-10-04'),
    (K2, 'Google', '2026-10-17', 5, 'Swati', 'Treatment results', 'Happy with crown', None),
    (K2, 'Google', '2026-10-28', 3, 'Harsh', 'Wait time', 'Late start', '2026-10-29'),
    (K2, 'Google', '2026-11-09', 5, 'Neha', 'Cleanliness', 'Clean and modern', '2026-11-10'),
    (K2, 'Google', '2026-11-24', 2, 'Gaurav', 'Wait time', 'Waited an hour', None),
    (K2, 'Google', '2026-11-28', 4, 'Anjali', 'Price', 'Clear estimate', None),
    (K3, 'Google', '2026-08-01', 5, 'Rohit', 'Staff', 'Warm welcome', '2026-08-02'),
    (K3, 'Google', '2026-09-15', 5, 'Kavya', 'Treatment results', 'Good scaling', '2026-09-16'),
    (K3, 'Practo', '2026-10-20', 3, 'Sunil', 'Price', 'Bit expensive', None),
    (K3, 'Google', '2026-11-12', 4, 'Ishita', 'Staff', 'Nice dentist', None),
    (K3, 'Google', '2026-11-27', 1, 'Manoj', 'Booking', 'Slot cancelled twice', None),
]
CHECKS = [
    ('Unique content about this location (not a city name swap)', 'unique content', 15),
    ('Services offered here, each linked to its service page', 'service links', 12),
    ('Name, address and phone match the Business Profile', 'NAP match', 10),
    ('Answers local questions (parking, prices, timings)', 'local FAQs', 10),
    ('Real photos of this location and team', 'real photos', 8),
    ('Reviews or testimonials from this location', 'local reviews', 8),
    ('LocalBusiness structured data that matches the page', 'LocalBusiness schema', 8),
    ('Map or directions from local landmarks', 'map and directions', 7),
    ('Opening hours, including special hours', 'opening hours', 6),
    ('Title tag names the service and the area', 'local title tag', 6),
    ('Click to call and booking button', 'call and book buttons', 5),
    ('Linked from the menu or a locations page', 'menu link', 5),
]
CK_F = 15  # checks table first row on Settings (columns H:J)
Y, N_ = 'Yes', 'No'
PAGES = [
    (K1, U + 'kothrud/', [Y, Y, Y, Y, Y, Y, Y, Y, Y, Y, N_, Y], 'Add a call button on mobile'),
    (K2, U + 'baner/', [Y, N_, N_, N_, Y, Y, Y, Y, Y, Y, Y, Y], 'Page still shows 1st floor'),
    (K3, U + 'viman-nagar/', [N_, N_, Y, N_, N_, N_, Y, Y, Y, Y, Y, N_], 'Copied from the Kothrud page'),
]
ACTIONS = [
    # location, area, task, owner, due, status, done on, notes
    (K3, 'Citations', 'Create and verify the Bing Places listing', 'SEO', '2026-12-05', 'To do', None, ''),
    (K3, 'Citations', 'Create the Apple Business Connect listing', 'SEO', '2026-12-05', 'To do', None, ''),
    (K3, 'Reviews', 'Ask every patient for a review: QR code at the desk', 'Front desk', '2026-12-01', 'In progress', None, ''),
    (K3, 'Landing page', 'Rewrite the page with local FAQs, photos and service links', 'Content', '2026-12-12', 'In progress', None, ''),
    (K2, 'Profile', 'Add special hours for holidays and new photos', 'Clinic manager', '2026-11-30', 'To do', None, ''),
    (K2, 'Reviews', 'Reply to the 3 reviews waiting', 'Clinic manager', '2026-12-03', 'To do', None, ''),
    (K2, 'Citations', 'Fix name and phone on Practo, remove the Justdial duplicate', 'SEO', '2026-12-10', 'To do', None, ''),
    (K1, 'Profile', 'Add new team photos', 'Clinic manager', '2026-11-25', 'Done', '2026-11-24', ''),
]

LO_IN = ['Location', 'Business name (as on your signage)', 'Street address', 'Area or locality', 'City', 'PIN or postal code', 'Phone', 'Location page URL',
         'Business type', 'Business Profile verified?', 'Primary category', 'Hours and special hours up to date?', 'Services and attributes added?',
         'Description written?', 'Photos added, last 30 days', 'Updates posted, last 30 days', 'Google rating', 'Google review count',
         'Local links and mentions', 'Notes']
LO_FH = ['Profile completeness', 'Rating and review count', 'Reviews, last 90 days', 'Reply rate, last 90 days', 'Fresh reviews and replies',
         'Listings checked', 'Consistent listings', 'Citation consistency', 'Landing page score', 'Local links factor', 'Local SEO Score (0 to 100)',
         'Stage', 'Biggest gain', 'Points to gain there', 'Suggested first task', 'Listing fixes open', 'Reviews waiting for a reply', 'Data check']
LO_HID = ['Name (normalised)', 'Street (normalised)', 'Phone (last 10 digits)', 'Website (normalised)'] + [f'Points lost {k + 1} (helper)' for k in range(6)]
LO_HEAD = LO_IN + LO_FH + LO_HID
OC = {h: L(i + 1) for i, h in enumerate(LO_HEAD)}
LO_F = tuple(range(len(LO_IN) + 1, len(LO_HEAD) + 1))

CI_IN = ['Location', 'Directory or site', 'Listing URL', 'Listing status', 'Name as listed', 'Address as listed', 'Phone as listed', 'Website as listed',
         'Last checked', 'Notes']
CI_FH = ['Tier', 'Name matches?', 'Address matches?', 'Phone matches?', 'Website matches?', 'Fields wrong', 'Status', 'Action', 'Priority', 'Recheck', 'Data check']
CI_HEAD = CI_IN + CI_FH
CC = {h: L(i + 1) for i, h in enumerate(CI_HEAD)}
CI_F = tuple(range(len(CI_IN) + 1, len(CI_HEAD) + 1))

RV_IN = ['Location', 'Platform', 'Review date', 'Rating (1 to 5)', 'Reviewer (first name)', 'Theme', 'What they said (short)', 'Replied on', 'Notes']
RV_FH = ['Sentiment', 'Last 90 days?', 'Days to reply', 'Reply status', 'Data check']
RV_HEAD = RV_IN + RV_FH
VC = {h: L(i + 1) for i, h in enumerate(RV_HEAD)}
RV_F = tuple(range(len(RV_IN) + 1, len(RV_HEAD) + 1))

LP_IN = ['Location', 'Page URL'] + [c[0] for c in CHECKS] + ['Notes']
LP_FH = ['Checks passed', 'Page score (0 to 100)', 'Biggest gap', 'Missing', 'Grade']
LP_HEAD = LP_IN + LP_FH
PC = {h: L(i + 1) for i, h in enumerate(LP_HEAD)}
LP_F = tuple(range(len(LP_IN) + 1, len(LP_HEAD) + 1))
CKC = [L(3 + i) for i in range(len(CHECKS))]


def lo(h):
    c = OC.get(h, h)
    return f'{LOS}!${c}${LO_FIRST}:${c}${LO_LAST}'


def ci(h):
    c = CC.get(h, h)
    return f'{CIS}!${c}${CI_FIRST}:${c}${CI_LAST}'


def rv(h):
    c = VC.get(h, h)
    return f'{RVS}!${c}${RV_FIRST}:${c}${RV_LAST}'


def lp(h):
    c = PC.get(h, h)
    return f'{LPS}!${c}${LP_FIRST}:${c}${LP_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def strip(x, chars=(' ', '.', ',', '-', "'", '(', ')', '/', '#', '&', ':')):
    for ch in chars:
        x = f'SUBSTITUTE({x},"{ch}","")'
    return x


def norm_name(x):
    return strip(f'LOWER(TRIM({x}))')


def norm_addr(x):
    y = f'" "&LOWER(TRIM({x}))&" "'
    for a, b in ((' road', ' rd'), (' street', ' st'), (' floor', ' flr'), (' number ', ' no '), (' no. ', ' no ')):
        y = f'SUBSTITUTE({y},"{a}","{b}")'
    return strip(y)


def norm_phone(x):
    return f'RIGHT({strip(x, (" ", "-", "(", ")", "+", "."))},10)'


def norm_web(x):
    y = f'LOWER(TRIM({x}))'
    for a in ('https://', 'http://', 'www.'):
        y = f'SUBSTITUTE({y},"{a}","")'
    return f'IF(RIGHT({y},1)="/",LEFT({y},LEN({y})-1),{y})'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your rules, score weights, directories, page checks and lists. Change a blue value and every score updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQR', [54, 18, 3, 30, 9, 62, 3, 52, 18, 8, 3, 14, 14, 18, 14, 12, 16, 3]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A20'] = ('Local SEO Score = profile weight x share of 7 profile basics done + rating weight x (half rating position between the zero and full '
                 'marks ratings, half review count / full marks) + fresh weight x (half reviews in 90 days / full marks, half reply rate) + citation '
                 'weight x consistent listings / listings checked + page weight x page score / 100 + links weight x (local links / full marks, up to 1). '
                 'Google says local results are mainly based on relevance, distance and prominence, and that more reviews and positive ratings can help. '
                 'It has not published weights, so every weight, threshold, tier and page check weight here is an assumption for you to change.')
    ws['A20'].font = K.f(9, False, '777777', True)
    ws['A20'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A20:B33')

    def cell(r, col, v, blue=False, fmt=None):
        c = ws.cell(row=r, column=col, value=v)
        c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10, blue, '0000FF' if blue else K.INK)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if fmt:
            c.number_format = fmt
        return c

    ws['D3'] = 'LOCAL SEO SCORE WEIGHTS (add up to 100)'
    ws['D3'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Factor', 'Weight', 'Suggested first task when this is the biggest gain']):
        ws.cell(row=4, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, w, task) in enumerate(FACTORS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
        cell(5 + i, 6, task)
    ws['D11'], ws['E11'] = 'Total', '=SUM(E5:E10)'
    ws['E11'].fill, ws['E11'].font = K.FORMULA_FILL, K.f(10, True)
    ws.cell(row=DF - 2, column=4, value='DIRECTORIES AND SITES (tiers are assumptions: edit for your country and industry)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Directory or site', 'Tier (1 to 3)', 'Type']):
        ws.cell(row=DF - 1, column=4 + j, value=h).font = K.f(9, True, '555555')
    for i in range(DL - DF + 1):
        r = DF + i
        n, t, ty = DIRS[i] if i < len(DIRS) else (None, None, None)
        cell(r, 4, n)
        cell(r, 5, t, True, '0')
        cell(r, 6, ty)
    ws.cell(row=CK_F - 2, column=8, value='LOCAL PAGE CHECKS (weights add up to 100, assumptions)').font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Check', 'Short name', 'Weight']):
        ws.cell(row=CK_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, sh, w) in enumerate(CHECKS):
        cell(CK_F + i, 8, n)
        cell(CK_F + i, 9, sh)
        cell(CK_F + i, 10, w, True, '0')
    ws.cell(row=CK_F + len(CHECKS), column=8, value='Total')
    c = ws.cell(row=CK_F + len(CHECKS), column=10, value=f'=SUM(J{CK_F}:J{CK_F + len(CHECKS) - 1})')
    c.fill, c.font = K.FORMULA_FILL, K.f(10, True)
    ws['L3'] = 'LISTS (used by the dropdowns)'
    ws['L3'].font = K.f(10, True, K.DEEP)
    for col, h, vals, n in (('L', 'Listing status', LSTAT, 4), ('M', 'Business type', BTYPE, 3), ('N', 'Review platform', PLATFORMS, 8),
                            ('O', 'Review theme', THEMES, 10), ('P', 'Action status', ASTAT, 3), ('Q', 'Owner', OWNERS, 8)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    ws['L18'] = 'Area'
    ws['L18'].font = K.f(9, True, '555555')
    for i, a in enumerate(AREAS):
        cc = ws[f'L{19 + i}']
        cc.value, cc.fill, cc.border, cc.font = a, K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


CK_W = [f'{S}!$J${CK_F + i}' for i in range(len(CHECKS))]
CK_SH = [f'{S}!$I${CK_F + i}' for i in range(len(CHECKS))]


def locations_sheet(wb):
    ws = wb.create_sheet(LOS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Locations', f'One row per location. Rows 5 to {4 + len(LOCS)} are DEMO rows for BrightSmile Dental, fictional clinics (illustrative numbers). 25 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Type each location\'s official name, address, phone and page exactly as on your Business Profile: every listing is checked against this row. '
                'Rating and review count come from your Business Profile. The grey columns score the location and name the biggest gain.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = ([14, 20, 22, 13, 9, 9, 16, 34, 11, 10, 14, 11, 11, 10, 9, 9, 8, 9, 9, 22] +
              [10, 10, 9, 9, 10, 9, 9, 10, 9, 9, 11, 22, 22, 9, 40, 9, 10, 26] + [12] * len(LO_HID))
    K.header_row(ws, 4, LO_HEAD, formula_cols=LO_F, widths=widths)
    c = OC
    for r in range(LO_FIRST, LO_LAST + 1):
        i = r - LO_FIRST
        if i < len(LOCS):
            for col, v in enumerate(LOCS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Name (normalised)'] = f'=IF({e},"",{norm_name(f"B{r}")})'
        f['Street (normalised)'] = f'=IF({e},"",{norm_addr(f"C{r}")})'
        f['Phone (last 10 digits)'] = f'=IF({e},"",{norm_phone(f"G{r}")})'
        f['Website (normalised)'] = f'=IF({e},"",{norm_web(f"H{r}")})'
        f['Profile completeness'] = (f'=IF({e},"",((J{r}="Yes")+(TRIM(K{r})<>"")+(L{r}="Yes")+(M{r}="Yes")+(N{r}="Yes")+(N(O{r})>0)+(N(P{r})>0))/7)')
        f['Rating and review count'] = (f'=IF({e},"",0.5*IF(Q{r}="",0,MAX(0,MIN(1,(Q{r}-{RLOW})/({RHIGH}-{RLOW}))))+0.5*MIN(1,N(R{r})/{FULLR}))')
        f['Reviews, last 90 days'] = f'=IF({e},"",COUNTIFS({rv("A")},A{r},{rv("Last 90 days?")},"Yes"))'
        n90 = g('Reviews, last 90 days')
        f['Reply rate, last 90 days'] = f'=IF(OR({e},N({n90})=0),"",COUNTIFS({rv("A")},A{r},{rv("Last 90 days?")},"Yes",{rv("H")},"<>")/{n90})'
        f['Fresh reviews and replies'] = f'=IF({e},"",0.5*MIN(1,N({n90})/{FULL90})+0.5*N({g("Reply rate, last 90 days")}))'
        f['Listings checked'] = f'=IF({e},"",COUNTIF({ci("A")},A{r})-COUNTIFS({ci("A")},A{r},{ci("Status")},"Not checked*"))'
        f['Consistent listings'] = f'=IF({e},"",COUNTIFS({ci("A")},A{r},{ci("Status")},"Consistent"))'
        f['Citation consistency'] = f'=IF({e},"",IF(N({g("Listings checked")})=0,0,{g("Consistent listings")}/{g("Listings checked")}))'
        f['Landing page score'] = f'=IF({e},"",IFERROR(INDEX({lp("Page score (0 to 100)")},MATCH(A{r},{lp("A")},0))+0,0))'
        f['Local links factor'] = f'=IF({e},"",MIN(1,N(S{r})/{FULLL}))'
        fac = [g('Profile completeness'), g('Rating and review count'), g('Fresh reviews and replies'), g('Citation consistency'),
               f'{g("Landing page score")}/100', g('Local links factor')]
        f['Local SEO Score (0 to 100)'] = '=IF({},"",ROUND({},0))'.format(e, '+'.join(f'{FW[k]}*{fac[k]}' for k in range(6)))
        sc = g('Local SEO Score (0 to 100)')
        f['Stage'] = (f'=IF({e},"",IF({sc}>={ST_S},"Strong: defend it",IF({sc}>={ST_O},"Solid: fix the gaps",IF({sc}>={ST_W},"Weak: focus here","At risk: start with the basics"))))')
        for k in range(6):
            f[LO_HID[4 + k]] = f'=IF({e},"",{FW[k]}*(1-{fac[k]})+{k}/1000)'
        hr = f'{c[LO_HID[4]]}{r}:{c[LO_HID[9]]}{r}'
        mx = f'MATCH(MAX({hr}),{hr},0)'
        f['Biggest gain'] = f'=IF({e},"",INDEX({F_NAMES},{mx}))'
        f['Points to gain there'] = f'=IF({e},"",ROUND(MAX({hr}),1))'
        f['Suggested first task'] = f'=IF({e},"",INDEX({F_TASKS},{mx}))'
        f['Listing fixes open'] = (f'=IF({e},"",COUNTIFS({ci("A")},A{r},{ci("Status")},"Fix*")+COUNTIFS({ci("A")},A{r},{ci("Status")},"Missing*")'
                                   f'+COUNTIFS({ci("A")},A{r},{ci("Status")},"Duplicate*"))')
        f['Reviews waiting for a reply'] = f'=IF({e},"",COUNTIFS({rv("A")},A{r},{rv("H")},""))'
        f['Data check'] = (f'=IF({e},"",IF(COUNTIF({lo("A")},A{r})>1,"Same location on two rows",IF(OR(TRIM(B{r})="",TRIM(C{r})="",TRIM(G{r})=""),'
                           f'"Add name, street and phone",IF(LEN({g("Phone (last 10 digits)")})<10,"Phone needs at least 10 digits",IF(TRIM(H{r})="","Add the location page URL",'
                           f'IF(AND(Q{r}<>"",OR(Q{r}<1,Q{r}>5)),"Rating must be 1 to 5",IF(TRIM(K{r})="","Add the primary category","OK")))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: LO_HEAD.index(h) + 1
    nf = {6: '@', 15: '0', 16: '0', 17: '0.0', 18: '#,##0', 19: '0'}
    for h in ['Profile completeness', 'Rating and review count', 'Reply rate, last 90 days', 'Fresh reviews and replies', 'Citation consistency', 'Local links factor']:
        nf[idx(h)] = '0%'
    for h in ['Reviews, last 90 days', 'Listings checked', 'Consistent listings', 'Landing page score', 'Local SEO Score (0 to 100)', 'Listing fixes open', 'Reviews waiting for a reply']:
        nf[idx(h)] = '0'
    nf[idx('Points to gain there')] = '0.0'
    for h in LO_HID[4:]:
        nf[idx(h)] = '0.000'
    K.style_body(ws, LO_FIRST, LO_LAST, len(LO_HEAD), formula_cols=LO_F, number_formats=nf,
                 wrap_cols=(2, 3, 8, 20, idx('Stage'), idx('Biggest gain'), idx('Suggested first task'), idx('Data check')))
    K.dropdown(ws, f'I{LO_FIRST}:I{LO_LAST}', f'{S}!$M$5:$M$7', 'Service area businesses hide their address on Google.')
    K.dropdown(ws, f'J{LO_FIRST}:J{LO_LAST}', '"Yes,No"')
    K.dropdown(ws, f'L{LO_FIRST}:N{LO_LAST}', '"Yes,No"')
    sc = OC['Local SEO Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{LO_FIRST}:{sc}{LO_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    stc = OC['Stage']
    for start, fill, fc_ in (('Str', 'B7E4A0', '1F1F1F'), ('Sol', 'FFF4CC', '1F1F1F'), ('Wea', 'FCE5CD', '1F1F1F'), ('At ', 'F8D7D3', '9B2C1F')):
        ws.conditional_formatting.add(f'{stc}{LO_FIRST}:{stc}{LO_LAST}', FormulaRule(formula=[f'LEFT({stc}{LO_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    for h in ['Profile completeness', 'Rating and review count', 'Fresh reviews and replies', 'Citation consistency', 'Local links factor']:
        cc = OC[h]
        ws.conditional_formatting.add(f'{cc}{LO_FIRST}:{cc}{LO_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='B7E4A0'))
    dc = OC['Data check']
    ws.conditional_formatting.add(f'{dc}{LO_FIRST}:{dc}{LO_LAST}', FormulaRule(formula=[f'AND({dc}{LO_FIRST}<>"",{dc}{LO_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    for h in LO_HID:
        ws.column_dimensions[OC[h]].hidden = True
    for r in range(LO_FIRST, LO_FIRST + len(LOCS)):
        ws.row_dimensions[r].height = 40
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{OC["Data check"]}{LO_LAST}'
    return ws


def citations_sheet(wb):
    ws = wb.create_sheet(CIS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Citations (NAP audit)', f'One row per listing of a location on a directory, map or site. Rows 5 to {4 + len(CIT)} are DEMO rows (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Search each directory for each location and copy what it shows. The sheet ignores capitals, spaces and punctuation, treats Rd as Road, '
                'and checks that the listed address contains your street line and PIN code. Mark a second listing of the same place as Duplicate found.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [14, 24, 34, 13, 24, 36, 17, 32, 11, 26, 6, 9, 9, 9, 9, 8, 26, 40, 15, 18, 30]
    K.header_row(ws, 4, CI_HEAD, formula_cols=CI_F, widths=widths)
    c = CC
    for r in range(CI_FIRST, CI_LAST + 1):
        i = r - CI_FIRST
        if i < len(CIT):
            row = list(CIT[i])
            row[8] = d(row[8])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        lm = f'MATCH(A{r},{lo("A")},0)'
        canon = lambda h: f'INDEX({lo(h)},{lm})'
        live = f'D{r}="Live"'
        f = {}
        f['Tier'] = f'=IF({e},"",IFERROR(INDEX({D_T},MATCH(B{r},{D_N},0)),""))'
        f['Name matches?'] = f'=IF(OR({e},NOT({live})),"",IF(TRIM(E{r})="","Missing",IFERROR(IF({norm_name(f"E{r}")}={canon("Name (normalised)")},"Yes","No"),"No")))'
        f['Address matches?'] = (f'=IF(OR({e},NOT({live})),"",IF(TRIM(F{r})="","Missing",IFERROR(IF(AND(ISNUMBER(SEARCH({canon("Street (normalised)")},{norm_addr(f"F{r}")})),'
                                 f'ISNUMBER(SEARCH({canon("F")},F{r}))),"Yes","No"),"No")))')
        f['Phone matches?'] = f'=IF(OR({e},NOT({live})),"",IF(TRIM(G{r})="","Missing",IFERROR(IF({norm_phone(f"G{r}")}={canon("Phone (last 10 digits)")},"Yes","No"),"No")))'
        wn = norm_web(f'H{r}')
        f['Website matches?'] = (f'=IF(OR({e},NOT({live})),"",IF(TRIM(H{r})="","Missing",IFERROR(IF(OR({wn}={canon("Website (normalised)")},{wn}=LOWER({SITE})),'
                                 f'"Yes","No"),"No")))')
        flds = [g('Name matches?'), g('Address matches?'), g('Phone matches?'), g('Website matches?')]
        f['Fields wrong'] = '=IF(OR({},NOT({})),"",{})'.format(e, live, '+'.join(f'({x}<>"Yes")' for x in flds))
        fw = g('Fields wrong')
        which = (f'IF({flds[0]}<>"Yes","name",IF({flds[1]}<>"Yes","address",IF({flds[2]}<>"Yes","phone","website")))')
        f['Status'] = (f'=IF({e},"",IF(OR(D{r}="",D{r}="Not checked"),"Not checked yet",IF(D{r}="Not found","Missing: create the listing",'
                       f'IF(D{r}="Duplicate found","Duplicate: merge or remove",IF({fw}=0,"Consistent",IF({fw}=1,"Fix: "&{which},"Fix: 2 or more fields"))))))')
        st = g('Status')
        tier = g('Tier')
        f['Action'] = (f'=IF({e},"",IF({st}="Consistent",IF(I{r}="","Keep it. Add the date you checked",IF({DATE}-I{r}>{RECHK},"Recheck it now: it may have changed","Keep it. Recheck by "&TEXT(I{r}+{RECHK},"dd mmm yyyy"))),'
                       f'IF(LEFT({st},3)="Not","Search the site for the business",IF(LEFT({st},4)="Miss",IF(N({tier})=1,"Create and verify the listing",'
                       f'"Create it if your customers use this site"),IF(LEFT({st},4)="Dupl","Ask the site to merge or remove the duplicate",'
                       f'"Edit the listing: correct the "&_xlfn.TEXTJOIN(", ",TRUE,IF({flds[0]}<>"Yes","name",""),IF({flds[1]}<>"Yes","address",""),IF({flds[2]}<>"Yes","phone",""),IF({flds[3]}<>"Yes","website","")))))))')
        f['Priority'] = (f'=IF({e},"",IF({st}="Consistent","Done",IF(LEFT({st},3)="Not","Check it",IF(N({tier})=1,"P1: this week",IF(N({tier})=2,"P2: this month","P3: when you can")))))')
        f['Recheck'] = (f'=IF(OR({e},I{r}=""),"",IF({DATE}-I{r}>{RECHK},"Recheck now: "&({DATE}-I{r})&" days old","Due "&TEXT(I{r}+{RECHK},"dd mmm yyyy")))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR({lm}),"Location not on the Locations tab",IF(ISERROR(MATCH(B{r},{D_N},0)),"Directory not on the Settings list",'
                           f'IF(AND({live},TRIM(C{r})=""),"Add the listing URL",IF(AND({live},COUNTIFS({ci("A")},A{r},{ci("B")},B{r},{ci("D")},"Live")>1),'
                           f'"Two live rows for one site: mark the extra Duplicate found",IF(AND(I{r}<>"",I{r}>{DATE}),"Date is after Today on Settings","OK"))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: CI_HEAD.index(h) + 1
    K.style_body(ws, CI_FIRST, CI_LAST, len(CI_HEAD), formula_cols=CI_F,
                 number_formats={7: '@', 9: 'dd mmm yyyy', idx('Tier'): '0', idx('Fields wrong'): '0'},
                 wrap_cols=(2, 3, 5, 6, 8, 10, idx('Status'), idx('Action'), idx('Data check')))
    for r in range(CI_FIRST, CI_FIRST + len(CIT)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'A{CI_FIRST}:A{CI_LAST}', lo('A'), 'Locations from the Locations tab.')
    K.dropdown(ws, f'B{CI_FIRST}:B{CI_LAST}', D_N, 'Directories from Settings.')
    K.dropdown(ws, f'D{CI_FIRST}:D{CI_LAST}', f'{S}!$L$5:$L$8')
    for h in ['Name matches?', 'Address matches?', 'Phone matches?', 'Website matches?']:
        cc = CC[h]
        ws.conditional_formatting.add(f'{cc}{CI_FIRST}:{cc}{CI_LAST}', CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='D9F2C4')))
        ws.conditional_formatting.add(f'{cc}{CI_FIRST}:{cc}{CI_LAST}', FormulaRule(formula=[f'OR({cc}{CI_FIRST}="No",{cc}{CI_FIRST}="Missing")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    st = CC['Status']
    for start, fill, fc_ in (('Con', 'B7E4A0', '1F1F1F'), ('Fix', 'FCE5CD', '9B2C1F'), ('Mis', 'F8D7D3', '9B2C1F'), ('Dup', 'F8D7D3', '9B2C1F'), ('Not', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{st}{CI_FIRST}:{st}{CI_LAST}', FormulaRule(formula=[f'LEFT({st}{CI_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    pc = CC['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('Do', 'B7E4A0', '1F1F1F')):
        ws.conditional_formatting.add(f'{pc}{CI_FIRST}:{pc}{CI_LAST}', FormulaRule(formula=[f'LEFT({pc}{CI_FIRST},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    rc = CC['Recheck']
    ws.conditional_formatting.add(f'{rc}{CI_FIRST}:{rc}{CI_LAST}', FormulaRule(formula=[f'LEFT({rc}{CI_FIRST},7)="Recheck"'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    dc = CC['Data check']
    ws.conditional_formatting.add(f'{dc}{CI_FIRST}:{dc}{CI_LAST}', FormulaRule(formula=[f'AND({dc}{CI_FIRST}<>"",{dc}{CI_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{CC["Data check"]}{CI_LAST}'
    return ws


def reviews_sheet(wb):
    ws = wb.create_sheet(RVS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Reviews', f'One row per review on any platform. Rows 5 to {4 + len(REV)} are DEMO rows with invented first names (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Log every new review once a week with its theme and the date you replied. The sheet shows which reviews still need a reply, '
                'feeds the review factors on the Locations tab and shows on the Dashboard which themes pull your rating down.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, RV_HEAD, formula_cols=RV_F, widths=[14, 11, 11, 9, 14, 16, 28, 11, 20, 10, 9, 9, 30, 26])
    c = VC
    for r in range(RV_FIRST, RV_LAST + 1):
        i = r - RV_FIRST
        if i < len(REV):
            row = list(REV[i])
            row[2], row[7] = d(row[2]), d(row[7])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Sentiment'] = f'=IF(OR({e},D{r}=""),"",IF(D{r}>=4,"Positive",IF(D{r}=3,"Mixed","Negative")))'
        f['Last 90 days?'] = f'=IF(OR({e},C{r}=""),"",IF(AND({DATE}-C{r}<=90,C{r}<={DATE}),"Yes","No"))'
        f['Days to reply'] = f'=IF(OR({e},C{r}="",H{r}=""),"",H{r}-C{r})'
        wait = f'({DATE}-C{r})'
        f['Reply status'] = (f'=IF(OR({e},C{r}=""),"",IF(H{r}<>"",IF({g("Days to reply")}<={REPLY},"Replied on time","Replied late"),'
                             f'IF(N(D{r})<=2,"Reply today: low rating",IF({wait}>{REPLY},"Overdue: "&{wait}&" days waiting","Reply by "&TEXT(C{r}+{REPLY},"dd mmm yyyy")))))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR(MATCH(A{r},{lo("A")},0)),"Location not on the Locations tab",IF(OR(D{r}="",D{r}<1,D{r}>5),"Rating must be 1 to 5",'
                           f'IF(C{r}="","Add the review date",IF(C{r}>{DATE},"Date is after Today on Settings",IF(AND(H{r}<>"",H{r}<C{r}),"Reply is before the review","OK"))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: RV_HEAD.index(h) + 1
    K.style_body(ws, RV_FIRST, RV_LAST, len(RV_HEAD), formula_cols=RV_F,
                 number_formats={3: 'dd mmm yyyy', 4: '0', 8: 'dd mmm yyyy', idx('Days to reply'): '0'}, wrap_cols=(7, 9, idx('Reply status'), idx('Data check')))
    K.dropdown(ws, f'A{RV_FIRST}:A{RV_LAST}', lo('A'))
    K.dropdown(ws, f'B{RV_FIRST}:B{RV_LAST}', f'{S}!$N$5:$N$12')
    K.dropdown(ws, f'D{RV_FIRST}:D{RV_LAST}', '"1,2,3,4,5"')
    K.dropdown(ws, f'F{RV_FIRST}:F{RV_LAST}', f'{S}!$O$5:$O$14')
    sc = VC['Sentiment']
    for v, fill in (('Positive', 'D9F2C4'), ('Mixed', 'FFF4CC'), ('Negative', 'F8D7D3')):
        ws.conditional_formatting.add(f'{sc}{RV_FIRST}:{sc}{RV_LAST}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    rs = VC['Reply status']
    for start, fill, fc_ in (('Reply t', 'F8D7D3', '9B2C1F'), ('Overdue', 'F8D7D3', '9B2C1F'), ('Reply b', 'FFF4CC', '1F1F1F'), ('Replied', 'EEF8E6', '3D7F12')):
        ws.conditional_formatting.add(f'{rs}{RV_FIRST}:{rs}{RV_LAST}', FormulaRule(formula=[f'LEFT({rs}{RV_FIRST},7)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    dc = VC['Data check']
    ws.conditional_formatting.add(f'{dc}{RV_FIRST}:{dc}{RV_LAST}', FormulaRule(formula=[f'AND({dc}{RV_FIRST}<>"",{dc}{RV_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:{VC["Data check"]}{RV_LAST}'
    return ws


def pages_sheet(wb):
    ws = wb.create_sheet('Local Pages')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Local pages', 'A 12 point audit of each location landing page. Choose Yes only when the page really does it. Weights are on Settings.')
    ws['A3'] = 'Rows 5 to 7 are DEMO pages (illustrative). Open each page on a phone as a customer would, then answer each check.'
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, LP_HEAD, formula_cols=LP_F, widths=[14, 32] + [11] * len(CHECKS) + [26, 9, 10, 26, 40, 16])
    ws.row_dimensions[4].height = 80
    c = PC
    nck = len(CHECKS)
    for r in range(LP_FIRST, LP_LAST + 1):
        i = r - LP_FIRST
        if i < len(PAGES):
            loc, url, ys, note = PAGES[i]
            for col, v in enumerate([loc, url] + ys + [note], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        f = {}
        f['Checks passed'] = f'=IF({e},"",COUNTIF({CKC[0]}{r}:{CKC[-1]}{r},"Yes"))'
        f['Page score (0 to 100)'] = '=IF({},"",{})'.format(e, '+'.join(f'({CKC[k]}{r}="Yes")*{CK_W[k]}' for k in range(nck)))
        gap = '""'
        for k in reversed(range(nck)):
            gap = f'IF({CKC[k]}{r}<>"Yes",{CK_SH[k]},{gap})'
        f['Biggest gap'] = f'=IF({e},"",IF({g("Checks passed")}={nck},"None",{gap}))'
        f['Missing'] = '=IF({},"",_xlfn.TEXTJOIN(", ",TRUE,{}))'.format(e, ','.join(f'IF({CKC[k]}{r}="Yes","",{CK_SH[k]})' for k in range(nck)))
        sc = g('Page score (0 to 100)')
        f['Grade'] = f'=IF({e},"",IF({sc}>=85,"Good",IF({sc}>=60,"Needs work","Rebuild the page")))'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: LP_HEAD.index(h) + 1
    K.style_body(ws, LP_FIRST, LP_LAST, len(LP_HEAD), formula_cols=LP_F, number_formats={idx('Checks passed'): '0', idx('Page score (0 to 100)'): '0'},
                 wrap_cols=(2, idx('Notes'), idx('Biggest gap'), idx('Missing')))
    for r in range(LP_FIRST, LP_FIRST + len(PAGES)):
        ws.row_dimensions[r].height = 44
    K.dropdown(ws, f'A{LP_FIRST}:A{LP_LAST}', lo('A'))
    K.dropdown(ws, f'{CKC[0]}{LP_FIRST}:{CKC[-1]}{LP_LAST}', '"Yes,No"')
    rng = f'{CKC[0]}{LP_FIRST}:{CKC[-1]}{LP_LAST}'
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"No"'], fill=PatternFill('solid', fgColor='F8D7D3')))
    sc = PC['Page score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{LP_FIRST}:{sc}{LP_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=60, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    ws.freeze_panes = 'C5'
    return ws


def actions_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'One row per fix. The location score, biggest gain and next step fill in. The box on the right suggests where to start for each location.')
    head = ['Location', 'Area', 'Task', 'Owner', 'Due date', 'Status', 'Done on', 'Notes', 'Location score', 'Biggest gain', 'Next step']
    fc = (9, 10, 11)
    K.header_row(ws, 4, head, formula_cols=fc, widths=[14, 12, 44, 14, 11, 11, 11, 20, 9, 22, 30])
    for r in range(AP_FIRST, AP_LAST + 1):
        i = r - AP_FIRST
        if i < len(ACTIONS):
            row = list(ACTIONS[i])
            row[4], row[6] = d(row[4]), d(row[6])
            for col, v in enumerate(row, 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        lm = f'MATCH(A{r},{lo("A")},0)'
        ws[f'I{r}'] = f'=IF({e},"",IFERROR(INDEX({lo("Local SEO Score (0 to 100)")},{lm}),"Location not on Locations"))'
        ws[f'J{r}'] = f'=IF({e},"",IFERROR(INDEX({lo("Biggest gain")},{lm}),""))'
        ws[f'K{r}'] = (f'=IF({e},"",IF(F{r}="Done",IF(G{r}="","Add the done date","Done on "&TEXT(G{r},"dd mmm yyyy")),IF(E{r}="","Set a due date",'
                       f'IF({DATE}>E{r},"Overdue by "&({DATE}-E{r})&IF({DATE}-E{r}=1," day"," days"),IF(F{r}="","Choose a status",F{r}&": due "&TEXT(E{r},"dd mmm yyyy"))))))')
    K.style_body(ws, AP_FIRST, AP_LAST, len(head), formula_cols=fc, number_formats={5: 'dd mmm yyyy', 7: 'dd mmm yyyy', 9: '0'}, wrap_cols=(3, 8, 10, 11))
    for r in range(AP_FIRST, AP_FIRST + len(ACTIONS)):
        ws.row_dimensions[r].height = 30
    K.dropdown(ws, f'A{AP_FIRST}:A{AP_LAST}', lo('A'))
    K.dropdown(ws, f'B{AP_FIRST}:B{AP_LAST}', f'{S}!$L$19:$L$23')
    K.dropdown(ws, f'D{AP_FIRST}:D{AP_LAST}', f'{S}!$Q$5:$Q$12')
    K.dropdown(ws, f'F{AP_FIRST}:F{AP_LAST}', f'{S}!$P$5:$P$7')
    t = f'K{AP_FIRST}:K{AP_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(K{AP_FIRST},4)="Done"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'LEFT(K{AP_FIRST},7)="Overdue"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws['M4'] = 'WHERE TO START, BY LOCATION'
    ws['M4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Location', 'Score', 'Stage', 'Biggest gain', 'Points', 'Suggested first task', 'Open actions']):
        cc = ws.cell(row=5, column=13 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(10):
        r = 6 + i
        lr = LO_FIRST + i
        ws.cell(row=r, column=13, value=f'=IF({LOS}!A{lr}="","",{LOS}!A{lr})')
        for j, h in enumerate(['Local SEO Score (0 to 100)', 'Stage', 'Biggest gain', 'Points to gain there', 'Suggested first task']):
            ws.cell(row=r, column=14 + j, value=f'=IF(M{r}="","",{LOS}!{OC[h]}{lr})')
        ws.cell(row=r, column=19, value=f'=IF(M{r}="","",COUNTIFS($A${AP_FIRST}:$A${AP_LAST},M{r},$F${AP_FIRST}:$F${AP_LAST},"<>Done"))')
        for cc in range(13, 20):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, cc == 13)
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        ws.cell(row=r, column=14).number_format = '0'
        ws.cell(row=r, column=17).number_format = '0.0'
        ws.row_dimensions[r].height = 40 if i < len(LOCS) else 15
    for col, w in zip('LMNOPQRS', [3, 14, 7, 18, 20, 7, 44, 9]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:K{AP_LAST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


ST_T = 19   # citation status table on the Dashboard
CSTAT = ['Consistent', 'Fix: name', 'Fix: address', 'Fix: phone', 'Fix: website', 'Fix: 2 or more fields', 'Missing: create the listing', 'Duplicate: merge or remove', 'Not checked yet']


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJKLM', [44, 12, 3, 16, 9, 11, 11, 11, 11, 11, 11, 24, 3]):
        ws.column_dimensions[col].width = w
    scr, st = lo('Local SEO Score (0 to 100)'), ci('Status')
    in90 = rv('Last 90 days?')
    kpis = [
        ('Locations', f'=COUNTIF({lo("A")},"?*")', '0'),
        ('Average Local SEO Score', f'=IFERROR(AVERAGE({scr}),"")', '0'),
        ('Strongest location', f'=IFERROR(INDEX({lo("A")},MATCH(MAX({scr}),{scr},0)),"")', '@'),
        ('Weakest location', f'=IFERROR(INDEX({lo("A")},MATCH(MIN({scr}),{scr},0)),"")', '@'),
        ('Listings checked', f'=COUNTIF({ci("A")},"?*")-COUNTIF({st},"Not checked*")', '0'),
        ('Consistent listings', f'=IFERROR(COUNTIF({st},"Consistent")/(COUNTIF({ci("A")},"?*")-COUNTIF({st},"Not checked*")),"")', '0%'),
        ('Listing fixes open', f'=COUNTIF({st},"Fix*")+COUNTIF({st},"Missing*")+COUNTIF({st},"Duplicate*")', '0'),
        ('P1 listing fixes (this week)', f'=COUNTIF({ci("Priority")},"P1*")', '0'),
        ('Listings to recheck now', f'=COUNTIF({ci("Recheck")},"Recheck now*")', '0'),
        ('Reviews, last 90 days (all platforms)', f'=COUNTIF({in90},"Yes")', '0'),
        ('Average rating, last 90 days', f'=IFERROR(AVERAGEIFS({rv("D")},{in90},"Yes"),"")', '0.0'),
        ('Reply rate, last 90 days', f'=IFERROR(COUNTIFS({in90},"Yes",{rv("H")},"<>")/COUNTIF({in90},"Yes"),"")', '0%'),
        ('Average days to reply', f'=IFERROR(AVERAGE({rv("Days to reply")}),"")', '0.0'),
        ('Reviews waiting for a reply', f'=SUM({lo("Reviews waiting for a reply")})', '0'),
        ('Low rating reviews without a reply', f'=COUNTIF({rv("Reply status")},"Reply today*")', '0'),
        ('Average landing page score', f'=IFERROR(AVERAGE({lp("Page score (0 to 100)")}),"")', '0'),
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
    ws['D4'] = 'LOCATIONS: SCORE AND FACTORS'
    ws['D4'].font = K.f(10, True, K.DEEP)
    heads = ['Location', 'Score', 'Profile', 'Rating and reviews', 'Fresh reviews', 'Citations', 'Landing page', 'Local links', 'Biggest gain']
    head_cells(ws, 5, 4, heads)
    ws.row_dimensions[5].height = 30
    cols = ['A', 'Local SEO Score (0 to 100)', 'Profile completeness', 'Rating and review count', 'Fresh reviews and replies', 'Citation consistency',
            'Landing page score', 'Local links factor', 'Biggest gain']
    for i in range(10):
        r = 6 + i
        lr = LO_FIRST + i
        ws.cell(row=r, column=4, value=f'=IF({LOS}!A{lr}="","",{LOS}!A{lr})')
        for j, h in enumerate(cols[1:], 1):
            cell = ws.cell(row=r, column=4 + j, value=f'=IF(D{r}="","",{LOS}!{OC[h]}{lr})')
            cell.number_format = '0' if h in ('Local SEO Score (0 to 100)', 'Landing page score') else ('@' if h == 'Biggest gain' else '0%')
        for cc in range(4, 13):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=ST_T - 1, column=4, value='LISTINGS BY STATUS').font = K.f(10, True, K.DEEP)
    head_cells(ws, ST_T, 4, ['Status'])
    head_cells(ws, ST_T, 7, ['Listings'])
    ws.merge_cells(start_row=ST_T, start_column=4, end_row=ST_T, end_column=6)
    for i, s in enumerate(CSTAT):
        r = ST_T + 1 + i
        ws.cell(row=r, column=4, value=s)
        ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=6)
        ws.cell(row=r, column=7, value=f'=COUNTIF({st},D{r})')
        for cc in (4, 7):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=ST_T - 1, column=9, value='REVIEW THEMES (all reviews)').font = K.f(10, True, K.DEEP)
    head_cells(ws, ST_T, 9, ['Theme', 'Reviews', 'Average rating', 'Negative'])
    for i in range(len(THEMES)):
        r = ST_T + 1 + i
        ws.cell(row=r, column=9, value=f'={S}!O{5 + i}')
        ws.cell(row=r, column=10, value=f'=COUNTIF({rv("F")},I{r})')
        ws.cell(row=r, column=11, value=f'=IFERROR(AVERAGEIF({rv("F")},I{r},{rv("D")}),"")').number_format = '0.0'
        ws.cell(row=r, column=12, value=f'=COUNTIFS({rv("F")},I{r},{rv("Sentiment")},"Negative")')
        for cc in range(9, 13):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 9)
    ws.conditional_formatting.add(f'K{ST_T + 1}:K{ST_T + len(THEMES)}', ColorScaleRule(start_type='num', start_value=1, start_color='F8D7D3', mid_type='num', mid_value=3.5, mid_color='FFF4CC', end_type='num', end_value=5, end_color='B7E4A0'))
    ws.conditional_formatting.add('E6:E15', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    ws.conditional_formatting.add('F6:K15', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=0.5, mid_color='FFF4CC', end_type='num', end_value=1, end_color='B7E4A0'))
    n = len(LOCS)
    ch = BarChart()
    ch.type = 'bar'
    ch.title = 'Local SEO Score by location'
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
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Listings by status'
    ch2.add_data(Reference(ws, min_col=7, min_row=ST_T + 1, max_row=ST_T + len(CSTAT)), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=ST_T + 1, max_row=ST_T + len(CSTAT)))
    ch2.legend = None
    ch2.height, ch2.width = 8, 16
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = 'E07A5F'
    ws.add_chart(ch2, 'N19')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    locations_sheet(wb)
    citations_sheet(wb)
    reviews_sheet(wb)
    pages_sheet(wb)
    actions_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'BrightSmile Dental, its clinics, addresses, phone numbers, every .example URL, rating, review, reviewer first name and listing in '
                      'the demo are fictional and illustrative. Directory names are real sites used only as examples.', ''),
        ('How Google ranks local results', 'Google says local results are mainly based on relevance, distance and prominence, that prominence draws on '
                                           'information such as links and reviews, and that more reviews and positive ratings can help.',
         'https://support.google.com/business/answer/7091?hl=en'),
        ('NAP rules', 'Google\'s guidelines ask for your real world business name, a precise address (no P.O. boxes), a phone number under your '
                      'direct control and one profile per business.', 'https://support.google.com/business/answer/3038177?hl=en'),
        ('Assumptions', 'The score weights, the 3.5 and 4.8 rating marks, the 200 review and 15 reviews per 90 days full marks, the 2 day reply window, '
                        'the 10 local links full marks, the 180 day recheck, the stage thresholds, the directory tiers and the page check weights are '
                        'assumptions of this kit. Google has not published local ranking weights. Tune them on Settings.', ''),
        ('Address matching', 'The sheet ignores capitals, spaces and punctuation, treats Rd as Road, St as Street and Flr as Floor, and checks that the '
                             'listed address contains your street line and PIN code. Check unusual formats by eye.', ''),
    ])
    K.start_here(
        wb, 'Local SEO Kit',
        [
            'This workbook audits local SEO for one or many locations: your Business Profile basics, every directory listing of your name, address and phone, '
            'your reviews and replies, and each location landing page. Each location gets a Local SEO Score from 0 to 100, a stage and the factor with the most points to gain.',
            f'A worked demo for a fictional chain of dental clinics ({len(LOCS)} locations, {len(CIT)} listings, {len(REV)} reviews, {len(PAGES)} pages, '
            f'{len(ACTIONS)} actions) shows every check and score working. Replace it with your own business.',
        ],
        [
            ('Locations', 'One row per location, 25 rows ready. Your official NAP, profile basics, rating and reviews, then 6 factor scores, the Local SEO Score, stage, biggest gain and a suggested first task.'),
            ('Citations', 'One row per listing, 500 rows ready. Name, address, phone and website matched against your NAP, status, action, priority and recheck date.'),
            ('Reviews', 'One row per review, 300 rows ready. Sentiment, last 90 days, days to reply and reply status.'),
            ('Local Pages', 'A 12 point audit of each location landing page with a score, the biggest gap and what is missing.'),
            ('Action Plan', 'Dated fixes with owners and next steps, plus where to start for each location.'),
            ('Dashboard', '18 key numbers, a location table, listing status counts, review themes and two charts.'),
            ('Settings', 'Your rules, score weights, directories with tiers, page check weights and the dropdown lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to check listings, reply to reviews, find review themes and write location pages, including a 5 prompt chained workflow.'),
            ('Checklist', 'The quarterly local SEO audit as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on Locations, Citations, Reviews, Local Pages and Action Plan.',
            'On Settings, set Today and edit the directory list and tiers for your country and industry.',
            'On Locations, type each location\'s official name, address, phone and page exactly as on your Business Profile, then the profile basics.',
            'On Citations, search each directory for each location and copy what it shows. Fix every P1 row first.',
            'On Reviews, log reviews from the last 90 days and the date you replied. Reply to every review marked Reply today or Overdue.',
            'On Local Pages, audit each location page on a phone and fix the biggest gap.',
            'Read the scores and biggest gains on Locations, then plan dated fixes on the Action Plan. Rerun the audit every quarter.',
        ],
        url,
    )
    order = ['Start Here', 'Locations', 'Citations', 'Reviews', 'Local Pages', 'Action Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Citations', 'header_row': 4, 'rows': 12,
           'cols': [1, 2, 4, 7, len(CI_IN) + 2, len(CI_IN) + 3, len(CI_IN) + 4, len(CI_IN) + 7, len(CI_IN) + 9],
           'formula_idx': [4, 5, 6, 7, 8]}


def locs(wb):
    t = wb[LOS]
    return {LOCS[i][0]: {h: t[f'{OC[h]}{LO_FIRST + i}'].value for h in LO_HEAD} for i in range(len(LOCS))}


def cits(wb):
    t = wb[CIS]
    return [{h: t[f'{CC[h]}{CI_FIRST + i}'].value for h in CI_HEAD} for i in range(len(CIT))]


def revs(wb):
    t = wb[RVS]
    return [{h: t[f'{VC[h]}{RV_FIRST + i}'].value for h in RV_HEAD} for i in range(len(REV))]


def pages(wb):
    t = wb['Local Pages']
    return {PAGES[i][0]: {h: t[f'{PC[h]}{LP_FIRST + i}'].value for h in LP_HEAD} for i in range(len(PAGES))}


EXPECT_LOC = {
    (K1, 'Local SEO Score (0 to 100)'): 91, (K1, 'Stage'): 'Strong: defend it', (K1, 'Biggest gain'): 'Citation consistency', (K1, 'Points to gain there'): 5,
    (K1, 'Rating and review count'): 0.5 * 1.2 / 1.3 + 0.5, (K1, 'Reviews, last 90 days'): 12, (K1, 'Reply rate, last 90 days'): 11 / 12,
    (K1, 'Listings checked'): 8, (K1, 'Consistent listings'): 6, (K1, 'Landing page score'): 95,
    (K2, 'Local SEO Score (0 to 100)'): 64, (K2, 'Stage'): 'Solid: fix the gaps', (K2, 'Biggest gain'): 'Citation consistency', (K2, 'Points to gain there'): 8.6,
    (K2, 'Profile completeness'): 5 / 7, (K2, 'Listings checked'): 7, (K2, 'Consistent listings'): 4, (K2, 'Reply rate, last 90 days'): 5 / 8,
    (K2, 'Landing page score'): 68, (K2, 'Reviews waiting for a reply'): 3,
    (K3, 'Local SEO Score (0 to 100)'): 42, (K3, 'Stage'): 'Weak: focus here', (K3, 'Biggest gain'): 'Rating and review count', (K3, 'Points to gain there'): 12.6,
    (K3, 'Profile completeness'): 4 / 7, (K3, 'Rating and review count'): 0.5 * 0.7 / 1.3 + 0.5 * 41 / 200, (K3, 'Fresh reviews and replies'): 0.5 * 4 / 15 + 0.5 * 0.25,
    (K3, 'Citation consistency'): 0.5, (K3, 'Landing page score'): 42, (K3, 'Listing fixes open'): 3,
}
EXPECT_CIT = {
    (4, 'Status'): 'Fix: phone', (4, 'Priority'): 'P1: this week', (5, 'Status'): 'Consistent', (6, 'Status'): 'Consistent',
    (7, 'Status'): 'Missing: create the listing', (7, 'Priority'): 'P2: this month', (9, 'Status'): 'Fix: address',
    (13, 'Status'): 'Duplicate: merge or remove', (14, 'Status'): 'Fix: 2 or more fields', (14, 'Action'): 'Edit the listing: correct the name, phone',
    (15, 'Recheck'): 'Recheck now: 206 days old', (15, 'Action'): 'Recheck it now: it may have changed', (17, 'Action'): 'Create and verify the listing',
    (20, 'Status'): 'Consistent', (21, 'Status'): 'Fix: address',
}


def check(wb):
    """Assert the worked examples used in the guide."""
    lv, cv, rvv, pv = locs(wb), cits(wb), revs(wb), pages(wb)
    for k, row in lv.items():
        assert row['Data check'] == 'OK', (k, row['Data check'])
    for i, row in enumerate(cv):
        assert row['Data check'] == 'OK', (i, row['Data check'])
    for i, row in enumerate(rvv):
        assert row['Data check'] == 'OK', (i, row['Data check'])
    for (loc, key), want in EXPECT_LOC.items():
        got = lv[loc][key]
        if isinstance(want, float):
            assert round(got, 3) == round(want, 3), (loc, key, got, want)
        else:
            assert got == want, (loc, key, got, want)
    for (i, key), want in EXPECT_CIT.items():
        assert cv[i][key] == want, (i, key, cv[i][key], want)
    assert rvv[13]['Reply status'] == 'Reply by 02 Dec 2026' and rvv[19]['Reply status'] == 'Overdue: 46 days waiting', (rvv[13], rvv[19])
    assert rvv[22]['Reply status'] == 'Reply today: low rating' and rvv[17]['Reply status'] == 'Replied late', (rvv[22], rvv[17])
    assert pv[K2]['Missing'] == 'service links, NAP match, local FAQs' and pv[K2]['Biggest gap'] == 'service links', pv[K2]
    assert pv[K3]['Page score (0 to 100)'] == 42 and pv[K3]['Biggest gap'] == 'unique content' and pv[K3]['Grade'] == 'Rebuild the page', pv[K3]
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 23)}
    assert k['Listings checked'] == 21 and k['Listing fixes open'] == 8 and k['P1 listing fixes (this week)'] == 7, k
    assert k['Reviews, last 90 days (all platforms)'] == 24 and k['Reviews waiting for a reply'] == 7 and k['Overdue actions'] == 2, k
    assert round(k['Consistent listings'], 3) == round(13 / 21, 3) and round(k['Average rating, last 90 days'], 3) == 4.125, k
    th = {dsh.cell(row=r, column=9).value: dsh.cell(row=r, column=11).value for r in range(ST_T + 1, ST_T + 1 + len(THEMES))}
    assert th['Wait time'] == 2.5, th
    ap = wb['Action Plan']
    assert ap['K7'].value == 'Overdue by 1 day' and ap['K9'].value == 'Overdue by 2 days' and ap['K12'].value == 'Done on 24 Nov 2026', (ap['K7'].value, ap['K9'].value)
    assert wb[S]['E11'].value == 100 and wb[S][f'J{CK_F + len(CHECKS)}'].value == 100
    return lv, cv, rvv, pv
