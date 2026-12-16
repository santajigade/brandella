---
title: "Search Console AI Clicks Now Live for AI Overviews, AI Mode"
slug: "search-console-ai-clicks-live"
date: "2026-12-02T06:39:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Search Console", "Generative AI performance report", "AI Overviews", "AI Mode", "property groups"]
description: "Search Console AI clicks are live: the generative AI report now shows clicks and CTR for AI Overviews and AI Mode, with AI query groups on the way."
focusKeyword: "search console ai clicks"
takeaways:
  - "Since December 1, 2026, sites worldwide can see clicks and CTR from AI Overviews and AI Mode in Search Console, next to impressions."
  - "A new Generative AI features card in Insights groups similar queries and shows AI impression share in ranges. It rolls out over the coming weeks."
  - "Google does not show individual AI queries, citing privacy, because many AI queries are one of a kind."
  - "Verified Instagram, TikTok, X and YouTube properties also get generative AI reports, and related properties can be grouped by brand."
  - "Google says 50% of sites with daily AI feature impressions see a higher CTR from those features than from Search overall."
image: "/images/covers/search-console-ai-clicks-live.webp"
imageAlt: "Search Console AI clicks for AI Overviews and AI Mode"
format: "md"
---

Search Console AI clicks are here. On December 1, 2026, Google said that "starting today, sites globally can see clicks and click-through rates from Search AI features, including AI Overviews and AI Mode, alongside impressions." The news came in a [blog.google post](https://blog.google/products-and-platforms/products/search/discovery-updates-insights/) by Mrinalini Loew, with product detail in the Search Central post [Deeper insights into your Search generative AI and property group performance in Search Console](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) by Moshe Samet and Hillel Maoz.

On November 30 we wrote that [Search Console AI click data could arrive by December 3](/search-console-ai-click-data/), based on an anonymous source and a UK CMA deadline. Google has now shipped it, two days ahead of that date. Google's announcement does not mention the CMA.

For SEOs this closes the biggest gap in the generative AI report. Until now you could see how often AI Overviews and AI Mode showed your pages, but not how many people clicked through. The same data can now also be read in the [Google Analytics generative AI report](/google-analytics-generative-ai-report/) once Search Console is linked.

![Search Console AI clicks: Google says nearly a third of clicks from Search AI features go to a site the user had not visited from Search in the past year, and 50% of sites with daily AI impressions get a higher CTR there](/images/infographics/ig-search-console-ai-clicks-live-1.webp)

## What the Search Console AI clicks update adds

The generative AI performance reports for Search results (which include AI Overviews and AI Mode) and for Discover used to show impressions only. They now show clicks and average CTR as well. You can switch Total clicks, Total impressions and Average CTR on and off above the chart, then slice the data by the usual dimensions.

| | Before December 1, 2026 | Now |
|---|---|---|
| Generative AI report metrics | Impressions only | Impressions, clicks and average CTR |
| AI queries | Not shown | Query groups with impression share, rolling out over the coming weeks |
| Social and video properties | No generative AI report | Generative AI reports for verified Instagram, TikTok, X and YouTube properties |
| Several properties for one brand | Checked one by one | Property groups with a combined overview, rolling out gradually |

Google also shared two figures. "Nearly a third of the clicks from Search AI features take people to a site they haven't visited from Search in the past year." And "among sites that get daily impressions in our Search AI features, 50% see a higher click-through rate from those features than from Search overall." These are Google's figures across sites, not a benchmark for yours. For the wider picture, Similarweb's later report on [zero-click searches](/zero-click-searches-similarweb-2026/) found that about 65% of US searches end without a click to any website.

## AI query groups and impression share

Individual AI queries are still hidden. Google's Search Central post says AI driven queries are often one of a kind and cannot be shown while meeting its privacy standards. Instead, the Insights report gets a new "Generative AI features" card next to "All search results" in the "Queries leading to your site" section.

The card groups similar queries into top, trending up and trending down query groups. For each group you see impressions and an impression share: the percentage of generative AI responses for that group that included at least one link to your site. Impression share appears as a range (0 to 20%, 20 to 40% and so on up to 100%) and only for groups with more than 100 impressions.

This card is not live for everyone yet. Google says it is "rolling out over the coming weeks," starting with a subset of properties worldwide.

## Social, video and property groups

Platform properties arrived in Search Console in July 2026. Verified Instagram, TikTok, X and YouTube properties now get the same generative AI reports with clicks, impressions and CTR across Search results and Discover. For how often Google's AI answers cite YouTube in the first place, see our look at [YouTube citations in Google AI answers](/youtube-citations-google-ai-answers/).

Search Console will also group your verified web and platform properties that belong to the same brand into a property group at the top of the property selector. The group overview shows total clicks and impressions across Search results, Discover and Google News, plus a combined view of AI feature performance with each property's share. Groups are created only when you have at least two related verified properties, one of them a platform property, and they are rolling out gradually.

## How to use Search Console AI clicks now

![Search Console AI clicks checklist: compare AI CTR with your baseline, find pages that win AI clicks, check the Insights card weekly, verify social properties and report AI traffic separately](/images/infographics/ig-search-console-ai-clicks-live-2.webp)

These are our recommendations, not Google's instructions:

- Open the generative AI performance report and turn on clicks and average CTR. Compare them with the impressions baseline you saved before December 1.
- Sort pages by AI clicks and by AI CTR. Pages with many AI impressions but few clicks are the first ones to review for clearer answers and stronger reasons to click.
- Check the Insights report each week for the "Generative AI features" card. When it appears, note which query groups trend up or down.
- Verify your Instagram, TikTok, X or YouTube accounts in Search Console if you have not, so they can join a property group with your website.
- Report AI clicks as their own line in client and management reports, instead of mixing them into organic totals. Our guide to the [Search Console performance report](/search-console-performance-report/) covers the core metrics to keep next to them.
- If you pull data by script, keep an eye on whether the new metrics reach the API. Our [Search Console Python tutorial](/google-search-console-data-pulls-with-python/) is a good starting point.

Google's same day post on [how to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) says the SEO guidance it has given over the years still applies to AI Overviews and AI Mode. Google also launched a new Favorites feature that day, which we explain in [Google Favorites replaces Preferred Sources and Follows](/google-favorites-preferred-sources/).

## FAQ about Search Console AI clicks

### Where do I find AI clicks in Search Console?

In the generative AI performance report. Turn on Total clicks and Average CTR above the chart, next to Total impressions.

### Can I see the exact AI Mode queries that sent traffic?

No. Google shows query groups instead, because many AI queries are unique and Google says it cannot show them while meeting its privacy standards.

### Is AI impression share available for every query group?

No. It appears only for query groups with more than 100 impressions, and it is shown as a 20 point range rather than an exact figure.

### Do I need to do anything to get AI click data?

No setup is needed for verified sites. Google says sites globally can see it from December 1, 2026. Query groups and property groups roll out more slowly.
