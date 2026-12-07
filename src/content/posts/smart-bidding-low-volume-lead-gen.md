---
title: "Low Volume Lead Gen: Google's Smart Bidding Advice"
slug: "smart-bidding-low-volume-lead-gen"
date: "2026-12-07T17:42:00+05:30"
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

The example in the newsletter was a business that closes 10 deals a month and takes 45 days to make a sale, as [Search Engine Journal reported](https://www.searchenginejournal.com/marvin-smart-bidding-can-learn-from-just-10-closed-deals-a-month/600389/). That's too few and too slow to bid on directly, so the advice is to bid on an earlier step and keep feeding the closed deals back to Google.

## The 15 conversion bar for low volume lead gen

Search Engine Journal reports Marvin saying Google "typically recommends at least 15 conversions across the account in the past 30 days for the action you bid toward." Ideally that action happens within seven days of the ad click. It is the same kind of bar Google sets before adding a target CPA to [pay-per-lead Performance Max campaigns](/google-ads-pay-per-lead-goals-terms/). The 10 closed deals in the example fail on both counts: there are fewer than 15, and they land weeks after the click.

So the closed deal cannot be the primary goal for that account. A booked consultation or a qualified lead can be, if it happens often enough and soon enough. SEJ quotes the guidance that booked consultations "may be a better fit if they happen sooner and often enough."

Here's how that could look in a B2B funnel. The volumes are our illustration, not Google's.

| Funnel step | Example monthly volume | Time after click | Use as |
|---|---|---|---|
| Form fill | 120 | Same day | Not primary on its own if spam is common |
| Qualified lead | 40 | 2 to 5 days | Primary goal |
| Booked consultation | 18 | 4 to 7 days | Primary goal if it meets 15 in 30 days |
| Closed deal | 10 | About 45 days | Secondary signal |

The rule of thumb that [Adriaan Dekker summed up](https://adriaan-dekker.nl/only-10-qualified-leads-a-month-smart-bidding-can-still-optimize-for-lead/) is to bid on the deepest funnel stage that still reaches 15 or more conversions in 30 days, ideally with less than 7 days of delay.

## Closed deals still count as signals

Bidding on an earlier step doesn't mean dropping your sales data. Keep importing closed deals, but as secondary conversions. SEJ reports that Search Journey Awareness can use imported sales while a campaign optimizes for consultations, across Search campaigns (including AI Max) and Search inventory in Performance Max.

Google says there is no minimum volume for secondary conversions used this way, according to both SEJ and [Relevant Audience's write-up of the newsletter](https://www.relevantaudience.com/google-ads-en/google-ads-decoded-low-volume-lead-gen-quality/).

![Checklist for setting up Smart Bidding on a low volume lead gen account](/images/infographics/ig-smart-bidding-low-volume-lead-gen-1.webp)

## Mistakes that quietly break lead quality

One common error is making a cheap step and a deeper step both primary. Dekker puts it plainly: Target CPA and Maximize Conversions "treat them as equal and chase the easiest clicks." If form fills and booked consultations are both primary, the system will happily buy more form fills.

Another is the wrong goal category. SEJ and Relevant Audience both say conversion actions should sit under a lead category such as "Qualified lead" or "Converted lead" in Goals, Conversions, Summary. Actions left under "Other" are excluded.

Then there's spam. If junk submissions fire your conversion tag, Smart Bidding learns to find more junk. Both Dekker and Relevant Audience recommend reCAPTCHA, double opt-in and business email checks before the tag fires, and SEJ notes the advice to verify contact details first.

## Why value-based bidding can wait

It's tempting to give each lead a score and switch to Maximize Conversion Value. SEJ quotes Marvin's warning that Smart Bidding "treats passed conversion values as ground truth" and cannot check whether a predicted score matches real revenue.

The advice is to stay on Maximize Conversions or [Target CPA](/google-ads-bidding-change-target-cpa/), bidding on a qualified action, until you have enough history to back up your values. Our explainer on [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) covers when the switch makes sense.

## A setup checklist for low volume accounts

This is our checklist based on the guidance above:

1. Count each funnel step for the last 30 days and note the average delay from click.
2. Pick the deepest step with at least 15 conversions and, ideally, under 7 days of delay as your only primary goal.
3. Move form fills and closed deals to secondary. Expect your reported conversion count to drop; SEJ and Relevant Audience both flag this.
4. Put each action in the right lead category, not "Other."
5. Import closed deals from your CRM. Dekker suggests Google Ads Data Manager with [enhanced conversions](/enhanced-conversions-explained-setup-benefits/), even at low volume.
6. Block spam before the tag fires.
7. If your budget is too small for some prospects, SEJ reports the advice to state your minimum price in the ad or on the landing page so unqualified leads filter themselves out.

Once the account has a primary goal it can actually learn from, give it a full sales cycle before judging results. For more on finding leads worth bidding on, see our [playbook on high quality leads](/how-to-generate-high-quality-leads-2026/).
