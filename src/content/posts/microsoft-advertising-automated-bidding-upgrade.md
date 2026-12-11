---
title: "Microsoft Advertising Automated Bidding Gets a Big Upgrade"
slug: "microsoft-advertising-automated-bidding-upgrade"
date: "2026-11-19T07:20:00+05:30"
updated: "2026-12-11T12:43:00+05:30"
author: "santajigade"
categories: ["paid-media", "ppc-strategy"]
primaryCategory: "ppc-strategy"
tags: ["Microsoft Advertising", "Bing Ads", "Smart bidding", "Target ROAS", "Target CPA"]
description: "Microsoft Advertising automated bidding gets rebuilt prediction models that react faster to target changes. What changed, the claims and what to check now."
focusKeyword: "microsoft advertising automated bidding"
takeaways:
  - "Microsoft calls the rebuilt prediction models behind its automated bidding its biggest bidding model upgrade in a decade."
  - "Microsoft says bids now adjust nearly twice as fast after a CPA or ROAS target change and budgets pace more evenly."
  - "Internal data claims about 10% more conversion value per click for Maximize Conversion Value or Target ROAS at similar ROAS."
  - "The upgrade rolls out automatically to more accounts over time, with more bidding updates planned for 2027."
  - "Microsoft advises against Maximum CPC caps and suggests changing targets in 15% steps."
image: "/images/covers/microsoft-advertising-automated-bidding-upgrade.webp"
imageAlt: "Microsoft Advertising automated bidding upgrade"
format: "md"
---

Microsoft Advertising automated bidding is getting what the company calls its "biggest upgrade to bidding models in a decade." In a [blog post dated November 18, 2026](https://about.ads.microsoft.com/en/blog/post/november-2026/building-the-next-generation-of-automated-bidding-at-microsoft-advertising), Principal Product Manager Carlo Buchmann says Microsoft rebuilt the model that predicts whether a click will turn into a sale and how much that sale is worth.

It touches every advertiser using conversion based bid strategies on Microsoft Search and the Microsoft Audience Network, such as Target CPA, Target ROAS, Maximize Conversions and Maximize Conversion Value. When the model under your bids changes, results can shift even if you touch nothing, so it helps to know what Microsoft promises and recommends before you read a swing as a problem.

## What changed in Microsoft Advertising automated bidding?

Microsoft says the new prediction model uses new user signals and a better way of valuing conversions. It lists three practical improvements. Bids should hit CPA and ROAS targets more consistently without cutting conversion volume or value. They should adjust nearly twice as quickly after you change a CPA or ROAS target. And budgets should pace more evenly through the day, with campaigns reaching full budget faster.

![Microsoft Advertising automated bidding upgrade: Microsoft internal performance claims](/images/infographics/ig-microsoft-advertising-automated-bidding-upgrade-1.webp)

Account managers will probably notice the faster reaction to target changes first. Until now, a target change often meant waiting days before you could judge it.

## How big are the gains Microsoft claims?

Microsoft shares three numbers from its own internal data. They are Microsoft's averages, not guarantees for any single account.

| Scenario | Microsoft's claim | Data period |
| --- | --- | --- |
| Maximize Conversion Value or Target ROAS | About 10% more conversion value per click at similar ROAS | August 2026, Search and Audience Network |
| Search campaigns moving from Target CPA to Target ROAS | About 8% more conversion value on average at similar ROAS | August to September 2026 |
| Moving from Enhanced CPC to Maximize Conversions with a Target CPA | About 18% more conversions at a similar cost per action | June to July 2026 |

<figure class="src-visual"><img src="/images/charts/chart-microsoft-advertising-automated-bidding-upgrade-1.webp" alt="Bar chart of Microsoft's reported bidding gains: 18% more conversions, 8% more conversion value, 10% more value per click"><figcaption>Chart: Brandella Journal, data from <a href="https://about.ads.microsoft.com/en/blog/post/november-2026/building-the-next-generation-of-automated-bidding-at-microsoft-advertising" rel="nofollow noopener" target="_blank">Microsoft Advertising</a></figcaption></figure>

Microsoft adds that the biggest value gains come when advertisers optimize on actual transaction values, such as purchase revenue. If you still pass a flat value for every conversion, value based bidding has little to learn from.

## When does the upgrade reach my account?

You do not need to switch anything on. Microsoft says the updates roll out automatically to more accounts over time, and calls this the first stage, with more improvements planned for 2027. It does not say which accounts get the new models first or how long the full rollout will take, and it does not publish a complete list of affected bid strategies, so treat the ones named above as those Microsoft discusses.

## Which bid strategy should I start with?

Microsoft recommends [Universal Event Tracking (UET)](https://help.ads.microsoft.com/#apex/ads/en/56913/2) as the main conversion tracking method, with the [Conversions API](https://help.ads.microsoft.com/#apex/ads/en/60239/2) for added coverage and offline conversion import as another option.

Its rule for strategy choice turns on five conversions. With at least five account level conversions, start with a conversion based strategy instead of Enhanced CPC, because account history informs all campaigns. With fewer than five, Enhanced CPC is still useful as a starting point to build history, before a move to Maximize Conversions with a Target CPA or Maximize Conversion Value with a Target ROAS.

Hopkins also answered questions about low volume accounts on LinkedIn, as [Search Engine Journal reported](https://www.searchenginejournal.com/microsoft-rolls-out-its-biggest-bidding-upgrade-in-a-decade/597963/). Her point was that every account is different, so even this rule needs testing, and that the system is now much more responsive.

## Should I keep Maximum CPC caps?

Microsoft says no: "Keeping a Maximum CPC set on your campaigns is not recommended." Caps conflict with CPA or ROAS targets and can stop you reaching goals even when the cap sits above your average CPC. Microsoft also describes targets as directional guides for the balance between volume and efficiency, not strict limits.

When you do change a target, Microsoft suggests steps of 15% and a review after one conversion cycle. Large CPA increases or ROAS decreases can cause short term volatility.

## How should I judge results, and what should I do first?

Microsoft points to about 30 conversions in 30 days, and to evaluating one to two conversion cycles after major changes. Judge at campaign or portfolio level using conversions and CPA or ROAS, not keyword level CPC. The new [bid strategy reports in the Microsoft Advertising interface](/microsoft-advertising-interface-update/), which compare target and actual results, are built for that.

![Microsoft Advertising automated bidding upgrade: steps for advertisers](/images/infographics/ig-microsoft-advertising-automated-bidding-upgrade-2.webp)

Our advice, from running campaigns on both Google and Microsoft, is to start with tracking. Confirm UET fires on every key action and that purchase revenue is passed as a real value, because a better model still needs good inputs; our guide to [GA4 events vs conversions](/ga4-events-vs-conversions-difference/) helps you decide what to count. Since Microsoft gives no date for when your account gets the new models, compare longer before and after periods around your own target changes rather than treating November 18 as the line.

Next, look at every Maximum CPC cap on a CPA or ROAS strategy. If one exists only out of habit, plan to remove it and lean on budgets, targets and conversion value rules instead. If you track revenue, pick one Search campaign with steady volume and real revenue values and test the move from Target CPA to Target ROAS, since that is where Microsoft reports its average 8% value gain.

Keep the platforms separate in your analysis if you also run Google Ads; our [Google Ads optimization tips](/25-google-ads-optimization-tips/) and the guide on [search campaigns vs Performance Max](/search-campaign-vs-performance-max/) cover the Google side. And if you see sharp swings that do not settle after one or two conversion cycles, raise a support ticket with dates and campaign IDs. Microsoft also takes feedback through its feedback portal and in product.
