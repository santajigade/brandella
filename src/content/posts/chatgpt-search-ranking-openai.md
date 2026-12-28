---
title: "ChatGPT Search Ranking: OpenAI Names Its 3 Signals"
slug: "chatgpt-search-ranking-openai"
date: "2026-12-28T17:44:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["ChatGPT search", "OpenAI", "AI search", "OAI-SearchBot", "GEO"]
description: "ChatGPT search ranking explained by OpenAI: relevance, recency and intent, plus how Memory rewrites queries and how merchants are picked. What sites should do."
focusKeyword: "chatgpt search ranking"
takeaways:
  - "OpenAI's new help page says ChatGPT search ranks web results on three things: relevance, recency and intent."
  - "Memory, location and earlier messages can change the search queries ChatGPT writes, so two people asking the same question may see different sources."
  - "Merchants in ChatGPT shopping are ranked on availability, price, quality and whether they are the maker or primary seller. OpenAI says product results are not ads."
  - "Sites that block OAI-SearchBot will not be shown in ChatGPT search answers, and robots.txt changes take about 24 hours to apply."
image: "/images/covers/chatgpt-search-ranking-openai.webp"
imageAlt: "ChatGPT search ranking signals explained by OpenAI"
format: "md"
---

ChatGPT search ranking finally has an official explanation. In late December 2026 OpenAI added a help center article called [ChatGPT search recommendation, ranking, and personalization](https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization), and it names three things that decide which pages show up first: relevance, recency and intent.

It's a short page and it won't hand you a formula. Still, this is the first time OpenAI has said in writing how it orders web results, how Memory changes what gets searched, and which outside systems play a part. Anyone working on visibility in AI answers should read it.

## What changed on OpenAI's help center

The new article walks through two steps. First, ChatGPT decides what to look up. Then it ranks what comes back. OpenAI says ChatGPT "may turn your request into one or more search queries", based on your prompt, the conversation so far, your location and, when it's switched on, Memory.

The second step is where ranking happens. OpenAI also admits ChatGPT search "may work with other search providers", and that their ranking systems can affect the order of links in the Sources panel. That fits the [original ChatGPT search launch post](https://openai.com/index/introducing-chatgpt-search/), which said the product uses third-party search providers as well as content supplied directly by partners.

<figure class="src-visual"><img src="/images/source/chatgpt-search-ranking-openai-1.webp" alt="ChatGPT search answer with the Sources sidebar listing linked articles"><figcaption>The Sources sidebar, where the order of links is set by ChatGPT search ranking. Image: <a href="https://openai.com/index/introducing-chatgpt-search/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

For marketers, the takeaway is that a page has to win twice. It has to match a query ChatGPT writes, which may differ from what the user typed, and then it has to beat other pages on the three signals.

## Relevance, recency and intent: the ChatGPT search ranking signals

OpenAI gives each signal a plain example. The table pairs each one with what it means for a page you are trying to get cited.

| Signal | OpenAI's example | What it means for your pages |
|---|---|---|
| Relevance | A page about seasonal allergies may beat a general page about breathing problems | Narrow pages that answer one subject can outrank broad ones |
| Recency | Fresh information may count for more on train delays or election results | Time-sensitive topics need real updates, with the date visible |
| Intent | A passport renewal query may favour a step-by-step guide, while a "where to apply online" query may put the official form first | Match the page format to the job the searcher wants done |

None of this will surprise an SEO. Google has talked about relevance, freshness and intent for years, and our guide to [how Google AI Mode decides which websites to cite](/how-google-ai-mode-decides-cite-websites/) covers similar ground. What's new is that OpenAI has put its own name to the list.

Note what is missing too. The page doesn't mention links, domain authority, structured data or page speed. It doesn't say those things are ignored. It just doesn't list them, so treat any claim that they drive ChatGPT rankings as a guess.

## Memory rewrites the query before ranking starts

The longest part of the article is about personalization. When Memory is on, ChatGPT can use remembered details to decide what to search for and how to present the answer. Depending on plan, region and settings, that can include past chats, saved memories, custom instructions, files in Library or a Space, and connected apps.

OpenAI's example is "What should I cook tonight?". With Memory on, and a remembered vegetarian preference, ChatGPT may search for "vegetarian dinner recipes". With Memory off, it may just search for "dinner recipes". Either way the results could overlap, and a custom instruction such as always suggesting vegetarian meals still applies with Memory off.

Memory isn't the only thing in play. OpenAI lists what can still shape results with Memory switched off: earlier messages in the same chat, custom instructions, connected apps and location. Even with device location off, ChatGPT search may estimate a rough area from the IP address. Memory is off by default for users in the EEA.

OpenAI also says turning Memory off "doesn't delete your past chats or stop ChatGPT search from ranking results". The ranking step always runs. Personalization only changes what goes into it.

That matters for reporting. If you check your brand's visibility by typing prompts into your own ChatGPT account, your Memory and chat history are part of the test. OpenAI's own suggestion is to use a Temporary Chat and pick "Unpersonalized" before the first message, which also turns off custom instructions and plugins for that conversation.

## Shopping results and merchants follow their own rules

Product searches work a bit differently, and OpenAI spells this out on its [Shopping with ChatGPT search](https://help.openai.com/en/articles/11128490) page. Products appear when ChatGPT judges them relevant to the request. It draws on structured metadata from first-party and third-party providers, the model's own answers written before new results arrive, and OpenAI's safety standards and product policies. How much each counts depends on the request. If you mention a $30 budget, price gets more weight.

Merchants are ranked on "availability, price, quality, and whether they are the maker or primary seller". OpenAI says the first price shown usually belongs to the first merchant listed, "which may not be the lowest available price", though ChatGPT tries to surface the lowest price it knows and may add a "Best price" label. Labels such as "Budget-friendly" are written by the model and aren't verified, and OpenAI doesn't verify review summaries either.

Two points stand out for ecommerce teams. OpenAI says "Product results are not ads", and keeps ads separate (see our piece on [OpenAI's ChatGPT ads policy for sensitive topics](/chatgpt-ads-sensitive-topics-policy/) for how those are handled). And Shopify stores are already connected through Shopify Catalog, with "No additional work is required from individual merchants". Other merchants can apply for a direct product feed.

## Is OAI-SearchBot allowed on your site?

OpenAI's [crawler documentation](https://developers.openai.com/api/docs/bots) says sites that opt out of OAI-SearchBot won't be shown in ChatGPT search answers, though they can still appear as navigational links. Each bot is set separately in robots.txt, so you can allow OAI-SearchBot and still block GPTBot, the training crawler. OpenAI notes "it can take ~24 hours" for a robots.txt change to take effect, and if you allow both bots one crawl may serve both purposes. If you need a refresher on the syntax, our [robots.txt guide with examples](/robots-txt-complete-guide/) covers it.

## How to get found in ChatGPT search

The steps below are our recommendations based on OpenAI's documents. They aren't official OpenAI guidance.

### Write for the query ChatGPT will run, not only the one people type

In OpenAI's own example, the rewritten query ends up more specific than what the person typed. A page that answers one clear question with a tight scope fits the relevance example better than a catch-all article. Google's own [advice on AI search visibility](/google-ai-search-visibility-tips/) makes a similar point: longer, more specific questions leave little room for generic pages.

### Keep time-sensitive pages honestly fresh

Recency is one of the three named signals, so prices, schedules, rules and event pages need real updates. Show the updated date and change the facts, not just the timestamp.

### Test without personalization and fix your product data

Run brand and product prompts in a Temporary Chat set to "Unpersonalized", and keep a log over time. Retailers outside Shopify should check that their price, availability and seller details are accurate wherever third-party providers pick them up, because those are the inputs OpenAI says it ranks merchants on.
