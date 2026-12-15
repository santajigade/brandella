---
title: "Meta Advantage Plus Campaigns: 2026 Setup Guide"
slug: "meta-advantage-plus-campaigns"
date: "2026-10-08T11:52:45"
updated: "2026-12-07T08:55:00+05:30"
author: "santajigade"
categories: ["meta-ads"]
primaryCategory: "meta-ads"
tags: ["Meta Advantage+", "Advantage+ sales campaigns", "Meta Ads"]
description: "Meta Advantage Plus campaigns explained for 2026: the 3 settings that keep Advantage+ on, audience controls, setup steps, mistakes and FAQs."
focusKeyword: "Meta Advantage Plus campaigns"
takeaways:
  - "A Sales, App or Leads campaign is Advantage+ on only while campaign budget, Advantage+ audience and Advantage+ placements all stay enabled."
  - "Advantage+ sales replaced Advantage+ shopping: unlimited ad sets, up to 50 ads per ad set and no existing customer budget cap."
  - "Location, minimum age, language and custom audience exclusions are hard controls; gender, lookalikes and detailed targeting are only suggestions."
  - "To limit spend on past buyers, run one ad set for existing customers and exclude them from a second prospecting ad set."
  - "Meta reports lower costs in its tests, but a Confect study found average ROAS fell 7% during the 2025 Andromeda rollout."
image: "/wp-content/uploads/2026/10/Meta-Advantage-Plus-campaigns.webp"
imageAlt: "Meta Advantage Plus campaigns"
words: 3014
views: 18
kind: "guide"
format: "md"
---

Meta Advantage Plus campaigns are Sales, App promotion or Leads campaigns in Meta Ads Manager where Meta's AI controls the budget split, the audience and the placements. A campaign counts as Advantage+ when three settings stay on: Advantage+ campaign budget, Advantage+ audience in at least one ad set, and Advantage+ placements in every ad set.

That is a big change from the old setup. Until 2025, "Advantage+" mostly meant Advantage+ shopping campaigns (ASC), a separate campaign type with one ad set. Meta has since folded ASC into normal Sales campaigns and renamed it Advantage+ sales. This guide explains how the current version works, how to set one up, what you still control and the mistakes that waste budget.

## What are Meta Advantage Plus campaigns?

Advantage+ is Meta's name for its AI automation in ads. Meta [announced Advantage+ shopping campaigns in August 2022](https://about.fb.com/news/2022/08/introducing-new-automation-tools-to-increase-sales-and-drive-growth/), saying they could automate up to 150 creative combinations at once. In a study of 15 A/B tests, Meta reported 12% lower cost per purchase than advertisers' usual ads.

The name now covers two things:

- **Advantage+ campaigns:** Sales, App promotion and Leads campaigns that meet Meta's three automation settings. Ads Manager shows these as Advantage+ on.
- **Advantage+ features:** single settings you can use in any campaign, such as Advantage+ audience, Advantage+ placements and Advantage+ creative enhancements.

According to [Meta's Marketing API guide to the Advantage+ campaign experience](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md), the new setup is "an updated, streamlined version" of Advantage+ shopping campaigns and Advantage+ app campaigns. It covers three objectives:

| Objective | Advantage+ name | Replaces |
|---|---|---|
| Sales | Advantage+ sales campaign | Advantage+ shopping campaign (ASC) |
| App promotion | Advantage+ app campaign | Advantage+ app campaign (AAC) |
| Leads | Advantage+ leads campaign | Manual leads campaigns |

Traffic, Engagement and Awareness campaigns are not part of it. Jon Loomer's guide to Advantage+ campaign creation notes that those objectives keep the older manual options, "at least for now".

## How the Advantage+ campaign setup changed in 2025 and 2026

Meta [extended the streamlined Advantage+ setup to sales and app campaigns on 29 May 2025](https://developers.facebook.com/blog/post/2025/06/03/advantage-plus-campaign-experience-for-sales-and-app/). At first only some advertisers got it, with a wider rollout promised "in the coming months". Advertisers no longer pick between an automated and a manual campaign at the start. Every Sales campaign begins with Advantage+ on, and you decide what to change.

Earlier, in February 2025, Meta had announced the same setup for leads campaigns. [Search Engine Land reported](https://searchengineland.com/meta-advantage-campaign-setup-leads-campaigns-451713) that early tests showed a 10% lower cost per qualified lead than campaigns without these AI features. Meta also said Advantage+ shopping campaigns grew 70% year over year in the fourth quarter.

The old ASC format is now being shut down. Meta's developer documentation gives this timeline:

| Marketing API version | What happens |
|---|---|
| v24.0 | New ASC campaigns with the automated shopping flag can no longer be created on v24.0 (v23.0 still allowed it) |
| v25.0 | Creating ASC or AAC campaigns returns an error on any API version; unmigrated legacy campaigns can only be migrated |
| v26.0 | All legacy ASC and AAC campaigns are blocked from edits, and campaigns that use the existing customer budget percentage are paused |

Meta's blog placed v24.0 in September or October 2025 and v25.0 in the first quarter of 2026. If you still run an old shopping campaign, rebuild it as an Advantage+ sales campaign now rather than waiting for it to pause.

![Comparison of Advantage+ shopping campaigns and Advantage+ sales campaigns: ad sets, ad limits, budget cap and audience control](/images/infographics/ig-meta-advantage-plus-campaigns-1.webp)

### Advantage+ shopping vs Advantage+ sales

Meta calls this a rename, but the format underneath is different. Jon Loomer describes Advantage+ sales as "essentially a manual Sales campaign with defaults kept".

| Feature | Advantage+ shopping (old) | Advantage+ sales (now) |
|---|---|---|
| Ad sets | One, built into the campaign | Unlimited |
| Ads | Up to 150 | Up to 50 per ad set (150 or more across several ad sets) |
| Existing customer budget cap | Yes | No, use a separate ad set |
| Audience inputs | Very little control | Audience controls plus suggestions |
| Custom audience exclusions | Limited | Yes, as a hard control |
| How you get it | Choose it at campaign creation | Keep three settings on in any Sales campaign |

Loomer adds that Meta discourages more than six ad sets, even though there is no hard limit.

## The three settings that keep a campaign Advantage+ on

The [Marketing API documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-campaigns.md) calls these the three automation levers. A read-only field called `advantage_state` checks them. If all three are enabled, the campaign reads `ADVANTAGE_PLUS_SALES`, `ADVANTAGE_PLUS_APP` or `ADVANTAGE_PLUS_LEADS`. If any one is off, it reads `DISABLED`. You cannot set this field yourself.

### 1. Advantage+ campaign budget

The budget sits at campaign level and Meta spreads it across your ad sets. Meta renamed Advantage campaign budget to Advantage+ campaign budget. The supported bid strategies are:

- `LOWEST_COST_WITHOUT_CAP` (no cap, which Meta recommends)
- `COST_CAP` (a cost per result goal)
- `LOWEST_COST_WITH_BID_CAP` (a bid cap)
- `LOWEST_COST_WITH_MIN_ROAS` (a minimum ROAS goal)

Loomer points out that with campaign budget on, the bid strategy and budget scheduling move to campaign level. If you switch to ad set budgets with more than one ad set, Advantage+ turns off. With a single ad set it behaves the same either way.

### 2. Advantage+ audience

At least one ad set must use Advantage+ audience. In the API that is `targeting_automation.advantage_audience = 1`. Meta's [Advantage+ audience reference](https://developers.facebook.com/docs/marketing-api/audiences/reference/targeting-expansion/advantage-audience/) says it builds "the broadest possible audience to search within".

### 3. Advantage+ placements

No placement targeting or exclusions on any ad set, so every placement is eligible. Account level placement exclusions are still allowed. Loomer found that most placement edits, such as limiting delivery to Android on Wi-Fi or excluding skippable videos, turn Advantage+ off.

## What you still control: audience controls vs suggestions

This is where most confusion sits. Advantage+ audience splits your targeting into two groups, and they behave very differently.

| Input | Type | What Meta does with it |
|---|---|---|
| Location | Control | Never goes outside it |
| Minimum age | Control | Never goes below it (you can set 18 to 25) |
| Language | Control | Never goes outside it |
| Custom audience exclusions | Control | Never shows ads to those people |
| Maximum age | Suggestion | May go beyond it |
| Gender | Suggestion | May go beyond it |
| Custom audiences and lookalikes | Suggestion | Looks there first, then goes broader |
| Detailed targeting | Suggestion | Looks there first, then goes broader |

Meta's documentation puts it plainly: "Non-negotiable business constraints are NOT expanded." Those constraints are location, minimum age, language and custom audience exclusions. With Advantage+ audience on, the minimum age can only be set between 18 and 25, and the maximum age is fixed at 65 as a hard limit.

Two practical results follow from this.

First, an exclusion only works when it sits under controls. Agency Linear Design warns that if you put past buyers in the suggestions area instead, you may pay to win back customers you already have.

Second, true remarketing is not possible here. A website visitor list added as a suggestion is used first, but once it runs out Meta moves on to new people. If you need ads shown only to a custom audience, you have to turn Advantage+ off for that ad set.

Meta has also changed exclusions this year. Ecommerce agency Common Thread Collective reports that Meta removed detailed targeting exclusions earlier in 2026 and launched exclusion only custom audiences on 10 August 2026. These audiences are locked to suppression at creation, cannot be used for targeting, and work with all campaign types, including Advantage+ campaigns.

## How to set up an Advantage+ sales campaign step by step

Here is a practical setup for an online store. The same flow works for Leads and App promotion with their own conversion events.

![Six steps to keep a Meta campaign Advantage+ on: objective, campaign budget, audience, placements, exclusions and final check](/images/infographics/ig-meta-advantage-plus-campaigns-2.webp)

1. **Fix tracking first.** Check that your Meta pixel and Conversions API both send purchase events. Our guide to [Meta's one-click Conversions API and pixel setup](/meta-one-click-conversions-api-pixel-setup/) walks through it. Every automated decision depends on this signal.
2. **Choose the Sales objective.** Ads Manager no longer asks you to choose automated or manual. Advantage+ is on by default.
3. **Set the campaign budget and bid strategy.** Keep Advantage+ campaign budget on. Start with no cap unless you have a firm cost or ROAS target from past data.
4. **Build the audience.** Set location, minimum age and language. Add your exclusions (recent buyers, employees, opted out contacts) as custom audience exclusions under controls. Add any suggestions you like, such as a lookalike or an interest.
5. **Leave placements on Advantage+.** Use account level exclusions for brand safety instead of ad set edits.
6. **Add varied creative.** Upload different angles: a product image, a lifestyle image, a short video, a demo. Each ad set can hold up to 50 ads. For video view campaigns, see how the [6-second ThruPlay option](/meta-6-second-thruplay-option/) changes what counts as a view.
7. **Review Advantage+ creative enhancements.** Turn on the ones that fit your brand and switch off any you would not approve by hand.
8. **Check the status before you publish.** If the campaign no longer shows Advantage+ on, one of the three settings has changed. Decide whether that was on purpose.

### How to cap spend on existing customers now

The old existing customer budget percentage is gone from new campaigns. Meta's API documentation gives a replacement: build two ad sets with the same creative. One ad set targets a custom audience of existing customers with relaxation turned off. The other excludes that audience. The budget stays at campaign level with Advantage+ campaign budget.

Here is how that looks in the API for the existing customer ad set:

```json
{
  "name": "Existing customers",
  "targeting": {
    "geo_locations": { "countries": ["IN"] },
    "custom_audiences": [{ "id": "<EXISTING_CUSTOMERS_AUDIENCE_ID>" }],
    "targeting_relaxation_types": { "custom_audience": 0 }
  }
}
```

The prospecting ad set then lists the same audience under `excluded_custom_audiences`. Jon Loomer reports that Meta's Help Center offers the same two options: one ad set that excludes existing customers (the same as a 0% cap), or two split ad sets, with an ad set spending limit if you want to keep a ceiling on the existing customer side.

A practical tip from Top Growth Marketing: give the existing customer ad set a small daily budget and exclude those people from the main ad set.

### Advantage+ campaign setup in the Marketing API

If you build campaigns through the API or a tool, the key fields are these. The `advantage_state_info` field is readable from v23.0 onward.

```json
{
  "campaign": {
    "objective": "OUTCOME_SALES",
    "daily_budget": 500000,
    "bid_strategy": "LOWEST_COST_WITHOUT_CAP"
  },
  "ad_set": {
    "targeting": {
      "geo_locations": { "countries": ["IN"] },
      "targeting_automation": { "advantage_audience": 1 }
    }
  }
}
```

Leave out any placement fields so Advantage+ placements apply, since that is the API default. To move an old ASC campaign, Meta offers two calls: `POST /{AD_CAMPAIGN_ID}/copies?migrate_to_advantage_plus=true` makes a new campaign, and `POST /{AD_CAMPAIGN_ID}?migrate_to_advantage_plus=true` keeps the same ID. Either way the campaign goes back into learning. ASC campaigns that use the existing customer budget percentage cannot be migrated through the API; duplicate them in Ads Manager instead. ASC campaigns with more than 50 ads in an ad set cannot be migrated either.

## Advantage+ creative: what Meta can change in your ads

Advantage+ creative is separate from the three campaign settings, but it often runs in the same campaigns. Meta's [Advantage+ creative documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/advantage-creative/get-started.md) lists each enhancement as a feature you opt in or out of. Some of the most visible ones:

| Enhancement | What it does |
|---|---|
| Image touch-ups | Crops and expands images to fit more placements |
| Image animation | Turns a static image into a short AI animation |
| Image background generation | Creates other AI backgrounds for product images |
| Text optimizations | Uses your text options as primary text, headline or description |
| Text translation | Translates ad copy |
| Translated voiceover | Adds an AI voiceover to video (English to Spanish only) |
| Inline comment | Shows a relevant comment under the ad |
| Product extensions | Shows catalog items next to your media |
| Video auto crop | Crops and expands video to fit placements |

Since Marketing API v22.0, the "standard enhancements" bundle is deprecated. You now opt in to each feature on its own. Meta also says ads with AI generated features must be created paused, previewed and then set active.

Creative variety matters more than volume. Linear Design explains that Meta's Andromeda retrieval system groups visually similar ads under one entity ID. Ten ads with the same product photo and different headlines count as one ad. So a few truly different concepts reach more people than many near copies. For ideas on native feeling assets for Reels and feed, see our [Instagram marketing guide for businesses](/instagram-marketing-guide-businesses/).

## Do Advantage+ campaigns perform better?

Meta's own figures are positive. Beyond the 12% and 10% results above, Meta shared in February 2025 that advertisers who followed Opportunity Score recommendations saw a 5% median drop in cost per result. CEO Mark Zuckerberg said on the third quarter 2025 earnings call that Meta's end to end AI ad tools, including Advantage+, had passed a $60 billion annual revenue run rate.

Independent data is more mixed. Linear Design cites a Confect study of 3,014 ecommerce advertisers in 73 countries, covering $834 million in spend during the 2025 Andromeda rollout. Average ROAS fell 7%, and the advertisers who had been doing best were hit hardest.

Agency split tests also vary. Top Growth Marketing published three tests where Advantage+ beat manual campaigns on ROAS by 12.4%, 16.3% and 63.2%. Those are single accounts, not a rule.

The fair reading: Advantage+ often lowers cost per result, but results differ by account. Treat Meta's figures and outside audits as two separate data points, and test against your own baseline.

### When to switch Advantage+ off

Linear Design lists cases where overriding Advantage+ audience can make sense:

- Special Ad Category campaigns (housing, employment, credit, social issues)
- Products with a strict age range
- True remarketing to one list only
- Discount campaigns where you must exclude existing customers to protect margin
- New accounts, very local campaigns, niche B2B or budgets under about $30 a day
- Lead campaigns where cheap leads do not turn into sales

Lead quality is the most common complaint. In a WordStream article, Brett McHale of Empiric Marketing describes a B2B client who got a flood of junk leads until the setting was removed.

## Common mistakes with Meta Advantage Plus campaigns

- **Exclusions placed under suggestions.** Past buyers or employees in the suggestions area can still see your ads. Put them under custom audience exclusions, or use an exclusion only audience.
- **Expecting strict remarketing.** Once a priority list is used up, Meta moves to new people. Run a separate manual ad set for anything that must stay narrow.
- **Uploading near copies.** Similar ads are grouped and compete with each other. Use different angles, formats and hooks.
- **Editing too early.** Big changes restart the learning phase. Jon Loomer notes that Meta's documentation still describes the exit point as about 50 optimization events in seven days, so give a new campaign a stable week before you judge it.
- **Running an old ASC campaign until it stops.** Legacy campaigns that use the existing customer budget percentage are paused at API v26.0. Rebuild them on your own schedule.
- **Switching to ad set budgets by accident.** With several ad sets, this turns Advantage+ off.
- **Judging only by in-platform ROAS.** Track blended results and new customer numbers too. Our guide to [social media KPIs every marketer should track](/social-media-kpis-every-marketer-should-track/) covers which ones matter.
- **Leaving every creative enhancement on without a look.** Check each preview, especially AI backgrounds, translations and voiceovers.

## Advantage+ launch checklist

Use this before every new Advantage+ campaign:

- Pixel and Conversions API both send the main conversion event
- Objective is Sales, App promotion or Leads
- Advantage+ campaign budget is on, with a bid strategy you chose on purpose
- Location, minimum age and language are set under controls
- Existing customers, employees and opted out contacts are excluded under controls
- Existing customer spend is handled with a separate ad set if you need a limit
- Placements are left on Advantage+, with brand safety set at account level
- At least a few truly different creative concepts are loaded
- Each Advantage+ creative enhancement has been previewed
- The campaign shows Advantage+ on, or you know why it does not
- A small manual campaign runs alongside as a baseline
- You will not make major edits for the first seven days

For the wider picture on what works on the platform, read [Facebook marketing in 2026: what's working now](/facebook-marketing-2026-whats-working/). If you run app campaigns, Meta's newer [28-day value optimization for Android app ads](/meta-28-day-value-optimization/) is also worth a look.

## FAQ about Meta Advantage Plus campaigns

### What is an Advantage+ campaign on Meta?

It is a Sales, App promotion or Leads campaign where Meta's AI manages budget, audience and placements. A campaign is Advantage+ on when Advantage+ campaign budget, Advantage+ audience in at least one ad set and Advantage+ placements in all ad sets are enabled.

### Is Advantage+ shopping the same as Advantage+ sales?

Meta presents Advantage+ sales as the new name, but the format changed. Advantage+ sales allows unlimited ad sets, up to 50 ads per ad set, audience controls and suggestions, and it has no existing customer budget cap. The old shopping campaign had one ad set and up to 150 ads.

### Can you still target an audience with Advantage+?

Partly. Location, minimum age, language and custom audience exclusions are hard controls Meta always respects. Maximum age, gender, custom audiences, lookalikes and detailed targeting are suggestions that Meta can go beyond.

### How do you limit spend on existing customers in Advantage+ sales?

Build two ad sets with the same creative: one for existing customers with relaxation off, and one that excludes them. Keep the budget at campaign level, and add an ad set spending limit if you want a ceiling on existing customer spend.

### Does changing a setting turn Advantage+ off?

Yes, if it affects one of the three settings. Switching to ad set budgets with several ad sets, restricting the audience and unticking suggestions, or editing most placements will turn it off. The campaign still runs; it just no longer counts as Advantage+.

### Are Advantage+ campaigns worth it for small budgets?

Sometimes. Meta reports lower cost per result in its tests, but an independent study found average ROAS fell 7% during the 2025 Andromeda rollout. Linear Design suggests detailed targeting can still make sense for budgets under about $30 a day, new accounts and niche B2B.
