---
title: "Google AI Optimization Guide Absorbs the AI Features Page"
slug: "google-ai-optimization-guide-update"
date: "2026-12-03T06:40:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["AI optimization guide", "Google Search Central", "AI Overviews", "AI Mode", "googsrc"]
description: "The Google AI optimization guide now replaces the old AI features page, adding AI controls, Search Console AI data tips and the googsrc=ai-uk parameter."
focusKeyword: "google ai optimization guide"
takeaways:
  - "On December 2, 2026, Google removed the AI features and your website page. Its URL now redirects to the AI optimization guide."
  - "Google said the old page was mostly outdated and duplicated the guide."
  - "The guide gained a section on controlling how content appears in generative AI features and points to the attribution and analytics pages."
  - "A new googsrc=ai-uk parameter marks UK clicks from organic links in Search generative AI features, not from Google Ads."
  - "The guide still says llms.txt files, chunked content and AEO or GEO hacks are not needed for Google Search."
image: "/images/covers/google-ai-optimization-guide-update.webp"
imageAlt: "Google AI optimization guide update on Search Central"
updated: "2026-12-13T22:58:00+05:30"
format: "md"
---

Google now keeps its advice on AI search in one place: the Google AI optimization guide. On December 2, 2026, the [Search Central documentation updates log](https://developers.google.com/search/updates) recorded that Google "removed the AI features and your website page, which now redirects to the AI optimization guide." Google's reason was blunt: "The AI features page was mostly outdated and duplicated the AI optimization guide."

If you bookmarked the old page or cite it in client decks, the redirect sends you to [Optimizing your website for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), which shows "Last updated 2026-12-02 UTC". Nothing in the change affects rankings. What changed is which page counts as Google's current word on AI Overviews and AI Mode, so the useful question is how the new setup compares with the old one.

![Google AI optimization guide changes: AI features page retired on December 2, Search Console AI tips and googsrc=ai-uk added on December 1](/images/infographics/ig-google-ai-optimization-guide-update-1.webp)

## Old page versus the Google AI optimization guide

The consolidation came a day after Google shipped AI click data in Search Console, and the guide now ties the two together. Side by side:

| | Before December 2026 | Now |
|---|---|---|
| AI features and your website page | Separate page | Removed, redirects to the AI optimization guide |
| Controls for AI features | Not in the guide | New section in the guide |
| Search Console AI data | Impressions only | Clicks, CTR, query groups and impression share |
| UK clicks from AI features | No marker | googsrc=ai-uk on organic links |

According to the December 2 entry, the guide took three things from the retired page: a section "about controlling how your content appears in generative AI features", a link to Google's page on attribution and factuality in Search generative AI features, and information on identifying Search traffic in web analytics.

The control section opens by saying "Google supports a variety of ways that let you control how your content is used across Google's products", and links to the generative AI controls page we covered in [Google generative AI controls: new guide to AI opt outs](/google-generative-ai-controls/).

The guide now runs in this order: whether SEO still matters for generative AI search, foundational SEO practices (valuable non-commodity content, clear technical structure, local business and ecommerce details), mythbusting, measuring visibility in Search Console, controlling how content appears, agentic experiences, next steps, and where to ask questions.

## Impressions only versus clicks and query groups

Until December 1, the generative AI side of Search Console showed impressions. The update log for that day lists "clicks and CTR in the generative AI performance reports, AI query groups and impression share in the Insights report", plus reporting for platform properties and property groups. The product details are in the Search Central post [Deeper insights into your Search generative AI and property group performance in Search Console](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights), and our walkthrough is in [Search Console AI clicks now live](/search-console-ai-clicks-live/).

The guide explains the two new numbers. "Query groups show you what people searched for that led to your site appearing in AI Overviews and AI Mode." And "impression share shows how often generative AI responses for a query group included a link to your site." It also suggests a use: "If a page gets a relatively high click-through rate (CTR), look to understand its content and context."

## Referrer versus googsrc=ai-uk

Google also updated its page on [identifying Google Search traffic](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic). Clicks from Google Search arrive with an origin-only referrer, such as `https://www.google.com/` or a local Google domain. That tells you a visit came from Google, not which feature sent it.

For UK users, Google now adds `googsrc=ai-uk` to links clicked inside generative AI features, as in `https://example.com/ramen?googsrc=ai-uk`. The page says the parameter "is only added to organic links in Search generative AI features; it isn't added to links from Google Ads." It covers only part of this traffic, and Google points to the Search Console generative AI report for the full view. So the referrer tells you "Google", the parameter tells you "AI feature, UK, organic", and Search Console gives the totals.

## What did not change

The mythbusting section was not softened. On AI text files such as [llms.txt](/llms-txt-explained/), the guide says: "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search." Keeping those files for other services is fine, but they neither help nor hurt in Google Search. A Google Cloud blog post that later urged sites to publish llms.txt was [pulled by Google](/google-cloud-llms-txt-post-pulled/).

On chunking: "There's no requirement to break your content into tiny pieces for AI to better understand it." The section also lists rewriting content for AI, chasing inauthentic mentions and overfocusing on structured data. The next steps section tells site owners to "continue prioritizing foundational SEO best practices over "AEO/GEO hacks"", and elsewhere the guide says optimizing for generative AI search "is optimizing for the search experience, and thus still SEO."

## Which source to use for which job

Our recommendations, based on the updated pages. Read the left column for the task and use the source on the right.

| If you need to | Use | Watch out for |
|---|---|---|
| Cite Google's AI search advice in SOPs, audits or client reports | The AI optimization guide URL | Links to the old AI features page now redirect |
| Change snippet or AI settings | The guide's control section, then the generative AI controls page | Pair it with the [Google Search ranking hub](/google-search-ranking-hub/) so the team uses current pages only |
| See clicks and CTR from AI Overviews and AI Mode | Search Console generative AI performance report | Where CTR is high, study the page, as the guide suggests |
| See which searches surface your site in AI answers | Insights report: AI query groups and impression share | These roll out by property, so yours may not have them yet |
| Segment UK visits from AI features in analytics | Landing page URLs containing `googsrc=ai-uk` | A partial count, never a total |
| Measure Google Ads clicks | Your Ads reporting | The parameter only appears on organic links |
| Decide on llms.txt or chunking projects for Google | The mythbusting section | Google says they are not needed; start with [how to get cited in AI Overviews](/ai-overviews-clicks-how-to-get-cited-2026/) instead |

