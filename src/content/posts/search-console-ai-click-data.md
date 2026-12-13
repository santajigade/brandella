---
title: "Search Console AI Click Data and the CMA Rule Behind It"
slug: "search-console-ai-click-data"
date: "2026-11-30T07:40:00+05:30"
updated: "2026-12-13T22:54:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Search Console", "Generative AI performance report", "AI Overviews", "AI Mode", "CMA"]
description: "Search Console AI click data went live on December 1, 2026. How it compares with the UK CMA rule that set a December 3 deadline, and what is still missing."
focusKeyword: "search console ai click data"
takeaways:
  - "Google added clicks and CTR to the Search Console Generative AI report on December 1, 2026, two days before the UK CMA deadline."
  - "The CMA requirement asks for impressions, clicks, click-through rate and referral data for AI Overviews and AI Mode."
  - "UK clicks from AI features now carry a googsrc=ai-uk parameter, which lets UK traffic be tracked in analytics."
  - "A page level control has an extra 3 months beyond 3 December 2026 to roll out under the CMA text."
  - "Keep the impressions baseline you saved before December 1 so the first click numbers have something to compare against."
image: "/images/covers/search-console-ai-click-data.webp"
imageAlt: "Search Console AI click data for AI Overviews and AI Mode"
format: "md"
---

Search Console AI click data is now in the Generative AI performance report. On November 29, 2026, [Search Engine Roundtable reported](https://www.seroundtable.com/google-search-console-to-add-click-data-for-generative-al-features-report-42639.html), citing an anonymous source, that Google would add clicks "in the coming weeks". It took two days. Search Engine Roundtable [reported the launch](https://seroundtable.com/google-search-console-generative-ai-data-42650.html) on December 1, quoting Google that click data was "starting to roll out today", and Google's [help page for the report](https://support.google.com/webmasters/answer/16984139) now defines clicks as "the number of times a user clicked to your site from a generative AI feature in Google Search."

We covered the launch itself, with query groups and property groups, in [Search Console AI clicks are now live](/search-console-ai-clicks-live/). This post looks at the other half of the story: the UK rule that set a 3 December 2026 deadline, how much of it Google's launch covers, and what is still open.

## A deadline set in London, not Mountain View

Before December 1 the report had one metric. Google's help page described impressions as "how many times links to your site were shown to a user in a generative AI feature on Google Search", covering AI Overviews and AI Mode, and said "As of August 31, 2026, we've rolled out these insights to all websites worldwide." Google introduced the report on the [Search Central blog](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) in June 2026, and our post on the [Search Console generative AI report bug](/search-console-generative-ai-report-bug/) shows how much SEOs leaned on that single impression trend.

Here is how the report looked in Google's launch post.

<figure class="src-visual"><img src="/images/source/search-console-ai-click-data-1.webp" alt="Screenshot of the Generative AI performance report in Google Search Console"><figcaption>Image: <a href="https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

The pressure for more came from the UK Competition and Markets Authority. Its [publisher conduct requirement for Google search](https://www.gov.uk/find-digital-markets-measures/google-search-publisher-conduct-requirement), first imposed on 3 June 2026, says Google must "provide publishers with clear and detailed metrics on user engagement with their search content in search generative AI features."

The CMA's [summary of the requirement](https://assets.publishing.service.gov.uk/media/6a7195d7aec8358a34958bfa/Publisher_conduct_requirement_-_3_Aug_2026.pdf), published on 4 August 2026, lists "transparency metrics for search AI features, including impressions, clicks, and click-through rate, aggregated across features such as AI Overviews and AI Mode", plus "referral data so publishers can assess the quality of traffic from search AI features." It adds: "Google has until 3 December 2026 to comply with the CR, with an additional 3 months to develop and roll-out a page level control."

The CMA defines a publisher as "any party that makes content available on the web", so the rule was never only about news sites. Before launch, Search Engine Roundtable quoted Lily Ray on X: "The new UK CMA law explicitly requires Google to share click data for AI Overviews and AI Mode by December 3, 2026." The CMA documents never named Search Console as the place the data had to appear. That link was the trade press's reading, and Google's launch turned out to fit it.

## Search Console AI click data against the CMA list

Set the CMA's wording next to what Google has published since December 1 and most of the list is covered.

| CMA asks for | What Google shipped by December 13, 2026 |
|---|---|
| Impressions for AI Overviews and AI Mode | Yes, since August 2026, worldwide |
| Clicks | Yes, from December 1, 2026, worldwide |
| Click-through rate | Yes, defined as clicks divided by impressions |
| Referral data on traffic quality | Partly: a `googsrc=ai-uk` URL parameter on UK clicks, so analytics tools can track those visits |
| Page level control | Not yet; the CMA allows an extra 3 months |

Two details stand out. First, Google did not limit clicks to the UK. Search Engine Roundtable quotes Google: "Sites globally can see clicks and click-through rates from Search AI features." It also notes that Google did not mention the CMA when it announced the global rollout.

Second, the referral piece is UK only. Google's page on [identifying Google Search traffic](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic) says that when users in the UK click an organic link in AI Overviews, AI Mode or generative AI features in Discover, Google adds `googsrc=ai-uk` to the URL. It is not added to Google Ads links and does not affect crawling, indexing or ranking. Google's page also says it covers only part of your generative AI traffic, and points to Search Console for the full picture.

The CMA's separate fair ranking requirement has a later date, 17 December 2026, according to its [fair ranking page and summary](https://www.gov.uk/find-digital-markets-measures/google-search-fair-ranking-conduct-requirement). That one covers ranking rules, not click data.

## Reading the numbers without overreading them

The help page now lists clicks, impressions and CTR, grouped by pages, countries, dates and devices, with filters for "Web: text-based" and "Web: multimodal" search. That is enough to answer the question SEOs asked for months: do AI Overviews and AI Mode send visits, and to which pages?

A few cautions from our own reading of the sources:

- The CMA wording says "aggregated across features". If you need AI Overviews and AI Mode apart, check whether the report splits them before you promise that view to a client.
- Compare against a baseline. If you exported AI impressions before December 1, as we suggested in the first version of this post, your top pages by AI impressions are the ones to check first for clicks.
- The `googsrc=ai-uk` parameter only helps if it survives. Google's page says to make sure analytics settings and site redirects don't strip it before the page view is recorded, so test a UK landing page before you build a report on it.
- Keep AI clicks separate from regular Search clicks. Our guide to the [Search Console performance report](/search-console-performance-report/) covers the core metrics, and [Search Console data pulls in Python](/google-search-console-data-pulls-with-python/) helps if you want both in one sheet.

## Where this goes next

The CMA text leaves one clock running: the page level control, with 3 more months beyond 3 December 2026. Neither Google nor the CMA has said yet what that control will look like or whether it will apply outside the UK. The fair ranking requirement on 17 December is the next date to watch.

Clicks also answer only part of the bigger question. For what AI answers do to traffic in the first place, see our piece on [how to still get cited when AI Overviews take clicks](/ai-overviews-clicks-how-to-get-cited-2026/). For the launch details, including query groups and AI impression share, read our [Search Console AI clicks](/search-console-ai-clicks-live/) report.
