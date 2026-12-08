---
title: "Demand Gen Display Opt-Out Moves to Ad Groups This Week"
slug: "demand-gen-display-opt-out"
date: "2026-12-01T06:40:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "Demand Gen", "Google Display Network", "Google Ads API", "channel controls"]
description: "From the week of December 1, 2026 the Demand Gen display opt-out works only at ad group level. What changes in the API and what advertisers should check."
focusKeyword: "demand gen display opt-out"
takeaways:
  - "From the week of December 1, 2026, the Google Ads API no longer accepts a campaign level Display opt-out for Demand Gen."
  - "Setting network_settings.target_content_network to false on create or update returns OPERATION_NOT_PERMITTED_FOR_CONTEXT."
  - "Existing opted out campaigns are switched to true, and Display only ad groups in them are paused."
  - "Google says serving does not change, but scripts, tools and Display only ad groups need a check."
image: "/images/covers/demand-gen-display-opt-out.webp"
imageAlt: "Demand Gen display opt-out moving to ad group level"
format: "md"
---

The Demand Gen display opt-out now lives only at ad group level. Google's Ads developer blog post [Display targeting changes in Demand Gen campaigns starting the week of December 1, 2026](https://developers.google.com/ads/blog/posts/2026/11/display-targeting-changes-in-demand-gen), published on November 9, says the campaign level switch that kept Demand Gen off the Google Display Network goes away this week.

The post is written for Google Ads API users. If your Demand Gen campaigns are built or edited through the API, a script, a bid management platform or an in-house tool, a request that still sets the old campaign field to false will start failing. Some ad groups will also be paused as part of the switch.

Most advertisers working in the Google Ads interface already use the ad group controls. Google's help page on the [Google Display Network integration with Demand Gen](https://support.google.com/google-ads/answer/15890515?hl=en) says channel controls arrived at ad group level in March 2025, when "the opt-in setting will move from the campaign level to the ad group level to offer more flexibility."

![Demand Gen display opt-out before and after the week of December 1, 2026: campaign level field, default value, error and ad group controls](/images/infographics/ig-demand-gen-display-opt-out-1.webp)

## What changes in the Google Ads API

The campaign field is `network_settings.target_content_network`. From the week of December 1, 2026, it defaults to true for newly created Demand Gen campaigns instead of false. If you try to set it to false when you create or update a campaign, the API returns an `OPERATION_NOT_PERMITTED_FOR_CONTEXT` error.

Display is now controlled only through the ad group setting `demand_gen_ad_group_settings.channel_controls.selected_channels.display` and the ad group channel strategies. Until now the campaign level opt-out overrode whatever the ad group said. Google says removing it makes channels look the same in the API, the Google Ads interface and Google Ads Editor.

| | Before | From the week of December 1, 2026 |
|---|---|---|
| Campaign field for new campaigns | `target_content_network` defaults to false | Defaults to true |
| Setting it to false | Allowed, overrides ad groups | Returns `OPERATION_NOT_PERMITTED_FOR_CONTEXT` |
| Where Display is controlled | Campaign or ad group | Ad group only |
| Default serving | Owned and operated inventory | Unchanged, unless an ad group opts in to Display |

Google says default serving stays as it is. Demand Gen campaigns still serve on Google's owned and operated inventory unless an ad group explicitly opts in to Display. Google's [About Demand Gen campaigns](https://support.google.com/google-ads/answer/13695777?hl=en) page lists those surfaces as YouTube (including Shorts), Discover, Gmail and Maps, with the Google Display Network as the extra channel.

## How existing opted out campaigns are converted

Campaigns that currently have `target_content_network` set to false are switched to true, and their ad groups are adjusted so nothing starts serving on Display:

- Where Display was already off at both campaign and ad group level, only the campaign flag changes.
- Ad groups on the `ALL_CHANNELS` strategy move to `ALL_OWNED_AND_OPERATED_CHANNELS`.
- Ad groups that target Display alongside other channels get `selected_channels.display` set to false.
- Ad groups that target only Display are set to `PAUSED`, with their channel controls left as they are. Demand Gen ad groups must target at least one channel, which is why Google pauses them rather than switching Display off.

Google says none of the backfilled campaigns will change how they serve, because they were already opted out of Display. The one visible change is the paused Display only ad groups, which could confuse a team that finds them later.

## Why the Demand Gen display opt-out matters now

This is part of a larger move. Google's help page [Google Display Ads campaigns have a new home in Demand Gen](https://support.google.com/google-ads/answer/17051545?hl=en) says a migration tool began a phased rollout in June 2026. Later, with no date given, new Display campaigns can only be created in Demand Gen, and the remaining eligible Display campaigns will be migrated automatically.

Campaigns moved with that tool "will have Google Display Network opted in by default", and you cannot unselect it during migration. Migrated campaigns cannot be reverted to Google Display Ads campaigns. With Display and Demand Gen merging, the ad group channel setting becomes the main control over where image and video ads appear. Our [Demand Gen campaigns explained](/demand-gen-campaigns-explained/) guide covers the basics if you are new to the campaign type.

The timeline below is the one Google published for moving Display campaigns into Demand Gen.

<figure class="src-visual"><img src="/images/source/demand-gen-display-opt-out-1.webp" alt="Google timeline for migrating Google Display Ads campaigns into Demand Gen"><figcaption>Image: <a href="https://blog.google/products/ads-commerce/google-display-ads-demand-gen/?hl=en" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

## What advertisers should do now

![Five checks for the Demand Gen display opt-out change: review API payloads, audit campaigns, find paused ad groups, set channels per ad group, check third party tools](/images/infographics/ig-demand-gen-display-opt-out-2.webp)

Google recommends two steps: review campaign creation payloads and automations, and audit existing Demand Gen campaigns. The rest of this list is our own advice.

1. Search your code and scripts for `target_content_network`. Any Demand Gen create or update call that sends false needs to change before it errors.
2. Run an audit query on the `ad_group` resource, filtered to `DEMAND_GEN`, that returns the campaign's `target_content_network` value and each ad group's status, channel strategy and selected channels. Google's post describes this query.
3. List ad groups that are paused this week and were Display only. Decide whether to delete them, move their assets or keep them paused.
4. Set Display per ad group. To keep an ad group off Display, set `selected_channels.display` to false or use `ALL_OWNED_AND_OPERATED_CHANNELS`.
5. Ask your tool vendors whether their Demand Gen templates still send the campaign field. Questions for Google go to the Google Advertising and Measurement Community Discord server, which the post names.

[PPC Land covered the change](https://ppc.land/google-moves-demand-gen-display-opt-out-to-ad-groups-from-december-1/) on November 9 and noted that Google gives only "the week of December 1" as timing, with no exact day. Plan on it being live any day now. If Display placements are part of your plan, our guide to [Google Display Network targeting](/google-display-network-targeting/) and the round up of the [Demand Gen Drop November 2026](/demand-gen-drop-november-2026/) features are useful next reads.

## FAQ about the Demand Gen display opt-out

### Will my Demand Gen ads start showing on Display?

Google says no. Default serving stays on owned and operated inventory, and backfilled campaigns keep the same serving because they were already opted out.

### Does this change the Google Ads interface?

Google's post is about the API. The help page says ad group channel controls have been in the interface since March 2025, so most interface users already work this way.

### What happens to Display only ad groups?

In campaigns that were opted out of Display at campaign level, ad groups that target only Display are paused, because a Demand Gen ad group must target at least one channel.

### Is there an exact date?

No. Google says the week of December 1, 2026.
