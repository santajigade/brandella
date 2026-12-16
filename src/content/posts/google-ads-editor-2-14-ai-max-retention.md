---
title: "Google Ads Editor 2.14: AI Max Default and Retention Bidding"
slug: "google-ads-editor-2-14-ai-max-retention"
date: "2026-11-13T06:44:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads Editor", "AI Max", "customer retention", "Demand Gen", "Google Ads"]
description: "Google Ads Editor 2.14 turns AI Max on by default for new Search campaigns and adds retention and loyalty bidding. What changed and what to check now."
focusKeyword: "google ads editor 2.14"
takeaways:
  - "Google Ads Editor 2.14 enables AI Max, text asset automation and Final URL expansion by default on every new Search campaign."
  - "Accounts without a conversion tracking parent can now edit new customer acquisition, retention and loyalty retention settings in Editor."
  - "A new retention only bid option, Only bid for lapsed customers, lets a campaign focus spend on bringing back lapsed customers."
  - "Account and stats downloads now run in the background, but choosing replace local data discards any unposted local edits."
  - "The Local Inventory Ads setting is now permanently enabled for Shopping campaigns and can no longer be turned off."
image: "/images/covers/google-ads-editor-2-14-ai-max-retention.webp"
imageAlt: "Google Ads Editor 2.14 new features"
format: "md"
---

Google Ads Editor 2.14 changes what a brand new Search campaign looks like the moment you create it. The [official 2.14 release notes](https://support.google.com/google-ads/editor/answer/18835571) say AI Max, text asset automation and Final URL expansion are now enabled by default for every new Search campaign built in Editor.

That is the headline, but not the whole release. [Search Engine Roundtable flagged it](https://www.seroundtable.com/recap-11-12-2026-42521.html) on November 12, 2026 as 10 new features, covering retention bidding, budget caps, background downloads, Demand Gen assets and one Shopping setting you can no longer switch off. The easiest way to see what matters is to put each one next to how Editor behaved before.

![Google Ads Editor 2.14 changes compared with earlier versions](/images/infographics/ig-google-ads-editor-2-14-ai-max-retention-1.webp)

## New Search campaigns: before and after Google Ads Editor 2.14

Before this version, a Search campaign you created in Editor did not start with these three features switched on. Now it does. In broad terms, they let Google reach more searches, adjust your ad text and send people to a page on your site other than the final URL you set.

That can find new traffic. It also changes which queries you pay for and where people land, and it applies to every campaign in a bulk upload unless you change it. A team that pastes 40 campaigns from a spreadsheet gets 40 campaigns with AI Max on.

Defaults matter because many accounts never touch them. If you want to see what AI Max actually brings in, the new [search term matchtype ValueTrack parameter](/search-term-matchtype-valuetrack-ai-max/) lets you separate those clicks in your own reports.

## Customer goals: now editable in Editor

Editor 2.14 lets you edit account level new customer acquisition (NCA), retention and loyalty retention settings. The catch is the account type. This works for accounts without a conversion tracking parent (CTP); in CTP accounts the settings stay read only.

In practice you can now manage values for new customers, values for lapsed customers, high value customer values and loyalty value multipliers at account and campaign level, plus the user lists that define each customer tier.

The new piece is a retention only bid option called "Only bid for lapsed customers". Instead of spreading spend across everyone, a campaign can focus on bringing back people who have stopped buying. That is most relevant to ecommerce and subscription brands. If you bid on value, our guide to [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) explains how those customer values feed into bids.

## Downloads and budgets: blocking before, background now

Downloading a large account used to stop you working until it finished. Version 2.14 adds a "Fetch full account data" option that runs in the background. When it finishes, you choose between replace local data, which discards local edits, and refresh in place, which keeps them.

Pick the wrong one with unposted edits and they are gone. That is the one new risk in an otherwise welcome change.

Performance statistics also download in the background now, and the stats columns use the latest definitions. Editor also supports channel prioritization and budget caps. The release notes list both as supported without describing them, so check the settings panel in your own account before relying on them.

## Demand Gen and Shopping: one addition, one removal

Demand Gen gains two asset options in Editor: "Animated images" for image ads and "Overlay on videos" for video ads. Both are automated creative changes, so review them the way you would any other. Our [Demand Gen campaigns guide](/demand-gen-campaigns-explained/) covers how these campaigns work.

Shopping loses a choice. The Local Inventory Ads setting used to be something you could turn off; it is now permanently enabled. If you sell only online, check that your feed and store settings match how you want local inventory to show.

## Which settings to keep, change or test

Most Editor releases catch up with the web interface. This one changes how new campaigns behave from day one, so it is worth a decision per situation rather than a blanket rule. The table below is Brandella's recommendation, not official Google guidance.

![Checklist for advertisers after updating to Google Ads Editor 2.14](/images/infographics/ig-google-ads-editor-2-14-ai-max-retention-2.webp)

| Your situation | What to do in Editor 2.14 |
|---|---|
| You build Search campaigns from templates or spreadsheets | Update the template so it states the AI Max, text asset automation and Final URL expansion settings you want |
| You want tight control of queries and landing pages | Turn the three defaults off before posting, or add URL exclusions for pages that should never get ad traffic |
| You want broader matching on some campaigns | Keep the defaults on there only, and split AI Max clicks out in reports |
| You have a clear list of lapsed customers | Test "Only bid for lapsed customers" on one product line and compare it with your usual setup |
| You are unsure which campaign type to test retention in | Read our comparison of [Search vs Performance Max](/search-campaign-vs-performance-max/) first |
| A background download finishes while you have unposted edits | Choose refresh in place, not replace local data |
| Your account uses a conversion tracking parent | Expect the customer goal settings to stay read only in Editor |
| You sell only online and run Shopping | Check feed and store settings, since Local Inventory Ads can no longer be turned off |

Before any of this, install 2.14 and have the team skim Google's [list of new features](https://support.google.com/google-ads/editor/answer/10956737?hl=en) so nobody is surprised by a campaign that launches with AI Max on.
