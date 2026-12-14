---
title: "Meta 28-Day Value Optimization Arrives for Android App Ads"
slug: "meta-28-day-value-optimization"
date: "2026-12-03T17:42:00+05:30"
updated: "2026-12-14T12:49:00+05:30"
author: "santajigade"
categories: ["paid-media", "meta-ads"]
primaryCategory: "meta-ads"
tags: ["Meta ads", "App campaigns", "Value optimization", "ROAS", "Mobile apps"]
description: "Meta 28-day value optimization lets Android app advertisers bid for in-app purchase value over four weeks. iOS is still in testing."
focusKeyword: "meta 28-day value optimization"
takeaways:
  - "Meta announced on December 2, 2026 that app advertisers can optimise for in-app purchase value over 28 days, next to the existing 7-day window."
  - "It is available for all eligible Android app campaigns. iOS is in testing."
  - "In one Android test, Meta says 28-day ROAS was over 4.7% higher than with 7-day value optimization."
  - "Meta suggests testing for at least four weeks and comparing both windows on 28-day ROAS."
image: "/images/covers/meta-28-day-value-optimization.webp"
imageAlt: "Meta 28-day value optimization for app ads"
format: "md"
---

Meta has given app advertisers a longer window for bidding on purchase value. In a [Meta for Business announcement dated December 2, 2026](https://business.meta.com/news/28d-app-value-optimzation/), the company says Meta 28-day value optimization is now available "for all eligible Android app campaigns," with iOS "in testing, with broader availability coming soon."

Until now, value optimization for in-app purchases looked at the first seven days after install. The new option lets the system weigh purchases over four weeks, and the 7-day window stays available. For games, subscription apps and any app whose big spenders show up after the first week, that is a real change: if your best users pay on day 12 or day 20, a 7-day goal never learns who they are.

## How Meta 28-day value optimization works

Meta's ads system lets app advertisers ask for more conversions or for the "most valuable" ones. Meta's own example: eight purchases at $5 each are worth more than 10 purchases at $0.99 each, even though the second set has more purchases. Value optimization chases the first kind.

The update adds "a 28-day optimization window for in-app purchase value optimization, alongside the current 7-day window." Meta says improvements to its AI models now "analyze aggregate purchase patterns across this longer window to inform delivery." In other words, the model is learning which kinds of users go on to spend over a month, not just in their first week.

On availability, the two windows differ only on iOS. Both are open to eligible Android campaigns. On iOS the 7-day window is available and the 28-day window is still in testing, and Meta gives no date for wider release. Meta's own guidance on fit is short: the longer window "is best suited to apps where meaningful purchase value grows after day seven." Setup details and eligibility rules sit in the [Meta Business Help Center](https://www.facebook.com/business/help/1461395189520317), which the announcement links to.

## The evidence so far comes from games

Meta shares three sets of results. They are Meta's own numbers, and the company adds that "results are not guaranteed and may vary by advertiser, vertical and setup."

![Meta 28-day value optimization results Meta shared in its December 2026 announcement](/images/infographics/ig-meta-28-day-value-optimization-1.webp)

- In a recent Android app campaign test, the 28-day window delivered "over 4.7% higher 28-day return on ad spend (ROAS)" than 7-day value optimization.
- Playrix, the mobile game maker, saw "37.6% lower cost per in-app purchase and 60% more in-app purchases" against its 7-day approach.
- Voodoo has moved "a significant portion" of its Android Meta spend to the 28-day setup.

Ilia Simanov, Marketing Producer at Playrix, says in the post that "long-term value matters more than the first week" for the company. Playrix runs 28-day campaigns alongside its 7-day ones, says the longer window finds high-value players its 7-day setup was not reaching, and is now increasing budgets. Juan Monti, Head of UA for Live Games at Voodoo, points to "stronger user retention and better long-term ROAS," which he says gave the company confidence to increase its total Meta spend.

Both named advertisers are game publishers, and Meta's own test was an Android app campaign. Meta has not shared results for other app categories, so a subscription or shopping app is testing without a benchmark. Search Engine Land [also covered the update](https://searchengineland.com/meta-introduces-28-day-value-optimization-for-app-advertisers-503524).

## Is your app a fit?

Meta's line about value growing "after day seven" is the whole test. That likely covers many mid-core games, apps with free trials that convert later, and apps where people buy more the longer they use them.

If most of your revenue lands in the first few days, the 7-day option may still fit better. Hyper-casual games and apps with a single upfront purchase are likely in that group. That is our reading, not a Meta statement.

You can check this before spending anything. Pull cohort data from your mobile measurement partner or internal reporting and work out what share of each cohort's 28-day purchase value arrives after day seven. If that share is small, the longer window has little extra to learn from and the test can wait. If it is large, the 7-day campaign is currently optimising on a slice of value that leaves much of the money out.

A made-up example shows the arithmetic. Say a weekly cohort brings in $10,000 of purchases in its first 28 days, and $6,000 of that arrives on day 8 or later. A 7-day goal is learning from $4,000, or 40% of the value, and treats a user who buys on day 15 the same as one who never buys. A 28-day goal sees the full $10,000. Run the same sum for your own cohorts before deciding how much budget the test deserves.

## Running a fair test

Meta's advice is to run a 28-day campaign next to your 7-day campaign and to keep "testing for at least four weeks," which matches the length of the window itself. Compare the two on 28-day ROAS "from the same measurement source, such as your mobile measurement partner or internal reporting." Our own advice on top of that is to set the test up before it starts, not halfway through.

First, make sure purchase events with values are firing correctly from your app, because the model can only learn from the value it receives. Our guide to [Meta's one-click Conversions API](/meta-one-click-conversions-api-pixel-setup/) covers related setup. Then give the 28-day campaign a budget it can live with for a full month, and agree with whoever signs off spend that early numbers will look worse. A campaign that optimises for value arriving in week three will not show its strength at day seven, and judging it then defeats the point of the test.

When the four weeks are up, look at more than ROAS. Cost per purchase and the number of purchases are the other two figures Meta's Playrix example used, and both tell you whether the longer window found different users or just the same ones at a different price. If the result is close, keeping both windows running side by side, as Playrix does, is a reasonable place to land.

If you are new to Meta's automated campaign types, our [Advantage Plus setup tips](/meta-advantage-plus-campaigns/) and the piece on [Meta Ads in AWS Quick](/meta-ads-aws-quick-connector/) give more background.
