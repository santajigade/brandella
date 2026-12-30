---
title: "Call-Only Ads End in February 2027: Move to Call Assets"
slug: "call-only-ads-ending-february-2027"
date: "2026-12-29T17:40:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "call-only ads", "call assets", "responsive search ads", "lead generation"]
description: "Call-only ads stop getting impressions in February 2027. Google's call assets page now flags the cutoff. Here is how to move to call assets and keep calls."
focusKeyword: "call-only ads"
takeaways:
  - "Existing call-only ads stop receiving impressions in February 2027. Google has not given an exact day."
  - "Google's call assets help page now carries a deprecation notice tying the change to the end of the expanded text ad framework."
  - "The replacement is a responsive search ad with a call asset, but call assets do not show with every impression."
  - "Before you switch, turn on call reporting, make Call from ads a primary conversion and check your phone number passes verification."
image: "/images/covers/call-only-ads-ending-february-2027.webp"
imageAlt: "Google Ads call-only ads ending in February 2027"
format: "md"
---

Call-only ads have roughly a month left. Google's [About call assets](https://support.google.com/google-ads/answer/2453991?hl=en) help page now opens with a warning: "Call-only ads will be fully deprecated in February 2027 as the expanded text ad (ETA) framework is deprecated across Google." Any call-only ad still live in your account will stop receiving impressions that month.

None of this is new policy. It is the last stage of a plan Google published in October 2025. What changed this week is how loudly Google says it. [PPC Times](https://ppctimes.com/news/google-ads-call-only-ads-deprecated-february-2027) noticed the notice, along with a new comparison table, on December 28, 2026. Google did not date the edit.

If phone leads matter to your business (local services, clinics, trades, insurance, legal), finish this change in January.

## From announcement to shutdown

Google first explained the change on an [Action Required](https://support.google.com/google-ads/answer/16598240?hl=en) page dated October 3, 2025 and signed by Sheetal Jain, a Product Manager on Google Ads. It said "call ads are being replaced by responsive search ads with call assets" and set out two dates. Every Google page we checked repeats those two dates, and none of them names a day.

| When | What happens |
|---|---|
| October 3, 2025 | Google announces the move from call ads to call assets |
| February 2026 | Google removes every option for creating a new call-only ad |
| December 2026 | The call assets help page adds a deprecation notice and a comparison table |
| February 2027 | Existing call-only ads stop receiving impressions |

The [About call ads](https://support.google.com/google-ads/answer/6341403?hl=en) page has the same advice: Google "strongly" recommends "migrating your call ads to call assets immediately to ensure that your ads are eligible to be shown." Leave it until February and you risk losing calls.

## What a call-only ad did that a call asset will not

The format is going because it was built on the old expanded text ad framework. Google's new comparison table says it plainly. Call-only ads are "static content ad creatives built on top of expanded text ads (ETAs)". Call assets are "dynamic content ad creatives built on top of responsive search ads".

A call-only ad had fixed fields. The chart below shows the character limits Google lists for them. If you leave out the Final URL, the ad has no tappable headline and a tap on it starts the call. The whole ad was effectively a phone button.

<figure class="src-visual"><img src="/images/charts/chart-call-only-ads-ending-february-2027-1.webp" alt="Bar chart of call-only ad field character limits: description 90, headline 30, business name 25, display path 15"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/6341403?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help, About call ads</a></figcaption></figure>

Call assets work differently. The call assets page says they appear as an extension, a button or inside an action carousel, and adds that "like other ad assets, call assets don't appear with every ad impression." A call click costs "the same as headline clicks". Call assets run in Search, Performance Max and Smart campaigns. Google says they "may not serve" on Display.

Our take, not Google's: expect fewer calls and more website visits from the same budget. A call-only ad made the call the only action. A responsive search ad with a call asset gives people a choice, and some will click through to your site instead. Have your landing page and its click to call button ready for them, and look again at whether you have [conversion tracking you trust](/enhanced-conversions-explained-setup-benefits/) for both kinds of lead. If you want leads without a site visit, Google has also set new [spend rules for Google Ads lead form assets](/google-ads-lead-form-assets-spend-rule/) in Search.

## How to move call-only ads to call assets

Google's [transition guide](https://support.google.com/google-ads/answer/16619010?hl=en) has three stages. We have added the checks that tend to trip people up.

1. Find what is left. The call assets page tells you to review the Ad type column. Filter your ads by call ad, and note the ad groups and keywords that still depend on them.
2. Prepare the account. Add your business name in account or campaign settings. Then add every phone number you use as a call asset. Numbers must be in strict E.164 format, such as +12345678900. The exact number has to appear in your site's source, or your domain has to be verified through Search Console. Vanity, premium and fax numbers are not allowed.
3. Build or edit the responsive search ads. In each ad group that ran a call-only ad, create or modify a responsive search ad and attach the call asset under "More Asset Types". You can add call assets at the account, campaign or ad group level. The most specific level wins, so an ad group number overrides a campaign number.
4. Remove the old ad last. Google's advice is to remove the call ad only "after your new or modified responsive search ads is approved and begins performing". Do not delete first and hope.

Watch for tracking numbers. The help page warns that dynamic number insertion or third party call tracking can lead to an "Unverified Phone Number" disapproval. If your site swaps numbers, check the asset status after it goes live. If you verify your domain later, you have to submit the asset again.

The call-only ad headlines and descriptions you already wrote are worth reusing. They were written for people about to phone you. For extra ideas on what Google may show around them, our piece on [callouts serving as headlines](/google-ads-callouts-as-headlines/) explains another recent change to how responsive search ads are put together.

## Settings that decide whether the calls keep coming

Google also published a [checklist for call asset performance](https://support.google.com/google-ads/answer/16619278?hl=en). Most of it is about measurement, because bidding can only chase calls it can see.

- Turn on call reporting. It uses Google forwarding numbers and works only on the Search Network. Google creates a conversion called "Call from ads" by default.
- Make that conversion primary. In Goals, open Conversions, then Summary. Find the goal that includes the call conversion (by default it is Phone call lead). Open the action, choose Edit settings, set action optimization to Primary and save. Google notes that counting call conversions "might affect your bids if you're using auto-bidding".
- Narrow goals. If calls are the only lead you want, Google says to remove other goals from campaign settings. If a campaign has several goals, it recommends Maximize conversion value and setting a value that reflects a high quality lead. Our earlier guide to [Smart Bidding for low volume lead gen](/smart-bidding-low-volume-lead-gen/) covers what to do when calls are too few for bidding to learn.
- Give the ads more to show. Add at least 2 images to the responsive search ad, and link your Google Business Profile where it applies.
- Set business hours. Under advanced options you can show the call asset only on certain days and hours, so nobody calls a closed line.

Google says the call button format can appear when the campaign uses responsive search ads, has an eligible call asset, optimizes for a call conversion or uses Smart Bidding such as Target CPA or Maximize conversions. In our reading, that means the measurement settings above shape how prominent your number is, not just what you see in reports.

## What to expect after the switch

Google is clearing out its last ad formats with fixed text. New Smart campaigns are being steered into Performance Max too, as we reported in the [Smart campaigns upgrade](/smart-campaigns-performance-max-upgrade/) story. Call-only ads are the same story in Search: Google wants your text and your phone number as assets it can mix.

Advertisers who move in January get a few weeks to compare call volume and cost per call before the old ads go dark. Keep the old call-only ads running alongside the new responsive search ads until the new ones are approved and getting calls. Then note your weekly call count so you have a baseline. If calls drop once the old ads stop, check call asset approval and scheduling first, then whether Call from ads is still a primary conversion.
