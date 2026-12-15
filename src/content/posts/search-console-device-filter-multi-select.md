---
title: "Search Console Device Filter Now Lets You Pick Multiple Devices"
slug: "search-console-device-filter-multi-select"
date: "2026-11-08T09:55:00+05:30"
updated: "2026-12-15T12:47:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Search Console", "performance report", "mobile SEO"]
description: "The Search Console device filter now supports multi-select, so you can combine mobile and tablet data in one view. What changed and 5 ways to use it today."
focusKeyword: "search console device filter"
takeaways:
  - "The Search Console Performance report device filter now lets users select more than one device and see their combined data in one view."
  - "Dan Richardson spotted the change and Search Engine Roundtable confirmed it on November 4, 2026, after a similar country filter update on October 6."
  - "Selecting Mobile and Tablet together creates a handheld total that previously required exporting each device and combining rows in a spreadsheet."
  - "Device filters can be stacked with query and country filters, but only one comparison can be active at a time."
  - "The Search Console API still returns device as a separate dimension, so scripts and dashboards must combine devices themselves."
image: "/images/covers/search-console-device-filter-multi-select.webp"
imageAlt: "Search Console device filter with multiple devices selected"
format: "md"
---

The Search Console device filter in the Performance report now lets you select more than one device at a time. Instead of choosing only Desktop, Mobile or Tablet, you can tick two of them and see their combined clicks, impressions, CTR and position in one view.

Dan Richardson spotted the change, and Barry Schwartz confirmed it at [Search Engine Roundtable](https://www.seroundtable.com/google-performance-report-multi-select-device-filters-42457.html) on November 4, 2026. Google's help page on [Performance report filtering and comparison](https://support.google.com/webmasters/answer/17011165) now says it directly: "Select multiple devices or countries to see their combined data."

It is a small interface change that removes a common reporting chore. If you have ever added mobile and tablet numbers together in a spreadsheet to get a "handheld" total, Search Console now does that for you.

## How the multi-select Search Console device filter works

Until now the device filter was a single choice. To see phones and tablets together, you exported each device separately and combined the rows yourself. Now one filter can hold one, two or all three devices, and the combined totals appear directly in the report. Compare mode still works, so you can set a combined view against another device, but only one comparison can be active at a time and starting a new one replaces the old.

Devices are following countries here. On October 6, 2026, [Search Engine Roundtable reported](https://seroundtable.com/google-search-console-performance-report-country-filters-42241.html) that the country filter had gained multi-select, and Google said at the time it was updating filters "to make it easier for you to analyze traffic patterns across different countries and devices."

Google's help page sets out a few rules worth knowing before you rely on the numbers:

- For countries and devices, several selected values show their combined data. For pages and queries, filters instead show data that matches or does not match your input.
- Filters stack, so you can run a query filter, a country filter and a device filter together.
- You cannot filter by multiple Search appearances at once.
- Filtering by query or page can change report totals, because of data truncation and anonymized queries that are left out.

If you need a refresher on what each metric means, our guide to the [Search Console performance report](/search-console-performance-report/) walks through clicks, impressions, CTR and position.

## Where combined device numbers can mislead

A new view invites new conclusions, so check a few things before you put a handheld total in front of a client.

Report totals and the sum of table rows can differ because of data truncation and omitted queries. That was true before this change and still is, so a combined device total may not equal what you get by adding rows. Make sure any two views you compare use the same dates and the same search type, such as Web, Image or Video.

Watch for odd spikes too. Some site owners saw unusual click spikes in the Performance report in early November, as [Search Engine Roundtable reported](https://www.seroundtable.com/google-performance-reports-spike-clicks-42448.html). If a sudden jump shows up on one device only, compare it with your analytics for the same days. A spike that appears in Search Console but not in your site analytics deserves caution.

The interface change also does not reach your other tools. The Search Console API still returns device as a separate dimension, so scripts and dashboards have to combine devices themselves; our tutorial on [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/) shows how to group devices in code. Looker Studio and other third party dashboards may not support multi-select in the same way, so check their device filters separately rather than assuming they match.

## Putting the device filter to work in monthly reporting

Device splits are one of the first things stakeholders ask about when traffic changes, and you can now answer "how are phones and tablets doing together?" in seconds, with fewer spreadsheet errors. The workflows below are Brandella's suggestions, not official Google instructions.

The obvious one is a handheld view. Select Mobile and Tablet together, then use Compare mode against Desktop. Because Google uses [mobile first indexing](/mobile-first-indexing-explained/), that touch device picture matters. With the same selection, sort the Pages tab by impressions and look for pages whose CTR or position is much lower than on desktop; those are candidates for a mobile UX review.

Combining filters is where the change saves the most time. Pick your main markets in the country filter and Mobile plus Tablet in the device filter, and you have a regional handheld report in one pass. To strip out branded searches first, add a query regex such as `(brandname|brand name)` with "Doesn't match regex", then apply the device filter. Our piece on the [branded queries filter](/branded-queries-filter-in-search-console/) covers that in more detail. When comparing date ranges, Google's help page suggests weekly or monthly granularity, which smooths out the day of week swings that can hide device trends.

This is one of several Performance report improvements this year, alongside the experimental [AI powered configuration](/google-search-console-ai-powered-configuration/) for building filters from a plain language request. Our advice: open the report this week, build a Mobile plus Tablet view against Desktop, check it once against your analytics, and then make it the standard device view in your monthly report so everyone reads the same numbers.
