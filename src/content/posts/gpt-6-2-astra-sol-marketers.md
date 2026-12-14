---
title: "GPT-6.2 Astra and Sol: What Marketers Should Know"
slug: "gpt-6-2-astra-sol-marketers"
date: "2026-11-19T18:05:00+05:30"
updated: "2026-12-11T12:48:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["OpenAI", "GPT-6.2", "ChatGPT", "AI models", "Prompt engineering"]
description: "GPT-6.2 Astra and Sol are OpenAI's new models for ChatGPT and the API. Pricing, the new prompting advice and what marketing teams should test first."
focusKeyword: "gpt-6.2 astra"
takeaways:
  - "OpenAI launched GPT-6.2 Astra, its frontier model, and GPT-6.2 Sol, a cheaper everyday model, in ChatGPT, Codex and the API."
  - "Astra API pricing is $8 input and $40 output per million tokens, 20% lower than GPT-6 Astra; Sol stays at $2 and $10."
  - "OpenAI says Astra is more concise by default, so old 'be concise' instructions may need a rewrite."
  - "The API now drops reasoning items if an app edits earlier conversation history, which can lower quality and raise token use."
  - "OpenAI highlights better slides, documents, spreadsheets and web layouts, which are the areas marketers should test first."
image: "/images/covers/gpt-6-2-astra-sol-marketers.webp"
imageAlt: "GPT-6.2 Astra and Sol models from OpenAI for marketers"
format: "md"
---

OpenAI has released two new models, GPT-6.2 Astra and GPT-6.2 Sol. In its [launch post](https://openai.com/index/introducing-gpt-6-2-astra-sol/), OpenAI describes Astra as its frontier model for the hardest projects and Sol as the efficient, versatile model for everyday work. Both are available now in ChatGPT, Codex and the API, and [Search Engine Journal](https://www.searchenginejournal.com/openai-gpt-6-2-astra-prompting-guidance/597877/) dated the launch to November 17, 2026. Its successor arrived 24 days later: see [GPT-6.3 Astra and its audio, video and 24 hour tasks](/gpt-6-3-astra-marketers/).

For marketing teams the choice between them comes down to three things: what each model is good at, what it costs, and how much of your existing prompting and code has to change. Astra in particular is not just a faster model. OpenAI changed how it prefers to be prompted, so prompts written for older models may now work worse.

![GPT-6.2 Astra and Sol API pricing per million tokens](/images/infographics/ig-gpt-6-2-astra-sol-marketers-1.webp)

## Two models with different jobs

Astra is the one to reach for when a task is hard: a client deck that must match a template, a financial model, a layout built from a brief. Sol is meant for the steady flow of everyday work, at a quarter of Astra's API price.

In ChatGPT, OpenAI says both models are available to Plus, Pro, Enterprise and Edu users in ChatGPT Work and Codex. Enterprise and Edu users also get the faster Ultrafast mode once a workspace admin enables it. In the API they are `gpt-6.2-astra` and `gpt-6.2-sol`.

Teams that use ChatGPT for slides, reports and briefs will notice the writing first: OpenAI says Astra produces "more direct" output with "less filler". Teams that build tools on the API, such as content workflows, chatbots or reporting scripts, have more to check, because the new pricing and migration rules can quietly change cost and quality.

## What GPT-6.2 Astra does better, by OpenAI's account

The launch post lists several improvements that map directly to marketing tasks:

- **Slides:** Astra can match a supplied template's layout, colours and typography, and OpenAI says slide titles state the main takeaway.
- **Documents and spreadsheets:** output follows the conventions of fields like sales and finance, with more direct writing.
- **Web and visual design:** better visual reasoning for layouts and imagery, including turning a written brief into an interactive browser experience.

OpenAI's launch post shows a spreadsheet workbook and valuation built by GPT-6.2 Astra.

<figure class="src-visual"><img src="/images/source/gpt-6-2-astra-sol-marketers-1.webp" alt="Workbook cover and discounted cash flow valuation built by GPT-6.2 Astra"><figcaption>Image: <a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

Both models improved on OpenAI's own GDPval v2 benchmark. Astra is up 6.2 points from GPT-6 Astra while using 22% fewer output tokens, and Sol is up 5.3 points from GPT-6.1 Sol. These are OpenAI's figures, so test on your real tasks before you switch a workflow. OpenAI compares Astra with Claude Fable 5.2 in several of these claims, and our look at [Claude Fable 5.2 for marketers](/claude-fable-5-2-marketers/) covers that model.

The chart shows the token savings OpenAI and its early customers reported for Astra, each against a different baseline.

<figure class="src-visual"><img src="/images/charts/chart-gpt-6-2-astra-sol-marketers-1.webp" alt="Bar chart of token savings reported for GPT-6.2 Astra: Legora 62%, ClickUp 40%, Harvey 34.5%, GDPval v2 22%"><figcaption>Chart: Brandella Journal, data from <a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

## Price per million tokens, side by side

| | GPT-6.2 Astra | GPT-6.2 Sol |
|---|---|---|
| Input | $8 | $2 |
| Cached input | $0.40 | $0.10 |
| Output | $40 | $10 |
| Change from previous model | Input and output 20% lower than GPT-6 Astra, cached input 60% cheaper | Same as GPT-6.1 Sol |

So GPT-6.2 is cheaper than GPT-6, not more expensive, and Sol costs exactly what its predecessor did.

On either model, caching now drives the bill. Cached input on Astra costs $0.40 per million tokens against $8 for fresh input, so a stable prompt prefix saves real money. OpenAI's guide says to keep the prefix unchanged between requests to preserve reasoning and keep earlier input eligible for caching. Teams migrating from GPT-5.5 or earlier should also replace `prompt_cache_retention` with `prompt_cache_options.ttl` set to `"30m"`.

## Prompts and code that need changing

OpenAI's [GPT-6.2 model guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra) is where the practical changes live. These are the ones most likely to hit marketing teams:

- **Shorter by default.** Astra is "more concise and direct by default than earlier models". That explains why old prompts can suddenly give thin answers: a "be concise" line written for an older model now cuts too much, so remove it and state the length you need.
- **Reasoning effort.** OpenAI suggests starting new integrations at `medium`. If you currently use `none` or `minimal`, use `low` instead.
- **Do not edit history.** From GPT-6.2, the Responses API drops reasoning items when an app edits earlier conversation history, switches to certain other models, or changes the end user or organization. OpenAI warns this can lower answer quality and make the model spend more tokens repeating work.
- **Append, do not rewrite.** To add instructions mid conversation, append a developer message rather than editing the original. Reusable instructions should go in a `developer` message as the first item in the input so they can be cached.
- **Old parameters are gone.** OpenAI says to omit `temperature`, `top_p` and `logprobs` style settings, and tool calling now requires the Responses API. If a developer built your chatbot with the older Chat Completions pattern, like the one in our [OpenAI API chatbot tutorial](/build-ai-chatbot-openai-api/), check these settings before you switch the model name.

For long autonomous tasks, the guide says the model should stop only for big scope changes, blockers, needed decisions or irreversible actions, and state its assumptions. If you use agents for research or reporting, check that this matches how much freedom you want them to have. Our [prompt engineering guide for marketers](/prompt-engineering-marketing-professionals/) explains how to structure the system and developer parts of a prompt.

## Which GPT-6.2 model to use for each marketing job

![What marketing teams should do now with GPT-6.2 Astra and Sol](/images/infographics/ig-gpt-6-2-astra-sol-marketers-2.webp)

The table below is Brandella's starting point, based on OpenAI's launch post and model guide. Before you commit, run three real weekly tasks, such as a campaign report, a slide deck and a blog brief, on both models and compare length, quality and cost. Whatever you pick, a human still fact checks figures and claims before anything is published.

| Job | Start with | Why |
|---|---|---|
| Routine reports, briefs and first drafts | Sol | Output costs $10 per million tokens against $40 for Astra |
| Client decks built on a set template | Astra | OpenAI says it matches template layout, colours and typography |
| Sales or finance style spreadsheets and documents | Astra, then test Sol | OpenAI highlights field conventions and direct writing for Astra |
| Turning a written brief into a page layout | Astra | Better visual reasoning for layouts and imagery |
| Research or reporting agents that run on their own | Astra, after checking its stop rules | It stops only for big scope changes, blockers, decisions or irreversible actions |
| High volume API workflows with fixed instructions | Sol, with a cached prefix | Cached input is $0.10 per million tokens |
| Any existing API integration | Audit before switching | Edited history lowers quality, and `temperature` and `top_p` must be removed |
