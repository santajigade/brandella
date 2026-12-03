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
format: "md"
---

Google now keeps its advice on AI search in one place: the Google AI optimization guide. On December 2, 2026, the [Search Central documentation updates log](https://developers.google.com/search/updates) recorded that Google "removed the AI features and your website page, which now redirects to the AI optimization guide." Google's reason was blunt: "The AI features page was mostly outdated and duplicated the AI optimization guide."

If you bookmarked the old page or cite it in client decks, the redirect sends you to [Optimizing your website for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), which shows "Last updated 2026-12-02 UTC". Nothing in the change affects rankings. What changed is which page counts as Google's current word on AI Overviews and AI Mode.

The consolidation came a day after Google shipped AI click data in Search Console, and the guide now ties the two together.

![Google AI optimization guide changes: AI features page retired on December 2, Search Console AI tips and googsrc=ai-uk added on December 1](/images/infographics/ig-google-ai-optimization-guide-update-1.webp)

## What moved into the Google AI optimization guide

According to the December 2 entry, the guide picked up three things from the retired page:

- a section "about controlling how your content appears in generative AI features"
- a link to Google's page on attribution and factuality in Search generative AI features
- information on identifying Search traffic in web analytics

The control section opens by saying "Google supports a variety of ways that let you control how your content is used across Google's products", and links to the generative AI controls page we covered in [Google generative AI controls: new guide to AI opt outs](/google-generative-ai-controls/).

The guide now runs in this order: whether SEO still matters for generative AI search, foundational SEO practices (valuable non-commodity content, clear technical structure, local business and ecommerce details), mythbusting, measuring visibility in Search Console, controlling how content appears, agentic experiences, next steps, and where to ask questions.

| | Before December 2026 | Now |
|---|---|---|
| AI features and your website page | Separate page | Removed, redirects to the AI optimization guide |
| Controls for AI features | Not in the guide | New section in the guide |
| Search Console AI data | Impressions only | Clicks, CTR, query groups and impression share |
| UK clicks from AI features | No marker | googsrc=ai-uk on organic links |

## Search Console tips added on December 1

The day before, Google added tips for the new generative AI reporting in Search Console. The update log lists "clicks and CTR in the generative AI performance reports, AI query groups and impression share in the Insights report", plus reporting for platform properties and property groups. The product details are in the Search Central post [Deeper insights into your Search generative AI and property group performance in Search Console](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights), and our walkthrough is in [Search Console AI clicks now live](/search-console-ai-clicks-live/).

The guide explains the two new numbers. "Query groups show you what people searched for that led to your site appearing in AI Overviews and AI Mode." And "impression share shows how often generative AI responses for a query group included a link to your site." It also suggests a way to use them: "If a page gets a relatively high click-through rate (CTR), look to understand its content and context."

## The googsrc=ai-uk parameter

Google also updated its page on [identifying Google Search traffic](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic). Clicks from Google Search arrive with an origin-only referrer, such as `https://www.google.com/` or a local Google domain. That tells you a visit came from Google, not which feature sent it.

For UK users, Google now adds `googsrc=ai-uk` to links clicked inside generative AI features, as in `https://example.com/ramen?googsrc=ai-uk`. The page says the parameter "is only added to organic links in Search generative AI features; it isn't added to links from Google Ads." It also says the parameter covers only part of this traffic, and that the Search Console generative AI report gives the full view.

## What the guide still says you don't need

The mythbusting section was not softened. On AI text files such as [llms.txt](/llms-txt-explained/), the guide says: "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search." Keeping those files for other services is fine, but they neither help nor hurt in Google Search.

On chunking: "There's no requirement to break your content into tiny pieces for AI to better understand it." The section also lists rewriting content for AI, chasing inauthentic mentions and overfocusing on structured data. The next steps section tells site owners to "continue prioritizing foundational SEO best practices over "AEO/GEO hacks"", and elsewhere the guide says optimizing for generative AI search "is optimizing for the search experience, and thus still SEO."

## What SEOs should do now

These steps are our recommendations, based on the updated pages.

1. Replace links to the old AI features page in your SOPs, audits and client reports with the AI optimization guide URL.
2. Read the new control section before anyone changes snippet or AI settings. Pair it with the [Google Search ranking hub](/google-search-ranking-hub/) so the team works from current pages only.
3. Open the generative AI performance report in Search Console and note clicks and CTR for your top pages. Where CTR is high, study what those pages do well, as the guide suggests.
4. Check the Insights report for AI query groups and impression share as they roll out to your property.
5. If you have UK traffic, set up a segment or filter in your analytics tool for landing page URLs containing `googsrc=ai-uk`. Treat it as a partial count, not a total.
6. Make sure Google Ads reports don't expect the parameter. It only appears on organic links.
7. Park any project built only around llms.txt files or chunking for Google. Spend that time on the content and technical basics the guide lists, starting with the points in [how to get cited in AI Overviews](/ai-overviews-clicks-how-to-get-cited-2026/).

![Seven steps after the Google AI optimization guide update, from replacing old links to filtering googsrc=ai-uk traffic](/images/infographics/ig-google-ai-optimization-guide-update-2.webp)

## FAQ about the Google AI optimization guide

### Does the old AI features page still exist?

No. Google removed it on December 2, 2026, and its URL redirects to the AI optimization guide.

### Did Google change how AI Overviews or AI Mode rank pages?

The update log describes a documentation change only. Google gives no sign that rankings changed with it.

### Will googsrc=ai-uk show all my AI feature traffic?

No. Google says it covers UK users and only part of the traffic. Use the Search Console generative AI report for the full picture.

### Do I need llms.txt for Google AI Overviews?

No. The guide says you don't need AI text files or Markdown versions to appear in Google Search, though keeping them for other services is fine.
