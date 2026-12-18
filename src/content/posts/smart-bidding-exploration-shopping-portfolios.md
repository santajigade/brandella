---
title: "Smart Bidding Exploration Hits Shopping Portfolios Jan 18"
slug: "smart-bidding-exploration-shopping-portfolios"
date: "2026-12-18T06:47:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Smart Bidding Exploration", "Target ROAS", "Shopping campaigns", "Portfolio bid strategies", "Google Ads"]
description: "From January 18, 2027, Smart Bidding Exploration settings in portfolio bid strategies will also apply to Shopping campaigns. Who is affected and how to opt out."
focusKeyword: "smart bidding exploration"
takeaways:
  - "Google is emailing advertisers that portfolio Smart Bidding Exploration settings, including ROAS tolerance, will apply to Shopping campaigns from January 18, 2027."
  - "Only accounts with a portfolio already using exploration are affected. Shopping campaigns on campaign level bid strategies are not."
  - "Affected Shopping campaigns may see traffic, costs and conversions change, and ROAS may fall below the portfolio target."
  - "To opt out before January 18, move Shopping campaigns to another bid strategy or turn exploration off in the portfolio settings."
image: "/images/covers/smart-bidding-exploration-shopping-portfolios.webp"
imageAlt: "Smart Bidding Exploration settings applying to Shopping campaigns in portfolios"
format: "md"
---

Google Ads is changing how Smart Bidding Exploration behaves inside portfolio bid strategies. From January 18, 2027, Shopping campaigns that sit in a portfolio with exploration switched on will start following that portfolio's exploration settings, including its ROAS tolerance. Today those settings only touch the portfolio's Search campaigns.

Google announced the change by email to advertisers. [PPC News Feed reported it on December 17](https://ppcnewsfeed.com/ppc-news/2026-12/smart-bidding-exploration-to-affect-shopping-campaigns-2027/), and [Ecommerce Paradise](https://ecommerceparadise.com/smart-bidding-exploration-shopping-portfolios/) notes that the email was shared on LinkedIn by Hana Kobzová. Google's help pages had not been updated with the date when we checked them, so read what follows as the email's terms plus the current documentation.

## What changes on January 18?

The change only reaches accounts that already have at least one portfolio bid strategy using Smart Bidding Exploration. If a Shopping campaign in that portfolio has been bidding to the plain portfolio target, from January 18 it will bid to the lowered target that the tolerance creates.

The email gives the same worked example Google uses in its help pages. A portfolio with a 200% target ROAS and a 10% tolerance has an effective target of 180%. After January 18 that 180% applies to both the Search and the Shopping campaigns in the portfolio. The chart below shows the example.

<figure class="src-visual"><img src="/images/charts/chart-smart-bidding-exploration-shopping-portfolios-1.webp" alt="Bar chart of Google example: 200% portfolio target ROAS becomes an effective 180% with a 10% tolerance"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18743168?hl=en" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

Google warns that this may change traffic, costs and conversions for the affected Shopping campaigns, and that their ROAS may come in below the portfolio target. Shopping campaigns on standard bid strategies, set at the campaign level, are not affected. If you want to opt out, the email gives two routes before January 18: move the Shopping campaigns to a different bid strategy, or disable exploration in the portfolio settings.

This is a reversal of the current rule. Google's [setup page](https://support.google.com/google-ads/answer/16294612?hl=en) still says portfolio level exploration is "strictly applicable to Search campaigns", and the [how it works page](https://support.google.com/google-ads/answer/18743168?hl=en) says moving a Shopping or Performance Max campaign into a portfolio automatically switches exploration off for it. Both pages may change once the new rule is live. The reports of the email only mention Shopping campaigns, not Performance Max.

## How does Smart Bidding Exploration work today?

Smart Bidding Exploration is a setting on Target ROAS bidding. It lets the bidder accept a lower return on some auctions so it can pick up searches a strict target would have skipped. Google says it captures long tail queries and "doesn't expand your broad match keywords or target outer limits."

![Smart Bidding Exploration today compared with the portfolio rules from January 18, 2027](/images/infographics/ig-smart-bidding-exploration-shopping-portfolios-1.webp)

### The tolerance and how fast it settles

You choose a ROAS tolerance between 5% and 30%. Google expects actual ROAS to land within about 15% of the effective target over one to two conversion cycles. Its [FAQ](https://support.google.com/google-ads/answer/16294223) says there is no learning period, though structural changes can show "Learning" for up to 7 days. It recommends running exploration for at least 6 weeks and waiting for at least 50 conversions before you judge ROAS.

### Where it runs

Exploration works in Search, Shopping and Performance Max campaigns, with or without a Merchant Center feed. A Performance Max campaign without a feed only explores on Search traffic, and one with a feed uses a single toggle for both Search and Shopping traffic. It is not available with Maximize conversion value, and it pauses if a campaign becomes limited by budget. It works with shared budgets and with portfolios at manager account level, and turning it on for a portfolio applies it to every campaign in that portfolio, which is why the January change has a wide reach.

Google's how it works page also says exploration is compatible with AI Max for Search and Shopping campaigns. For standard Shopping and retail Performance Max with a feed, Google says exploration is not compatible with Search Ads 360 and has to be managed directly in Google Ads.

### What Google tells you not to do

The FAQ advises against using exploration for keyword mining, against combining it with CPC bid limits, and against raising your ROAS target by around 10% at the same time as you switch it on. If you also run AI Max, Google's order is AI Max first, let it settle, then add exploration. Most of a campaign's traffic should come from broad targeting such as broad match, dynamic Search ads or AI Max for Search. If you are still choosing a bidding approach for a small account, our piece on [Smart Bidding for low volume lead gen](/smart-bidding-low-volume-lead-gen/) covers the conversion volume side.

## Keep it on, or move Shopping out? A decision table

If you would rather control exploration campaign by campaign, Google's setup path is short: open the campaign, select Settings, open "Smart Bidding exploration", tick "Allow Smart Bidding to explore new traffic", set the ROAS tolerance and save. Unticking the box turns it off again.

Before January 18, list every portfolio in your accounts that has exploration switched on, then check which Shopping campaigns sit inside each one. Every change you make shows up in change history, so note the date in your reporting too. The table below is Brandella's suggestion for what to do with each case, not Google guidance.

| Your situation | What we would do |
|---|---|
| Shopping campaign in a portfolio, margins thin, ROAS target already tight | Move it to its own campaign level Target ROAS before January 18 so the tolerance does not lower its target |
| Shopping campaign in a portfolio, you want more volume and can live with up to the tolerance below target | Leave it in and watch it for at least 6 weeks and 50 conversions before judging |
| Portfolio mixing Search and Shopping campaigns with very different margins | Split them into separate portfolios so each group gets its own target and tolerance |
| Portfolio where exploration only helped Search | Turn exploration off in the portfolio settings before January 18 |
| Shopping campaigns on campaign level bid strategies | Nothing changes on January 18 |
| Budget limited Shopping campaigns | Fix the budget first, since exploration pauses when a budget limit is hit |

Retailers who also run [AI Max](/ai-max-updates-filters-final-url-suffix/) on Search should check the portfolio as a whole, because both features change which queries win auctions. If you are weighing where Shopping budget belongs at all, our comparison of [Search campaigns and Performance Max](/search-campaign-vs-performance-max/) is a useful starting point.
