---
title: "Google Analytics Generative AI Report Brings AI Search Data"
slug: "google-analytics-generative-ai-report"
date: "2026-12-11T17:43:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Analytics", "GA4", "AI Overviews", "AI Mode", "Search Console", "unassigned imported"]
description: "The Google Analytics generative AI report shows AI Overviews and AI Mode impressions, clicks and CTR per page. How it works and what the new channel changes."
focusKeyword: "google analytics generative ai report"
takeaways:
  - "Google Analytics added a Generative AI pages report on December 10, 2026, with impressions, clicks and CTR from AI Overviews and AI Mode for each page."
  - "The data comes from Search Console, so the report only appears once a Search Console property is linked to Google Analytics."
  - "Search Engine Land reports the data starts on May 18, 2026 and is kept separate from GA metrics such as sessions and key events."
  - "A new unassigned imported channel, added December 7, holds imported offline key events that cannot be matched to an online session."
image: "/images/covers/google-analytics-generative-ai-report.webp"
imageAlt: "Google Analytics generative AI report for AI Overviews and AI Mode"
format: "md"
---

Google has launched a Google Analytics generative AI report. In an entry dated December 10, 2026 on the official [What's new in Google Analytics](https://support.google.com/analytics/answer/9164320?hl=en) page, Google wrote: "You can now see how your website performs in generative AI features in Google Search (AI Overviews and AI Mode), directly in Google Analytics."

The new Generative AI pages report shows impressions, clicks and click through rate for each page, and you can break the data down by country and device. There is one condition. "To see the report, link your Search Console property to Google Analytics," Google says, because the numbers come from Search Console rather than from your Analytics tag.

For marketers who report from GA, this saves a step. The same AI data has been in Search Console since mid year and reached the [Search Console API on December 9](/search-console-api-generative-ai-data/), but anyone building stakeholder reports in Analytics had to pull it in from elsewhere. Google also added a new traffic channel the same week, which we cover further down.

## Inside the Google Analytics generative AI report

According to [Search Engine Land](https://searchengineland.com/google-analytics-adds-search-generative-ai-report-504164), which quoted Google's help documentation, the report sits under Reports, then Search Console, then Generative AI. It reports that the dimensions are page, country and device, the metrics are impressions, clicks and CTR, and the data begins on May 18, 2026. Search Engine Land also said the AI Search metrics are shown on their own and are not combined with Analytics metrics such as active users, sessions or key events. At the time of writing, its reporter could not see the report yet, so expect a gradual rollout.

The definitions come from Search Console. Google's [help page for the Search Console version](https://support.google.com/webmasters/answer/16984139?hl=en) says impressions are "how many times links to your site were shown to a user in a generative AI feature on Google Search," and clicks are the times a user clicked through to your site from one of those features. If two results from the same site appear in one AI feature, they count as a single impression in the chart total.

<figure class="src-visual"><img src="/images/source/src-google-analytics-generative-ai-report-1.webp" alt="Generative AI performance report in Search Console with clicks, impressions and CTR over time"><figcaption>The Search Console generative AI performance report, the source of the data now shown in Google Analytics. Image: <a href="https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

The Search Console report has been around for a while. Google [introduced it on June 3, 2026](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) and says that as of August 31, 2026 it reached all properties worldwide. The help page also notes some limits that carry over: Search Labs experiments, the Gemini app and other non Search Google products are excluded, Discover has its own report, and the usual Search performance limits, such as the 1,000 row limit, apply. For product visibility in AI Mode and AI Overviews, retailers and their agencies can turn to Merchant Center instead, including the new [AI Insights page in Merchant Center for Agencies](/merchant-center-agencies-ai-insights/).

| | Search Console report | Google Analytics report |
|---|---|---|
| Metrics | Clicks, impressions, CTR | Impressions, clicks, CTR |
| Breakdowns | Pages, countries, devices, dates, search type | Page, country, device |
| Features covered | AI Overviews and AI Mode | AI Overviews and AI Mode |
| Setup | Verified Search Console property | Search Console property linked to GA |
| Joined to sessions or key events | No | No, shown separately (Search Engine Land) |
| Query level data | Not offered in the AI report | Not mentioned by Google |

The last two rows are the ones to remember. The report tells you which pages earn visibility and clicks in AI features, but it will not tell you what those visitors did next. To see that, you still need landing page analysis in Analytics itself, for example with a [free form exploration](/ga4-free-form-exploration/) filtered to the pages the AI report flags. Retailers are starting to do this publicly: [Chewy said its AI referrals rose 790%](/chewy-ai-referrals-seo/) in Q3 2026 while SEO traffic still grew.

## The other change: an unassigned imported channel

On December 7, 2026, Google added what it calls "a new traffic channel classification called unassigned imported" to the same What's new page. It is meant to help you "better organize your ingested non-tag/SDK imported event data."

The rule is narrow. "If you import customer key events offline that cannot be associated with an active online user session, Google Analytics will classify this traffic as unassigned imported in Acquisition reports," Google wrote. The point, in its words, is to keep "your standard online traffic channels clean while allowing you to isolate and analyze imported data on its own."

This matters most to lead generation teams that upload CRM outcomes, such as closed deals or qualified leads, back into Analytics. Until now those events could blur the line between real online channels and data with no session behind it. If you see a new row called unassigned imported in your acquisition reports this month, that is where it came from, and it is not a tracking fault.

We could not open Google's help page that defines the channel in full, so treat the quoted entry as the official description for now. Google has since added [multi-source event deduplication](/ga4-multi-source-event-deduplication/), which explains how those imported purchases are matched.

## Putting the new report to work

### Link the accounts first

If your Analytics property is not linked to Search Console, nothing will show. Check the link under the property's product links, and make sure the Search Console property you link is the one that covers your whole site. If you are new to the metrics themselves, our guide to [Google Analytics 4 metrics for beginners](/google-analytics-4-metrics-explained-beginners/) explains how GA counts the behaviour you will pair with this data.

### Read CTR with care

AI features show many links in one answer, so impressions can rise fast while clicks stay flat. Compare a page's AI CTR with its own history rather than with your classic organic CTR. Our earlier piece on [AI clicks going live in Search Console](/search-console-ai-clicks-live/) covers why those two numbers behave so differently.

### Build a page shortlist

Our suggestion: sort the report by impressions, take the 20 pages with the most AI visibility and the lowest CTR, and look at what the AI answer already gives away. Those pages may need a reason to click, such as a tool, original data or a worked example that a summary cannot replace. Then sort by clicks and open those landing pages in Analytics to see whether AI visitors convert better or worse than other organic visitors.

### Tell stakeholders what changed

Because the report starts on May 18, 2026, there is no year over year comparison yet. Say so in any dashboard you share, and label AI rows clearly so nobody adds them to your organic sessions total. If you use imported offline conversions, add a note about the new unassigned imported channel too, since it can change how channel totals look from December onward.
