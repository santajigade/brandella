---
title: "Attribution Models Compared: First, Last and Data-Driven"
slug: "attribution-models-explained-digital-marketers"
date: "2026-08-22T10:09:23"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["ppc-strategy"]
primaryCategory: "ppc-strategy"
description: "Attribution models compared: first click, last click and data-driven, what Google Ads and GA4 still offer, a decision table and one path credited 5 ways."
focusKeyword: "Attribution models"
takeaways:
  - "GA4 now offers three attribution models: data-driven, paid and organic last click, and Google paid channels last click."
  - "First click, linear, time decay and position based are gone from GA4 (since November 2023) and from Google Ads, where those conversion actions moved to data-driven."
  - "Data-driven is the default for most Google Ads conversion actions, and Google removed its old data requirements in 2021."
  - "In GA4 a direct visit gets no credit unless the whole path is direct, and a model change rewrites your historical reports too."
  - "The same conversion path can hand 100% of the credit to three different channels, depending only on the model you pick."
image: "/wp-content/uploads/2026/08/Attribution-models.webp"
imageAlt: "Attribution models"
words: 2652
views: 150
kind: "guide"
format: "md"
---

Attribution models are the rules that decide which touchpoint gets credit when someone converts. First click gives all of it to the touch that started the journey, last click gives all of it to the touch that closed it, and data-driven splits it based on what your own account data says each touch added. Which one you pick can move your budget between channels without a single campaign changing.

The list of options is much shorter than most older guides suggest. Google Ads and GA4 dropped first click, linear, time decay and position based models, so today you choose between data-driven and a last click variant. This guide compares all of them, shows what each Google tool offers now, and runs one real looking conversion path through every model so you can see the difference in numbers.

## What an attribution model actually decides

Picture a customer who sees a Facebook ad, browses your site, leaves, and buys three days later after clicking a link in your email. First click hands 100% of that sale to Facebook. Last click hands all of it to email. Data-driven looks at how paths like this one usually play out in your account and splits the credit by influence.

Stape's guide to marketing attribution puts the definition simply: a set of rules that decides how credit for a conversion is spread across the touchpoints or channels in the customer journey. MarTech adds why the choice matters in practice. A model that looks past the closing click shows you the contribution of every channel, and that fuller picture changes how you value and fund your marketing mix.

The model is a reporting and bidding setting, not a tracking change. Switching it in GA4 or Google Ads leaves your tags alone; only the way credit is shared out changes.

## First click vs last click vs data-driven

These three are the models people search for, and they answer different questions.

### First click

First click gives 100% of the credit to the very first touchpoint a customer had with your brand, whether that was an ad click or a first visit to the site. Cometly compares it to giving the trophy to the midfielder who made the first pass instead of the striker who scored.

It is useful for one question: which channels start journeys. It ignores everything that happened between that first touch and the sale, so it flatters awareness channels and hides the ones that did the persuading.

### Last click

Last click gives 100% of the credit to the final touchpoint before the conversion. It was the industry default for years because it is transparent and easy to explain to anyone.

The cost shows up in multi channel journeys. Colling Media argues that last click overvalues the channels that close the sale, such as brand search and retargeting, and undervalues the channels that created the demand in the first place. Digimau gives an example of how big that swing can be: under last touch, Google Ads can appear to drive nearly half of all conversions, while under first touch, channels like Facebook and display get far more credit from the same data.

### Data-driven

Data-driven attribution uses your own account's conversion data. It compares the paths of people who converted with the paths of people who did not, and estimates how much each touchpoint really contributed, which is why Optimizesmart describes it as a counterfactual model: it asks what would have happened without a given touch. Conversios describes its scope as up to 50 actions over the 90 days before a conversion, weighing things like time from conversion, device type, the order of ad interactions and creative assets.

Google research cited by LeadsuiteNow found that advertisers who moved from last click to data-driven saw a 6% improvement in conversions at the same ROAS, because data-driven gives fairer credit to the upper funnel touches that build consideration.

The downside is transparency. Digital Applied sums up the current choice bluntly: every remaining GA4 option is either 100% last click or a machine learning model you cannot fully inspect.

## The retired rule based models, and where they went

Four models from older guides no longer exist in Google's tools. You still meet them in third party attribution software and in old reports, so it helps to know what they did.

| Model | How it split credit | Google Ads today | GA4 today |
|---|---|---|---|
| First click | 100% to the first touch | Not supported, upgraded to data-driven | Removed in November 2023 |
| Linear | Equal share to every touch | Not supported, upgraded to data-driven | Removed in November 2023 |
| Time decay | More weight to touches closer to the conversion | Not supported, upgraded to data-driven | Removed in November 2023 |
| Position based (U shaped) | Most weight to the first and last touch, the rest shared across the middle | Not supported, upgraded to data-driven | Removed in November 2023 |
| Last click | 100% to the last touch | Still supported | Kept as paid and organic last click, plus Google paid channels last click |
| Data-driven | Split by modelled influence | Default for most conversion actions | Default and recommended |

Google's [Ads Help page on attribution models](https://support.google.com/google-ads/answer/6259715?hl=en) confirms that first click, linear, time decay and position based are no longer supported in Google Ads, and that conversion actions using them were upgraded to data-driven. Last click is still available. On the Analytics side, Google's [GA4 attribution help page](https://support.google.com/analytics/answer/10596866?hl=en) says the same four models stopped being available in GA4 in November 2023.

Position based attribution was popular because it gave both the demand generation team and the conversion team a share of the credit in one report. AdStellar calls it a practical compromise for exactly that reason. If your team still needs that view, you will have to build it outside Google's tools.

![Infographic comparing the seven attribution models marketers know with what Google Ads and GA4 still offer today](/images/infographics/ig-attribution-models-explained-digital-marketers-1.webp)

## What Google Ads and GA4 offer today

### GA4: three models

According to [Google's GA4 attribution help](https://support.google.com/analytics/answer/10596866?hl=en), GA4 now offers three reporting attribution models:

- Data-driven attribution.
- Paid and organic last click: all credit goes to the last channel the user clicked through from, paid or organic.
- Google paid channels last click: all credit goes to the last Google Ads click in the path.

Two rules in that help page catch many teams out. Direct visits get no credit unless the whole path is direct, so a customer who clicks an ad and later types your URL still credits the ad. And GA4 can reattribute a conversion for up to 7 days after it happens, so very recent numbers can still move.

Conversios gives sensible advice on the third option: use Google paid channels last click only if your marketing runs almost entirely on Google Ads, or your team needs Google centred reporting for internal alignment.

### Google Ads: data-driven or last click

In Google Ads, data-driven is the default for most conversion actions and last click is the only other supported model, per the [Ads Help page](https://support.google.com/google-ads/answer/6259715?hl=en). This traces back to an announcement on the [Google Ads and Commerce blog](https://blog.google/products/ads-commerce/data-driven-attribution-new-default/) on September 27, 2021. Google said data-driven would become the default for all new conversion actions, removed its data requirements, added support for more conversion types including in-app and offline, and rolled it out from October of that year.

### How much data does data-driven need?

Older guides give firm thresholds, but the numbers differ. Digimau cited at least 300 conversions and 3,000 ad interactions in the past 28 days, and 1ClickReport cited 400 or more conversions per key event and 20,000 across all events in the lookback window. Neither figure comes from Google's current help pages, and Google says it removed the data requirements for Google Ads in 2021. Treat those numbers as a rough sense of when a model has enough paths to learn from, not as a switch.

## One conversion path, credited five ways

Here is a worked example. An online furniture shop sells a table for 12,000 rupees. The buyer's path over ten days looks like this:

1. Day 1: clicks a paid social ad.
2. Day 4: comes back through an organic search result.
3. Day 8: clicks a link in the shop's email newsletter.
4. Day 10: clicks a Google Ads search ad.
5. Day 10, later: types the shop's URL directly and buys.

Now credit that one 12,000 rupee sale under each model.

| Model | Paid social | Organic search | Email | Google Ads | Direct |
|---|---|---|---|---|---|
| First click (retired) | 12,000 (100%) | 0 | 0 | 0 | 0 |
| Linear (retired), across the four clicks | 3,000 (25%) | 3,000 (25%) | 3,000 (25%) | 3,000 (25%) | 0 |
| Paid and organic last click (GA4) | 0 | 0 | 0 | 12,000 (100%) | 0 |
| Google paid channels last click (GA4) | 0 | 0 | 0 | 12,000 (100%) | 0 |
| Data-driven | Share set by your data | Share set by your data | Share set by your data | Share set by your data | 0 |

A few things stand out:

- The final direct visit gets nothing under any GA4 model, because GA4 only credits direct when the whole path is direct. Last click skips it and lands on the Google Ads click.
- First click makes paid social look like the only channel that matters. Last click makes it look worthless. Same sale, same path.
- Time decay would have leaned toward email and Google Ads, and position based toward paid social and Google Ads, but the exact split depended on settings that no longer exist in Google's tools, so we have left them out of the table.
- Data-driven has no fixed answer. It compares this path with converting and non converting paths in your own account, so two shops with identical paths can get different splits.

If the email team and the social team are judged on GA4 last click, both of them score zero on this sale.

![Infographic showing how one 12,000 rupee conversion path is credited under first click, linear, last click and data-driven attribution](/images/infographics/ig-attribution-models-explained-digital-marketers-2.webp)

## Which attribution model fits your business

MarTech's default is a good one: pick data-driven unless you have a strategic reason to test something else. Nvecta adds a useful lens. With two channels attribution is almost trivial, but with eight or more, single touch models like first or last click will badly misallocate budget. The table below applies that to common setups.

| Business type | Reporting model in GA4 | What else to do |
|---|---|---|
| Small shop or local service, 1 to 3 channels, short journeys | Paid and organic last click is an honest approximation | Tag every campaign link with UTM parameters so the last click is at least labelled correctly |
| E-commerce brand spending mostly on Google Ads | Data-driven, or Google paid channels last click if reporting must stay Google centred | Send conversion values so bidding and reports weigh real revenue |
| Multi channel brand (paid social, search, email, affiliates) | Data-driven | Compare it with last click before big budget moves |
| B2B or high value lead generation with long journeys | Data-driven, since single touch models miss most of a long path | Import offline conversions into Google Ads so data-driven sees closed deals, not just form fills |
| Awareness or launch campaigns | Keep data-driven for reporting | Look at first touch channels in your own analysis to see what starts journeys, since GA4 no longer offers first click |
| Low conversion volume | Last click, or data-driven with caution | Cross check major decisions with incrementality tests or holdout periods |

If your conversion tracking itself is shaky, no model will fix it. Our guide to [GA4 events, key events and conversions](/ga4-events-vs-conversions-difference/) covers what GA4 counts in the first place, and [enhanced conversions](/enhanced-conversions-explained-setup-benefits/) help Google Ads match more conversions to clicks before any model splits the credit. Campaign tagging with [UTM parameters](/utm-parameters-explained/) matters too, because a mislabelled source gets credit under every model.

## How to change the attribution model in GA4

Google's [GA4 help on changing the reporting attribution model](https://support.google.com/analytics/answer/16291112) lists the path:

1. Go to Admin.
2. Open Data display, then Events.
3. Choose Key events attribution.
4. Under Reporting attribution model, pick Paid and organic: Data-driven (recommended) or Last click, or Google paid channels: Last click.
5. Click Save.

You need at least the Marketer role. If you pick Google paid channels last click and a path has no Google Ads click, GA4 falls back to paid and organic last click for that conversion.

The change applies to historical data as well as future data. That is the setting's biggest trap: a report from last quarter can look different next week because someone changed the model, not because anything happened to your campaigns. Write the date and the reason in your reporting notes every time you change it.

## When the numbers move and nothing changed

Attribution can shift under you even if nobody touches the setting. QlikMatrix documented that in April 2026 Google recalibrated the data-driven model itself, and some accounts saw Search campaigns lose 15 to 20% of their attributed conversions while budgets, targeting and creative stayed the same. QlikMatrix quotes performance marketing specialist Vishal Singh on why this is dangerous: it looks like a performance shift.

Before you cut a channel that "stopped working", check three things:

- Did anyone change the reporting attribution model? It rewrites history.
- Did Google announce a model update in that period?
- Did actual conversions, in your CRM or order system, drop too, or only the attributed share?

If only the attributed share moved, the channel did not get worse. The model just started describing it differently.

## Common attribution mistakes

- Reading GA4 and Google Ads side by side and expecting them to match. They can use different models and settings, so agree on one source per decision.
- Judging upper funnel channels on last click. Colling Media's point applies here: brand search and retargeting look great, and the channels that created the demand look like waste.
- Changing the model mid quarter without noting it. Because the change is retroactive, last month's deck no longer matches the live report.
- Treating data-driven output as the truth. It is one model's estimate. Many experienced teams compare last click and data-driven side by side to see which channels are under or over credited.
- Forgetting the 7 day reattribution window and reporting yesterday's numbers as final.
- Expecting the retired models to come back. Google moved first click, linear, time decay and position based users to data-driven, and GA4 removed them in November 2023. Plan reports around what exists.

For paid teams, attribution also feeds bidding. [Value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) relies on the conversions and values each model assigns, so a model change can shift how automated bidding spends. If you want to bring these numbers into one place, our [paid media reporting dashboard](/paid-media-reporting-dashboard/) guide shows how to lay them out.

## FAQ about attribution models

### How many attribution models does GA4 have?

Three: data-driven, paid and organic last click, and Google paid channels last click. First click, linear, time decay and position based stopped being available in GA4 in November 2023.

### Is first click or last click more accurate?

Neither. Both are single touch models that ignore everything except one interaction. First click shows what starts journeys, last click shows what closes them, and data-driven tries to weigh the whole path.

### Does changing the attribution model change my past reports?

Yes. In GA4 the new model applies to historical and future data, so comparisons with old exports can look inconsistent even when nothing else changed.

### Does switching attribution models require new tracking code?

No. The change happens in GA4 or Google Ads settings. Your tags stay the same; only the way credit is shared out changes.

### Why does a direct visit get no credit in GA4?

GA4 gives direct visits no credit unless every step of the path was direct. If a customer clicked any campaign before returning directly, that earlier click gets the credit.

### Can I still use first click or position based attribution?

Not inside Google Ads or GA4. Google Ads upgraded conversion actions that used them to data-driven. You can still see them in some third party attribution tools or rebuild a first touch view in your own analysis.
