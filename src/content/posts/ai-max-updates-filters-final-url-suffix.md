---
title: "AI Max Updates: New Filters and a Final URL Suffix Banner"
slug: "ai-max-updates-filters-final-url-suffix"
date: "2026-12-16T17:40:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["AI Max", "Google Ads", "Final URL expansion", "Final URL suffix", "Text guidelines"]
description: "Four AI Max updates are rolling out in Google Ads: campaign filters, a Final URL suffix banner, live landing page links and faster text guidelines."
focusKeyword: "ai max updates"
takeaways:
  - "Google Ads Liaison Ginny Marvin announced four AI Max updates on December 15, 2026, rolling out that week."
  - "New filters find campaigns that use AI Max or text customization, so naming and label workarounds are no longer needed."
  - "A banner now steers you to the Final URL suffix instead of a tracking template when Final URL expansion or page feeds are on."
  - "Links in the Search terms and Asset reports open live landing pages, and text guidelines take effect faster."
  - "A Final URL expansion filter is coming soon. Text guidelines are still a beta with per campaign limits."
image: "/images/covers/ai-max-updates-filters-final-url-suffix.webp"
imageAlt: "Google Ads AI Max updates for filters, tracking and reports"
format: "md"
---

Google is rolling out four AI Max updates that make AI Max for Search campaigns easier to manage day to day. Google Ads Liaison Ginny Marvin announced them on December 15, 2026, saying the changes aim to "make managing AI Max campaigns easier" and are rolling out this week, as [Search Engine Roundtable reported](https://www.seroundtable.com/google-ads-rolls-out-four-ai-max-updates-42773.html).

None of the four changes targeting. They are workflow fixes: filters, a tracking warning, better report links and faster text guidelines. They help most if you label campaigns by hand to track which ones run AI Max, or chase broken landing pages after turning on Final URL expansion.

<figure class="src-visual"><blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/adsliaison/status/2132884043796553863"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script><figcaption>Post: Ginny Marvin, Google Ads Liaison, on X, December 15, 2026</figcaption></figure>

## What the four AI Max updates change

Marvin also wrote that practical updates like these "often fly under the radar", and that Google plans to shed more light on them in 2027.

### Filters for AI Max and text customization

You can now filter the campaign list to show campaigns that use AI Max or text customization. Marvin's post put it plainly: "No more naming and labeling workarounds." Until now, many teams added "AIMax" to campaign names or built labels so they could pull those campaigns together for reports and reviews.

### A banner that flags tracking conflicts

"To prevent tracking conflicts," a banner will now guide you to use the Final URL suffix instead of a tracking template when Final URL expansion or page feeds are turned on. Of the four, this is the one we would act on first: a broken tracking setup can send paid clicks to pages that do not load.

### Report links that open the live page

Links in the Search terms and Asset reports now open the live landing page directly. That makes it quicker to audit the expanded final URLs Google picked for your ads. According to the announcement, campaign filters also stay consistent as you move between views.

### Text guidelines that apply sooner

Backend changes mean text guidelines, which shape the text Google writes for you, now take effect faster, with smoother asset previews. A separate Final URL expansion filter is also "coming soon", according to the post.

## Tracking template or Final URL suffix?

Google's help page on [AI Max for Search campaigns](https://support.google.com/google-ads/answer/15910187?hl=en) explains why the banner exists. AI Max is not a new campaign type but an optimization layer on Search campaigns, and its asset optimization combines text customization with Final URL expansion. When Final URL expansion is on, Google can send traffic to other URLs on your domain, so your tracking has to work on pages you did not choose.

Google warns that dynamic URLs "can sometimes lead to broken expanded landing pages with a 404 error if the tracking templates aren't configured in a compatible way". A static tracking template without the `{lpurl}` parameter may also send people to that static URL instead of the dynamic landing page. The [Final URL suffix](https://support.google.com/google-ads/answer/9054021?hl=en) avoids the problem because it simply attaches your parameters to the end of whatever landing page is served.

| Setup | What it does | Risk with Final URL expansion or page feeds |
|---|---|---|
| Final URL suffix | Adds parameters such as UTM tags to the end of the landing page URL | Low, because it attaches to any expanded URL |
| Tracking template with `{lpurl}` | Builds the click URL around the final URL; with parallel tracking it loads in the background | Works only if the pattern is compatible, for example `{lpurl}?` or `{lpurl}&` |
| Static tracking template without `{lpurl}` | Points every click at one fixed URL | High, people may land on that static URL instead of the expanded page |

[Final URL expansion](https://support.google.com/google-ads/answer/16230205?hl=en) is turned on by default when you opt in to AI Max, and it needs text customization. Google says it only sends traffic to URLs that are relevant to the query and themed to your ad group. Pinned responsive search ad assets are not respected while it is on, which matters if you pin headlines for legal or brand reasons.

Page feeds have their own rules. Google's [page feed help page](https://support.google.com/google-ads/answer/7166527?hl=en) allows up to 100 page feeds per account and up to 20 custom labels per URL, says a crawl takes 2 to 14 days, and asks that feed URLs carry no tracking parameters. That last point is another reason to move UTM tags into the suffix.

If you already use the suffix at account level, the banner may never appear for you. If you rely on a third party click tracker in a tracking template, check with that vendor that its template uses `{lpurl}` in a supported pattern before you turn on Final URL expansion. This is our recommendation, not part of Google's announcement.

## Text guidelines are faster, but still a beta

The speed fix matters because [text guidelines](https://support.google.com/google-ads/answer/16489313?hl=en) are how you keep AI written ads on brand. Google calls them "an experimental beta" and says there may be limitations. They only work with text customization on.

You get two controls. Term exclusions block words or phrases, with up to 25 per campaign; they are not case sensitive and apply per language. Messaging restrictions set rules for what the generated text may say, with up to 40 per campaign. Restrictions also apply to existing text assets, which stop serving if they break a rule.

Google also warns that poorly written guidelines "may cause removal of a large number of good text customization assets". Faster processing means a bad rule now hurts sooner too. When you add a restriction, check the asset preview the same day rather than waiting for the weekly review.

## How to use the AI Max updates this week

Start with the new filter. Pull every campaign that uses AI Max or text customization into one view and check two things: where the tracking lives, and whether Final URL expansion is on. Any campaign with a tracking template and expansion turned on is the first one to fix.

Next, use the new report links. Open the Search terms report, which by default shows landing pages for AI Max campaigns, and click through the expanded URLs Google chose. You are looking for pages that should never receive paid traffic: careers pages, old offers, thin blog posts or URLs that now return errors. Add those as URL exclusions, which need both text customization and Final URL expansion to be on.

Google's reporting help also advises waiting at least two weeks after turning on AI Max before making changes such as adding negative keywords, so the system has data to learn from. The new links make the audit faster, but they do not change that advice.

If you want to see which AI feature drove results once the audit is done, our guide to the [Search insights AI Max report](/search-insights-ai-max-report/) covers the seven feature buckets. For separating AI Max clicks in your own analytics, the [search term matchtype ValueTrack parameter](/search-term-matchtype-valuetrack-ai-max/) is worth adding to the same Final URL suffix. Teams that edit in bulk can also check how [Google Ads Editor 2.14 handles AI Max](/google-ads-editor-2-14-ai-max-retention/).

Still deciding whether AI Max or Performance Max fits a campaign? Our comparison of [Search campaigns and Performance Max](/search-campaign-vs-performance-max/) sets out the trade offs. The Final URL expansion filter Google says is coming soon should make the same audit easier across a whole account.
