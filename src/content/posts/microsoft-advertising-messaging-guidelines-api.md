---
title: "Microsoft Advertising Messaging Guidelines Reach the API"
slug: "microsoft-advertising-messaging-guidelines-api"
date: "2026-11-26T17:41:00+05:30"
updated: "2026-12-13T22:53:00+05:30"
author: "santajigade"
categories: ["paid-media", "ppc-strategy"]
primaryCategory: "ppc-strategy"
tags: ["Microsoft Advertising", "AI Max", "Performance Max", "Ad copy", "Microsoft Advertising API"]
description: "Microsoft Advertising messaging guidelines now have API support through Campaign.MessagingRestrictions: 40 rules of 300 characters to steer AI ad copy."
focusKeyword: "microsoft advertising messaging guidelines"
takeaways:
  - "Microsoft's November 2026 API release notes add SDK coverage for Campaign.MessagingRestrictions, the API name for messaging guidelines."
  - "Each campaign can carry up to 40 messaging restrictions of up to 300 characters to steer AI-generated ad copy."
  - "Term exclusions sit alongside them: up to 25 terms of up to 30 characters each."
  - "Microsoft says messaging guidelines are in open pilot for Performance Max and for Search campaigns with AI Max."
  - "Agencies can now write the same brand rules into many campaigns through the API or Bulk files instead of the campaign setup screen."
image: "/images/covers/microsoft-advertising-messaging-guidelines-api.webp"
imageAlt: "Microsoft Advertising messaging guidelines in the API"
format: "md"
---

Microsoft Advertising messaging guidelines, the plain language rules that steer AI-written ad copy, can now be managed in code. The November 2026 [Microsoft Advertising API release notes](https://learn.microsoft.com/en-us/advertising/guides/release-notes?view=bingads-13) say Microsoft "Added SDK coverage for Campaign.MessagingRestrictions, AIPromptAudience, and TargetCpmBiddingScheme" with API revision 2026-11-09.

That matters to agencies and in-house teams that run many accounts or build campaigns with scripts. A brand rule such as "never call our products cheap" can now go into every campaign from one tool. The feature took most of the year to get here, and the order of events explains what you can rely on today.

![Microsoft Advertising messaging guidelines in numbers: up to 40 rules per campaign, 300 characters per rule, 25 term exclusions, 30 characters per term](/images/infographics/ig-microsoft-advertising-messaging-guidelines-api-1.webp)

## How Microsoft Advertising messaging guidelines reached the API

### March 2026: the fields appear in BrandKit

The release notes show BrandKit gaining TermExclusions and MessagingRestrictions fields in March 2026. That was the first sign of the feature in Microsoft's developer docs.

### October 2026: the announcement and Bulk support

Microsoft announced messaging guidelines in its [October 2026 product roundup](https://about.ads.microsoft.com/en/blog/post/october-2026/build-steer-and-measure-your-campaigns-with-ai-whats-new-in-microsoft-advertising-this-october), where you set them in the campaign creation flow. Performance Max and AI Max write headlines and descriptions for you, and the guidelines tell that system what to avoid, which rules to follow and which themes to stress. Microsoft's example is a high-end retail brand adding "Never imply that products are low cost."

Microsoft said "Messaging guidelines let you provide up to 40 guidelines to help steer generated copy and protect your brand," and that the feature is "available in open pilot for Performance Max campaigns and Search campaigns that have AI Max enabled."

<figure class="src-visual"><img src="/images/source/microsoft-advertising-messaging-guidelines-api-1.webp" alt="Microsoft Advertising campaign creation flow with the messaging guidelines setting for AI generated ad copy"><figcaption>Image: <a href="https://about.ads.microsoft.com/en/blog/post/october-2026/build-steer-and-measure-your-campaigns-with-ai-whats-new-in-microsoft-advertising-this-october" rel="nofollow noopener" target="_blank">Microsoft Advertising</a></figcaption></figure>

The [AI Max with the Bulk API guide](https://learn.microsoft.com/en-us/advertising/guides/ai-max-bulk?view=bingads-13), last updated in October, lists both settings in the Bulk Campaign record. It also says "Campaign Management support is coming soon." [PPC News Feed](https://ppcnewsfeed.com/ppc-news/2026-10/microsoft-adds-messaging-guidelines-to-text-guardrails/) noted that month that Microsoft groups guidelines and term exclusions together as text guardrails.

### November 9 and 11, 2026: API revision and SDK 13.0.31

API revision 2026-11-09 added SDK coverage for Campaign.MessagingRestrictions. SDK version 13.0.31 shipped on November 11, 2026. This looks like the follow-through on the "coming soon" line in the Bulk guide.

### Late November 2026: the roundup and the coverage

Microsoft's [November roundup](https://about.ads.microsoft.com/en/blog/post/november-2026/put-ai-to-work-engaging-customers-in-more-places-whats-new-in-microsoft-advertising-this-november) described the guidelines as a way to "use plain language instructions to keep AI-generated ad copy on-brand and on-message." [Search Engine Land](https://searchengineland.com/microsoft-advertising-adds-messaging-guidelines-for-ai-generated-ad-copy-to-its-api-502970) then reported the API change. When we checked the release notes again in December, there was no newer entry.

## What MessagingRestrictions looks like in code

The [Campaign data object](https://learn.microsoft.com/en-us/advertising/campaign-management-service/campaign?view=bingads-13) defines MessagingRestrictions as "The messaging guidelines that generated ad copy for the campaign must follow." Each item is an AssetLink whose asset is a TextAsset, and the rule itself goes in TextAsset.Text. Microsoft's example is "Avoid implying our products are cheap."

| Setting | API field | Limit |
|---|---|---|
| Messaging guidelines | Campaign.MessagingRestrictions | Up to 40, each up to 300 characters |
| Term exclusions | Campaign.TermExclusions | Up to 25 terms, each up to 30 characters |
| Where else | Bulk Campaign record | Both settings |
| Campaign types | Performance Max, Search with AI Max | Open pilot |

Term exclusions block exact words, while guidelines handle meaning and tone. A simple way to split your rules: banned single words go into term exclusions, and everything else (claims, positioning, themes) becomes a guideline. If something doesn't behave as the docs describe, test on one campaign and check the latest release notes.

## Rules the AI can actually follow

Microsoft has not published a style guide beyond its examples. Both are short, direct instructions about one thing, and that is a sensible model to copy. Good candidates, in our view:

- claims legal has banned, such as "Do not promise same day delivery"
- price positioning, such as Microsoft's "Never imply that products are low cost"
- themes you want stressed, such as a warranty or a free trial
- competitor rules, such as "Do not mention competitor brand names"

Forty rules of 300 characters is a lot of room, but long, mixed rules are harder for anyone, person or model, to apply. Keep each rule to one idea.

![Steps for Microsoft Advertising messaging guidelines: collect brand rules, split them into term exclusions and guidelines, update the SDK, test on one campaign, review generated assets weekly](/images/infographics/ig-microsoft-advertising-messaging-guidelines-api-2.webp)

## Where this is heading

You don't need the API to use any of this. The campaign creation flow still works, and for a single account it is the quicker route. The API and Bulk files earn their keep when you manage many campaigns: collect your brand and legal rules in one sheet, have your developer or tool vendor move to SDK 13.0.31 or later and API revision 2026-11-09, and push the same rules everywhere. Start with one pilot campaign and review its generated headlines and descriptions weekly for the first month, adding a rule each time you find copy you would not approve. That advice is ours, not Microsoft's.

The feature is still an open pilot, so limits and supported campaign types may change before it is generally available. Microsoft's monthly roundups and the API release notes are where any change will show up first.

Microsoft is also adding other controls around AI output, such as [AI labels for images and video](/microsoft-advertising-ai-labels/), alongside its [automated bidding changes](/microsoft-advertising-automated-bidding-upgrade/). Google's closest match is [Performance Max visual guidelines](/performance-max-visual-guidelines/), which steer AI-made images rather than text. Whatever copy the AI writes, our [PPC ad copy testing tips](/ppc-ad-copy-testing/) still apply.
