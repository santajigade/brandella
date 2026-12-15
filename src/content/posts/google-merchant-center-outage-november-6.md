---
title: "Google Merchant Center Outage on November 6: What to Check Now"
slug: "google-merchant-center-outage-november-6"
date: "2026-11-08T17:45:00+05:30"
updated: "2026-12-15T12:47:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Merchant Center", "Shopping ads", "Merchant API", "product feeds"]
description: "The Google Merchant Center outage on November 6 hit Merchant API and feeds for 8.5 hours. What happened and a checklist to confirm your products are fine."
focusKeyword: "google merchant center outage"
takeaways:
  - "A Google Merchant Center outage on November 6, 2026 affected Merchant Center, the Merchant API and Feeds from 04:30 UTC to 13:00 UTC."
  - "The eight and a half hour window ran from 10:00 AM to 6:30 PM IST for online stores in India."
  - "Google posted only one 'investigating' update and gave no cause or confirmation of whether any product data was lost or delayed."
  - "Stores that changed prices, stock or feeds that day should check the Needs attention tab, View history and approved product counts."
  - "Advertisers should compare Shopping and Performance Max results for November 6 and 7 and avoid big bid or budget changes based on those days."
image: "/images/covers/google-merchant-center-outage-november-6.webp"
imageAlt: "Google Merchant Center outage status check for product feeds"
format: "md"
---

A Google Merchant Center outage on November 6, 2026 hit three connected services at once: Merchant Center itself, the Merchant API and Feeds. Google's [Merchant Center Status Dashboard](https://merchants.google.com/status/incidents/t9PYzTMMb6MzqB3zAuES) lists the incident from 04:30 UTC to 13:00 UTC, eight and a half hours. For online stores in India, that was 10:00 AM to 6:30 PM IST, most of a working day.

Anyone who uploaded new products, changed prices or pushed promotions through a feed or the API that day should not assume everything landed correctly. Retailers were loading holiday prices and sale products at the time, and Shopping ads and Performance Max campaigns depend on product data being accurate. Here is how the incident unfolded, and what to check at each stage.

## November 6: the Google Merchant Center outage hour by hour

The official record is short. On the status dashboard, the day looked like this (UTC, with IST in brackets):

- **04:30 (10:00 AM IST).** The incident starts, according to the status dashboard.
- **10:26 (3:56 PM IST).** Google posts its only update: "We're investigating reports of an issue with Merchant API, Merchant Center, and Feeds. We will provide more information shortly."
- **13:00 (6:30 PM IST).** The dashboard marks the incident as ended. No cause is given.

[Search Engine Roundtable reported](https://www.seroundtable.com/google-confirms-issues-with-merchant-center-42473.html) the problem the same morning and noted forum complaints that Merchant Center accounts were loading slowly and failing to show data on the overview and other pages.

The [Merchant API incident history](https://merchants.google.com/status/products/75f9XJD2BcWpo77rMTzT/history) lists the same event with a duration of 8 hours and 30 minutes. It was the only Merchant API incident listed for October and November, and the chart below compares it with the others listed for 2026.

<figure class="src-visual"><img src="/images/charts/chart-google-merchant-center-outage-november-6-1.webp" alt="Bar chart of 2026 Merchant API incident durations in hours, from 0.45 hours in February to 168 hours in June"><figcaption>Chart: Brandella Journal, data from <a href="https://merchants.google.com/status/products/75f9XJD2BcWpo77rMTzT/history" rel="nofollow noopener" target="_blank">Google Merchant Center Status Dashboard</a></figcaption></figure>

Google has not said publicly whether any product data was lost or delayed, so treat that as unconfirmed.

## November 6 to 8: checking your product data

Not every store needs to act. If you did not touch your product data on November 6 and your feed runs on a weekly schedule, the risk is low. The stores at risk are those with daily or hourly feed fetches that ran during the window, developers and platforms pushing updates through the Merchant API (especially without retries), retailers that changed prices, stock status or sale prices that day, and agencies, where one missed update can repeat across clients.

What follows is Brandella's suggested check, not an official Google procedure. In Merchant Center, go to Products and click Needs attention in the upper menu. Google's [help page on the Needs attention tab](https://support.google.com/merchants/answer/12476548?hl=en) explains that the summary cards show the issues with the biggest impact and how many products each one affects. The view can be downloaded, which gives you a record to share with your developer or client.

Next to the Show all fixes button, View history shows each product's latest status and status history, filtered by time period. Set it to November 5 to November 8 and look for products that changed status during the outage. Then compare how many products are approved now with the number before November 6; a sudden drop is the clearest sign that something went wrong.

Pick ten products you changed recently and compare their price and stock status in Merchant Center with your live product pages, since mismatches can lead to disapprovals. If your primary feed ran during the window, trigger a manual fetch rather than waiting for the next schedule. If you use the Merchant API, search your logs for failed or timed out calls between 04:30 and 13:00 UTC and resend those updates.

## November 7 onward: reading Google Ads reports

An outage in product data can show up in campaign numbers a day later. Compare November 6 and 7 in your Shopping and Performance Max campaigns against the same weekdays in the previous two weeks, and look at impressions, clicks and conversions for product based campaigns separately from Search.

If you keep a [paid media reporting dashboard](/paid-media-reporting-dashboard/), add a note for November 6 so nobody misreads a dip later. A drop that recovers by November 8 is likely linked to the incident. A drop that continues points to a feed or policy problem you need to fix.

Avoid big bid or budget changes based only on those two days. In our experience a two day dip is too short to judge a campaign, and our guide on [how to optimize a Performance Max campaign](/how-to-optimize-performance-max-campaign-step-by-step/) explains why short dips are a poor basis for restructuring.

## Through the holiday season: habits that limit the next incident

The holiday season is a bad time to find out your product data has no safety net. A few habits reduce the damage next time:

- Bookmark the [status dashboard](https://merchants.google.com/status/incidents/t9PYzTMMb6MzqB3zAuES) and check it whenever Merchant Center feels slow, before you start debugging your own feed.
- Log failed Merchant API calls and resend them automatically instead of dropping them silently.
- If you change prices in the morning, schedule a second feed fetch later in the day.
- Keep a daily note of approved product totals, so a drop is obvious in seconds.
- Track product revenue with clean [GA4 ecommerce events](/ga4-ecommerce-events-examples/), so you can see whether sales from product listings fell even when ad reporting is delayed.

If you are still deciding how much budget to put into product campaigns, our comparison of [Search campaigns vs Performance Max](/search-campaign-vs-performance-max/) covers when each one fits.

## December 15: where things stand

As of December 15, 2026, the Merchant API incident history still shows no cause for the November 6 outage and no newer Merchant API incident. Google may never publish a cause for an incident of this size. If you skipped the checks in November, this table tells you what is still worth doing.

| Your situation on November 6 | What to do |
|---|---|
| No product data changes, weekly feed | Nothing; the risk is low |
| A scheduled feed fetch ran between 04:30 and 13:00 UTC | Trigger a manual fetch and check View history for November 5 to 8 |
| Updates pushed through the Merchant API | Search logs for failed or timed out calls in the window and resend them |
| Prices, stock or sale prices changed that day | Spot check ten products against your live pages |
| Approved product count lower than before | Open Needs attention and download the issue list |
| Shopping or Performance Max dip that recovered by November 8 | Annotate your reports; no bid or budget changes |
| Dip that continued after November 8 | Treat it as a feed or policy problem and fix it |
