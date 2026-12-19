---
title: "Google Sign-In Wall Test Hits Rank Trackers: Check Your Data"
slug: "google-sign-in-wall-rank-trackers"
date: "2026-11-24T17:35:00+05:30"
author: "santajigade"
categories: ["seo", "seo-tools"]
primaryCategory: "seo-tools"
tags: ["Google Search", "rank tracking", "November 2026 core update", "SERP data"]
description: "A Google sign-in wall cut rank tracker data to about a tenth of normal on November 18. Why Nov 18 rankings may be wrong and how to check them."
focusKeyword: "google sign-in wall"
takeaways:
  - "On November 18, 2026 rank tracker Nozzle received 11.6% of its normal Google results over ten hours, from 13:00 to 23:00 UTC."
  - "Some blocked requests hit a Google sign-in wall that cannot be solved or waited out. Others hit a CAPTCHA or a short delay."
  - "One data provider saw CAPTCHAs on iPhone searches jump from about 19% to about 90%. Desktop searches were barely touched."
  - "A Google search engineer said the wall was not meant to show on the first page of results but that Google may be testing."
  - "The drop overlaps the November 2026 core update, so check November 18 rank data before blaming the update."
image: "/images/covers/google-sign-in-wall-rank-trackers.webp"
imageAlt: "Google sign-in wall test disrupts rank tracker data"
updated: "2026-12-12T13:05:00+05:30"
format: "md"
---

A Google sign-in wall that blocks results for signed-out searchers cut the data reaching at least one rank tracker to a fraction of normal on November 18, 2026. [Nozzle reported](https://nozzle.io/blog/google-killing-incognito-searches/) that over ten hours it received 11.6% of the Google results it normally collects, and that all five of its SERP data providers were hit.

The timing made it worse. The [November 2026 core update](/google-november-2026-core-update/) was still rolling out, so a dip, gap or spike in a rank tracking dashboard that day could be missing data rather than a real ranking change. [Search Engine Journal](https://www.searchenginejournal.com/check-your-nov-18-rank-data-before-blaming-the-core-update/598449/) flagged the overlap on November 23. If you report rankings to clients or a boss, this is the day to check before you explain a drop.

## How the Google sign-in wall moved up to page one

The page carries the heading "Sign in to continue" and the line "Sign in to verify you're a human and see more results." According to Nozzle, it has a single button, and that button does not lead to the results.

Nozzle says the wall was first reported on August 2, 2026, when it only showed after someone paged past the first few results. On November 16, Brodie Clark of SERPalerts saw it on his first search in an incognito window. The next day Google's Rajan Patel replied to Clark that he did not believe it was meant to appear on the first page of results, but that Google "may be testing something here." That quote comes from Nozzle's embed of his post, as X could not be opened for this article.

Also on November 17, at 14:10 UTC, SerpApi opened a status incident for slower responses and lower success on its Google APIs, Nozzle notes. (A month later, Google [dropped its SerpApi lawsuit](/google-serpapi-lawsuit-dropped/).)

## November 18: ten hours of missing results

![Google sign-in wall test on November 18, 2026: 11.6% of normal results delivered, low point 1.6% of a normal hour, 5 providers hit, iPhone CAPTCHAs up to about 90%](/images/infographics/ig-google-sign-in-wall-rank-trackers-1.webp)

Nozzle measured each provider against its own normal volume. Between 13:00 and 23:00 UTC (8 AM to 6 PM ET), it received 11.6% of what ten normal hours would deliver. The lowest hour brought in 1.6% of a normal hour, a 98% fall. All five providers dropped to 2% or less in their worst hour, and four of the five stayed under 8% across the whole window.

Nearly every request met a delay of a few seconds. Some met a CAPTCHA and some met the sign-in wall, which can be neither solved nor waited out. In one sample of blocked attempts from a single provider, 31% ended on the wall and the rest on a CAPTCHA. After 23:00 UTC, that provider still saw the wall on a little under 1% of page loads.

The biggest change Nozzle reported was on mobile. At one provider, CAPTCHAs on iPhone searches went from about 19% of requests to about 90%, while desktop searches were "barely touched."

Nozzle's data covers only its own collection, so it cannot show how other rank trackers fared.

Nozzle's reading is that the wall mainly targets AI assistants and that rank trackers are caught in it. It guesses November 18 tested how many signed-out users would leave if sign-in were required, and expects the wall "could come back to stay by the end of the year," with anywhere "from a few weeks to a few months" between a test and a full rollout. Google has not confirmed any of this.

## A core update was rolling out at the same time

Google's [Search Status Dashboard](https://status.search.google.com/incidents/WLxcJyC6jMWMfryxsKMc) shows the November 2026 core update started on November 10 at 10:07 PST. Since we first published, Google has added the completion entry: "The rollout was complete as of November 24, 2026," posted at 06:03 PST that day.

So November 18 sat right in the middle of a two week rollout. A rank tracker that pulled thin or broken data that day could show keywords dropping out, positions jumping or blank rows, and on a chart that looks a lot like core update volatility.

## What to do with your November 18 rank data

These are Brandella's suggestions.

Start with the daily view for November 16 to 19 in your rank tracker, not a weekly average that can hide one bad day. Compare mobile and desktop for the same keywords. If mobile collapsed on November 18 and desktop did not, suspect missing data first, given how hard iPhone requests were hit. Keywords marked "not in top 100" or blank on that date only, then back on November 19, point the same way. Your tool's status page or changelog may also mention Google collection problems on November 17 or 18.

Then check real clicks and impressions in the [Search Console performance report](/search-console-performance-report/). That data comes from Google's own systems, not from scraped results, so a sign-in wall in front of scrapers does not affect it. If Search Console shows no drop, tell clients or stakeholders that the November 18 rank data is likely incomplete before anyone draws conclusions from it.

For the core update itself, Google's [core updates guidance](https://developers.google.com/search/docs/appearance/core-updates) says to wait "at least a full week after a core update completes" and compare that week with "a week before the core update started rolling out." With completion on November 24, a fair comparison now is a full week starting after that date against the week before November 10, which leaves November 18 out of both.

Longer term, treat third party rank data as a useful sample rather than the full truth. If you build your own tracking, such as a [simple rank tracker in Python](/simple-rank-tracker-python/), expect more blocks on signed-out mobile requests and plan for gaps.
