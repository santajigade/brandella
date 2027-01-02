---
title: "Threads Ads: How to Set Up and Test Your First Campaign"
slug: "threads-ads-global-expansion-test-budget-2026"
date: "2026-07-17T14:02:18"
updated: "2027-01-02T12:55:00+05:30"
author: "santajigade"
categories: ["meta-ads", "paid-media"]
primaryCategory: "paid-media"
description: "Threads ads guide: account setup, placement rules, creative specs from Meta's docs, a worked 14 day test budget plan and how to read the results."
focusKeyword: "Threads ads"
takeaways:
  - "Threads ads can't run alone: Meta's documentation says the Instagram feed must be selected as well, so a test compares two placement mixes."
  - "You need a Threads profile linked to your Instagram account, and Page details don't show on the Threads ad itself."
  - "Captions allow up to 1,000 characters, Meta recommends 80 to 160, and hashtags and URLs aren't supported in the caption."
  - "Images and videos can run from 1.91:1 to 9:16, but anything taller than 4:5 is cropped to 4:5 and carousel cards to 1:1."
  - "Judge a test with the publisher platform and placement breakdowns, because the Threads rows are hidden inside the campaign total."
image: "/wp-content/uploads/2026/07/Threads-ads.webp"
imageAlt: "Threads ads"
words: 2218
views: 124
kind: "guide"
format: "md"
---

Threads ads are paid posts that Meta shows in the Threads feed, bought through the same Ads Manager and Marketing API you already use for Facebook and Instagram. You can't buy Threads on its own, though. Meta's [Threads ads documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/threads-ads/creation) says the Instagram feed must be selected too, so every Threads campaign is really an Instagram campaign with one more placement.

That rule shapes how you test. This guide covers what has to be in place before your first campaign, the placement and creative rules from Meta's developer docs, a worked 14 day test plan with example numbers, and how to read the results without letting Instagram's performance hide what Threads is doing.

## How Threads ads reached every user

Meta rolled ads out in stages. In May 2025 it announced [Marketing API support for ads in Threads](https://developers.facebook.com/blog/post/2025/05/19/introducing-ads-in-threads/), starting with single image ads and three objectives: Reach, Traffic and Website Conversions. At the time Threads had "over 350 million monthly active users", and Meta said it was keeping the volume of ads "intentionally low".

Video ads and static carousels followed in October 2025, when Meta [added new formats and optimization for Threads ads](https://developers.facebook.com/blog/post/2025/10/28/new-formats-and-optimization-for-ads-in-threads) and gave the user count as "over 400 million monthly active users".

Then came the global step. According to [Search Engine Land's report on the expansion](https://searchengineland.com/meta-expands-threads-ads-to-all-users-globally-467786), Meta announced on January 21, 2026 that Threads ads would expand to all users worldwide, with the rollout beginning the following week. Search Engine Land also noted that Mark Zuckerberg has called Threads a potential "next big hit", with ambitions to reach a billion users.

| Date | What changed | Source |
|---|---|---|
| May 19, 2025 | Marketing API support for Threads ads; single image; Reach, Traffic and Website Conversions objectives | Meta for Developers blog |
| October 28, 2025 | Video ads and 1:1 static carousels; campaigns that include the placement deliver to the Threads feed automatically | Meta for Developers blog |
| January 21, 2026 | Global expansion to all Threads users announced, rollout from the following week | Search Engine Land |
| January 29, 2026 | Cut off date in Meta's docs: Threads accounts created after it must be added to a Business Portfolio by hand | Meta Threads ads documentation |

## What you need before your first Threads ads campaign

Most of the setup is already done if you run Instagram ads. There are a few Threads specific gaps to close first.

**A Threads profile.** Meta's May 2025 announcement says advertisers must have a Threads profile. Set it up properly, with a real bio and a few posts, before any paid post appears.

**Three linked IDs.** To create a Threads ad through the Marketing API you need your Instagram account ID, your Threads account ID and your Facebook Page ID. One detail catches people out: your Page information doesn't appear on the Threads ad, so don't count on Page branding to identify you there.

**The account in your Business Portfolio.** Meta's docs say Threads accounts created before January 29, 2026 and linked to Instagram were added to the Business Portfolio automatically. Accounts created after that date have to be added manually. If your Threads account is new and doesn't show up when you build the ad, check this first.

**Tracking that works across placements.** Threads uses the same pixel and conversion setup as the rest of Meta, so any gap in your tracking spreads to Threads too. Our guide to [Meta's one click Conversions API setup](/meta-one-click-conversions-api-pixel-setup/) covers the server side half. It also helps to tag the landing URLs of your test ads with consistent [UTM parameters](/utm-parameters-explained/), so your analytics tool can tell the two test cells apart.

## Placement rules: Threads always comes with Instagram

This is the rule that matters most when you plan a test. The documentation puts it plainly: "Standalone Threads feed campaigns are not supported at this time. At minimum, Instagram feed must also be selected."

In the Marketing API, the placement is called `threads_stream` and sits under Feeds. A valid targeting spec for a manual placement looks like this:

```json
{
  "publisher_platforms": ["instagram", "threads"],
  "instagram_positions": ["stream"],
  "threads_positions": ["threads_stream"]
}
```

In Ads Manager, the same thing means ticking the Threads feed in manual placements alongside the Instagram feed. You can add other placements too, but for a clean test keep the mix small.

There's a second rule that affects accounts already spending money. Meta's October 2025 post says existing and new campaigns automatically deliver to the Threads feed if that placement is included. If you use Advantage+ placements, some of your budget may already be going to Threads. Before you build anything new, open a recent campaign, break it down by placement and look for Threads rows.

Campaign objectives have also widened since launch. The current documentation lists `OUTCOME_AWARENESS`, `OUTCOME_TRAFFIC`, `OUTCOME_ENGAGEMENT` and `OUTCOME_SALES`. Standard targeting works, and so do custom audiences and lookalikes. If you're not sure how Advantage+ campaigns choose placements, our [Meta Advantage Plus campaigns guide](/meta-advantage-plus-campaigns/) explains the setup.

## Creative specs for Threads ads

Threads supports three creative types: image, video and image carousel. The specs below come from Meta's Threads ads documentation and its two developer blog posts.

| Element | Meta's rule | What to do with it |
|---|---|---|
| Image and video ratio | 1.91:1 to 9:16 accepted | Design at 4:5 or shorter so nothing gets cut |
| Tall creative | Anything taller than 4:5 is cropped to 4:5 | Keep text and logos away from the top and bottom of 9:16 assets |
| Carousel cards | Cropped to 1:1 | Make every card square from the start |
| Image width | At least 500 px | Export at full resolution, not a resized thumbnail |
| Caption length | Up to 1,000 characters, 80 to 160 recommended | Write one or two short sentences |
| Hashtags and URLs | Not supported in the caption | Put the link in the ad's destination, not in the text |
| Ad preview | Supported | Preview every ad in the Threads placement before it goes live |

The crop rules have moved over time. In May 2025 Meta said single images could run from 16:9 to 9:16, with taller images masked to 1:1. The October 2025 update raised the maximum height to 4:5. If you saved specs from an early 2025 article, check them against the current documentation.

![Threads ads by the numbers: over 400 million monthly active users in October 2025, a 1,000 character caption limit, 80 to 160 recommended caption characters and a 500 px minimum image width](/images/infographics/ig-threads-ads-global-expansion-test-budget-2026-2.webp)

### Writing for a text first feed

Threads is a conversation feed, and the old version of this guide made a point that still holds: creative that reads like an organic thread usually fits better than a polished ad unit. The caption limit backs this up. With 80 to 160 characters recommended and no hashtags allowed, there's no room for a slogan plus three hashtags plus a link.

A practical way in is to look at your best organic Threads posts and reuse their opening lines as ad captions. Pair them with a simple image or a short video, and keep the words on the image itself to a minimum, since the caption is already doing the talking. If you also run organic Instagram, our [Instagram marketing guide for businesses](/instagram-marketing-guide-businesses/) covers how to plan content across both apps.

### Brand safety and comments

Two controls differ from Instagram. Meta's May 2025 post says brand safety controls, including an inventory filter, are available for the Threads feed. The same post says third party comment moderation tools are not supported on Threads ads. If your team moderates Instagram comments through an outside tool, plan to check replies on Threads ads by hand.

## A worked test budget plan

Because Threads can't run alone, the cleanest test compares two ad sets with the same audience, creative and budget. One runs on the Instagram feed only. The other runs on the Instagram feed plus the Threads feed. The difference between them tells you what adding Threads does.

The numbers below are an example we made up to show the method. They aren't benchmarks, and your budget should match what your account normally spends.

| Setting | Ad set A: control | Ad set B: test |
|---|---|---|
| Placements | Instagram feed | Instagram feed + Threads feed |
| Objective | Traffic | Traffic |
| Audience | Same saved audience | Same saved audience |
| Creative | Same 4:5 image, same 120 character caption | Same 4:5 image, same 120 character caption |
| Daily budget | $50 | $50 |
| Length | 14 days | 14 days |
| Total spend | $700 | $700 |

Why these choices:

- Equal budgets: if ad set B gets more money, it will look better for reasons that have nothing to do with Threads.
- One creative: both ad sets show the same ad, so the placement is the only thing that changes. Meta lets you preview the ad in the Threads placement, so check that the crop looks right before launch.
- Fourteen days: the old version of this guide recommended at least one to two weeks, and Meta's own note that it keeps ad volume on Threads intentionally low is a good reason. Lower volume means results build more slowly, so a slow first week is expected.
- A caption inside the recommended range: 120 characters sits in the middle of Meta's 80 to 160 guidance and leaves the test about placement, not copy length.

Don't pause or edit either ad set during the 14 days. Every mid test change muddies the comparison.

![A Threads ads test in 6 steps: link a Threads profile, pick an objective, duplicate an Instagram feed ad set and add the Threads feed, write a short caption, run equal budgets for 14 days, then break results down by platform and placement](/images/infographics/ig-threads-ads-global-expansion-test-budget-2026-1.webp)

## Reading the results with breakdowns

The campaign total won't tell you much, because ad set B mixes Instagram and Threads delivery. You need the breakdowns. In the Marketing API, Meta's May 2025 post lists `publisher_platform` and `platform_position` as the insights breakdowns for Threads. In Ads Manager, add the platform and placement breakdowns to your report.

Work through the numbers in this order:

1. **Check delivery.** How much of ad set B's spend went to `threads_stream`? If it's a tiny share, you don't have enough Threads data yet to judge anything.
2. **Compare the ad sets.** Set cost per result for ad set B against ad set A. This is the real question: did adding Threads make the ad set cheaper or dearer per result?
3. **Compare the rows inside ad set B.** Look at cost per result, click through rate and cost per thousand impressions for the Threads rows against the Instagram rows. Compare against the same objective only, not your account average.
4. **Check downstream quality.** Clicks from Threads are worth little if those visitors leave at once. Use your UTM tagged landing pages to compare engagement and conversions in analytics.

Our guide to [social media KPIs](/social-media-kpis-every-marketer-should-track/) explains which metrics suit which objective if you need a refresher.

Here's a simple way to turn the readout into a decision. The thresholds are our own suggestion for the example test, not Meta guidance:

| What you see after 14 days | What it suggests | Next step |
|---|---|---|
| Ad set B's cost per result is equal to or lower than ad set A's | Threads adds reach without raising cost | Keep the Threads feed on and move a modest share of Instagram test budget into it |
| Ad set B costs a little more, but Threads visitors convert well in analytics | Threads may bring different, useful traffic | Run a second 14 day test with creative written for Threads |
| Ad set B costs clearly more and Threads visitors leave quickly | The placement doesn't suit this offer yet | Turn the Threads feed off for this campaign and test again with a different objective |
| Threads got very little delivery | Not enough data | Extend the test before deciding |

The old version of this guide gave a piece of advice that still makes sense: if Threads looks promising, shift part of your existing Instagram test budget rather than adding entirely new spend. Your overall Meta budget stays stable while you learn more.

## Common mistakes with Threads ads

**Treating Threads as a copy of Instagram.** A polished Instagram ad with a long caption and hashtags breaks the caption rules and usually looks out of place in a text feed.

**Building 9:16 assets without checking the crop.** Anything taller than 4:5 is cut to 4:5 on Threads. Text at the top or bottom of a Stories style asset can disappear.

**Trying to isolate Threads with a standalone campaign.** It isn't supported. Use the paired ad set design above.

**Forgetting ads may already be running.** If Threads is included in your placements, some spend may already be there. Check the placement breakdown before calling Threads untested.

**Judging too early.** With delivery kept intentionally low, the first few days are noisy. Decide on the full test window.

**Assuming Page branding shows.** Meta's docs say Page information doesn't appear on Threads ads. Make sure your Threads profile is clearly your brand before you launch.

## FAQ about Threads ads

### Can I run a Threads only ad campaign?

No. Meta's documentation says standalone Threads feed campaigns aren't supported, and the Instagram feed must also be selected.

### Do I need a Threads account to run Threads ads?

Yes. Meta says advertisers must have a Threads profile, and building an ad through the API needs your Threads account ID along with your Instagram account ID and Page ID.

### Can I use hashtags or links in a Threads ad caption?

No. The documentation says hashtags and URLs aren't supported in the caption. The link goes in the ad's destination instead.

### Are my Meta ads already showing on Threads?

They might be. Meta said in October 2025 that existing and new campaigns deliver to the Threads feed automatically when the placement is included, so check the platform and placement breakdown in Ads Manager.
