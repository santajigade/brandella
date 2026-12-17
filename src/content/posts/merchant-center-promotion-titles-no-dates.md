---
title: "Merchant Center Promotion Titles: No Dates, Deal Ends Update"
slug: "merchant-center-promotion-titles-no-dates"
date: "2026-11-14T18:25:00+05:30"
updated: "2026-12-17T12:55:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Merchant Center", "Shopping ads", "promotions", "holiday sales"]
description: "Merchant Center promotion titles can no longer include dates, and the Deal Ends annotation is out of its experimental phase. What to fix before holiday sales."
focusKeyword: "merchant center promotion titles"
takeaways:
  - "Google's updated Merchant Center promotion requirements now say not to include dates in any format in promotion titles."
  - "Dates belong only in designated fields. The help page both allows a short month abbreviation like \"Jan\" and lists it as not allowed."
  - "The Deal Ends annotation for Shopping ads lost its experimental label, and India was added to the places where it does not run."
  - "During the holiday period, October 15 to January 5, Deal Ends needs at least 10% off and the lowest price in 60 days."
  - "Merchants should export active promotions, remove dates from titles, keep titles under 60 characters and fill sale_price_effective_date."
image: "/images/covers/merchant-center-promotion-titles-no-dates.webp"
imageAlt: "Merchant Center promotion titles and Deal Ends annotation"
format: "md"
---

Google tightened the rules for Merchant Center promotion titles in the middle of the holiday sales season. The updated [promotion editorial requirements](https://support.google.com/merchants/answer/2877578) now say: "Don't include dates in any format. Redemption dates should only be included in their designated fields."

At the same time, the Deal Ends annotation for Shopping ads lost its "experimental" label, and India joined the list of places where it does not run. Both changes were spotted on November 13, 2026, as reported by [Search Engine Roundtable](https://www.seroundtable.com/google-merchant-center-promotions-titles-date-42488.html).

If you sell through Shopping ads or free listings and run promotions, a title like "20% off, ends 11/30" now breaks the rules and risks disapproval.

![Merchant Center promotion titles: old rule versus new rule](/images/infographics/ig-merchant-center-promotion-titles-no-dates-1.webp)

## How the date rule for Merchant Center promotion titles changed

The change was first noticed by Hana Kobzová of [PPC News Feed](https://ppcnewsfeed.com/ppc-news/2026-11/no-more-dates-titles-merchant-center-promotions/). The earlier version of the help page allowed certain date formats in titles. Search Engine Roundtable, working from an archived copy, lists examples such as "M/D/YYYY", "Ends in YYYY", "MM/DD" and "January D, YYYY".

Those are all gone. Full dates, day and month numbers and "ends on" phrases now belong in the promotion's date fields, which Google already uses to show timing to shoppers. Month names used to be allowed; the only one left is a short abbreviation such as "Jan".

Even that exception is shaky. When we reopened the [requirements page](https://support.google.com/merchants/answer/2877578) for this update, one section said "You may include a short month abbreviation (For example, "Jan")", while another listed "Abbreviated month names (like Jan, Dec)" among the abbreviations that are not allowed. Until Google settles it, the safest title has no month in it at all.

## Why Google wants dates in fields: the Deal Ends badge

The [Deal Ends annotation help page](https://support.google.com/merchants/answer/17371375) describes badges such as "3 days left" or "5 hours left" that appear below the price in Shopping ads on desktop and mobile. It launched in August 2026 and is now simply called the Deal Ends annotation.

It is available globally except in the EEA+, India, Switzerland and the United Kingdom. There is no opt in: Google builds the badge from your promotions and sale price data when they meet its rules.

![Deal Ends annotation eligibility rules in the holiday period](/images/infographics/ig-merchant-center-promotion-titles-no-dates-2.webp)

The rules differ between the holiday period, October 15 to January 5, and the rest of the year:

| Requirement | Holiday period | Rest of year |
|---|---|---|
| Minimum discount | 10% off the post deal price | 5% off |
| Lowest price check | Lowest effective price in prior 60 days | Prior 15 days |
| Gap between deals for same offer | At least 60 days | At least 15 days |
| Deal must expire within | 7 days | 7 days |

<figure class="src-visual"><img src="/images/charts/chart-merchant-center-promotion-titles-no-dates-1.webp" alt="Bar chart comparing Deal Ends annotation rules in the holiday period and the rest of the year"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/merchants/answer/17371375" rel="nofollow noopener" target="_blank">Google Merchant Center Help</a></figcaption></figure>

A sale price only counts if both `sale_price` and `sale_price_effective_date` are present. That is what ties the two changes together. Google wants dates in structured fields, where it can turn them into a countdown badge, not buried in free text titles.

## The title rules that already caused disapprovals

The rest of the title rules on the requirements page have not changed, but they are worth checking while you edit. Titles longer than 60 characters are not allowed, and neither are titles made only of numbers or symbols, such as "20%" or "$10+". Redemption codes go in their own fields. The currency in the title must match the country the promotion targets, and the title must be in that country's language. If a promotion is mapped to products, the title should not just show the highest possible discount.

A disapproved promotion during the busiest weeks means lost visibility exactly when shoppers compare offers most. The fix takes minutes per promotion, but only once you find the problem. Our post on [Google's Holiday 100 trends](/google-holiday-100-2026-trends-marketers/) shows which gift categories deserve extra care, and the [Merchant Center unified pricing view](/merchant-center-unified-pricing-view/) helps you see how promotions compare with sale prices and price drops.

Clean measurement matters too. Our guides on [enhanced conversions](/enhanced-conversions-explained-setup-benefits/) and the recent [Merchant Center outage](/google-merchant-center-outage-november-6/) show where reporting gaps can appear.

## What to change in your promotions

Export your active promotions and search the titles for numbers with slashes, years and words like "ends" or "until". Then use this table, which is our reading of the help pages above, to decide what to do with each one:

| If you find | Before | Change it to |
|---|---|---|
| A date or "ends" phrase in the title | "20% off, ends 11/30" | "20% off all winter jackets", with the end date set in the promotion's date fields |
| A month abbreviation | "Jan" in the title | Leave the month out while the help page contradicts itself |
| A title over 60 characters | Long offer text with conditions | Lead with the offer and cut to 60 characters or fewer |
| A code in the title | Code written into the title | Code in its own field, title keeps only the offer |
| A product on sale with no effective date | `sale_price` only | Add `sale_price_effective_date` so it can qualify for Deal Ends |
| A short holiday deal under 10% off | 5% to 9% off | At least 10% off and the lowest price in 60 days, if you want the badge before January 5 |
| Titles from a feed tool | Templates that may add dates | Ask the provider to confirm dates are not inserted automatically |
| Any promotion after editing | Unchecked | Watch Merchant Center diagnostics for disapprovals daily until the sale ends |
