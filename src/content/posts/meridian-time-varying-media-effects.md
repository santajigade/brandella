---
title: "Meridian Time-Varying Media Effects: What Google's MMM Adds"
slug: "meridian-time-varying-media-effects"
date: "2026-12-22T20:06:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media-analytics"
tags: ["Meridian", "marketing mix modeling", "Google Ads", "budget optimization", "measurement"]
description: "Meridian time-varying media effects let Google's open source MMM split a channel's ROI at dates you choose. How changepoints work and when to use them."
focusKeyword: "meridian time-varying media effects"
takeaways:
  - "Meridian 2.3.0 lets analysts set changepoints, dates where a paid channel's effect can step up or down."
  - "Google's docs say to use them only for known, substantial events affecting more than about 50% of a channel's spend."
  - "A new multi-model optimizer plans one budget across several fitted models, but it rejects models with changepoints."
  - "Fixes to the optimizer and Scenario Planner can change budget outputs, so rerun recent plans after upgrading."
image: "/images/covers/meridian-time-varying-media-effects.webp"
imageAlt: "Meridian time-varying media effects in Google's marketing mix model"
format: "md"
---

Google's open source marketing mix model can now tell that a channel worked differently before and after a big change. Meridian time-varying media effects arrived with version 2.3.0 in December 2026, and Google's documentation for them was last updated on December 15.

Until now, Meridian gave each paid channel one effect for the whole modeling window. If you rebuilt your YouTube creative or changed bidding halfway through, the model blended the before and after into one average. The new feature lets an analyst mark the date and get a separate estimate for each side.

## What changed in Meridian, and when?

[PPC Land reports](https://ppc.land/googles-ad-budget-model-can-now-tell-last-years-tv-from-this-years/) that the 2.3.0 changelog entry is dated December 15, 2026, that the package reached PyPI on December 16, and that a Google developer blog post by Jeff Li followed on December 18. That post, as PPC Land quotes it, opens: "Meridian v2.3.0 introduces time-varying media effects and combining models for budget optimization."

The release has two headline features. The first is changepoints for paid channels. The second is a multi-model budget optimizer that plans one budget across several separately fitted models, for example one per country.

Meridian has grown fast. Google's [Accelerate announcement on Meridian](https://business.google.com/us/accelerate/announcements/meridian-updates/) says the free tool passed one million downloads 18 months after its debut, and listed time-varying media effects on its future roadmap. That item has now shipped.

## How do Meridian time-varying media effects work?

### The basic idea

Google's [introduction to time-varying media effects](https://developers.google.com/meridian/docs/advanced-modeling/time-varying-media-effects) defines changepoints as dates where you expect a channel's media effect to change. Each date splits that channel's timeline into intervals, and Meridian estimates a coefficient for each interval. One changepoint gives two intervals.

The effect steps up or down at each date and stays flat in between. "Meridian doesn't model smooth time-varying media coefficients," the docs say, so gradual change is approximated by steps. Saturation and lag settings stay the same in every period, and you pick the dates yourself; the model does not find them.

Intervals also share information. "Unless the data supports a difference, Meridian keeps interval coefficients close to each other," Google writes, which guards against reading noise as a real shift.

### Which channels qualify

Only paid media channels, with or without reach and frequency data, can take changepoints. Organic media and non-media factors such as price cannot. The [configuration guide](https://developers.google.com/meridian/docs/advanced-modeling/time-varying-configure) says each date must match a time period in your data, and an event that falls between two weekly periods should use the nearest one.

### What you see in the results

The [results and optimization guide](https://developers.google.com/meridian/docs/advanced-modeling/time-varying-results-and-optimization) adds an ROI over time chart to the report, one panel per channel with changepoints, showing each interval's ROI as a flat line with a shaded credible band.

<figure class="src-visual"><img src="/images/source/meridian-time-varying-media-effects-1.webp" alt="Meridian ROI by changepoint interval plot for a TV channel with credible bands"><figcaption>Meridian's ROI by interval plot for TV, one changepoint. Image: <a href="https://developers.google.com/meridian/docs/advanced-modeling/time-varying-results-and-optimization" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

Google says to read the coefficient shift, a ratio between intervals. A shift concentrated near 1 means little evidence of change, so the changepoint can go. A range entirely above or below 1 means the effect very likely rose or fell.

## When a changepoint makes sense

Google's own example is close to home for search advertisers. The docs cite the August 2026 Google Ads change to target-based bid strategies, the one we explained in [what happened on August 17 to campaigns beating target CPA](/google-ads-bidding-change-target-cpa/), and suggest a changepoint at the rollout date "if a substantial share of the channel's spend was affected."

Other good reasons, per the docs, are a major creative overhaul, a structural shift in targeting, campaign structure or bidding, and a big platform algorithm update. The [recommendations page](https://developers.google.com/meridian/docs/advanced-modeling/time-varying-recommendations) adds rules of thumb:

- Tie every changepoint to a known business event.
- Use one when the change hits more than about 50% of that channel's spend.
- Prioritise channels with more than 5% of total media spend.
- For weekly data, keep intervals to at least a quarter, or 13 weeks.
- Start with one or two changepoints on key channels, away from the start and end of the window.
- Test the result by shifting dates by one or two periods.

Google is just as clear about when not to bother. A yearly seasonal peak is a baseline effect, better handled with knots or controls. Routine bid tweaks, audience changes and ad rotation do not count. Nor does a budget change: "A change in a channel's spend doesn't mean its media coefficient changed." The docs also warn that changepoints "can hinder model convergence, so use them sparingly."

## Budget planning, the multi-model optimizer and the catches

Meridian's budget optimizer now asks which interval's effect to use. The default, Latest, applies each channel's most recent effect, which Google suggests for planning future budgets. History uses each period's own effect, for reviewing past spend, and Interval applies the effect from one chosen period.

The multi-model optimizer works differently. PPC Land, quoting Google's model combination guide, says it moves money between channels and then gives each model its historical share of each channel's spend: "The optimization doesn't move budget between models directly." Results are mean values without credible intervals. The models must share time periods, outcome type and currency.

The two new features do not work together yet. PPC Land quotes the guide: "MultiModelBudgetOptimizer raises an error for a model that has changepoints." Google's recommendations page also lists the Scenario Planner's budget optimization and full funnel MMM among tools that do not support changepoint models.

## Fixes that can change your numbers

The release fixes bugs that can change numbers you already shared. PPC Land reports from the changelog that optimizer rounding could move spend toward channels with lower marginal ROI, that target ROI plans could return a zero budget when the target was unreachable, and that Scenario Planner data exported with versions 2.2.1 and 2.2.2 must be regenerated. If your MMM output feeds decisions such as [Demand Gen budget changes](/demand-gen-guidance-panel-budgets/) or [value based bidding targets](/value-based-bidding-google-ads-explained/), check those plans again.

## A quick decision guide for your team

| Your situation | What Google's docs point to |
|---|---|
| A bidding change hit most of a big channel's spend | Add one changepoint at the rollout date |
| Spend on a channel doubled, nothing else changed | No changepoint; Meridian already handles spend |
| Holiday peaks every year | Knots or control variables, not changepoints |
| One budget across country models | Multi-model optimizer, without changepoints for now |
| Plans built on 2.2.1 or 2.2.2 Scenario Planner exports | Upgrade, regenerate and compare |

This table is our summary of Google's guidance, not an official checklist. If your MMM runs through an agency or vendor, ask whether they are on 2.3.0 and how they chose any changepoint dates.
