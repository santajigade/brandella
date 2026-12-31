---
title: "Paid Media Reporting Dashboard: Metrics, Tools and Setup"
slug: "paid-media-reporting-dashboard"
date: "2026-10-08T11:54:12"
updated: "2026-12-07T08:45:54+05:30"
author: "santajigade"
categories: ["paid-media-analytics"]
primaryCategory: "paid-media-analytics"
tags: ["paid media", "PPC reporting", "Looker Studio", "ROAS", "attribution"]
description: "Build a paid media reporting dashboard people trust: the core metrics, a 7 step Looker Studio setup, blended ROAS, attribution gaps and common mistakes."
focusKeyword: "paid media reporting dashboard"
takeaways:
  - "A paid media reporting dashboard puts spend, results and efficiency from every ad platform in one view that sits above the native reports."
  - "Six metrics do most of the work: ROAS, CPA, CTR, conversion rate, spend pacing and impression share, chosen to match the campaign goal."
  - "Google Ads counts conversions up to 30 days after a click by default and Meta 7 days, so adding platform totals together overcounts sales."
  - "In Looker Studio you can blend up to five data sources, and a manager account can report on up to 50 Google Ads sub accounts in one source."
  - "Check the dashboard against each platform's own numbers every week, because a sudden gap usually means a broken connector, not a change in performance."
image: "/wp-content/uploads/2026/10/paid-media-reporting-dashboard.webp"
imageAlt: "paid media reporting dashboard"
words: 2916
views: 16
kind: "guide"
format: "md"
---

A paid media reporting dashboard is one report that pulls spend, conversions and efficiency numbers from every ad platform you run, so you can judge performance without logging into Google Ads, Meta Ads Manager and LinkedIn Campaign Manager one by one. A good one shows a handful of metrics tied to the business goal, adds spend pacing, and explains why platform numbers will never add up neatly.

This guide covers which metrics belong on the dashboard, how to build it in Looker Studio or a spreadsheet, how attribution windows distort totals, and the mistakes that make people stop trusting the report.

## What a paid media reporting dashboard is (and is not)

A paid media dashboard is not a prettier copy of the native reports. Each ad platform reports its own results well. The problem starts when you run three of them at once and the boss wants one number for the whole account.

A blended dashboard sits above the native reports. It lines up numbers that were never designed to sit side by side: one spend total, one CPA, one ROAS across channels, plus a view per channel for the people who manage each one.

Most teams building one for the first time underestimate how much of the work is deciding what NOT to show.

### Who reads it

Different readers need different views of the same data, so plan for at least two pages:

| Reader | What they need to see | Typical refresh |
|---|---|---|
| Owner, CMO or client | Total spend vs plan, revenue or leads, blended ROAS or CPA, trend vs last period | Weekly or monthly |
| Channel specialist | Campaign and ad group detail, CTR, CPC, impression share, budget pacing, creative results | Daily or weekly |
| Finance | Spend by channel against budget, cost per sale or lead, payback | Monthly |

## The core metrics that belong on it

Six numbers do most of the real work across almost every paid channel. The rest usually makes a report look busy.

| Metric | Formula | What it tells you |
|---|---|---|
| ROAS | Conversion value / ad spend | Revenue returned per unit of spend, the headline number for ecommerce accounts |
| CPA | Ad spend / conversions | What one conversion costs, the number most lead generation accounts should watch first |
| CTR | Clicks / impressions | How well ad copy and targeting earn a click once someone sees the ad |
| Conversion rate | Conversions / clicks | How well the click turns into a result once someone lands on your page |
| Spend pacing | Spend to date vs expected spend to date | Whether a budget will finish on time, early, or run out before the cycle ends |
| Impression share | Impressions / total eligible impressions | How much of your addressable audience you actually reached |

Impression share is the one marketers tend to skip. [Google Ads Help defines impression share](https://support.google.com/google-ads/answer/2497703?hl=en) as the impressions you received divided by the total impressions you were eligible to get, estimated from your targeting, approval status and quality. It tells you how often you even show up before CTR or conversion rate get a chance to matter.

A few limits matter for reporting. Google shows impression share for campaigns, ad groups, product groups and keywords, the data can take 24 to 48 hours to update, and search partners are not included. For Performance Max it covers Search and Shopping impressions only. Our [Performance Max guide, including the channel performance report](/how-to-optimize-performance-max-campaign-step-by-step/) covers what else you can see for those campaigns.

### Pair efficiency with pacing

Do not report CPA or ROAS on their own. Put spend pacing on the same screen, because a great CPA on a badly underspent budget is not a win. It usually means you bought only the cheapest conversions.

## Core, directional and vanity metrics

Not every number a platform offers deserves a spot, and some actively mislead the reader. PPC strategist Navah Hopkins, writing in Search Engine Journal, sorts metrics into three buckets and says they are her own view, not official ad network labels: core metrics that show success or failure, directional metrics that guide decisions, and vanity metrics.

| Campaign goal | Core | Directional | Vanity |
|---|---|---|---|
| Leads or sales | Conversions, CPA, ROAS, conversion rate | CTR, impression share, top of page rate, average CPC | Quality score, impressions, optimization score |
| Brand awareness | Impression share (including top and absolute top), impressions, views, brand lift | Conversions, assisted conversions, earned views, CTR | Quality score, optimization score |

The classification flips with the goal. Raw impressions are vanity for a sales account but core for an awareness campaign. So write the goal at the top of the dashboard, and choose the headline scorecards from the core column for that goal.

## Platform native reporting vs a blended dashboard

Google Ads, Meta Ads Manager and LinkedIn Campaign Manager each give solid reporting for their own platform. LinkedIn covers impressions, clicks, CTR, cost per lead and audience breakdowns by job title, but that data stays inside Campaign Manager. Meta has the same limit the other way round: it shows Meta results well and knows nothing about your Google Ads spend that week.

| Question | Native platform report | Blended dashboard |
|---|---|---|
| How did this campaign do? | Best answer, with full detail | Summary only |
| What did all paid media return this month? | Cannot answer | Main purpose |
| Which channel should get more budget? | Each platform argues for itself | Compares channels on one rule |
| Did a sale come from ads at all? | Claims credit inside its own window | Can use your shop, CRM or GA4 as the judge |
| Setup effort | None | Connectors, naming rules, upkeep |

A blended dashboard does not replace the native reports. Specialists still optimise inside each platform. The dashboard gives everyone else one honest view of the whole account.

## Tools to build a paid media reporting dashboard

Three approaches cover almost every dashboard in use today, and many teams combine them.

### Looker Studio connectors

Google's own Google Ads connector pulls data straight into Looker Studio. According to the [Looker Studio Google Ads connector docs](https://docs.cloud.google.com/data-studio/connect-to-google-ads?hl=en), a manager account can include up to 50 sub accounts in one data source, and the Overall Account Fields option puts every Google Ads field in one list so you can mix dimensions and metrics from any report. Viewers need access to the manager account and every selected sub account too.

The same docs list fields that no longer work. Auction Insights fields became unavailable for new data sources on 24 August 2024 and for existing ones on 23 September 2024. From 4 May 2026, the Affiliate location and Store location fields stopped serving data and return errors, and Google says to switch to the Asset location fields. An old template you copied years ago can go stale this way without anyone noticing.

Meta, LinkedIn and TikTok need partner connectors in Looker Studio, which are often paid.

### Native platform APIs

For more control than a connector gives, the Google Ads API lets a developer query performance data down to the keyword level. Meta and LinkedIn have comparable marketing APIs, and most third party reporting tools get their data from them. This route suits teams with a data warehouse or a developer on hand.

### Spreadsheets

Spreadsheets are still the most common starting point for small accounts. Pull or paste each platform's data into tabs with the same columns, then build charts on top. If you already automate SEO reports, the same approach in our [Python and Pandas reporting guide](/python-and-pandas-seo-reporting/) works for ad data too.

### GA4 as a neutral referee

GA4 can hold non Google ad costs too. Its [campaign data import](https://support.google.com/analytics/answer/10071305) (formerly cost data import) brings in daily cost, clicks and impressions from other platforms and joins them with your GA4 revenue and key events. You then see return on non Google ad spend under Reports, Acquisition, Non Google campaign.

The match is strict. Campaign source and medium are required and must exactly match the UTM values visitors arrived with, so "Facebook" and "facebook" do not match. Data can take up to 24 hours to appear. Clean tagging matters, and our guide to [UTM parameters](/utm-parameters-explained/) shows how to set it up.

A sample upload file looks like this (you map the columns to GA4 fields during import):

```csv
utm_source,utm_medium,utm_campaign,utm_id,date,currency,cost,clicks,impressions
facebook,paid_social,winter_sale,fb_1042,2026-12-01,INR,18500,1240,96000
linkedin,paid_social,webinar_q4,li_2210,2026-12-01,INR,22000,310,41000
```

![Seven steps to build a paid media reporting dashboard, from choosing KPIs to weekly checks](/images/infographics/ig-paid-media-reporting-dashboard-1.webp)

## How to build it in 7 steps

1. **Write down the goal and 5 or 6 KPIs.** Pick them from the core column for that goal. Everything else goes on a detail page or nowhere.
2. **Connect every source.** Google Ads, Meta, LinkedIn and anything else you pay for, plus your source of truth for revenue or leads (shop, CRM or GA4).
3. **Rename fields to one convention.** "Cost", "Amount spent" and "Spend" should all become `spend`. Do it before you build a single chart, because a messy source table makes double counting easy.
4. **Blend by date and channel.** In Looker Studio a blend can combine up to five data sources, joined only on matching values, per the [guide to how blends work](https://docs.cloud.google.com/looker/docs/studio/how-blends-work-in-looker-studio). Rows are grouped by their dimensions first, so identical rows can collapse unless each table has a field that makes rows unique. A blend cannot be shared across reports.
5. **Put scorecards and pacing at the top.** Search Engine Land's Looker Studio PPC checklist starts with titles and context (date range and data source on every chart), then KPI scorecards and goal pacing.
6. **Add trends, a campaign table and attribution notes.** Show this period vs the last one, a monthly trend line, and a table of campaigns with a few metrics. Note which conversion columns are platform reported.
7. **Check it weekly.** Compare totals against each platform for the same dates. Small gaps are normal; a large, sudden one usually means a broken connector.

### Calculated fields you will need

These are typical Looker Studio calculated fields. Change the field names to match your blend.

```text
Blended ROAS     = SUM(conversion_value) / SUM(spend)
Blended CPA      = SUM(spend) / SUM(conversions)
Expected spend   = monthly_budget * day_of_month / days_in_month
Pacing %         = SUM(spend) / Expected spend
```

### Worked example: is this account on pace?

Say a client has a monthly budget of ₹3,00,000 across Google and Meta, and it is day 12 of a 30 day month. Expected spend so far is 3,00,000 × 12 / 30 = ₹1,20,000. If actual spend is ₹96,000, pacing is 80%. The account is underspending, and unless someone acts it will end the month about ₹60,000 short.

Now say Google reports ₹2,10,000 of conversion value and Meta ₹1,50,000, while the shop recorded ₹2,70,000 in sales from paid traffic. Adding the platforms gives ₹3,60,000, which is ₹90,000 more than what actually came in. The next section explains why, and why the shop number should be the headline.

## Attribution windows: why the totals never match

This is the biggest reason a well built dashboard can still show numbers that do not add up. Every platform decides for itself how long after an interaction it still credits a conversion, and the defaults differ.

![Google Ads and Meta default attribution windows compared](/images/infographics/ig-paid-media-reporting-dashboard-2.webp)

| Platform | Default setting | Options |
|---|---|---|
| Google Ads | 30 day click-through, 3 day engaged-view, 1 day view-through | Click window from 1 day up to 30, 60 or 90 days depending on the conversion source |
| Meta Ads Manager | 7 day click-through, 1 day engage-through, 1 day view-through | Click 7 day or 1 day; engage-through and view-through 1 day or none |
| LinkedIn | Last touch by campaign in its Conversions API examples | Post-click windows of 1, 7, 28, 30 or 90 days, plus 180 and 365 days for some conversion types |

The Google Ads figures come from Google's page [about conversion windows](https://support.google.com/google-ads/answer/3123169?hl=en). It also notes that a window change only applies from the day you make it and is not retroactive, so a dashboard comparing months can shift when someone edits a setting.

Meta changed its definitions in March 2026, according to [Jon Loomer's 2026 attribution guide](https://www.jonloomer.com/meta-ads-attribution-2026/). Click-through now counts only clicks on the ad link. Likes, comments, shares, saves and other non link clicks moved to a new engage-through window. The 28 day click window is no longer an optimisation option, though you can still view it with Compare Attribution Settings.

A sale eight days after a Meta click is not credited to Meta under its default window. If that person also clicked a Google ad, Google can still claim it inside its 30 day window. Neither platform is wrong; they measure on different clocks, and both can claim the same sale.

### What to do about it

- Label platform reported conversions as "platform reported" and treat them as directional.
- Use one source of truth for the headline number: shop orders, CRM deals, or GA4 with imported cost data.
- If you need a cross channel model, read our [attribution models guide](/attribution-models-explained-digital-marketers/) and our comparison of [first click, last click and data driven attribution](/marketing-attribution-first-last-data-driven/) before picking one.

## Spend pacing: the metric most dashboards miss

Spend pacing is the metric most likely to be missing from a first draft. NinjaCat's guide to PPC budget pacing suggests a budget report with the cycle length, budget cap, spend to date, budget remaining, percentage spent and key KPIs. With those on screen you can catch overspend or underspend days before the cycle ends, and spot errors such as a mistyped budget.

Google Ads also has budget pacing insights on the account level Insights page. They show how campaigns, including those on shared budgets, have spent and are forecast to spend this month, with a status of "Limited by budget", "Budget remaining" or "On track". Our article on the [Google Ads budget pacing update](/google-ads-budget-pacing-update-2026/) covers a related 2026 change.

## Paid media dashboard checklist

Use this before you share the dashboard with anyone:

- [ ] The campaign goal is written at the top of page one.
- [ ] No more than six headline scorecards, all from the core bucket for that goal.
- [ ] Spend pacing sits next to CPA or ROAS.
- [ ] Every chart shows its date range and data source.
- [ ] Field names follow one convention across platforms.
- [ ] Platform reported conversions are labelled, and the headline uses one source of truth.
- [ ] UTM values match exactly across ads, GA4 and any cost import.
- [ ] No deprecated fields (Auction Insights, old location extension fields).
- [ ] Viewers have access to every account behind the data source.
- [ ] A weekly check against native reports is on someone's calendar.

## Common mistakes in paid media reporting

Most dashboard problems come from a few repeat mistakes, not from the tool.

- **Adding platform conversions together.** Two platforms can claim the same sale, as the worked example shows.
- **Tracking spend but not pacing.** A budget that looks fine on day 28 can have been badly under or over paced all month.
- **Letting vanity metrics headline the report.** Quality score and raw impressions rarely belong at the top of a sales report.
- **Too many metrics.** If every chart has twelve columns, nobody can find the one that changed.
- **Daily trends for monthly decisions.** Search Engine Land's checklist suggests looking at trends monthly rather than daily, which smooths out noise.
- **Copying an old template blindly.** Deprecated fields return errors or blanks, and nobody notices until a client asks.
- **No review cadence.** A dashboard nobody checks weekly becomes one nobody trusts by the time a real problem shows up.

## FAQ about paid media reporting dashboards

### What should a paid media reporting dashboard include?

At minimum: spend, ROAS or CPA depending on the goal, CTR, conversion rate, spend pacing and impression share, from every platform you run campaigns on rather than just the biggest one. Add a trend against the previous period and a campaign table.

### Why do Google Ads and Meta show different conversion totals?

They use different attribution windows. Google Ads defaults to 30 days after a click, while Meta defaults to 7 days after a click, so a sale on day 8 after a Meta click is not credited to Meta, but Google's longer window can still catch it.

### Is Looker Studio enough to build a paid media dashboard?

For many accounts, yes. Google's own connector covers Google Ads for free, and partner connectors add Meta and LinkedIn. Larger setups often add the platform APIs, a data warehouse or a spreadsheet layer underneath.

### What is blended ROAS?

Blended ROAS is total revenue divided by total ad spend across all channels, usually using revenue from your shop or CRM instead of each platform's own claims. It avoids double counting the same sale.

### What counts as a vanity metric in paid media reporting?

Any metric that looks good but is not tied to the campaign goal. Quality score and raw impressions are classic examples for a sales campaign, even though impressions are a core metric for brand awareness.

### How often should a paid media dashboard be reviewed?

Weekly at minimum for any account that is spending, with a quick daily look at spend pacing in the first and last few days of a budget cycle, when the risk of overspend or underspend is highest.

### Can I add Meta and LinkedIn costs to GA4?

Yes. GA4's campaign data import brings in cost, clicks and impressions from non Google platforms. Source and medium must match your UTM values exactly, and the data can take up to 24 hours to appear.

## Key terms

- **ROAS:** revenue from ads divided by ad spend.
- **CPA:** ad spend divided by conversions.
- **Impression share:** impressions received divided by total eligible impressions.
- **Spend pacing:** whether spend to date is on track for the budget cycle.
- **Attribution window:** how long after a click or view a platform still credits a conversion.
- **Blended dashboard:** one report combining data from several ad platforms.
