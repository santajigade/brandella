---
title: "Automated Short Titles Arrive in Google Merchant Center"
slug: "merchant-center-automated-short-titles"
date: "2026-12-17T17:41:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Merchant Center", "Short titles", "Product feed", "Demand Gen", "Performance Max"]
description: "Automated short titles in Google Merchant Center let Google shorten product titles for YouTube and Discover. What it changes and when to use it."
focusKeyword: "automated short titles"
takeaways:
  - "Google Merchant Center now offers automated short titles, which shorten existing product titles for visual surfaces like YouTube and Discover."
  - "Google says the short titles apply only to visual formats and do not change titles on Search or Product Listing Ads."
  - "Google's notice claims short titles increase clicks by 5.5% on average. Merchants can switch the automation on or off at any time."
  - "The short_title feed attribute still exists: 1 to 150 characters, with Google recommending under 40 and a maximum of 65."
image: "/images/covers/merchant-center-automated-short-titles.webp"
imageAlt: "Google Merchant Center automated short titles for YouTube and Discover"
format: "md"
---

Google Merchant Center has a new option called automated short titles. When it is on, Google writes shorter versions of your existing product titles and uses them on visual surfaces such as YouTube and Discover, where long feed titles tend to get cut off. Search Engine Land [reported the feature on December 15, 2026](https://searchengineland.com/google-merchant-center-introduces-automated-short-product-titles-504411), after Google Ads specialist Yash Mandlesha spotted it and posted about it on LinkedIn.

The change matters most for retailers who run Demand Gen or Performance Max with a product feed. Your Shopping titles are written for search, so they carry brand, size, colour and material. On a phone screen inside a YouTube ad, most of that disappears after a few words.

Google has not published a help page for the automation yet, so the details below come from the in-product notice as two trade outlets quoted it and from Google's existing short title documentation.

## What are automated short titles in Merchant Center?

The wording inside Merchant Center, as [Search Engine Roundtable quoted it](https://www.seroundtable.com/google-merchant-center-auto-short-titles-feature-42771.html) on December 16, reads: "Google can automatically add short titles to help improve your performance on visual surfaces like YouTube and Discover, where longer titles often get cut off." The notice adds that "these apply exclusively to visual formats and will not impact your titles on Search or Product Listing Ads."

Google also attached a performance claim to the notice: "Short titles increase clicks by 5.5% on average." That figure comes from Google and has no published method, so treat it as a promise to test rather than a result to bank. Search Engine Land made the same point, noting that more clicks do not necessarily mean more conversions or revenue.

According to Search Engine Land, merchants can enable or disable the automation at any time. Neither trade report says whether it is on by default, which countries have it, or where exactly the switch sits, and Google has not said either.

## Where do short titles show up, and where don't they?

Short titles are not new. Merchant Center has had an optional [short title attribute](https://support.google.com/merchants/answer/11551083), `short_title`, for some time. Google's help page says the value "will be used for Demand Gen campaigns and visual formats (such as YouTube and Discover) in Performance Max campaigns." It also states that this "will not impact your titles on Search or Product Listing Ads."

So the automation fills the same slot. Until now, if you did not submit a `short_title`, those visual placements worked from your full title. With the automation on, Google fills the gap for you. If you are new to these campaign types, our guides to [Demand Gen campaigns](/demand-gen-campaigns-explained/) and [Performance Max visual guidelines](/performance-max-visual-guidelines/) explain where feed products appear.

Google has not said what happens when a product already has a `short_title` in the feed and the automation is also on. Our reading is that your own value is the safer one to rely on, but that is an assumption until Google documents it. If you submit short titles for your best sellers, check a sample in the Products view after turning the feature on.

## Another step toward Google handling the feed

This is the second automatic product data change in Merchant Center within a few days, after [automatic image improvements](/merchant-center-automatic-image-improvements/) that switch on from January 14. Google is steadily taking over more of the feed polish that retailers used to do by hand.

Google's [AI-generated content rules](https://support.google.com/merchants/answer/14743464) say that titles you create with generative AI must be sent in the `structured_title` attribute with the value `trained_algorithmic_media`. That rule covers content you submit. Google has not said whether its own automated short titles carry a similar label, so do not assume either way.

## What Google's short_title rules require

Whether you write short titles yourself or let Google do it, the existing rules show what Google considers a good one. The format allows 1 to 150 characters, with a recommended range of 5 to 65. The best practice section goes further: "Aim for short titles under 40 characters for best results, with a maximum limit of 65 characters."

Google will disapprove a product whose short title breaks the minimum requirements. In practice that means:

- It must clearly describe the product and match the item on the landing page.
- It must be concise and written in professional, grammatically correct language.
- No all caps for emphasis, symbols, HTML tags or extra spaces. Capitals are fine for abbreviations such as UK or USD.
- No promotional text. Price, sale price, sale dates, shipping, delivery dates and your company name are not allowed.
- Use your own brand only if you actually make the product; otherwise use the manufacturer's brand.

Google's own examples show how short is short. A product titled "Original Google shoes, mens, size 8, blue and orange" gets the short title "Running shoes". A skater dress listed as "Sleeveless Polka Dot Skater Dress, Small, Black" keeps one short title across all its size and colour variants: "Sleeveless Polka Dot Skater Dress". The chart below counts the characters in both examples.

<figure class="src-visual"><img src="/images/charts/chart-merchant-center-automated-short-titles-1.webp" alt="Bar chart comparing character counts of Google's full and short title examples with its 40 and 65 character guidance"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/merchants/answer/11551083" rel="nofollow noopener" target="_blank">Google Merchant Center Help</a></figcaption></figure>

## Should you switch automated short titles on?

The risk is the one Search Engine Land flagged. If Google trims away the brand name, a model number or the feature that separates your product from a cheaper one, the shorter title may get clicks from the wrong shoppers. The best answer depends on how your catalogue is built. This decision table is our recommendation, not Google's.

| Your situation | Our suggestion |
|---|---|
| Large catalogue, no `short_title` in the feed, Demand Gen or PMax running | Turn it on, then review a sample of the generated titles each week for the first month |
| You already submit hand written short titles for top products | Keep your own values, and test the automation on a smaller product group first |
| Brand, model or size is the main reason people buy (electronics, parts, refills) | Write short titles yourself so those details stay, and leave the automation off for now |
| Only Shopping ads and free listings, no visual placements | Low priority, because Google says Search and Product Listing Ads titles do not change |
| Regulated or sensitive product claims | Write short titles yourself and keep claims identical to the landing page |

Whatever you choose, judge it on conversions and revenue from YouTube and Discover placements, not on click rate alone. A 5.5% lift in clicks is only good news if those shoppers buy. Our earlier note on [YouTube and Discover ad requirements](/youtube-discover-ad-requirements-trimmed/) is a useful companion if you are tidying up visual assets at the same time.
