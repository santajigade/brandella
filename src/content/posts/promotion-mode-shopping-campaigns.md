---
title: "Promotion Mode Shopping Campaigns: Google Ads Beta Expands"
slug: "promotion-mode-shopping-campaigns"
date: "2026-11-30T07:35:00+05:30"
updated: "2026-12-13T22:53:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "Promotion Mode", "Shopping campaigns", "Target ROAS", "Smart Bidding"]
description: "Promotion Mode Shopping campaigns are now supported in Google Ads. See the rules for the 3 to 14 day window, Target ROAS tolerance and extra daily budget."
focusKeyword: "promotion mode shopping campaigns"
takeaways:
  - "Google's Promotion Mode help page now lists standard Search, Shopping and Performance Max campaigns. The June beta covered only Search and Performance Max."
  - "Promotion Mode temporarily lowers Target ROAS for a sale of 3 to 14 days and can add an optional extra daily budget."
  - "It works only with campaign-level Target ROAS. Portfolio strategies, shared budgets and campaigns that ran experiments are excluded."
  - "Targets and budgets return to their earlier settings automatically when the promotion ends."
  - "Google asks for new campaigns to be set up at least 48 hours before a promotion and existing ones to have one full conversion cycle."
image: "/images/covers/promotion-mode-shopping-campaigns.webp"
imageAlt: "Google Ads Promotion Mode for Shopping campaigns"
format: "md"
---

Retailers can now run Promotion Mode Shopping campaigns in Google Ads. Google's [About Promotion Mode help page](https://support.google.com/google-ads/answer/18111661?hl=en) says the feature is "Supported for standard Search, Shopping, and Performance Max campaigns." When Google announced the beta on June 15, it covered only Search and Performance Max, as [Search Engine Journal pointed out](https://www.searchenginejournal.com/google-adds-shopping-campaigns-to-promotion-mode-eligibility/599279/) on November 27, 2026. PPC specialist [Adriaan Dekker also noticed the change](https://adriaan-dekker.nl/promotion-mode-now-works-in-shopping-campaigns-too-not-only-in-search-and/) on November 28.

For ecommerce teams that still run standard Shopping alongside or instead of Performance Max, this removes a chore: lowering Target ROAS by hand before a sale and remembering to raise it again afterwards.

![Promotion Mode in Google Ads: 3 to 14 day promotions, Target ROAS tolerance from 5% to 90%, supported in Search, Shopping and Performance Max](/images/infographics/ig-promotion-mode-shopping-campaigns-1.webp)

## How Promotion Mode works in Shopping campaigns

Google describes it this way: "Promotion Mode helps you capture extra traffic and conversions during short-term promotional events (of 3 to 14 days)." During the promotion window it lowers your Target ROAS by a tolerance you set between 5% and 90%, and it can add an optional extra daily budget for the promotion dates.

Google's help page includes a worked example: a 500% Target ROAS with a 20% tolerance, and a $100 average daily budget with $50 extra for a 5 day promotion. The charts show those numbers.

<figure class="src-visual"><img src="/images/charts/chart-promotion-mode-shopping-campaigns-1.webp" alt="Bar chart of Google's Promotion Mode example: Target ROAS drops from 500% to 400% during the promotion"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18111661?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

<figure class="src-visual"><img src="/images/charts/chart-promotion-mode-shopping-campaigns-2.webp" alt="Bar chart of Google's Promotion Mode example: daily budget rises from $100 to $150 during the promotion"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18111661?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

Once the promotion is over, "your targets and budgets automatically return to their previous settings." If those targets or budgets moved a lot, Google suggests allowing 1 to 2 conversion cycles for Smart Bidding to settle. Turning Promotion Mode off early ends the promotion and returns the campaign to its normal settings.

To set it up, open the campaign's Settings, go to "Budget and bidding optimization" and look for "Promotion mode". Tick "Ramp up spend quicker on promotion dates", set the start and end dates, choose a tolerance and, if you want, an extra daily budget.

## The fine print before a sale

The bidding rules are strict. Promotion Mode is "Supported only for campaigns utilizing Target ROAS (tROAS) bidding," and the strategy has to be set at campaign level. Portfolio bid strategies, shared budgets and campaigns that have run prior experiments are not supported. Portfolios are changing in other ways too: from January 18, 2027, [Smart Bidding Exploration settings in portfolios also apply to Shopping campaigns](/smart-bidding-exploration-shopping-portfolios/). The extra daily budget works only with average daily budgets; with a campaign total budget, you raise the total by hand.

Timing has its own rules. New campaigns should be built at least 48 hours before the promotion starts. For existing ones, Google says: "Ensure your campaign has run for at least one full conversion cycle using a daily budget before applying Promotion Mode." Google also asks you to keep some budget flexibility, because Smart Bidding Exploration may stop working if the campaign becomes limited by budget. Our post on the [Google Ads budget pacing update](/google-ads-budget-pacing-update-2026/) explains how daily budgets are spent across a month.

A few more limits:

- Your normal spending limit still applies. Google says "you'll not be billed more than twice your daily budget in a single day."
- Promotion Mode tolerance and Smart Bidding Exploration tolerance add together. Google's example is 20% plus 20%, which gives 40%.
- Changing the bid strategy type during a scheduled or active promotion, for example from Target ROAS to Maximize conversion value, switches Promotion Mode off.
- Google discourages CPC bid limits with it.
- You can move the end date during a promotion as long as the total stays within 14 days, but you can't change the start date once it has begun.

The feature is still labelled "currently in an open beta", so these rules may change. For how Target ROAS fits into Google's bidding options, read our guide to [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/).

![Promotion Mode setup steps: check eligibility, confirm Target ROAS and daily budget, set 3 to 14 day dates, choose tolerance, add extra budget, review after the sale](/images/infographics/ig-promotion-mode-shopping-campaigns-2.webp)

## FAQ about Promotion Mode Shopping campaigns

### When did Shopping campaigns become eligible?

Google hasn't given a date. Search Engine Journal reported the help page change on November 27, 2026, and found that the German, French and Spanish versions still listed only Search and Performance Max that day. When we checked the English page again in December, it still listed Search, Shopping and Performance Max and still called the feature an open beta.

### Why can't I see Promotion Mode in my Shopping campaign?

The change may not have reached your account yet, or the campaign may not qualify. Check that it uses its own Target ROAS, not a portfolio strategy, with no shared budget and no past experiments.

### Can I use Promotion Mode with Maximize conversion value?

No. It is supported only for Target ROAS bidding, and switching the bid strategy type during a promotion turns it off.

### Do I have to reset my Target ROAS after the sale?

No. Targets and budgets return to their previous settings automatically. Give Smart Bidding 1 to 2 conversion cycles before you judge results or change targets again.

### Should the promotion budget go to Shopping or Performance Max?

That depends on your account. Our [step by step Performance Max optimization guide](/how-to-optimize-performance-max-campaign-step-by-step/) and the comparison of [Search campaigns vs Performance Max](/search-campaign-vs-performance-max/) can help you decide.
