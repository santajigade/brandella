---
title: "PMax Image Extraction Turns On by Default From December 4"
slug: "pmax-image-extraction-default"
date: "2026-12-01T17:55:00+05:30"
updated: "2026-12-13T22:54:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "Performance Max", "landing page images", "Google Ads API", "asset automation"]
description: "PMax image extraction is on by default for new Performance Max campaigns from December 4, 2026, even if Dynamic images is off. How to check and opt out."
focusKeyword: "pmax image extraction"
takeaways:
  - "From December 4, 2026, new Performance Max campaigns are created with landing page image extraction switched on."
  - "The new default applies in the Google Ads API, the Google Ads interface and Google Ads Editor."
  - "It applies even when Dynamic images is turned off at account level. Existing campaigns keep their current settings."
  - "To stay out, untick Landing page images in campaign settings or send OPTED_OUT through the API."
  - "Google's help page and API docs still described the old default when we checked on December 10 and 12."
image: "/images/covers/pmax-image-extraction-default.webp"
imageAlt: "PMax image extraction turning on by default for new Performance Max campaigns"
format: "md"
---

PMax image extraction became the default for new Performance Max campaigns on Friday, December 4, 2026. Google announced it on October 21 in an Ads developer blog post by the Google Ads API team, [Upcoming changes to image extraction in Performance Max campaigns starting December 4, 2026](https://developers.google.com/ads/blog/posts/2026/10/upcoming-changes-to-image-extraction-in).

Any new Performance Max campaign now starts with image extraction switched on, so Google's AI can pull high resolution images from your landing pages and use them in your ads. That happens even if you turned off Dynamic images at account level, the control that used to decide the default for every new campaign. The post was written for API developers, but the change also covers the Google Ads interface and Google Ads Editor.

![PMax image extraction before and after December 4, 2026: default for new campaigns, effect of the account level Dynamic images setting, existing campaigns and opt out](/images/infographics/ig-pmax-image-extraction-default-1.webp)

## How landing page images started as an opt in

Landing page images arrived as an opt in feature. Google's April 2025 announcement, [More goals and image controls coming to Performance Max](https://support.google.com/google-ads/answer/16127398?hl=en), said advertisers would be able to see these assets, remove them or opt out of the feature entirely.

What the feature does is simple. Google's help page [About Performance Max image enhancements and landing page images](https://support.google.com/google-ads/answer/16144436?hl=en) says it takes relevant visuals from your landing page so they can fit the content of your ads. The developer post adds that Google's AI scans landing pages for high resolution images to add to your creative assets and extend reach across Google surfaces.

Until December, advertisers who wanted none of this could switch off Dynamic images for the account. The setting behind it is called `GENERATE_IMAGE_EXTRACTION` in the API and "Landing page images" in the interface. A new Performance Max campaign without its own value for it followed the account level Dynamic images control, so if that was off, new campaigns did not extract images.

## The December 4 flip

The October post changed that starting point. From December 4, newly created Performance Max campaigns get the setting as `OPTED_IN` by default across the API, the interface and Editor, even when Dynamic Image Extensions are disabled at account level.

| | Before December 4 | From December 4, 2026 |
|---|---|---|
| Default for new PMax campaigns | Follows the account level Dynamic images setting | Image extraction opted in |
| Account Dynamic images turned off | New campaigns do not extract images | New campaigns still extract images unless opted out |
| Existing PMax campaigns | Current setting | No change |

Existing campaigns keep their current configuration. An existing campaign that never had its own image extraction value still follows the account setting. The controls from April 2025 remain; only the default moved. The developer post covers Performance Max only, and PPC Land [pointed out](https://ppc.land/google-turns-on-pmax-image-extraction-by-default-from-december-4/) that Google has said nothing about other campaign types.

The post also asks advertisers to confirm they hold all legal rights or permissions to the images on their landing pages and that Google may use them for advertising. Think of stock photos with limited licences, product shots supplied by a manufacturer and user photos in reviews. Those now sit one default away from your ads.

## Google's own pages still describe the old default

Search Engine Journal [reported](https://www.searchenginejournal.com/google-pmax-image-extraction-default/599475/) that Google's help pages and API documentation had not been updated for the new default as of November 30. That gap outlasted the change itself.

When we checked again on December 10, the help page still said all new Performance Max campaigns get landing page images by default if you are opted into Dynamic images, with no mention of December 4. The [asset automation settings](https://developers.google.com/google-ads/api/docs/assets/asset-automation-settings) API page, last updated on December 2 according to the page, still listed the default for `GENERATE_IMAGE_EXTRACTION` as "The account-level Dynamic Image Extension control value" when we read it on December 12. Go by the developer post until those pages catch up.

The teams most likely to be caught out are the ones who turned Dynamic images off and assumed that covered every new campaign, agencies and in-house teams that build Performance Max campaigns through the API, scripts or third party tools, and brands with strict creative approval, regulated categories or licensed imagery. Teams that follow [Performance Max visual guidelines](/performance-max-visual-guidelines/) to steer AI made images will want the same control over extracted ones.

## What to do about PMax image extraction now

![Steps to prepare for PMax image extraction on December 4, 2026: check Dynamic images, review landing page images, update creation workflows and audit campaigns](/images/infographics/ig-pmax-image-extraction-default-2.webp)

Start with the images, not the settings. Look at the final URLs your campaigns use and remove or replace anything you do not have the rights to use in ads, or anything that would look wrong out of context. If the pages are clean, extraction may be fine to leave on.

If you want to stay out, you now have to say so per campaign. Google's help page [Opt in or out of Performance Max landing page images](https://support.google.com/google-ads/answer/16189810?hl=en) says to open the Images tile in the campaign settings step and untick Landing page images when you create a campaign. For a campaign that already exists, open its settings, go to Asset optimization, open the Images tile and untick the same box. You can still see your account setting under Campaigns, then Assets, the three dot menu, Account-level automated assets, the three dot menu again and Advanced settings, as the developer post describes. Just remember it no longer protects new campaigns.

Tools need the biggest fix:

- In API requests, scripts and third party tools that create campaigns, add an `asset_automation_settings` entry with `GENERATE_IMAGE_EXTRACTION` set to `OPTED_OUT`.
- When updating an existing campaign, send the full list. The field is repeated and replaces the whole array, so include entries such as `TEXT_ASSET_AUTOMATION` you want to keep.
- Audit what is running with the GAQL query Google suggests, which pulls `campaign.asset_automation_settings` for all Performance Max campaigns. Campaigns with no image extraction entry still follow the account setting.

For any PMax campaign created since December 4, check its asset report in the first week and remove extracted images you would not have chosen. Google's help page says you can opt in or out at any time in campaign settings. Our [step by step Performance Max optimization guide](/how-to-optimize-performance-max-campaign-step-by-step/) covers how to review asset performance, and if you are reworking API tooling anyway, the [Demand Gen display opt-out change](/demand-gen-display-opt-out/) landed the same week.
