---
title: "Gemini Helium Reaches AI Mode: What Marketers Should Know"
slug: "gemini-helium-ai-mode-marketers"
date: "2026-12-20T06:45:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Gemini Helium", "Gemini Hydrogen", "AI Mode", "Gemini API", "Google DeepMind"]
description: "Gemini Helium replaces Hydrogen as Google's fast model, reaching AI Mode for Pro and Ultra subscribers. Prices, benchmarks and what marketers should check."
focusKeyword: "gemini helium"
takeaways:
  - "Google released Gemini Helium on December 18, 2026, about a month after Gemini Hydrogen, as its fast model for high volume work."
  - "In Search, Helium runs in AI Mode only for Google AI Pro and Ultra subscribers; free users meet it in the Gemini app through Auto."
  - "API pricing is $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million token context window."
  - "Google says Helium matches Hydrogen's top intelligence score with over 40% fewer output tokens and lower latency."
  - "All benchmarks were picked or run by Google and its partners, so test Helium on your own marketing tasks before switching."
image: "/images/covers/gemini-helium-ai-mode-marketers.webp"
imageAlt: "Gemini Helium arrives in Google AI Mode"
format: "md"
---

Google released Gemini Helium on December 18, 2026, and put it straight into AI Mode in Search for Google AI Pro and Ultra subscribers. The [official announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) by Koray Kavukcuoglu, Google DeepMind SVP and Chief AI Architect, describes a model "built for speed, efficiency, and high-volume tasks."

Helium arrives barely five weeks after Gemini Hydrogen, which Google added to Search for everyone on November 12. Google says Helium does more than Hydrogen at lower latency and cost, at the same API price.

For marketers, two things change. Paid subscribers now see AI Mode answers written by a different model, and teams building content, reporting or ad workflows on the Gemini API can, by Google's account, run them faster and cheaper.

## Where Gemini Helium runs, and who gets it

Google lists a wide rollout: the Gemini API, Google AI Studio, Google Antigravity, Gemini for business, the Gemini app, and AI Mode in Google Search. The catch is the subscriber line. In Search, Helium is limited to Google AI Pro and Ultra subscribers, and some Google Workspace features are rolling out to those same tiers.

In the Gemini app, the announcement says it is available to everyone, but a footnote adds that free users reach it through automatic model selection "when it's the appropriate model for the prompt." [Notebookcheck's report](https://www.notebookcheck.net/Gemini-Helium-replaces-Hydrogen-What-free-and-AI-Plus-users-get.1483508.0.html) says AI Plus users can pick Helium by hand and that the Gemini help center now lists Helium in Hydrogen's place. Google has not given a retirement date for Hydrogen.

Helium also becomes the default model for the Gemini agent that launched earlier that week, the one we covered in our [Gemini agent rollout explainer](/gemini-agent-rollout/). Google's Robby Stein announced the Search side on X, quoted by [Search Engine Roundtable](https://www.seroundtable.com/google-ai-mode-gemini-helium-42798.html): "We just launched Gemini Helium," adding that "it's rolling out in Search to Google AI Pro & Ultra subs!"

This matters for search teams because the model behind AI Mode now differs by audience. Free searchers still get answers built on Hydrogen, as described in our [Gemini 4 Hydrogen and SEO breakdown](/gemini-4-hydrogen-google-search-seo/). Paying subscribers get Helium, which follows [Gemini 4 Carbon](/gemini-4-carbon-ai-mode-marketers/) and [Gemini 4 Neon](/gemini-4-neon-marketers/) as the latest model change inside AI Mode in about six weeks.

![Gemini Helium key facts: release date, API price, context window and output token savings](/images/infographics/ig-gemini-helium-ai-mode-marketers-1.webp)

## Price, context and the new thinking levels

The API price is $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million token context window. [9to5Google](https://9to5google.com/2026/12/18/gemini-helium/) notes that this matches Hydrogen's price, so the saving comes from efficiency rather than a lower rate.

Google says that at its default thinking setting Helium "matches Hydrogen's top intelligence score while using over 40% fewer output tokens." Since output tokens cost five times more than input tokens here, fewer of them is where a content or reporting pipeline saves money.

Google is also bringing back a minimal thinking level for developers through the API, aimed at quick routing and high volume jobs that earlier Flash models handled. 9to5Google reports five levels in total: minimal, low, medium, high (the default) and xhigh. The naming changes as well, as Google drops the "4" and calls the model just Gemini Helium.

## The Gemini Helium benchmarks Google published

Google compared Helium only with Hydrogen in its own numbers. The chart below redraws the percentage scores from the announcement.

<figure class="src-visual"><img src="/images/charts/chart-gemini-helium-ai-mode-marketers-1.webp" alt="Bar chart comparing Gemini Helium and Gemini Hydrogen scores on five benchmarks"><figcaption>Chart: Brandella Journal, data from <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

The gap is biggest on GraphWalks, a long context test run between 256,000 and 1 million tokens, where Helium scored 86.8% against Hydrogen's 58.5%. That is the result to watch if you feed a model large exports, such as a full Search Console dump or a year of campaign data.

| Benchmark (as Google names it) | Helium | Hydrogen |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1 | 55 | 50 |
| Arena Code Arena: WebDev | 1,755 | 1,699 |
| Arena Agent Arena Index | 1,284 | 1,265 |
| Gray Swan indirect prompt injection (attack success, lower is better) | 1.3% | 3.7% |

On agent tasks, Google says Helium took 43% less median time and cost 17% less per task than Hydrogen on the Agent Arena test. It also says Helium cut unrequested actions by more than half and nearly halved fabricated claims compared with Hydrogen. Box, one of the launch customers, reports that Helium "finishes tasks 33% faster" than Hydrogen in its own testing.

<figure class="src-visual"><img src="/images/source/gemini-helium-ai-mode-marketers-1.webp" alt="Google chart of Gemini Helium results on the SWE-sweep coding benchmark"><figcaption>Google's SWE-sweep results for Gemini Helium. Image: <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

## Read the numbers with care

Every figure above was chosen by Google, and several come from Google's internal tests or from partners. Notebookcheck points out that independent real world testing had not appeared when it published. The safety side is documented in the [Gemini Helium model card](https://deepmind.google/models/model-cards/gemini-helium/), which is worth a skim if your legal team signs off on AI vendors.

There is also no Search data in the launch. Google said nothing about ranking, citations or how often AI Mode answers link out, and it shared no click figures. Any change you see in AI Mode referrals from subscribers this week cannot be pinned on Helium without more evidence.

## What to do with Gemini Helium this week

For SEO teams, the practical step is to log the date. Mark December 18 in your reporting next to the December core update completion, so a shift in AI Mode traffic is not blamed on the wrong change. If you track AI Mode answers for priority queries, note which account type you test with, since a Pro or Ultra account now sees a different model from a free one.

For teams on the API, run a side by side test before switching. Take 20 to 30 real prompts from your own work, such as meta description drafts, search term classification or report summaries, and compare Helium with Hydrogen on quality, output length and cost at the default setting and at minimal. Our [AI for SEO workflows guide](/ai-for-seo-artificial-intelligence/) has prompt sets you can reuse for that test.

For paid media and content leads, watch the price per finished task rather than the price per token. If Google's output token savings hold up on your prompts, batch jobs like ad copy variants or product description rewrites should cost noticeably less with no change in rate card. If they do not hold up, Hydrogen stays a fine choice until Google sets a retirement date.

In Search, Helium only reaches paying subscribers for now. The API savings are open to any team that runs the test.
