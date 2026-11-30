"""Answer Engine Research Kit workbook (asset 20).

Question Bank: one row per question people ask (500 rows): cluster, question type, funnel stage, business value, what AI
answers show today, who they cite, your page and how well it answers. The sheet rolls up every sighting of the question:
sightings, source types, AI engine sightings, monthly searches, last seen, fan out sub questions and how many you cover,
then gives a demand score, a confidence check, the best answer format, an opportunity score, a status, a next action
and a priority.
Sightings Log: one row per time you saw the question somewhere (1,000 rows): Search Console, People also ask, AI Mode
follow ups, Perplexity related questions, ChatGPT and Gemini chats, Bing grounding queries, forums, sales calls.
Fan-out Map: the sub questions answer engines explore around a main question, and whether your page covers each one.
Clusters: questions, sightings, gaps and the top question per topic cluster, plus sightings by source.
Answer Plan: the pages and sections to write, with hours, a weekly hours check and a before and after result.
Dashboard sums it all up.
"""
import datetime
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
import kitlib as K

QB_FIRST, QB_LAST = 5, 504      # Question Bank (500 rows)
SL_FIRST, SL_LAST = 5, 1004     # Sightings Log (1,000 rows)
FO_FIRST, FO_LAST = 5, 304      # Fan-out Map (300 rows)
AP_FIRST, AP_LAST = 5, 154      # Answer Plan (150 rows)
S = 'Settings'
QBS, SLS, FOS, APS, CLS = "'Question Bank'", "'Sightings Log'", "'Fan-out Map'", "'Answer Plan'", 'Clusters'

RULES = [
    ('Your website', 'treknest.example', '@'),
    ('Today (set it to the day you review the sheet)', datetime.date(2026, 11, 30), 'dd mmm yyyy'),
    ('Sightings needed before you trust the demand', 3, '0'),
    ('Sightings that earn full marks', 6, '0'),
    ('Different source types that earn full marks', 4, '0'),
    ('Monthly searches that earn full marks', 1000, '#,##0'),
    ('Words that make a question conversational', 8, '0'),
    ('Sub questions you must cover to count as covered', 0.6, '0%'),
    ('P1: work on it now when the score is at least', 65, '0'),
    ('P2: this month when at least', 45, '0'),
    ('P3: this quarter when at least (below = P4: later)', 25, '0'),
    ('Measure a published answer this many days later', 30, '0'),
    ('Writing hours available per week', 10, '0'),
    ('Check demand again after (days)', 90, '0'),
]
(SITE, DATE, MINSIG, FULLSIG, FULLVAR, FULLSRCH, CONV, FOCOV, P1, P2, P3, MEASURE, HOURS, STALE) = (f'{S}!$B${r}' for r in range(5, 5 + len(RULES)))
WEIGHTS = [('Demand: sightings', 20), ('Demand: different source types', 15), ('Demand: monthly searches', 15),
           ('Business value', 25), ('Answer gap on your site', 25)]
W_SIG, W_VAR, W_SRCH, W_VAL, W_GAP = (f'{S}!$E${r}' for r in range(6, 11))
QTYPES = [
    ('What is', 'A short, direct definition first, then the details and one example', 'What is a guided trek?'),
    ('How to', 'Numbered steps that each start with a verb, plus what you need before you start', 'How do I get fit for a trek?'),
    ('Best or which', 'Your selection criteria first, then an honest list that says who each option suits', 'Which trek is best for beginners?'),
    ('Compare', 'A comparison table, then a clear verdict for each type of reader', 'Kedarkantha vs Brahmatal'),
    ('Cost', 'A price table with what is included and the date you checked the prices', 'How much does a trek cost?'),
    ('Is it or should I', 'A direct yes, no or it depends in the first sentence, then the reasons', 'Is the trek difficult?'),
    ('Problem or policy', 'The likely situations and what happens in each, most common first', 'What if the trek is cancelled?'),
    ('When or how long', 'The direct answer (a month, a number of days) first, then what changes it', 'Best month for the trek?'),
    ('Local', 'Where you are, the area you serve and how to reach you, the same on every profile', 'Trek companies in Dehradun'),
]
QT_FIRST = 15
SOURCES = [
    ('Search Console query', 'Search', 'Real queries that already show your pages. Long queries are often full questions.'),
    ('People also ask', 'Search', 'Questions Google shows for a query. Good for sub questions.'),
    ('Google AI Mode follow up', 'AI engine', 'Follow up questions suggested or asked in AI Mode.'),
    ('Google AI Overview', 'AI engine', 'Questions that show an AI Overview, and what it covers.'),
    ('Perplexity related question', 'AI engine', 'Related questions Perplexity suggests under an answer.'),
    ('ChatGPT conversation', 'AI engine', 'Questions you, your team or customers ask ChatGPT, in their own words.'),
    ('Gemini conversation', 'AI engine', 'The same, in Gemini.'),
    ('Bing grounding query', 'AI engine', 'Phrases Copilot and Bing AI used to find content they cited (Bing Webmaster Tools, AI Performance).'),
    ('Reddit or forum', 'Community', 'Real questions in real words, often with the context behind them.'),
    ('YouTube comments', 'Community', 'Questions viewers ask under videos on your topic.'),
    ('Sales or support', 'Customers', 'Questions buyers ask your team before and after they buy.'),
    ('Keyword tool questions', 'Search', 'Question keywords with monthly search estimates.'),
]
SRC_FIRST = 28
SRC_RNG = f'{S}!$D${SRC_FIRST}:$E${SRC_FIRST + len(SOURCES) - 1}'
ACTIONS = [
    ('New page', 6, 'No page answers the question and it deserves its own page.'),
    ('New section on a page', 3, 'A page on the topic exists but skips this question or its sub questions.'),
    ('Rewrite the answer', 2, 'The page answers it, but not directly or not in the best format.'),
    ('Add FAQ', 1, 'A short, factual question that fits an existing page.'),
    ('Add a table', 2, 'Comparison, cost and when questions that a table answers best.'),
    ('Add a video', 8, 'How to questions where showing beats telling.'),
]
ACT_FIRST = 44
STATUSES = [
    ('Paused', 'Not active. Switch Active? to Yes to work on it again.'),
    ('No evidence yet', 'Look for this question in at least 3 places (Search Console, People also ask, AI follow ups, forums, sales calls) before you write.'),
    ('Weak evidence: look for more', 'Only a few sightings. Check more sources before you spend writing time on it.'),
    ('Gap: brand list question', 'Answers list companies and you have no page for it. Write an honest page and earn mentions on the sources the engines cite.'),
    ('Gap: no answer on your site', 'People ask it and you have no answer. Write one in the suggested format, with your own experience and data.'),
    ('Partial: expand the answer', 'Your page touches it. Put a direct answer first, add the missing sub questions and your proof.'),
    ('Covered: fill sub questions', 'You answer the main question but miss sub questions the engines explore. Add sections for them.'),
    ('Covered: keep it fresh', 'You answer it well. Check facts, prices and dates every quarter.'),
]
ST_FIRST = 54
ST_RNG = f'{S}!$D${ST_FIRST}:$E${ST_FIRST + len(STATUSES) - 1}'
CLUSTERS = ['Choosing a trek', 'Difficulty and fitness', 'Packing and gear', 'Cost and booking', 'Season and weather', 'Safety', 'Travel and logistics', 'Trek companies']
FUNNEL = ['Learn', 'Compare', 'Buy', 'Use']
AITYPES = ['Full answer, no brands', 'Short answer', 'List of brands or companies', 'List of options (not brands)', 'Asks a follow up question', 'No AI answer shown', 'Not checked']
CITED = ['Brand and company sites', 'Review or list sites', 'Forums and Reddit', 'Video', 'Official or government', 'News and media', 'Mixed', 'Not checked']
COVER = ['None', 'Partial', 'Full']
OWNERS = ['Asha (content)', 'Vikram (trek leader)', 'SEO', 'Developer', 'Support desk']
WEEKS = [f'Week {i}' for i in range(1, 9)]
ASTAT = ['To do', 'Doing', 'Done']
FOSEEN = ['Bing grounding query', 'People also ask', 'AI answer heading', 'Perplexity related question', 'AI Mode follow up', 'Sales or support', 'Team guess']
YPN = ['Yes', 'Partly', 'No']

# Demo: TrekNest, a fictional Himalayan trek company in Dehradun, India (treknest.example). All data is illustrative.
U = 'https://treknest.example'
# id, question, cluster, type, funnel, value, AI answer type, who gets cited, your page, coverage, active, notes
QUESTIONS = [
    ('Q01', 'Which Himalayan trek is best for beginners in winter?', 'Choosing a trek', 'Best or which', 'Compare', 3, 'List of options (not brands)', 'Review or list sites', '/treks/winter-treks/', 'Partial', 'Yes', 'Worked example in the guide'),
    ('Q02', 'Is the Kedarkantha trek difficult for a first timer?', 'Difficulty and fitness', 'Is it or should I', 'Compare', 3, 'Full answer, no brands', 'Forums and Reddit', None, 'None', 'Yes', ''),
    ('Q03', 'Kedarkantha vs Brahmatal: which trek is better in December?', 'Choosing a trek', 'Compare', 'Compare', 3, 'Full answer, no brands', 'Mixed', '/treks/kedarkantha/', 'Partial', 'Yes', ''),
    ('Q04', 'How much does a Kedarkantha trek cost with a trek company?', 'Cost and booking', 'Cost', 'Buy', 3, 'Short answer', 'Review or list sites', '/treks/kedarkantha/cost/', 'Full', 'Yes', 'Price table added in October'),
    ('Q05', 'What should I pack for a winter trek in the Himalayas?', 'Packing and gear', 'How to', 'Learn', 2, 'Full answer, no brands', 'Brand and company sites', '/guides/winter-trek-packing-list/', 'Full', 'Yes', ''),
    ('Q06', 'How do I get fit for a Himalayan trek in 30 days?', 'Difficulty and fitness', 'How to', 'Learn', 2, 'Full answer, no brands', 'Video', None, 'None', 'Yes', ''),
    ('Q07', 'What is the best month for the Hampta Pass trek?', 'Season and weather', 'When or how long', 'Learn', 2, 'Short answer', 'Mixed', '/treks/hampta-pass/', 'Full', 'Yes', ''),
    ('Q08', 'How do I reach Sankri from Dehradun?', 'Travel and logistics', 'How to', 'Use', 1, 'Full answer, no brands', 'Forums and Reddit', None, 'None', 'Yes', ''),
    ('Q09', 'Best trekking companies in Dehradun', 'Trek companies', 'Local', 'Compare', 3, 'List of brands or companies', 'Review or list sites', None, 'None', 'Yes', 'See the Citation Opportunities kit'),
    ('Q10', 'Which trek company is safest for a solo woman trekker?', 'Trek companies', 'Best or which', 'Compare', 3, 'List of brands or companies', 'Forums and Reddit', '/safety/', 'Partial', 'Yes', ''),
    ('Q11', 'Can I rent trekking shoes and jackets in Dehradun?', 'Packing and gear', 'Is it or should I', 'Use', 2, 'Short answer', 'Forums and Reddit', None, 'None', 'Yes', ''),
    ('Q12', 'How do I avoid altitude sickness on a Himalayan trek?', 'Safety', 'How to', 'Learn', 2, 'Full answer, no brands', 'Official or government', '/safety/', 'Partial', 'Yes', ''),
    ('Q13', 'What happens if my trek is cancelled because of snow?', 'Cost and booking', 'Problem or policy', 'Buy', 2, 'Asks a follow up question', 'Brand and company sites', None, 'None', 'Yes', ''),
    ('Q14', 'Is it safe to trek in the Himalayas in the monsoon?', 'Season and weather', 'Is it or should I', 'Learn', 1, 'Full answer, no brands', 'News and media', '/guides/monsoon-treks/', 'Full', 'Yes', ''),
    ('Q15', 'What is the difference between a guided and a self guided trek?', 'Choosing a trek', 'What is', 'Learn', 2, 'Full answer, no brands', 'Mixed', '/guides/guided-vs-self-guided/', 'Full', 'Yes', ''),
    ('Q16', 'How many days do I need for the Brahmatal trek?', 'Choosing a trek', 'When or how long', 'Learn', 2, 'Short answer', 'Brand and company sites', '/treks/brahmatal/', 'Full', 'Yes', ''),
    ('Q17', 'Which winter trek has the best summit views?', 'Choosing a trek', 'Best or which', 'Compare', 2, 'List of options (not brands)', 'Video', '/treks/winter-treks/', 'Partial', 'Yes', ''),
    ('Q18', 'Do I need a medical certificate for a Himalayan trek?', 'Safety', 'Is it or should I', 'Buy', 2, 'Short answer', 'Brand and company sites', None, 'None', 'Yes', ''),
    ('Q19', 'What does a trek fee usually include?', 'Cost and booking', 'What is', 'Buy', 2, 'Full answer, no brands', 'Brand and company sites', '/treks/whats-included/', 'Full', 'Yes', ''),
    ('Q20', 'Best trek near Dehradun for a family with young kids', 'Choosing a trek', 'Best or which', 'Compare', 2, 'Not checked', 'Not checked', None, 'None', 'Yes', 'Team idea, not seen anywhere yet'),
    ('Q21', 'How cold does Kedarkantha get in January?', 'Season and weather', 'When or how long', 'Learn', 1, 'Short answer', 'Mixed', '/treks/kedarkantha/', 'Partial', 'Yes', ''),
    ('Q22', 'Hampta Pass or Kedarkantha for a beginner?', 'Choosing a trek', 'Compare', 'Compare', 2, 'Full answer, no brands', 'Mixed', None, 'None', 'No', 'Paused: too close to Q01 and Q03'),
]
# question id: [(date, source, wording seen, monthly searches)]
SIGHTINGS = {
    'Q01': [('2026-10-06', 'Search Console query', 'best winter trek for beginners', 700),
            ('2026-10-06', 'Search Console query', 'easy winter trek for beginners in himalayas', None),
            ('2026-10-14', 'People also ask', 'Which is the easiest winter trek in the Himalayas?', None),
            ('2026-10-21', 'Google AI Mode follow up', 'Which of these winter treks is easiest for someone who has never trekked?', None),
            ('2026-11-03', 'Perplexity related question', 'What are the best Himalayan winter treks for first timers?', None),
            ('2026-11-17', 'Reddit or forum', 'First winter trek, zero experience, which one should I pick?', None)],
    'Q02': [('2026-10-06', 'Search Console query', 'is kedarkantha trek difficult', 1600),
            ('2026-10-14', 'People also ask', 'Is Kedarkantha trek hard for beginners?', None),
            ('2026-10-28', 'ChatGPT conversation', 'I have never trekked. Can I do Kedarkantha in December or is it too hard?', None),
            ('2026-11-10', 'Reddit or forum', 'Kedarkantha as a first trek? How tough is the summit day?', None),
            ('2026-11-12', 'Sales or support', 'Caller asked if Kedarkantha is too hard for a first timer who runs 5 km', None)],
    'Q03': [('2026-10-06', 'Search Console query', 'kedarkantha vs brahmatal', 480),
            ('2026-10-14', 'People also ask', 'Which is better, Kedarkantha or Brahmatal?', None),
            ('2026-10-21', 'Google AI Mode follow up', 'Compare Kedarkantha and Brahmatal for snow in December', None),
            ('2026-11-03', 'Perplexity related question', 'Kedarkantha or Brahmatal for a winter trek?', None)],
    'Q04': [('2026-10-06', 'Search Console query', 'kedarkantha trek cost', 900),
            ('2026-10-09', 'Sales or support', 'What is the all in price for Kedarkantha from Dehradun?', None),
            ('2026-10-28', 'ChatGPT conversation', 'How much should I pay a trek company for Kedarkantha?', None),
            ('2026-11-05', 'Keyword tool questions', 'how much does kedarkantha trek cost', 900)],
    'Q05': [('2026-10-06', 'Search Console query', 'winter trek packing list', 2400),
            ('2026-10-14', 'People also ask', 'What clothes do I need for a winter trek?', None),
            ('2026-10-30', 'Gemini conversation', 'Make me a packing list for a 6 day snow trek in Uttarakhand', None),
            ('2026-11-08', 'YouTube comments', 'What jacket did you wear? Is one down jacket enough?', None),
            ('2026-11-05', 'Keyword tool questions', 'what to pack for himalayan trek', 1300)],
    'Q06': [('2026-10-14', 'People also ask', 'How do I prepare for a trek in a month?', None),
            ('2026-10-25', 'YouTube comments', 'I have 30 days before my trek, what training should I do?', None),
            ('2026-10-28', 'ChatGPT conversation', 'Give me a 30 day fitness plan for a Himalayan trek', None),
            ('2026-11-05', 'Keyword tool questions', 'fitness for himalayan trek', 590),
            ('2026-11-09', 'Bing grounding query', 'fitness plan for high altitude trek', None)],
    'Q07': [('2026-10-06', 'Search Console query', 'best time for hampta pass trek', 320),
            ('2026-10-12', 'Google AI Overview', 'hampta pass trek best month', None),
            ('2026-10-14', 'People also ask', 'Which month is best for Hampta Pass?', None)],
    'Q08': [('2026-10-18', 'Reddit or forum', 'Dehradun to Sankri, bus or shared taxi?', None),
            ('2026-11-02', 'Sales or support', 'How do I get to the base camp from Dehradun station?', None),
            ('2026-11-09', 'Google AI Mode follow up', 'How long is the drive from Dehradun to Sankri?', None)],
    'Q09': [('2026-10-06', 'Search Console query', 'trekking companies in dehradun', 210),
            ('2026-10-21', 'Google AI Mode follow up', 'Which trek companies in Dehradun have good reviews?', None),
            ('2026-10-28', 'ChatGPT conversation', 'Recommend trustworthy trekking companies in Dehradun', None),
            ('2026-11-03', 'Perplexity related question', 'Best trek operators in Dehradun for Kedarkantha', None)],
    'Q10': [('2026-10-18', 'Reddit or forum', 'Solo female trekker here, which company did you feel safe with?', None),
            ('2026-11-02', 'Sales or support', 'Do you have women trek leaders on your batches?', None),
            ('2026-11-15', 'ChatGPT conversation', 'Safest trekking company for a woman travelling alone in Uttarakhand', None)],
    'Q11': [('2026-10-18', 'Reddit or forum', 'Is it worth renting trekking shoes in Dehradun?', None),
            ('2026-11-02', 'Sales or support', 'Can I rent a jacket and shoes from you?', None),
            ('2026-11-14', 'Gemini conversation', 'Where can I rent trekking gear in Dehradun?', None)],
    'Q12': [('2026-10-06', 'Search Console query', 'how to avoid altitude sickness on trek', 1900),
            ('2026-10-14', 'People also ask', 'How do you prevent altitude sickness when trekking?', None),
            ('2026-10-12', 'Google AI Overview', 'altitude sickness himalayan trek', None),
            ('2026-11-03', 'Perplexity related question', 'What are the first signs of altitude sickness on a trek?', None)],
    'Q13': [('2026-10-09', 'Sales or support', 'What if snow closes the route, do I get my money back?', None),
            ('2026-10-18', 'Reddit or forum', 'Trek cancelled due to heavy snow, company refused refund, is that normal?', None),
            ('2026-11-15', 'ChatGPT conversation', 'What is a fair refund policy if a trek is cancelled for weather?', None)],
    'Q14': [('2026-10-06', 'Search Console query', 'himalayan trek in monsoon safe', 260),
            ('2026-10-14', 'People also ask', 'Is it safe to trek in July?', None),
            ('2026-10-12', 'Google AI Overview', 'monsoon trekking safety uttarakhand', None)],
    'Q15': [('2026-10-14', 'People also ask', 'Is a guided trek worth it?', None),
            ('2026-11-03', 'Perplexity related question', 'Guided or self guided trek in the Himalayas?', None),
            ('2026-11-17', 'Reddit or forum', 'Should I go with a company or do it on my own?', None)],
    'Q16': [('2026-10-06', 'Search Console query', 'brahmatal trek days', 390),
            ('2026-10-14', 'People also ask', 'How long is the Brahmatal trek?', None),
            ('2026-10-30', 'Gemini conversation', 'How many days should I plan for Brahmatal from Delhi?', None)],
    'Q17': [('2026-10-18', 'Reddit or forum', 'Which winter trek gave you the best mountain views?', None),
            ('2026-10-21', 'Google AI Mode follow up', 'Which of these treks has the best view of the peaks?', None),
            ('2026-11-08', 'YouTube comments', 'Is the summit view better on Brahmatal or Kedarkantha?', None)],
    'Q18': [('2026-10-09', 'Sales or support', 'Do I need a fitness or medical certificate to book?', None),
            ('2026-10-06', 'Search Console query', 'medical certificate for trek', 140),
            ('2026-10-28', 'ChatGPT conversation', 'Do trek companies ask for a medical certificate in India?', None)],
    'Q19': [('2026-10-09', 'Sales or support', 'Does the price include food and tents?', None),
            ('2026-10-14', 'People also ask', 'What is included in a trek package?', None),
            ('2026-11-05', 'Keyword tool questions', 'what is included in trek fee', 110)],
    'Q21': [('2026-11-17', 'Reddit or forum', 'How cold was Kedarkantha in January at night?', None)],
    'Q22': [('2026-10-14', 'People also ask', 'Which trek is easier, Hampta Pass or Kedarkantha?', None),
            ('2026-10-18', 'Reddit or forum', 'Hampta or Kedarkantha as my first ever trek?', None)],
}
# parent id, sub question, where seen, covered?
FANOUT = [
    ('Q01', 'Which winter treks need no previous trekking experience?', 'Bing grounding query', 'Yes'),
    ('Q01', 'How cold does it get at night on a winter trek?', 'People also ask', 'Yes'),
    ('Q01', 'What fitness level do I need for a winter trek?', 'AI answer heading', 'Partly'),
    ('Q01', 'Which winter trek is closest to Dehradun?', 'AI Mode follow up', 'No'),
    ('Q01', 'Are winter treks safe for solo travellers?', 'Perplexity related question', 'No'),
    ('Q02', 'How steep is the Kedarkantha summit climb?', 'AI answer heading', 'No'),
    ('Q02', 'How many hours do you walk each day on Kedarkantha?', 'People also ask', 'No'),
    ('Q02', 'Can a 50 year old do the Kedarkantha trek?', 'Sales or support', 'No'),
    ('Q02', 'What fitness test do trek companies ask for?', 'Bing grounding query', 'No'),
    ('Q03', 'Which trek has more snow in December?', 'AI Mode follow up', 'Yes'),
    ('Q03', 'Which trek is longer, Kedarkantha or Brahmatal?', 'People also ask', 'Partly'),
    ('Q03', 'Which trek is less crowded?', 'Perplexity related question', 'No'),
    ('Q04', 'What is included in the Kedarkantha trek price?', 'People also ask', 'Yes'),
    ('Q04', 'Is GST added to the trek fee?', 'Sales or support', 'Yes'),
    ('Q04', 'How much extra is transport from Dehradun?', 'AI answer heading', 'Yes'),
    ('Q05', 'Do I need trekking poles on a winter trek?', 'People also ask', 'Yes'),
    ('Q05', 'How many layers should I wear on a snow trek?', 'AI answer heading', 'Yes'),
    ('Q05', 'Do I need microspikes or gaiters?', 'Bing grounding query', 'No'),
    ('Q05', 'What should I keep in my day pack?', 'Perplexity related question', 'No'),
    ('Q09', 'Which trek companies in Dehradun are registered with the tourism board?', 'AI Mode follow up', 'No'),
    ('Q09', 'What should I check before booking a trek company?', 'People also ask', 'No'),
    ('Q09', 'Which trek companies have small batch sizes?', 'Perplexity related question', 'No'),
    ('Q15', 'Do I need a permit for a self guided trek?', 'People also ask', 'Yes'),
    ('Q15', 'Is a guided trek more expensive?', 'AI answer heading', 'Partly'),
]
# question id, action, page, owner, week, status, published on, AI impressions before, after, cited in a test after?
PLAN = [
    ('Q02', 'New page', '/treks/kedarkantha/difficulty/', 'Asha (content)', 'Week 1', 'Doing', None, None, None, None),
    ('Q01', 'Rewrite the answer', '/treks/winter-treks/', 'Asha (content)', 'Week 1', 'To do', None, None, None, None),
    ('Q09', 'New page', '/guides/how-to-choose-a-trek-company/', 'Asha (content)', 'Week 2', 'To do', None, None, None, None),
    ('Q06', 'New page', '/guides/trek-fitness-plan/', 'Vikram (trek leader)', 'Week 2', 'To do', None, None, None, None),
    ('Q05', 'New section on a page', '/guides/winter-trek-packing-list/', 'Vikram (trek leader)', 'Week 3', 'To do', None, None, None, None),
    ('Q04', 'Add a table', '/treks/kedarkantha/cost/', 'Asha (content)', None, 'Done', '2026-10-15', 140, 260, 'Yes'),
    ('Q07', 'Add a table', '/treks/hampta-pass/', 'Asha (content)', None, 'Done', '2026-11-20', None, None, None),
    ('Q16', 'Rewrite the answer', '/treks/brahmatal/', 'SEO', None, 'Done', '2026-10-01', 90, 85, 'Not checked'),
]

QB_IN = ['Question ID', 'Question (the way people ask it)', 'Topic cluster', 'Question type', 'Funnel stage', 'Business value (1 to 3)',
         'What AI answers show today', 'Who AI answers cite', 'Your page that answers it', 'How well your page answers it', 'Active?', 'Notes']
QB_FH = ['Words', 'Style', 'Sightings', 'Source types', 'AI engine sightings', 'Monthly searches (best known)', 'Last seen', 'Sub questions mapped',
         'Sub questions covered', 'Demand score (0 to 100)', 'Confidence', 'Best answer format', 'Opportunity score (0 to 100)', 'Status',
         'Next action', 'Priority', 'Days since last seen', 'Rank (helper)']
QB_HEAD = QB_IN + QB_FH
QC = {h: L(i + 1) for i, h in enumerate(QB_HEAD)}
QB_F = tuple(range(len(QB_IN) + 1, len(QB_HEAD) + 1))

SL_IN = ['Date', 'Question ID', 'Where you found it', 'Exact wording you saw', 'Monthly searches (if a tool shows it)', 'Notes']
SL_FH = ['Question in the bank', 'Topic cluster', 'Source group', 'New wording?', 'Days ago', 'First for this source (helper)', 'Data check']
SL_HEAD = SL_IN + SL_FH
GC = {h: L(i + 1) for i, h in enumerate(SL_HEAD)}
SL_F = tuple(range(len(SL_IN) + 1, len(SL_HEAD) + 1))


def sl(h):
    c = GC.get(h, h)
    return f'{SLS}!${c}${SL_FIRST}:${c}${SL_LAST}'


def qb(h):
    c = QC.get(h, h)
    return f'{QBS}!${c}${QB_FIRST}:${c}${QB_LAST}'


def fo(c):
    return f'{FOS}!${c}${FO_FIRST}:${c}${FO_LAST}'


def d(s):
    return datetime.date.fromisoformat(s) if s else None


def settings_sheet(wb):
    ws = wb.create_sheet(S)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Settings', 'Your site, rules, weights and lists. Change a blue value and every score, status and priority updates.')
    for c, w in zip('ABCDEFGHIJKLMNOPQ', [50, 18, 3, 30, 16, 60, 3, 24, 12, 28, 26, 10, 22, 10, 12, 28, 10]):
        ws.column_dimensions[c].width = w
    ws['A4'] = 'YOUR SITE AND RULES'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, val, fmt) in enumerate(RULES):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        c = ws.cell(row=r, column=2, value=val)
        c.border, c.fill, c.font, c.number_format = K.BORDER, K.INPUT_FILL, K.f(10, True, '0000FF'), fmt
    ws['A21'] = ('Demand score = sightings weight x (sightings / full marks, up to 1) + source types weight x (types / full marks, up to 1) + '
                 'searches weight x (searches / full marks, up to 1), shown out of 100. Opportunity score = those three parts + value weight x '
                 'value / 3 + gap weight x (1 for no answer, 0.5 for a partial answer, 0 for a full answer). Many questions asked in AI assistants '
                 'show no search volume in keyword tools, so sightings across sources carry more weight than searches. Every rule, weight and '
                 'hour on this tab is an assumption of this kit for you to tune.')
    ws['A21'].font = K.f(9, False, '777777', True)
    ws['A21'].alignment = Alignment(wrap_text=True, vertical='top')
    ws.merge_cells('A21:B34')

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
    table(4, 5, 'OPPORTUNITY WEIGHTS (add up to 100)', ['Factor', 'Weight'], WEIGHTS)
    ws['D11'] = 'Total'
    ws['E11'] = '=SUM(E6:E10)'
    ws['E11'].fill, ws['E11'].font = K.FORMULA_FILL, K.f(10, True)
    table(4, QT_FIRST - 1, 'QUESTION TYPES AND THE BEST ANSWER FORMAT', ['Question type', 'Best answer format', 'Example (demo)'], QTYPES, blue=())
    table(4, SRC_FIRST - 1, 'WHERE QUESTIONS ARE FOUND', ['Source', 'Group', 'What it tells you'], SOURCES, blue=())
    table(4, ACT_FIRST - 1, 'ANSWER ACTIONS AND HOURS (assumptions)', ['Action', 'Hours', 'When to use it'], ACTIONS, ['@', '0', '@'])
    table(4, ST_FIRST - 1, 'STATUS AND NEXT ACTION (question level)', ['Status', 'Next action'], STATUSES, blue=())
    for i in range(len(STATUSES)):
        ws.merge_cells(start_row=ST_FIRST + i, start_column=5, end_row=ST_FIRST + i, end_column=6)
    for r in list(range(QT_FIRST, QT_FIRST + len(QTYPES))) + list(range(SRC_FIRST, SRC_FIRST + len(SOURCES))) + \
            list(range(ACT_FIRST, ACT_FIRST + len(ACTIONS))) + list(range(ST_FIRST, ST_FIRST + len(STATUSES))):
        ws.row_dimensions[r].height = 30
    lists = [('H', 'Topic cluster', CLUSTERS, 12), ('I', 'Funnel stage', FUNNEL, 4), ('J', 'What AI answers show', AITYPES, 7),
             ('K', 'Who AI answers cite', CITED, 8), ('L', 'Coverage', COVER, 3), ('M', 'Owner', OWNERS, 8), ('N', 'Week', WEEKS, 8),
             ('O', 'Action status', ASTAT, 3), ('P', 'Sub question seen in', FOSEEN, 7), ('Q', 'Covered?', YPN, 3)]
    ws['H4'] = 'LISTS (used by the dropdowns; add your own topic clusters in the empty yellow cells)'
    ws['H4'].font = K.f(10, True, K.DEEP)
    for col, head, vals, n in lists:
        ws[f'{col}5'] = head
        ws[f'{col}5'].font = K.f(9, True, '555555')
        for i in range(n):
            c = ws[f'{col}{6 + i}']
            c.value = vals[i] if i < len(vals) else None
            c.fill, c.border, c.font = K.INPUT_FILL, K.BORDER, K.f(10)
    return ws


def log_sheet(wb):
    ws = wb.create_sheet('Sightings Log')
    ws.sheet_view.showGridLines = False
    rows = sorted([(dt, qid, src, txt, vol) for qid, items in SIGHTINGS.items() for dt, src, txt, vol in items], key=lambda x: (x[0], x[1]))
    K.title_block(ws, 'Sightings log', f'One row each time you see a question somewhere. Rows 5 to {4 + len(rows)} are DEMO sightings for TrekNest, a fictional trek company (illustrative). 1,000 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Paste the wording exactly as people wrote or said it; the words they use are the research. Add monthly searches only when a '
                'keyword tool or Search Console shows a number. The grey columns check each row and feed the Question Bank.')
    ws['A3'].font = K.f(9, False, '666666', True)
    K.header_row(ws, 4, SL_HEAD, formula_cols=SL_F, widths=[11, 9, 24, 56, 12, 22, 44, 20, 11, 9, 8, 9, 30])
    for r in range(SL_FIRST, SL_LAST + 1):
        i = r - SL_FIRST
        if i < len(rows):
            dt, qid, src, txt, vol = rows[i]
            for col, v in enumerate([d(dt), qid, src, txt, vol], 1):
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'B{r}=""'
        m = f'MATCH(B{r},{qb("A")},0)'
        g = lambda h: f'{GC[h]}{r}'
        f = {}
        f['Question in the bank'] = f'=IF({e},"",IFERROR(INDEX({qb("B")},{m}),"Question ID not in the bank"))'
        f['Topic cluster'] = f'=IF({e},"",IFERROR(INDEX({qb("C")},{m})&"",""))'
        f['Source group'] = f'=IF(OR({e},C{r}=""),"",IFERROR(VLOOKUP(C{r},{SRC_RNG},2,FALSE),""))'
        f['New wording?'] = f'=IF(OR({e},D{r}=""),"",IF(LOWER(TRIM(D{r}))=LOWER(TRIM({g("Question in the bank")})),"Same","Yes"))'
        f['Days ago'] = f'=IF(OR({e},A{r}=""),"",{DATE}-A{r})'
        f['First for this source (helper)'] = f'=IF(OR({e},C{r}=""),0,IF(COUNTIFS($B${SL_FIRST}:B{r},B{r},$C${SL_FIRST}:C{r},C{r})=1,1,0))'
        f['Data check'] = (f'=IF({e},"",IF(ISERROR({m}),"Question ID not in the bank",IF(A{r}="","Add the date",IF(C{r}="","Choose where you found it",'
                           f'IF(D{r}="","Paste the wording you saw",IF(A{r}>{DATE},"Date is after Today on Settings","OK"))))))')
        for h, v in f.items():
            ws[f'{GC[h]}{r}'] = v
    idx = lambda h: SL_HEAD.index(h) + 1
    K.style_body(ws, SL_FIRST, SL_LAST, len(SL_HEAD), formula_cols=SL_F, number_formats={1: 'dd mmm yyyy', 5: '#,##0', idx('Days ago'): '0'},
                 wrap_cols=(4, 6, idx('Question in the bank'), idx('Data check')))
    K.dropdown(ws, f'B{SL_FIRST}:B{SL_LAST}', qb('A'), 'Question IDs from the Question Bank.')
    K.dropdown(ws, f'C{SL_FIRST}:C{SL_LAST}', f'{S}!$D${SRC_FIRST}:$D${SRC_FIRST + len(SOURCES) - 1}')
    K.whole_number(ws, f'E{SL_FIRST}:E{SL_LAST}', 0, 100000000, 'Monthly searches is a whole number, or leave it blank.')
    dc = GC['Data check']
    ws.conditional_formatting.add(f'{dc}{SL_FIRST}:{dc}{SL_LAST}', FormulaRule(formula=[f'AND({dc}{SL_FIRST}<>"",{dc}{SL_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    gc = GC['Source group']
    ws.conditional_formatting.add(f'{gc}{SL_FIRST}:{gc}{SL_LAST}', CellIsRule(operator='equal', formula=['"AI engine"'], fill=PatternFill('solid', fgColor='D9F2C4'), font=Font(name=K.FONT, bold=True, color='3D7F12')))
    nw = GC['New wording?']
    ws.conditional_formatting.add(f'{nw}{SL_FIRST}:{nw}{SL_LAST}', CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws.column_dimensions[GC['First for this source (helper)']].hidden = True
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{L(len(SL_HEAD))}{SL_LAST}'
    return ws, rows


def bank_sheet(wb):
    ws = wb.create_sheet('Question Bank')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Question bank', f'One row per question people ask search engines and AI assistants. Rows 5 to {4 + len(QUESTIONS)} are DEMO questions for TrekNest, a fictional trek company (illustrative). 500 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Give every question a short ID (Q01, Q02 ...) and log each place you see it on the Sightings Log. Check what AI answers show '
                'today and who they cite, then rate your own page. The grey columns score demand and opportunity and tell you what to do next.')
    ws['A3'].font = K.f(9, False, '666666', True)
    widths = [8, 46, 18, 16, 9, 9, 22, 20, 30, 12, 7, 24, 7, 13, 9, 8, 9, 11, 11, 9, 9, 9, 13, 44, 10, 26, 46, 14, 9, 10]
    K.header_row(ws, 4, QB_HEAD, formula_cols=QB_F, widths=widths)
    c = QC
    for r in range(QB_FIRST, QB_LAST + 1):
        i = r - QB_FIRST
        if i < len(QUESTIONS):
            for col, v in enumerate(QUESTIONS[i], 1):
                if col == 9 and v:
                    v = U + v
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        g = lambda h: f'{c[h]}{r}'
        ids = sl('B')
        f = {}
        f['Words'] = f'=IF(OR({e},B{r}=""),"",LEN(TRIM(B{r}))-LEN(SUBSTITUTE(TRIM(B{r})," ",""))+1)'
        f['Style'] = f'=IF({g("Words")}="","",IF({g("Words")}>={CONV},"Conversational","Short query"))'
        f['Sightings'] = f'=IF({e},"",COUNTIF({ids},A{r}))'
        f['Source types'] = '=IF({},"",{})'.format(e, '+'.join(f'IF(COUNTIFS({ids},A{r},{sl("C")},{S}!$D${SRC_FIRST + k})>0,1,0)' for k in range(len(SOURCES))))
        f['AI engine sightings'] = f'=IF({e},"",COUNTIFS({ids},A{r},{sl("Source group")},"AI engine"))'
        f['Monthly searches (best known)'] = f'=IF({e},"",_xlfn.MAXIFS({sl("E")},{ids},A{r}))'
        sg = g('Sightings')
        f['Last seen'] = f'=IF(OR({e},N({sg})=0),"",_xlfn.MAXIFS({sl("A")},{ids},A{r}))'
        f['Sub questions mapped'] = f'=IF({e},"",COUNTIF({fo("A")},A{r}))'
        fm = g('Sub questions mapped')
        f['Sub questions covered'] = f'=IF(OR({e},N({fm})=0),"",SUMIF({fo("A")},A{r},{fo("H")})/{fm})'
        sig = f'MIN(1,N({sg})/{FULLSIG})'
        var = f'MIN(1,N({g("Source types")})/{FULLVAR})'
        srch = f'MIN(1,N({g("Monthly searches (best known)")})/{FULLSRCH})'
        f['Demand score (0 to 100)'] = f'=IF({e},"",ROUND(({W_SIG}*{sig}+{W_VAR}*{var}+{W_SRCH}*{srch})/({W_SIG}+{W_VAR}+{W_SRCH})*100,0))'
        f['Confidence'] = f'=IF({e},"",IF(N({sg})>={MINSIG},"Enough evidence",IF({MINSIG}-N({sg})=1,"Need 1 more sighting","Need "&({MINSIG}-N({sg}))&" more sightings")))'
        f['Best answer format'] = f'=IF(OR({e},D{r}=""),"",IFERROR(VLOOKUP(D{r},{S}!$D${QT_FIRST}:$E${QT_FIRST + len(QTYPES) - 1},2,FALSE),""))'
        f['Opportunity score (0 to 100)'] = (f'=IF({e},"",ROUND({W_SIG}*{sig}+{W_VAR}*{var}+{W_SRCH}*{srch}+{W_VAL}*IF(F{r}="",2,F{r})/3'
                                             f'+{W_GAP}*IF(J{r}="Full",0,IF(J{r}="Partial",0.5,1)),0))')
        fc = g('Sub questions covered')
        f['Status'] = (f'=IF({e},"",IF(K{r}="No","Paused",IF(N({sg})=0,"No evidence yet",IF({sg}<{MINSIG},"Weak evidence: look for more",'
                       f'IF(OR(J{r}="",J{r}="None"),IF(G{r}="List of brands or companies","Gap: brand list question","Gap: no answer on your site"),'
                       f'IF(J{r}="Partial","Partial: expand the answer",IF(AND(N({fm})>0,N({fc})<{FOCOV}),"Covered: fill sub questions","Covered: keep it fresh")))))))')
        stv = g('Status')
        f['Next action'] = f'=IF({e},"",IFERROR(VLOOKUP({stv},{ST_RNG},2,FALSE),""))'
        ps = g('Opportunity score (0 to 100)')
        f['Priority'] = (f'=IF({e},"",IF({stv}="Paused","Paused",IF(OR({stv}="No evidence yet",LEFT({stv},4)="Weak"),"Research first",'
                         f'IF({stv}="Covered: keep it fresh","Maintain",IF({ps}>={P1},"P1: now",IF({ps}>={P2},"P2: this month",IF({ps}>={P3},"P3: this quarter","P4: later")))))))')
        lt = g('Last seen')
        f['Days since last seen'] = f'=IF(OR({e},{lt}=""),"",{DATE}-{lt})'
        pv = g('Priority')
        f['Rank (helper)'] = f'=IF(OR({e},{pv}="Paused",{pv}="Research first",{pv}="Maintain"),"",{ps}-ROW()/100000)'
        for h, v in f.items():
            ws[f'{c[h]}{r}'] = v
    idx = lambda h: QB_HEAD.index(h) + 1
    nf = {idx('Words'): '0', idx('Sightings'): '0', idx('Source types'): '0', idx('AI engine sightings'): '0', idx('Monthly searches (best known)'): '#,##0',
          idx('Last seen'): 'dd mmm yyyy', idx('Sub questions mapped'): '0', idx('Sub questions covered'): '0%', idx('Demand score (0 to 100)'): '0',
          idx('Opportunity score (0 to 100)'): '0', idx('Days since last seen'): '0', idx('Rank (helper)'): '0.00000'}
    K.style_body(ws, QB_FIRST, QB_LAST, len(QB_HEAD), formula_cols=QB_F, number_formats=nf,
                 wrap_cols=(2, 7, 8, 9, 12, idx('Best answer format'), idx('Status'), idx('Next action')))
    K.dropdown(ws, f'C{QB_FIRST}:C{QB_LAST}', f'{S}!$H$6:$H$17', 'Topic clusters from Settings.')
    K.dropdown(ws, f'D{QB_FIRST}:D{QB_LAST}', f'{S}!$D${QT_FIRST}:$D${QT_FIRST + len(QTYPES) - 1}')
    K.dropdown(ws, f'E{QB_FIRST}:E{QB_LAST}', f'{S}!$I$6:$I$9')
    K.dropdown(ws, f'F{QB_FIRST}:F{QB_LAST}', '"1,2,3"', '3 close to a sale or lead, 2 builds trust, 1 loosely related.')
    K.dropdown(ws, f'G{QB_FIRST}:G{QB_LAST}', f'{S}!$J$6:$J$12')
    K.dropdown(ws, f'H{QB_FIRST}:H{QB_LAST}', f'{S}!$K$6:$K$13')
    K.dropdown(ws, f'J{QB_FIRST}:J{QB_LAST}', f'{S}!$L$6:$L$8', 'None, Partial or Full.')
    K.dropdown(ws, f'K{QB_FIRST}:K{QB_LAST}', '"Yes,No"')
    for h in ('Demand score (0 to 100)', 'Opportunity score (0 to 100)'):
        col = c[h]
        ws.conditional_formatting.add(f'{col}{QB_FIRST}:{col}{QB_LAST}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', mid_type='num', mid_value=50, mid_color='FFF4CC', end_type='num', end_value=100, end_color='8BC34A'))
    sc = c['Status']
    for start, fill, fc_ in (('Gap', 'F8D7D3', '9B2C1F'), ('Par', 'FFF4CC', '1F1F1F'), ('Cov', 'B7E4A0', '1F1F1F'), ('Wea', 'FCE5CD', '1F1F1F'),
                             ('No ', 'FCE5CD', '1F1F1F'), ('Pau', 'EEEEEE', '555555')):
        ws.conditional_formatting.add(f'{sc}{QB_FIRST}:{sc}{QB_LAST}', FormulaRule(formula=[f'LEFT({sc}{QB_FIRST},3)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    pc = c['Priority']
    for start, fill, fc_ in (('P1', '9B2C1F', 'FFFFFF'), ('P2', 'F8D7D3', '9B2C1F'), ('P3', 'FFF4CC', '1F1F1F'), ('P4', 'EEEEEE', '555555'),
                             ('Ma', 'B7E4A0', '1F1F1F'), ('Re', 'FCE5CD', '1F1F1F')):
        ws.conditional_formatting.add(f'{pc}{QB_FIRST}:{pc}{QB_LAST}', FormulaRule(formula=[f'LEFT({pc}{QB_FIRST},2)="{start}"'], fill=PatternFill('solid', fgColor=fill), font=Font(name=K.FONT, bold=True, color=fc_)))
    cc = c['Confidence']
    ws.conditional_formatting.add(f'{cc}{QB_FIRST}:{cc}{QB_LAST}', FormulaRule(formula=[f'LEFT({cc}{QB_FIRST},4)="Need"'], font=Font(name=K.FONT, bold=True, color='B45309')))
    dl = c['Days since last seen']
    ws.conditional_formatting.add(f'{dl}{QB_FIRST}:{dl}{QB_LAST}', FormulaRule(formula=[f'AND(ISNUMBER({dl}{QB_FIRST}),{dl}{QB_FIRST}>{STALE})'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.column_dimensions[c['Rank (helper)']].hidden = True
    for r in range(QB_FIRST, QB_FIRST + len(QUESTIONS)):
        ws.row_dimensions[r].height = 32
    ws.freeze_panes = 'C5'
    ws.auto_filter.ref = f'A4:{c["Days since last seen"]}{QB_LAST}'
    return ws


def fanout_sheet(wb):
    ws = wb.create_sheet('Fan-out Map')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Fan out map', f'The sub questions answer engines explore around a main question. Rows 5 to {4 + len(FANOUT)} are DEMO rows (illustrative). 300 rows ready.')
    ws['A2'].font = K.f(10, True, 'B45309')
    ws['A3'] = ('Google says AI Overviews and AI Mode may issue several related searches across subtopics to build one answer. Google does not '
                'show those searches, so collect likely sub questions from Bing grounding queries, People also ask, AI answer headings and follow ups.')
    ws['A3'].font = K.f(9, False, '666666', True)
    head = ['Main question ID', 'Sub question', 'Where you saw it', 'Your page covers it?', 'Notes', 'Main question', 'Topic cluster', 'Covered score', 'Data check']
    fc = (6, 7, 8, 9)
    K.header_row(ws, 4, head, formula_cols=fc, widths=[10, 52, 24, 12, 24, 46, 20, 9, 28])
    for r in range(FO_FIRST, FO_LAST + 1):
        i = r - FO_FIRST
        if i < len(FANOUT):
            for col, v in enumerate(FANOUT[i], 1):
                ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        m = f'MATCH(A{r},{qb("A")},0)'
        ws[f'F{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("B")},{m}),"Question ID not in the bank"))'
        ws[f'G{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("C")},{m})&"",""))'
        ws[f'H{r}'] = f'=IF({e},"",IF(D{r}="Yes",1,IF(D{r}="Partly",0.5,0)))'
        ws[f'I{r}'] = f'=IF({e},"",IF(ISERROR({m}),"Question ID not in the bank",IF(B{r}="","Write the sub question",IF(D{r}="","Choose Yes, Partly or No","OK"))))'
    K.style_body(ws, FO_FIRST, FO_LAST, len(head), formula_cols=fc, number_formats={8: '0.0'}, wrap_cols=(2, 5, 6, 9))
    K.dropdown(ws, f'A{FO_FIRST}:A{FO_LAST}', qb('A'), 'Question IDs from the Question Bank.')
    K.dropdown(ws, f'C{FO_FIRST}:C{FO_LAST}', f'{S}!$P$6:$P$12')
    K.dropdown(ws, f'D{FO_FIRST}:D{FO_LAST}', f'{S}!$Q$6:$Q$8')
    ws.conditional_formatting.add(f'D{FO_FIRST}:D{FO_LAST}', CellIsRule(operator='equal', formula=['"No"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(f'D{FO_FIRST}:D{FO_LAST}', CellIsRule(operator='equal', formula=['"Yes"'], fill=PatternFill('solid', fgColor='D9F2C4')))
    ws.conditional_formatting.add(f'I{FO_FIRST}:I{FO_LAST}', FormulaRule(formula=[f'AND(I{FO_FIRST}<>"",I{FO_FIRST}<>"OK")'], font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:I{FO_LAST}'
    return ws


def plan_sheet(wb):
    ws = wb.create_sheet('Answer Plan')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Answer plan', 'One row per answer you will write or improve. Pick the question and the action; the question, score, format and hours fill in.')
    head = ['Question ID', 'Action', 'Page to create or update', 'Owner', 'Week', 'Status', 'Published on', 'AI impressions before (28 days)',
            'AI impressions after (28 days)', 'Cited in a test after?', 'Question', 'Topic cluster', 'Opportunity score', 'Best answer format',
            'Hours (assumption)', 'Measure on', 'Change', 'Result']
    fc = tuple(range(11, 19))
    K.header_row(ws, 4, head, formula_cols=fc, widths=[9, 20, 34, 18, 9, 9, 11, 12, 12, 11, 40, 18, 10, 44, 9, 11, 9, 34])
    for r in range(AP_FIRST, AP_LAST + 1):
        i = r - AP_FIRST
        if i < len(PLAN):
            for col, v in enumerate(PLAN[i], 1):
                if col == 3 and v:
                    v = U + v
                if col == 7:
                    v = d(v)
                if v not in (None, ''):
                    ws.cell(row=r, column=col, value=v)
        e = f'A{r}=""'
        m = f'MATCH(A{r},{qb("A")},0)'
        ws[f'K{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("B")},{m}),"Question ID not in the bank"))'
        ws[f'L{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("C")},{m})&"",""))'
        ws[f'M{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("Opportunity score (0 to 100)")},{m}),""))'
        ws[f'N{r}'] = f'=IF({e},"",IFERROR(INDEX({qb("Best answer format")},{m}),""))'
        ws[f'O{r}'] = f'=IF(OR({e},B{r}=""),"",IFERROR(VLOOKUP(B{r},{S}!$D${ACT_FIRST}:$E${ACT_FIRST + len(ACTIONS) - 1},2,FALSE),0))'
        ws[f'P{r}'] = f'=IF(OR({e},G{r}=""),"",G{r}+{MEASURE})'
        ws[f'Q{r}'] = f'=IF(OR({e},H{r}="",I{r}=""),"",IF(N(H{r})=0,"",I{r}/H{r}-1))'
        ws[f'R{r}'] = (f'=IF({e},"",IF(F{r}<>"Done","Not done yet",IF(G{r}="","Add the published date",IF({DATE}<P{r},"Wait: "&(P{r}-{DATE})&" days left",'
                       f'IF(OR(H{r}="",I{r}=""),IF(J{r}="Yes","Cited in a test: add impressions to measure","Add AI impressions before and after"),'
                       f'IF(N(H{r})=0,IF(N(I{r})>0,"New AI impressions: keep going","No AI impressions yet: improve the answer"),'
                       f'IF(Q{r}>=0.2,"Up "&TEXT(Q{r}*100,"0")&"%: keep going",IF(Q{r}>-0.2,"Flat: improve the answer","Down: check what changed"))))))))')
    K.style_body(ws, AP_FIRST, AP_LAST, len(head), formula_cols=fc, number_formats={7: 'dd mmm yyyy', 8: '#,##0', 9: '#,##0', 13: '0', 15: '0', 16: 'dd mmm yyyy', 17: '0%'},
                 wrap_cols=(3, 11, 14, 18))
    for r in range(AP_FIRST, AP_FIRST + len(PLAN)):
        ws.row_dimensions[r].height = 42
    K.dropdown(ws, f'A{AP_FIRST}:A{AP_LAST}', qb('A'), 'Question IDs from the Question Bank.')
    K.dropdown(ws, f'B{AP_FIRST}:B{AP_LAST}', f'{S}!$D${ACT_FIRST}:$D${ACT_FIRST + len(ACTIONS) - 1}')
    K.dropdown(ws, f'D{AP_FIRST}:D{AP_LAST}', f'{S}!$M$6:$M$13')
    K.dropdown(ws, f'E{AP_FIRST}:E{AP_LAST}', f'{S}!$N$6:$N$13')
    K.dropdown(ws, f'F{AP_FIRST}:F{AP_LAST}', f'{S}!$O$6:$O$8')
    K.dropdown(ws, f'J{AP_FIRST}:J{AP_LAST}', '"Yes,No,Not checked"', 'Did a test run in an AI assistant cite this page after it went live?')
    t = f'R{AP_FIRST}:R{AP_LAST}'
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(R{AP_FIRST},2)="Up",LEFT(R{AP_FIRST},3)="New",LEFT(R{AP_FIRST},5)="Cited")'], fill=PatternFill('solid', fgColor='B7E4A0'), font=Font(name=K.FONT, bold=True)))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(R{AP_FIRST},4)="Down",LEFT(R{AP_FIRST},2)="No")'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.conditional_formatting.add(t, FormulaRule(formula=[f'OR(LEFT(R{AP_FIRST},4)="Wait",LEFT(R{AP_FIRST},4)="Flat",LEFT(R{AP_FIRST},3)="Add")'], fill=PatternFill('solid', fgColor='FFF4CC')))
    ws['T4'] = 'WEEKLY WRITING HOURS'
    ws['T4'].font = K.f(10, True, K.DEEP)
    for j, h in enumerate(['Week', 'Hours planned', 'Capacity', 'Status']):
        cc = ws.cell(row=5, column=20 + j, value=h)
        cc.font, cc.fill = K.f(10, True, 'FFFFFF'), K.HEAD_F
    for i in range(len(WEEKS)):
        r = 6 + i
        ws.cell(row=r, column=20, value=f'={S}!N{6 + i}')
        ws.cell(row=r, column=21, value=f'=SUMIF($E${AP_FIRST}:$E${AP_LAST},T{r},$O${AP_FIRST}:$O${AP_LAST})')
        ws.cell(row=r, column=22, value=f'={HOURS}')
        ws.cell(row=r, column=23, value=f'=IF(U{r}=0,"Free",IF(U{r}>V{r},"Over capacity by "&(U{r}-V{r})&" hours","OK"))')
        for cc in range(20, 24):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10)
    for col, w in zip(['S', 'T', 'U', 'V', 'W'], [3, 12, 10, 9, 24]):
        ws.column_dimensions[col].width = w
    ws.conditional_formatting.add('W6:W13', FormulaRule(formula=['LEFT(W6,4)="Over"'], fill=PatternFill('solid', fgColor='F8D7D3'), font=Font(name=K.FONT, bold=True, color='9B2C1F')))
    ws.freeze_panes = 'B5'
    ws.auto_filter.ref = f'A4:R{AP_LAST}'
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


CL_TOP = 5
SRC_TOP = 22


def clusters_sheet(wb):
    ws = wb.create_sheet(CLS)
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Clusters', 'Questions, sightings and gaps for each topic cluster, and where your questions were found. Nothing to type.')
    for col, w in zip('ABCDEFGHIJK', [24, 10, 10, 11, 8, 8, 9, 11, 12, 11, 46]):
        ws.column_dimensions[col].width = w
    heads = ['Topic cluster', 'Questions', 'Sightings', 'AI engine sightings', 'Gaps', 'Partial', 'Covered', 'Open (gaps + partial)',
             'Average opportunity', 'Answered share', 'Top question to work on']
    ws.cell(row=CL_TOP - 1, column=1, value='BY TOPIC CLUSTER (active questions)').font = K.f(10, True, K.DEEP)
    head_cells(ws, CL_TOP, 1, heads)
    ws.row_dimensions[CL_TOP].height = 34
    act = f'{qb("K")},"Yes"'
    for i in range(12):
        r = CL_TOP + 1 + i
        a = f'A{r}'
        ws[a] = f'=IF({S}!H{6 + i}="","",{S}!H{6 + i})'
        bl = f'{a}=""'
        ws[f'B{r}'] = f'=IF({bl},"",COUNTIFS({qb("C")},{a},{act}))'
        ws[f'C{r}'] = f'=IF({bl},"",SUMIFS({qb("Sightings")},{qb("C")},{a},{act}))'
        ws[f'D{r}'] = f'=IF({bl},"",SUMIFS({qb("AI engine sightings")},{qb("C")},{a},{act}))'
        ws[f'E{r}'] = f'=IF({bl},"",COUNTIFS({qb("C")},{a},{qb("Status")},"Gap*"))'
        ws[f'F{r}'] = f'=IF({bl},"",COUNTIFS({qb("C")},{a},{qb("Status")},"Partial*"))'
        ws[f'G{r}'] = f'=IF({bl},"",COUNTIFS({qb("C")},{a},{qb("Status")},"Covered*"))'
        ws[f'H{r}'] = f'=IF({bl},0,E{r}+F{r})'
        ws[f'I{r}'] = f'=IF({bl},"",IFERROR(AVERAGEIFS({qb("Opportunity score (0 to 100)")},{qb("C")},{a},{act}),""))'
        ws[f'J{r}'] = f'=IF(OR({bl},N(B{r})=0),"",G{r}/B{r})'
        rk = qb('Rank (helper)')
        ws[f'K{r}'] = f'=IF({bl},"",IFERROR(INDEX({qb("B")},MATCH(_xlfn.MAXIFS({rk},{qb("C")},{a}),{rk},0)),"Nothing open"))'
        for cc in range(1, 12):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.font = K.BORDER, K.f(10, cc == 1)
            cell.fill = K.FORMULA_FILL
            cell.alignment = Alignment(wrap_text=cc == 11, vertical='top')
        ws[f'I{r}'].number_format = '0'
        ws[f'J{r}'].number_format = '0%'
    ws.conditional_formatting.add(f'H{CL_TOP + 1}:H{CL_TOP + 12}', ColorScaleRule(start_type='num', start_value=0, start_color='FFFFFF', end_type='max', end_color='F8D7D3'))
    ws.cell(row=SRC_TOP - 1, column=1, value='WHERE YOUR QUESTIONS WERE FOUND').font = K.f(10, True, K.DEEP)
    head_cells(ws, SRC_TOP, 1, ['Source', 'Group', 'Sightings', 'Questions found there', 'Share of sightings'])
    ws.row_dimensions[SRC_TOP].height = 34
    for i in range(len(SOURCES)):
        r = SRC_TOP + 1 + i
        ws[f'A{r}'] = f'={S}!D{SRC_FIRST + i}'
        ws[f'B{r}'] = f'={S}!E{SRC_FIRST + i}'
        ws[f'C{r}'] = f'=COUNTIF({sl("C")},A{r})'
        ws[f'D{r}'] = f'=SUMIF({sl("C")},A{r},{sl("First for this source (helper)")})'
        ws[f'E{r}'] = f'=IF(COUNTIF({sl("B")},"?*")=0,"",C{r}/COUNTIF({sl("B")},"?*"))'
        for cc in range(1, 6):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.font, cell.fill = K.BORDER, K.f(10, cc == 1), K.FORMULA_FILL
        ws[f'E{r}'].number_format = '0%'
    gr = SRC_TOP + len(SOURCES) + 3
    ws.cell(row=gr - 1, column=1, value='BY SOURCE GROUP').font = K.f(10, True, K.DEEP)
    head_cells(ws, gr, 1, ['Group', 'Sightings', 'Share'])
    for i, grp in enumerate(['Search', 'AI engine', 'Community', 'Customers']):
        r = gr + 1 + i
        ws[f'A{r}'] = grp
        ws[f'B{r}'] = f'=COUNTIF({sl("Source group")},A{r})'
        ws[f'C{r}'] = f'=IF(SUM($B${gr + 1}:$B${gr + 4})=0,"",B{r}/SUM($B${gr + 1}:$B${gr + 4}))'
        for cc in range(1, 4):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.font, cell.fill = K.BORDER, K.f(10, cc == 1), K.FORMULA_FILL
        ws[f'C{r}'].number_format = '0%'
    chart(ws, 'Open questions by cluster (gaps + partial)', 'Questions', 1, [8], CL_TOP + 1, CL_TOP + len(CLUSTERS), 'M4', ['E07A5F'], True, h=8, w=17)
    return ws, gr


def dashboard_sheet(wb, gr):
    ws = wb.create_sheet('Dashboard')
    ws.sheet_view.showGridLines = False
    K.title_block(ws, 'Dashboard', 'Everything here calculates from the other tabs. Nothing to type.')
    for col, w in zip('ABCDEFGHIJ', [50, 13, 3, 8, 46, 26, 9, 14, 3, 3]):
        ws.column_dimensions[col].width = w
    APF, APR = f"{APS}!$F${AP_FIRST}:$F${AP_LAST}", f"{APS}!$R${AP_FIRST}:$R${AP_LAST}"
    nq = f'COUNTIF({qb("A")},"?*")'
    kpis = [
        ('Questions in the bank', f'={nq}', '0'),
        ('Active questions', f'=COUNTIF({qb("K")},"Yes")', '0'),
        ('Questions with enough evidence', f'=COUNTIF({qb("Confidence")},"Enough evidence")', '0'),
        ('Sightings logged', f'=COUNTIF({sl("B")},"?*")', '0'),
        ('Sightings in AI engines', f'=COUNTIF({sl("Source group")},"AI engine")', '0'),
        ('Share of sightings from AI engines', f'=IFERROR(B9/B8,"")', '0%'),
        ('Conversational questions (share of the bank)', f'=IFERROR(COUNTIF({qb("Style")},"Conversational")/{nq},"")', '0%'),
        ('Gaps: no answer on your site', f'=COUNTIF({qb("Status")},"Gap*")', '0'),
        ('of which brand list questions', f'=COUNTIF({qb("Status")},"Gap: brand*")', '0'),
        ('Partial answers to expand', f'=COUNTIF({qb("Status")},"Partial*")', '0'),
        ('Covered questions', f'=COUNTIF({qb("Status")},"Covered*")', '0'),
        ('Average demand score (questions with enough evidence)', f'=IFERROR(AVERAGEIF({qb("Confidence")},"Enough evidence",{qb("Demand score (0 to 100)")}),"")', '0'),
        ('Sub questions mapped', f'=COUNTIF({fo("A")},"?*")', '0'),
        ('Sub questions your pages cover', f'=IFERROR(SUM({fo("H")})/B17,"")', '0%'),
        ('P1 questions (work on now)', f'=COUNTIF({qb("Priority")},"P1*")', '0'),
        ('Answers planned and open', f'=COUNTIF({APF},"To do")+COUNTIF({APF},"Doing")', '0'),
        ('Answers published', f'=COUNTIF({APF},"Done")', '0'),
        ('Published answers that are working', f'=COUNTIF({APR},"Up*")+COUNTIF({APR},"New*")+COUNTIF({APR},"Cited*")', '0'),
        ('Cluster with the most open questions', f'=INDEX({CLS}!$A${CL_TOP + 1}:$A${CL_TOP + 12},MATCH(MAX({CLS}!$H${CL_TOP + 1}:$H${CL_TOP + 12}),{CLS}!$H${CL_TOP + 1}:$H${CL_TOP + 12},0))', '@'),
        ('Questions not seen for a long time (check again)', f'=COUNTIF({qb("Days since last seen")},">"&{STALE})', '0'),
    ]
    ws['A4'] = 'KEY NUMBERS'
    ws['A4'].font = K.f(10, True, K.DEEP)
    for i, (label, fml, fmt) in enumerate(kpis):
        r = 5 + i
        ws.cell(row=r, column=1, value=label).font = K.f(10)
        cell = ws.cell(row=r, column=2, value=fml)
        cell.number_format, cell.font, cell.fill, cell.border = fmt, K.f(11, True), K.FORMULA_FILL, K.BORDER
        cell.alignment = Alignment(horizontal='right')
    ws['D4'] = 'TOP 10 QUESTIONS TO ANSWER (by opportunity score)'
    ws['D4'].font = K.f(10, True, K.DEEP)
    heads = ['ID', 'Question', 'Status', 'Score', 'Priority']
    cols = ['A', 'B', 'Status', 'Opportunity score (0 to 100)', 'Priority']
    head_cells(ws, 5, 4, heads)
    rk = qb('Rank (helper)')
    for k in range(1, 11):
        r = 5 + k
        mt = f'MATCH(LARGE({rk},{k}),{rk},0)'
        for j, col in enumerate(cols):
            cell = ws.cell(row=r, column=4 + j, value=f'=IFERROR(INDEX({qb(col)},{mt}),"")')
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(9, j == 1)
            cell.alignment = Alignment(wrap_text=j in (1, 2, 4), vertical='top')
            cell.number_format = {3: '0'}.get(j, '@')
        ws.row_dimensions[r].height = 30
    top = 28
    ws.cell(row=top - 1, column=1, value='QUESTIONS BY STATUS').font = K.f(10, True, K.DEEP)
    head_cells(ws, top, 1, ['Status', 'Questions'])
    for i in range(len(STATUSES)):
        r = top + 1 + i
        ws.cell(row=r, column=1, value=f'={S}!D{ST_FIRST + i}')
        ws.cell(row=r, column=2, value=f'=COUNTIF({qb("Status")},A{r})')
        for cc in (1, 2):
            cell = ws.cell(row=r, column=cc)
            cell.border, cell.fill, cell.font = K.BORDER, K.FORMULA_FILL, K.f(10, cc == 1)
    t2 = top + len(STATUSES) + 4
    ws.cell(row=t2 - 1, column=1, value='SIGHTINGS BY SOURCE GROUP').font = K.f(10, True, K.DEEP)
    head_cells(ws, t2, 1, ['Group', 'Sightings'])
    for i in range(4):
        r = t2 + 1 + i
        ws.cell(row=r, column=1, value=f'={CLS}!A{gr + 1 + i}').border = K.BORDER
        cell = ws.cell(row=r, column=2, value=f'={CLS}!B{gr + 1 + i}')
        cell.border, cell.fill = K.BORDER, K.FORMULA_FILL
    chart(ws, 'Questions by status', 'Questions', 1, [2], top + 1, top + len(STATUSES), 'D18', ['E07A5F'], True, h=9, w=18)
    chart(ws, 'Where questions were found', 'Sightings', 1, [2], t2 + 1, t2 + 4, 'D37', [K.GREEN], False, w=18)
    return ws


def build(path, asset, url):
    wb = K.new_book()
    bank_sheet(wb)
    _, rows = log_sheet(wb)
    fanout_sheet(wb)
    _, gr = clusters_sheet(wb)
    plan_sheet(wb)
    dashboard_sheet(wb, gr)
    settings_sheet(wb)
    K.prompts_sheet(wb, asset['prompts'], url)
    K.checklist_sheet(wb, list(asset['checklist']))
    K.sources_sheet(wb, asset['sources'], [
        ('Demo data', 'TrekNest, its website, every question wording, sighting, search number, sub question and impression count in the demo are fictional and illustrative. The trek and place names are real places used only as examples; nothing here describes real treks or real companies.', ''),
        ('Rules, weights and hours', 'The 3 sighting minimum, the full marks levels, the 8 word conversational rule, the 60 percent sub question rule, the opportunity weights, the priority thresholds and the hours per action are assumptions of this kit. Tune them on Settings.', ''),
        ('Query fan out', 'Google says AI Overviews and AI Mode may use a query fan out technique, issuing multiple related searches across subtopics and data sources to develop a response.', 'https://developers.google.com/search/docs/appearance/ai-features'),
        ('Longer questions', 'Google reported in May 2026 that the average AI Mode search is triple the length of a traditional Search query.', 'https://blog.google/products-and-platforms/products/search/ai-mode-us-insights/'),
        ('Grounding queries', 'Bing Webmaster Tools AI Performance shows a sample of the key phrases the AI used when retrieving content it cited in Copilot and Bing AI answers.', 'https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview'),
        ('AI impressions', 'The Search Console generative AI performance report shows impressions of links to your site in AI Overviews and AI Mode by page, country, date and device. It has no query dimension, so measure by page.', 'https://support.google.com/webmasters/answer/16984139'),
    ])
    K.start_here(
        wb, 'Answer Engine Research Kit',
        [
            'This workbook finds and ranks the questions people ask Google, AI Mode, ChatGPT, Perplexity, Gemini and Copilot about your topic. You log every place you see a question, in the exact words people used, and check what AI answers show today and who they cite.',
            f'The sheet counts sightings, source types and AI engine sightings, maps the sub questions engines explore, scores demand and opportunity, picks the best answer format and gives every question a status, a next action and a priority. A worked demo for a fictional trek company ({len(QUESTIONS)} questions, {len(rows)} sightings, {len(FANOUT)} sub questions, {len(PLAN)} planned answers) shows every formula working.',
        ],
        [
            ('Question Bank', 'One row per question, 500 rows ready. Cluster, type, funnel, value, what AI answers show, who they cite and your coverage, plus sightings, demand, format, opportunity, status and priority.'),
            ('Sightings Log', 'One row each time you see a question, 1,000 rows ready. Where you found it, the exact wording and searches if known. Checks every row.'),
            ('Fan-out Map', 'The sub questions around each main question and whether your page covers them. 300 rows ready.'),
            ('Clusters', 'Questions, sightings, gaps and the top question for each topic cluster, and sightings by source, with a chart.'),
            ('Answer Plan', 'The answers to write or improve, with format, hours, a weekly hours check and a before and after result.'),
            ('Dashboard', '20 key numbers, the top 10 questions to answer, questions by status and where questions were found, with charts.'),
            ('Settings', 'Your site, rules, opportunity weights, question types and formats, sources, actions and hours, statuses and lists.'),
            ('AI Prompts', 'Prompts for ChatGPT, Claude or Gemini to find questions, group them, map sub questions and draft answers.'),
            ('Checklist', 'The whole research cycle as a tick list with automatic progress.'),
            ('Sources', 'Where facts come from and which numbers are assumptions.'),
        ],
        [
            'Look at the demo on every tab. Then clear the yellow demo cells on Question Bank, Sightings Log, Fan-out Map and Answer Plan.',
            'On Settings, type your website, set today\'s date and add your topic clusters.',
            'Collect questions from Search Console, People also ask, AI follow ups, Bing grounding queries, forums and your sales and support team. Add each new one to the Question Bank.',
            'Log every place you see a question on the Sightings Log, in the exact words used.',
            'For each question, check what AI answers show and who they cite, then rate your own page: None, Partial or Full.',
            'Map the sub questions of your top questions on the Fan-out Map. Then plan answers on the Answer Plan within your weekly hours.',
            'Every month add new sightings and read the Dashboard. 30 days after an answer goes live, add AI impressions before and after.',
        ],
        url,
    )
    order = ['Start Here', 'Question Bank', 'Sightings Log', 'Fan-out Map', 'Clusters', 'Answer Plan', 'Dashboard', 'Settings', 'AI Prompts', 'Checklist', 'Sources']
    wb._sheets = [wb[n] for n in order]
    wb.active = 0
    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = K.GREEN if ws.title in order[:7] else 'A6EF39'
    wb.save(path)


PREVIEW = {'sheet': 'Question Bank', 'header_row': 4, 'rows': 12,
           'cols': [1, 2, 3, len(QB_IN) + 3, len(QB_IN) + 4, len(QB_IN) + 10, len(QB_IN) + 13, len(QB_IN) + 14],
           'formula_idx': [3, 4, 5, 6, 7]}


def values(wb):
    q = wb['Question Bank']
    out = {}
    for i in range(len(QUESTIONS)):
        r = QB_FIRST + i
        out[QUESTIONS[i][0]] = {h: q[f'{QC[h]}{r}'].value for h in QB_HEAD}
    return out


def check(wb):
    """Assert the worked examples used in the guide."""
    v = values(wb)
    q1 = v['Q01']
    assert q1['Words'] == 9 and q1['Style'] == 'Conversational', (q1['Words'], q1['Style'])
    assert q1['Sightings'] == 6 and q1['Source types'] == 5 and q1['AI engine sightings'] == 2 and q1['Monthly searches (best known)'] == 700, q1
    assert q1['Demand score (0 to 100)'] == 91 and q1['Opportunity score (0 to 100)'] == 83, (q1['Demand score (0 to 100)'], q1['Opportunity score (0 to 100)'])
    assert q1['Sub questions mapped'] == 5 and abs(q1['Sub questions covered'] - 0.5) < 1e-9 and q1['Status'] == 'Partial: expand the answer' and q1['Priority'] == 'P1: now', q1
    assert q1['Days since last seen'] == 13 and q1['Confidence'] == 'Enough evidence'
    q2 = v['Q02']
    assert q2['Opportunity score (0 to 100)'] == 97 and q2['Status'] == 'Gap: no answer on your site', q2
    q9 = v['Q09']
    assert q9['Status'] == 'Gap: brand list question' and q9['Opportunity score (0 to 100)'] == 81 and q9['Priority'] == 'P1: now', q9
    q5 = v['Q05']
    assert q5['Status'] == 'Covered: fill sub questions' and abs(q5['Sub questions covered'] - 0.5) < 1e-9 and q5['Opportunity score (0 to 100)'] == 63 and q5['Priority'] == 'P2: this month', q5
    assert v['Q04']['Status'] == 'Covered: keep it fresh' and v['Q04']['Priority'] == 'Maintain'
    assert v['Q20']['Status'] == 'No evidence yet' and v['Q21']['Status'] == 'Weak evidence: look for more' and v['Q21']['Confidence'] == 'Need 2 more sightings'
    assert v['Q22']['Status'] == 'Paused'
    ap = wb['Answer Plan']
    res = [ap[f'R{AP_FIRST + i}'].value for i in range(len(PLAN))]
    assert res[5] == 'Up 86%: keep going' and res[6] == 'Wait: 20 days left' and res[7] == 'Flat: improve the answer' and res[0] == 'Not done yet', res
    assert ap['U6'].value == 8 and ap['U7'].value == 12 and ap['W7'].value == 'Over capacity by 2 hours', (ap['U6'].value, ap['U7'].value, ap['W7'].value)
    sw = wb['Sightings Log']
    for r in range(SL_FIRST, SL_LAST + 1):
        if sw[f'B{r}'].value is None:
            break
        assert sw[f'{GC["Data check"]}{r}'].value == 'OK', (r, sw[f'{GC["Data check"]}{r}'].value)
    fw = wb['Fan-out Map']
    for r in range(FO_FIRST, FO_FIRST + len(FANOUT)):
        assert fw[f'I{r}'].value == 'OK', r
    dsh = wb['Dashboard']
    k = {dsh.cell(row=r, column=1).value: dsh.cell(row=r, column=2).value for r in range(5, 25)}
    assert k['Questions in the bank'] == len(QUESTIONS) and k['Sightings logged'] == 73 and k['Sightings in AI engines'] == 24 and round(k['Share of sightings from AI engines'], 2) == 0.33, k
    cl = wb['Clusters']
    top = {cl[f'A{r}'].value: (cl[f'B{r}'].value, cl[f'H{r}'].value, cl[f'K{r}'].value) for r in range(CL_TOP + 1, CL_TOP + 1 + len(CLUSTERS))}
    assert wb['Settings']['E11'].value == 100
    return v, k, top
