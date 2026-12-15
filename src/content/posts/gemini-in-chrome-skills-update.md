---
title: "Gemini in Chrome Skills Now Run Automatically With Files"
slug: "gemini-in-chrome-skills-update"
date: "2026-12-11T17:46:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Gemini in Chrome", "Chrome skills", "SKILL.md", "AI agents", "AI productivity"]
description: "Gemini in Chrome skills can now use reference files, be built in chat and run automatically. What changed on December 10 and how marketers can use it."
focusKeyword: "gemini in chrome skills"
takeaways:
  - "Google's December 10 update lets Gemini in Chrome skills carry reference files, be built by chatting with Gemini and run automatically when relevant."
  - "Automatic use can be switched on or off for each skill, and Gemini asks before sensitive actions such as sending an email."
  - "Skills follow the open SKILL.md format, so they can be imported, edited and downloaded for use in other tools that support it."
  - "Gemini reads only each skill's name and description to decide, so the description decides whether a skill ever runs on its own."
image: "/images/covers/gemini-in-chrome-skills-update.webp"
imageAlt: "Gemini in Chrome skills with reference files and automatic use"
format: "md"
---

Gemini in Chrome skills just got three upgrades. In a [December 10 post on Google's blog](https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/), Chrome product manager Hafsah Ismail said skills can now hold reference files, can be built by chatting with Gemini, and can be applied automatically when they fit the page you are on.

A skill is a saved set of instructions that Gemini runs inside the browser, on the page you are viewing and any tabs you select. Google says that "since we launched skills in Gemini in Chrome, people have created millions of them." The updates are rolling out on Chrome desktop in all regions and languages where Gemini in Chrome is supported. Background tasks outside the browser are the job of Google's separate [Gemini agent](/gemini-agent-rollout/) in the Gemini app.

## What changed on December 10

The first change is reference files. You can attach material to a skill next to its instructions, so Gemini "can draw on that context without a long prompt." Google's examples include checking a draft against a team checklist or style guide, turning open tabs into a brief that follows your own template, and comparing products across tabs against a budget.

The second is building in chat. "You can now chat directly with Gemini in Chrome to build skills," the post says, and Gemini asks clarifying questions as it goes. You can also start from a ready made skill in Chrome's library and change it, or import and download skills in the open SKILL.md format.

The third is automatic use. Gemini can now apply your saved skills, whether you built, imported or picked them from the library, when they are relevant to the page and the task. One example from Google: a skill that holds your writing samples could kick in whenever you draft an email.

<figure class="src-visual"><img src="/images/source/src-gemini-in-chrome-skills-update-1.webp" alt="Browse skills page in Chrome showing ready made skills such as find synonyms, action items and create an outline"><figcaption>The skills library at chrome://skills, where ready made skills can be picked and edited. Image: <a href="https://developer.chrome.com/blog/skills-in-gemini-in-chrome" rel="nofollow noopener" target="_blank">Chrome for Developers</a></figcaption></figure>

## How does Gemini decide when a skill runs?

The developer side explains this better than the consumer post. A [Chrome for Developers guide](https://developer.chrome.com/blog/skills-in-gemini-in-chrome) published on November 17 by Milica Mihajlija says that for each request Gemini sees only the name and description of each skill. It reads the full instructions only when a skill fits, and opens reference files only when those instructions call for them.

Two limits follow from that. Gemini uses at most one skill per request, and a skill runs on its own only when the request and the page match what its description says. In practice, a vague description means a skill you never see again unless you call it by hand.

Google says you can turn automatic use on or off for each skill, and Gemini "asks for your confirmation before sensitive actions, like sending an email or adding a calendar event." You can still run any skill manually by typing / or clicking + in the Gemini panel.

## What goes inside a skill file

Chrome follows the open agent skills SKILL.md specification. A skill is a folder with a required SKILL.md file and optional references and assets subfolders. According to the developer guide:

- The name is required, up to 64 characters, using lowercase letters, numbers and hyphens.
- The description is required, up to 1,024 characters, and "says what the skill does and when to use it."
- Reference files can be HTML, Markdown and text templates, plus PDF, CSV and TXT files such as checklists, style guides and writing samples.
- Skills with executable scripts, such as .js or .py files, cannot be uploaded.
- Chrome supports up to 100 active skills at a time.

Importing happens at chrome://skills through Create, then Upload file, and accepts a SKILL.md file, a folder or a zip. A downloaded skill can be used in another tool that supports the same format. If you have been exploring agent skills elsewhere, for example Google's [Ask AdMob agent skills](/ask-admob-gemini-agent-skills/), the format will look familiar.

On safety, the December post says skills are scanned by VirusTotal before they are saved, checking for prompt injection and for links to known malware, malicious domains or phishing sites.

## Who can use Gemini in Chrome skills?

Skills first launched on April 14, 2026, rolling out on Mac, Windows and ChromeOS to users with Chrome set to English (US), according to Google's [original launch post](https://blog.google/products-and-platforms/products/chrome/skills-in-chrome/). The December update widens that to every region and language Gemini in Chrome supports, on desktop only.

For companies, a [Google Workspace Updates post from May 6](https://workspaceupdates.googleblog.com/2026/05/turn-your-ai-prompts-into-one-click-tools-using-skills-in-Chrome.html) says skills are available to eligible Workspace users across Business, Enterprise, Education and several other editions. It adds: "There is no admin control for skills. It will be on by default for all users with access to Gemini in Chrome." IT teams that want to limit it have to manage Gemini in Chrome itself.

## Skills worth building for marketing work

Reference files help most here. Many marketing tasks in the browser repeat the same check against the same document, and that document can now sit inside the skill instead of being pasted into a prompt each time. A few ideas from our side, not from Google:

A brand voice skill that holds your style guide and a few approved samples, set to run when you draft posts or emails. A competitor page skill that compares open product pages against a CSV of your own prices and features. A content brief skill that turns a set of open search results into a brief using your agency's template file. An SEO review skill that checks a draft against your on page checklist before it goes to the client.

Writing these well is mostly prompt craft, which we cover in our guide to [prompt engineering for marketing professionals](/prompt-engineering-marketing-professionals/), and many of the workflows in [AI for SEO](/ai-for-seo-artificial-intelligence/) translate directly into skills. Chrome's own guide gives four rules for skills that trigger reliably.

![Steps for writing a Gemini in Chrome skill that runs automatically](/images/infographics/ig-gemini-in-chrome-skills-update-1.webp)

One caution for client work. Reference files hold whatever you put in them, so keep confidential pricing or client data out of skills unless your organisation has approved Gemini in Chrome for that kind of material.

## Start with the skills you already have

The practical step is small. Open Chrome's menu, go to Extensions and skills, then Manage skills, and look at what you already have. Rewrite the descriptions of the two or three skills you use most so they say clearly when they should run, attach the file each one depends on, and decide which ones you actually want running without being asked. If your team is already weighing Google's models for other work, our look at [Gemini 4 Neon for marketers](/gemini-4-neon-marketers/) covers price and access.
