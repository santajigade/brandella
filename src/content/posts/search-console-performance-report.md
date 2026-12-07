---
title: "Search Console Performance Report: How to Read and Use It"
slug: "search-console-performance-report"
date: "2026-10-01T05:15:52"
updated: "2026-12-07T08:49:00+05:30"
author: "santajigade"
categories: ["google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Search Console", "Performance report", "CTR", "average position", "SEO reporting"]
description: "Search Console performance report guide: what clicks, impressions, CTR and position mean, how to filter and export the data, and how to find quick wins."
focusKeyword: "search console performance report"
takeaways:
  - "The Performance report shows clicks, impressions, CTR and average position for Google Search, split by query, page, country, device, search appearance and date."
  - "Average position is the topmost spot your link held for each query, averaged, so one number can hide a first place and a twentieth place."
  - "The quickest wins are queries at average position 4 to 15 with real impressions, because Google already shows the page but it misses the top three."
  - "The web interface shows and exports up to 1,000 rows and keeps 16 months of data, so export monthly or set up the bulk export to BigQuery."
  - "AI Overviews and AI Mode now have their own Generative AI performance report with clicks, impressions and CTR, which helps explain falling CTR."
image: "/wp-content/uploads/2026/10/search-console-performance-report.webp"
imageAlt: "search console performance report"
words: 3087
views: 17
kind: "guide"
format: "md"
---

The Search Console performance report shows how your site does in Google Search: how many people saw your pages (impressions), how many clicked (clicks), the share who clicked (CTR) and where you ranked on average (position). You can split those numbers by query, page, country, device, search appearance and date, and filter or compare any of them.

Below we go through each part of the report, then turn it into a short list of pages to fix. The facts come from Google's own Search Console Help pages, checked in December 2026, plus two large click through rate studies.

If your property is not set up yet, start with our guide to [Search Console setup and AI powered configuration](/google-search-console-ai-powered-configuration/), then come back here.

![Search Console performance report numbers to know: 4 metrics, 6 table tabs, 1,000 rows in the interface and 16 months of history](/images/infographics/ig-search-console-performance-report-1.webp)

## What the Search Console performance report shows

Google's [Performance report help page](https://support.google.com/webmasters/answer/7576553) says the report shows how your search traffic changes over time, where it comes from, which queries bring people in and which pages have the highest and lowest click through rate. It opens on the last three months of click and impression data for your site.

The screen has two parts. The chart at the top shows your totals over time. The table below breaks those totals down by one dimension at a time, and both respond to the filters you set at the top.

The data comes from Google's own records of searches, not from a third party estimate, so it is the best place to start any SEO review.

### Search types you can choose

The Search type filter is always on, and it decides which part of Google you are looking at. Google lists five options:

| Search type | What it covers |
|---|---|
| Web: text-based | Queries typed into the normal search bar |
| Web: multimodal | Image based searches such as Google Lens, Circle to Search, uploaded images and Chrome image search |
| Image | The Google Images tab |
| Video | The Google Videos tab |
| News | The News tab and the news view in Search results |

Discover and Google News have separate reports. Google's common tasks help page says you cannot combine Search, News and Discover in the browser, so export each one if you want to compare them.

### Date ranges and the 24 hour view

The date filter is also always on. Besides the usual ranges, there is a 24 hour view that shows hourly points, including preliminary data that is still being collected.

You can group the chart by day, week or month. Weekly and monthly views smooth out the normal up and down between weekdays and weekends, which makes real trends easier to see.

## How to open the report in 5 steps

1. Sign in to Google Search Console and pick your property.
2. Click **Performance** in the left menu, then **Search results**.
3. Above the chart, click the four metric boxes (Total clicks, Total impressions, Average CTR, Average position) so all four show.
4. Set the date range. Use the last 28 days for weekly checks and 3 to 6 months when you look for patterns.
5. Choose a table tab (Queries, Pages, Countries, Devices, Search appearance or Dates) and click any column heading to sort.

Clicking a row in the table adds it as a filter. So clicking a query and then opening the Pages tab shows which of your pages appear for that query.

## The four metrics in the Search Console performance report

Every number in the report comes down to four metrics. Google defines each one on its [impressions, position and clicks help page](https://support.google.com/webmasters/answer/7042828?hl%3Den).

| Metric | Google's meaning | What to watch for |
|---|---|---|
| Clicks | A click that takes the user out of Google Search, Discover or News to your site | Clicks that stay flat while impressions rise |
| Impressions | A user saw, or could have seen, a link to your site | High impressions with very few clicks |
| CTR | Clicks divided by impressions | A rate far below others at the same position |
| Average position | Your topmost position for each query, averaged across queries | Pages sitting just below the top three |

Clicks that keep the user inside Google, such as a query refinement, do not count. A plain visible URL under a blue link is not counted as an impression, because only real links count.

### When an impression counts

In general, an impression counts when your link is on the results page the user loaded, even if they never scroll down to it. There are exceptions:

- **Carousels:** the item must be scrolled into view inside the carousel.
- **People also ask and FAQ style results:** the impression counts only when the user expands the section.
- **Image search tab and infinite scroll:** the item must be scrolled into view.
- **Discover:** one impression per result per session, even if the user scrolls back.

That is how a page can collect thousands of impressions and almost no clicks. Being on page one but at the bottom still counts as seen.

### How average position is calculated

Position is counted from top to bottom on the main side of the page, then top to bottom on the side panel. For each query, Google takes the topmost spot your link held, then averages those spots across all queries.

Google gives a simple example: a link at position 2 for one query and position 3 for another has an average position of 2.5. A whole AI Overview takes one position, and every link inside it gets that same position. Ads do not take a position.

Position 11 does not always mean page two. Google notes it could be the top right spot in a knowledge panel on desktop, or the first result on the second page.

### Property versus page totals

The chart counts by property. If two of your pages show for the same search, that is one impression for your site, and the topmost position is the one reported.

The table works differently. On the Queries, Countries, Devices and Dates tabs it also counts by property, but on the Pages and Search appearance tabs it counts by page. Google's About the data help page uses this example: three of your URLs appear for "fun pets for children" at positions 1, 2 and 3, and the user clicks all of them.

| View | Impressions | CTR | Position |
|---|---|---|---|
| By property (chart, Queries tab) | 1 | 100% | 1 |
| By page (Pages tab) | 1 for each URL | 33% for each URL | 2 on average |

So totals in the chart and the table can differ, and that is normal. CTR and average position are usually higher when you look at property totals.

## Dimensions: what each tab tells you

Each tab answers a different question. Google's dimensions help page adds a few details that trip people up.

| Tab | What it groups by | Detail to know |
|---|---|---|
| Queries | The search terms that led to your site | Rare queries are hidden to protect privacy; not available for multimodal search |
| Pages | The final URL after redirects | Clicks on a duplicate URL count toward the canonical URL |
| Countries | Country where the search was made | Country level only, no cities |
| Devices | Desktop, tablet or mobile | Useful to spot mobile only problems |
| Search appearance | Result type, such as rich results | Counts by page; you cannot filter by more than one at a time |
| Dates | Day, week (Sunday to Saturday) or month | All dates use Pacific Time, except the 24 hour view |

If a page you expect to see is missing, check its canonical URL. Our walkthrough of the [URL Inspection tool](/url-inspection-tool-diagnose-indexing-problems/) shows how to find which URL Google treats as the main one and why a page is not indexed.

### The branded and non-branded filter

Since 2025 the Query filter has a Branded and Non-branded option. Google says the data starts on 11 March 2025, it is not available for sub-properties or sites with few impressions, and some queries may be classed wrongly.

Use it before you hunt for SEO opportunities, because brand searches have high CTR and hide the generic queries you can actually grow. Our guide to the [branded vs non-branded filter](/branded-queries-filter-in-search-console/) walks through it step by step.

## Filters, regex and comparisons

You can stack several filters. Google's [advanced filtering help page](https://support.google.com/webmasters/answer/17011165) gives the example of country equals USA and device equals Mobile, so the table only shows rows that match both.

Query and page filters offer "contains", "does not contain", "exact" and "Custom (regex)". Text matching is not case sensitive. Regex uses RE2 syntax and is a partial match unless you add `^` or `$`.

Here are regex filters that work in the Query filter:

```
Questions:              ^(how|what|why|when|where|which|who|can|does|is)\b
Brand variants:         brandella|brandela|brandella journal
Comparison searches:    \b(vs|versus|alternative|alternatives)\b
Case sensitive match:   (?-i)SEO
```

For the Page filter, a regex such as `/blog/|/guides/` shows only URLs in those two folders. Use "Doesn't match regex" to exclude a pattern instead.

### Comparison mode

Pick **Compare** in the filter box to put two values side by side: two date ranges, two countries, two devices, two pages or two search types. The table then shows a Difference column, and sorting by it shows what changed most.

Only one comparison can run at a time. When you compare date ranges, Google suggests weekly or monthly grouping to remove the day of week effect, and you should always compare periods of the same length.

## What is a good CTR in Search Console?

There is no single good number, because CTR depends on position, the type of query and what else Google shows on the page. Two studies give a useful frame.

[Backlinko's study of about 4 million Google results](https://backlinko.com/google-ctr-stats?preview=true) found the first result gets a 27.6% CTR, the top three results take 54.4% of all clicks and only 0.63% of searchers click anything on page two. It uses Search Console data supplied through Semrush.

For whole sites, [Ahrefs' 2026 CTR study](https://ahrefs.com/blog/ctr-study) of 422,421 websites found a typical site wide CTR of 1% to 2%. Ahrefs suggests aiming above the median for your industry rather than chasing one fixed number.

### Why CTR falls even when rankings hold

AI Overviews change the maths. In the same Ahrefs study, clicks to the top organic result fell about 58% when an AI Overview appeared, up from about 34.5% in its earlier study. AI Overviews showed on 57.9% of question queries.

So a lower CTR at the same position does not always mean your title got worse. Check whether an AI Overview now sits above you before you rewrite anything.

## Find quick wins: queries at position 4 to 15

This is where the report earns its keep. You look for queries where Google already shows your page fairly high but not in the top three, where most clicks go.

![Steps to find quick wins in the Search Console performance report: last 3 months, Queries tab, sort by impressions, keep position 4 to 15, drop tiny queries, find the page, add the exact phrase, compare later](/images/infographics/ig-search-console-performance-report-2.webp)

Search Engine Journal calls these striking distance keywords and defines them as positions 4 to 20 in its Python tutorial, adding that the range should be adjusted for each site. SEOTesting uses positions 11 to 30 instead, aiming to move page two queries onto page one. We use 4 to 15, because those pages are close enough that one focused edit can move them.

### A worked example

Say your Queries tab shows these three rows for the last three months:

| Query | Impressions | Clicks | CTR | Position | Action |
|---|---|---|---|---|---|
| search console performance report | 3,400 | 44 | 1.3% | 7.2 | Top priority: big volume, close to the top |
| what is average position in gsc | 620 | 9 | 1.5% | 11.8 | Add a clear answer section and a FAQ |
| gsc regex examples | 35 | 1 | 2.9% | 9.0 | Too few impressions, wait |

The first row is the best target. It has thousands of impressions, sits on page one and earns very few clicks. Click it, open the Pages tab to find the ranking page and check that the exact phrase appears in the title tag, the first paragraph and at least one heading.

The third row has too few impressions to judge. Our rule of thumb is to ignore queries with fewer than about 50 impressions over three months, because small numbers swing too much to act on.

Before you edit, confirm the search intent with a second tool. Our [keyword research tools comparison](/best-keyword-research-tools-compared/) covers the main options.

### Low CTR pages

Google's own tip for low CTR pages is simple: select CTR, open the Pages tab and sort by CTR from lowest. Then update the title and description, or make the content match the queries people actually use.

## Data limits and how to export

The report does not show everything, and knowing where it stops saves you from chasing problems that are not real.

| Limit | What it means | Workaround |
|---|---|---|
| 1,000 rows | The interface and the spreadsheet export show up to 1,000 rows per table | Use the Search Console API or bulk data export |
| 16 months | Older data is removed | Export monthly to keep an archive |
| 2 to 3 days lag | Google says collected data is normally ready in 2 to 3 days | Use the 24 hour view for very recent trends |
| Anonymized queries | Rare queries are hidden for privacy | Look at page totals for the full count |
| Preliminary data | The newest data can still change, shown as a dotted line | Wait before you judge the last day |

Anonymized queries count in the chart totals but drop out once you apply a query filter. That is why the sum of your query rows almost never equals the page total, as SEOTesting also points out.

### Export options

The Export button above the table downloads the chart and table data. Values shown as "~" or "-" become zeros in the file, so do not read those as real zeros.

For more than 1,000 rows, you have two routes. The Search Console API lets you pull data with code, and our guide to [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/) shows how. The bulk data export sends a daily copy of your data to Google BigQuery.

Google's bulk export setup page says you need a Google Cloud project with billing, the first export runs up to 48 hours after setup and it only includes data from the day of the export onward. Storage and queries cost money beyond a free level, so it suits larger sites.

## The Generative AI performance report (2026)

AI search now has its own report. The [Generative AI performance report](https://support.google.com/webmasters/answer/16984139?hl=en) covers AI Overviews and AI Mode, and Google says it reached all properties worldwide by 31 August 2026.

It shows clicks, impressions and CTR from those AI features, with Pages, Countries, Dates and Devices tabs. It does not cover Search Labs experiments or the Gemini app, and the usual 1,000 row table limit applies. If the report is missing, your property probably has too few impressions in AI features.

Google added clicks and CTR to this report in December 2026. Our news story on [Search Console AI clicks going live](/search-console-ai-clicks-live/) explains what changed and how to compare AI CTR with your normal search CTR.

## A monthly Performance report checklist

Run this once a month. It takes about 30 minutes for a small site.

- Compare the last 28 days with the previous 28 days, and the last 3 months with the same 3 months last year.
- Sort by the Difference column on the Pages tab to find the biggest winners and losers.
- Turn on the Non-branded filter and list queries at position 4 to 15 with real impressions.
- Sort Pages by CTR from lowest and pick two titles and descriptions to rewrite.
- Check the Devices tab for pages that do much worse on mobile than on desktop.
- Open the Generative AI performance report and note pages that earn AI impressions.
- Export the Queries and Pages tables and save them in a dated folder.
- Write down what you changed and when, so you can match it to future changes in the chart.

## Common mistakes when reading the report

**Judging a page by clicks alone.** Compare its CTR with other pages at a similar position before you call it a failure.

**Acting on tiny numbers.** A query with 12 impressions can show 0% CTR one month and 25% the next. Wait for a bigger sample.

**Comparing periods of different lengths.** Thirty one days against twenty eight days will always look like growth. Use the Compare option with equal periods.

**Forgetting that position is an average.** A page at position 6 might rank first for one query and twentieth for another. Look at the Queries tab for that page.

**Mixing property and page totals.** The chart and the Pages tab count differently, so their totals will not match.

**Reading "~" or "-" as zero.** These mean the data is not available, not that nothing happened.

**Treating a missing page as a ranking problem.** If a page has no data at all, it is usually an indexing issue, so check indexing first.

## FAQ about the Search Console performance report

### What is the Search Console performance report used for?

It shows how your site appears and performs in Google Search, with clicks, impressions, CTR and average position broken down by query, page, country, device, search appearance and date. Use it to find which pages earn clicks, which only earn impressions and what changed after an update.

### What does average position mean in Google Search Console?

It is the topmost position your link held for each query, averaged across all queries where it got an impression. A position of 2 for one query and 3 for another gives 2.5.

### Why are my impressions high but clicks low?

Your page may rank low on page one, sit below an AI Overview or have a title that does not match the query. Check the average position and CTR together for those queries, then improve the title and description.

### How do I export more than 1,000 rows from Search Console?

The interface and its export stop at 1,000 rows. To get more, use the Search Console API, a tool built on it, or the bulk data export to BigQuery.

### How often is Performance report data updated?

Google says collected data is normally available in 2 to 3 days. The newest data can be preliminary and change, and the 24 hour view shows hourly data for the most recent day.

### How far back does Search Console data go?

The Performance report keeps 16 months of data. Export your tables every month if you want a longer history.

### Does the Performance report include AI Overviews and AI Mode?

AI Overviews and AI Mode have their own Generative AI performance report with clicks, impressions and CTR. In the main report, a whole AI Overview counts as one position, and every link inside it shares that position.
