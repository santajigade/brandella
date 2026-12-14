---
title: "Bing AI Grounding Preferences: Key Dates From December 15"
slug: "bing-ai-grounding-preferences"
date: "2026-12-14T06:55:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Bing", "Bing Webmaster Tools", "AI grounding", "NoArchive", "GEO"]
description: "Bing AI grounding preferences replace NoArchive and NoCache for AI use. From December 15 sites can set a temporary preference; the deadline is March 1, 2027."
focusKeyword: "bing ai grounding preferences"
takeaways:
  - "Microsoft separates AI training from AI grounding, and both can be set without changing eligibility for traditional Bing search results."
  - "Grounding has three values: Allow (the default), DisallowExtended for Microsoft products only, and Disallow."
  - "From December 15, 2026, NoArchive and NoCache sites can record a temporary grounding preference in Bing Webmaster Tools."
  - "Microsoft starts honouring the new preferences on February 1, 2027, and legacy sites should finish the switch before March 1, 2027."
image: "/images/covers/bing-ai-grounding-preferences.webp"
imageAlt: "Bing AI grounding preferences timeline"
format: "md"
---

Bing AI grounding preferences reach their first milestone this week. From December 15, 2026, sites that use the old NoArchive or NoCache tags can record a temporary grounding preference in Bing Webmaster Tools while they move to Microsoft's new page level controls. Microsoft repeated the dates in a December 9 post, [GEO in 2026: What's changed, what still works](https://about.ads.microsoft.com/en/blog/post/december-2026/geo-in-2026-whats-changed-what-still-works), by Krishna Madhavan, Principal Product Manager at Microsoft Bing.

If your site has never used NoArchive or NoCache, nothing is forced on you. If it has, those tags stop meaning what they used to for AI, and doing nothing can leave your content more open to AI use than you intended.

## Bing AI grounding preferences, date by date

Microsoft first set out the change on October 30, 2026, in [Your content, your choice: clearer preferences for training and grounding](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/). Search Engine Roundtable [quoted Madhavan](https://www.seroundtable.com/microsoft-bing-ai-controls-42429.html) describing "newer, simpler, and clearer preferences that allow you to make choices about training, grounding, or both while remaining eligible for Bing search results." We first touched on them in our piece on [turning off AI answers in Bing](/bing-turn-off-ai-answers-search/).

### October 30, 2026

The announcement splits two uses of web content. Training means "using content to train future generative AI models." Grounding means "using content to help inform AI-generated responses." According to the December post, you can express each preference independently "without changing their eligibility for traditional Bing search results, subject to normal crawling and indexing requirements."

### December 15, 2026

Eligible sites using NoArchive or NoCache can record a temporary grounding preference in Bing Webmaster Tools. Microsoft says legacy sites that want to keep grounding restrictions need both this temporary setting and the new page level preference.

### February 1, 2027

"Starting February 1, 2027, Microsoft will honor these new preferences as it crawls content." A preference only takes effect once Bingbot recrawls the page, so the timing for each URL depends on its crawl.

### March 1, 2027

Sites that use NoArchive or NoCache and want to keep training or grounding restrictions "should complete the applicable transition steps before March 1, 2027." [Relevant Audience's reading of Microsoft's notes](https://www.relevantaudience.com/geo/bing-ai-grounding-controls-replace-noarchive-nocache/) adds that pages with the old tags and no temporary preference default to Allow for grounding after that date, until Microsoft recrawls them and finds a new setting. The same summary says temporary grounding preferences expire on September 30, 2027.

## Allow, DisallowExtended or Disallow?

Grounding has three values, and Microsoft is blunt about the cost of each.

![Comparison of the three Bing AI grounding preference values and where content can be used](/images/infographics/ig-bing-ai-grounding-preferences-1.webp)

Allow is the default and needs no action. Microsoft says it "offers the highest possibility of AI and agentic visibility", while noting that allowing grounding "doesn't guarantee inclusion, citations, or traffic."

DisallowExtended keeps content available to Microsoft operated products, which the post lists as AI Mode, AI Overview, Copilot and Microsoft 365, but not to third party grounding services such as Web IQ and the grounding API in Foundry. Microsoft says it "reduces AI visibility for content significantly." We covered what [Web IQ opening to all developers](/microsoft-web-iq-broadly-available/) means for publishers last month.

Disallow keeps content out of generated responses altogether. Microsoft calls it "highly limiting."

Grounding is set at page level. Relevant Audience reports the syntax as a Bingbot meta tag or an X-Robots-Tag header with values such as ai-grounding:disallow, and a robots.txt group for training. Confirm the exact strings in Bing's own documentation before deploying. If you only need header based controls for PDFs and other files, our [X-Robots-Tag guide](/what-is-x-robots-tag-when-to-use-it/) explains how headers work. A robots.txt block on Bingbot still stops crawling either way.

## Why Microsoft is making the case for Allow

The December post makes the commercial case for Allow. It cites Adobe Analytics data showing that shoppers who reached US retail sites through AI converted 68% better than other visitors on Black Friday 2026, up from 38% in 2025.

<figure class="src-visual"><img src="/images/charts/chart-bing-ai-grounding-preferences-1.webp" alt="Bar chart of the conversion advantage of AI referred shoppers on Black Friday 2025 and 2026"><figcaption>Chart: Brandella Journal, Adobe Analytics figures as cited by <a href="https://about.ads.microsoft.com/en/blog/post/december-2026/geo-in-2026-whats-changed-what-still-works" rel="nofollow noopener" target="_blank">Microsoft Advertising</a></figcaption></figure>

The rest of the post explains what agents need from a page. It names three crawler errors Microsoft keeps seeing: robots.txt rules that block Bingbot by accident, CDN and firewall settings that stop Bingbot, and wrong noindex directives. It asks for facts stated with their conditions, using "Quiet on carpet; audible on hard floors such as tile" over "Quiet cat toy", in self contained HTML rather than images or PDFs. It warns that agents split one request into several queries, so pages should cover related attributes, not single keywords. And it says outdated price or availability can cost a sale, because "a well-designed agent will not commit to what it cannot support."

On measurement, Microsoft points to the AI Performance report in Bing Webmaster Tools for cited pages and grounding queries, including Citation Share, plus Intents, Topics and the Topics Portfolio beta. Microsoft Clarity adds AI Visibility and a Citations dashboard. Its line on the difference: "Rankings tell you where you appear. Citations tell you whether you were used."

## What we would do before March

Start by checking whether NoArchive or NoCache appear anywhere on your site, in meta tags or headers. If they don't, your content stays on Allow for grounding and you only need to decide whether you want to restrict training or grounding at all.

If they do, decide what those tags were meant to protect. A publisher that used NoArchive to stop cached copies may be happy on Allow for grounding. One that wanted content kept out of AI answers should add the new page level grounding preference and record the temporary preference in Bing Webmaster Tools from December 15, then confirm the change in the next crawl. Our [Bing Webmaster Tools guide](/bing-webmaster-tools-complete-guide/) walks through verifying a site if you haven't yet.

Either way, use IndexNow to tell Bing about changed pages. Microsoft says it "doesn't guarantee an immediate recrawl or updated AI response," but it is a signal you control, and our [IndexNow explainer](/indexnow-explained-can-it-help-google-index-faster/) shows which engines use it. Then watch the AI Performance report through February. Microsoft also suggests comparing grounding queries with your search terms to find gaps, and using Intents, Topics and Topics Portfolio to see which themes you are cited for and which pages are indexed but rarely cited. If cited pages drop after a restrictive switch, that is the visibility loss Microsoft warned about.
