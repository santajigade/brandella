---
title: "DV360 API v5 General Availability: What Changes From v4"
slug: "dv360-api-v5-general-availability"
date: "2026-12-15T06:48:00+05:30"
author: "santajigade"
categories: ["paid-media", "display-advertising"]
primaryCategory: "display-advertising"
tags: ["Display & Video 360", "DV360 API", "API migration", "YouTube ads", "Customer Match"]
description: "DV360 API v5 general availability arrived on December 11, 2026. The breaking changes from v4, what is new, and how ad ops teams should plan the move."
focusKeyword: "dv360 api v5 general availability"
updated: "2026-12-26T13:30:00+05:30"
takeaways:
  - "Google moved Display & Video 360 API v5 out of beta on December 11, 2026 and now recommends it over v4."
  - "v5 removes Customer Match audience management; Google points teams to the Data Manager API instead."
  - "Deal and auction package IDs change in v5, so stored inventory IDs need remapping."
  - "No v4 sunset date has been published yet; past versions were sunset about six months after deprecation."
  - "v5 can build responsive YouTube ads for four line item types, but line items and ad groups still come from the DV360 interface or SDF."
image: "/images/covers/dv360-api-v5-general-availability.webp"
imageAlt: "DV360 API v5 general availability"
format: "md"
---

DV360 API v5 general availability is here. On December 11, 2026, Google's Display & Video 360 API team said it was promoting v5 "from beta to general availability", and that "v5 is now our recommended version." The [announcement on the Google Ads developer blog](https://developers.google.com/ads/blog/posts/2026/12/promoting-display-video-360-api-v5) came from Dilip Kumar Gopalaswamy and Trevor Mulchay.

Developers, trading desks and agencies that run DV360 through scripts or their own tools now have a stable target. Some of the changes break v4 code, so a straight version swap will not work.

## The road to DV360 API v5 general availability

The v5 beta opened on October 22, 2026. The [beta announcement](https://developers.google.com/ads/blog/posts/2026/10/announcing-beta-launch-of-display-video) listed YouTube exclusion targeting, Digital Out of Home insertion orders, new inventory source handling, reworked audience targeting for Demand Gen and YouTube ad groups, and the removal of Customer Match management.

On November 12, a [Google Ads developer blog post](https://developers.google.com/ads/blog/posts/2026/11/manage-responsive-youtube-ads-with-display) added create, update and delete support for responsive YouTube ads (details [below](#responsive-youtube-ads-in-v5)). The [release notes](https://developers.google.com/display-video/api/release-notes) for December 11 now read: "Display & Video 360 API v5 is now in general availability."

Google's blog post says v4 "will be deprecated and sunset in the coming months." But the [deprecation schedule](https://developers.google.com/display-video/api/deprecations) gives no deprecation or sunset date for v4 yet. It does show how earlier versions were retired, which is the best guide to how much time you will have.

<figure class="src-visual"><img src="/images/charts/chart-dv360-api-v5-general-availability-1.webp" alt="Months each earlier DV360 API version lasted from release to sunset, and from deprecation to sunset"><figcaption>Chart: Brandella Journal, calculated from dates in the <a href="https://developers.google.com/display-video/api/deprecations" rel="nofollow noopener" target="_blank">Display & Video 360 API deprecation schedule</a></figcaption></figure>

v1 was released on March 9, 2020, deprecated on March 13, 2023 and sunset on September 14, 2023. v2 ran from December 6, 2022 to September 3, 2024, with deprecation on February 15, 2024. v3 ran from October 31, 2023 to October 7, 2025, after deprecation on April 2, 2025. Each time, the gap between deprecation and sunset was about six months. v4 was released on March 27, 2025.

## The breaking changes to plan for

The [v4 to v5 migration guide](https://developers.google.com/display-video/api/v5-migration-guide) lists everything. These are the ones most likely to stop a working integration.

### Customer Match management is gone

v5 "removes the ability to create and manage the membership of Customer Match audiences." The create, patch and editCustomerMatchMembers methods on firstPartyAndPartnerAudiences have been removed, though you can still read those audiences. Google tells teams to use the Data Manager API for uploads. If your CRM sync writes lists into DV360 through v4, this change needs the most work.

### Deals and auction packages get new IDs

The top level inventorySources service is gone. Deals now come from advertisers.inventorySources and partners.inventorySources, and auction packages come from targetingTypes.targetingOptions. Each has its own targeting type: TARGETING_TYPE_INVENTORY_SOURCE_DEAL and TARGETING_TYPE_AUCTION_PACKAGE. The guide warns that the update "changes the IDs used for existing deals and auction packages", so any table of saved IDs needs to be remapped. v5 also drops the ability to create and edit inventory source accessors.

### Audience targeting for Demand Gen and YouTube ad groups is split

In v4, these ad groups used a single audience group targeting type. In v5 each audience type has its own option, such as combined audiences, custom lists and Google audiences. Line items keep the single audience group option.

### Renamed fields and a vendor change

relatedVideoIds is now relatedVideos. trackingUrl is now split into trackingUrl and userSpecifiedTrackingUrl in audio, in-stream and video performance ads. The audience expansion level and seed list fields are removed. Adloox verification fields and cost types are renamed to Peer39. Some deprecated enum values are gone as well.

## What v5 adds

v5 also lets ad ops teams do things v4 could not:

- Create, update and delete responsive YouTube ads (video performance ads), covered in the next section.
- Full management of advertiser level YouTube video and channel exclusions, which were read only in v4.
- Create Digital Out of Home insertion orders with the OUT_OF_HOME type.
- Create and list lookalike audiences, then target them in Demand Gen and YouTube ad groups or add them to display, video and audio line items.
- A containsSyntheticMedia field on ad group ads, and creative assignments on ad groups.

One more date affects v4 and v5 alike. Category targeting options now carry an exclusionStatus field, and from February 23, 2027 only categories marked CATEGORY_EXCLUSION_STATUS_ALLOWED can be excluded. The schedule also lists business name and logo values as required for YouTube responsive ads from January 2027. If you have similar brand rules for Google Ads, our note on [YouTube and Discover ad requirements](/youtube-discover-ad-requirements-trimmed/) is a useful comparison.

## Responsive YouTube ads in v5

Google describes video performance ads as "responsive YouTube ads that can be served across multiple ad formats": in-stream (bumper, skippable and non skippable), Shorts and in-feed. Support covers eligible non-reservation line items, and which formats serve depends on the line item subtype and its ad format controls. They are `AdGroupAd` resources that use the `videoPerformanceAd` field, managed through the `advertisers.adGroupAds` service.

| Covered by the API | Not covered |
| --- | --- |
| Efficient reach line items | Single format YouTube ads |
| Non-skippable reach line items | Responsive ads under YouTube Programmatic Non-Guaranteed line items |
| Target frequency line items | Responsive ads under Guaranteed instant deal line items |
| Video views line items | Creating line items, ad groups and targeting |

The API handles the ad layer only. YouTube line items, ad groups and their targeting are still created and updated in the DV360 interface or through Structured Data Files (SDF). The November post sets out three steps:

1. Upload Line Item and Ad Group SDFs to create the YouTube line items and ad groups.
2. Create or fetch assets with `advertisers.adAssets`: `bulkCreate` for previously uploaded YouTube videos, `upload` for new images.
3. Call `advertisers.adGroupAds.create` to make the ad.

If most of your YouTube spend runs through Programmatic Non-Guaranteed or instant deals, this part of v5 will not help you yet.

## Is there a deadline for leaving v4?

Not yet. Google asks developers to migrate "at your earliest convenience" and has not given a date. Based on v1 to v3, our reading is that you will get a deprecation notice first and then about six months before sunset. That is a pattern, not a promise.

Waiting has a cost. New features such as lookalike audiences and responsive YouTube ad management are only in v5. The API also matters because Google plans to require its permission for [AI agents in DV360](/ai-agents-dv360-google-permission/) that work in the web interface.

## Who should move first

Our recommendation depends on what your integration does. Google Ads teams have a similar cycle with each release, as our post on [Google Ads API v26.3](/google-ads-api-v26-3/) shows, and the same approach works here: test in a sandbox account, change one service at a time, and compare outputs with v4 before switching.

| If your integration... | Priority | First step |
|---|---|---|
| Uploads Customer Match lists to DV360 | Start now | Plan the move to the Data Manager API |
| Stores deal or auction package IDs | Start now | Remap IDs using the new inventory sources and targeting types |
| Targets audiences in Demand Gen or YouTube ad groups | High | Rewrite targeting for the per audience types |
| Uses Adloox verification | High | Rename fields and cost types to Peer39 |
| Only reads reports and line item settings | Normal | Update client libraries and fix renamed fields |
| Wants responsive YouTube ads or lookalikes | Opportunity | Build new features directly on v5 |

If you use programmatic buying alongside Google Display Network campaigns, our guide to [Google Display Network targeting](/google-display-network-targeting/) explains how those audience options compare. Google also points developers to the v5 reference docs, client libraries and its Discord server for questions.
