---
title: "Ask AdMob and Agent Skills: Google's AI Tools for App Ads"
slug: "ask-admob-gemini-agent-skills"
date: "2026-11-17T07:30:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["AdMob", "AI agents", "Gemini", "app monetization", "MCP"]
description: "Ask AdMob, a Gemini assistant, enters testing while new AdMob agent skills let coding tools like Claude Code add app ads. What is live now and what comes next."
focusKeyword: "ask admob"
takeaways:
  - "Google announced Ask AdMob, a Gemini built assistant inside AdMob accounts, with testing starting over the next few months."
  - "AdMob agent skills are available now and let coding assistants such as Claude Code, Codex and Cursor add and check ad code."
  - "An AdMob MCP server is in early testing and should reach more developers in early 2027."
  - "Google says every recommendation and change needs developer approval before it is applied."
  - "Legacy Android Mobile Ads SDK versions face deprecation and sunset dates from June 30, 2027."
image: "/images/covers/ask-admob-gemini-agent-skills.webp"
imageAlt: "Ask AdMob Gemini assistant and AdMob agent skills"
updated: "2026-12-10T13:05:00+05:30"
format: "md"
---

Ask AdMob is a new Gemini built assistant that Google is bringing to AdMob, its ad network for mobile apps. Google announced it on November 16, 2026, together with AdMob agent skills that let AI coding assistants add ads to apps, and an MCP server that lets agents work with AdMob accounts.

The news came in a [Google Keyword blog post](https://blog.google/products/publisher-connections/new-google-admob-tools/) by Naomi Ben-Ayoun, General Manager of AdMob, as reported by [PPC Land](https://ppc.land/google-to-test-gemini-agent-that-flags-admob-setup-errors/) and [The Next Web](https://thenextweb.com/news/google-admob-ai-agents-claude-code-codex-ask-admob). Only the agent skills are available today. The rest is in testing.

For app publishers and the marketers who run their monetisation, ad setup is moving from manual menus to AI agents that suggest and make changes, with a human approving each one.

![Infographic showing the status of Ask AdMob, agent skills and the AdMob MCP server](/images/infographics/ig-ask-admob-gemini-agent-skills-1.webp)

## Three tools at three different stages

**Ask AdMob (testing soon).** This is a chat assistant inside the AdMob account. According to The Next Web, it will flag setup problems, suggest ad networks that could earn more, catch pricing typos and let developers set brand safety rules in plain language. Google says testing starts "over the next few months." PPC Land reports that the ability to act on a publisher's behalf comes later in 2027, and that every recommendation needs approval before it is applied. In practice, nothing the assistant suggests changes your account until someone on your team says yes.

**Agent skills (available now).** These are ready made instructions that teach an AI coding assistant how to do a specific AdMob task correctly. Google's [agent skills documentation](https://developers.google.com/admob/android/next-gen/agent-skills) for Android lists six skills, according to PPC Land:

| Skill | What it helps with |
|---|---|
| get-started | Setting up AdMob in an app |
| banner | Adding banner ads |
| interstitial | Adding full screen interstitial ads |
| rewarded | Adding rewarded ads |
| Android migration to Next-Gen | Moving to the newer Google Mobile Ads SDK |
| validate | Checking an app for setup errors before launch |

The coverage names Antigravity, Claude Code, Codex and Cursor as supported coding assistants. PPC Land reports the install command in the documentation is `npx skills add google/skills/skills/ads`. Chrome now offers a similar idea for browser tasks with [Gemini in Chrome skills](/gemini-in-chrome-skills-update/).

**The AdMob MCP server (early testing).** MCP is the open standard that lets AI tools connect to outside systems; our [MCP explainer for beginners](/mcp-model-context-protocol-explained-beginners/) covers how it works. According to PPC Land, the AdMob server is meant to read account data, create ad units and manage mediation settings, with approval before updates reach production. It should expand to more developers in early 2027.

This follows a wider pattern of companies publishing guidance for AI coding tools, similar to the [Modern Web Guidance 1.0 project for AI coding agents](/modern-web-guidance-ai-coding-agents/) that we covered last week.

## SDK deadlines and how to prepare

The announcement also came with timelines for older SDKs. PPC Land reports these dates:

- Legacy Android SDK v23: sunset on June 30, 2027.
- Legacy Android SDK v24 and v25: deprecation on June 30, 2027 and sunset on June 30, 2028.
- The GMA Next-Gen SDK v1.x.x was released on April 14, 2026.

If your app still runs an older SDK, the migration skill is the practical reason to try agent skills now rather than later. What follows is Brandella's advice, not official Google guidance.

![Checklist of five steps for app publishers preparing for Ask AdMob](/images/infographics/ig-ask-admob-gemini-agent-skills-2.webp)

Start by finding which Google Mobile Ads SDK each app uses and noting the June 30, 2027 dates. Then try the validate skill on a test branch and review every change your coding assistant makes in code review, as you would for a human developer. Our list of [common AI web development mistakes](/ai-web-development-mistakes-chrome-top-10/) is a good reminder of what to watch for.

Two jobs are worth doing before Ask AdMob reaches your account. Write a short, clear list of the brand safety categories you want blocked, since the assistant will accept rules in plain language. And decide who on your team approves AI suggested changes to ad units and mediation. Keep a baseline of revenue per user too, so you can tell later whether the suggestions actually help.

An agent that can change ad settings can also make costly mistakes. Google's approval step for every change is the main guardrail, and teams should not switch it off even when that becomes possible. Agents are useful for repetitive setup work, while pricing and strategy decisions still need a person. If the idea is new to you, our guide on [what an AI agent is](/what-is-an-ai-agent/) explains the basics.

## Where Ask AdMob goes in 2027

The next year has a clear order. Ask AdMob testing begins in the coming months, the MCP server opens to more developers in early 2027, and Ask AdMob's ability to act for publishers follows later that year. The first legacy SDK deadlines land on June 30, 2027. Agent skills are the one piece you can use today, so they are the sensible place to start, especially for teams facing an SDK migration. Ask AdMob and the MCP server will matter more once your approval owners, brand safety rules and revenue baseline are already in place.
