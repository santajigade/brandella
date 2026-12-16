---
title: "Turn Off AI Answers in Bing: Extension and -ai Operator Explained"
slug: "bing-turn-off-ai-answers-search"
date: "2026-11-12T18:00:00+05:30"
author: "santajigade"
categories: ["seo"]
primaryCategory: "seo"
tags: ["Bing", "AI answers", "Copilot", "AI search", "Bing Webmaster Tools"]
description: "Bing users can now turn off AI answers in Bing with a preview extension or the -ai operator. What changed, what it means for SEO and what to track."
focusKeyword: "turn off ai answers in bing"
takeaways:
  - "Microsoft announced on November 11, 2026 that searchers can turn off AI answers in Bing with an extension or the -ai operator."
  - "The Microsoft Bing AI Search Choice extension is a preview for Chrome and Edge and also sets Bing as the default search engine."
  - "Adding -ai to any Bing query returns results without AI generated answers, with no install needed, but it works one query at a time."
  - "SEO teams can run queries with and without -ai to compare visibility in AI answers and classic results."
  - "Bing's separate AI training and grounding preferences take effect from February 1, 2027, and sites have until March 1, 2027 to publish them."
image: "/images/covers/bing-turn-off-ai-answers-search.webp"
imageAlt: "Turn off AI answers in Bing with the AI Search Choice extension or the -ai operator"
updated: "2026-12-16T12:43:00+05:30"
format: "md"
---

Microsoft now gives searchers two ways to turn off AI answers in Bing: a preview browser extension called Microsoft Bing AI Search Choice, and a simple -ai operator added to the end of a query. Both return Bing results without AI generated answers. For SEO teams, the operator also turns out to be a handy measuring tool.

## Why Bing added an off switch

The options were set out in a Bing blog post titled [Your choice: Turn AI answers on or off in Bing](https://blogs.bing.com/search/2026/11/your-choice-turn-ai-answers-on-or-off-in-bing/), dated November 11, 2026. The post says plainly that "Bing users should have a choice in how they search." [Search Engine Roundtable](https://www.seroundtable.com/bing-turn-off-ai-search-setting-42520.html) reported that Bing's Jordi Ribas reshared the news on X, saying there had been much interest in the feature.

<figure class="src-visual"><blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/JordiRib1/status/2120638041882517867"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script><figcaption>Post: <a href="https://x.com/JordiRib1/status/2120638041882517867" rel="nofollow noopener" target="_blank">Jordi Ribas, Microsoft, on X</a></figcaption></figure>

It is a small product change, but it is a reminder that some searchers will deliberately choose the classic results page.

## Two ways to turn off AI answers in Bing, neither in settings

The first route is the extension. According to Bing, Microsoft Bing AI Search Choice is available for Google Chrome and Microsoft Edge and adds a toggle that switches AI generated answers on or off for all Bing searches in that browser. Installing it also makes Bing the default search engine there. It is a preview, and Microsoft says its features may change based on feedback.

The second route needs no install. Add -ai to any Bing query and Bing returns results without AI generated answers, one query at a time. Bing's own example is searching "why is the sky blue -ai" instead of "why is the sky blue".

![Two ways to turn off AI answers in Bing compared](/images/infographics/ig-bing-turn-off-ai-answers-search-1.webp)

What is missing is a regular switch inside Bing's own search settings. Search Engine Roundtable points out that Bing previously offered a setting to disable Copilot responses and later removed it, and its author questioned why the choice is not back in settings. A per query operator and a browser extension are power user tools, so most searchers will keep seeing AI answers by default. Do not expect Bing traffic to behave differently overnight.

## What the -ai operator shows SEO teams

For most sites Bing sends less traffic than Google, but in our view it is still worth tracking on its own, and this change is more useful for measurement than for traffic.

Run the same query with and without -ai and you get the classic blue links view next to the AI view. That shows whether your page is visible in one, both or neither. A page can rank well in classic results and still be skipped in the AI answer, or the reverse, because ranking and being cited are different jobs. Our guide on [how to increase AI search citations](/how-to-increase-ai-search-citations/) covers the content side of earning those mentions.

Choice also cuts both ways. Searchers who opt out of AI see more traditional results, which can help sites that lose clicks to AI summaries. We looked at that click pressure in [AI Overviews are eating your clicks](/ai-overviews-clicks-how-to-get-cited-2026/).

## The publisher side of the same choice

The extension and operator are the user side. Microsoft has also been working on the publisher side. In an October 30, 2026 post, [Your content, your choice](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/), Bing explained new separate preferences for AI training and AI grounding.

Training can be blocked site wide in robots.txt or per page with a meta tag or X-Robots-Tag header, while grounding is set at page level with Allow, DisallowExtended or Disallow. Bing says the new preferences take effect from February 1, 2027 as it crawls, and sites have until March 1, 2027 to publish them. Our guide to [Bing AI grounding preferences](/bing-ai-grounding-preferences/) walks through each date, and our [robots.txt guide](/robots-txt-complete-guide/) covers the file itself.

Search engines are under pressure from users who want classic results and from publishers who want control over how their content feeds AI. For now, Bing's answer is choice through add ons rather than a default switch.

## What to do this month

These are our recommendations, not official Microsoft guidance. The aim is to measure visibility in both the AI layer and the classic results, and to set your AI preferences on purpose rather than by default.

![What SEO teams should do now about Bing AI answers](/images/infographics/ig-bing-turn-off-ai-answers-search-2.webp)

- Pick 20 money queries from the query report in [Bing Webmaster Tools](/bing-webmaster-tools-complete-guide/).
- Search each one normally and again with -ai, and note whether your page appears in the AI answer, the classic results, or both.
- Where you rank in classic results but are missing from the AI answer, check that the page answers the question in its first lines and has clear headings.
- Recheck monthly in a simple sheet: date, query, cited in AI answer yes or no, classic position.
- Decide on training and grounding, and plan the robots.txt and meta tag changes before March 1, 2027.
- Hold off on moving budget or content priorities until the data shows a shift, since opt out tools that need an operator or an extension will reach a minority of users.
