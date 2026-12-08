---
title: "Branded Query Classification: Why Branded Clicks Dropped"
slug: "branded-query-classification-search-console"
date: "2026-12-08T06:45:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Search Console", "Branded queries", "SEO reporting"]
description: "Google changed branded query classification in Search Console on December 5, 2026, so branded clicks and impressions may drop. What it means for reports."
focusKeyword: "branded query classification"
takeaways:
  - "Google says precision improvements in branded query classification may lower branded clicks and impressions in Search Console from December 5, 2026."
  - "Google says the change is internal to Search Console and does not affect Search."
  - "The note sits on Google's Data anomalies in Search Console page, dated December 5, 2026."
  - "Branded trend lines that cross December 5 now mix two classification methods, so comparisons need a note or a split."
image: "/images/covers/branded-query-classification-search-console.webp"
imageAlt: "Search Console branded query classification change on December 5, 2026"
format: "md"
---

If your branded clicks in Search Console dropped over the weekend, check the date before you check your brand. Google has added a note to its [Data anomalies in Search Console](https://support.google.com/webmasters/answer/6211453?hl=en) page saying that "due to precision improvements in branded query classification, you may see a decrease in clicks and impressions when filtering to branded queries starting from December 5, 2026."

The same note says the change "is internal to Search Console and doesn't affect Search." Nobody's rankings moved because of it. What moved is which queries Search Console puts in the branded bucket. [Search Engine Roundtable](https://www.seroundtable.com/google-search-console-improvements-in-branded-query-classification-42704.html) spotted the note on December 7 and said it had not yet seen a matching annotation inside the Search Console charts.

## What did Google change in branded query classification?

Google has not published details beyond the one sentence. "Precision improvements" suggests Search Console is now stricter about what it counts as branded, which fits Google's warning that branded totals may fall rather than rise.

Some background helps here. Google [introduced the branded queries filter](https://developers.google.com/search/blog/2025/11/search-console-branded-filter) in the Performance report in November 2025. In that announcement, Google described the classification as coming from an internal AI-assisted system rather than simple keyword matching, covering the brand name across languages, misspellings, and queries about a site's unique products even when the brand name is missing. It also warned that some queries may occasionally be misidentified. The announcement also said the filter is limited to top-level properties with enough queries and impressions, so if your property never showed the branded filter, this change will not appear in your reports. A classifier that broad will catch some queries that are not really about your brand, and the December 5 change looks like Google tightening it. Here is how the branded queries filter looks in the Performance report, as Google showed it in that announcement.

<figure class="src-visual"><img src="/images/source/branded-query-classification-search-console-1.webp" alt="Search Console Performance report with the branded queries filter selected"><figcaption>Image: <a href="https://developers.google.com/search/blog/2025/11/search-console-branded-filter" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

Our earlier guide to the [branded vs non-branded filter in Search Console](/branded-queries-filter-in-search-console/) explains how the filter works and where to find it.

![What changed and what did not in Search Console branded query classification](/images/infographics/ig-branded-query-classification-search-console-1.webp)

## Is my brand losing search demand?

Probably not, if the drop starts on December 5 and shows up only when the branded filter is on. Google calls this a reporting change, so a step down in the branded line on that date is the classification, not your customers.

A real problem looks different. Open the Performance report with no filter and look at total clicks and impressions across the same days. If the unfiltered totals are steady and only the branded slice fell, you are looking at the reclassification. If total traffic also fell from the same day, something else is going on and it needs its own investigation.

Google's note does not say whether queries that left the branded bucket now show up as non-branded. Until Google says so, avoid presenting a rise in non-branded traffic after December 5 as a win from your content work.

## Which reports and comparisons are affected?

Google's note names clicks and impressions when filtering to branded queries in the performance reports. Anything built on that filter inherits the break:

- Month on month and year on year branded comparisons that span December 5.
- Branded share of clicks in client and leadership reports.
- Looker Studio or spreadsheet dashboards that use the branded filter.

The note does not mention the [Search Analytics API branded queries data](/search-analytics-api-branded-queries/) Google added in November. If you pull branded figures through the API, check them for the same step on December 5 before you trust a trend that crosses it.

This is not the first entry of its kind on the anomalies page. The November entry for the [generative AI report bug from November 9 to 11](/search-console-generative-ai-report-bug/) was a logging error. The December 5 entry is different, because it describes a change in classification rather than lost data, so the old numbers will not be restored.

## How should I report branded traffic now?

These are Brandella recommendations, not Google guidance.

1. Add your own annotation for December 5, 2026 in every dashboard that uses the branded filter, with a link to Google's anomalies page.
2. Report periods before and after December 5 separately, rather than as one trend line.
3. For year on year branded comparisons in December 2026 and the first part of 2027, report total clicks next to the branded figure so readers can see the overall trend.
4. Export a snapshot of your branded and non-branded queries for a few days after December 5. Comparing it with an older export shows which kinds of queries left the branded bucket.
5. Keep your own brand query list as a backup. A custom regex query filter, covered in our guide to the [Search Console performance report](/search-console-performance-report/), or a script like the one in our [Search Console data pulls with Python guide](/google-search-console-data-pulls-with-python/) gives you a definition you control.

The last point matters most for long-running reports. Google's filter is convenient, but its definition can change, as it just did, and your own list only changes when you change it.
