---
title: "Search Console Generative AI Report Bug: Nov 9 to 11 Data Low"
slug: "search-console-generative-ai-report-bug"
date: "2026-11-14T07:30:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Search Console", "Generative AI performance report", "data anomaly", "AI Overviews"]
description: "Google confirmed a Search Console generative AI report bug that cut impressions for November 9 to 11, 2026. What it affects and how to report around it."
focusKeyword: "search console generative ai report bug"
takeaways:
  - "Google confirmed a logging error lowered impressions in the Search Console Generative AI performance report for November 9 to 11, 2026."
  - "Google says the issue affects data logging only, so real visibility in AI Overviews and AI Mode was not affected."
  - "The bug overlaps the Google November 2026 core update, which started rolling out on November 10, so the two signals must be separated."
  - "A similar logging error hit the same report for August 13 to 17, 2026, and Google restored that data on August 21."
  - "SEO teams should annotate the affected dates, exclude them from comparisons and use the regular performance report to judge core update changes."
image: "/images/covers/search-console-generative-ai-report-bug.webp"
imageAlt: "Search Console generative AI report bug November 2026"
format: "md"
---

Google has confirmed a Search Console generative AI report bug that lowered impressions for November 9 to 11, 2026. If your AI impressions dipped on those days, the questions below cover what Google said, what is still open and how to report around the gap.

![Search Console generative AI report bug: affected dates and what Google confirmed](/images/infographics/ig-search-console-generative-ai-report-bug-1.webp)

## What did Google confirm about the Search Console generative AI report bug?

The note sits on Google's official [data anomalies in Search Console](https://support.google.com/webmasters/answer/6211453?hl=en#zippy=%2Cperformance-reports-search-results-discover-google-news) page: "A logging error caused a decrease in impressions on the Generative AI performance report in Search." Google adds that "This issue affects data logging only."

So the scope is narrow. One report, the Generative AI performance report in Search, recorded fewer impressions than really happened on November 9, 10 and 11. Your pages did not lose visibility in AI features because of the bug. [Search Engine Roundtable reported the issue](https://www.seroundtable.com/google-generative-ai-performance-report-data-bug-42527.html) on November 12 and noted that the report now shows an annotation for the affected dates.

Google has not explained the cause and has not said how large the drop was. Any estimate of the missing impressions is a guess.

## Has the November data been restored?

Not yet. When we checked the data anomalies page again on December 16, 2026, it still carried only the original November note, with no update saying the data had been restored.

That is different from the last time. The same page lists an earlier error in the same report for August 13 to 17, 2026, with identical wording. An update dated August 21 says the missing data was restored and that "The Performance report now shows complete metrics." In August the fix came four days after the window ended. This time, more than a month on, there is no such note.

Two logging errors in about three months suggests the report is still settling in. We read its numbers as a guide to trends rather than an exact count, and we check any unusual day against the anomalies page before drawing conclusions.

## Did my site drop, or was it the core update?

This is the hard part. The [Google November 2026 core update](/google-november-2026-core-update/) started rolling out on November 10, right inside the bug window, and core updates take time to finish. A drop on November 10 or 11 could be the bug, the update, or both.

The bug only touches the generative AI report, so your regular [Search Console performance report](/search-console-performance-report/) is the better place to judge core update movement in classic web results. If the regular report looks stable but the AI report dips only on November 9 to 11, the logging error is the likely cause. Filters such as the [device filter with multi-select](/search-console-device-filter-multi-select/) and the [branded vs non-branded filter](/branded-queries-filter-in-search-console/) help you find where any real change sits, ideally after the rollout has finished.

Analytics gives you a second source the logging error cannot touch. Google's guidance on how to [identify Google Search traffic](/identify-google-search-traffic-referer/) helps you check whether real visits from Google changed on those days. Analytics will not split AI features from regular results, but it will show whether people actually stopped arriving.

## How should I report November 9 to 11?

![Checklist for handling the Search Console generative AI report bug](/images/infographics/ig-search-console-generative-ai-report-bug-2.webp)

This is our own approach, not an official Google process. Mark the three days on every dashboard, client deck and Looker Studio page so nobody reads the dip as a real loss. When you compare AI impressions week over week or month over month, pick periods outside the window, or call out the gap clearly.

Do not change content because of these three days. A logging error is not a quality signal, and pausing, rewriting or deleting pages over a known bug can do real damage.

Keep a raw export of the generative AI report for early November. With no restore note yet, that export lets you compare before and after if Google does fill the data back in, and refresh any numbers in final reports.

People outside SEO now watch AI visibility closely, so a sudden dip can trigger worried messages. Keep the explanation short: Google confirmed a logging error, the affected days are November 9 to 11, and Google says real search performance was not affected. Link to the anomalies page so they can read it themselves, then show the regular performance report for the same days. In monthly reports, one line in the notes is enough: "AI impressions for November 9 to 11 are under-reported due to a confirmed Google logging error."

## FAQ about the Search Console generative AI report bug

### Were clicks affected as well as impressions?

Google's note mentions only a decrease in impressions. It says nothing about clicks for this incident, so do not assume either way.

### What does the Generative AI performance report count?

Google's help page for the [Generative AI performance report (Search)](https://support.google.com/webmasters/answer/16984139) says it shows impressions for links to your site in AI Overviews and AI Mode, grouped by page, country, date or device. Multiple links from one site in a single AI result count as one impression in the chart.

### Was Discover hit too?

Google's November note names only the report in Search and does not mention Discover. In August it was different: Google listed a separate August 13 error that dropped Discover clicks and impressions, which also lowered reported impressions for generative AI features in Discover.
