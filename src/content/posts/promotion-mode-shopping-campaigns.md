---
title: "Promotion Mode Shopping Campaigns: Google Ads Beta Expands"
slug: "promotion-mode-shopping-campaigns"
date: "2026-11-30T07:35:00+05:30"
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

Retailers can now run Promotion Mode Shopping campaigns in Google Ads. Google's [About Promotion Mode help page](https://support.google.com/google-ads/answer/18111661?hl=en) says the feature is "Supported for standard Search, Shopping, and Performance Max campaigns." When Google announced the beta on June 15, it covered only Search and Performance Max, as [Search Engine Journal pointed out](https://www.searchenginejournal.com/google-adds-shopping-campaigns-to-promotion-mode-eligibility/599279/) on November 27, 2026.

Google hasn't said when Shopping was added. SEJ found that, as of November 27, the German, French and Spanish versions of the help page still listed only Search and Performance Max, so check your own account before you plan around it. PPC specialist [Adriaan Dekker also noticed the change](https://adriaan-dekker.nl/promotion-mode-now-works-in-shopping-campaigns-too-not-only-in-search-and/) on November 28.

The feature is built for short sales. For ecommerce teams that still run standard Shopping alongside or instead of Performance Max, it removes the need to lower Target ROAS by hand before a sale and remember to raise it again afterwards.

![Promotion Mode in Google Ads: 3 to 14 day promotions, Target ROAS tolerance from 5% to 90%, supported in Search, Shopping and Performance Max](/images/infographics/ig-promotion-mode-shopping-campaigns-1.webp)

## How Promotion Mode works

Google describes it this way: "Promotion Mode helps you capture extra traffic and conversions during short-term promotional events (of 3 to 14 days)." It does two things during the promotion window:

- It lowers your Target ROAS for a while, by a tolerance you set between 5% and 90%.
- It can add an optional extra daily budget for the promotion dates.

Google's help page includes a worked example: a 500% Target ROAS with a 20% tolerance, and a $100 average daily budget with $50 extra for a 5 day promotion. The charts below show those numbers.

<figure class="src-visual"><img src="/images/charts/chart-promotion-mode-shopping-campaigns-1.webp" alt="Bar chart of Google's Promotion Mode example: Target ROAS drops from 500% to 400% during the promotion"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18111661?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

<figure class="src-visual"><img src="/images/charts/chart-promotion-mode-shopping-campaigns-2.webp" alt="Bar chart of Google's Promotion Mode example: daily budget rises from $100 to $150 during the promotion"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18111661?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

Once the promotion is over, Google says, "your targets and budgets automatically return to their previous settings." If those targets or budgets moved a lot, Google suggests allowing 1 to 2 conversion cycles for Smart Bidding to settle. Turning Promotion Mode off early ends the promotion and returns the campaign to its normal settings.

The feature is still labelled "currently in an open beta", so the rules may change.

## Promotion Mode Shopping campaigns: what qualifies

Shopping campaigns are now allowed, but the bidding and budget rules are strict. The help page says Promotion Mode is "Supported only for campaigns utilizing Target ROAS (tROAS) bidding."

| Setting | Allowed in Promotion Mode? |
|---|---|
| Standard Search, Shopping, Performance Max | Yes |
| Campaign-level Target ROAS | Yes, required |
| Portfolio bid strategies | No |
| Shared budgets | No |
| Campaigns that have run prior experiments | No |
| Extra daily budget on average daily budgets | Yes |
| Extra daily budget on campaign total budgets | No, raise the total by hand |

A few more limits to know before a sale:

- Your normal spending limit still applies. Google says "you'll not be billed more than twice your daily budget in a single day."
- Promotion Mode tolerance and Smart Bidding Exploration tolerance add together. Google's example is 20% plus 20%, which gives 40%.
- If you change the bid strategy type during a scheduled or active promotion, for example from Target ROAS to Maximize conversion value, Promotion Mode switches off.
- Google discourages CPC bid limits with it.
- You can move the end date during a promotion as long as the total stays within 14 days, but you can't change the start date once it has begun.

For a refresher on how Target ROAS fits into Google's bidding options, read our guide to [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/).

## Timing rules for new and existing campaigns

Google sets two timing requirements. New campaigns should be built and set up at least 48 hours before the promotion starts. For existing campaigns, the help page says: "Ensure your campaign has run for at least one full conversion cycle using a daily budget before applying Promotion Mode."

Google also says to keep some budget flexibility. If the campaign becomes limited by budget, Smart Bidding Exploration may stop working. Our post on the [Google Ads budget pacing update](/google-ads-budget-pacing-update-2026/) explains how daily budgets are spent across a month.

## What advertisers should do now

![Promotion Mode setup steps: check eligibility, confirm Target ROAS and daily budget, set 3 to 14 day dates, choose tolerance, add extra budget, review after the sale](/images/infographics/ig-promotion-mode-shopping-campaigns-2.webp)

These steps are our recommendations, built on Google's help page.

1. Open a standard Shopping campaign, go to Settings, then "Budget and bidding optimization", and look for "Promotion mode". If it isn't there, the change may not have reached your account yet.
2. Check that the campaign uses its own Target ROAS, not a portfolio strategy, and that it has no shared budget and no past experiments.
3. List your December sale dates now. Each promotion needs 3 to 14 days, and new campaigns need 48 hours of lead time.
4. Tick "Ramp up spend quicker on promotion dates", set the start and end dates, and choose a Target ROAS tolerance. Remember that it stacks with any Exploration tolerance you already use.
5. Add an extra daily budget only if the campaign uses an average daily budget.
6. Don't switch the bid strategy while a promotion is scheduled or running.
7. After the sale, give Smart Bidding 1 to 2 conversion cycles before you judge results or change targets again.

If you run Performance Max as well, our [step by step Performance Max optimization guide](/how-to-optimize-performance-max-campaign-step-by-step/) and the comparison of [Search campaigns vs Performance Max](/search-campaign-vs-performance-max/) help you decide where a promotion budget belongs.

## FAQ about Promotion Mode in Shopping campaigns

### Can I use Promotion Mode with Maximize conversion value?

No. Google says it is supported only for campaigns using Target ROAS bidding, and switching the bid strategy type during a promotion turns Promotion Mode off.

### How long can a promotion run?

Between 3 and 14 days. You can extend or shorten the end date during the promotion, as long as the total stays within 14 days.

### Do I have to reset my Target ROAS after the sale?

No. Google says targets and budgets automatically return to their previous settings when the promotion ends.

### When did Shopping campaigns become eligible?

Google hasn't given a date. Search Engine Journal reported the help page change on November 27, 2026.
