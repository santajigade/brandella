---
title: "Clarity MCP AI Visibility: Ask an AI About Your Citations"
slug: "clarity-mcp-ai-visibility"
date: "2026-12-04T07:05:00+05:30"
updated: "2026-12-14T13:05:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Microsoft Clarity", "MCP", "AI visibility", "AI crawlers", "AI search"]
description: "Clarity MCP AI Visibility lets you ask an AI assistant about your AI citations, AI crawler activity and Topic Insights. What it does and how to set it up."
focusKeyword: "clarity mcp ai visibility"
takeaways:
  - "Microsoft Clarity added AI Visibility data to its MCP server on December 2, 2026."
  - "You can ask an AI assistant about AI citations, AI crawler activity and Topic Insights in plain language."
  - "Sign in now uses a browser-based flow, and existing API token users need to update their setup."
  - "Clarity says Topic Insights uses simulations and gives directional insights, not a measure of all live AI conversations."
image: "/images/covers/clarity-mcp-ai-visibility.webp"
imageAlt: "Microsoft Clarity MCP AI Visibility"
format: "md"
---

Microsoft has connected its AI Visibility reports to the Clarity MCP server. In a [Clarity blog post published December 2, 2026](https://clarity.microsoft.com/blog/ai-visibility-clarity-mcp-server/), the team says Clarity MCP AI Visibility lets you query AI citation data, AI crawler activity and Topic Insights from an AI assistant using plain-language questions.

Picture a content lead on a Monday morning. Until now, finding out which pages AI answers cite meant opening Clarity, clicking through the AI Visibility dashboards and copying numbers into a planning doc. With this update, the same person can type "Which AI queries cited my domain most often in the last seven days?" into Claude Desktop or Visual Studio Code and get the answer in the chat where the content plan is being written.

## From dashboard to chat window

MCP, the Model Context Protocol, is the standard that lets tools like Claude Desktop or Visual Studio Code pull data from other services. Clarity [launched its MCP server in June 2025](https://clarity.microsoft.com/blog/introducing-the-microsoft-clarity-mcp-server-a-smarter-way-to-fetch-analytics-with-ai/) so people could ask for metrics such as scroll depth, engagement time and total traffic, filtered by browser, OS, country or device. Now the same connection reaches the reports that show how your site appears in AI answers.

<figure class="src-visual"><img src="/images/source/clarity-mcp-ai-visibility-1.webp" alt="Microsoft Clarity illustration announcing the Clarity MCP server"><figcaption>The image Microsoft used when it launched the Clarity MCP server. Image: <a href="https://clarity.microsoft.com/blog/introducing-the-microsoft-clarity-mcp-server-a-smarter-way-to-fetch-analytics-with-ai/" rel="nofollow noopener" target="_blank">Microsoft Clarity</a></figcaption></figure>

The sign-in has changed too. Clarity replaced manually generated API tokens with a browser-based OAuth sign-in. From the assistant you can discover projects, switch between them, set a default project and compare across projects "while maintaining your existing project permissions." For an agency that looks after several sites, that means one assistant session can work across all of its Clarity projects.

If you already use the Clarity MCP server with an API token, Microsoft says you need to update your configuration to use the new sign-in to get the full feature set. Setup notes are in the [Clarity MCP server repository on GitHub](https://github.com/microsoft/clarity-mcp-server).

## What Clarity MCP AI Visibility can answer

![Clarity MCP AI Visibility: the three data areas you can query](/images/infographics/ig-clarity-mcp-ai-visibility-1.webp)

The update covers three areas of Clarity's [AI Visibility](https://clarity.microsoft.com/ai-visibility) feature, and Microsoft's post gives one sample question for each:

- **AI citations.** Citation metrics, most-cited pages, related queries and topics, and trends over time. Sample: "Which AI queries cited my domain most often in the last seven days?"
- **AI crawler activity.** Crawler trends, most requested pages, content types and HTTP status codes. Sample: "Which AI crawlers requested my site in the last seven days, and which pages returned errors?"
- **Topic Insights.** Citation rates, competitive visibility, content strengths and gaps. Sample: "What content opportunities does my latest Topic Insights report suggest?"

Clarity also ties crawler data to traffic through "scrape-to-referral insights," which compare how often AI crawlers fetch your pages with the AI-referred visits you get back. With the right project permissions, you can create, regenerate and delete Topic Insights reports through MCP as well.

The announcement does not name specific AI platforms or crawlers. It refers to AI platforms and AI crawlers in general, and any MCP-compatible client can connect; Microsoft names Visual Studio Code and Claude Desktop as examples.

## The data has to exist before the assistant can read it

The MCP server only passes on what your Clarity project already collects, and two of the three areas need setup first.

Crawler data comes from Clarity's [AI Bot Activity dashboard](https://clarity.microsoft.com/blog/ai-bot-activity-in-clarity/), which Microsoft says uses "real server-side logs collected through CDN integrations" rather than the Clarity script on your pages. A project admin has to connect a supported CDN (Microsoft names Fastly, Amazon CloudFront and Cloudflare) in the AI Visibility section of Project Settings. WordPress sites on the latest Clarity plugin get it automatically. Microsoft also notes that the feature "does not block bots or manage access directly," so fixing what it finds is still your job.

Topic Insights has its own limits. Microsoft's [Topic Insights announcement](https://clarity.microsoft.com/blog/topic-insights-announcement/) from July 2026 says it is in beta, each project gets 10 reports per week, and you need to verify your domain to enable Citations before you can open it. You define representative prompts and topics, and Clarity evaluates AI-generated answers to see which domains and pages they cite. Microsoft says it uses GPT-5.3 with WebIQ as the search grounding layer, and that "Topic Insights is available to everyone in Microsoft Clarity." The same post says AI Visibility features are limited to eligible website categories, so some projects may not see every report.

The December post is upfront about accuracy as well. Topic Insights "uses simulations" and gives directional insights. Microsoft says the results are not measurements of all live AI conversations or guarantees of future citations.

## Where to start this week

![Steps to set up and use Clarity MCP AI Visibility](/images/infographics/ig-clarity-mcp-ai-visibility-2.webp)

Start with the crawler question, because it is the one with a clear fix. Pages that return errors to AI crawlers cannot be used in answers built from those fetches. Install the latest Clarity MCP server, sign in through the browser, pick your project and ask which AI crawlers hit errors in the last seven days. If the answer comes back empty, check that a CDN is connected before you assume all is well. Our guide to [structuring HTML for AI crawlability](/structuring-html-for-ai-crawlability/) covers what to fix once you have the list.

Next, ask for your most-cited pages and the queries behind them, and put that list next to the pages you actually want cited. The gap between the two is your content brief. The scrape-to-referral data helps here too: a page that crawlers fetch often but that sends few visitors back is worth a second look.

Use Topic Insights for ideas, not as a scoreboard. With 10 reports a week per project, spend them on the topics that matter most to revenue, and judge results with citation and crawler data instead. Pair those with the AI click data Google now shows, which we covered in [Search Console AI clicks for AI Overviews and AI Mode](/search-console-ai-clicks-live/).

Finally, save your prompts and run the same ones every week, so the answers become a trend line rather than a one-off snapshot. Our earlier piece on [Clarity agentic analytics](/microsoft-clarity-agentic-analytics/) shows other ways Clarity tracks AI traffic. This advice is Brandella's own, built on Microsoft's setup guide.
