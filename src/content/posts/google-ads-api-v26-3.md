---
title: "Google Ads API v26.3: Lift Verdicts and Partner Match Data"
slug: "google-ads-api-v26-3"
date: "2026-12-12T07:20:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads API", "lift measurement", "Partner Match", "hotel ads", "PPC reporting"]
description: "Google Ads API v26.3 adds lift study outcome metrics, a Partner Match user list report and wider hotel ads segments. What changed and who should upgrade."
focusKeyword: "google ads api v26.3"
takeaways:
  - "Google released Google Ads API v26.3 on December 9, 2026 as a minor, optional release with no breaking changes."
  - "New brand, conversion and search lift outcome metrics return a plain verdict such as positive lift detected or not enough data, for allowlisted accounts."
  - "A new PartnerMatchUserListView reports impressions and cost for Partner Match audience lists, with data from October 27, 2026."
  - "v26.3 sunsets in November 2027 with the rest of v26, and v27 is planned for January 2027."
image: "/images/covers/google-ads-api-v26-3.webp"
imageAlt: "Google Ads API v26.3 release with lift outcome metrics"
format: "md"
---

Google released Google Ads API v26.3 on December 9, 2026. According to the official [Google Ads API release notes](https://developers.google.com/google-ads/api/docs/release-notes), it is a minor version with no breaking changes, and it brings three things: outcome metrics for lift studies, a new report for Partner Match audience lists, and much wider reporting options for hotel and other vertical ads.

Most advertisers will never touch the API directly. But the tools they use do, from reporting dashboards and bid management platforms to in house scripts and data pipelines. If your agency or product team owns one of those, this is the release that decides whether lift study results can show up in your reports without someone copying them out of the interface.

## Google Ads API v26.3 in numbers

Most of the release is field lists. The chart below counts the main additions as Google lists them.

<figure class="src-visual"><img src="/images/charts/chart-google-ads-api-v26-3-1.webp" alt="Bar chart counting the main additions in Google Ads API v26.3 by type"><figcaption>Chart: Brandella Journal, data from <a href="https://developers.google.com/google-ads/api/docs/release-notes" rel="nofollow noopener" target="_blank">Google Ads API release notes</a></figcaption></figure>

Google's [sunset schedule](https://developers.google.com/google-ads/api/docs/sunset-dates) marks v26.3 as an optional release because of the holiday season, so teams that freeze code in December can skip it without falling behind. It shares the v26 sunset date of November 2027.

## Lift studies now return a verdict

Until now, developers who pulled lift measurement data had to read raw numbers and decide for themselves whether a study had found anything. v26.3 adds a new enum, `LiftOutcome`, that does the reading for you. It has eight values:

- `POSITIVE_LIFT_DETECTED`
- `AB_WINNER_WITH_LIFT`
- `AB_WINNER_PARITY_VS_CONTROL`
- `NO_SIGNIFICANT_LIFT`
- `NOT_ENOUGH_DATA`
- `STUDY_IN_PROGRESS_WITH_LIFT`
- `STUDY_IN_PROGRESS_NO_LIFT_YET`
- `STUDY_IN_PROGRESS_COLLECTING_DATA`

Three new metrics use it. `Metrics.brand_lift_outcome` covers Brand Lift and can be read on the lift measurement config plus campaign, age range, gender, device and video breakdowns. `Metrics.conversion_lift_outcome` covers Conversion Lift and A/B plus Conversion Lift studies, and `Metrics.search_lift_outcome` covers Search Lift. The last two are available on `LiftMeasurementConfig` only.

There is a limit. Google says these metrics are in limited availability, for allowlisted accounts only. Search Lift itself arrived in [v26 on October 14](https://developers.google.com/google-ads/api/docs/release-notes), with 15 metrics such as `relative_search_lift` and `normalized_incremental_searches`, also behind an allowlist.

This helps client reporting. A client dashboard that shows "study in progress, collecting data" next to a YouTube campaign stops people from reading early numbers as a result. It also fits the way Google keeps pushing advertisers to judge campaigns on incremental impact, as it did in its recent [Demand Gen budget guidance](/demand-gen-guidance-panel-budgets/).

## What else is in the release

### A Partner Match user list report

v26.3 adds a read only resource, `PartnerMatchUserListView`, which reports on Partner Match user lists that data partners provide and your account targets. It returns the user list, the partner customer ID and the partner name, along with two metrics that only work in this report: `Metrics.partner_match_impressions` and `Metrics.partner_match_cost_micros`. You can segment by campaign, ad group, date, day of week and year.

Statistics start on October 27, 2026. Google also warns that one impression or cost can count toward several lists, so adding up the totals across lists double counts. Anyone building an audience report on top of this should show lists side by side rather than summing them.

### Hotel and vertical ads reporting

The largest block of changes covers 19 segments for hotel and other vertical ads. Five describe the booking itinerary, such as `Segments.advance_booking_window`, `Segments.length_of_booking` and `Segments.start_date`. Three describe rates, such as `Segments.vertical_ads_price_tier`. Eleven describe the listing, including its brand, city, country, hotel class and user rating.

Twelve metrics, including `average_cpm`, the conversions by conversion date set and `search_budget_lost_top_impression_share`, now work with all 19. Seven impression share and cost metrics, including `average_cpc` and `search_impression_share`, now work with the rate segments. Google still asks developers to check each segment's "Selectable with" list for pairs that cannot be combined. A small documentation fix also clarifies when `MutateCustomerUserAccessInvitationResult` returns a resource name and when it returns a multi party approval review instead.

## Where v26.3 sits in the v26 cycle

Google has shipped four v26 releases in under two months.

| Version | Released | Main additions |
|---|---|---|
| v26 | October 14, 2026 | Breaking changes to hotel bid modifiers, unified enhanced conversions setting, Search Lift metrics, EU political ads declarations |
| v26.1 | October 28, 2026 | Budget network settings with channel priorities and caps, Local Services eligibility checks, new customer recommendation, household income exclusions in Performance Max |
| v26.2 | November 11, 2026 | Text overlays on Demand Gen video ads, seasonality adjustments for Demand Gen in beta, unique reach on the customer resource |
| v26.3 | December 9, 2026 | Lift outcome metrics, Partner Match user list view, wider hotel and vertical ads segments |

The release notes also mention a live webinar on December 17, 2026 that covers the highlights from v26.1 to v26.3. Next on the [sunset dates page](https://developers.google.com/google-ads/api/docs/sunset-dates) is v27 in January 2027. The oldest live versions, v23 to v23.3, sunset in February 2027, so any tool still on v23 should be planning its move now.

## Do you need to upgrade?

That depends on what you build. If you run lift studies on YouTube or Search and report them to clients, v26.3 is worth the upgrade once your account is allowlisted, because the outcome metrics turn a judgement call into a field. If you buy audiences through Partner Match, the new view is the first way to report their spend and impressions per list through the API. Travel advertisers and agencies running hotel campaigns get the most new reporting combinations.

If none of that applies, you can wait for v27 in January without missing anything. The bigger risk is the opposite case: a tool still on v23 or v24 that nobody has touched in a year. Check the API version in every script and connector you rely on, keep an eye on Google's [deprecations page](https://developers.google.com/google-ads/api/docs/deprecations) for features retired outside the version cycle, the same way you would [audit Search Console API reporting](/search-console-api-generative-ai-data/) when Google adds new data. And if a third party platform runs your bidding or reports, ask the vendor which version they are on and when they plan to support lift outcomes, rather than assuming the new fields will appear on their own.

Developers who also work with Google's other ad APIs can compare this with the recent [DV360 API v5 release](/dv360-api-v5-responsive-youtube-ads/), which took a similar step toward managing YouTube formats from code.
