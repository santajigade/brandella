---
title: "Aggregator Feature in AI Mode: Google's EEA Units Expand"
slug: "aggregator-feature-ai-mode"
date: "2026-12-09T07:00:00+05:30"
author: "santajigade"
categories: ["seo", "local-seo"]
primaryCategory: "local-seo"
tags: ["AI Mode", "AI Overviews", "EEA", "aggregator feature", "supplier feature", "ecosystem carousel"]
description: "Google's aggregator feature can now show in AI Mode and AI Overviews in the EEA, and the ecosystem carousel reached AI Mode. Who qualifies and what to check."
focusKeyword: "aggregator feature"
takeaways:
  - "On December 4, 2026, Google said its aggregator and supplier features are now available in AI Mode and AI Overviews for EEA users."
  - "A day earlier, the ecosystem carousel for weather, sports, finance and translation reached AI Mode in the EEA, but not AI Overviews."
  - "To appear in the AI versions, a site must be included in Search generative AI features in Search Console."
  - "Suppliers need no feed, aggregators need approval and data feeds or APIs, and the carousel needs no new markup."
image: "/images/covers/aggregator-feature-ai-mode.webp"
imageAlt: "Google aggregator feature and supplier feature now in AI Mode and AI Overviews"
format: "md"
---

Google's aggregator feature now has an AI Mode version. On December 4, 2026, the [Search documentation changelog](https://developers.google.com/search/updates) said: "The aggregator and supplier features are now available in AI Mode and AI Overviews." A day earlier, a separate entry put the ecosystem carousel into AI Mode.

All three are search units Google built for users in the European Economic Area; the first two now also cover hotels and flights in South Africa. Until last week they only showed in classic results. Booking sites, comparison services and directories in the EEA, and the hotels, airlines and local businesses listed next to them, can now be shown inside Google's AI answers in the EEA, as long as the site is included in Search generative AI features in Search Console.

## Three units, one busy week

| Date | Change | Where it applies |
|---|---|---|
| December 2 | Aggregator and supplier units expanded to South Africa | Hotels and flights only |
| December 3 | Ecosystem carousel added to AI Mode | EEA, where AI Mode is available |
| December 4 | Aggregator and supplier features added to AI Mode and AI Overviews | EEA, where those AI features are available |

In the EEA, the aggregator feature covers hotels, flights, long-distance trains or buses, products, local businesses and things to do. Things to do was the most recent addition, on November 9, when we covered [things to do queries in the aggregator unit](/google-aggregator-unit-things-to-do-eea/).

<figure class="src-visual"><img src="/images/source/src-aggregator-feature-ai-mode-1.webp" alt="Supplier feature example in Google Search from Google Search Central documentation"><figcaption>The supplier feature, which only shows when the aggregator feature does. Image: <a href="https://developers.google.com/search/docs/appearance/supplier-feature" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

## What each unit needs from you

Which rules apply depends on what kind of business you run.

If you run a booking site, comparison service or directory, start with the [aggregator feature documentation](https://developers.google.com/search/docs/appearance/aggregator-feature). It is meant for Vertical Search Services: online travel agencies, comparison shopping services, metasearch engines and directories. You need approval as a Vertical Search Service and you have to supply data through direct feed integrations or real-time APIs. For hotel, flight, ground transport, local business and things to do queries, Google asks you to register interest through its aggregator features form. For product queries there is no extra step; you follow the existing CSS product page requirements. The top-ranked provider is expanded by default, and users can switch to the others.

The [supplier feature](https://developers.google.com/search/docs/appearance/supplier-feature) is for direct providers: a single hotel or airline, a shop, or a service business such as a plumber. Google says it "only appears if the aggregator feature appears." Your site has to serve users in the EEA or South Africa, and no data beyond what crawling can reach is required, although supplier results "can be enhanced with data feeds, if available."

Publishers have a third route. The [ecosystem carousel](https://developers.google.com/search/docs/appearance/ecosystem-carousel) shows extra sources for weather, sports, finance and translation queries, where charts or interactive tools help. You need to serve EEA users and be "an authoritative source or a specialized provider", such as a major media site or a commercial weather service. Google says "No new structured data markup or special feeds are required." There is an interest form, and the tile order follows normal Search ranking. Note that the carousel page mentions AI Mode only, not AI Overviews.

<figure class="src-visual"><img src="/images/source/src-aggregator-feature-ai-mode-2.webp" alt="Ecosystem carousel example in Google Search from Google Search Central documentation"><figcaption>The ecosystem carousel, now also in AI Mode for EEA users. Image: <a href="https://developers.google.com/search/docs/appearance/ecosystem-carousel" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

## The Search Console setting that decides the aggregator feature in AI Mode

The AI versions of all three units come with one extra condition. Each documentation page says a site must be "included in Search generative AI features in Search Console" to show in AI Mode (and, for aggregators and suppliers, AI Overviews).

That is the Search generative AI control Google documented in November. Our guide to [Google's generative AI controls](/google-generative-ai-controls/) explains what it covers: grounding and links in AI Overviews, AI Mode and Discover, separate from model training. If your team switched it off to keep content out of AI answers, you have also opted out of these units in their AI form. None of the three pages describes any other opt out.

This is a trade-off you now have to make on purpose. Staying out of AI answers used to cost you AI citations. For an EEA hotel, tour seller or comparison site it can now also cost a spot in a dedicated booking unit inside AI Mode.

## A short check for EEA travel, retail and local sites

These are our recommendations, not Google's instructions.

1. Open Search Console settings for each EEA property and confirm what the Search generative AI control is set to. Write down who chose that setting and why.
2. If you are an aggregator, check that your feed or API data is current. Google's best practices ask for accurate names in title case, unwatermarked images, and up-to-date prices and availability.
3. If you are a supplier, make sure every room type, route, product or service has its own crawlable page with clear details, because crawling is all Google needs from you.
4. If you publish weather, sports, finance or translation content for EEA users, read the carousel requirements and decide whether the interest form is worth filling in.
5. Watch AI Mode traffic separately. Search Console now has [AI clicks for AI Overviews and AI Mode](/search-console-ai-clicks-live/), so compare EEA countries against the rest before and after December 4.

Google gave no figures on how often these units will show inside AI answers. If AI Mode is already sending you branded visits, the [navigational site card in AI Mode](/ai-mode-navigational-site-card/) is the other placement to keep an eye on.
