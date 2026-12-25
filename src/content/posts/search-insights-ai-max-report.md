---
title: "Search Insights AI Max Report Splits Results by Feature"
slug: "search-insights-ai-max-report"
date: "2026-12-13T23:20:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["AI Max", "Google Ads reporting", "Search insights", "Performance Max", "Search campaigns"]
description: "The Search insights AI Max report now splits Google AI traffic into seven feature buckets. Where to find it, what each bucket means and what it cannot prove."
focusKeyword: "search insights ai max"
takeaways:
  - "Expanding the Google AI row in Search insights now shows results for each AI Max feature and every combination of the three, seven buckets in all."
  - "An impression counts as Google AI if any part of it, the search term match, the text or the landing page, was generated or changed by Google AI."
  - "Google's own help page lists clicks, impressions, cost and conversions on the card, with ROAS and other metrics under Columns."
  - "The buckets show where AI Max traffic came from, not whether it was incremental. Use a controlled experiment before you scale or switch features off."
image: "/images/covers/search-insights-ai-max-report.webp"
imageAlt: "Google Ads Search insights report with the Google AI row expanded by AI Max feature"
format: "md"
---

The Search insights AI Max view in Google Ads now breaks results down by feature. Expand the "Google AI" row on the report's Performance card and you get separate numbers for search term matching, text customization and final URL expansion, alone and in each combination. Google's help page, [About the Search insights report](https://support.google.com/google-ads/answer/18986070?hl=en), now lists all seven buckets.

[Search Engine Land reported the change on December 11, 2026](https://searchengineland.com/google-ads-adds-ai-feature-performance-breakdowns-to-search-insights-504222), after paid search specialist Arpan Banerjee shared a screenshot on LinkedIn. For anyone running AI Max for Search or Performance Max, it is the first screen that ties clicks and conversions to a single AI feature.

## What changed in Search insights?

Search insights is Google's combined view of search terms, ad copy and landing pages. According to the help page, you open it from the Campaigns menu under "Insights and reports", then choose Search insights. It works for Search campaigns, AI Max for Search campaigns and Performance Max campaigns.

The Performance card at the top already split results into "All" and "Google AI". When you look only at Search campaigns, that second row is labelled "AI Max". The new part is that the row expands. Google describes the expanded rows as "feature contribution buckets", and they turn one blended AI number into seven.

What lands in the Google AI row is decided by one rule. Google's wording: "If any individual element of an ad impression is generated or modified by Google AI", the metrics for that impression go under Google AI. One customized headline is enough to move an impression out of your manual traffic.

## What are the seven buckets?

Each bucket holds the impressions that one feature, or a mix of features, touched. Here is how they line up with the AI Max settings described in Google's [How AI Max for Search campaigns works](https://support.google.com/google-ads/answer/15910187?hl=en) page.

| Bucket in Search insights | What Google AI changed | Where you control it |
|---|---|---|
| Search term matching only | Matched a query your keywords would not have matched | Ad group level, on by default with AI Max |
| Text customization only | Wrote or changed headlines or descriptions | Campaign level, asset optimization panel |
| Final URL expansion only | Sent the click to a different page on your site | Campaign level, asset optimization panel |
| Search term matching + text customization | New query and AI written text | Both settings above |
| Search term matching + final URL expansion | New query and a different landing page | Both settings above |
| Text customization + final URL expansion | AI text and a different landing page | Campaign level |
| All 3 features | Query, text and page all from Google AI | All three |

The help page says the card shows clicks, impressions, cost and conversions, and that ROAS and other metrics are available under Columns. Search Engine Land's write up lists CTR, average CPC, average CPM, conversion rate and conversion value per cost as well.

Google's AI Max page says "Final URL expansion requires text customization to be turned on", yet there is a "final URL expansion only" bucket. The buckets count what happened to each impression, not which settings are on, so an impression can get a swapped landing page while its ad text stays as you wrote it.

## Google's uplift claims, and why this view matters

Google launched AI Max in a [blog post on May 6, 2025](https://blog.google/products/ads-commerce/google-ai-max-for-search-campaigns/) with strong numbers. It said advertisers that switch it on "will typically see 14% more conversions or conversion value at a similar CPA/ROAS", and that campaigns still built mostly on exact and phrase keywords saw a typical uplift of 27%. The footnote describes these as Google internal data from 2025, for non-Retail advertisers.

The chart below puts those claims next to the two advertiser examples in the same post.

<figure class="src-visual"><img src="/images/charts/chart-search-insights-ai-max-report-1.webp" alt="Bar chart of Google's published AI Max uplift claims and two advertiser case study results"><figcaption>Chart: Brandella Journal, data from <a href="https://blog.google/products/ads-commerce/google-ai-max-for-search-campaigns/" rel="nofollow noopener" target="_blank">Google Ads blog, May 2025</a></figcaption></figure>

L'Oréal reported a 2x higher conversion rate at a 31% lower cost per conversion. MyConnect, an Australian utility connection service, reported 16% more leads at a 13% lower cost per action, and 30% more conversions from net new queries.

Averages like these don't tell you which part of AI Max did the work in your account, and until now you had to piece that together from separate reports. The [AI Max reporting help page](https://support.google.com/google-ads/answer/16470459?hl=en) spreads the evidence across the search terms report (a Source column and an "AI Max" match type), totals rows in the keywords report, the "Google AI" label in the asset reports, and the "Selected by" column in the landing pages report. Search insights puts a first answer on one screen.

## How to read the Search insights AI Max buckets

Our suggestion: pick a date range that covers a few weeks of conversions, expand the Google AI row and add conversion value and ROAS from Columns. Then make these comparisons.

### Search term matching only

This bucket comes closest to showing whether AI Max finds new demand. If its cost per conversion sits close to your manual keyword traffic, the expansion is earning its place. If it is much worse, look at the queries in the "What people searched" tab before you act. Google's AI Max reporting page says to wait at least two weeks after enabling AI Max before changes such as adding negative keywords. Our [guide to Google Ads negative keywords](/google-ads-negative-keywords/) covers how to build those lists without choking good traffic.

### Text customization only

This shows how Google's own headlines and descriptions do on queries you already matched. A weak result is a reason to tighten text guidelines or switch the feature off at campaign level, while keeping search term matching on. To clear out the text Google has already written, see how to [remove Google AI-generated assets in bulk](/remove-google-ai-generated-assets-bulk/). The help page notes that pinned responsive search ad assets are not respected when final URL expansion is on, so check this bucket against your pinning plan.

### Any bucket with final URL expansion

These show what happens when Google picks the landing page. A low conversion rate here usually means clicks are going to blog posts, support pages or category pages that don't convert. URL inclusions sit at ad group level and URL exclusions at campaign level, so you can steer the feature instead of turning it off. Google's [newer AI Max updates](/ai-max-updates-filters-final-url-suffix/) also make those expanded pages easier to audit from the Search terms report.

To get the same split outside the interface, the ValueTrack approach in our post on the [search term matchtype parameter for AI Max](/search-term-matchtype-valuetrack-ai-max/) lets you tag AI Max clicks in your own analytics. The [Google Ads Editor 2.14 release](/google-ads-editor-2-14-ai-max-retention/) is also relevant, because it changed AI Max's default setting.

## What the report still cannot tell you

The buckets describe traffic, not cause. A conversion in the "search term matching only" row might have happened anyway through another keyword, another campaign or organic search. Search Engine Land makes the same point: the reporting does not on its own establish incrementality, so controlled experiments are still needed. At the channel level, a marketing mix model is another way to estimate incremental impact, as our [Meridian time-varying media effects explainer](/meridian-time-varying-media-effects/) shows.

Budget skews the picture too. Google's own page warns that "AI Max won't be effective if campaigns are limited by budget", and a capped campaign will show squeezed AI buckets for reasons unrelated to quality.

Then there is February 2027. Google's reporting help page says Dynamic Search Ads campaigns will be upgraded to AI Max automatically from then, so DSA accounts will land in these buckets whether anyone opts in or not. Before that, record a baseline, run a campaign experiment on the feature you trust least, and decide feature by feature what stays on. For incrementality tests run through the API, the lift study changes in [Google Ads API v26.3](/google-ads-api-v26-3/) are worth a look, and if you are still deciding between campaign types, our comparison of [Search campaigns and Performance Max](/search-campaign-vs-performance-max/) explains how each one uses Google AI.
