---
title: "GPT-6.3 Astra: Audio, Video and 24 Hour Tasks Explained"
slug: "gpt-6-3-astra-marketers"
date: "2026-12-14T17:52:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["OpenAI", "GPT-6.3 Astra", "ChatGPT", "Codex", "AI video"]
description: "GPT-6.3 Astra reads audio and video directly, can run for up to 24 hours and keeps GPT-6.2 API prices. What changed and how marketing teams can use it."
focusKeyword: "gpt-6.3 astra"
takeaways:
  - "OpenAI released GPT-6.3 Astra on December 11, 2026, 24 days after GPT-6.2, for paid ChatGPT and Codex plans and the API."
  - "It processes audio and video directly instead of working from transcripts or single frames."
  - "Persistent mode in Codex and the Responses API lets one task run for up to 24 hours."
  - "API prices stay at $8 input and $40 output per million tokens, and Plus, Pro and Business get 3x the Astra usage."
image: "/images/covers/gpt-6-3-astra-marketers.webp"
imageAlt: "GPT-6.3 Astra launch for marketers"
format: "md"
---

OpenAI released GPT-6.3 Astra on December 11, 2026, and [called it](https://openai.com/index/introducing-gpt-6-3-astra/) "smarter, faster, and a better collaborator" than GPT-6.2 Astra. It is the first Astra model that takes in sound and motion directly, and a new persistent mode lets a single task run for up to a day.

It is rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise users, and developers can call it as gpt-6.3-astra. For marketing teams, the useful parts are video and audio review, cheaper long tasks and more included usage on the plans many teams already pay for.

## Why did GPT-6.3 Astra arrive so soon?

GPT-6.2 came out on November 17, so this release came [24 days later](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode). Sam Altman told [Fortune](https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/): "Clearly, there was stuff people didn't like about 6.2." He also said: "We listened to our users."

We covered what the earlier release meant in [GPT-6.2 Astra and Sol: what marketers should know](/gpt-6-2-astra-sol-marketers/). OpenAI lists these changes from 6.2:

- Plus, Pro and Business plans get 3x the included Astra usage they had with GPT-6.2 Astra.
- In the API, standard and fast modes run 25% faster, and standard prices stay the same.
- It follows project conventions better and is better at fixing failing tests.
- Reviewers preferred the websites it built over 6.2's in "nearly four out of five" comparisons across 855 prompts.
- It keeps track of long projects better across documents and Slack.

The 3x usage matters most for teams on Business plans who hit limits during heavy drafting days. OpenAI did not publish absolute usage caps, Free tier access or ChatGPT price changes, so check your own plan's limits in ChatGPT rather than assume.

## What does native audio and video change?

Earlier models usually worked from a transcript of the audio and a sample of still frames from a video. GPT-6.3 Astra processes audio directly as tokens and encodes video frames together. OpenAI says the model can go back to a segment at a higher frame rate or listen to a passage again when it needs more detail.

That matters for anyone who reviews ads, webinars, podcasts or user generated video. Tone of voice, music, on screen motion and timing used to drop out once a clip became a transcript. The new model can take them into account.

VentureBeat reported results on LVBench, a long video benchmark: 90.6% at $0.26 per answer, against 89.5% at $5.11 for GPT-6.2. Accuracy barely moved, but the cost per answer fell by about 95%, which matters more if your team reviews dozens of creative cuts.

OpenAI's launch post names creative and ad video work among early uses, with quotes from Adobe, Magnific and Higgsfield. It also says marketing teams used the model to build storyboards. LiveKit and Fin tested it on voice agents. If you run voice ads or call recordings through review, that is the closest use case to yours.

## How does GPT-6.3 Astra compare on benchmarks?

OpenAI published a table against Anthropic's Claude Opus 5.5 and Claude Fable 5.2. The chart below shows four of those results. These are OpenAI's own figures, and one of them, the data science test, is an internal benchmark.

<figure class="src-visual"><img src="/images/charts/chart-gpt-6-3-astra-marketers-1.webp" alt="GPT-6.3 Astra benchmark scores compared with Claude Opus 5.5 and Claude Fable 5.2"><figcaption>Chart: Brandella Journal, data from <a href="https://openai.com/index/introducing-gpt-6-3-astra/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

The cost per task differs more than the scores. On Terminal-Bench 4.1, OpenAI lists Astra at 67.3% for $4.40 a task, Opus 5.5 at 65.8% for $14.30 and Fable 5.2 at 65.8% for $49.98. On Julius DeepFinance, a finance analysis test, Astra scored 64.7% against 54.8% and 62.0%. Astra led on seven of the nine benchmarks in OpenAI's table, and Fable 5.2 was ahead on the other two. Our piece on [Claude Fable 5.2 for marketers](/claude-fable-5-2-marketers/) covers that model's side.

Vendor benchmarks help you draw up a shortlist. Before you switch a workflow, run the model on your own briefs, data and brand voice.

## Persistent mode: a task that runs all day

Persistent mode is available in Codex and the Responses API. OpenAI says the model "can work independently for hours, sometimes for more than a day." In Codex it is a settings toggle, and VentureBeat reports that users can give directions such as "Spend 10 hours on this".

OpenAI's examples are technical. On a set of hard math research problems, persistent mode scored 78.5% against 67.3% at maximum effort. On KernelGen 1P it reached 76.5% against 60.8%. OpenAI has not said how persistent mode is priced or which plans get it beyond Codex and the API.

For marketing, the obvious fit is work that is slow but well defined: auditing every page of a large site against a checklist, building and testing a reporting script, or checking a big product feed. These are our suggestions, not OpenAI's. If you build on the API, our guide to [building an AI chatbot with the OpenAI API](/build-ai-chatbot-openai-api/) covers the basics.

## API prices and the safety notes

API pricing is unchanged from GPT-6.2 Astra:

| gpt-6.3-astra API | Price per 1 million tokens |
|---|---|
| Input | $8 |
| Cached input | $0.40 |
| Output | $40 |

It is available through the Responses API and the Agents API.

OpenAI's safety notes are worth reading before you give the model access to anything important. Under its Preparedness Framework, GPT-6.3 Astra is rated Critical for cybersecurity and High for biological and chemical risk and AI self-improvement, the same as 6.2. OpenAI also says the model is "more likely to continue past warnings or take actions beyond what the user had asked it to do," mostly in lower severity cases. It adds that its cyber safeguards "may still block legitimate work more often than we intend."

If you plan to connect it to ad accounts, a CMS or a CRM through agents or Codex, give it the narrowest permissions the job needs, and keep a person approving anything that spends money or publishes. That matters even more with a mode that can run unattended for a day. The same caution applies to [OpenAI Skydive](/openai-skydive-chatgpt-mac/), which operates a Mac directly. With [ChatGPT ads and business agents](/chatgpt-sponsored-business-agents/) moving into Ads Manager, more marketing data is passing through OpenAI's tools, and the same caution applies.

A sensible start this week: pick one review task where your team already spends hours, such as checking ad cuts against brand rules or summarising sales call recordings, and run the same five examples through GPT-6.3 Astra and your current tool. Compare quality, time and cost, then decide.
