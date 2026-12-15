---
title: "DV360 API v5 Can Now Manage Responsive YouTube Ads"
slug: "dv360-api-v5-responsive-youtube-ads"
date: "2026-11-15T18:25:00+05:30"
author: "santajigade"
categories: ["paid-media", "display-advertising"]
primaryCategory: "display-advertising"
tags: ["Display & Video 360", "YouTube ads", "API", "ad automation"]
description: "The DV360 API v5 beta can now create, update and delete responsive YouTube ads. Supported line items, limits and how ad ops teams should test it safely."
focusKeyword: "dv360 api v5"
takeaways:
  - "Since November 12, 2026, the DV360 API v5 can create, update and delete responsive YouTube ads, called video performance ads."
  - "Supported line item types are efficient reach, non-skippable reach, target frequency and video views."
  - "YouTube line items, ad groups and targeting still need the DV360 interface or Structured Data Files."
  - "API v5 is still a public beta, and Google warns it might still make breaking changes."
  - "Assets come from the adAssets service: bulkCreate for uploaded YouTube videos and upload for images."
image: "/images/covers/dv360-api-v5-responsive-youtube-ads.webp"
imageAlt: "DV360 API v5 managing responsive YouTube ads"
updated: "2026-12-10T13:05:00+05:30"
format: "md"
---

The DV360 API v5 can now create, update and delete responsive YouTube ads. Google's Display & Video 360 API team announced it in a [Google Ads developer blog post](https://developers.google.com/ads/blog/posts/2026/11/manage-responsive-youtube-ads-with-display) on November 12, 2026, and the [API release notes](https://developers.google.com/display-video/api/release-notes) list the same day as support for "video performance ads".

Agencies, trading desks and in house ad ops teams that build YouTube campaigns at scale have waited for this. Until now, responsive YouTube ads had to be built by hand or through other workflows. With the API, ad creation can be scripted, checked and repeated across many advertisers.

There is a catch: version 5 is still a public beta, and it does not cover every YouTube line item type. The order in which things happened explains most of what you can and cannot do today.

![DV360 API v5 responsive YouTube ads: what is supported and what is not](/images/infographics/ig-dv360-api-v5-responsive-youtube-ads-1.webp)

## October 22, 2026: DV360 API v5 opens as a public beta

The release notes show v5 entering public beta on October 22, 2026. That release brought other changes too, including refactored audience targeting for YouTube and Demand Gen ad groups, and the removal of Customer Match audience management methods in favour of the Data Manager API.

Responsive YouTube ads were not part of that first beta. Teams moving to v5 at that point got the new targeting model but still had to create these ads another way.

## November 12: responsive YouTube ads become editable

Three weeks later, Google's post confirmed you can create, delete and update responsive YouTube ads through the `advertisers.adGroupAds` service. They are `AdGroupAd` resources that use the `videoPerformanceAd` field, which the release notes now mark as editable.

Google calls video performance ads "responsive YouTube ads that can be served across multiple ad formats". The post lists in stream formats (bumper, skippable and non skippable), Shorts and in feed. Which of those actually serve depends on the line item subtype and the ad format controls set on the line item.

### Which line items are in scope

| Covered by the API | Not covered |
| --- | --- |
| Efficient reach line items | Single format YouTube ads |
| Non-skippable reach line items | Responsive ads under YouTube Programmatic Non-Guaranteed line items |
| Target frequency line items | Responsive ads under Guaranteed instant deal line items |
| Video views line items | Creating line items, ad groups and targeting through this method |

The last row matters most. Google says YouTube line items, ad groups and their targeting must still be created and updated in the DV360 interface or through Structured Data Files (SDF). The API takes over the ad layer, not the full campaign build.

## The build order Google recommends from here

Because of that split, a campaign now goes together in three steps, as the blog post lays out:

1. Upload Line Item and Ad Group SDFs to create the YouTube line items and ad groups.
2. Create or retrieve assets with the `advertisers.adAssets` service. `bulkCreate` makes assets from previously uploaded YouTube videos, and `upload` adds new image assets.
3. Call `advertisers.adGroupAds.create` to create the responsive YouTube ad.

The asset step works the same way as for Demand Gen ads, so teams already automating [Demand Gen campaigns](/demand-gen-campaigns-explained/) through DV360 will recognise it. In practice that means keeping line items and ad groups in your existing SDF process and moving only ad creation to the API.

## Still to come: general availability

Google's post gives no date for general availability. It says API v5 "remains in public beta, we might still make breaking changes to it", and that changes will be announced on its blog and in the release notes. Until v5 is generally available, those two pages are worth a weekly look. Update: Google moved v5 to [general availability on December 11, 2026](/dv360-api-v5-general-availability/).

The safe reading is to build on v5 only where you can fix a script quickly. Production jobs that cannot break should stay on v4 for now, and Google's [v4 to v5 migration guide](https://developers.google.com/display-video/api/v5-migration-guide) is the place to plan the move. Google has not said that responsive ads under Programmatic Non-Guaranteed or instant deal line items will be added later, so do not plan around it.

If you work with creators, our report on [DV360 brand partner access shared codes](/dv360-brand-partner-access-shared-codes/) covers the coming change to linking creator videos. For AI tools that call APIs on your behalf, read [MCP explained for beginners](/mcp-model-context-protocol-explained-beginners/), and for scripting ideas see [Python keyword research automation](/python-keyword-research-automation/).

## Before you script your first responsive ad

![What ad ops teams should do now with the DV360 API v5](/images/infographics/ig-dv360-api-v5-responsive-youtube-ads-2.webp)

Brandella's own checks, not official Google guidance:

- Work out how much of your YouTube spend sits in the four supported line item types. If most of it runs through Programmatic Non-Guaranteed or instant deals, the API will not help yet.
- Test in a sandbox advertiser first: create one responsive ad from existing assets, update it, delete it, and confirm each step in the DV360 interface.
- Pin the API version, log every request and set alerts, so a breaking beta change shows up on day one. The same habit applies on the Google Ads side, where [Google Ads API v26.3](/google-ads-api-v26-3/) is the latest release.
- Add a human review step for headlines, logos and creator content, because a script can publish many ads before anyone looks at them.
