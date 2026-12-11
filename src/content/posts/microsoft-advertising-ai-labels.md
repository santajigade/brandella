---
title: "Microsoft Advertising AI Labels: Declare AI Images and Video"
slug: "microsoft-advertising-ai-labels"
date: "2026-11-21T22:00:00+05:30"
author: "santajigade"
categories: ["paid-media", "display-advertising"]
primaryCategory: "display-advertising"
tags: ["Microsoft Advertising", "AI labels", "AI-generated ads", "ad transparency", "Bing Ads"]
description: "Microsoft Advertising AI labels are now generally available: declare AI images and video, add a visible watermark and check detection signals. What to do."
focusKeyword: "microsoft advertising ai labels"
takeaways:
  - "Microsoft says its AI content transparency controls are now generally available for declaring AI-generated images and video in ads."
  - "You can ask for a visible AI watermark where supported, across Product, Multimedia, Audience, Display, Video and Performance Max assets."
  - "In the Campaign Management API a label cannot be cleared once set, so declare carefully."
  - "Microsoft's AI detection signal is a reference only; advertisers stay responsible for their own declarations and local disclosure laws."
image: "/images/covers/microsoft-advertising-ai-labels.webp"
imageAlt: "Microsoft Advertising AI labels for AI-generated ad images and video"
updated: "2026-12-11T12:49:00+05:30"
format: "md"
---

Microsoft Advertising AI labels are now live for every advertiser. In its [November 2026 product roundup](https://about.ads.microsoft.com/en/blog/post/november-2026/put-ai-to-work-engaging-customers-in-more-places-whats-new-in-microsoft-advertising-this-november), published on November 19, Microsoft wrote: "AI content transparency controls are now generally available in Microsoft Advertising." You can now declare AI-generated image and video content and manage visible labels on supported ad formats.

If you make ad creative with AI image or video tools and run it on Bing, the Microsoft Audience Network or Performance Max on Microsoft, this applies to you. Microsoft gives the reason itself: "Governments are also passing laws that may require labels on some AI-generated content."

![Microsoft Advertising AI labels: three controls and the supported ad formats](/images/infographics/ig-microsoft-advertising-ai-labels-1.webp)

## What do Microsoft Advertising AI labels look like, and where do they show?

[Search Engine Roundtable](https://www.seroundtable.com/bing-ads-made-with-ai-label-42579.html) reported on November 20 that the visible label sits in the corner of the image and reads "Made with AI". Microsoft's own post calls them AI labels and says watermark size and placement can vary by ad format, placement and serving environment.

Supported formats are Product Ads, Multimedia Ads, Audience Ads, Display Ads, Video Ads and assets in Performance Max campaigns. The example image in Microsoft's post also shows labels on Text Ads with Image Extensions. Microsoft adds that the available controls may vary by ad format and workflow.

<figure class="src-visual"><img src="/images/source/microsoft-advertising-ai-labels-1.webp" alt="AI labels shown in Product Ads, Multimedia Ads and Text Ads with Image Extensions"><figcaption>Image: <a href="https://about.ads.microsoft.com/en/blog/post/november-2026/put-ai-to-work-engaging-customers-in-more-places-whats-new-in-microsoft-advertising-this-november" rel="nofollow noopener" target="_blank">Microsoft Advertising</a></figcaption></figure>

Microsoft's post does not say labels are added automatically. It describes three controls, and the first one is yours to use. You declare whether an asset includes AI-generated content and, where supported, choose a visible watermark. You can do that for one asset or many in the Ads Studio Library, or through the Microsoft Advertising APIs and product feeds. The third control is Microsoft's AI detection signal, offered "as a helpful reference for supported assets", while you still decide on and remain responsible for your own declarations.

## Which declaration value should you pick?

The [AI transparency guide on Microsoft Learn](https://learn.microsoft.com/en-us/advertising/guides/ai-transparency?view=bingads-13) shows the mechanics. Each image or video asset in the Campaign Management API has a property called `AdvertiserAILabel`, and the same idea exists in hotel property feeds and Microsoft Merchant Center product offers.

| Value | What it means |
| --- | --- |
| `AIWithVisibleWatermark` | The asset contains AI-generated content and you request a visible AI watermark where supported |
| `AIContent` | The asset contains AI-generated content, but no visible watermark is requested |
| `NoAIContent` | You declare the asset does not contain AI-generated content |

`AIWithVisibleWatermark` asks Microsoft to add a watermark. It does not mean the file already has one.

The bigger catch is permanence. In the Campaign Management API, "After a label has been set, it cannot be cleared." Setting `NoAIContent` later is a new declaration, not a way to remove the label. Merchant Center works differently: an omitted or empty `advertiser_ai_label` attribute clears the declaration to null, and the field only works when the OfferAdvertiserAILabel store pilot is enabled.

The guide also opens with "Not everyone has this feature yet", even though the blog post calls the controls generally available. If the option is missing from your account or API version, that may be why.

## Can you rely on Microsoft's AI detection signal?

Only as a second opinion. Microsoft exposes a read-only property, `SystemAIDetectionSignal`, which can return `MicrosoftAIGenerated` (the asset was made with Microsoft AI), `AISignatureDetected` (an AI-content signature was found) or `NoSignalDetected`.

Be careful with that last value. Microsoft's guide says `NoSignalDetected` "does not establish that the asset contains no AI-generated content." An image edited with a tool that leaves no signature can still count as AI content, and the declaration is still yours to make.

Google is moving the same way. We covered how [Google Ads AI labels expanded to California, South Korea and Vietnam](/google-ads-ai-labels-expand-california-korea-vietnam/), and why [an AI label will not save an ad that breaks the impersonation policy](/google-ads-ai-impersonation-policy/). A label is a disclosure. The normal ad policies still apply.

## How should you roll this out across your account?

This is Brandella's advice, not Microsoft's.

![What to do now about Microsoft Advertising AI labels: five steps](/images/infographics/ig-microsoft-advertising-ai-labels-2.webp)

Start with an inventory. Go through the Ads Studio Library and note every image and video asset that came from an AI tool, including product shots retouched with generative fill and backgrounds made by AI. Then set a policy per brand for which assets get `AIWithVisibleWatermark` and which get `AIContent`. Base that on the disclosure laws in the countries you target, because Microsoft says you remain "responsible for making sure your ads follow local laws and disclosure rules." Microsoft's post does not say which countries require labels, so that check is on you for each market.

Next, compare Microsoft's detection signal with your list. If Microsoft flags an asset you thought was clean, find out why before you declare anything. Since API labels cannot be cleared, try the declarations on a few assets first, and only then bulk update through the API or the Ads Studio Library.

Shopping advertisers have one extra step. If your store is in the pilot, add the `advertiser_ai_label` attribute to your product feed, and remember that a full Content API update replaces the whole offer.

If you also run Performance Max on Google, keep one AI asset register for both platforms rather than two. Our guide to [Performance Max visual guidelines](/performance-max-visual-guidelines/) covers how Google lets you steer AI-made images, and the [Microsoft Advertising automated bidding upgrade](/microsoft-advertising-automated-bidding-upgrade/) from the same week is worth a read if you manage Microsoft campaigns.
