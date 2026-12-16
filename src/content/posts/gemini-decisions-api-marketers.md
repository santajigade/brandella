---
title: "Gemini Decisions API: Fast, Cheap AI Choices for Marketers"
slug: "gemini-decisions-api-marketers"
date: "2026-11-13T18:05:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Gemini", "Google DeepMind", "AI API", "marketing automation"]
description: "Google launched the Gemini Decisions API with Gemini Decision 1 for yes or no, choice and score answers. Pricing, limits and marketing uses explained."
focusKeyword: "gemini decisions api"
takeaways:
  - "Google launched the Gemini Decisions API on November 11, 2026, running on a new model called Gemini Decision 1."
  - "The model answers yes or no questions, picks from 2 to 255 options, or scores input on a rubric, each with a confidence score."
  - "Pricing is $0.10 per million input tokens with no charge for output tokens, and AI Studio offers a no cost tier."
  - "One request accepts up to 256K tokens of multimodal input and up to 1,000 questions, with 150 to 250 ms end to end speed."
  - "Marketers can use it for ad creative checks, lead and comment triage, content quality scoring, prompt routing and catalogue tagging."
image: "/images/covers/gemini-decisions-api-marketers.webp"
imageAlt: "Gemini Decisions API for marketing teams"
format: "md"
---

The Gemini Decisions API is easiest to judge by its numbers. Google launched it on November 11, 2026 in a [Google blog post](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) by Min Choi and Felix Yu of Google DeepMind, running on a new model called Gemini Decision 1 that does one job: quick, structured decisions about content.

It does not write text. It answers yes or no, picks from a list or scores against a rubric, with a confidence score on every answer. For marketing teams, that maps onto the dull checks inside every workflow: tagging, routing, moderation and quality control.

![Gemini Decisions API key numbers: price, questions per request, context and latency](/images/infographics/ig-gemini-decisions-api-marketers-1.webp)

## Three answer types and a confidence score

Google calls it a closed set decision endpoint in the Gemini API. One request can mix three question types. A yes or no question returns the probability that a condition holds, such as "does this image show a product?" A multiple choice question picks from 2 to 255 options and returns a probability for each. A score question grades the input against an ordered rubric that starts at 0 and returns a weighted score.

Every answer carries a confidence value from 0 to 1. Google says that lets your code send unclear cases to a fallback model or a human reviewer instead of trusting every result.

<figure class="src-visual"><img src="/images/source/gemini-decisions-api-marketers-1.webp" alt="Gemini Decisions API example detecting a spill in an image and returning the next action wipe_with_cloth"><figcaption>Image: <a href="https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

Google's own illustration, above, shows a decision on an image: a spill detected and a suggested next action.

## Gemini Decisions API pricing, limits and speed in figures

These are the figures from Google's announcement:

| Item | What Google says |
|---|---|
| Input | One multimodal input of up to 256K tokens |
| Questions | Up to 1,000 independent questions per request |
| Formats | Text, images, audio, video and PDFs, combined in one input |
| Speed | 150 to 250 ms end to end, with 50 to 100 ms median model compute |
| Input price | $0.10 per 1M input tokens |
| Output price | $0, output tokens are not billed |
| Free option | A no cost tier in Google AI Studio for prototyping |

The pricing rule that matters most is that the shared input is billed once per request, however many questions you ask about it. Google also says there are no thinking token charges and no separate fees for audio transcription or OCR.

Some simple arithmetic from those figures, ours rather than Google's: 1,000 product descriptions of about 1,000 tokens each come to 1 million input tokens, or $0.10. Ask 20 questions about each description in the same request and the bill stays at $0.10, because output is free and the input is counted once. Real token counts depend on your content, so check them on a sample first.

## How far to trust the benchmark claims

Google says the model is "nearly 5x cheaper" than Gemini 3.5 Flash-Lite across its benchmark suite, and that Gemini Decision 1 "leads across the suite" on routing, reasoning, ranking and multimodal tasks.

<figure class="src-visual"><img src="/images/source/gemini-decisions-api-marketers-2.webp" alt="Google benchmark table comparing the Gemini Decisions API with other APIs"><figcaption>Image: <a href="https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

These are Google's own tests. [SiliconANGLE's report](https://siliconangle.com/2026/11/11/google-enters-the-decision-model-market-with-gemini-decisions-api/) notes that Google compared it with OpenAI's Decisions API and Jev, which is a reason to run your own comparison before switching, not to skip one.

## Marketing jobs where the answer is a label

Google's examples include model routing in Gemini Notebook, emoji picking in a Labs app and a safety layer for tools in Google Search. The same idea fits any marketing task where the output is a label rather than a paragraph. These are Brandella's suggestions.

Ad creative checks can ask "does this image show the logo?", "is the text over 20% of the frame?" and "which brand guideline does this break?" in a single call. Lead and comment triage can sort form messages or social comments into sales, support, spam or complaint, with low confidence cases going to a person. Drafts can be scored against a rubric for tone, reading level or topic match before an editor sees them. Requests can be routed to a cheap model or a stronger one, the pattern Google describes for Gemini Notebook. And product images or descriptions can each get a category from a fixed list.

If these systems are new to you, our explainers on [large language models](/large-language-models-explained/) and [AI agents](/what-is-an-ai-agent/) give useful background.

## Where you can use it today

Google says the model is available through the Gemini API in Google AI Studio, with integrations rolling out for tools such as OpenRouter, LangChain and Vercel, and support coming soon to Gemini in Google Cloud. One of those is already live: [Vercel's changelog](https://vercel.com/changelog/gemini-decision-1-now-available-on-ai-gateway) says Gemini Decision 1 is available on its AI Gateway under the model ID `google/gemini-decision-1`, with PDF, audio and video inputs working through AI SDK 7 and text and image inputs on its other APIs.

The code example in Google's post uses `v1beta`, so expect changes.

## Before you plug it into a workflow

![Steps to test the Gemini Decisions API on a marketing workflow](/images/infographics/ig-gemini-decisions-api-marketers-2.webp)

- Pick one narrow, repeat task with clear labels, such as tagging 500 support emails or checking ad images for a logo.
- Prototype in the free AI Studio tier, starting from the [Decisions API documentation](https://aistudio.google.com/docs/decisions-api).
- Keep options short and mutually exclusive; vague labels give vague answers, as with any [prompt engineering](/prompt-engineering-marketing-professionals/).
- Set a confidence threshold for auto approval and send everything below it to a human queue.
- Run the same sample through your current model or manual process and compare accuracy, speed and cost.
- Keep a human in the loop for decisions that affect customers, ad approvals or legal claims; a confidence score is not a guarantee.
- If inputs include customer messages or personal data, review your privacy rules and Google's terms before sending them to any external API.
