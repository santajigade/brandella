---
title: "EU Political Ads Declaration: Why Google Ads Asks Again"
slug: "eu-political-ads-declaration-google-ads"
date: "2026-11-22T07:10:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "EU political ads", "political advertising", "Google Ads API", "ad policy"]
description: "Google Ads now asks advertisers to review their EU political ads declaration again, even if they said no before. What the prompt means and what to check."
focusKeyword: "eu political ads declaration"
takeaways:
  - "Google Ads is showing a notification asking advertisers to review their EU political ads declarations, even if they already declared none."
  - "No deadline has been mentioned for the new prompt."
  - "Google stopped serving political ads in the EU in October 2025; campaigns declared as political stop serving there."
  - "Since April 1, 2026, the Google Ads API blocks campaign changes in accounts with undeclared campaigns."
image: "/images/covers/eu-political-ads-declaration-google-ads.webp"
imageAlt: "Google Ads EU political ads declaration reconfirmation prompt"
updated: "2026-12-12T12:45:00+05:30"
format: "md"
---

Google Ads is asking advertisers to review their EU political ads declaration again. Google Ads specialist Adriaan Dekker [reported on November 20](https://adriaan-dekker.nl/google-ads-now-wants-you-to-reconfirm-your-eu-political-ads-status/) that a prompt now sits in the Notifications panel, and that "this applies even if you already declared that you don't run political ads." Clicking Get started opens a review of the declarations for the account and its campaigns. He credits Vojtěch Audy, via PPC News Feed, with spotting it.

Because every campaign carries the declaration, the prompt reaches far beyond political advertisers. Google has not said why it wants a second confirmation, and Dekker notes that "no deadline is mentioned yet." When we checked Google's developer page again on December 12, it still listed no deadline for reconfirming.

The rules behind the prompt are documented. Google's developer page on [support for the European Union Political Ads Regulation](https://developers.google.com/google-ads/api/docs/api-policy/eu-par) opens: "In October 2025, Google stopped serving political advertising in the European Union ahead of a new political ads regulation." Google's [political content policy](https://support.google.com/adspolicy/answer/6014595?hl=en) defines political advertising in the EU by reference to EU Regulation 2024/900.

![EU political ads declaration in Google Ads: key dates](/images/infographics/ig-eu-political-ads-declaration-google-ads-1.webp)

## Three answers to the EU political ads declaration, compared

Each campaign can be in one of three states, set in the `Campaign.contains_eu_political_advertising` field. The answer you pick changes very different things.

### "Contains EU political ads"

This is the answer with the biggest effect on delivery. Google's API documentation says: "Any campaign that has declared EU political ads by setting contains_eu_political_advertising to true will stop serving ads in the EU." Only choose it if the campaign really carries political advertising as the EU regulation defines it.

### "Does not contain EU political ads"

This is the answer most advertisers will give, and the one the new prompt asks many of them to confirm again. The campaign keeps serving as before. In the API it still counts as declared, so it does not add to the account block described below.

### No answer at all

A campaign with an unspecified value is where the friction sits. For delivery, Google says such campaigns "will remain unaffected for now." In the API, though, a missing declaration already blocks work. Changing location targeting or scheduling an experiment on that campaign returns `MISSING_EU_POLITICAL_ADVERTISING_SELF_DECLARATION`, and since April 1, 2026, one or more undeclared campaigns in an account make the API fail every campaign management mutate call. Reporting, account management and Keyword Planner calls still work.

## The interface and the API treat a gap differently

In the Google Ads interface, an undeclared campaign keeps running and the main sign of trouble is the notification. You can also set the declaration for the whole account there, and the API reads that status from `Customer.contains_eu_political_advertising`.

Through the API, the same gap is much louder. New campaigns need the field, and creating one without it fails. From API v26 the field is optional only for campaigns that do not positively target the EU. Existing campaigns need a declaration before anyone changes their location, proximity or location group targeting.

Google's documentation gives a query to find the campaigns that cause the block: `select campaign.id from campaign where campaign.missing_eu_political_advertising_declaration = true`. Updating only that field on those campaigns is allowed even while the rest of the account is blocked.

If you run scripts, feeds or third party tools that edit campaigns through the API, one undeclared campaign can stop all of them. For most teams that is a bigger risk than the notification.

## Who the prompt reaches

Advertisers targeting any EU country come first, since a campaign declared as political stops serving there. Agencies with many accounts come next: the prompt shows per account, and old or paused campaigns may never have been declared. Teams using the API or automation tools face the April 2026 block on mutate calls. And accounts that already declared no political ads see the prompt too, according to Dekker.

For other recent Google Ads policy changes, see our posts on the [Google Ads sexual content policy examples](/google-ads-sexual-content-policy-examples/) and the [Google Ads AI impersonation ban](/google-ads-ai-impersonation-policy/).

## Which EU political ads declaration fits your account

![What advertisers should do now about the EU political ads declaration](/images/infographics/ig-eu-political-ads-declaration-google-ads-2.webp)

The table below is Brandella's reading of Google's documentation, not Google guidance. Start by opening the Notifications panel in each account and clicking Get started on the prompt.

| Your situation | What to declare or do |
|---|---|
| You do not run political ads in the EU | Confirm "does not contain" for the account and every campaign, paused ones included |
| A campaign carries EU political ads | Declare "contains", knowing it stops serving in the EU |
| You edit campaigns through the API or tools | Run the missing declaration query and fix every result |
| You launch campaigns from templates or scripts | Add the field so new campaigns never go live without it |
| You edit in bulk offline | Check how [Google Ads Editor 2.14](/google-ads-editor-2-14-ai-max-retention/) handles the field before posting changes |
| You manage client accounts | Tell clients why the prompt appeared; most only need to confirm they run no political ads |

No deadline has been announced. Reviewing the prompt early is the safer choice, and we will update this post if Google sets one.
