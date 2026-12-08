---
title: "Search Console AI Click Data Could Arrive by December 3"
slug: "search-console-ai-click-data"
date: "2026-11-30T07:40:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Search Console", "Generative AI performance report", "AI Overviews", "AI Mode", "CMA"]
description: "Search Console AI click data may come to the Generative AI report soon. A UK CMA rule gives Google until December 3, 2026 to share AI clicks and CTR."
focusKeyword: "search console ai click data"
takeaways:
  - "Search Engine Roundtable reported on November 29, 2026, citing an anonymous source, that Google will add clicks to the Search Console Generative AI report in the coming weeks."
  - "Google has not confirmed it. The report shows impressions only for AI Overviews and AI Mode today."
  - "The UK CMA publisher conduct requirement asks Google to share AI feature impressions, clicks and click-through rate with publishers, and gives Google until 3 December 2026 to comply."
  - "The CMA text does not say the data must appear in Search Console, so the format is still unknown."
  - "Save a baseline of AI impressions now so you can compare clicks against it when they arrive."
image: "/images/covers/search-console-ai-click-data.webp"
imageAlt: "Search Console AI click data for AI Overviews and AI Mode"
format: "md"
---

Search Console AI click data may be close. On November 29, 2026, [Search Engine Roundtable reported](https://www.seroundtable.com/google-search-console-to-add-click-data-for-generative-al-features-report-42639.html) that "In the coming weeks, Google will add click data to reports for its Search Console Generative AI features report, according to an anonymous source." Google has not announced this, so treat it as unconfirmed for now.

There is a firm date sitting behind the report, though. A UK Competition and Markets Authority rule requires Google to give publishers clicks and click-through rate for its AI search features, and Google has until 3 December 2026 to comply. Whether that data lands in Search Console, somewhere else, or only for the UK, nobody outside Google knows yet.

For SEOs and publishers, clicks are the missing number. Right now you can see how often AI Overviews and AI Mode show your links, but not how many people click them.

![Search Console AI click data compared: today the report has impressions only, while the CMA requirement adds clicks, click-through rate and referral data by 3 December 2026](/images/infographics/ig-search-console-ai-click-data-1.webp)

## What the Generative AI report shows today

Google's [help page for the Generative AI performance report](https://support.google.com/webmasters/answer/16984139) defines its one metric: "Impressions are how many times links to your site were shown to a user in a generative AI feature on Google Search." It covers AI Overviews and AI Mode, and Google says "As of August 31, 2026, we've rolled out these insights to all websites worldwide."

You can group that data by pages, countries, dates and devices, and filter by "Web: text-based" or "Web: multimodal" search. Clicks, click-through rate and queries are not in it. Google introduced the report on the [Search Central blog](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) in June 2026, and our earlier post on the [Search Console generative AI report bug](/search-console-generative-ai-report-bug/) shows how much SEOs already lean on its impression trend.

Here is how the report looks in Google's launch post.

<figure class="src-visual"><img src="/images/source/search-console-ai-click-data-1.webp" alt="Screenshot of the Generative AI performance report in Google Search Console"><figcaption>Image: <a href="https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

## The CMA rule behind the December 3 date

The click data requirement sits in the CMA's [publisher conduct requirement for Google search](https://www.gov.uk/find-digital-markets-measures/google-search-publisher-conduct-requirement), first imposed on 3 June 2026. It says Google must "provide publishers with clear and detailed metrics on user engagement with their search content in search generative AI features."

The CMA's [summary of the requirement](https://assets.publishing.service.gov.uk/media/6a7195d7aec8358a34958bfa/Publisher_conduct_requirement_-_3_Aug_2026.pdf), published on 4 August 2026, spells out the data: "transparency metrics for search AI features, including impressions, clicks, and click-through rate, aggregated across features such as AI Overviews and AI Mode." It also mentions "referral data so publishers can assess the quality of traffic from search AI features."

On timing, the summary says: "Google has until 3 December 2026 to comply with the CR, with an additional 3 months to develop and roll-out a page level control." The CMA defines a publisher broadly, as "any party that makes content available on the web", so this is not only about news sites.

| What | Today in Search Console | What the CMA requirement asks for |
|---|---|---|
| Impressions in AI Overviews and AI Mode | Yes | Yes |
| Clicks | No | Yes |
| Click-through rate | No | Yes |
| Referral data on traffic quality | No | Yes |
| Deadline | Not applicable | 3 December 2026 |

Search Engine Roundtable later added a post on X from Lily Ray that connects the two: "The new UK CMA law explicitly requires Google to share click data for AI Overviews and AI Mode by December 3, 2026." The CMA documents don't name Search Console as the place the data must appear. That part is the trade press's reading, not the regulator's wording.

## What is confirmed and what isn't

As of November 30, 2026, the CMA has published the requirement, the list of metrics and the 3 December 2026 compliance date. Google's own help page confirms the current report shows impressions only, for AI Overviews and AI Mode.

Nobody has confirmed that clicks will appear in Search Console, on what date, or whether the data will be global or limited to the UK.

The CMA's separate fair ranking requirement has a later date, 17 December 2026, according to its [fair ranking page and summary](https://www.gov.uk/find-digital-markets-measures/google-search-fair-ranking-conduct-requirement). That one covers ranking rules, not click data.

## What SEOs should do now

![Steps before Search Console AI click data arrives: export AI impressions, note top AI pages, save regular Search clicks, add annotations, plan a new CTR view](/images/infographics/ig-search-console-ai-click-data-2.webp)

These are our recommendations while we wait for Google.

1. Export the Generative AI performance report for the last 3 months by page and by date, so you have an impressions baseline before any change.
2. Note your top 20 pages by AI impressions. These are the pages where click data will matter first.
3. Export the regular Search results report for the same pages and dates. Our guide to the [Search Console performance report](/search-console-performance-report/) covers which metrics to pull, and you can automate it with [Search Console data pulls in Python](/google-search-console-data-pulls-with-python/).
4. Add an annotation for any day from December 3 onward when new metrics appear, so your trend lines stay readable.
5. Plan a simple view of AI impressions, AI clicks and AI CTR per page, ready to fill in.
6. If you publish in the UK, read the CMA summary yourself. It also describes a page level control that Google has an extra 3 months to roll out.

For background on what AI answers do to clicks, see our piece on [how to still get cited when AI Overviews take clicks](/ai-overviews-clicks-how-to-get-cited-2026/).

## FAQ about Search Console AI click data

### Has Google confirmed clicks in the Generative AI report?

No. The report comes from Search Engine Roundtable, citing an anonymous source. Google has not announced it.

### What does the CMA require Google to share?

Transparency metrics for search AI features, including impressions, clicks and click-through rate, aggregated across features such as AI Overviews and AI Mode, plus referral data.

### Is December 3 a Google launch date?

It is the CMA's compliance deadline for the publisher conduct requirement, not a date Google has given for Search Console.

### Will the data cover sites outside the UK?

Unknown. The Search Console report itself is available worldwide, but neither Google nor the CMA has said how the new data will be shared.
