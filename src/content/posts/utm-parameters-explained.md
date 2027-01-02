---
title: "UTM Parameters: Naming Convention, Examples and GA4 Setup"
slug: "utm-parameters-explained"
date: "2026-07-31T04:58:27"
updated: "2027-01-02T12:51:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media"
description: "UTM parameters reference for GA4: all 9 tags, a lowercase naming convention, a worked campaign taxonomy with real URLs and the mistakes that split your data."
focusKeyword: "UTM parameters"
takeaways:
  - "GA4 reads nine UTM parameters. Google says to always use utm_source, utm_medium and utm_campaign, and missing ones show as (not set)."
  - "UTM values are case sensitive in GA4: google and Google, or SpringSale and Spring_Sale, are reported as different values. Use lowercase."
  - "utm_creative_format and utm_marketing_tactic are accepted but not currently reported in Google Analytics properties."
  - "Keep one campaign name across every channel of a campaign and change only source, medium and content, so one report shows the whole campaign."
  - "A shared list of approved values, one owner who approves new ones and a quarterly audit stop naming drift."
image: "/wp-content/uploads/2026/07/UTM-parameters.webp"
imageAlt: "UTM parameters"
words: 2087
views: 94
kind: "guide"
format: "md"
---

UTM parameters are tags you add to the end of a URL so your analytics tool knows which source, channel and campaign sent each visitor. GA4 reads nine of them, and Google says you should always use three: `utm_source`, `utm_medium` and `utm_campaign`. The tags only work if everyone writes the values the same way, so most of this guide is about the naming convention.

Here is the failure this guide is meant to prevent. One team tags Facebook traffic as "Facebook", another as "facebook" and a third as "FB". That is one platform, but your [reporting dashboard](/paid-media-reporting-dashboard/) now shows three sources. The technology is fine; the naming is not.

## UTM parameters reference for GA4

Google's help page on [collecting campaign data with custom URLs](https://support.google.com/analytics/answer/10917952) lists the parameters GA4 understands. The older version of this guide listed five. Google lists nine:

| Parameter | Google's advice | What it holds | Example value | Reported in GA4 |
|---|---|---|---|---|
| `utm_source` | Always use | Where the traffic comes from | `newsletter`, `facebook`, `linkedin` | Yes |
| `utm_medium` | Always use | The kind of channel | `email`, `paid_social`, `social` | Yes |
| `utm_campaign` | Always use | The campaign or promotion name | `spring_sale_2027` | Yes |
| `utm_id` | Strongly recommended | A campaign ID, the same IDs you use in campaign data uploads | `sp27` | Yes |
| `utm_source_platform` | Strongly recommended | The platform directing the traffic, for example Search Ads 360 or Display & Video 360 | `search_ads_360` | Yes |
| `utm_term` | Optional | A paid search keyword | `running_shoes` | Yes |
| `utm_content` | Optional | Which ad, link or placement was clicked | `header_cta`, `video_a` | Yes |
| `utm_creative_format` | Optional | Creative type, such as display, native, video or search | `video` | Not currently |
| `utm_marketing_tactic` | Optional | Targeting approach, such as remarketing or prospecting | `prospecting` | Not currently |

Google's wording on the first three is direct: "you should always use utm_source, utm_medium, and utm_campaign". If one is missing, that dimension shows `(not set)` in your reports. Google also says that `utm_creative_format` and `utm_marketing_tactic` "isn't currently reported in Google Analytics properties", so do not build a report around them yet.

### What a tagged URL looks like

UTM parameters are ordinary query string parameters. The first one follows a question mark and the rest are joined with ampersands:

```text
https://www.example.com/spring-sale?utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale_2027&utm_content=header_cta
```

The page is the same with or without the tags. Only the analytics record changes: this visit is credited to the newsletter source, the email medium, the spring sale campaign and the header button.

### Where the values show up in GA4

GA4 leaves UTM parameters out of the "Page path + query string" and "Landing page + query string" dimensions, and keeps them in "Page location", per the same Google page. So if you look for `utm_source` in a landing page report and cannot see it, nothing is broken. Look at the source, medium and campaign dimensions instead, or at Page location when you need the raw URL.

## A UTM naming convention you can copy

Every rule below exists because of a specific way data splits. Google's help page gives the first one: values are case sensitive, so `utm_source=google` and `utm_source=Google` are different sources, and `SpringSale` and `Spring_Sale` are different campaigns. Google recommends lowercase.

| Rule | Write it like this | Not like this | Why |
|---|---|---|---|
| Lowercase everything | `facebook` | `Facebook`, `FB` | GA4 treats case variants as separate values |
| One separator, always the same | `spring_sale_2027` | `spring-sale_2027`, `SpringSale2027` | Mixed separators create near duplicates |
| Source is the platform or sender | `facebook`, `newsletter`, `linkedin` | `spring_promo` | Source answers "who sent the click" |
| Medium is the channel type | `email`, `paid_social`, `social` | `facebook` | Medium answers "what kind of channel" |
| Campaign is the same on every channel | `spring_sale_2027` everywhere | A different name per channel | One campaign report covers every channel |
| Content tells variants apart | `video_a`, `video_b`, `header_cta` | A new campaign per ad | Keeps one campaign whole |
| No spaces or special characters | `black_friday` | `Black Friday!` | Spaces and symbols get encoded and become hard to match |
| Use `utm_id` when you upload campaign data | `sp27` | Left empty | Google strongly recommends it and it matches uploaded data |

[Cometly's UTM best practices guide](https://www.cometly.com/post/utm-parameter-tracking-best-practices) makes the same two core points: pick one case rule, lowercase, and one separator, hyphens or underscores, and apply both to every link. This guide uses underscores; hyphens are just as good if the whole team uses them.

[UTM.io's checklist](https://web.utm.io/blog/utm-parameters-best-practices/) calls skipping `utm_content` a common mistake, because teams then create separate campaigns to tell ad versions apart and split data that one well tagged campaign would have kept together.

### Check values before they go live

If your team builds links in a spreadsheet, a simple pattern catches most bad values before anyone clicks them. This regular expression allows only lowercase letters, digits and underscores:

```text
^[a-z0-9_]+$
```

Run each `utm_source`, `utm_medium` and `utm_campaign` value against it. Anything that fails, such as `Facebook` or `spring sale`, gets fixed before the link is published. If you chose hyphens as your separator, use `^[a-z0-9-]+$` instead.

![UTM parameters naming convention: lowercase values, one separator, source as platform, medium as channel, one campaign name across channels](/images/infographics/ig-utm-parameters-explained-1.webp)

## Worked example: one campaign, six tagged links

A fictional outdoor brand, Trailnest, runs a spring sale. It promotes the same landing page through its newsletter, a paid Facebook campaign with two video ads, an organic LinkedIn post and a partner blog. Every link points to the same page and the same offer.

First, Trailnest writes down the approved values, so nobody invents new ones mid campaign:

| Parameter | Approved values for this campaign |
|---|---|
| `utm_source` | `newsletter`, `facebook`, `linkedin`, `partner_blog` |
| `utm_medium` | `email`, `paid_social`, `social`, `referral` |
| `utm_campaign` | `spring_sale_2027` |
| `utm_id` | `sp27` |
| `utm_content` | `header_cta`, `footer_link`, `video_a`, `video_b`, `post` |

Then each placement gets its own combination. The campaign name and ID never change; source, medium and content do:

| Placement | Tagged URL (after the page address) |
|---|---|
| Newsletter, header button | `?utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=header_cta` |
| Newsletter, footer link | `?utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=footer_link` |
| Facebook ad, video A | `?utm_source=facebook&utm_medium=paid_social&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=video_a` |
| Facebook ad, video B | `?utm_source=facebook&utm_medium=paid_social&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=video_b` |
| LinkedIn company post | `?utm_source=linkedin&utm_medium=social&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=post` |
| Partner blog article | `?utm_source=partner_blog&utm_medium=referral&utm_campaign=spring_sale_2027&utm_id=sp27&utm_content=post` |

This follows the split [Markana Media's UTM guide](https://markanamedia.com/blog/utm-parameters-campaign-tracking-guide/) recommends: an email campaign names the sending platform or list as the source and always uses `email` as the medium, while paid social gets its own structure. Paid and organic social use different mediums on purpose. If both used `social`, the report could not separate what Trailnest paid for from what it got for free, which is the comparison the team most wants.

The payoff comes in reporting. Filter on `spring_sale_2027` and you see the whole campaign. Break it down by source and medium to compare channels, and by content to see whether video A or video B drove more visits. Our guide to [GA4 events vs key events](/ga4-events-vs-conversions-difference/) covers the next step: tying these sessions to the actions that count as conversions.

![Worked UTM campaign taxonomy: one spring sale campaign tagged for newsletter, paid Facebook, organic LinkedIn and a partner blog](/images/infographics/ig-utm-parameters-explained-2.webp)

## Build and test tagged links

Google's [Campaign URL Builder](https://ga-dev-tools.web.app/ga4/campaign-url-builder/) fills in the parameters for you and outputs a finished URL, which removes typos from hand built links. For Google Play app campaigns, the same site has a separate Play URL builder.

Before a link goes into an email or ad, test it:

1. Paste the finished URL into a browser and check that the page loads.
2. Check the address bar after the page loads. If the site redirects, make sure the UTM parameters are still there.
3. If you use a link shortener, build the full tagged URL first, then shorten it, and click the short link once to confirm the parameters arrive.
4. Run each value through the lowercase check above.
5. After the campaign starts and data arrives, look at source, medium and campaign in GA4. A `(not set)` value or a capitalised duplicate means a link slipped through.

## Mistakes that break UTM data

| Mistake | What happens in GA4 | Fix |
|---|---|---|
| `Facebook`, `facebook` and `FB` used by different people | Three sources for one platform | Lowercase only, and one approved value per platform |
| `SpringSale` on one link, `Spring_Sale` on another | Two campaigns instead of one | One separator, written down in the convention |
| Leaving out `utm_medium` or `utm_campaign` | That dimension shows `(not set)` | Always send source, medium and campaign |
| A new campaign name for each ad version | The campaign splits into fragments | Keep the campaign name, vary `utm_content` |
| Same medium for paid and organic social | Paid and free traffic cannot be separated | Use different mediums, such as `paid_social` and `social` |
| Reporting on `utm_creative_format` or `utm_marketing_tactic` | Nothing to report; GA4 does not currently show them | Put that detail in `utm_content` if you need it now |
| Looking for UTMs in Page path + query string | The tags seem to be missing | Use source, medium and campaign, or Page location |

[CheckoutLinks' UTM tracking guide](https://checkoutlinks.com/blog/utm-tracking-best-practices) puts the risk bluntly: teams that skip tagging, tag inconsistently or manage tags haphazardly can end up with data worse than none at all.

## Audit an existing setup

If your team has been tagging links for a while without rules, audit before you introduce new ones. Otherwise you fix new links while dozens of older broken ones stay in circulation.

Start by exporting every distinct source and medium value in your analytics property. A [free form exploration](/ga4-free-form-exploration/) with source and medium in rows does the job. Sort the list alphabetically and near duplicates sit next to each other: `facebook`, `Facebook`, `facebook.com`, `fb`.

Then decide which value becomes the standard for each, write it into the convention and tell everyone who creates marketing links. That includes agencies, freelancers and any tools that generate links for you.

### Keep it consistent over time

New hires, new agencies and new tools all bring fresh chances for naming drift, even after a clean audit. Three habits keep the convention alive:

- A shared document that lists every approved value for each parameter, treated as a living reference rather than a one time setup.
- One person or a small team who approves new values. Without an owner, even a well documented framework tends to erode within a few months as campaigns launch faster than anyone reviews them.
- A quarterly review of source, medium and campaign values, so small slips are caught before they pile up.

Manual tagging works for a small team running a handful of campaigns a month. Once several people, tools or regions create links independently, a shared spreadsheet or builder stops being optional, because small variations creep in even among people who know the rules.

## How UTM tags feed attribution

Tagging links correctly is the first step. The value shows up when that data feeds an attribution model that connects a first click to a purchase or closed deal.

One session rarely tells the whole story. A prospect might click a social post, leave, come back through an email and buy weeks later after an organic search visit. Consistent tags on each of those touchpoints are what make multi touch attribution possible, instead of crediting only the last click. A single wrong tag early in the journey can distort a model built months later. Our comparison of [attribution models](/attribution-models-explained-digital-marketers/) explains how first click, last click and data driven models use this data, and our [email marketing strategy guide](/email-marketing-strategy/) covers the channel where consistent tags are easiest to set up.

## FAQ about UTM parameters

### Which UTM parameters are required?

Google says you should always use `utm_source`, `utm_medium` and `utm_campaign`, and strongly recommends `utm_id` and `utm_source_platform` as well. `utm_term` and `utm_content` are optional.

### Are UTM parameters case sensitive?

Yes. GA4 treats `google` and `Google` as different sources. Google recommends lowercase values.

### Why do my UTM campaigns show (not set) in GA4?

The link was missing that parameter. If `utm_campaign` is left out, the campaign dimension for those sessions is `(not set)`.

### Can I use UTM parameters with a shortened link?

Yes. Add the UTM parameters to the full URL first, then shorten it. Click the short link once to check that the parameters arrive on the landing page.
