---
title: "Purchase Signal Annotations: Shopping Ads Show Units Sold"
slug: "purchase-signal-annotations-shopping-ads"
date: "2026-11-24T07:35:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Shopping ads", "Merchant Center", "conversions with cart data", "annotations"]
description: "Google purchase signal annotations add badges like 100+ sold last 30 days to Shopping ads. Who qualifies, the cart data setup and where badges do not show."
focusKeyword: "purchase signal annotations"
takeaways:
  - "Purchase signal annotations show rounded sales volume, such as 100+ sold last 30 days, on eligible Google Shopping ads."
  - "To qualify you must report item level sales with conversions with cart data and pass a privacy volume threshold."
  - "Only Google attributed conversions count. Sales from other channels are not included."
  - "The badge is available globally except the EEA, UK and Switzerland, on mobile and desktop web search."
image: "/images/covers/purchase-signal-annotations-shopping-ads.webp"
imageAlt: "Google Shopping ads purchase signal annotations badge"
updated: "2026-12-12T12:55:00+05:30"
format: "md"
---

Google has published a help page on purchase signal annotations, a badge that shows how many units of a product sold, for example "100+ sold last 30 days", on eligible Shopping ads. The [Google Ads help article](https://support.google.com/google-ads/answer/18978095?hl=en) was spotted by [Search Engine Roundtable](https://www.seroundtable.com/google-ads-purchase-signal-annotations-42587.html) on November 23, 2026.

Advertisers do not switch the badge on in a campaign. Google shows it automatically when the data qualifies, and that data comes from conversions with cart data, an item level sales setup many Shopping advertisers have never added. With the holiday shopping peak days away, a "sold" badge on a best seller costs nothing extra, if your tracking qualifies.

## What do purchase signal annotations show?

![Purchase signal annotations facts: example badge 100+ sold last 30 days, 1,500 sales shown as 1K+, 30 day window, not shown in EEA, UK or Switzerland](/images/infographics/ig-purchase-signal-annotations-shopping-ads-1.webp)

Google's help page says purchase signal annotations "highlights high-demand items by showcasing purchase volume" on eligible Shopping ads. The numbers are rounded, so the exact sales figure never appears. In Google's own example, a product with 1,500 Google attributed sales in the last 30 days may display "1K+ sold last 30d".

Google says the badges help build shopper confidence and click engagement. Search Engine Roundtable quotes the doc saying they make high performing products more competitive "without requiring additional promotional budgets or manual creative setups." In Merchant Center's [table of annotations and badges](https://support.google.com/merchants/table/15696143?hl=en), purchase signal is described as "social proof badges" and marked for Shopping ads, not free listings. It is the only sales volume badge in that table.

To qualify, you have to report item level sales data with conversions with cart data. Each offer must also pass a minimum volume threshold, which Google applies for privacy and does not publish, and meet "additional criteria" that Google does not list either. Low volume products will not get the badge however good the setup is. Even then, Google decides which annotations appear, so a qualifying product may still show none.

Two limits are easy to miss. First, only Google attributed conversions count. A product that sells thousands of units through your app, marketplaces or stores could still show a small number, or no badge at all, if few of those sales came through Google ads. Second, the badge is available globally except in the EEA, the UK and Switzerland, on mobile and desktop web search. If most of your sales are in those markets, do not plan creative around it.

## Which cart data does Google need?

[Conversions with cart data](https://support.google.com/google-ads/answer/9028254?hl=en) is an extension of normal conversion tracking. Along with each purchase, you send the details of the products sold in that transaction.

Google's cart data page sets four rules. The item IDs in the items array of your conversion tag must exactly match the id attribute in your Merchant Center feed, and every sold item needs to be in that feed. Only sales of items from a Merchant Center account linked to the Google Ads account are processed. And the conversions have to be biddable purchase conversions, sent with the Google tag or Google Tag Manager, or imported from Search Ads 360, Google Analytics or Firebase.

If you already use Google Ads conversion tracking, Google says you can add cart data to the existing tag. If you work in Tag Manager, our [enhanced conversions setup with GTM](/enhanced-conversions-setup-gtm/) guide walks through the same container.

The setup pays off even if no badge ever shows. Cart data also unlocks reporting on items sold, basket size and average order value, plus gross profit if you add cost of goods sold to your feed.

Variants are a common source of mismatches. If the tag sends one ID for a product and the feed lists each size or colour under its own id, the two do not match exactly, which is what Google's first rule requires.

The quickest way to see where you stand is to look at your purchase conversion action and run a test transaction. If the conversion arrives without an items array, Google has no item level sales to count, and none of your products can qualify. Secondary or non purchase conversion actions do not count either, even if they carry cart data.

## What should you check before the holiday peak?

![Steps to qualify for purchase signal annotations: check cart data, match item IDs, link Merchant Center, use biddable purchase conversions, check markets, watch best sellers](/images/infographics/ig-purchase-signal-annotations-shopping-ads-2.webp)

Our recommendations, built on Google's requirements above:

- Run a test purchase and confirm the conversion carries an items array.
- Check that item IDs in the tag match the Merchant Center id attribute, variants included.
- Confirm the Merchant Center account is linked to Google Ads.
- Make sure the purchase action is a biddable conversion, not a secondary one.
- Check where you sell. Shoppers in the EEA, UK and Switzerland will not see the badge.
- Watch click through rate on your top products for a few weeks after cart data goes live, knowing Google may still choose not to show a badge.
- Keep the feed clean through the rush. Our posts on [Merchant Center promotion title rules](/merchant-center-promotion-titles-no-dates/) and the [November 6 Merchant Center outage](/google-merchant-center-outage-november-6/) cover two other things that can quietly hurt Shopping results this month.
