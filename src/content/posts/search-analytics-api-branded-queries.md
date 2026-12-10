---
title: "Search Analytics API Adds Branded Queries and Lens Data"
slug: "search-analytics-api-branded-queries"
date: "2026-11-17T07:20:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Search Console", "Search Analytics API", "branded queries", "Google Lens"]
description: "The Search Analytics API now returns branded query data, web multimodal results from Lens and multi-country filters. What changed and how to use it."
focusKeyword: "search analytics api"
takeaways:
  - "Google added three Search Console Performance report features to the Search Analytics API on November 16, 2026."
  - "A new brandedClassification dimension splits API rows into branded and non branded queries for eligible properties."
  - "Setting type to webMultimodal returns performance from Google Lens, Circle to Search and image uploads in Search."
  - "A new filterLists field lets one request filter by several countries or several devices at once."
  - "PPC Land reports branded API data starts on February 21, 2026, so older year over year brand splits are not possible."
image: "/images/covers/search-analytics-api-branded-queries.webp"
imageAlt: "Search Analytics API update with branded queries and multimodal data"
updated: "2026-12-10T12:55:00+05:30"
format: "md"
---

Google has updated the Search Analytics API, the part of the Search Console API that returns clicks, impressions, CTR and position. Since November 16, 2026, the API can split queries into branded and non branded, return data for visual searches made with Google Lens, and filter one request by several countries or devices.

Daniel Waisberg, Nati Yosephian and Karin Gadasi from the Search Console team announced it on the [Google Search Central blog](https://developers.google.com/search/blog/2026/11/search-analytics-api-update). All three features already existed in the Search Console Performance report. Google says: "Today, we're bringing all three capabilities to the Search Analytics API."

If you report on SEO through scripts, Looker Studio connectors, BigQuery or custom dashboards, your numbers for brand traffic and visual search could not match the Search Console interface until now. The questions below cover what developers and SEO teams ask first.

![Infographic comparing the Search Analytics API before and after the November 2026 update](/images/infographics/ig-search-analytics-api-branded-queries-1.webp)

## Which properties get branded query data?

Not all of them. In Google's words: "As in Search Console, this data is only available for eligible properties." If your property is not eligible, the response simply will not include any rows for the new `brandedClassification` dimension.

According to [PPC Land](https://ppc.land/googles-search-console-api-now-splits-brand-traffic-back-to-february-21/), the API reference lists the values as BRANDED and NON_BRANDED and states that data is available starting February 21, 2026. PPC Land also notes the data is limited to top level properties with enough search volume. That start date means you cannot use the API to compare this year's brand share with 2025.

The classification is Google's own. You cannot edit which queries count as branded through the API, so treat it as a consistent signal rather than a perfect label. Google can also change the label itself, as it did with the [branded query classification change on December 5, 2026](/branded-query-classification-search-console/).

New to brand segmentation? Our guide to the [branded queries filter in Search Console](/branded-queries-filter-in-search-console/) explains why separating brand from non brand traffic gives a truer picture of SEO growth.

## How do you pull Google Lens and Circle to Search data?

Set the search `type` to `webMultimodal`. Google introduced web multimodal reporting in Search Console in [September 2026](https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc). It covers searches where people point a camera, circle something on screen with Circle to Search on Android, or upload a picture in Search instead of typing.

This is how the multimodal filter looks in the Search Console Performance report:

<figure class="src-visual"><img src="/images/source/search-analytics-api-branded-queries-1.webp" alt="Search Console Performance report with the new web multimodal filter"><figcaption>Image: <a href="https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc" rel="nofollow noopener" target="_blank">Google Search Central</a></figcaption></figure>

A minimal request body for one month of multimodal data by page:

```json
{
  "startDate": "2026-10-01",
  "endDate": "2026-10-31",
  "type": "webMultimodal",
  "dimensions": ["page"]
}
```

That data can now sit next to your normal Web, Image and News numbers in any automated report. For ecommerce, recipe, fashion and home sites, it is often the first clean way to see how much traffic comes from people searching with images. You do not need BigQuery for it, though Google says the web multimodal data "will also be available in BigQuery for properties with an active bulk data export", covered in its [bulk data export help page](https://support.google.com/webmasters/answer/12917675).

Since December 2026 the API can also return [Search Console API generative AI data](/search-console-api-generative-ai-data/) for AI Overviews and AI Mode.

## Where does each option go in a Search Analytics API request?

Each feature uses a different part of the request, based on the Google post and the [API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query):

| Capability | How you use it in the API | What it returns |
|---|---|---|
| Branded queries | New `brandedClassification` dimension | Rows split into branded and non branded |
| Web multimodal | `type` set to `webMultimodal` | Clicks and impressions from Google Lens, Circle to Search on Android and image uploads in Search |
| Multi-country and multi-device | New `filterLists` field | Several countries or devices filtered in one request |

The `filterLists` field follows the multi-select for countries and then devices that the Performance report gained earlier this month, which we covered in our piece on the [Search Console device filter](/search-console-device-filter-multi-select/). One call can now return, for example, India plus the UAE, or mobile plus tablet.

Google's blog post does not list the exact accepted values for `filterLists` and points developers to the API documentation. Check the reference page for the exact structure before you change production scripts.

## Why might API totals still not match the interface?

The new fields do not change the old caveats. Totals can differ from table rows because of anonymized queries and data truncation, which was already true in the [Search Console performance report](/search-console-performance-report/). When you check API numbers against the interface, compare like with like: same dates, same search type and same filters.

## Checklist for updating your reports

These are Brandella's suggested steps, not official Google instructions.

![Checklist of five steps to use the new Search Analytics API features](/images/infographics/ig-search-analytics-api-branded-queries-2.webp)

- Run one request with `brandedClassification` as a dimension for a recent week. Empty rows mean your property is not eligible, so keep using query regex filters for brand.
- Report non branded clicks as your main SEO growth number, and track branded clicks as a signal of brand demand.
- Pull `webMultimodal` data by page for the last full month and save it as a baseline for future changes in visual search.
- Replace loops that request each country one by one with a single `filterLists` call, so you make fewer API calls.
- Add the new dimension and type as options in your scripts, then recheck totals against the interface. Our tutorials on [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/) and [Python and Pandas SEO reporting](/python-and-pandas-seo-reporting/) show where they fit and how to chart the brand split.
