# Search Console Insights: AI prompt pack

From Brandella Journal, free to use. Full guide: https://brandella.in/resources/seo-aeo-assets/search-console-insights/

Replace the parts in [square brackets] before you paste a prompt into ChatGPT, Claude or Gemini. Always check the output against real data.

## 1. Write a regex for a query group

```
Write a Search Console regex (RE2 syntax) that matches queries about [topic], including these variants: [list]. Exclude queries about
[unrelated topic]. Give 5 queries it should match and 5 it should not.
```

## 2. Build a brand regex

```
My brand is [brand]. Product names: [list]. Common misspellings I have seen: [list]. Write one case insensitive RE2 regex that matches
all of them as whole words, and list 5 near misses it should not match.
```

## 3. Explain a regex

```
Explain in plain words what this regex matches, part by part, and give 3 examples that match and 3 that do not: [paste regex].
```

## 4. Fix a regex that matches nothing

```
This Search Console regex returns no rows: [paste]. These queries should match: [paste 5]. Find the problem (escaping, anchors, case,
unsupported syntax) and give a corrected pattern.
```

## 5. Group queries by theme

```
Here are 200 queries with clicks and impressions: [paste]. Group them into 8 to 12 themes. For each theme give total clicks, total
impressions and a regex that captures the theme in Search Console.
```

## 6. Spot cannibalisation

```
Here are queries with the pages that rank for them: [paste query, page, clicks, position]. List queries where two or more pages compete,
say which page should own each query and why, and what to do with the other page.
```

## 7. Rewrite a low CTR title

```
Query: [query]. Page: [URL]. Position: [position]. CTR: [ctr]. Current title: [title]. Current description: [description]. Write 5 new
titles under 60 characters and 3 descriptions under 155 characters that match the query and give a real reason to click. No clickbait.
```

## 8. Improve a striking distance page

```
My page [URL] ranks at [position] for [query]. Here is the page outline: [paste headings]. Here are the top 3 results' outlines: [paste].
What is missing from my page? Give the 5 changes with the biggest effect first.
```

## 9. Answer a question gap

```
People search "[question]" and my site ranks at [position]. Write a direct answer of 40 to 60 words, then 3 supporting points, from
these facts only: [paste facts]. Suggest which existing page should hold it.
```

## 10. Investigate a decline

```
Query [query] fell from [clicks before] to [clicks after] clicks and from position [before] to [after] between [period 1] and [period 2].
List the likely causes to check, in order, and what evidence in Search Console or on the results page would confirm each one.
```

## 11. Separate seasonality from loss

```
Here are monthly clicks for [query or page] for 16 months: [paste]. Is the recent drop seasonal, a trend or a one time event? Explain
your reasoning and what to compare next.
```

## 12. Read the AI report next to the Performance report

```
Here are my pages with Performance report clicks and impressions and the Generative AI report impressions and clicks: [paste]. Which
pages get AI visibility without clicks, and which lose classic clicks while AI impressions rise? What should I check on each?
```

## 13. Find question queries for FAQ content

```
From these queries [paste], list the real questions people ask, merge near duplicates, and group them by the page that should answer
each one: [list of pages].
```

## 14. Plan internal links for striking distance pages

```
These pages rank between 4 and 20 for their main query: [paste page, query]. Here are my other pages with their topics: [paste].
Suggest 3 internal links to each striking distance page, with a natural anchor text.
```

## 15. Prioritise the Action Plan

```
Here are my top 20 Action Plan rows: [paste]. I have [hours] hours this month. Pick the work that gives the most value for the time,
explain the order, and say what to leave for next month.
```

## 16. Write a change log note

```
I changed [what] on [page] on [date] for [query]. Before (28 days): [clicks, position]. After (28 days): [clicks, position]. Write a
2 sentence note on whether it worked, with any caveats such as seasonality or a core update.
```

## 17. Explain branded and non branded trends

```
Branded clicks went from [a] to [b] and non branded clicks from [c] to [d] over [period]. Explain what each trend likely means for
the business in plain words, and what to watch next month.
```

## 18. Write the monthly Search Console report

```
Here are this month's Dashboard numbers and top 10 Action Plan rows: [paste]. Write a short report for a manager: what changed, what we
fixed, what worked, and the next 3 actions. Under 200 words.
```

## 19. Workflow 1 of 5: brief the assistant

```
You are my Search Console analyst. Site: [domain], [what we do]. Brand terms: [list]. Money pages: [list]. Rules: never invent numbers,
always say which rows a claim comes from, keep branded and non branded data apart. Confirm, then wait.
```

## 20. Workflow 2 of 5: group the export

```
Here is my query and page export for two periods: [paste]. Group the rows by theme and query type (question, comparison, template or
tool, commercial, topic) and give totals for each group.
```

## 21. Workflow 3 of 5: find the quick wins

```
Using these rules: striking distance = positions 4 to 20; low CTR = positions 1 to 10 with CTR well below the rest of my site at that
position; decline = clicks down 30% or more. List the top 15 quick wins with the query, page, rule and estimated extra clicks.
```

## 22. Workflow 4 of 5: draft the fixes

```
For each quick win, draft the fix: new titles and descriptions for low CTR rows, missing sections for striking distance rows, and an
answer paragraph for question rows. Use only facts from my pages: [paste page summaries].
```

## 23. Workflow 5 of 5: write the summary

```
Write the monthly summary: the 3 biggest opportunities, the fixes planned, what to measure and when to review each change (28 days
after it goes live). Under 200 words.
```
