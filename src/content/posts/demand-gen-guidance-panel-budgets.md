---
title: "Demand Gen Guidance Panel: Google's 10x Budget Rule"
slug: "demand-gen-guidance-panel-budgets"
date: "2026-12-11T06:43:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Demand Gen", "Google Ads", "campaign guidance panel", "Demand Gen Drop", "Smart Bidding"]
description: "The Demand Gen guidance panel grades campaigns as you build them and asks for daily budgets of 10x your target CPA or ROAS baseline. Here is what it checks."
focusKeyword: "demand gen guidance panel"
takeaways:
  - "Google's Demand Gen guidance panel is a side panel that grades a campaign across up to 6 checks: bidding, budget, targeting, ads, feeds and goals."
  - "It suggests a daily budget of at least 10x the target baseline for Target CPA or Target ROAS, and 5x for Maximize strategies."
  - "Budget suggestions start at a $15 per day floor, and a campaign under $5 per day can't run."
  - "Once the panel says the campaign is on track, Google advises no changes until it has 50 conversions or 14 days of data."
  - "Google's December 2026 Demand Gen Drop adds channel controls, view-through optimization and Shoppable CTV pointers for 2027 planning."
image: "/images/covers/demand-gen-guidance-panel-budgets.webp"
imageAlt: "Demand Gen guidance panel budget rules in Google Ads"
format: "md"
---

Google Ads now grades Demand Gen campaigns while you build them. The Demand Gen guidance panel is a side panel in the campaign editor, described on a new [Google Ads help page](https://support.google.com/google-ads/answer/18989625?hl=en-AU), that checks your settings and tells you whether the campaign is ready, limited or set up well. It also puts a number on something advertisers have argued about for years: how much daily budget a Demand Gen campaign needs.

The answer is a multiple of your target. The panel recommends at least 10 times your target baseline per day for Target CPA or Target ROAS bidding.

[PPC Land reported](https://ppc.land/googles-demand-gen-panel-asks-for-daily-budgets-10-times-the-target-cost/) on December 10 that the help page carries no date, and that Adriaan Dekker first spotted it on December 5. The same day, Google published its [December 2026 Demand Gen Drop](https://blog.google/products/ads-commerce/demand-gen-drop-december-2026/), a planning list for 2027. Together they amount to Google's current playbook for the campaign type.

## What the Demand Gen guidance panel checks

The panel works both when you create a campaign and when you edit one. For a new campaign it shows one of three headlines: "Your campaign is not ready to run," "Your campaign can run, but performance may be limited," or "Your campaign is set to maximize success." Live campaigns get more stages, from "Your campaign can't run" through "Your campaign is on track to exit the learning phase" to "Your campaign is set for success and running."

Icons sort the issues. Red is a critical error that stops the campaign, yellow is a warning that may limit delivery or slow learning, blue or grey is an optimisation idea, and a green check means the setting is optimal.

Google says the panel evaluates "up to 6 core categories":

1. Bidding: it suggests Target CPA and Target ROAS values for your account, flags a "Low target CPA" or "High target ROAS" that is too restrictive, and marks unsupported shared budgets as "Misconfigured."
2. Budget: it checks whether your daily budget is enough for the bid strategy (more on this below).
3. Targeting: it wants the AI targeting setting "Do not limit your reach" on for conversion bidding and off for click bidding, Customer Match lists with 100 or more active users, and it warns about narrow location or language reach.
4. Ads: it flags "No eligible ads," scores Ad Strength from poor to excellent, checks image and video ratios, and asks for a video ad if YouTube in-stream only has images.
5. Feeds (only when a feed is attached): it checks the Merchant Center or Hotel Center link and recommends "50+ approved products."
6. Goals: it checks for verified conversions, a working Google tag and a linked YouTube channel, and recommends enhanced conversions, offline conversion imports and Web to App Connect.

If you use a Merchant Center feed, that last group now matters for more than reporting. The same feed powers the [new UCP checkout on YouTube Ads](/ucp-checkout-youtube-ads/), which works inside Demand Gen.

## The budget numbers, and why they look high

Here is the rule in Google's terms. For Target CPA or Target ROAS, the daily budget should be at least 10x the target baseline. For Maximize strategies, at least 5x. The panel won't suggest anything below $15 a day while you build a campaign, and a campaign below $5 a day can't run at all.

<figure class="src-visual"><img src="/images/charts/chart-demand-gen-guidance-panel-budgets-1.webp" alt="Bar chart of minimum daily budget multiples in the Demand Gen guidance panel: 10x for Target CPA or ROAS, 5x for Maximize"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18989625?hl=en-AU" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

To make that concrete, here is our own worked example, not Google's. A lead gen account with a $30 target CPA would need at least $300 a day for the panel to call the budget optimal. On $100 a day it would sit below the suggestion, which by Google's statuses means it can still run but is flagged as limited.

The panel also keeps checking after launch. Once there is at least one conversion, it watches Target CPA budgets proactively. For Maximize Conversions it reacts if you cut the budget below 80% of the original amount.

Google is not fully consistent here. PPC Land points out that a separate Google Ads help page recommends at least 20 times the average target CPA, so the 10x figure is the lower of two numbers Google has published. Small accounts that can't reach either should read our post on [Smart Bidding for low volume lead gen](/smart-bidding-low-volume-lead-gen/), where Google's advice is different again.

![Demand Gen guidance panel thresholds: 10x target for CPA or ROAS bidding, 5x for Maximize, $15 a day suggestion floor, $5 a day minimum, 50 conversions or 14 days of learning](/images/infographics/ig-demand-gen-guidance-panel-budgets-1.webp)

The learning rules are the other half. When the panel shows "on track to exit the learning phase," Google says to make no changes and let the campaign "accumulate at least 50 conversions or run for 14 days." It also suggests batching edits into one session, because fixes made outside the editor refresh in "10 minutes to 6 hours."

## What December's Demand Gen Drop adds

Google's drop is a list of links rather than new launches, but several of them help you act on what the panel flags.

- Channel controls: the [channel performance report](https://support.google.com/google-ads/answer/16260130?hl=en-AU) shows how each surface (YouTube, Discover, Gmail and others) contributes to your goals, for both Demand Gen and Performance Max. [Channel prioritisation](https://support.google.com/google-ads/answer/18385152?hl=en-AU) lets you mark channels high or low priority. For Demand Gen, prioritisation is available but budget allocation by percentage is not supported.
- View-through optimization: Google's [help page](https://support.google.com/google-ads/answer/16399666?hl=en) says view-through conversions now feed Demand Gen bidding, are on by default in new campaigns and are in open beta for all advertisers. The recommended primary window is 1 day.
- Creative: image and video enhancements powered by Gemini Omni resize assets into other formats and aspect ratios, which also helps the panel's ratio checks.
- Commerce: Shoppable CTV and Demand Gen in Commerce Media Suite bring shoppable ads to YouTube.
- Measurement: Data Strength, Google tag gateway, Data Manager and Campaign Type Attribution round out the list.

Our coverage of the [November Demand Gen Drop](/demand-gen-drop-november-2026/) and the [display opt-out at ad group level](/demand-gen-display-opt-out/) explains the earlier pieces this builds on.

## FAQ about the Demand Gen guidance panel

### Does the panel stop me from launching with a small budget?

Only below $5 a day. Between $5 and the suggested minimum, the campaign can run, and the panel shows it as limited rather than blocked.

### Should I pause edits during the learning phase even if results look bad?

Google's advice is to wait for 50 conversions or 14 days once the panel says the campaign is on track. Red errors are different: fix those first, because they stop delivery.
