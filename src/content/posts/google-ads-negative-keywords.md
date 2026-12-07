---
title: "Google Ads Negative Keywords: The Complete 2026 Guide"
slug: "google-ads-negative-keywords"
date: "2026-10-08T11:49:30"
updated: "2026-12-07T08:45:00+05:30"
author: "santajigade"
categories: ["google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "negative keywords", "PPC", "Performance Max"]
description: "Google Ads negative keywords explained: match types with examples, how to add them, list limits, Performance Max rules, ready lists and costly mistakes."
focusKeyword: "Google Ads negative keywords"
takeaways:
  - "Negative keywords stop your ads from showing on searches you name. You can add them to an ad group, a campaign, a shared list or the whole account."
  - "Negative match types are stricter than normal ones. They skip plurals and synonyms, so you have to add running shoe and running shoes as separate terms."
  - "Limits: 20 shared lists per account with 5,000 terms each, 1,000 account level negatives and 10,000 negatives per campaign, Performance Max included."
  - "Negatives added from the search terms report go in as exact match by default. Check the match type before you save."
  - "In Performance Max, negatives only cover Search and Shopping inventory. Google now lets you preview how a negative will change conversions before you add it."
image: "/wp-content/uploads/2026/10/Google-Ads-negative-keywords.webp"
imageAlt: "Google Ads negative keywords"
words: 3167
views: 12
kind: "guide"
format: "md"
---

Google Ads negative keywords are words or phrases you add to an ad group, campaign or account so your ads do not show when someone searches for them. They take irrelevant searches out of the auction before you pay for the click, which makes them one of the cheapest ways to cut waste in a Google Ads account.

A plumber bidding on "drain cleaning" does not want to pay for "how to unclog a drain yourself". Google's own example is an optometrist who sells eyeglasses and adds "wine glasses" and "drinking glasses" as negatives, as described in the [Google Ads Help page on negative keywords](https://support.google.com/google-ads/answer/2453972?hl=en).

Negative match types behave differently from normal keywords, the limits changed in 2025, and Performance Max now supports negatives properly. The Google rules below come from Google's help pages, checked on 7 December 2026.

## What are Google Ads negative keywords?

Think of a negative keyword as a filter between your keywords and the live auction. Your normal keywords decide which searches your ad could show for, and negatives remove the ones that look close but bring the wrong buyer.

Google describes them as a way to exclude search terms so you can focus on the keywords that matter, because better targeting puts your ad in front of interested users and can increase your return on investment.

When a negative matches a search, your ad isn't entered for that search at all. You don't get a lower bid or a lower rank, you just sit that auction out. If you want to understand what that removal means for the rest of the auction, our guide on [how the Google Ads auction works](/how-google-ads-auction-works/) explains how ads become eligible in the first place.

### Where negative keywords apply

| Level | Where you set it | What it blocks | Best for |
|---|---|---|---|
| Ad group | Ad group negative keywords | Searches for that one ad group only | Steering traffic between ad groups |
| Campaign | Campaign negative keywords | Searches for every ad group in the campaign | Terms wrong for that product or offer |
| Negative keyword list | Shared library, applied to chosen campaigns | Searches in every campaign the list is applied to | Themes you exclude in many campaigns |
| Account level | Admin, Account settings, Negative keywords | All eligible Search and Shopping inventory in the account | Terms you never want, anywhere |

## How negative keyword match types work

Negative keywords have broad, phrase and exact match, just like normal keywords. But Google is clear that they work differently from their positive counterparts. The big difference: **negatives do not match close variants or other expansions.**

That means a negative will not block plural or singular forms, synonyms or related words. Google's example: a broad match negative "flowers" blocks "red flowers" but not "red flower". You have to add the other forms yourself. Casing and misspellings are handled for you.

### Negative broad match

Broad is the default. Your ad will not show if the search contains all the words of your negative, in any order. Other words can appear around them. If only some of the words appear, your ad can still show.

You write it with no symbols: `running shoes`

### Negative phrase match

Your ad will not show if the search contains the exact words in the same order. Extra words before or after are allowed, but the order must match.

You write it in quotes: `"running shoes"`

### Negative exact match

Your ad will not show only when the search is exactly those words, with nothing added.

You write it in square brackets: `[running shoes]`

### Match types side by side

This is Google's own example with the negative keyword "running shoes". "Shows" means your ad can still appear for that search.

| Search | Negative broad | Negative phrase | Negative exact |
|---|---|---|---|
| running shoes | Blocked | Blocked | Blocked |
| blue running shoes | Blocked | Blocked | Shows |
| shoes running | Blocked | Shows | Shows |
| running shoe | Shows | Shows | Shows |
| blue tennis shoes | Shows | Shows | Shows |

Notice the "running shoe" row. Not one of the three match types blocks the singular form, so if you want it gone, add it as its own negative.

![Comparison of negative broad, phrase and exact match for the keyword running shoes in Google Ads](/images/infographics/ig-google-ads-negative-keywords-1.webp)

### Which match type should you choose?

- **Use exact** when one specific search wastes money but longer versions of it convert. It is the safest choice.
- **Use phrase** when a word order clearly signals the wrong intent, such as "how to", wherever it appears.
- **Use broad** for single words that are wrong in any context, such as "jobs" for a shop with no vacancies. One word in broad match blocks every search that contains it.

### Symbols and special characters

Google's rules on characters catch many people out:

- Ampersands (&), accent marks (á) and asterisks (*) are allowed, but they create separate keywords. "socks & shoes" is not the same as "socks and shoes", and "café" is not "cafe".
- Periods are ignored. A plus sign is usually ignored, except at the end of a term such as "C++".
- Characters such as `, ! @ % ^ ( ) = { } ; ~ < > ? \ |` are rejected with an error.
- Search operators like "site:" and "OR" are removed. A leading minus sign makes Google ignore that keyword, so "dark -chocolate" is treated as "dark".
- Negatives are checked within the first 16 words of a search. If your negative only appears after the 16th word, the ad can still show.

## Negative keyword lists and account level negatives

Typing the same exclusions into ten campaigns is slow and easy to get wrong, so use shared lists. According to [Google's page on negative keyword lists](https://support.google.com/google-ads/answer/2453983?hl=en), you build a list once, apply it to as many campaigns as need it, and any change to the list flows to every campaign that uses it.

### Campaign level negative keyword lists

You create these lists in the shared library and apply them to the campaigns you choose. Group terms by theme, such as "Job seekers" or "Competitors", so you can apply each theme only where it fits. A list does nothing until you attach it to a campaign. Google's troubleshooting page notes that lists need to be associated with specific campaigns to be active.

### Account level negative keywords

Account level negatives are one list in your account settings. Per [Google's account level negatives page](https://support.google.com/google-ads/answer/11396330?hl=en), they apply automatically to Search and Shopping inventory in Search, Performance Max, App, Shopping, Smart and Local campaigns. Use them for terms you never want to show for anywhere, such as adult terms or brand unsafe words.

To add them:

1. In Google Ads, click the Admin icon.
2. Click Account settings.
3. Expand the Negative keywords section.
4. Click the plus button and enter one word or phrase per line.
5. Click Save, then set the match type in the Match type column if needed.

### Google Ads negative keyword limits in 2026

| Limit | Number | Source |
|---|---|---|
| Negative keyword lists per account | 20 | Google Ads Help, negative keyword lists |
| Negative keywords per list | 5,000 | Google Ads Help, negative keyword lists |
| Account level negative keywords | 1,000 | Google Ads Help, account level negatives |
| Negative keywords per campaign | 10,000 | [Google Ads account limits](https://support.google.com/google-ads/answer/6372658?hl=en) |
| Negatives considered for Display and Video | 1,000 | Google Ads account limits |
| Campaigns a list can be applied to at one time | 1,000 | Google Ads Help, add negative keywords |

## How to add negative keywords in Google Ads

You can add negatives straight into a campaign or from the search terms report. Most good negatives come from the report.

### Add negatives to a campaign or ad group

1. Open the campaign or ad group, or choose all campaigns.
2. Click Edit exclusions.
3. Enter your negative keywords, one per line. Use quotes or brackets for phrase or exact match.
4. Optional: tick "Save to new or existing list" to keep them in a reusable list.
5. Click Done.

Google warns that your negatives must not overlap with your regular keywords, because that stops your ad from showing.

### Add negatives from the search terms report

The search terms report shows the real searches that triggered your ads, not the keywords you bid on. It tells you exactly what Google already judged as a close enough match. The steps from [Google's search terms report help page](https://support.google.com/google-ads/answer/7102466?hl=en) are:

1. Click the Campaigns icon.
2. Open the Insights and reports dropdown and click Search terms.
3. Tick the search terms you want to exclude.
4. Click Add as negative keyword.
5. Choose Ad group, Campaign or Negative keyword list, then click Save.

One detail matters a lot here: negatives added to a Search campaign from this report go in as **exact match by default**. If you want to block a whole theme, change the term to phrase or broad match with symbols before saving. Otherwise you block one search and the next variation still gets through.

![Seven step routine for turning Google Ads search terms into negative keywords](/images/infographics/ig-google-ads-negative-keywords-2.webp)

### How to find good negative keywords

- **Sort the search terms report by cost**, then look at terms with clicks and no conversions.
- **Search your own top keywords on Google.** Semrush suggests doing this for at least your top 10 keywords, to see what kind of results and intent show up.
- **Think about the opposite intent.** If you sell new cars, "used cars" is a candidate. If you sell a paid tool, "free" and "tutorial" may be.
- **Use Keyword Planner ideas.** The keyword ideas that do not fit your offer are often your next negatives.
- **Look across ad groups.** A wasteful term that shows up in many ad groups belongs at the campaign or list level, not in one ad group.

## Negative keyword examples by theme

These starter themes come from the WordStream and Semrush guides on negative keywords. Treat them as ideas to check against your own search terms, not as a list to paste in blindly. "Cheap" is a great negative for a luxury brand and a terrible one for a discount store.

| Theme | Example negatives | Add it when |
|---|---|---|
| Bargain hunters | free, cheap, discount, coupon, deals, low cost | You sell premium or paid products |
| Job seekers | jobs, salary, interview, hiring, careers, openings | You are not recruiting through this campaign |
| Do it yourself | how to, what is, DIY, at home, tutorial | You sell a done for you service |
| Existing customers | login, password, support, account help | Support searches should go to organic results |
| Wrong product | used, second hand, outlet, kids (if you only sell adult sizes) | You do not sell that version |
| Wrong retailer | other store or marketplace names | People want to buy from someone else |

A note on competitor names: if you want to stop your ads showing on other brands' searches, Google now offers brand exclusions in Search and Performance Max campaigns. Per Google Ads Help, from 27 May 2025 brand exclusions in Search campaigns began moving into the AI Max settings. They also block brand misspellings and other variants, which negatives cannot always cover.

## Campaign vs ad group negatives: a worked example

Imagine a photography studio with one campaign and two ad groups: "Wedding photography" and "Newborn photography". Searches for "wedding photographer near me" keep showing the newborn ad, because both ad groups share broad words like "photographer".

The fix is an ad group negative, not a campaign one:

| Where | Negative to add | Result |
|---|---|---|
| Newborn photography ad group | wedding (broad) | Wedding searches stop showing the newborn ad |
| Wedding photography ad group | newborn, baby (broad) | Baby searches stop showing the wedding ad |
| Campaign | jobs, course, free (broad) | Searches no ad group should ever answer |
| Account level | adult and unsafe terms | Blocked in every campaign |

Add "wedding" at the campaign level instead and you block your own wedding ad group too. It's an easy slip to make.

Many advertisers also add each ad group's own exact keywords as exact match negatives in the sibling ad groups. That way the ad written for that search is the one that shows. Better matched ads tend to earn a higher click through rate, which feeds into your [Google Ads Quality Score](/google-ads-quality-score-explained/).

## Google Ads negative keywords in Performance Max

Performance Max used to be the hardest campaign type for negatives. Since 2025 that has changed a lot:

- **Campaign level negatives:** Google says it launched campaign level negative keywords for all Performance Max campaigns in 2025. Search Engine Land reported that the cap went from 100 to 10,000 per campaign, the same as Search.
- **Negative keyword lists:** In an August 2025 announcement, Google added the ability to apply campaign level negative keyword lists to Performance Max campaigns.
- **Account level negatives:** these apply to Performance Max automatically.
- **Search terms report:** the same announcement said search terms reporting is now available for all Performance Max campaigns and through the API, so you can find negatives the same way as in Search.
- **Preview impact:** Google Ads Help now has a "Preview impact" button for Performance Max negatives. It shows the predicted change in conversions or conversion value as a percentage, for up to 10 keywords at a time.

One limit has not changed. [Google's Performance Max negatives page](https://support.google.com/google-ads/answer/15726455) says Performance Max negative keywords apply to Search and Shopping inventory only. They do not stop your ads on Display, YouTube or other placements.

To add them, go to Campaigns, then Keywords, open the Negative keywords tab, click the plus button, pick your Performance Max campaign, and enter terms one per line or choose an existing list.

Use them carefully: a broad negative can cut reach and conversions you didn't mean to lose, which is what the preview is there to show you. For more on how Performance Max and Search differ in control, see [Search campaign vs Performance Max](/search-campaign-vs-performance-max/) and our [step by step Performance Max optimization guide](/how-to-optimize-performance-max-campaign-step-by-step/).

## Negative keywords in Display and Video campaigns

Negatives work differently outside Search. In Display and Video campaigns, Google treats each excluded keyword more like an "exact topic". A page is blocked if its topic is strongly related, even if the exact words are not on it.

Google's example: excluding "women's pants" blocks a page about women's jeans, but not a page about skirts or men's slacks. All negatives here are treated as broad match, you cannot change the match type, and only 1,000 negatives are considered. Google also notes that some placements may still contain excluded terms. For brand safety on YouTube and Display, use the excluded content keywords setting under suitability settings instead.

## Negative keyword checklist

Use this when you launch or audit a campaign:

- [ ] Account level list covers terms you never want anywhere
- [ ] Shared lists are grouped by theme and attached to the right campaigns
- [ ] Every new campaign gets its lists on day one, not after the first week of spend
- [ ] Singular, plural and common synonyms are added as separate negatives
- [ ] Negatives from the search terms report have the match type you intended
- [ ] No negative blocks a keyword you are bidding on
- [ ] Ad group negatives steer traffic between sibling ad groups
- [ ] Performance Max negatives were previewed before saving
- [ ] Search terms are reviewed monthly, or every two weeks in busy accounts
- [ ] Old list entries are checked when you add new products or services

## Common mistakes with negative keywords

1. **Blocking your own keywords.** Google warns that a negative overlapping a regular keyword stops your ad from showing. A broad negative "cheap" in a campaign that bids on "cheap flights" kills the campaign.
2. **Using broad match too freely.** One broad negative can remove far more traffic than you meant. When in doubt, start with phrase or exact.
3. **Forgetting variants.** Negatives skip close variants, so "-house" blocks "red house" but not "blue houses". Add the other forms yourself.
4. **Adding at the wrong level.** A term that belongs in one ad group ends up on the campaign and blocks good traffic in the others.
5. **Creating a list and never attaching it.** Lists only work once they are applied to campaigns.
6. **Reading the wrong date range.** If a "blocked" term still appears, check the search terms report dates against when you added the negative, using Change history. This tip comes from Google's help page on fixing negative keyword issues.
7. **Setting and forgetting.** New searches appear all the time, and your business changes. A list built once and never reviewed both misses new waste and blocks searches you might now want, such as job terms when you start hiring.
8. **Too many negatives.** Google itself notes that too many negatives can reduce how many customers your ads reach.

For more ways to get the most out of the same budget, see our [25 Google Ads optimization tips](/25-google-ads-optimization-tips/). If you run AI Max, the new [search term match type ValueTrack parameter](/search-term-matchtype-valuetrack-ai-max/) helps you see which searches came from AI Max expansion, which is useful when you decide what to exclude.

## FAQ about Google Ads negative keywords

### What are negative keywords in Google Ads?

Negative keywords are words or phrases that stop your ads from showing on searches that contain them. You can add them to an ad group, a campaign, a shared negative keyword list or the whole account. They help you avoid paying for clicks from people who want something you do not offer.

### How many negative keywords can I add in Google Ads?

You can add up to 10,000 negative keywords per campaign, 1,000 at account level, and 20 shared lists per account with up to 5,000 keywords each. Display and Video campaigns consider a maximum of 1,000 negatives.

### What match type should I use for negative keywords?

Use exact match for single wasteful searches, phrase match for word orders that signal the wrong intent, and broad match for single words that are wrong in any context. Remember that negatives do not cover plurals or synonyms, so add those as separate entries.

### Do negative keywords work in Performance Max?

Yes. You can add campaign level negatives and negative keyword lists to Performance Max, and account level negatives apply automatically. They only cover Search and Shopping inventory, not Display or YouTube placements.

### How often should I review negative keywords?

Check your search terms report at least monthly, and every two weeks if you run several campaigns. Also review your lists when you add new products, services or campaigns, so old negatives do not block searches you now want.

### Why is my ad still showing for a negative keyword?

The usual reasons are a plural or other variant you did not add, a search longer than 16 words, a negative keyword list that is not attached to the campaign, or a search terms report date range from before the negative was added.

### Are negative keywords the same as brand exclusions?

No. Negative keywords block searches that contain your chosen words. Brand exclusions block searches for whole brands, including misspellings and variants, and are set in the Brands settings of Search or Performance Max campaigns.
