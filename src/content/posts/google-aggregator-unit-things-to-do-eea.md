---
title: "Google Aggregator Unit: Things To Do and AI Mode in the EEA"
slug: "google-aggregator-unit-things-to-do-eea"
date: "2026-11-10T07:00:00+05:30"
updated: "2026-12-26T13:30:00+05:30"
author: "santajigade"
categories: ["seo", "local-seo"]
primaryCategory: "local-seo"
tags: ["Google Search", "EEA", "aggregator unit", "supplier unit", "things to do", "AI Mode", "AI Overviews", "ecosystem carousel"]
description: "The Google aggregator unit now covers things to do queries in the EEA and can show in AI Mode and AI Overviews. What changed and how to qualify."
focusKeyword: "google aggregator unit"
takeaways:
  - "On November 9, 2026, Google said its aggregator unit and supplier unit now support 'things to do' queries for users in the EEA."
  - "The aggregator unit shows results from Vertical Search Services such as travel agencies and directories, while the supplier unit shows direct providers."
  - "Since December 4, 2026, both units can show in AI Mode and AI Overviews in the EEA, but only for sites included in Search generative AI features in Search Console."
  - "The supplier unit uses normal crawling, so tour operators and attractions should give every activity its own indexable page with clear details."
  - "Google gave no rollout date for live results. Since December 4, the aggregator unit page names a Local and Things to Do Map POI Feed for these queries."
image: "/images/covers/google-aggregator-unit-things-to-do-eea.webp"
imageAlt: "Google aggregator unit now supports things to do queries and AI Mode in the EEA"
format: "md"
---

The Google aggregator unit now covers searches for tours, attractions and activities in Europe. On November 9, 2026, Google's [Search documentation changelog](https://developers.google.com/search/updates) added an entry saying the aggregator unit and the supplier unit "now support 'things to do' queries." These units appear for users in the European Economic Area (EEA), and since December 2 also in South Africa for hotels and flights.

Two groups are affected: booking platforms and directories that list activities, and the tour operators, museums and attractions that sell directly. Both now have a dedicated place in EEA results for this type of query. It is also the second expansion in two months, after Google added local business queries to the same units on September 18, 2026. In December both units also moved into AI Mode and AI Overviews.

![Google EEA aggregator and supplier units: query types before and after the November 9 update, with things to do now added](/images/infographics/ig-google-aggregator-unit-things-to-do-eea-1.webp)

## What are the Google aggregator unit and supplier unit?

Google's [aggregator unit documentation](https://developers.google.com/search/docs/appearance/aggregator-unit) describes the aggregator unit as a search feature that shows results from several Vertical Search Services, such as online travel agencies, comparison shopping services, metasearch engines and directories. The top ranked provider is expanded by default, users can switch to other providers, and only one aggregator unit appears at a time.

<figure class="src-visual"><img src="/images/source/google-aggregator-unit-things-to-do-eea-1.webp" alt="Example of the aggregator unit in Google Search results from Google documentation"><figcaption>Image: <a href="https://developers.google.com/search/docs/appearance/aggregator-unit" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

The [supplier unit](https://developers.google.com/search/docs/appearance/supplier-unit) is the companion feature for direct providers, such as a single hotel, a store or a service business. Google says it only appears when the aggregator unit is shown, and it gathers supplier information through normal crawling, so a supplier needs no extra data to appear. Optional supplier feeds can improve the results.

<figure class="src-visual"><img src="/images/source/src-aggregator-feature-ai-mode-1.webp" alt="Supplier feature example in Google Search from Google Search Central documentation"><figcaption>The supplier unit only shows when the aggregator unit does. Image: <a href="https://developers.google.com/search/docs/appearance/supplier-feature" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

If your audience is outside the EEA (and outside South Africa for hotels and flights), your results do not change. If you sell to European tourists from anywhere, though, these units can appear when those users search.

## Which searches can show the units now?

Google's page on [regional differences in Search](https://developers.google.com/search/docs/appearance/aggregator-features), also updated November 9, 2026, lists these query types for both units.

| Query type | Before September 18 | From September 18 | From November 9 |
|---|---|---|---|
| Hotels | Yes | Yes | Yes |
| Flights | Yes | Yes | Yes |
| Ground transportation | Yes | Yes | Yes |
| Products | Yes | Yes | Yes |
| Local businesses | No | Yes | Yes |
| Things to do | No | No | Yes |

The same page lists things to do as a supported type for structured data carousels (beta) in the EEA, South Africa and Türkiye. Google says those carousels require structured data markup on your site.

When we first read the aggregator unit page in November, its feed section listed only hotels, ground transportation, flights, products and local businesses. That gap has since closed. The [aggregator unit page](https://developers.google.com/search/docs/appearance/aggregator-unit), last updated December 4, 2026, now names a Local and Things to Do Map POI Feed as the data source for both local business and things to do queries. Google still gives no rollout date for live results, so check what actually shows in EEA search before you plan around it.

## The Google aggregator unit in AI Mode and AI Overviews

Three changelog entries in early December moved these units, and one related unit, beyond classic results.

| Date | Change | Where it applies |
|---|---|---|
| December 2 | Aggregator and supplier units expanded to South Africa | Hotels and flights only |
| December 3 | Ecosystem carousel added to AI Mode | EEA, where AI Mode is available |
| December 4 | Aggregator and supplier features added to AI Mode and AI Overviews | EEA, where those AI features are available |

The December 4 entry in the [changelog](https://developers.google.com/search/updates) reads: "The aggregator and supplier features are now available in AI Mode and AI Overviews." The [aggregator feature documentation](https://developers.google.com/search/docs/appearance/aggregator-feature) keeps the entry rules: approval as a Vertical Search Service and data sent through direct feed integrations or real-time APIs. For hotel, flight, ground transport, local business and things to do queries, you register interest through Google's aggregator features form. Product queries need nothing beyond the existing CSS product page requirements.

The [supplier feature page](https://developers.google.com/search/docs/appearance/supplier-feature) says your site has to serve users in the EEA or South Africa. Crawled data is still enough, although supplier results "can be enhanced with data feeds, if available."

### The Search Console setting that decides AI placement

Each documentation page says a site must be "included in Search generative AI features in Search Console" to show in AI Mode (and, for aggregators and suppliers, AI Overviews). None of the pages describes any other opt out.

That is the Search generative AI control Google documented in November. Our guide to [Google's generative AI controls](/google-generative-ai-controls/) explains what it covers: grounding and links in AI Overviews, AI Mode and Discover, separate from model training. Switching it off to keep content out of AI answers also opts you out of these units in their AI form. For an EEA hotel, tour seller or comparison site, that now costs a booking unit spot inside AI Mode, not only AI citations, so decide on purpose.

### The ecosystem carousel for publishers

The [ecosystem carousel](https://developers.google.com/search/docs/appearance/ecosystem-carousel) is a separate EEA unit. It shows extra sources for weather, sports, finance and translation queries, where charts or interactive tools help, and since December 3 it can appear in AI Mode. Its page does not mention AI Overviews.

You need to serve EEA users and be "an authoritative source or a specialized provider", such as a major media site or a commercial weather service. Google says "No new structured data markup or special feeds are required." There is an interest form, and the tiles follow normal Search ranking.

<figure class="src-visual"><img src="/images/source/src-aggregator-feature-ai-mode-2.webp" alt="Ecosystem carousel example in Google Search from Google Search Central documentation"><figcaption>The ecosystem carousel, in AI Mode for EEA users since December 3. Image: <a href="https://developers.google.com/search/docs/appearance/ecosystem-carousel" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

Google gave no figures on how often any of these units will show inside AI answers.

## What should tour operators and activity platforms do?

Start by working out which role you play, because the work differs. If you list many providers, you are an aggregator. If you sell your own tours or tickets, you are a supplier. What follows is Brandella's reading of Google's documentation, not official Google guidance.

Aggregators have the longer road. Google says they must be approved as a Vertical Search Service, provide the required data, meet quality standards, have relevant content for the query type and follow Search content policies. The documentation points EEA businesses to the Google Search Aggregator Features form for travel and local business types, and the feed for things to do is the same one used for local businesses, so check that page for the current route before you build anything.

Suppliers work from their own website, because the supplier unit uses crawled data. Give every tour or attraction its own indexable page with a clear name, location, duration, price and availability. Google's best practices for these units ask for rich details, accurate names without promotional text and good images.

A few checks for EEA sites, also our suggestions rather than Google's:

- Open Search Console settings for each EEA property, confirm what the Search generative AI control is set to, and note who chose it and why.
- If you are an aggregator, keep feed or API data current. Google's best practices ask for accurate names in title case, unwatermarked images, and up to date prices and availability.
- If you publish weather, sports, finance or translation content for EEA users, read the carousel requirements and decide whether the interest form is worth filling in.

Structured data is worth doing either way, since the carousels require it. Our guides on [what schema markup is](/what-is-schema-markup/) and [how to add JSON-LD](/how-to-add-schema-markup-json-ld/) cover the basics, and [LocalBusiness schema](/localbusiness-schema-markup/) helps if you run a physical venue. Attractions with a location should also keep hours, photos and categories accurate in their profile, as our [Google Business Profile guide](/google-my-business-profile-complete-guide-beginners/) explains.

Then measure. In the [Search Console Performance report](/search-console-performance-report/), filter by EEA countries and watch clicks and impressions on your activity pages over the coming weeks. Search Console also reports [AI clicks for AI Overviews and AI Mode](/search-console-ai-clicks-live/), so compare EEA countries with the rest before and after December 4. Google has now widened these units four times since September, and each step puts a new set of businesses in a layout where aggregators and direct suppliers sit side by side. For brands that depend on European visitors, audit activity pages before peak booking season; clean, crawlable pages with accurate details also help regular rankings.
