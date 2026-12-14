---
title: "ChatGPT Ads Target CPA and Target CPC: What Changes November 9"
slug: "chatgpt-ads-target-cpa-target-cpc"
date: "2026-11-08T09:45:00+05:30"
updated: "2026-12-14T12:50:00+05:30"
author: "santajigade"
categories: ["paid-media", "ppc-strategy"]
primaryCategory: "ppc-strategy"
tags: ["ChatGPT Ads", "OpenAI", "Target CPA", "Target CPC", "bidding"]
description: "ChatGPT Ads Target CPA and Target CPC launch in Ads Manager on November 9, and Max Bid and Max CPC retire on January 1, 2027. What changes and what to do."
focusKeyword: "chatgpt ads target cpa"
takeaways:
  - "OpenAI is adding Target CPA and Target CPC bidding to ChatGPT Ads Manager on November 9, 2026, replacing Max Bid and Max CPC."
  - "Max Bid and Max CPC retire on January 1, 2027, and existing campaigns keep running until advertisers switch them."
  - "The new options are averages rather than caps, so individual auctions can cost more or less than the target entered."
  - "OpenAI warned that overly restrictive targets or weak conversion signals can limit delivery and leave budget unspent."
  - "Only standard events such as order_created or lead_created can drive conversion optimization, while custom events will not train the bidding."
image: "/images/covers/chatgpt-ads-target-cpa-target-cpc.webp"
imageAlt: "ChatGPT Ads Target CPA and Target CPC bidding change"
format: "md"
---

ChatGPT Ads Target CPA and Target CPC bidding arrive in OpenAI's Ads Manager on Monday, November 9, 2026. According to an email OpenAI sent to advertisers, first reported by [Search Engine Roundtable](https://www.seroundtable.com/openai-updates-chatgpt-ads-bidding-options-42470.html), the two cost targets replace the older Max Bid and Max CPC options, which retire on January 1, 2027.

Every advertiser running conversion or click campaigns in ChatGPT is affected. Nothing is switched off on November 9, but existing campaigns have to move to the new strategies before the old ones are retired. The deeper change is in what the number you type means: Max Bid and Max CPC were caps, and the new options are averages the system aims for, so a single auction can cost more or less than your figure.

## The timeline OpenAI gave advertisers

OpenAI's email said that "starting Monday, November 9, you can optionally choose a cost target in Ads Manager." From that day, new conversion campaigns get Target CPA and new click campaigns get Target CPC. Between November 9 and December 31, 2026, old and new options exist side by side, and existing Max Bid and Max CPC campaigns keep running until you switch them. On January 1, 2027, Max Bid and Max CPC are retired.

The automatic option also gets a new name. What was called Maximize results becomes Intelligent bidding, which adjusts bids and delivery for you in the same way as before.

## What OpenAI's help page adds

OpenAI's help article on [bidding strategies and how pricing works in ChatGPT Ads](https://help.openai.com/en/articles/20001634) fills in details the email left out. It describes Target CPA and Target CPC as "an average-cost goal that guides the system's auction bids", not a fixed price or a cap. It also says Intelligent bidding was formerly Maximize Results (Autobid) and works toward your outcome within your budget without a cost target.

On pricing, the page says auctions decide which eligible ads show and that "the final winning auction bid sets the price you pay", for every strategy, including legacy Max Bid and Max CPC campaigns. It separates the bidding goal from the billing event: a conversion optimized campaign can be charged by clicks or by impressions, depending on its billing setting.

Two more points are useful. A target does not change your real cost on its own: OpenAI's example is a campaign that spent $400 for 10 purchases, a $40 CPA, where a $20 target does not halve that cost. And where audience bid multipliers are available, they adjust the base target for a segment, so a $50 target with a 1.2 multiplier becomes a $60 target for that audience.

## Why is a ChatGPT Ads Target CPA not a cap?

| Campaign type | Old option | New option | What the new option does |
|---|---|---|---|
| Conversion campaigns | Max Bid | Target CPA | You set an average cost per conversion and the system adjusts bids toward it |
| Click campaigns | Max CPC | Target CPC | You set an average cost per click; single auctions can go above or below it |
| Automatic bidding | Maximize results | Intelligent bidding | Same automatic bid and delivery adjustment under a new name |

If you have run Google Ads, the model will feel familiar. Google's own [Target CPA documentation](https://support.google.com/google-ads/answer/6268632?hl=en) says plainly that "some conversions may cost more than your target and some may cost less", because the system aims for an average, not a ceiling. Target CPC in ChatGPT Ads works the same way. Advertisers who used Max CPC as a hard safety limit lose that limit, and that is the biggest practical change.

The risk also runs the other way. OpenAI warned advertisers that overly restrictive targets or weak conversion signals can limit delivery and leave budget unspent, and its help page adds that a target well below recent performance may restrict delivery. A target set too low does not save money; it can simply stop your ads from showing. We covered the same tension in Google Ads when Google changed its rules for advertisers [beating their Target CPA](/google-ads-bidding-change-target-cpa/), and much of that thinking carries over.

In our view, the move gives OpenAI's system more room to find conversions and gives advertisers less direct control over single auctions. It brings ChatGPT Ads closer to the model Google Ads advertisers already know.

## The conversion data underneath

### Which events can train the bidding

Target CPA is only as good as the conversion data behind it. OpenAI's developer guide to [ChatGPT Ads conversion tracking](https://developers.openai.com/ads/conversion-tracking) says only standard events, such as `order_created` for purchases or `lead_created` for leads, can drive conversion optimization. Custom events like `quote_requested` can be tracked, but they will not train the bidding. If your key action is a custom event today, fix that before anything else.

### Pixel, server or both

The same guide describes two channels. The Measurement Pixel runs in the browser, the Conversions API runs on your server, and you can use both if you send the same event name and event ID through each, so one action is not counted twice. OpenAI's email asked advertisers to confirm that the Pixel or Conversions API sends the selected event to the linked data source, and to use Event Quality Score warnings to find gaps. The help page goes further: setup alone is not enough, and you should check that real events are actually arriving.

## How we would make the switch

This is Brandella's advice, based on OpenAI's guidance rather than official OpenAI steps.

Start with an inventory: list every campaign by bid type so you know exactly what uses Max Bid or Max CPC and must move before January 1, 2027. Then set targets from what you actually paid, not from the cap you used to enter. OpenAI recommends basing them on recent actual CPA or CPC over a consistent period, with allowance for conversion reporting delay, so a few weeks of real numbers is a sensible base.

Before switching any conversion campaign, confirm its event is a standard one, that it fires through the Pixel or Conversions API, that event IDs match if you use both, and that Event Quality Score warnings are cleared. Move one campaign first, watch delivery and cost for a week or two, then migrate the rest. If spend drops sharply after a switch, the target is probably too tight, so loosen it in small steps.

Do not leave the migration to the last week of December, when the system would have little time to learn before the old options disappear. If you report ChatGPT Ads alongside other channels, add average CPA and CPC against target to your [paid media reporting dashboard](/paid-media-reporting-dashboard/) so drift shows up early. For the budget question, our comparison of [ChatGPT Ads vs Google Search Ads](/chatgpt-ads-vs-google-search-ads/) covers the strategic side, and our guide to [value based bidding](/value-based-bidding-google-ads-explained/) explains why clean conversion data underpins any target based strategy.
