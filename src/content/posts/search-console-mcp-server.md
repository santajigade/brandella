---
title: "Search Console MCP Server Found: What SEOs Should Know"
slug: "search-console-mcp-server"
date: "2026-12-23T06:44:00+05:30"
author: "santajigade"
categories: ["seo", "google-search-console"]
primaryCategory: "google-search-console"
tags: ["Google Search Console", "MCP", "AI agents", "Search Console API", "AI Mode"]
description: "An undocumented Search Console MCP server lets AI assistants query your search data. What it returns, how SEOs set it up and why to treat it with care."
focusKeyword: "search console mcp server"
takeaways:
  - "SEOs found an undocumented Search Console MCP server at searchconsole.googleapis.com/mcp; Google has not announced it."
  - "It returns clicks, impressions, CTR and position, plus AI Overviews and AI Mode data by day and page, not by query."
  - "Search Engine Journal counted two read-only tools on December 22, down from three in October."
  - "It is free and uses the read-only webmasters scope, but Search Console is not on Google's supported MCP products list."
image: "/images/covers/search-console-mcp-server.webp"
imageAlt: "Undocumented Google Search Console MCP server"
format: "md"
---

SEOs have found a Search Console MCP server that Google never announced. It sits at `searchconsole.googleapis.com/mcp` and lets an AI assistant such as Claude query your Search Console performance data in plain language. [Search Engine Roundtable](https://www.seroundtable.com/google-search-console-mcp-42834.html) reported it on December 22, 2026, noting that "Google has not announced MCP support for Search Console, not yet at least."

Christian Amling of 1ClickNinja flagged it on LinkedIn, writing that "Google has its own MCP server for Search Console and tells no one." He said it "delivers clicks, impressions, CTR, and position directly from Google." An SEO posting as Birkhoff had shared it on X a couple of weeks earlier, calling it "complete free" with a setup time of five minutes.

Unlike the community Search Console connectors, this one runs on Google's own API host. It is also undocumented, so it is worth knowing its limits before you build reports on it.

## What the Search Console MCP server returns

Reports from people who have connected it line up on the basics. Here is what is known as of December 22:

| Area | What testers report |
|---|---|
| Standard search data | Clicks, impressions, CTR and average position |
| AI Overviews and AI Mode data | Clicks, impressions and CTR by day and by page; query level requests return an error |
| Tools exposed | `sites_list` and `query`, both read-only, per Search Engine Journal |
| AI scope | A `GENERATIVE_AI` scope labelled "Performance in generative AI features only" |
| Missing | URL inspection, sitemaps and index status |
| Cost | Free; no quotas have been reported |
| Access | OAuth with the read-only `webmasters.readonly` scope |

The AI data limits match what Google documented for the regular API. On December 9 the Search Central blog [added generative AI performance data to the Search Console API](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms): an optional `scope` parameter set to `generativeAi` returns clicks, impressions and CTR from AI Overviews, AI Mode and Discover generative AI features, with history back to May 18, 2026. Average position and query level breakdowns are not included. We covered that launch in [Search Console API generative AI data](/search-console-api-generative-ai-data/).

Amling said the AI Overviews and AI Mode numbers come through the `GENERATIVE_AI` scope parameter. [Windgrove](https://windgrove.ai/blog/google-search-console-mcp), which tested the server with Claude Code on December 11, found that AI data could be split by page, country, device and date, with history back to May 18, 2026. Splitting it by query returned an error. Windgrove only tested Claude Code; it said OpenAI's Codex "should work" but did not confirm it.

The MCP server gives you no new data. It changes how you ask for it: instead of writing code, you ask an assistant "which pages lost AI Mode clicks last week?" and it calls the API for you.

## Why did a tool disappear?

Search Engine Journal's Matt G. Southern traced the tool list over time. A GitHub pull request from October 25 showed three tools: `sites_list`, `query` and `get`. An API directory record from December 8 also listed three. By December 22 only two were left.

<figure class="src-visual"><img src="/images/charts/chart-search-console-mcp-server-1.webp" alt="Bar chart of tools exposed by the Search Console MCP server: 3 on October 25, 3 on December 8 and 2 on December 22, 2026"><figcaption>Chart: Brandella Journal, data from Search Engine Journal reporting, December 22, 2026</figcaption></figure>

Nobody outside Google knows why. A tool dropping out is exactly the kind of change you should expect from an undocumented endpoint, and it is the main reason to keep anything built on it light.

Google has been adding MCP to its services for a year. A December 2025 [Google Cloud announcement](https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services) said: "We are incrementally releasing MCP support for all our services," starting with Maps, BigQuery, Compute Engine and Kubernetes Engine. Those managed servers come with IAM access control, audit logging and Model Armor. Search Console, though, is not on Google's [supported MCP products list](https://docs.cloud.google.com/mcp/supported-products), last updated December 17, 2026. If MCP is new to you, start with our [beginner's guide to Model Context Protocol](/mcp-model-context-protocol-explained-beginners/).

## Connecting it without regrets

The steps people have shared need a Google Cloud project and about five minutes.

### The basic setup

1. Enable the Google Search Console API in your Cloud project.
2. Configure the OAuth consent screen. Gmail users pick External and publish the app under the Audience tab, "or your login expires every 7 days," as Birkhoff warned. Workspace users can pick Internal.
3. Create an OAuth client of type Desktop app and copy the client ID and secret.
4. Add the MCP URL, client ID, secret and the `https://www.googleapis.com/auth/webmasters.readonly` scope to your AI client. Windgrove published a one line command for Claude Code; after adding it, you run `/mcp` in a new session, pick the server and choose Authenticate.
5. Sign in. Because the app is your own and unverified, Google shows a "Google hasn't verified this app" screen; choose Advanced, then Continue.

Jerome Salomon of Oncrawl reported a quicker route for a test: a token from the OAuth Playground with read-only Search Console access, which he said is "valid for around an hour."

### Keep it read-only

Use only the read-only scope, even if your client offers full access. Keep the client secret out of shared repos and team chat. Add the connection on a personal or test account first, and check what your AI client logs, since every answer passes your site data through that tool.

### Sanity check the answers

Windgrove's author shared his own numbers: 4,880 AI impressions and 14 clicks over 28 days to December 7, a CTR of 0.3%. Small numbers like that are easy for an assistant to over-read. Compare what the assistant reports against the [Search Console performance report](/search-console-performance-report/) for the same dates before you act, and remember the data runs a few days behind.

## Will Google make it official?

The likeliest outcome is that Google documents the server, as it has done for other products, and adds it to the supported list. Until then, treat it as a convenient way to explore data and draft questions, not as the source for client reporting.

If you need dependable automation today, the documented Search Console API is still the safer base. Our guide to [Search Console data pulls with Python](/google-search-console-data-pulls-with-python/) covers a setup you control. If Google confirms the MCP server later, you can point the same questions at it.
