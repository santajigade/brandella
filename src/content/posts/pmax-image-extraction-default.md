---
title: "PMax Image Extraction Turns On by Default From December 4"
slug: "pmax-image-extraction-default"
date: "2026-12-01T17:55:00+05:30"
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
  - "Google's help pages had not been updated for the new default when we checked on December 1."
image: "/images/covers/pmax-image-extraction-default.webp"
imageAlt: "PMax image extraction turning on by default for new Performance Max campaigns"
format: "md"
---

PMax image extraction becomes the default for new Performance Max campaigns on Friday, December 4, 2026. Google announced the change on its Ads developer blog in [Upcoming changes to image extraction in Performance Max campaigns starting December 4, 2026](https://developers.google.com/ads/blog/posts/2026/10/upcoming-changes-to-image-extraction-in), a post by the Google Ads API team published on October 21.

From that date, any new Performance Max campaign starts with image extraction switched on. Google's AI can then pull high resolution images from your landing pages and use them in your ads. This happens even if you turned off Dynamic images at account level, which until now decided the default for every new campaign.

The post is aimed at API developers, but the change also covers the Google Ads interface and Google Ads Editor. If your brand, legal team or clients need tight control over which images run, check how you build new campaigns before Friday.

![PMax image extraction before and after December 4, 2026: default for new campaigns, effect of the account level Dynamic images setting, existing campaigns and opt out](/images/infographics/ig-pmax-image-extraction-default-1.webp)

## What changes on December 4

The setting behind this is called `GENERATE_IMAGE_EXTRACTION` in the API and "Landing page images" in the Google Ads interface. Until now, a new Performance Max campaign without its own value for this setting followed the account level Dynamic images control. If Dynamic images was off for the account, new campaigns did not extract images.

From December 4, newly created Performance Max campaigns get the setting as `OPTED_IN` by default. That applies across the API, the interface and Editor, and it applies even when Dynamic Image Extensions are disabled at account level.

| | Before December 4 | From December 4, 2026 |
|---|---|---|
| Default for new PMax campaigns | Follows the account level Dynamic images setting | Image extraction opted in |
| Account Dynamic images turned off | New campaigns do not extract images | New campaigns still extract images unless opted out |
| Existing PMax campaigns | Current setting | No change |
| Where it applies | API, interface and Editor | API, interface and Editor |

Existing campaigns keep their current configuration. An existing campaign that never had its own image extraction value still follows the account setting.

## What PMax image extraction does

Google's help page [About Performance Max image enhancements and landing page images](https://support.google.com/google-ads/answer/16144436?hl=en) says landing page images take relevant visuals from your landing page so they can fit the content of your ads. The developer post adds that Google's AI scans landing pages for high resolution images to add to your creative assets and extend reach across Google surfaces.

Landing page images first arrived as an opt in feature. Google's April 2025 announcement, [More goals and image controls coming to Performance Max](https://support.google.com/google-ads/answer/16127398?hl=en), said advertisers would be able to see these assets, remove them or opt out of the feature entirely. The December change keeps those controls but flips the starting point for new campaigns.

Google's developer post also asks advertisers to confirm they hold all legal rights or permissions to the images on their landing pages and that Google may use them for advertising. Think about stock photos with limited licences, product shots supplied by a manufacturer and user photos in reviews.

## Who should pay attention

These groups should check how they create new campaigns:

- Advertisers who turned Dynamic images off at account level and assumed that covered every new campaign.
- Agencies and in-house teams that create Performance Max campaigns through the API, scripts or third party tools.
- Brands with strict creative approval, regulated categories or licensed imagery on their landing pages.
- Teams that lean on [Performance Max visual guidelines](/performance-max-visual-guidelines/) to steer AI made images and want the same control over extracted ones.

Search Engine Journal [reported](https://www.searchenginejournal.com/google-pmax-image-extraction-default/599475/) that Google's help pages and API documentation had not been updated for the new default as of November 30. When we checked on December 1, the help pages still said new campaigns get landing page images by default only if you are opted into Dynamic images. The [asset automation settings](https://developers.google.com/google-ads/api/docs/assets/asset-automation-settings) API page still describes the account level control as the default too. Go by the developer post until those pages change.

## What advertisers should do now

![Steps to prepare for PMax image extraction on December 4, 2026: check Dynamic images, review landing page images, update creation workflows and audit campaigns](/images/infographics/ig-pmax-image-extraction-default-2.webp)

The steps below come from Google's documentation; the order and the audit advice are Brandella's recommendations.

1. Check your account setting. The developer post gives the path: Campaigns, then Assets, then the three dot menu, Account-level automated assets, the three dot menu again and Advanced settings. See whether Dynamic images is on or off. If it is off, remember it no longer protects new PMax campaigns.
2. Review your landing pages. Look at the images on the final URLs your campaigns use. Remove or replace anything you do not have the rights to use in ads, or anything that would look wrong out of context.
3. To opt out while creating a campaign in the interface, Google's help page [Opt in or out of Performance Max landing page images](https://support.google.com/google-ads/answer/16189810?hl=en) says to open the Images tile in the campaign settings step and untick Landing page images.
4. To opt out on an existing campaign, open its settings, go to Asset optimization, open the Images tile and untick Landing page images.
5. In the API, scripts and tools, add an `asset_automation_settings` entry with `GENERATE_IMAGE_EXTRACTION` set to `OPTED_OUT` in campaign creation requests before December 4 if you do not want extraction. When updating an existing campaign, send the full list, because the field is repeated and replaces the whole array, so include entries such as `TEXT_ASSET_AUTOMATION` you want to keep.
6. Audit what is running. Google suggests a GAQL query that pulls `campaign.asset_automation_settings` for all Performance Max campaigns. Campaigns with no image extraction entry still follow the account setting.

After December 4, check the asset reports of any new PMax campaign in its first week. Our [step by step Performance Max optimization guide](/how-to-optimize-performance-max-campaign-step-by-step/) covers how to review asset performance. If you are reworking API tooling anyway, the [Demand Gen display opt-out change](/demand-gen-display-opt-out/) lands the same week.

## FAQ about PMax image extraction

### Does this change my existing Performance Max campaigns?

No. Google says existing campaigns keep their current configuration. Only Performance Max campaigns created on or after December 4, 2026 get image extraction switched on by default.

### I turned off Dynamic images. Am I still protected?

Not for new Performance Max campaigns. From December 4 the new default applies even when Dynamic images is disabled at account level, so you need to opt out in each new campaign or in your API requests.

### Can I remove extracted images after they start serving?

Yes. Google's help page says you can opt in or out of these features at any time in Performance Max campaign settings, and the April 2025 announcement said you can see and remove these assets.

### Does this affect Search or other campaign types?

The developer post covers Performance Max only. PPC Land [pointed out](https://ppc.land/google-turns-on-pmax-image-extraction-by-default-from-december-4/) that Google has not said anything about other campaign types, so treat Performance Max as the only one changing for now.
