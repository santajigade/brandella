# GA4 Dashboards: AI prompt pack

From Brandella Journal, free to use. Full guide: https://brandella.in/resources/seo-aeo-assets/ga4-dashboards/

Replace the parts in [square brackets] before you paste a prompt into ChatGPT, Claude or Gemini. Always check the output against real data.

## 1. Read a landing page export

```
Here is a GA4 export of organic landing pages for [this period] and [previous period] with sessions, engaged sessions, key events and
revenue: [paste]. List the 10 biggest changes in sessions and in key event rate, and say which matter most for revenue.
```

## 2. Explain a traffic drop

```
Organic sessions to [page] fell from [number] to [number]. Search Console shows these queries for both periods with clicks, impressions
and position: [paste]. What most likely changed (rankings, demand, AI Overviews, CTR) and what should I check first?
```

## 3. Fix a leaking page

```
[Page URL] gets [sessions] organic sessions but an engagement rate of [rate]. The top queries are [list]. Here is the first screen of
text: [paste]. Rewrite the opening so it answers the search straight away and add one clear next step. Keep every fact.
```

## 4. Improve a low CTR result

```
[Page] ranks at average position [position] for [query] with a CTR of [ctr]. Current title: [title]. Current description: [description].
Write 5 titles under 60 characters and 3 descriptions under 155 characters that are accurate and earn the click.
```

## 5. Compare AI and search visitors

```
For these pages I have organic sessions, organic key events, AI assistant sessions and AI key events: [paste]. Which pages convert AI
visitors better or worse than search visitors, and what might explain it?
```

## 6. Find what assistants say about a page

```
Answer this question as you normally would and list the sources you would link: "[question the page answers]". (Run it in each
assistant that sends you traffic, and compare the answer with what [page URL] says.)
```

## 7. Build an AI source regex

```
Here are the session sources from GA4 for the last 3 months: [paste]. Which of them are AI assistants or AI search tools? Return a list
of domains and one RE2 regex for Session source that matches them and their subdomains.
```

## 8. Check a custom channel group

```
My GA4 custom channel group has these channels in this order with these rules: [paste]. Is any AI assistant traffic likely to fall into
Referral or Unassigned instead? Suggest the order and rules to fix it.
```

## 9. Investigate unassigned traffic

```
These session source / medium pairs show as Unassigned in GA4: [paste with sessions]. For each, say what probably caused it (missing UTM,
wrong medium value, app traffic) and how to fix the tagging.
```

## 10. Explain a tracking gap

```
[Page] shows [sessions] GA4 organic sessions but [clicks] Search Console clicks for the same dates. List the common causes (consent mode,
tags not firing, redirects that drop referrers, cross domain issues) and the checks to run in order.
```

## 11. Design an exploration

```
I want to answer this question in GA4: "[question]". Tell me which exploration technique to use, the exact dimensions, metrics, filters
and segments, and how to read the result.
```

## 12. Build a funnel exploration

```
My key events are [list]. Design a GA4 funnel exploration for organic and AI assistant sessions: the steps (event names), whether it
should be open or closed, the segments and what a healthy drop off looks like for [business type].
```

## 13. Group pages into page types

```
Here is a list of landing page paths: [paste]. Assign each to one page type: Home, Category, Product, Blog post, Guide, Tool or Other.
Return a two column table I can paste into the sheet.
```

## 14. Spot seasonal effects

```
Here are 24 months of organic sessions by month: [paste]. Which changes look seasonal and which look like real growth or decline?
Compare each month with the same month a year earlier.
```

## 15. Set sensible thresholds

```
My site gets about [sessions] organic sessions a month across [pages] pages, with a typical engagement rate of [rate] and key event
rate of [rate]. Suggest thresholds for declining, growing, leaking, converter and low CTR pages, and explain each.
```

## 16. Prioritise the action plan

```
Here are the top 15 Action Plan rows with status, sessions, Value Score and next action: [paste]. Group them into this week, this month
and later, with one line on why for each.
```

## 17. Write a page fix brief

```
Write a short brief for a writer to fix [page]: the problem from the dashboard ([status]), the top queries [list], what visitors want,
what to change on the page and how we will judge success next month.
```

## 18. Explain the dashboard to a manager

```
Here are this month's Dashboard key numbers: [paste]. Write 5 plain sentences for a manager: what happened, why, what AI assistants add,
what we will do and what we need from them.
```

## 19. Check data quality

```
Here are this month's Data check messages and any odd numbers I noticed: [paste]. Which ones could mislead the dashboard, and how do I
fix each one in GA4 or in the export?
```

## 20. Workflow 1 of 5: brief the assistant

```
You are my GA4 analyst. Site: [domain], [what we sell or do]. Key events: [list]. Periods: [this period] vs [previous period]. Rules:
only use the numbers I paste, show your working, and say when the data is too thin to judge. Confirm, then wait.
```

## 21. Workflow 2 of 5: read the export

```
Here are the Landing Pages rows with sessions, change, engagement rate, key event rate, AI sessions and status: [paste]. Find the 10
changes that matter most and group them by cause.
```

## 22. Workflow 3 of 5: explain the drops

```
For each declining page, here are the Search Console queries for both periods: [paste]. Explain the most likely cause for each page:
lower rankings, lower demand, a lower CTR, or AI features taking clicks.
```

## 23. Workflow 4 of 5: compare AI and search

```
Here are the pages with AI assistant sessions and key events: [paste]. Which assistants and pages bring valuable visits, and which
pages should we improve for AI visitors first?
```

## 24. Workflow 5 of 5: write the update

```
Write the monthly SEO and AI traffic update in under 250 words: headline numbers, the 3 biggest wins, the 3 biggest problems, the
actions for next month in order, and one question for the team.
```
