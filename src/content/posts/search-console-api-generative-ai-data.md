---
title: "Search Console API Generative AI Data Is Now Available"
slug: "search-console-api-generative-ai-data"
date: "2026-12-10T07:10:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Search Console API", "Search Analytics API", "AI Overviews", "AI Mode", "platform properties", "BigQuery"]
description: "Search Console API generative AI data arrives through a new scope parameter, plus platform properties for YouTube, Instagram, TikTok and X."
focusKeyword: "search console api generative ai"
takeaways:
  - "Setting the new optional scope parameter to generativeAi returns clicks, impressions and CTR from Google's generative AI features through the Search Analytics API."
  - "The AI data covers web text based, web multimodal and Discover results and goes back to May 18, 2026."
  - "Average position and query level breakdowns are not available for generative AI data."
  - "Platform properties for YouTube, Instagram, TikTok and X now work with the Sites API, the Search Analytics API and the BigQuery bulk export."
  - "You still have to add and verify platform properties in Search Console itself; the API cannot add or delete them."
image: "/images/covers/search-console-api-generative-ai-data.webp"
imageAlt: "Search Console API generative AI data and platform properties"
format: "md"
---

Search Console API generative AI data is now available. On December 9, 2026, Google published [Generative AI performance data and platform properties in the Search Console API](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) on the Search Central blog, by Search Advocate Daniel Waisberg. As Google put it: "Today, we're bringing generative AI performance data and platform properties to the Search Console API."

Two things changed. The Search Analytics API can now return clicks, impressions and CTR from AI features such as AI Overviews and AI Mode, and the platform properties for social and video accounts that launched in Search Console in July can now be read through the API too.

That matters most to teams that report from scripts, dashboards or BigQuery rather than from the Search Console interface. Until now the AI numbers lived only in the web reports, so anyone with an automated pipeline had to copy them by hand or leave them out.

## What the Search Console API generative AI update adds

### Generative AI performance data

The Search Analytics API gets a new optional parameter called `scope`. When you set `scope` to `generativeAi`, the API returns clicks, impressions and CTR from Google's generative AI features instead of from search results as a whole. According to the Search Central post, the generative AI features in question are AI Overviews, AI Mode in Search and the generative AI features in Discover.

It works with three search types: web text based results, web multimodal results (the type that covers Lens, Circle to Search and image uploads in the [Search Analytics query reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)) and Discover. The data goes back to May 18, 2026. If you leave `scope` out, nothing changes: your existing calls keep returning the same data as before.

<figure class="src-visual"><img src="/images/source/src-search-console-api-generative-ai-data-1.webp" alt="Generative AI features performance report in Search Console showing clicks, impressions and average CTR"><figcaption>The generative AI performance report in the Search Console interface, the same clicks, impressions and CTR the API now returns. Image: <a href="https://developers.google.com/search/blog/2026/12/search-generative-ai-insights" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

### Platform properties

Platform properties are the Search Console properties for YouTube, Instagram, TikTok and X accounts that Google [introduced in July 2026](https://developers.google.com/search/blog/2026/07/search-console-social-video-platforms). Since December 1 they also get the generative AI reports, as we noted when Search Console started showing [AI clicks for AI Overviews and AI Mode](/search-console-ai-clicks-live/). Now they work with the existing Sites API and Search Analytics API methods as well.

The Sites API returns these properties with a siteUrl that starts with the `sc-creator-profile:` prefix. You pass that siteUrl to `searchanalytics.query` like any other property. The `sites.list` and `sites.get` methods also now include an optional `platformProperty` object that names the platform and, when available, the account handle. Historical data for a platform property starts on the date the property was verified.

Platform properties can also use the bulk data export to BigQuery, which you turn on in Search Console settings. One limit: adding or deleting platform properties through the API is not supported, so verification still happens in the Search Console interface.

## How a generativeAi query differs from a normal one

The table compares a standard Search Analytics request with one that sets the new scope. It is based on the Search Central announcement and Google's query reference.

| | Standard Search Analytics query | With scope set to generativeAi |
|---|---|---|
| Metrics | Clicks, impressions, CTR, average position | Clicks, impressions, CTR |
| Query dimension | Available | No query level breakdown |
| Search types | Web, image, video, news, Google News, Discover, web multimodal | Web text based, web multimodal, Discover |
| Data history | The usual Search Console window | From May 18, 2026 |
| Existing scripts | Unchanged | Only affected if you add the parameter |

Here is an illustrative request body for page level AI data over November 2026. The field names come from Google's documentation; the dates and row limit are our example:

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "rowLimit": 10
}
```

The usual rules of the API still apply. The query reference says rows come back sorted by clicks in descending order, `rowLimit` accepts 1 to 25,000, and the API "does not guarantee to return all data rows but rather top ones."

## Why the missing query and position data matters

The gaps are not a surprise. When Google added clicks to the generative AI report in the interface on December 1, its [Search Central post](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) said AI queries are often one of a kind, so it could not show them individually while meeting its privacy standards. The API follows the same line: you can see which pages earn AI clicks and impressions, but not which questions triggered them.

Average position is also missing, which makes sense when one AI answer can cite several sources in different places. Treat CTR as the main quality signal for AI traffic and compare it with the same pages' CTR in standard results, rather than trying to build a ranking report from this data.

This also means the new `brandedClassification` filter Google added earlier this year, which we explained in our post on [branded query classification in Search Console](/branded-query-classification-search-console/), is no help inside AI data, because it depends on queries. For the same reason, any keyword level AI report you see in a third party tool is not coming from this API.

## Putting the new data to work

For most sites the first job is plumbing. If you already pull Search Console data with code, as in our guide to [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/), add a second call per property with `scope` set to `generativeAi` and store the result in its own table. Keep it separate from your normal performance data so an AI impression is never counted twice. If you would rather ask an AI assistant than write code, see what we know about the [undocumented Search Console MCP server](/search-console-mcp-server/).

Next, backfill. Because history only goes back to May 18, 2026, pull everything from that date now and keep a daily or weekly job running, so you have a clean baseline for 2027 planning.

Then compare pages. A simple join of page level AI CTR against standard CTR shows which pages win clicks when Google cites them in an AI answer and which pages get shown but ignored. The ignored group is where better titles, clearer answers near the top of the page and more specific facts are worth testing; that is our recommendation, not a Google statement.

For brands that publish on YouTube, Instagram, TikTok or X, verify those accounts in Search Console first, since the API cannot do it for you. Then call `sites.list`, pick up the `sc-creator-profile:` properties and add them to the same reporting loop. If you already export web data to BigQuery, switch on the bulk export for platform properties too, so your social and site data sit side by side.

Finally, check what your tools do. Many SEO platforms and dashboard connectors use this API. Ask your vendor whether they will expose the `generativeAi` scope, and how they label it, before you trust a chart that claims to show AI traffic. Our earlier post on the [Search Analytics API adding branded query and Lens data](/search-analytics-api-branded-queries/) covers the other recent changes your connectors may still be missing.
