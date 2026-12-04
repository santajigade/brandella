"""AI Search Visibility Kit workbook (asset 35).

A weekly scorecard for how often AI assistants mention and cite your brand, built for repeat measurement.
Prompt Set (100 rows): the fixed set of prompts you track, with topic, stage, weight and this week's results.
Answer Log (500 rows): one row per answer (week, prompt, assistant, run). You paste the brands the answer names, in
order, and mark citation, tone and accuracy. The sheet finds you, your position, the rivals named, the first name,
an Answer Score 0 to 100, a weighted score, the issue to fix, an action key and a data check.
Weekly Scorecard: 12 weeks of a weighted AI Visibility Index, mention, citation and first named rates, share of voice
against 3 rivals, and whether a change is bigger than normal week to week noise.
AI Traffic: weekly AI referral sessions, key events, Search Console AI clicks and impressions and Bing AI citations,
read against the index. Action Plan: the top issues from the last 2 weeks, sorted by themselves, plus a fix tracker.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import ColorScaleRule, FormulaRule, CellIsRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

PS_FIRST, PS_LAST = 5, 104     # Prompt Set (100 rows)
AL_FIRST, AL_LAST = 5, 504     # Answer Log (500 rows)
WK_FIRST, WK_N = 5, 12         # Weekly Scorecard and AI Traffic
AP_FIRST, AP_N = 6, 40         # Action Plan list
FT_FIRST, FT_N = 50, 20        # Fix tracker rows on the Action Plan
S = 'Settings'
PSS, ALS, WKS, TRS, APS = "'Prompt Set'", "'Answer Log'", "'Weekly Scorecard'", "'AI Traffic'", "'Action Plan'"

RULES = [
    ('Your brand name', 'Saffron Table', '@'),
    ('Other way people write it (optional)', 'SaffronTable', '@'),
    ('Your website domain (no https, no www)', 'saffrontable.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 12, 9), 'dd mmm yyyy'),
    ('This week starts on (Monday, works itself out)', None, 'dd mmm yyyy'),
    ('Runs of each prompt in each assistant per week (your plan)', 1, '0'),
    ('Answers needed before a week counts as reliable', 20, '0'),
    ('A change counts as real when the index moves at least (points)', 5, '0'),
    ('Leader when the AI Visibility Index is at least', 50, '0'),
    ('Visible when at least (below = Weak)', 25, '0'),
    ('Retest a fix after (days)', 14, '0'),
]
(BRAND, ALT, SITE, DATE, WEEK, RUNS, MINANS, NOISE, T_LEAD, T_VIS, RETEST) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
WEIGHTS = [('Named in the answer', 40), ('Position (named first earns it all)', 20), ('Your site cited as a source', 25), ('Tone about you', 15)]
W_M, W_P, W_C, W_S = (f'{S}!$E${5 + i}' for i in range(4))
POS = [('Named first', 1.0), ('Named 2nd or 3rd', 0.6), ('Named 4th or later', 0.25)]
P1, P23, P4 = (f'{S}!$E${13 + i}' for i in range(3))
TONES = [('Positive', 1.0), ('Neutral', 0.5), ('Negative', 0.0), ('Not mentioned', 0.0)]
TN_N, TN_V = f'{S}!$D$19:$D$22', f'{S}!$E$19:$E$22'
FACTS = [('Correct', 1.0), ('Partly wrong', 0.75), ('Wrong', 0.5), ('Not checked', 1.0), ('Not mentioned', 1.0)]
FC_N, FC_V = f'{S}!$D$26:$D$30', f'{S}!$E$26:$E$30'
RIVALS = [('DinnerDrop', 'dinnerdrop.example'), ('HerbCrate', 'herbcrate.example'), ('FreshFork', 'freshfork.example')]
RV = [f'{S}!$H${5 + i}' for i in range(3)]
ASSISTANTS = ['ChatGPT', 'Google AI Mode', 'Google AI Overview', 'Gemini', 'Perplexity', 'Microsoft Copilot', 'Claude']
AS_R = f'{S}!$K$5:$K$14'
TOPICS = ['Recommendation', 'Comparison', 'Price', 'How to', 'Brand facts', 'Local']
TP_R = f'{S}!$L$5:$L$12'
STAGES = ['Learn', 'Compare', 'Buy', 'Use']
ST_R = f'{S}!$M$5:$M$8'
ISSUES = [
    ('Fix: wrong fact', 1, 'Correct the fact on your own pages (about, pricing, FAQ) and on the third party pages the answer cites. Retest after the wait on Settings.'),
    ('Negative tone', 1, 'Read the sources the answer cites, fix the real problem, reply to reviews where you can, then retest.'),
    ('Missing: rivals named, you are not', 2, 'Open the sources cited for the rivals. Improve the page that answers this prompt and earn mentions on the sites the answer trusts.'),
    ('Named but not cited', 3, 'Check that one page of yours answers the prompt clearly and that search and AI crawlers can reach it.'),
]
IS_F = 20
IS_N, IS_P, IS_W = (f'{S}!${c}${IS_F}:${c}${IS_F + len(ISSUES) - 1}' for c in 'HIJ')

# Demo: Saffron Table, a fictional meal kit delivery brand (saffrontable.example), with 3 fictional rivals. Illustrative data.
PROMPTS = [
    # id, prompt, topic, stage, branded, weight, target page
    ('P01', 'best meal kit delivery for families', 'Recommendation', 'Compare', 'No', 3, 'https://saffrontable.example/family-plan/'),
    ('P02', 'cheapest meal kit with vegetarian options', 'Price', 'Buy', 'No', 2, 'https://saffrontable.example/pricing/'),
    ('P03', 'Saffron Table vs DinnerDrop', 'Comparison', 'Compare', 'Yes', 2, 'https://saffrontable.example/compare/dinnerdrop/'),
    ('P04', 'meal kit that delivers to small towns', 'Local', 'Buy', 'No', 2, 'https://saffrontable.example/delivery-areas/'),
    ('P05', 'how to cook Indian food at home without wasting spices', 'How to', 'Learn', 'No', 1, 'https://saffrontable.example/blog/spice-guide/'),
    ('P06', 'is Saffron Table worth it', 'Brand facts', 'Buy', 'Yes', 2, 'https://saffrontable.example/about/'),
    ('P07', 'meal kits with no plastic packaging', 'Recommendation', 'Compare', 'No', 2, 'https://saffrontable.example/packaging/'),
    ('P08', 'quick 20 minute dinner kits', 'Recommendation', 'Compare', 'No', 1, 'https://saffrontable.example/quick-meals/'),
]
DEMO_AS = ['ChatGPT', 'Google AI Mode', 'Perplexity']
DEMO_WEEKS = [datetime.date(2026, 11, 9), datetime.date(2026, 11, 16), datetime.date(2026, 11, 23), datetime.date(2026, 11, 30), datetime.date(2026, 12, 7)]
MENTION_T = [3, 3, 4, 4, 7]
SPECIAL = {
    # (week index, prompt id, assistant): (tone, facts, claim)
    (2, 'P06', 'ChatGPT'): ('Negative', 'Correct', 'Cites complaints about late deliveries'),
    (3, 'P02', 'ChatGPT'): ('Neutral', 'Partly wrong', 'Quotes an old price per meal'),
    (4, 'P06', 'Google AI Mode'): ('Neutral', 'Wrong', 'Says there is no vegetarian plan'),
}


def demo_rows():
    rows = []
    rv = [r[0] for r in RIVALS]
    for w, wk in enumerate(DEMO_WEEKS):
        n = 0
        for p, pr in enumerate(PROMPTS):
            for a, asn in enumerate(DEMO_AS):
                if w == 0 and n >= 10:
                    continue
                n += 1
                key = (p * 7 + a * 3 + w * 5 + 3) % 10
                branded = pr[4] == 'Yes'
                men = branded or key < MENTION_T[w]
                k = (p + a + w) % 3
                pick = [(p + a + w) % 5 != 0, (p * 2 + a + w) % 3 != 0, (p + 2 * a + w) % 4 == 0 or (p + w) % 3 == 0]
                names = [rv[(k + i) % 3] for i in range(3) if pick[(k + i) % 3]] or [rv[0]]
                if men:
                    pos = 0 if key < 2 else (1 if key < 4 else min(2, len(names)))
                    names.insert(pos, 'Saffron Table')
                total = 3 + (p + a) % 5
                cited = 'Yes' if men and (key % 2 == 0 or a == 2) else 'No'
                rcited = min(total - (1 if cited == 'Yes' else 0), 1 + (p + w) % 3)
                tone = ('Positive' if key % 3 != 2 else 'Neutral') if men else 'Not mentioned'
                facts = 'Correct' if men else 'Not mentioned'
                claim = None
                sp = SPECIAL.get((w, pr[0], asn))
                if sp and men:
                    tone, facts, claim = sp
                rows.append((wk, pr[0], asn, 1, ', '.join(names), cited, total, rcited, tone, facts, claim, None))
    return rows


ROWS = demo_rows()
AL_IN = ['Week of (Monday)', 'Prompt ID', 'Assistant', 'Run', 'Brands named, in order', 'Your site cited?', 'Sources cited in total',
         'Rival sites cited', 'Tone about you', 'Facts about you', 'Wrong or odd claim', 'Notes']
AL_FH = ['Prompt', 'Prompt weight', 'Mentioned?', 'Position', 'Rivals named', 'First named', 'Answer Score (0 to 100)', 'Weighted score',
         'Issue', 'Issue key', 'Data check']
AL_HEAD = AL_IN + AL_FH
AC = {h: L(i + 1) for i, h in enumerate(AL_HEAD)}
AL_F = tuple(range(len(AL_IN) + 1, len(AL_HEAD) + 1))
PS_IN = ['Prompt ID', 'Prompt (as a real person would type it)', 'Topic', 'Funnel stage', 'Names your brand?', 'Weight (1 to 3)', 'Page that should answer it']
PS_FH = ['Answers logged', 'Answers this week', 'Mention rate this week', 'Score this week', 'Score last week', 'Change', 'Open issues (2 weeks)', 'Next action']
PS_HEAD = PS_IN + PS_FH
PC = {h: L(i + 1) for i, h in enumerate(PS_HEAD)}
PS_F = tuple(range(len(PS_IN) + 1, len(PS_HEAD) + 1))


def rng(sheet, c, first, last):
    return f'{sheet}!${c}${first}:${c}${last}'


def al(h):
    return rng(ALS, AC.get(h, h), AL_FIRST, AL_LAST)


def ps(h):
    return rng(PSS, PC.get(h, h), PS_FIRST, PS_LAST)


def idx_formula(wk, extra=''):
    """Weighted AI Visibility Index for a week (and optional extra SUMIFS criteria)."""
    return f'SUMIFS({al("Weighted score")},{al("A")},{wk}{extra})/SUMIFS({al("Prompt weight")},{al("A")},{wk}{extra})'


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your brand, rules, score weights, rivals and lists. Change a blue value and every score updates.')
    for c, w in zip('ABCDEFGHIJKLM', [62, 18, 3, 34, 9, 3, 3, 30, 22, 60, 20, 16, 12]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['B9'] = '=B8-WEEKDAY(B8,2)+1'
    ws['B9'].fill, ws['B9'].font = K.FORMULA_FILL, K.f(10, True)
    ws['A18'] = ('Answer Score = named weight when your brand is in the answer + position weight x position points + citation weight when your '
                 'site is a cited source + tone weight x tone points, then multiplied by the facts factor (1 when correct, less when wrong). The '
                 'AI Visibility Index for a week is the average Answer Score weighted by prompt weight. Every weight, point, factor and threshold '
                 'here is an assumption of this kit for you to change. No AI company publishes a visibility score. Because AI answers change from '
                 'run to run, judge the trend over many answers, never a single answer.')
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

    def head(r, col, text):
        ws.cell(row=r, column=col, value=text).font = K.f(10, True, K.DEEP)

    head(3, 4, 'ANSWER SCORE WEIGHTS (add up to 100)')
    for i, (n, w) in enumerate(WEIGHTS):
        cell(5 + i, 4, n)
        cell(5 + i, 5, w, True, '0')
    ws['D9'], ws['E9'] = 'Total', '=SUM(E5:E8)'
    ws['E9'].fill, ws['E9'].font = K.FORMULA_FILL, K.f(10, True)
    head(11, 4, 'POSITION POINTS (share of the position weight)')
    for i, (n, v) in enumerate(POS):
        cell(13 + i, 4, n)
        cell(13 + i, 5, v, True, '0.00')
    head(17, 4, 'TONE POINTS')
    for i, (n, v) in enumerate(TONES):
        cell(19 + i, 4, n)
        cell(19 + i, 5, v, True, '0.00')
    head(24, 4, 'FACTS FACTOR (the score is multiplied by it)')
    for i, (n, v) in enumerate(FACTS):
        cell(26 + i, 4, n)
        cell(26 + i, 5, v, True, '0.00')
    head(3, 8, 'RIVALS (names as they appear in answers)')
    ws['H4'], ws['I4'] = 'Rival', 'Domain'
    for i, (n, d_) in enumerate(RIVALS):
        cell(5 + i, 8, n, True)
        cell(5 + i, 9, d_)
    head(IS_F - 2, 8, 'ISSUES, PRIORITY AND WHAT TO DO')
    for j, h in enumerate(['Issue', 'Priority', 'What to do']):
        ws.cell(row=IS_F - 1, column=8 + j, value=h).font = K.f(9, True, '555555')
    for i, (n, p, w) in enumerate(ISSUES):
        cell(IS_F + i, 8, n)
        cell(IS_F + i, 9, p, True, '0')
        cell(IS_F + i, 10, w)
        ws.row_dimensions[IS_F + i].height = 30
    head(3, 11, 'LISTS (used by the dropdowns)')
    for col, h, vals, n in (('K', 'Assistants', ASSISTANTS, 10), ('L', 'Prompt topics', TOPICS, 8), ('M', 'Funnel stages', STAGES, 4)):
        ws[f'{col}4'] = h
        ws[f'{col}4'].font = K.f(9, True, '555555')
        for i in range(n):
            cc = ws[f'{col}{5 + i}']
            cc.value = vals[i] if i < len(vals) else None
            cc.fill, cc.border, cc.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def prompt_sheet(wb):
    ws = wb.create_sheet('Prompt Set')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Prompt set', f'The fixed set of prompts you track every week. Rows 5 to {4 + len(PROMPTS)} are DEMO rows (illustrative). 100 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Keep the set stable so weeks compare. Write prompts the way customers ask, mostly without your brand name. Weight 3 = a prompt '
                'close to a sale. The grey columns read this week\'s results from the Answer Log.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, PS_HEAD, formula_cols=PS_F, widths=[8, 44, 15, 11, 10, 9, 40, 9, 9, 10, 9, 9, 8, 9, 40])
    wk = WEEK
    for r in range(PS_FIRST, PS_LAST + 1):
        i = r - PS_FIRST
        if i < len(PROMPTS):
            for col, v in enumerate(PROMPTS[i], 1):
                ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        pc, wc, sc, mc, ic = al('B'), al('A'), al('Answer Score (0 to 100)'), al('Mentioned?'), al('Issue')
        ws[f'H{r}'] = f'=IF({e},"",COUNTIF({pc},A{r}))'
        ws[f'I{r}'] = f'=IF({e},"",COUNTIFS({pc},A{r},{wc},{wk}))'
        ws[f'J{r}'] = f'=IF(OR({e},N(I{r})=0),"",COUNTIFS({pc},A{r},{wc},{wk},{mc},"Yes")/I{r})'
        ws[f'K{r}'] = f'=IF(OR({e},N(I{r})=0),"",ROUND(AVERAGEIFS({sc},{pc},A{r},{wc},{wk}),0))'
        ws[f'L{r}'] = f'=IF({e},"",IF(COUNTIFS({pc},A{r},{wc},{wk}-7)=0,"",ROUND(AVERAGEIFS({sc},{pc},A{r},{wc},{wk}-7),0)))'
        ws[f'M{r}'] = f'=IF(OR({e},K{r}="",L{r}=""),"",K{r}-L{r})'
        ws[f'N{r}'] = (f'=IF({e},"",COUNTIFS({pc},A{r},{wc},">="&({wk}-7),{ic},"Fix:*")+COUNTIFS({pc},A{r},{wc},">="&({wk}-7),{ic},"Negative*"))')
        ws[f'O{r}'] = (f'=IF({e},"",IF(N(I{r})=0,"Run it this week",IF(N(N{r})>0,"Fix the wrong fact or negative answer first",'
                       f'IF(AND(E{r}="No",N(J{r})=0),"Not visible: improve the page that should answer it",'
                       f'IF(AND(M{r}<>"",M{r}<=-{NOISE}),"Dropped: check what the answers now cite",'
                       f'IF(AND(M{r}<>"",M{r}>={NOISE}),"Rising: keep the page fresh","Keep tracking"))))))')
    K.style_body(ws, PS_FIRST, PS_LAST, len(PS_HEAD), formula_cols=PS_F, number_formats={6: '0', 8: '0', 9: '0', 10: '0%', 11: '0', 12: '0', 13: '+0;-0;0', 14: '0'},
                 wrap_cols=(2, 7, 15))
    K.dropdown(ws, f'C{PS_FIRST}:C{PS_LAST}', TP_R)
    K.dropdown(ws, f'D{PS_FIRST}:D{PS_LAST}', ST_R)
    K.dropdown(ws, f'E{PS_FIRST}:E{PS_LAST}', '"Yes,No"', 'Yes if the prompt contains your brand name. Track mostly No prompts.')
    K.dropdown(ws, f'F{PS_FIRST}:F{PS_LAST}', '"1,2,3"', '3 = close to a sale, 1 = early research.')
    ws.conditional_formatting.add(f'K{PS_FIRST}:K{PS_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=40, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    ws.conditional_formatting.add(f'O{PS_FIRST}:O{PS_LAST}', FormulaRule(formula=[f'OR(LEFT(O{PS_FIRST},3)="Fix",LEFT(O{PS_FIRST},3)="Not",LEFT(O{PS_FIRST},4)="Drop")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'O{PS_FIRST}:O{PS_LAST}', FormulaRule(formula=[f'LEFT(O{PS_FIRST},4)="Risi"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:O{PS_LAST}'
    return ws


def log_sheet(wb):
    ws = wb.create_sheet('Answer Log')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Answer log', f'One row per answer. Rows 5 to {4 + len(ROWS)} are DEMO rows for Saffron Table, a fictional meal kit brand (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Run each prompt in a fresh chat, logged out or in a private window, then paste every brand the answer names, in order, separated by '
                'commas. Mark whether your site is a cited source, the tone and whether the facts about you are right. The grey columns do the rest.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [11, 8, 16, 6, 42, 9, 9, 9, 12, 12, 30, 18, 32, 8, 10, 8, 8, 14, 10, 9, 30, 10, 30]
    K.header_row(ws, 4, AL_HEAD, formula_cols=AL_F, widths=widths)
    c = AC
    ab = f'{PSS}!$A${PS_FIRST}:$A${PS_LAST}'
    for r in range(AL_FIRST, AL_LAST + 1):
        i = r - AL_FIRST
        if i < len(ROWS):
            for col, v in enumerate(ROWS[i], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        pm = f'MATCH(B{r},{ab},0)'
        f = {}
        f['Prompt'] = f'=IF({e},"",IFERROR(INDEX({PSS}!$B${PS_FIRST}:$B${PS_LAST},{pm}),""))'
        f['Prompt weight'] = f'=IF({e},"",IFERROR(INDEX({PSS}!$F${PS_FIRST}:$F${PS_LAST},{pm})+0,1))'
        hit = f'OR(ISNUMBER(SEARCH({BRAND},E{r})),AND({ALT}<>"",ISNUMBER(SEARCH({ALT},E{r}))))'
        f['Mentioned?'] = f'=IF({e},"",IF({hit},"Yes","No"))'
        sp = f'IFERROR(SEARCH({BRAND},E{r}),SEARCH({ALT},E{r}))'
        f['Position'] = f'=IF(OR({e},{g("Mentioned?")}<>"Yes"),"",LEN(LEFT(E{r},{sp}))-LEN(SUBSTITUTE(LEFT(E{r},{sp}),",",""))+1)'
        f['Rivals named'] = '=IF({e},"",{x})'.format(e=e, x='+'.join(f'IF({rv}="",0,ISNUMBER(SEARCH({rv},E{r}))*1)' for rv in RV))
        f['First named'] = f'=IF(OR({e},TRIM(E{r})=""),"",TRIM(LEFT(E{r},FIND(",",E{r}&",")-1)))'
        mn = f'({g("Mentioned?")}="Yes")'
        po = g('Position')
        posp = f'IF({po}="",0,IF({po}=1,{P1},IF({po}<=3,{P23},{P4})))'
        tone = f'IFERROR(INDEX({TN_V},MATCH(I{r},{TN_N},0)),0)'
        fact = f'IFERROR(INDEX({FC_V},MATCH(J{r},{FC_N},0)),1)'
        f['Answer Score (0 to 100)'] = (f'=IF({e},"",ROUND(({W_M}*{mn}+{W_P}*{posp}+{W_C}*(F{r}="Yes")+{W_S}*IF({mn},{tone},0))*IF({mn},{fact},1),0))')
        f['Weighted score'] = f'=IF({e},"",{g("Answer Score (0 to 100)")}*{g("Prompt weight")})'
        f['Issue'] = (f'=IF({e},"",IF(AND({mn},OR(J{r}="Wrong",J{r}="Partly wrong")),"Fix: wrong fact",IF(AND({mn},I{r}="Negative"),"Negative tone",'
                      f'IF(AND(NOT({mn}),N({g("Rivals named")})>0),"Missing: rivals named, you are not",IF(AND({mn},F{r}<>"Yes"),"Named but not cited","OK")))))')
        iss = g('Issue')
        f['Issue key'] = (f'=IF(OR({e},{iss}="OK",{iss}="",A{r}<{WEEK}-7),"",(5-IFERROR(INDEX({IS_P},MATCH({iss},{IS_N},0)),4))*1000000'
                          f'+{g("Prompt weight")}*10000+(10000-ROW()))')
        f['Data check'] = (f'=IF({e},"",IF(ISERROR({pm}),"Prompt ID not on the Prompt Set",IF(ISERROR(MATCH(C{r},{AS_R},0)),"Assistant not on Settings",'
                           f'IF(WEEKDAY(A{r},2)<>1,"Use the Monday of the week",IF(A{r}>{DATE},"Week is after Today on Settings",'
                           f'IF(COUNTIFS({al("A")},A{r},{al("B")},B{r},{al("C")},C{r},{al("D")},D{r})>1,"Same week, prompt, assistant and run twice",'
                           f'IF(AND({mn},I{r}="Not mentioned"),"Brand is named: choose the tone",IF(AND(NOT({mn}),I{r}<>"Not mentioned",I{r}<>""),"Brand not found in the list: check the spelling",'
                           f'IF(AND(F{r}="Yes",N(G{r})=0),"Add the number of sources",IF(N(H{r})>N(G{r}),"More rival sources than sources in total","OK"))))))))))')
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: AL_HEAD.index(h) + 1
    nf = {1: 'dd mmm yyyy', 4: '0', 7: '0', 8: '0', idx('Prompt weight'): '0', idx('Position'): '0', idx('Rivals named'): '0',
          idx('Answer Score (0 to 100)'): '0', idx('Weighted score'): '0', idx('Issue key'): '0'}
    K.style_body(ws, AL_FIRST, AL_LAST, len(AL_HEAD), formula_cols=AL_F, number_formats=nf, wrap_cols=(5, 11, 12, idx('Prompt'), idx('Issue'), idx('Data check')))
    K.dropdown(ws, f'B{AL_FIRST}:B{AL_LAST}', ab, 'Prompt IDs from the Prompt Set.')
    K.dropdown(ws, f'C{AL_FIRST}:C{AL_LAST}', AS_R)
    K.whole_number(ws, f'D{AL_FIRST}:D{AL_LAST}', 1, 20, 'Run number within the week: 1, 2, 3 and so on.')
    K.dropdown(ws, f'F{AL_FIRST}:F{AL_LAST}', '"Yes,No"', 'Yes if a link or source card in the answer points to your domain.')
    K.dropdown(ws, f'I{AL_FIRST}:I{AL_LAST}', TN_N)
    K.dropdown(ws, f'J{AL_FIRST}:J{AL_LAST}', FC_N, 'Check prices, plans, areas and claims against your own site.')
    sc = AC['Answer Score (0 to 100)']
    ws.conditional_formatting.add(f'{sc}{AL_FIRST}:{sc}{AL_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='F8D7D3', mid_type='num', mid_value=40, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    mc = AC['Mentioned?']
    ws.conditional_formatting.add(f'{mc}{AL_FIRST}:{mc}{AL_LAST}', CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ic = AC['Issue']
    for start, fill, fc_ in (('Fix:', 'F8D7D3', '9B2C1F'), ('Nega', 'F8D7D3', '9B2C1F'), ('Miss', 'FCE5CD', '9B2C1F'), ('Name', 'FFF4CC', '1F1F1F')):
        ws.conditional_formatting.add(f'{ic}{AL_FIRST}:{ic}{AL_LAST}', FormulaRule(formula=[f'LEFT({ic}{AL_FIRST},4)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    dc = AC['Data check']
    ws.conditional_formatting.add(f'{dc}{AL_FIRST}:{dc}{AL_LAST}', FormulaRule(formula=[f'AND({dc}{AL_FIRST}<>"",{dc}{AL_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'D5'
    ws.auto_filter.ref = f'A4:{AC["Data check"]}{AL_LAST}'
    return ws


SC_HEAD = ['Week of', 'Answers', 'Reliable?', 'AI Visibility Index', 'Level', 'Change', 'Change status', 'Mention rate', 'Citation rate',
           'Named first rate', 'Share of voice', 'Negative answers', 'Wrong facts']


def score_sheet(wb):
    ws = wb.create_sheet('Weekly Scorecard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Weekly scorecard', 'Twelve weeks ending this week (Settings). Everything calculates from the Answer Log. Nothing to type.')
    K.header_row(ws, 4, SC_HEAD + [f'Answers naming {r[0]}' for r in RIVALS], formula_cols=tuple(range(1, len(SC_HEAD) + 4)),
                 widths=[12, 9, 11, 11, 9, 8, 30, 9, 9, 9, 9, 9, 8, 12, 12, 12])
    wc, mc, cc, pc, ic, ec = al('A'), al('Mentioned?'), al('F'), al('Position'), al('Issue'), al('E')
    for i in range(WK_N):
        r = WK_FIRST + i
        ws[f'A{r}'] = f'={WEEK}-7*({WK_N - 1 - i})'
        ws[f'B{r}'] = f'=COUNTIF({wc},A{r})'
        ws[f'C{r}'] = f'=IF(B{r}=0,"",IF(B{r}>={MINANS},"Yes","Too few"))'
        ws[f'D{r}'] = f'=IF(B{r}=0,"",ROUND({idx_formula(f"A{r}")},1))'
        ws[f'E{r}'] = f'=IF(D{r}="","",IF(D{r}>={T_LEAD},"Leader",IF(D{r}>={T_VIS},"Visible","Weak")))'
        ws[f'F{r}'] = f'=IF(OR(D{r}="",{"TRUE" if i == 0 else f"D{r - 1}=" + chr(34) + chr(34)}),"",ROUND(D{r}-{"0" if i == 0 else f"D{r - 1}"},1))'
        ws[f'G{r}'] = (f'=IF(D{r}="","No answers logged",IF({"TRUE" if i == 0 else f"D{r - 1}=" + chr(34) + chr(34)},"First week of data",'
                       f'IF(OR(C{r}<>"Yes",{"TRUE" if i == 0 else f"C{r - 1}<>" + chr(34) + "Yes" + chr(34)}),"Too few answers to judge",'
                       f'IF(ABS(F{r})<{NOISE},"Within normal noise",IF(F{r}>0,"Real rise","Real drop")))))')
        ws[f'H{r}'] = f'=IF(B{r}=0,"",COUNTIFS({wc},A{r},{mc},"Yes")/B{r})'
        ws[f'I{r}'] = f'=IF(B{r}=0,"",COUNTIFS({wc},A{r},{cc},"Yes")/B{r})'
        ws[f'J{r}'] = f'=IF(B{r}=0,"",COUNTIFS({wc},A{r},{pc},1)/B{r})'
        riv = '+'.join(f'{L(14 + k)}{r}' for k in range(3))
        ws[f'K{r}'] = f'=IF(B{r}=0,"",IFERROR(COUNTIFS({wc},A{r},{mc},"Yes")/(COUNTIFS({wc},A{r},{mc},"Yes")+{riv}),""))'
        ws[f'L{r}'] = f'=COUNTIFS({wc},A{r},{ic},"Negative*")'
        ws[f'M{r}'] = f'=COUNTIFS({wc},A{r},{ic},"Fix:*")'
        for k in range(3):
            ws[f'{L(14 + k)}{r}'] = f'=IF({RV[k]}="",0,COUNTIFS({wc},A{r},{ec},"*"&{RV[k]}&"*"))'
    last = WK_FIRST + WK_N - 1
    K.style_body(ws, WK_FIRST, last, len(SC_HEAD) + 3, formula_cols=tuple(range(1, len(SC_HEAD) + 4)),
                 number_formats={1: 'dd mmm yyyy', 2: '0', 4: '0.0', 6: '+0.0;-0.0;0.0', 8: '0%', 9: '0%', 10: '0%', 11: '0%', 12: '0', 13: '0', 14: '0', 15: '0', 16: '0'},
                 wrap_cols=(7,))
    for k in range(3):
        ws.cell(row=4, column=14 + k, value=f'="Answers naming "&{RV[k]}')
    t = f'G{WK_FIRST}:G{last}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Real rise"'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Real drop"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'D{WK_FIRST}:D{last}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='num', end_value=100, end_color='8BC34A'))
    for v, fill in (('Leader', 'B7E4A0'), ('Visible', 'FFF4CC'), ('Weak', 'F8D7D3')):
        ws.conditional_formatting.add(f'E{WK_FIRST}:E{last}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=fill)))
    ws[f'A{last + 2}'] = ('Share of voice = answers naming you / (answers naming you + answers naming each rival). A change is "real" only when both weeks '
                         'are reliable and the index moved at least the points set on Settings. Both are kit rules, not industry standards.')
    ws[f'A{last + 2}'].font = K.f(9, False, '777777', True)
    ws.freeze_panes = 'B5'
    return ws


TR_IN = ['ChatGPT sessions', 'Perplexity sessions', 'Gemini sessions', 'Copilot sessions', 'Other AI sessions', 'Key events from AI sessions',
         'Search Console AI impressions', 'Search Console AI clicks', 'Bing AI citations']
TRAFFIC = [
    # 12 weeks; only the last 5 filled in the demo (illustrative)
    None, None, None, None, None, None, None,
    (118, 34, 9, 6, 3, 7, 4200, 61, 210),
    (126, 38, 11, 7, 2, 8, 4500, 66, 228),
    (141, 41, 12, 6, 4, 10, 4900, 74, 245),
    (139, 47, 14, 8, 4, 11, 5600, 80, 262),
    (162, 55, 15, 9, 5, 13, 6100, 93, 290),
]


def traffic_sheet(wb):
    ws = wb.create_sheet('AI Traffic')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'AI traffic', 'One row per week, the same weeks as the Scorecard. Type the numbers from GA4, Search Console and Bing Webmaster Tools.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Demo numbers for the last 5 weeks are illustrative. In GA4, group sessions by session source (chatgpt.com, perplexity.ai, '
                'gemini.google.com, copilot.microsoft.com). Search Console: Generative AI performance report. Bing: AI Performance report.')
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['Week of'] + TR_IN + ['Total AI sessions', 'Change in sessions', 'Key event rate', 'Search Console AI CTR', 'AI Visibility Index', 'Reading']
    fcols = (1, 11, 12, 13, 14, 15, 16)
    K.header_row(ws, 4, head, formula_cols=fcols, widths=[12, 10, 10, 10, 10, 10, 11, 12, 11, 10, 10, 10, 9, 10, 10, 50])
    for i in range(WK_N):
        r = WK_FIRST + i
        ws[f'A{r}'] = f'={WKS}!A{r}'
        if TRAFFIC[i]:
            for k, v in enumerate(TRAFFIC[i]):
                ws.cell(row=r, column=2 + k, value=v)
        ws[f'K{r}'] = f'=IF(COUNT(B{r}:F{r})=0,"",SUM(B{r}:F{r}))'
        ws[f'L{r}'] = '=""' if i == 0 else f'=IF(OR(K{r}="",K{r - 1}="",N(K{r - 1})=0),"",K{r}/K{r - 1}-1)'
        ws[f'M{r}'] = f'=IF(OR(K{r}="",N(K{r})=0),"",N(G{r})/K{r})'
        ws[f'N{r}'] = f'=IF(N(H{r})=0,"",N(I{r})/H{r})'
        ws[f'O{r}'] = f'={WKS}!D{r}'
        st = f'{WKS}!G{r}'
        ws[f'P{r}'] = (f'=IF(K{r}="","",IF(L{r}="","First week of traffic data",IF(AND({st}="Real rise",L{r}>0),"Visibility and visits both up",'
                       f'IF({st}="Real rise","Seen more, visited less: give people a reason to click",IF(AND({st}="Real drop",L{r}>0),'
                       f'"Visits up while visibility fell: check which assistants and pages send them",IF({st}="Real drop","Both down: start with the Action Plan",'
                       f'"No clear change in visibility"))))))')
    last = WK_FIRST + WK_N - 1
    K.style_body(ws, WK_FIRST, last, len(head), formula_cols=fcols,
                 number_formats={1: 'dd mmm yyyy', 8: '#,##0', 11: '#,##0', 12: '+0%;-0%;0%', 13: '0.0%', 14: '0.0%', 15: '0.0'}, wrap_cols=(16,))
    ws.conditional_formatting.add(f'P{WK_FIRST}:P{last}', FormulaRule(formula=[f'LEFT(P{WK_FIRST},4)="Both"'], fill=PatternFill('solid', fgColor='F8D7D3')))
    ws.conditional_formatting.add(f'P{WK_FIRST}:P{last}', FormulaRule(formula=[f'LEFT(P{WK_FIRST},10)="Visibility"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.freeze_panes = 'B5'
    return ws


def action_sheet(wb):
    ws = wb.create_sheet('Action Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Action plan', 'Issues from this week and last week, sorted by priority and prompt weight. It re-sorts itself as you log answers.')
    head = ['#', 'Priority', 'Issue', 'Week of', 'Prompt ID', 'Prompt', 'Assistant', 'Detail', 'What to do']
    K.header_row(ws, 5, head, formula_cols=tuple(range(1, 10)), widths=[5, 8, 26, 11, 8, 34, 15, 30, 70])
    keys = al('Issue key')
    for k in range(1, AP_N + 1):
        r = AP_FIRST + k - 1
        m = f'MATCH(LARGE({keys},{k}),{keys},0)'
        ws[f'A{r}'] = f'=IF(COUNT({keys})<{k},"",{k})'
        ws[f'C{r}'] = f'=IF($A{r}="","",INDEX({al("Issue")},{m}))'
        ws[f'B{r}'] = f'=IF($A{r}="","",IFERROR(INDEX({IS_P},MATCH(C{r},{IS_N},0)),""))'
        for col, h in (('D', 'A'), ('E', 'B'), ('F', 'Prompt'), ('G', 'C')):
            ws[f'{col}{r}'] = f'=IF($A{r}="","",INDEX({al(h)},{m}))'
        ws[f'H{r}'] = (f'=IF($A{r}="","",IF(INDEX({al("K")},{m})<>"",INDEX({al("K")},{m}),IF(LEFT(C{r},4)="Miss","Named first: "&INDEX({al("First named")},{m}),'
                       f'"Sources cited: "&INDEX({al("G")},{m}))))')
        ws[f'I{r}'] = f'=IF($A{r}="","",IFERROR(INDEX({IS_W},MATCH(C{r},{IS_N},0)),""))'
    K.style_body(ws, AP_FIRST, AP_FIRST + AP_N - 1, len(head), formula_cols=tuple(range(1, 10)), number_formats={1: '0', 2: '0', 4: 'dd mmm yyyy'}, wrap_cols=(3, 6, 8, 9))
    t = f'B{AP_FIRST}:B{AP_FIRST + AP_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['1'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['2'], fill=PatternFill('solid', fgColor='FCE5CD'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['3'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws.cell(row=FT_FIRST - 2, column=1, value='FIX TRACKER (type here: what you changed and when; the retest date and status work themselves out)').font = K.f(10, True, K.DEEP)
    fhead = ['#', 'Prompt ID', 'Issue', 'What you changed', 'Owner', 'Fixed on', 'Retest on', 'Result after retest', 'Status']
    K.header_row(ws, FT_FIRST - 1, fhead, formula_cols=(7, 9))
    demo = [
        ('P02', 'Fix: wrong fact', 'Updated the price on the pricing page and asked a review site to correct its old price', 'Meera', datetime.date(2026, 11, 20), 'Fixed'),
        ('P06', 'Negative tone', 'Published a delivery promise page and replied to the delivery complaints on two review sites', 'Arjun', datetime.date(2026, 12, 1), None),
    ]
    for i in range(FT_N):
        r = FT_FIRST + i
        ws[f'A{r}'] = i + 1
        if i < len(demo):
            for col, v in zip('BCDEFH', demo[i]):
                if v is not None:
                    ws[f'{col}{r}'] = v
        ws[f'G{r}'] = f'=IF(F{r}="","",F{r}+{RETEST})'
        ws[f'I{r}'] = (f'=IF(B{r}="","",IF(F{r}="","Not fixed yet",IF(H{r}="Fixed","Done",IF(H{r}="Not yet","Try another fix",'
                       f'IF(G{r}<={DATE},"Retest now","Wait until "&TEXT(G{r},"dd mmm yyyy"))))))')
    K.style_body(ws, FT_FIRST, FT_FIRST + FT_N - 1, len(fhead), formula_cols=(7, 9), number_formats={1: '0', 6: 'dd mmm yyyy', 7: 'dd mmm yyyy'}, wrap_cols=(3, 4, 9))
    K.dropdown(ws, f'C{FT_FIRST}:C{FT_FIRST + FT_N - 1}', IS_N)
    K.dropdown(ws, f'H{FT_FIRST}:H{FT_FIRST + FT_N - 1}', '"Fixed,Not yet"')
    t = f'I{FT_FIRST}:I{FT_FIRST + FT_N - 1}'
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Done"'], fill=PatternFill('solid', fgColor='B7E4A0')))
    ws.conditional_formatting.add(t, CellIsRule(operator='equal', formula=['"Retest now"'], fill=PatternFill('solid', fgColor='FFF4CC'), font=Font(name=K.FONT, bold=True)))
    ws.freeze_panes = f'A{AP_FIRST}'
    return ws


def head_cells(ws, row, col, heads):
    for j, h in enumerate(heads):
        cell = ws.cell(row=row, column=col + j, value=h)
        cell.font, cell.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
        cell.alignment = Alignment(wrap_text=True, vertical='center')


AS_T = 5
SV_T = 17


def dashboard_sheet(wb):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'This week against last week. Everything calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [46, 14, 3, 20, 11, 11, 11, 11, 11, 3]):
        ws.column_dimensions[col].width = w
    tw, lw = f'{WKS}!$D${WK_FIRST + WK_N - 1}', f'{WKS}!$D${WK_FIRST + WK_N - 2}'
    lr = WK_FIRST + WK_N - 1
    kpis = [
        ('AI Visibility Index this week', f'={tw}', '0.0'),
        ('AI Visibility Index last week', f'={lw}', '0.0'),
        ('Change', f'={WKS}!$F${lr}', '+0.0;-0.0;0.0'),
        ('Change status', f'={WKS}!$G${lr}', '@'),
        ('Level', f'={WKS}!$E${lr}', '@'),
        ('Answers logged this week', f'={WKS}!$B${lr}', '0'),
        ('Mention rate this week', f'={WKS}!$H${lr}', '0%'),
        ('Citation rate this week', f'={WKS}!$I${lr}', '0%'),
        ('Named first rate this week', f'={WKS}!$J${lr}', '0%'),
        ('Share of voice this week', f'={WKS}!$K${lr}', '0%'),
        ('Wrong facts in the last 2 weeks', f'=COUNTIFS({al("A")},">="&({WEEK}-7),{al("Issue")},"Fix:*")', '0'),
        ('Negative answers in the last 2 weeks', f'=COUNTIFS({al("A")},">="&({WEEK}-7),{al("Issue")},"Negative*")', '0'),
        ('Open items on the Action Plan', f'=COUNT({APS}!$A${AP_FIRST}:$A${AP_FIRST + AP_N - 1})', '0'),
        ('AI sessions this week (GA4)', f"='AI Traffic'!$K${lr}", '#,##0'),
        ('Search Console AI clicks this week', f"='AI Traffic'!$I${lr}", '#,##0'),
        ('Best assistant this week', f'=IFERROR(INDEX($D${AS_T + 1}:$D${AS_T + len(ASSISTANTS)},MATCH(MAX($E${AS_T + 1}:$E${AS_T + len(ASSISTANTS)}),$E${AS_T + 1}:$E${AS_T + len(ASSISTANTS)},0)),"")', '@'),
        ('Data checks to fix', f'=COUNTIFS({al("A")},"<>",{al("Data check")},"<>OK")', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right', wrap_text=True)
    ws['D4'] = 'BY ASSISTANT'
    ws['D4'].font = K.f(10, True, K.DEEP)
    head_cells(ws, AS_T, 4, ['Assistant', 'Index this week', 'Index last week', 'Answers this week', 'Mention rate', 'Citation rate'])
    ws.row_dimensions[AS_T].height = 30
    wc, ac = al('A'), al('C')
    for i in range(len(ASSISTANTS)):
        r = AS_T + 1 + i
        ws.cell(row=r, column=4, value=f'={S}!K{5 + i}')
        ex = f',{ac},D{r}'
        ws.cell(row=r, column=5, value=f'=IF(COUNTIFS({wc},{WEEK},{ac},D{r})=0,"",ROUND({idx_formula(WEEK, ex)},1))')
        ws.cell(row=r, column=6, value=f'=IF(COUNTIFS({wc},{WEEK}-7,{ac},D{r})=0,"",ROUND({idx_formula(f"({WEEK}-7)", ex)},1))')
        ws.cell(row=r, column=7, value=f'=COUNTIFS({wc},{WEEK},{ac},D{r})')
        ws.cell(row=r, column=8, value=f'=IF(G{r}=0,"",COUNTIFS({wc},{WEEK},{ac},D{r},{al("Mentioned?")},"Yes")/G{r})')
        ws.cell(row=r, column=9, value=f'=IF(G{r}=0,"",COUNTIFS({wc},{WEEK},{ac},D{r},{al("F")},"Yes")/G{r})')
        for cc in range(4, 10):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
            cell.number_format = {5: '0.0', 6: '0.0', 7: '0', 8: '0%', 9: '0%'}.get(cc, 'General')
    ws.cell(row=SV_T - 1, column=4, value='SHARE OF VOICE THIS WEEK').font = K.f(10, True, K.DEEP)
    head_cells(ws, SV_T, 4, ['Brand', 'Answers naming it', 'Share'])
    names = [f'={BRAND}'] + [f'={rv}' for rv in RV]
    for i, nm in enumerate(names):
        r = SV_T + 1 + i
        ws.cell(row=r, column=4, value=nm)
        if i == 0:
            ws.cell(row=r, column=5, value=f'=COUNTIFS({wc},{WEEK},{al("Mentioned?")},"Yes")')
        else:
            ws.cell(row=r, column=5, value=f'=IF(D{r}="",0,COUNTIFS({wc},{WEEK},{al("E")},"*"&D{r}&"*"))')
        ws.cell(row=r, column=6, value=f'=IF(SUM($E${SV_T + 1}:$E${SV_T + 4})=0,"",E{r}/SUM($E${SV_T + 1}:$E${SV_T + 4}))').number_format = '0%'
        for cc in range(4, 7):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 4)
    ws.cell(row=SV_T + 6, column=4, value='INDEX BY WEEK (for the chart)').font = K.f(10, True, K.DEEP)
    head_cells(ws, SV_T + 7, 4, ['Week of', 'Index'])
    for i in range(WK_N):
        r = SV_T + 8 + i
        ws.cell(row=r, column=4, value=f'={WKS}!A{WK_FIRST + i}').number_format = 'dd mmm'
        ws.cell(row=r, column=5, value=f'=N({WKS}!D{WK_FIRST + i})').number_format = '0.0'
        for cc in (4, 5):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10)
    ch = BarChart()
    ch.type = 'col'
    ch.title = 'AI Visibility Index by week'
    ch.add_data(Reference(ws, min_col=5, min_row=SV_T + 8, max_row=SV_T + 7 + WK_N), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=4, min_row=SV_T + 8, max_row=SV_T + 7 + WK_N))
    ch.legend = None
    ch.height, ch.width = 7.5, 17
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.roundedCorners = False
    ch.series[0].graphicalProperties.solidFill = K.GREEN
    ws.add_chart(ch, 'K4')
    ch2 = BarChart()
    ch2.type = 'bar'
    ch2.title = 'Share of voice this week (answers naming each brand)'
    ch2.add_data(Reference(ws, min_col=5, min_row=SV_T + 1, max_row=SV_T + 4), titles_from_data=False)
    ch2.set_categories(Reference(ws, min_col=4, min_row=SV_T + 1, max_row=SV_T + 4))
    ch2.legend = None
    ch2.height, ch2.width = 7, 17
    ch2.x_axis.delete = False
    ch2.y_axis.delete = False
    ch2.x_axis.scaling.orientation = 'maxMin'
    ch2.roundedCorners = False
    ch2.series[0].graphicalProperties.solidFill = K.DEEP
    ws.add_chart(ch2, 'K20')
    return ws


def build(path, asset, url):
    wb = K.new_book()
    prompt_sheet(wb)
    log_sheet(wb)
    score_sheet(wb)
    traffic_sheet(wb)
    action_sheet(wb)
    dashboard_sheet(wb)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'Saffron Table, DinnerDrop, HerbCrate, FreshFork, every .example URL, answer, score, session count and click count in the demo '
                      'are fictional and illustrative.', ''),
        ('Why many answers', 'SparkToro and Gumshoe.ai (January 2026): 600 volunteers, 12 prompts, 2,961 runs in ChatGPT, Claude and Google\'s AI. Less '
                             'than a 1 in 100 chance that ChatGPT or Google\'s AI gives the same list of brands in two answers, but SparkToro calls '
                             'visibility percent across many runs a reasonable metric.',
         'https://sparktoro.com/blog/new-research-ais-are-highly-inconsistent-when-recommending-brands-or-products-marketers-should-take-care-when-tracking-ai-visibility/'),
        ('Platform data', 'Search Console\'s generative AI performance report shows AI Overviews and AI Mode impressions and, since 1 December 2026, clicks '
                          'and CTR. Bing\'s AI Performance report shows citations in Copilot and Bing AI summaries. ChatGPT adds utm_source=chatgpt.com '
                          'to referral links.', 'https://support.google.com/webmasters/answer/16984139'),
        ('Assumptions', 'The Answer Score weights, position and tone points, facts factors, the 20 answer reliability rule, the 5 point noise rule, the '
                        'Leader and Visible levels, the issue priorities and the 14 day retest are assumptions of this kit. Tune them on Settings.', ''),
    ])
    K.start_here(
        wb, 'AI Search Visibility Kit',
        [
            'This workbook measures how often AI assistants name and cite your brand, week after week: one AI Visibility Index, share of voice '
            'against your rivals, citation and accuracy checks, and your AI traffic next to it, with a clear rule for when a change is real.',
            f'A worked demo for a fictional meal kit brand ({len(PROMPTS)} prompts, 3 assistants, {len(ROWS)} logged answers over 5 weeks, 5 weeks of '
            'traffic) shows every score, rate and status working. Replace it with your own prompts and answers.',
        ],
        [
            ('Prompt Set', 'The fixed prompts you track, 100 rows ready, with this week\'s answers, mention rate, score, change and next action.'),
            ('Answer Log', 'One row per answer, 500 rows ready. Mentioned, position, rivals named, first named, Answer Score, issue and a data check.'),
            ('Weekly Scorecard', 'Twelve weeks of the AI Visibility Index, rates, share of voice and whether each change is real or noise.'),
            ('AI Traffic', 'Weekly AI sessions, key events, Search Console AI clicks and Bing AI citations, read against the index.'),
            ('Action Plan', 'The top issues from the last 2 weeks, sorted by themselves, plus a fix tracker with retest dates.'),
            ('Dashboard', '17 key numbers, results by assistant, share of voice and two charts.'),
            ('Settings', 'Your brand, rivals, rules, Answer Score weights, points, facts factors, issue priorities and lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to build the prompt set, read answers, explain changes and report, including a 5 prompt chained workflow.'),
            ('Checklist', 'The weekly AI visibility routine as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab, then clear the yellow demo cells on the Prompt Set, Answer Log, AI Traffic and the fix tracker.',
            'On Settings, set your brand, other spelling, domain, Today, 3 rivals and how many runs you will do each week.',
            'Write 20 to 50 prompts on the Prompt Set the way customers ask them, mostly without your brand, and give each a weight.',
            'Each week, run every prompt in each assistant in a fresh chat and log one row per answer on the Answer Log.',
            'Add the week\'s AI sessions, Search Console AI clicks and Bing AI citations on AI Traffic.',
            'Read the Weekly Scorecard and Dashboard. Only act on changes marked Real rise or Real drop.',
            'Work the Action Plan from the top, log each fix in the fix tracker and retest on the date it shows.',
        ],
        url,
    )
    order = ['Start Here', 'Prompt Set', 'Answer Log', 'Weekly Scorecard', 'AI Traffic', 'Action Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Answer Log', 'header_row': 4, 'rows': 12,
           'cols': [2, 3, 5, len(AL_IN) + 3, len(AL_IN) + 4, len(AL_IN) + 7, len(AL_IN) + 9],
           'formula_idx': [3, 4, 5, 6]}


def table(wb, sheet, head, first, n, colmap):
    t = wb[sheet]
    return [{h: t[f'{colmap[h]}{first + i}'].value for h in head} for i in range(n)]


def summary(wb):
    for i, row in enumerate(table(wb, 'Answer Log', AL_HEAD, AL_FIRST, len(ROWS), AC)):
        wk = row['Week of (Monday)']
        print(i, wk.date() if hasattr(wk, 'date') else wk, row['Prompt ID'], row['Assistant'], '|', row['Brands named, in order'], '|', row['Your site cited?'],
              row['Tone about you'], row['Facts about you'], '|', row['Mentioned?'], row['Position'], row['Rivals named'], row['Answer Score (0 to 100)'],
              row['Issue'], row['Data check'])
    p = wb['Prompt Set']
    for r in range(PS_FIRST, PS_FIRST + len(PROMPTS)):
        print([p.cell(row=r, column=c).value for c in (1, 8, 9, 10, 11, 12, 13, 14, 15)])
    s = wb['Weekly Scorecard']
    for r in range(WK_FIRST, WK_FIRST + WK_N):
        print([s.cell(row=r, column=c).value for c in range(1, 17)])
    t = wb['AI Traffic']
    for r in range(WK_FIRST + 7, WK_FIRST + WK_N):
        print([t.cell(row=r, column=c).value for c in (1, 11, 12, 13, 14, 15, 16)])
    a = wb['Action Plan']
    for r in range(AP_FIRST, AP_FIRST + 12):
        print([a.cell(row=r, column=c).value for c in (1, 2, 3, 4, 5, 7, 8)])
    print([[a.cell(row=r, column=c).value for c in (2, 3, 6, 7, 9)] for r in (FT_FIRST, FT_FIRST + 1)])
    d = wb['Dashboard']
    print({d.cell(row=r, column=1).value: d.cell(row=r, column=2).value for r in range(5, 22)})
    print([[d.cell(row=r, column=c).value for c in range(4, 10)] for r in range(AS_T + 1, AS_T + 1 + len(ASSISTANTS))])
    print([[d.cell(row=r, column=c).value for c in range(4, 7)] for r in range(SV_T + 1, SV_T + 5)])


def check(wb):
    """Assert the worked examples used in the guide."""
    rows = table(wb, 'Answer Log', AL_HEAD, AL_FIRST, len(ROWS), AC)
    for i, row in enumerate(rows):
        assert row['Data check'] == 'OK', (i, row['Data check'])
    wk = datetime.datetime(2026, 12, 7)
    v = {(r['Prompt ID'], r['Assistant']): r for r in rows if r['Week of (Monday)'] == wk}
    sc = 'Answer Score (0 to 100)'
    assert (v['P02', 'ChatGPT']['Position'], v['P02', 'ChatGPT'][sc], v['P02', 'ChatGPT']['Issue']) == (1, 100, 'OK'), v['P02', 'ChatGPT']
    assert (v['P02', 'Perplexity']['Position'], v['P02', 'Perplexity'][sc]) == (3, 92), v['P02', 'Perplexity']
    assert (v['P02', 'Google AI Mode']['Position'], v['P02', 'Google AI Mode'][sc], v['P02', 'Google AI Mode']['Issue']) == (2, 67, 'Named but not cited')
    r6 = v['P06', 'Google AI Mode']
    assert (r6['Position'], r6[sc], r6['Issue'], r6['Wrong or odd claim']) == (1, 34, 'Fix: wrong fact', 'Says there is no vegetarian plan'), r6
    r1 = v['P01', 'Perplexity']
    assert (r1['Mentioned?'], r1[sc], r1['Issue'], r1['First named'], r1['Rivals named']) == ('No', 0, 'Missing: rivals named, you are not', 'DinnerDrop', 2), r1
    s_ = wb['Weekly Scorecard']
    g = lambda r, c: s_.cell(row=r, column=c).value
    last = WK_FIRST + WK_N - 1
    assert (g(last, 2), g(last, 4), g(last, 5), g(last, 6), g(last, 7)) == (24, 65.6, 'Leader', 17.4, 'Real rise'), [g(last, c) for c in range(1, 14)]
    assert g(last - 1, 4) == 48.2 and g(last - 2, 4) == 46.7 and g(last - 2, 7) == 'Within normal noise' and g(last - 2, 6) == 3.5
    assert g(last - 3, 7) == 'Too few answers to judge' and g(last - 4, 2) == 10 and g(last - 4, 3) == 'Too few'
    assert abs(g(last, 8) - 19 / 24) < 1e-9 and abs(g(last, 9) - 0.5) < 1e-9 and abs(g(last, 10) - 0.25) < 1e-9 and abs(g(last, 11) - 19 / 66) < 1e-9
    assert (g(last, 14), g(last, 15), g(last, 16)) == (20, 16, 11)
    ps_ = wb['Prompt Set']
    pv = {ps_.cell(row=r, column=1).value: [ps_.cell(row=r, column=c).value for c in range(8, 16)] for r in range(PS_FIRST, PS_FIRST + len(PROMPTS))}
    assert pv['P02'][3:6] == [86, 33, 53] and pv['P02'][7] == 'Rising: keep the page fresh', pv['P02']
    assert pv['P08'][3:6] == [48, 64, -16] and pv['P08'][7] == 'Dropped: check what the answers now cite', pv['P08']
    assert pv['P06'][7] == 'Fix the wrong fact or negative answer first', pv['P06']
    t = wb['AI Traffic']
    assert t[f'K{last}'].value == 246 and t[f'K{last - 1}'].value == 212 and t[f'P{last}'].value == 'Visibility and visits both up'
    assert abs(t[f'N{last}'].value - 93 / 6100) < 1e-9 and abs(t[f'L{last}'].value - (246 / 212 - 1)) < 1e-9
    a = wb['Action Plan']
    assert [a.cell(row=AP_FIRST, column=c).value for c in (1, 2, 3, 5, 7, 8)] == [1, 1, 'Fix: wrong fact', 'P06', 'Google AI Mode', 'Says there is no vegetarian plan']
    assert a.cell(row=AP_FIRST + 1, column=2).value == 2 and a.cell(row=AP_FIRST + 1, column=5).value == 'P01'
    assert a[f'I{FT_FIRST}'].value == 'Done' and a[f'I{FT_FIRST + 1}'].value == 'Wait until 15 Dec 2026'
    d = wb['Dashboard']
    kk = {d.cell(row=r, column=1).value: d.cell(row=r, column=2).value for r in range(5, 22)}
    assert kk['Open items on the Action Plan'] == 26 and kk['Best assistant this week'] == 'ChatGPT' and kk['Data checks to fix'] == 0, kk
    asr = {d.cell(row=r, column=4).value: [d.cell(row=r, column=c).value for c in range(5, 10)] for r in range(AS_T + 1, AS_T + 1 + len(ASSISTANTS))}
    assert asr['ChatGPT'][:3] == [77.9, 33.6, 8], asr
    assert wb[S]['E9'].value == 100
    return rows
