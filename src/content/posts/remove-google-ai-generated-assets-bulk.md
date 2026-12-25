---
title: "Remove Google AI-Generated Assets in Bulk: How It Works"
slug: "remove-google-ai-generated-assets-bulk"
date: "2026-12-25T06:40:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "AI Max", "Performance Max", "text customization", "assets"]
description: "A new Google Ads help page explains how to remove Google AI-generated assets in bulk from the Associations report. What it covers and what is still unclear."
focusKeyword: "remove google ai-generated assets"
takeaways:
  - "A new Google Ads help page says you can remove Google AI-generated and dynamic assets from several Search and Performance Max campaigns at once in the Associations report."
  - "Removing an asset from one ad stops it showing in other ads in the same campaign, and can help stop it serving as a final URL expansion."
  - "Another Google help page still says bulk removal of customized text assets is not possible inside Google Ads, so check your own account."
  - "Google's Performance Max page says a removed customized text asset is removed permanently, so review before you select everything."
image: "/images/covers/remove-google-ai-generated-assets-bulk.webp"
imageAlt: "Google Ads bulk removal of Google AI-generated assets"
format: "md"
---

Google Ads has published a help page that explains how to remove Google AI-generated assets in bulk. According to [Remove Google AI-generated assets](https://support.google.com/google-ads/answer/18764446?hl=en), you "can remove Google AI-generated assets from multiple campaigns directly in the 'Associations' report", instead of deleting them ad by ad.

[PPC Land covered the page on December 22, 2026](https://ppc.land/google-ads-lets-advertisers-bin-its-ai-written-copy-in-bulk/) and credited Hana Kobzová of PPC News Feed with spotting it. The page itself carries no date, and the rollout is not clear: [Search Engine Roundtable](https://www.seroundtable.com/google-ads-removing-ai-generated-assets-42811.html) wrote on December 23 that the option "does not seem to be available yet."

This matters most if you run Search campaigns with text customization or AI Max, or Performance Max, and you have been cleaning up Google's headlines one ad at a time.

## How to remove Google AI-generated assets in bulk

The help page lists two requirements. You need an active Search or Performance Max campaign, and the Associations report has to contain Google AI-generated or dynamic assets. The steps are short:

1. Go to the Associations report within the Assets menu.
2. Find the Google AI-generated or dynamic assets you want to remove.
3. Tick the checkbox next to the status button for each asset.
4. Select Remove, which applies the action to every selected asset.

![Four steps to remove Google AI-generated assets in bulk from the Associations report](/images/infographics/ig-remove-google-ai-generated-assets-bulk-1.webp)

Google pitches the feature as a time saver that lets you manage the whole campaign at once and keep control of brand content. The page talks about "text assets and dynamic assets" and "system-generated assets". It says nothing about images or video, and it does not name which dynamic asset types are included.

## What does a bulk removal actually reach?

Scope is set at campaign level. The page says: "If you remove an asset from one ad, it won't show up in other ads within the same campaign." It does not say the removal carries over to your other campaigns, so expect to repeat the job in each one.

The page adds that removing an asset "can also help prevent serving as a final URL expansion." If you have been watching Google send traffic to landing pages you did not pick, that line is worth noting. Our look at the [Search insights AI Max report](/search-insights-ai-max-report/) explains how to see which clicks came from final URL expansion in the first place.

<figure class="src-visual"><img src="/images/source/remove-google-ai-generated-assets-bulk-1.webp" alt="Google Ads campaign level asset report showing the Expanded final URL assets tab"><figcaption>The campaign level asset report, Expanded final URL assets tab, from Google's AI Max reporting help page. Image: <a href="https://support.google.com/google-ads/answer/16470459?hl=en" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

Before removing anything, find out which assets are Google's. Google's [reporting page for text customization](https://support.google.com/google-ads/answer/16739013?hl=en) says customized text assets carry "Google AI" in the "Added by" column, and that impressions, spend and conversions are reported for them. It suggests the campaign level asset report as the best view at scale, with the ad level report and combinations report as other options.

Permanence is the other thing to check. The new bulk page does not mention it. Google's [Performance Max text customization page](https://support.google.com/google-ads/answer/14337369?hl=en) is blunt: "When a Google customized text asset is removed, it is permanently removed." The single asset flow for Search also asks you to acknowledge that removal is permanent before you confirm. Treat a bulk removal the same way.

## Is the bulk option live in your account?

Google's own pages disagree. The [AI Max reporting help page](https://support.google.com/google-ads/answer/16470459?hl=en), in the version we read, still says "it isn't possible to remove Google customized text assets in bulk within Google Ads" and points to the Google Ads API and Google Ads Editor instead.

The Search text customization page offers a third route. It has a tip to view and remove customized text assets in bulk by opening Assets in the Campaigns menu, filtering by "Added by: Google AI", ticking the assets and selecting Remove.

So you may see one route, two, or none in the interface today. If the Associations report option is missing in your account, the filtered asset view and Editor are the fallbacks Google describes.

## Removing assets vs switching text customization off

Bulk removal cleans up what Google has already made. It does not stop Google from making more. Google's [text customization FAQ](https://support.google.com/google-ads/answer/16740321) also notes that the system already removes assets on its own "when it determines it won't perform after some time", including ones labeled "Low performance".

A few other facts from Google's pages shape the decision. Customized text assets do not count toward your 15 headlines and 4 descriptions. Campaigns that used text customization were set to be upgraded to AI Max from September 2026. In Performance Max, turning text customization off means generated assets are reported as "Removed" and no longer serve. Google's Search page suggests trying text guidelines, such as term exclusions and messaging restrictions, before you opt out completely.

Suggested assets are a separate route. Google's [suggested assets page](https://support.google.com/google-ads/answer/16683066) says assets you add from the suggested assets tab are treated as advertiser created, show "Advertiser" as the source and count toward your asset limits. They will not show up as Google AI assets in a removal sweep, and "rejected assets won't be suggested again for the same campaign."

Our recommendation, not Google's, is to match the control to the problem:

| Your situation | Control that fits | Where Google documents it |
|---|---|---|
| A handful of off-brand Google headlines across several campaigns | Bulk removal in the Associations report, if you have it | Remove Google AI-generated assets page |
| One bad asset in one ad | Single removal from the ad's asset details | Search text customization page |
| Google keeps writing claims you cannot make | Text guidelines first, then removal | Search text customization page |
| You want no Google written text at all | Turn text customization off ("Off: Use only assets I provide directly for my ads") | Text customization FAQ |
| Final URL expansion sends clicks to the wrong pages | Remove the expanded assets, then review final URL expansion settings | Remove Google AI-generated assets page |

If you are cleaning up after Google's recent automation pushes, such as [PMax image extraction turning on by default](/pmax-image-extraction-default/) or [Smart campaigns moving to Performance Max](/smart-campaigns-performance-max-upgrade/), export the asset report with its performance columns before you remove anything. Removed text assets do not come back, and those numbers are the only record of what Google's copy did for you. For a lighter touch on visuals, [Performance Max visual guidelines](/performance-max-visual-guidelines/) cover the image side.
