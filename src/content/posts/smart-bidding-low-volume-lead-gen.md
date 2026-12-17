---
title: "Low Volume Lead Gen: Google's Smart Bidding Advice"
slug: "smart-bidding-low-volume-lead-gen"
date: "2026-12-07T17:42:00+05:30"
updated: "2026-12-17T12:45:00+05:30"
author: "santajigade"
categories: ["paid-media", "ppc-strategy"]
primaryCategory: "ppc-strategy"
tags: ["Smart Bidding", "Lead generation", "Offline conversions", "Google Ads"]
description: "Low volume lead gen advice from Google: bid on a step with 15 conversions in 30 days and import closed deals as secondary Smart Bidding signals."
focusKeyword: "low volume lead gen"
takeaways:
  - "Google typically recommends at least 15 conversions in 30 days for the action you bid toward, ideally within 7 days of the click."
  - "A business closing 10 deals a month on a 45 day cycle should bid on an earlier qualified step, not closed deals."
  - "Closed deals can still be imported as secondary conversions; Google says no volume minimum applies to them."
  - "Value-based bidding should wait until lead values reflect real revenue differences."
image: "/images/covers/smart-bidding-low-volume-lead-gen.webp"
imageAlt: "Smart Bidding for low volume lead generation accounts"
format: "md"
---

Can Smart Bidding work for low volume lead gen, when you only close a handful of deals a month? Ginny Marvin, Google's Ads Liaison, answered that in the December 2, 2026 edition of her [Ads Decoded newsletter on LinkedIn](https://www.linkedin.com/pulse/optimizing-low-volume-lead-gen-quality-google-ads--ndlfc/). It can, if you pick the right conversion to bid on.

Her example, as [Search Engine Journal reported](https://www.searchenginejournal.com/marvin-smart-bidding-can-learn-from-just-10-closed-deals-a-month/600389/), was a business that closes 10 deals a month and takes 45 days to make a sale. The answer has two halves: bid on an earlier step, and keep feeding the closed deals back to Google anyway. Each half has its own traps.

## Why low volume lead gen breaks the usual bidding target

SEJ reports Marvin saying Google "typically recommends at least 15 conversions across the account in the past 30 days for the action you bid toward." Ideally that action happens within seven days of the ad click. It is the same kind of bar Google sets before adding a target CPA to [pay-per-lead Performance Max campaigns](/google-ads-pay-per-lead-goals-terms/).

The 10 closed deals in the example fail on both counts. There are fewer than 15, and they land weeks after the click. If closed deals were the only primary goal, Smart Bidding would wait weeks for feedback on every change it made.

Volume and delay are separate problems, and an account can fail on either one. A step with 30 conversions a month that lands 40 days after the click is still slow feedback. A step that happens the same day but only 8 times a month is still thin.

## Picking the step Smart Bidding can learn from

The fix is to move the primary goal up the funnel to a step that is frequent and fast enough. SEJ quotes the guidance that booked consultations "may be a better fit if they happen sooner and often enough." The rule of thumb that [Adriaan Dekker summed up](https://adriaan-dekker.nl/only-10-qualified-leads-a-month-smart-bidding-can-still-optimize-for-lead/) is to bid on the deepest funnel stage that still reaches 15 or more conversions in 30 days, ideally with less than 7 days of delay.

Here's how that could look in a B2B funnel. The volumes are our illustration, not Google's.

| Funnel step | Example monthly volume | Time after click | Use as |
|---|---|---|---|
| Form fill | 120 | Same day | Not primary on its own if spam is common |
| Qualified lead | 40 | 2 to 5 days | Primary goal |
| Booked consultation | 18 | 4 to 7 days | Primary goal if it meets 15 in 30 days |
| Closed deal | 10 | About 45 days | Secondary signal |

In this funnel, the booked consultation is the deepest step that clears the bar, but only just. Our view: a slow month could drop it below 15, so if your volume swings, the qualified lead is the safer primary goal.

## Closed deals stay in the loop as secondary signals

Bidding on an earlier step doesn't mean dropping your sales data. Keep importing closed deals, but as secondary conversions. SEJ reports that Search Journey Awareness can use imported sales to inform bids while a campaign optimizes for consultations, across Search campaigns (including AI Max) and Search inventory in Performance Max.

Google says there is no minimum volume for secondary conversions used this way, according to both SEJ and [Relevant Audience's write-up of the newsletter](https://www.relevantaudience.com/google-ads-en/google-ads-decoded-low-volume-lead-gen-quality/). So 10 deals a month is not too few to import. SEJ adds that, according to Google, Smart Bidding can ignore secondary signals it predicts won't help, so an import is an input, not a guarantee that bids will change.

For the import itself, Dekker suggests Google Ads Data Manager with [enhanced conversions](/enhanced-conversions-explained-setup-benefits/), even at low volume. Expect one side effect. When form fills move from primary to secondary, your reported conversion count drops even if sales books the same number of meetings. SEJ and Relevant Audience both flag this, so warn whoever reads the reports before you switch.

## Three setup errors that teach Smart Bidding the wrong lesson

The first is making a cheap step and a deeper step both primary. Target CPA and Maximize Conversions count them equally, so a campaign can hit its CPA target with form fills while few people book. Dekker puts it plainly: they "treat them as equal and chase the easiest clicks."

The second is the wrong goal category. SEJ and Relevant Audience both say conversion actions should sit under a lead category such as "Qualified lead" or "Converted lead" in Goals, Conversions, Summary. Actions left under "Other" are excluded.

The third is spam. If junk submissions fire your conversion tag, Smart Bidding learns to find more junk. Marvin's advice, per SEJ, is to verify contact details before the tag fires, and Dekker and Relevant Audience both recommend reCAPTCHA, double opt-in and business email checks. A related filter is price: if many inquiries come from people whose budgets fall below your minimum, SEJ reports the advice to state that price in the ad or on the landing page.

## When value-based bidding is worth the switch

It's tempting to give each lead a score and switch to Maximize Conversion Value. SEJ quotes Marvin's warning that Smart Bidding "treats passed conversion values as ground truth." It cannot check whether a predicted score matches real revenue, so a wrong score is learned as fact.

The test she suggests is whether lead types actually close at different rates or produce different deal sizes. Until you have the history to show that, stay on Maximize Conversions or [Target CPA](/google-ads-bidding-change-target-cpa/), bidding on a qualified action. Our explainer on [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) covers when the switch makes sense.

## What to do at your account size

![Checklist for setting up Smart Bidding on a low volume lead gen account](/images/infographics/ig-smart-bidding-low-volume-lead-gen-1.webp)

This part is our reading of the guidance, not Google's own advice. Start by counting each funnel step for the last 30 days and noting the average delay from click; everything else depends on those two numbers.

If no qualified step reaches 15 in 30 days, the newsletter's bar is out of reach for now, and the work is in the data rather than the bid strategy. Block spam, put every action in the right lead category and start importing closed deals as secondary conversions, since those have no minimum. That way, the signals are clean when volume grows.

If you look like Marvin's example, with around 10 deals a month and an earlier step that clears 15, make that step your only primary goal and move form fills and closed deals to secondary. Turn on the closed deal import and judge the change on booked meetings and sales, not on the reported conversion count.

If a step close to revenue already clears 15 a month within about a week of the click, bid on that step. Value-based bidding becomes worth testing only once your own data shows different lead types closing at different rates or sizes.

Whichever group you are in, give the account a full sales cycle before judging results. For more on finding leads worth bidding on, see our [playbook on high quality leads](/how-to-generate-high-quality-leads-2026/).
