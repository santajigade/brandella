---
title: "Merchant Center Unified Pricing View: Prices in One Place"
slug: "merchant-center-unified-pricing-view"
date: "2026-12-08T06:50:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Merchant Center", "Shopping ads", "Pricing", "Promotions"]
description: "Merchant Center unified pricing view puts sale prices, promotions, price changes and automated discounts in one Analytics scorecard. How to use it."
focusKeyword: "merchant center unified pricing view"
takeaways:
  - "Google says the unified pricing view gives a clearer view of how pricing strategy drives performance across Google."
  - "A scorecard at the top of Analytics, Pricing shows how sale prices, promotions, price changes and automated discounts affect clicks."
  - "The Promotions report now covers only promotions; sale price and price drop clicks moved to the Pricing dashboard."
  - "Price benchmarks need valid GTINs, and sale price suggestions need purchase conversion reporting."
image: "/images/covers/merchant-center-unified-pricing-view.webp"
imageAlt: "Merchant Center unified pricing view scorecard for prices and promotions"
format: "md"
---

The new Merchant Center unified pricing view answers a question retailers used to need several reports for: is our pricing bringing in clicks? Google's help document, quoted by [Search Engine Roundtable](https://www.seroundtable.com/google-merchant-center-unified-pricing-view-42706.html) on December 7, 2026, says it is "now available to give you a clearer view of how your pricing strategy drives performance across Google."

The same document admits the old problem: "Previously, pricing and promotion insights were spread across separate areas of Merchant Center." The new view brings sale prices, promotions, price changes and automated discounts into one scorecard, and it moves some data out of the Promotions report, which matters if you have bookmarks or reports built on it.

## Where your pricing data lives now

| Data | Before | Now |
|---|---|---|
| Promotion performance | Analytics, Products, Promotions | Still there, but promotions only |
| Clicks from sale prices | Promotions report | Pricing dashboard |
| Clicks from price drops | Promotions report | Pricing dashboard |
| Overview of all price strategies | No single view | Scorecard at the top of Analytics, Pricing |

According to Search Engine Roundtable's reading of the help document, the Promotions report now tracks click, impression and click-through rate change for each promotion title. If you read sale price performance in that report until last week, you now have to go to the Pricing tab for it.

## What the Merchant Center unified pricing view scorecard shows

Google's [About Pricing in Merchant Center Analytics](https://support.google.com/merchants/answer/9626903?hl=en) page tells you to "navigate to the 'Pricing' tab under 'Analytics' in Merchant Center. At the top of the page, you will find a scorecard titled 'How prices affect clicks to your online store.'" Its stated purpose is to "get an overview of how your prices drive traffic across different strategies."

The scorecard has areas for sale prices, promotions, price changes and automated discounts. Clicking into one opens a breakdown for that strategy. It also adapts to your account: "metrics for features you don't run on your account, such as Promotions or Automated Discounts, will not appear." So a merchant who never runs promotions will not see an empty promotions card.

Below the scorecard, the familiar pricing cards are still there. They compare your prices with the benchmark, show how your most popular brands are priced against it, list the products with the biggest price gap, and surface the sale price suggestions with the highest expected impact.

![Key numbers behind the Merchant Center unified pricing view](/images/infographics/ig-merchant-center-unified-pricing-view-1.webp)

## The data Merchant Center needs from you

The view is only as complete as your feed and conversion setup, and Google's help page spells out the requirements.

For benchmark data, "you must provide a valid GTIN for your products." Products without one will not get a benchmark comparison. Google's [GTIN attribute help page](https://support.google.com/merchants/answer/6324461?hl=en) lists the accepted formats, including UPC, EAN, JAN, ISBN and ITF-14, and notes that some products have no GTIN assigned, in which case you do not need to submit one. Benchmark clicks cover the last 28 days.

For sale price suggestions, you must "report purchase conversions (any channel works)." GTINs help here but are not required. Suggestions look at the past 7 days, and Google says they "won't be provided if Google doesn't identify any substantial opportunities for improvement at a given time." Each suggestion shows your price, the suggested price, click uplift, conversion uplift and an effectiveness rating of High, Medium or Low.

Two more points from the same page. If you run automated discounts, sale price suggestions stop appearing, because the discounts are applied automatically to opted-in products. And cart data conversions, cost of goods sold and a minimum price all improve the suggestions if you send them. If you have not yet set up promotions in Shopping, our guide to [Promotion Mode for Shopping campaigns](/promotion-mode-shopping-campaigns/) covers how that Google Ads beta works. Product images are next on Google's list: Merchant Center is switching on [automatic image improvements](/merchant-center-automatic-image-improvements/) in some accounts from January 14, 2027.

There is also a usage rule. Google says pricing reports are for "the internal use of the retailer or those acting on the retailer's behalf," and the data cannot be resold, publicly displayed, advertised or aggregated across businesses. Agencies working for one client are fine. Publishing benchmark data in a case study is not.

## Turning the view into a weekly pricing check

Here is how we would use it, as a Brandella suggestion rather than Google advice.

Start every Monday with the scorecard and note which strategy drove most clicks over the period. If sale prices bring clicks but promotions do not, open the promotion breakdown and compare titles. Our post on [Merchant Center promotion title rules](/merchant-center-promotion-titles-no-dates/) explains what Google now allows in those titles, which is often where weak promotions go wrong.

Next, sort the highest price gap card by clicks. A product priced well above the benchmark with high clicks may be fine, since shoppers still choose it. A product with a large gap and falling clicks deserves a pricing conversation with the merchandising team.

Then check whether suggestions are missing for a fixable reason. Missing GTINs block benchmarks, and missing purchase conversions block suggestions. Both are feed and tracking jobs, not pricing decisions. Fix them before you judge the report.

Finally, tell anyone who reads sale price data from the Promotions report that it has moved. Shopping managers who also watch [purchase signal annotations in Shopping ads](/purchase-signal-annotations-shopping-ads/) can review both on the same weekly cadence.
