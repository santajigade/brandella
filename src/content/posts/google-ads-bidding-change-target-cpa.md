---
title: "Target CPA Bidding After Google's August 2026 Change"
slug: "google-ads-bidding-change-target-cpa"
date: "2026-07-17T08:11:27"
updated: "2026-12-31T14:30:00+05:30"
author: "santajigade"
categories: ["google-ads", "paid-media"]
primaryCategory: "paid-media"
description: "Target CPA in Google Ads after the August 2026 change: who it affected, worked numbers for budget-limited campaigns, and how to set a new target now."
focusKeyword: "Target CPA"
takeaways:
  - "Since August 17, 2026, budget-limited Target CPA and Target ROAS campaigns bid toward the target you set instead of quietly beating it. Rollout finished August 27."
  - "A campaign converting at $5 against a $10 Target CPA now moves toward $10, but Google says daily and monthly budget limits are still respected and spend does not rise."
  - "Google never changes your target for you. You can keep it, match it to last month's actual CPA, set a custom number, switch to Maximize conversions or raise the budget."
  - "Search, Shopping, Performance Max, Demand Gen and Travel were in scope. App, Video reach and Video view kept their old behavior, and campaign total budgets did not change."
  - "Wait 1 to 2 conversion cycles before judging a new target, and do not add data exclusions or bid limits just because of this update."
image: "/wp-content/uploads/2026/07/Target-CPA.webp"
imageAlt: "Target CPA"
words: 2625
views: 221
kind: "guide"
format: "md"
---

Target CPA is the Google Ads bid strategy that tries to get as many conversions as possible at the average cost per conversion you choose. On August 17, 2026, Google changed how it behaves when a campaign is "Limited by budget": those campaigns now bid toward the target you set, even if they used to come in well under it. The rollout finished on August 27, 2026.

So if a campaign with a $10 Target CPA used to convert at $5 because its budget was tight, it now moves toward $10. This guide covers what changed, which campaigns it reached, what that does to the numbers, and how to choose a target now that the change is in place.

## How Target CPA bidding works

Google's help page [About Target CPA bidding](https://support.google.com/google-ads/answer/6268632) describes it as an automated strategy that sets bids to get as many conversions as possible at or around your desired average cost per conversion. It draws on historical data and on signals available at auction time, such as device, browser, location, time of day and remarketing lists.

The figure Google aims for is an average, not a cap on each conversion. A campaign can start on Target CPA with no conversion history.

Three details matter before you touch any target:

- The name changed in June 2026. "Maximize conversions with a Target CPA" is now just labeled "Target CPA". Google says no action is needed.
- Device adjustments change the target. A $10 Target CPA with a +40% mobile adjustment becomes a $14 target on mobile. A -100% adjustment excludes that device.
- Bid limits are not recommended. Google's help page advises against setting them on Target CPA.

Before you use it, Google says you need working conversion tracking. You should also be comfortable with spend reaching up to 2 times your average daily budget on a given day, because that is how Google Ads daily budgets work. Our [Google Ads budget pacing guide](/google-ads-budget-pacing-update-2026/) runs through that math.

The "Average target CPA" column in reports is a traffic weighted average of the targets the strategy optimized for. If you change targets during a month or use device adjustments, that column will not match any single number you typed.

## What happened in summer 2026

Google announced the change on June 15, 2026, in a post on [bidding and budgeting updates](https://business.google.com/us/accelerate/announcements/bidding-and-budgeting-updates-to-scale-your-growth/). It was one of three updates in that post. The full timeline:

| Date | What happened |
|---|---|
| June 15, 2026 | Google announces the bidding target optimization update alongside Smart Bidding Exploration and Promotion mode |
| June 2026 | "Maximize conversions with a Target CPA" is relabeled "Target CPA" |
| July 6, 2026 | Notifications start appearing in Google Ads and the Bid Target Adjustment Tool becomes available |
| August 17, 2026 | The change rolls out globally |
| August 27, 2026 | Rollout complete; Performance Planner forecasts stabilize after this date |

Google explains the change on its help page about [changes to target based bid strategies](https://support.google.com/google-ads/answer/17061251?hl=en). Before August 17, a budget-limited campaign on Target CPA or Target ROAS could run well ahead of its target, so its results were hard to predict whenever the budget moved. Now those campaigns perform more consistently toward the target, including after budget changes.

Google's own example uses the same numbers as ours: a $10 Target CPA with an actual CPA of $5. After the change, that campaign moves toward roughly $10.

It is a bidding change only. The [FAQ for the update](https://support.google.com/google-ads/answer/17125145?hl=en) says auction mechanics did not change, and it applies to every conversion type, including offline, view-through and engaged-view conversions.

![Before and after the August 17, 2026 Target CPA change for budget-limited campaigns](/images/infographics/ig-google-ads-bidding-change-target-cpa-1.webp)

## Which campaigns the change reached

The update only touches campaigns that are both on a target based strategy and limited by budget. If a campaign on Target CPA has room in its budget, nothing changed for it.

| In scope | Not in scope |
|---|---|
| Target CPA, Target ROAS, and Target CPC (Demand Gen only) | Manual CPC, Target Impression Share, Target CPM |
| Search, Shopping, Performance Max, Demand Gen and Travel campaigns | App, Video reach and Video view campaigns (keep previous behavior) |
| Campaigns managed in Google Ads or Search Ads 360 | Target campaigns that are not limited by budget |
| Demand Gen in Display & Video 360 | Campaign total budgets ("won't change") |
| | Hotel and Display (already worked this way) |

Performance Max and Demand Gen can also show shifts in how traffic is spread across channels, since both buy across several Google surfaces. Watch the channel split in those campaigns, not only the CPA.

Maximize conversions without a target is not on the in-scope list either. If your account runs mostly on manual CPC or Maximize conversions with no target set, this update did not affect it directly.

## Worked numbers: a budget-limited campaign before and after

Here is a made-up lead generation campaign, used only to show the arithmetic.

- Average daily budget: $100
- Target CPA: $10
- Status: Limited by budget
- Actual CPA before August 17: $5

At $100 a day and $5 per conversion, the campaign was buying about 20 conversions a day. The budget ran out every day, so the campaign stayed "Limited by budget", and the low CPA looked like a bonus.

After the change, the strategy bids toward the $10 target. Google says the change does not increase spend and that daily and monthly limits are always respected, so the budget stays at $100. If CPA moves all the way to $10, the same $100 buys about 10 conversions.

| | Before August 17 | After the change (if CPA reaches target) |
|---|---|---|
| Daily budget | $100 | $100 |
| Actual CPA | $5 | about $10 |
| Conversions per day | about 20 | about 10 |
| Spend per day | about $100 | about $100 |

That is the worst case for a campaign that was beating its target by half. The real result depends on how far below target it was running and how much competition it bids against. Either way, a target you set a year ago and never reviewed now decides your cost per conversion, where before the tight budget often hid it.

The Target ROAS version runs the other way. If your target return was lower than what the campaign actually earned, the campaign now moves down toward that lower target.

### Why a stale target is the usual problem

Many advertisers set a Target CPA once, when the campaign launches, and rarely look at it again unless something breaks. As an account matures and conversion tracking improves, a target that felt ambitious can turn into an easy one.

While the budget was tight, that easy target did little harm, because the campaign beat it anyway. Since August, the target itself sets the pace, and Google leaves it to you to change it.

## Your five options, and when each one fits

Google states it plainly: "Google won't automatically adjust your bidding targets or budgets." On the help page for the change it lists the choices, and the Bid Target Adjustment Tool, available since July 6, 2026, covers the first three.

| Option | What happens | When it fits |
|---|---|---|
| Keep your current target | The campaign moves toward that target | The target already reflects the CPA you are happy to pay |
| Adjust to recent performance | Target is set from the previous month's actual CPA or ROAS, excluding the conversion delay period | You liked the lower CPA you were getting and want to keep it |
| Set a custom number | You choose the new target | Your goals or margins changed since launch |
| Switch to Maximize conversions or Maximize conversion value | No target; actual CPA or ROAS fluctuates with the budget | You care more about volume within a fixed budget than a stable CPA |
| Increase the budget | The campaign is no longer budget-limited | You have room to spend and the target is right |

For the budget route, Google suggests keeping the daily budget comfortably higher than the average daily spend, checking the Recommendations page, and waiting 1 to 2 conversion cycles before you judge it.

The switch to Maximize conversions is the most misunderstood option. It gives up the target entirely, so CPA can rise or fall as the budget changes. That suits a team that wants to spend a fixed amount and get as many conversions as it can. It does not suit a team that reports to a hard CPA limit.

If you are in lead generation with only a few conversions a month, read Google's advice on [Smart Bidding for low volume lead gen](/smart-bidding-low-volume-lead-gen/) before you pick. A target built on very few conversions is noisy whichever option you choose.

## How to set a new Target CPA

These steps follow Google's own guidance from the help pages above.

1. Find the affected campaigns. Filter your campaigns for "Limited by budget" combined with Target CPA, Target ROAS or Demand Gen Target CPC. That list covers the campaigns this change touched.
2. Check conversion tracking first. A target is only as good as the conversions behind it. If you have not set up [enhanced conversions](/enhanced-conversions-explained-setup-benefits/), fix measurement before moving targets.
3. Pull last month's actual CPA. Google's "adjust to recent performance" option uses the previous month's actual CPA, excluding the conversion delay period. Leave out the most recent days, because late conversions have not arrived yet.
4. Compare with the recommended target. Google's recommended Target CPA is based on the average CPA of the last 30 days, adjusted for conversion delays. Campaigns with fewer than 7 conversions get no recommended target.
5. Model it. Use the [bid strategy simulator](https://support.google.com/google-ads/answer/7074566) to see what a different target might do to conversions and cost.
6. Save as an experiment if you are unsure. Google offers this when you change the strategy, so you can test a new target against the old one.
7. Change portfolio targets at the right level. For portfolio strategies and shared budgets, change the target at the portfolio or shared budget level, not campaign by campaign.

### A worked target reset

Take another made-up campaign. Last month it spent $1,800 and recorded 40 conversions, leaving out the final days that sit inside its conversion delay. Its actual CPA was $1,800 / 40 = $45. Its Target CPA is still $60 from launch.

Under the new behavior, a budget-limited campaign with a $60 target moves toward $60. If $45 is what you want to keep paying, matching the target to recent performance sets it near $45. If $45 is also the most a lead is worth to you, keep it there. If a lead is worth $70 and you want more volume, raise the budget so the campaign stops being budget-limited, and keep the target where your margins allow.

Google suggests measuring results over the last 30 days with at least 30 conversions. With fewer than that, a single good or bad week can move the average a lot.

![Steps to review and reset a Target CPA after the August 2026 change](/images/infographics/ig-google-ads-bidding-change-target-cpa-2.webp)

## Judging results after a target change

Smart Bidding reacts to a target change in real time, but conversions take time to arrive. The FAQ asks you to wait 1 to 2 conversion cycles before you evaluate. If most of your leads convert within a week, that means one to two weeks of data before you decide anything.

Google also says not to apply data exclusions or new bid limits just because of this update. Performance Planner forecasts stabilized after August 27, 2026, so a plan built after that date reflects the new behavior.

What to watch in those first cycles:

| Metric | What a healthy shift looks like | What needs a closer look |
|---|---|---|
| Actual CPA | Moving toward your target | Running well above target for 2 cycles |
| Conversions | Down only as far as the target implies | Falling much more than the CPA rise explains |
| Spend | Same as before; Google says it does not increase | Spend above your normal daily and monthly limits (should not happen) |
| Channel mix (Performance Max, Demand Gen) | Some redistribution | One channel taking most of the budget with weak results |

## The other two June 2026 updates

The same June 15 announcement included two related changes that matter when you plan targets.

**Smart Bidding Exploration** expanded to all Performance Max campaigns without a product feed, with a beta for Shopping and Performance Max campaigns that use a feed. Google cited internal data from March 11 to April 11, 2025: an 18% rise in unique search query categories with conversions and 19% more conversions. Our post on [Smart Bidding Exploration in Shopping portfolios](/smart-bidding-exploration-shopping-portfolios/) covers its next step.

**Promotion mode** is a beta for Search and Performance Max that lets you schedule a temporary ROAS tolerance and extra daily budget for peak periods. It works with both daily and campaign total budgets. If you run sales events, it is a cleaner tool than loosening your main target for a week. See how [Promotion mode works for Shopping campaigns](/promotion-mode-shopping-campaigns/).

## Mistakes to avoid with Target CPA now

- Setting the target from your best week. A target built on one strong week will throttle volume once the average returns. Use the previous month, minus the conversion delay.
- Judging a new target after two days of data, before conversions catch up.
- Adding bid limits or data exclusions as a reaction. Google specifically advises against doing this because of the August change.
- Forgetting old campaigns. A paused campaign with an old target follows the new behavior once it runs again and hits its budget limit.
- Editing portfolio campaigns one at a time. For portfolios and shared budgets, the target lives at the portfolio or shared budget level.
- Blaming the change for higher spend. The FAQ answers "Will spend increase?" with "No." If spend climbs, look at your budgets and budget edits instead.

If your targets already matched current results, this change made little difference to you, which is a good reason to review them every quarter. For value based setups, our guide to [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) explains how Target ROAS fits in.

## FAQ about Target CPA

### What is Target CPA in Google Ads?

Target CPA is an automated Smart Bidding strategy. It sets bids to get as many conversions as possible at the average cost per conversion you choose, using your account history and auction-time signals such as device, location and time of day. Since June 2026 it is labeled simply "Target CPA" in the interface.

### What changed for Target CPA on August 17, 2026?

Campaigns that are limited by budget and use Target CPA, Target ROAS or Demand Gen Target CPC now perform more consistently toward the target you set, even after budget changes. Before, they could run well under target. The change rolled out globally on August 17 and was complete by August 27, 2026.

### Did the change increase ad spend?

No. Google's FAQ answers that question with "No" and says daily and monthly budget limits are always respected. What can rise is the cost per conversion, if a campaign had been beating its target.

### Which campaigns were not affected?

App, Video reach and Video view campaigns kept their previous behavior. Hotel and Display already worked this way. Campaigns not limited by budget, manual CPC, Target Impression Share, Target CPM and campaign total budgets did not change.

### How do I choose a new Target CPA?

Start from the previous month's actual CPA, leaving out the conversion delay period, and compare it with Google's recommended target, which uses the last 30 days. Check what a lead is worth to you, test the target in the bid simulator or as an experiment, then wait 1 to 2 conversion cycles before judging it.

### Why is there no recommended target for my campaign?

Google does not show a recommended target for campaigns with fewer than 7 conversions. With that little data, set the target from your own margins and give the campaign more time, or bid on a higher volume conversion step.
