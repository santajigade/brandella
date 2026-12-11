---
title: "Genie 4 Gemini API: Interactive AI Worlds Open to Developers"
slug: "genie-4-gemini-api"
date: "2026-11-21T07:45:00+05:30"
updated: "2026-12-11T13:00:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Genie 4", "Gemini API", "Google AI Studio", "Google DeepMind", "world models"]
description: "Google opened the Genie 4 Gemini API and AI Studio access. What the world model does, what it costs per second, and how marketers can test it safely."
focusKeyword: "genie 4 gemini api"
takeaways:
  - "Google made Genie 4 available in the Gemini API and Google AI Studio on November 19, 2026, a day after its Project Genie launch."
  - "It builds explorable 720p worlds at 24 frames per second with native audio, from a text prompt, an image or both."
  - "PPC Land reports a price of about $0.10 per second of streamed output and a 120 second session cap."
  - "Every output carries a SynthID watermark, and Google's named use cases do not include advertising."
image: "/images/covers/genie-4-gemini-api.webp"
imageAlt: "Genie 4 Gemini API interactive world model"
format: "md"
---

720p at 24 frames per second, with native audio. About $0.10 for every second it streams, and 120 seconds per session. Those are the numbers behind the Genie 4 Gemini API, which Google opened to developers in a [developer post on November 19, 2026](https://blog.google/innovation-and-ai/technology/developers-tools/genie-4-in-gemini-api/), a day after Genie 4 reached Project Genie.

Genie 4 is a world model. It does not produce a fixed video clip. It builds a scene you can move through with a keyboard and keeps generating as you go. Developers can call it through the Interactions API in the Gemini API or try it in Google AI Studio. For marketers it is still an early tool, but it can now go into your own apps and prototypes rather than staying inside a Google demo.

![Genie 4 Gemini API key numbers: 720p, 24 fps, about $0.10 per second, 120 second sessions](/images/infographics/ig-genie-4-gemini-api-1.webp)

## The Genie 4 Gemini API by the numbers

Only some of these figures come from Google. The rest come from trade reports, so the table says where each one is from.

| Spec | Figure | Source |
| --- | --- | --- |
| Resolution and frame rate | Continuous 720p worlds at 24 frames per second | Google |
| Audio | Synchronized native audio: ambient sound, sound effects, character dialogue | Google |
| Inputs | Text prompt, reference image, or both | Google |
| Controls | Real time keyboard controls, plus live text prompts that change weather, lighting, objects or events | Google |
| Watermark | SynthID on every output | Google |
| Price | About $0.10 per second of streamed output, stereo audio included | PPC Land |
| Video output price | $17.50 per million tokens | Unite.AI |
| Session cap | 120 seconds | PPC Land, Unite.AI |
| Model name | `models/genie-4` | PPC Land |
| Access | Paid tier Gemini API key, not on the free tier | PPC Land, Unite.AI |

Google adds that Gemini reasoning keeps the state of the world consistent. Its post links to a pricing page but does not state a price in the text. The per second price, session cap and model name come from [PPC Land](https://ppc.land/google-charges-developers-about-10-cents-a-second-for-genie-4-worlds/), and the token price and free tier note from [Unite.AI](https://www.unite.ai/google-opens-genie-4-world-generation-to-gemini-api-developers/).

### What the price means for one session

At about $0.10 per second, a full 120 second session costs roughly $12. Ten test sessions in an afternoon is about $120 before anyone has written production code.

There is a catch that can push that higher. Unite.AI warns that closing a browser tab does not immediately stop generation on the server, so a careless prototype can keep billing after the user has left. Check Google's own pricing page before you budget, because the trade figures may not match what you are charged.

The session cap also lines up with what Google said in October. [TechCrunch reported](https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/) on October 27, 2026 that Genie 4 can keep a consistent scene for up to two minutes, double the limit of the model before it.

## Three dates in about four weeks

- **October 27, 2026:** TechCrunch reported Genie 4's announcement as a research preview for trusted testers.
- **November 18, 2026:** Genie 4 launched in Project Genie for eligible Google AI Ultra subscribers.
- **November 19, 2026:** it reached the Gemini API and Google AI Studio.

The gap between those last two steps was one day, according to Google and PPC Land. Eligible AI Ultra subscribers and developers got the model almost together, so there was no long period in which only subscribers could try it before developers could build with it.

That is a fast move from trusted testers to any developer with a paid key. Google names three uses for them: prototyping interactive experiences, visualizing spatial designs, and training robots and AI agents. [PPC Land points out](https://ppc.land/google-charges-developers-about-10-cents-a-second-for-genie-4-worlds/) that advertising is not on that list.

## How a marketing team should approach it

These are our recommendations, not official Google guidance.

In our view, Genie 4 fits early, internal work that matches Google's own use cases better than customer facing campaigns. Good candidates are an interactive walk through a store, a booth or a product launch space before you pay a 3D studio, an event layout to share with a client, or a test of an agent idea, since Google lists training AI agents as a use case.

Start in Google AI Studio, where Google points developers to an interactive canvas and starter apps, so you can judge the quality before anyone writes code. Before a prototype goes further, work out a per session budget from the price on Google's pricing page, and build a clear stop into the app so a closed tab does not keep a session running.

![Steps for testing the Genie 4 Gemini API safely](/images/infographics/ig-genie-4-gemini-api-2.webp)

Treat anything public with care. Every output carries a SynthID watermark that marks it as AI made, so label public use as AI generated, and check your ad platform's rules before a clip goes near an ad. Google Ads already shows AI labels in some regions, as we covered in [Google Ads AI labels](/google-ads-ai-labels-expand-california-korea-vietnam/). Write down what each test teaches you and share it with the team before you commit spend.

If you already use Gemini for content work, our guides to [Gemini Notebook interactive sites](/gemini-notebook-interactive-sites/) and [Gemini Omni 1.2 Flash video](/gemini-omni-1-2-flash-video-for-marketers/) cover tools closer to everyday marketing output. For Google's newest models, see our explainer on [Gemini 4 Neon](/gemini-4-neon-marketers/) and our guide to the [Gemini Decisions API](/gemini-decisions-api-marketers/).
