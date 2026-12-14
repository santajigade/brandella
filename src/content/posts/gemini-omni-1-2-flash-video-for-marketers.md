---
title: "Gemini Omni 1.2 Flash Brings 15 Second AI Video for Marketers"
slug: "gemini-omni-1-2-flash-video-for-marketers"
date: "2026-11-07T09:48:00+05:30"
updated: "2026-12-14T12:50:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Gemini Omni", "AI video", "Google DeepMind"]
description: "Gemini Omni 1.2 Flash makes 15 second AI video clips at a 30% lower price. What changed, where it works, and how marketers should test it."
focusKeyword: "gemini omni 1.2 flash"
takeaways:
  - "Google released Gemini Omni 1.2 Flash on November 5, 2026, generating and editing video clips from 3 to 15 seconds, up from 10 seconds."
  - "The model costs 30% less than Omni 1.1, at $0.07 per second for 720p via the Gemini API, about $1.05 per 15 second clip."
  - "It is available in Google Ads asset studio, Google Vids, the Gemini app, Flow, the Gemini API and Google Cloud."
  - "Google says it keeps faces, packaging text and brand colors more consistent and supports multi-turn edits, but still struggles with fast action and complex physics."
  - "Marketers should draft at low resolution, review clips carefully, label AI assets in Google Ads and test them against real footage on conversions."
image: "/images/covers/gemini-omni-1-2-flash-video-for-marketers.webp"
imageAlt: "Gemini Omni 1.2 Flash AI video model for marketers"
format: "md"
---

Google released Gemini Omni 1.2 Flash on November 5, 2026, an update to its video generation and editing model. According to the [official Google announcement](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) by Anish Nangia, a product manager at Google DeepMind, the model can now generate and edit clips up to 15 seconds long, up from 10 seconds in Omni 1.1, and it costs 30% less.

<figure class="src-visual"><img src="/images/source/gemini-omni-1-2-flash-video-for-marketers-1.webp" alt="Google launch image for Gemini Omni 1.2 Flash surrounded by frames from generated videos"><figcaption>Image: <a href="https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

Fifteen seconds is a common length for short form ad placements, and the model now sits inside tools many marketing teams already use, including Google Ads asset studio, Google Vids and the Gemini API. The numbers Google has published say a lot about what it is good for, so we start there.

## Gemini Omni 1.2 Flash by the numbers

The headline change is length. Clips can run from 3 to 15 seconds, set in one second steps.

<figure class="src-visual"><img src="/images/charts/chart-gemini-omni-1-2-flash-video-for-marketers-1.webp" alt="Bar chart of maximum clip length: 10 seconds for Omni 1.1 Flash and 15 seconds for Omni 1.2 Flash"><figcaption>Chart: Brandella Journal, data from <a href="https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

The rest of the specification is spread across Google's announcement and the [Gemini Omni 1.2 Flash page in the Google Cloud documentation](https://docs.cloud.google.com/gemini/platform/models/gemini/omni-1-2-flash). We pulled the figures that matter for ad and social work into one table.

| Spec | Figure | Source |
|---|---|---|
| Output length, generate or edit | 3 to 15 seconds (3 to 10 when you set first and last frames) | Google Cloud docs |
| Longest clip in Omni 1.1 | 10 seconds | Google announcement |
| Price via the Gemini API | $0.07 per second at 720p, 30% below Omni 1.1 | Google announcement |
| Resolutions | 360p, 720p, 1080p, 4K | Google Cloud docs |
| Aspect ratios | 16:9 and 9:16 | Google Cloud docs |
| Reference images | Up to 10 per prompt | Google Cloud docs |
| Reference videos | Up to 3 per prompt; motion clips up to 3 seconds | Cloud docs, announcement |
| Video you can upload to edit | Up to 15 seconds | Google Cloud docs |
| Model ID and status | `gemini-omni-1.2-flash`, generally available | Google Cloud docs |
| Retirement date | November 5, 2027 or later | Google Cloud docs |

Two rows stand out for marketers. The 9:16 option covers vertical placements such as Shorts and Stories without a separate tool. And ten reference images per prompt is enough for a product from several angles plus logo and color references in one request.

## What a 15 second clip costs

Google gives one price: $0.07 per second for 720p video through the Gemini API. A full 15 second 720p clip therefore works out to about $1.05 per generation (our own arithmetic). The announcement does not list prices for 360p, 1080p or 4K, so check the [Gemini API pricing page](https://aistudio.google.com/docs/pricing#gemini-omni-1.2-flash) before you budget for higher resolutions.

You will rarely get a usable clip on the first try, so budget for several drafts and edits per finished asset. Google's own suggested workflow helps here: draft at 360p or 720p, fix details with follow up edits instead of regenerating, then upscale only the final clip to 1080p or 4K. Inside Google Vids, Google says 15 second clips come at no additional cost for people with a Google account or Workspace subscription, which makes it the cheapest place to experiment.

## Where marketers can use it

The announcement lists these surfaces:

- Google Ads asset studio, where Google says advertisers can scale video campaigns with the model.
- Google Vids, with 15 second clips at no additional cost.
- The Gemini app, where 15 second videos are rolling out to Google AI Ultra subscribers.
- Flow, for directing scenes and multi-turn edits.
- The Gemini API and Google AI Studio, generally available.
- Google Cloud, through an enterprise API covered in the [Google Cloud announcement](https://cloud.google.com/blog/products/ai-machine-learning/gemini-omni-1-2-flash-generally-available). The Cloud docs list the model in the global location only.

If your team runs [Demand Gen campaigns](/demand-gen-campaigns-explained/) or YouTube heavy Performance Max, asset studio is the route to watch, because it puts generation next to the campaign itself.

## Claimed gains, and the gaps Google admits

Most of Google's other claims are about control, which is usually where AI video falls apart for brand work. Google says the model shows less drift or morphing from the first frame to the last, and keeps faces, garments, packaging text and brand colors consistent across angles. It supports multi-turn edits on the same clip, such as swapping a product or background, changing lighting or switching aspect ratio. Dialogue is more natural, with clearer lip-sync and support for several speakers, and the camera can make continuous moves such as orbits, zoom-outs and FPV style flythroughs with fewer jump cuts.

These are Google's descriptions, not measured results, and Google is open about the limits. The announcement says work continues on fast sports action, rapid scene changes and complex physics. The [Gemini Omni 1.2 Flash model card](https://deepmind.google/models/model-cards/gemini-omni-1-2-flash/) adds that the model can change people's speech and that Google is restricting that capability for now. One detail differs by surface: the announcement describes voice references, while the Cloud docs list audio input as not supported there.

Every output carries an imperceptible [SynthID](https://deepmind.google/models/synthid/) watermark. That helps platforms identify AI content, but it does not do your disclosure work. Google Ads now shows visible AI labels in more regions when assets are marked as AI created or edited, which we covered in [Google Ads AI labels now show in California, South Korea and Vietnam](/google-ads-ai-labels-expand-california-korea-vietnam/). Any Omni clip in an ad should carry that label.

## A test plan before it reaches a live campaign

This is our recommendation, not Google guidance: treat the model as a prototyping tool first and a production tool second.

Pick one low risk use, such as product showcase clips, background loops for social posts or concept boards for a shoot, rather than a hero brand ad. Build a reference pack of approved product shots, logo and color references and one or two short motion clips, then test Google's consistency claim against your own packaging. Draft cheap and upscale only what passes review.

Review every clip for product accuracy, on screen text, hands and faces, and anything that could mislead a buyer. A clip that changes how your product looks is a compliance risk, not just a quality issue. Then run AI clips against your existing creative in a controlled test and judge on conversions, not views; our [creative video marketing ideas](/7-creative-video-marketing-ideas/) can help you plan variants. Agree in writing who can generate, who approves, and where AI video is off limits, such as testimonials or anything showing real customers.

## What to watch next

The numbers point to a model built for short, vertical or horizontal ad cuts made from a stack of reference images, not for long films or fast action. The prices still missing for 360p, 1080p and 4K, and how quickly asset studio access widens, will decide how far teams can push it. If you are still mapping which tools belong in your stack, see our guide to [AI tools for marketers](/ai-tools-for-marketers/), and for the basics of how these models work, [large language models explained](/large-language-models-explained/).
