---
title: "New Branded Searches: Google Ads Adds a 53-Day Brand Metric"
slug: "new-branded-searches-google-ads"
date: "2026-12-24T17:46:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media-analytics"
tags: ["Google Ads", "YouTube ads", "Demand Gen", "branded searches", "brand measurement"]
description: "Google Ads adds a new branded searches column for YouTube and Demand Gen. How the 53 day rule works, how it is attributed and how to read it."
focusKeyword: "new branded searches"
takeaways:
  - "Google Ads now reports new branded searches for YouTube and Demand Gen: searches from people who had not searched for your business in the last 53 days."
  - "The column is only available to allowlisted advertisers and needs brand mapping set up with a Google sales representative."
  - "Branded searches are counted within 7 days of an ad view by default, editable from 1 to 30 days, and are reporting only."
  - "A new branded search is not proof of first discovery, and the metric does not show whether the search would have happened anyway."
image: "/images/covers/new-branded-searches-google-ads.webp"
imageAlt: "New branded searches column in Google Ads for YouTube and Demand Gen"
format: "md"
---

Google Ads has added a "New branded searches" column for YouTube and Demand Gen campaigns. Google's updated help page, [Measuring branded searches](https://support.google.com/google-ads/answer/16212033), now separates new branded searches, from people who have not searched for your business in the last 53 days, from all branded searches, which include returning searchers.

[Search Engine Land reported the change on December 22, 2026](https://searchengineland.com/google-ads-adds-new-branded-searches-metric-for-youtube-and-demand-gen-504879), and [PPC Land](https://ppc.land/google-ads-will-call-a-brand-search-new-again-after-53-days/) credited Adriaan Dekker and Hana Kobzová of PPC News Feed with spotting it first. Most advertisers will not see it yet: the help page says the feature "is available only for allowlisted users."

For anyone who has tried to defend a YouTube or [Demand Gen](/demand-gen-campaigns-explained/) budget with view counts, this is a useful step. It is also easy to over-read.

## New branded searches vs all branded searches

Branded searches are a conversion type, not a separate report. Google describes them as "always on," which means you do not need to run a Search Lift experiment to see them. The help page now splits them into two numbers.

### New branded searches

A conversion counts as a new branded search "if a user hasn't searched for your business in the last 53 days." Google pitches it as a view of how your ads drive first-time branded searches from people who saw them.

To find it, open a YouTube or Demand Gen campaign, go to Modify columns, and look under Conversions for "New branded searches."

### All branded searches

This is the total volume of branded searches your ads drive, including returning searches that "signal recurring intent." It sits in the All conv. or Results columns, segmented by conversion action. Google says branded searches "won't appear in the "Conversions" column," so a quick look at your usual conversion totals will not show them.

## How Google counts a branded search

Google tracks branded searches made "within 7 days of viewing eligible ads," using "last click, view-through conversion attribution." The 7 day lookback is the default; you can set it anywhere from 1 to 30 days.

Some setup sits outside your control. Brand mapping has to be configured "for accurate attribution," and the help page tells you to work with your sales representative to set it up. Data can take up to 7 days to show on the conversions page and in campaign reports, so a fresh campaign may look empty for a week.

The metric is also reporting only. Branded searches "can't be used in bidding optimization," and the Consideration goal cannot be added to a campaign for optimization. If you see no activity at all, Google lists poor creatives, overly narrow audiences, low search volume and an unsupported campaign type as likely causes.

If you want to brush up on how view-through and last click credit differ, our explainer on [attribution models for digital marketers](/attribution-models-explained-digital-marketers/) covers the basics.

## What the 53 day rule leaves out

"New" here means new within a window, not new to your brand. Search Engine Land points out that someone who searched for you before the 53 days can still count, so a new branded search is not proof that a person discovered you for the first time. PPC Land adds that the same person can be counted as new more than once under the rule, and that Google does not say why it picked 53 days or whether advertisers can change it.

The bigger limit is causation. Search Engine Land notes the metric alone does not show whether those searches would have happened without the ads. A person who saw your Demand Gen ad and searched for you five days later might have searched anyway. That question still needs a lift test.

There is also a gap between this and your organic data. Search Console now labels branded queries too, as we covered in our post on [branded query classification](/branded-query-classification-search-console/), but that report covers organic queries and runs separately from Google Ads. Don't expect the two numbers to match.

## Part of a longer brand measurement push

The new column builds on work Google has been doing all year. In May 2026, Google's [Attributed Branded Searches announcement](https://business.google.com/us/accelerate/announcements/attributed-branded-searches/) described ABS as "a subset of total branded searches, only counting users who saw a YouTube ad." The same page listed "segmentation of new searchers" among the features planned for 2026, along with AI Mode support, availability in Display & Video 360 and a self-service tool for mapping brands. The new column looks like that promised segmentation arriving.

<figure class="src-visual"><img src="/images/source/new-branded-searches-google-ads-1.webp" alt="Google diagram explaining Attributed Branded Searches for YouTube video campaigns"><figcaption>Google's illustration of Attributed Branded Searches, the YouTube metric the new column builds on. Image: <a href="https://business.google.com/us/accelerate/announcements/attributed-branded-searches/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

On June 29, 2026, Google said in a [post on YouTube brand campaigns](https://blog.google/products/ads-commerce/youtube-brand-campaign-updates/) that ABS was available globally as a reporting metric. The same post gave the commercial case Google is making for these numbers: "For every additional branded search generated on Google, brands see an average $31 increase in sales," based on Google and NielsenIQ offline sales data from 2023 to 2025, as a median across more than 500 US advertisers in CPG and related categories. It also reported that YouTube Shorts ads with more than 10 seconds of watch time and a like saw higher brand consideration and favorability.

The chart below shows those Shorts figures. They come from Google's own internal data, so treat them as Google's benchmark rather than an independent result.

<figure class="src-visual"><img src="/images/charts/chart-new-branded-searches-google-ads-1.webp" alt="Bar chart of lift for YouTube Shorts ads with over 10 seconds watch time and a like: 15% more brand consideration and 20% more favorability"><figcaption>Chart: Brandella Journal, data from <a href="https://blog.google/products/ads-commerce/youtube-brand-campaign-updates/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

The $31 figure comes from CPG data. If you sell software or services, don't plug it into your own forecasts.

## Which number answers which question

Once the column reaches your account, the useful move is to match each metric to the question it can actually answer. This is our reading of Google's documentation, not official guidance.

| Your question | Use | Watch out for |
|---|---|---|
| Is the campaign reaching people outside our usual searchers? | New branded searches | The 53 day window, and repeat counting of the same person |
| How much total brand search follows our video ads? | All branded searches, segmented by conversion action | It sits outside the Conversions column |
| Did the ads cause the searches? | A Search Lift study | Branded search columns cannot answer this alone |
| Should bidding chase brand searches? | Not possible today | Branded searches are reporting only |

If you are not on the allowlist, ask your Google representative about brand mapping now, since it is a prerequisite either way. Keep the default 7 day lookback at first and only widen it if your sales cycle clearly runs longer. For Demand Gen budgets, the reach checks in our post on the [Demand Gen guidance panel](/demand-gen-guidance-panel-budgets/) still apply: a campaign too small to reach new people will not produce many new branded searches. And when you report the number to a client or a boss, call it what it is, a signal of brand interest after an ad view, not proof of new customers.
