---
title: "OpenAI Skydive: ChatGPT Now Operates Your Mac in Real Time"
slug: "openai-skydive-chatgpt-mac"
date: "2026-12-15T17:42:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["OpenAI", "ChatGPT", "Skydive", "computer use", "AI agents"]
description: "OpenAI Skydive lets ChatGPT see and operate a Mac by voice or text, over 10x faster than its old computer use. Plans, limits, privacy and uses for marketers."
focusKeyword: "openai skydive"
takeaways:
  - "Skydive streams live video of the Mac desktop to the model, so ChatGPT can click and type without waiting for screenshots."
  - "OpenAI says actions are 17x faster on Default and 26x faster on Fastest than its existing computer use."
  - "It launched on December 14 for Pro users outside the EEA, UK and Switzerland, and all Business Premium users."
  - "Weekly limits run from 5 hours on Pro 100 and Business Premium to 25 hours on Pro 500."
image: "/images/covers/openai-skydive-chatgpt-mac.webp"
imageAlt: "OpenAI Skydive in the ChatGPT Mac app"
format: "md"
---

OpenAI Skydive launched on December 14 as a new mode in the ChatGPT desktop app that sees your Mac screen and operates it while you talk or type. You describe a task, and Skydive clicks, types and moves between apps on your own computer. OpenAI says it is "over 10x faster than ChatGPT's existing computer use capabilities."

It is rolling out to Pro users outside the European Economic Area, the UK and Switzerland, and to all Business Premium users worldwide. Marketers who spend hours in ad platforms, spreadsheets and design tools can now hand some of that screen work to ChatGPT and watch it happen, instead of waiting on a background agent.

## How Skydive works

Older computer use tools work in a loop. The model asks for a screenshot, studies it, takes one action, then asks for another screenshot. [OpenAI's announcement](https://openai.com/index/meet-skydive/) says Skydive "instead sends a live video feed of the entire desktop so the model can see the screen continuously," even while an action is still running.

Voice works the same way. When you speak, your audio goes straight into the model as a stream of audio tokens, and Skydive can start on the first step while you are still explaining the rest. You can switch between voice and typing in one session. It can also draw circles, notes and arrows on screen, which OpenAI shows in a demo where Skydive teaches someone to use layer masks in a photo editor.

<figure class="src-visual"><img src="/images/source/src-openai-skydive-chatgpt-mac-1.webp" alt="Diagram comparing screenshot based computer use with Skydive's live video and audio stream"><figcaption>Older computer use waits for screenshots; Skydive streams live video and audio. Image: <a href="https://openai.com/index/meet-skydive/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

The speed comes from the GPT-6 model family. OpenAI's [system card addendum](https://deploymentsafety.openai.com/gpt-6-1-terra/introducing-skydive) says Skydive is powered by GPT-6.1 Terra, the fast model OpenAI built for high volume professional work. To start it, update the ChatGPT Mac app and click the new icon at the bottom left, next to your profile. After that you can also launch it from the Dock or a keyboard shortcut.

## The speed claims, in numbers

OpenAI measures speed in two ways. The first is action speed: how quickly the model sees something new and clicks. Against the same model running in ChatGPT's existing computer use on its Fast tier, Skydive is 17 times faster on the Default tier and 26 times faster on the Fastest tier.

The second is whole tasks. On the OSWorld 2.1 benchmark, OpenAI says Skydive reaches accuracy similar to GPT-6.1 Terra while taking around 2 minutes per task instead of 11, which is more than 5 times faster. For comparison, OpenAI reports a median human time of 1.6 hours per task on the same benchmark.

<figure class="src-visual"><img src="/images/charts/chart-openai-skydive-chatgpt-mac-1.webp" alt="Bar chart of OSWorld 2.1 minutes per task: about 11 for old ChatGPT computer use and about 2 for Skydive"><figcaption>Chart: Brandella Journal, data from <a href="https://openai.com/index/meet-skydive/" rel="nofollow noopener" target="_blank">OpenAI</a></figcaption></figure>

Skydive still waits for apps and websites to respond, so slow pages and app previews slow it down, and some apps limit how fast anyone can operate them. A 2 minute task in a benchmark will not always be 2 minutes in a sluggish ad platform.

## Who gets Skydive, and how many hours

Every user starts on the Default speed. Only the Pro 500 plan also gets Fastest. Usage comes out of the same pool as ChatGPT and Codex, and OpenAI lists these weekly amounts if you spent your whole allowance on Skydive:

| Plan | Speed tiers | Skydive time per week |
| --- | --- | --- |
| Pro 100 | Default | 5 hours |
| Pro 200 | Default | 10 hours |
| Pro 500 | Default | 25 hours |
| Pro 500 | Fastest | 2.7 hours |
| Business Premium | Default | 5 hours |

Pro users in the EEA, the UK and Switzerland cannot use it yet, and neither can Windows users. OpenAI says it is "working to bring it" to both "soon." OpenAI engineer Ari Weinstein told [TechCrunch](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/) the feature is a "bit compute-intensive to run," which explains the tight Fastest allowance.

## Safety and privacy

### Stopping and taking over

You can stop Skydive with the on-screen stop button, by pressing Escape twice, or with the shortcut that started the session. OpenAI says it "will always prioritize user inputs over agent inputs," so moving your mouse hands control back to you. Before some actions, such as sending a message or permanently deleting files, it pauses for a few seconds and asks you to review.

### Real-time safeguards

Checking every step with a slow reasoning model would kill the speed. The system card addendum describes a two-step system instead: a fast first check watches actions as they happen and passes anything suspicious to a second reasoning model. In OpenAI's words, "If something looks unsafe, a safeguard can block the response or stop the action before it happens."

## What OpenAI keeps from your screen

OpenAI says it does not save "images or video of your screen or audio from your microphone during use of the Skydive app for any reason." If its safety checks flag a concern, it may keep a transcript of what you said, a text summary of what was on screen and a record of Skydive's actions. Anyone working inside client ad accounts or CRMs should read that line before switching it on.

## Where OpenAI Skydive could help a marketing team

The following is our view, not OpenAI's. The best early uses are dull, repetitive screen work you can watch: renaming a batch of campaigns, copying settings between ad groups, pulling numbers from three dashboards into one sheet, or resizing creatives in a design tool. The task should be easy to check afterwards. Since you watch it happen and can grab the mouse, mistakes are cheaper to catch than with a background agent.

Keep it away from anything that spends money or changes live budgets until you have tested it on a sandbox account. Agencies should check client contracts before putting screen streaming tools inside client accounts, even with OpenAI's no storage promise. It also helps to agree on who owns any change Skydive makes, because platform change logs will show your login, not the agent.

If you are comparing agents, Skydive is a different idea from Google's new [Gemini agent](/gemini-agent-rollout/), which runs tasks in cloud machines rather than on your desktop. For the model behind the wider GPT-6 family, our explainer on [GPT-6.3 Astra](/gpt-6-3-astra-marketers/) covers the newest release, and our earlier post on [Microsoft Clarity's agentic analytics](/microsoft-clarity-agentic-analytics/) shows how sites are starting to measure what agents do on their pages.
