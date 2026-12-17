---
title: "Cloudflare Radar 2026: Bots Now Send 60% of HTML Requests"
slug: "cloudflare-radar-2026-bots"
date: "2026-12-17T17:40:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Cloudflare Radar", "Bot traffic", "AI crawlers", "Googlebot", "AI agents"]
description: "Cloudflare Radar 2026 shows bots sent 60% of HTML requests, Google's verified bot share fell to 26% and Claude led AI agent traffic."
focusKeyword: "cloudflare radar 2026"
takeaways:
  - "Bots sent 60% of HTML requests on Cloudflare in 2026. Automated requests grew 94% against 27% for human requests."
  - "Google's share of verified bot traffic fell from 37% in January to 26% in November as Meta, Anthropic and others crawled more."
  - "Search crawlers (18.5%) moved ahead of AI training crawlers (17.5%) in November, after training bots led for most of the year."
  - "Claude averaged 50.2% of AI agent requests in Q4 2026, ahead of ChatGPT at 21.5%."
  - "87% of the top 200,000 domains now publish robots.txt, but only 9.6% use content signals."
image: "/images/covers/cloudflare-radar-2026-bots.webp"
imageAlt: "Cloudflare Radar 2026 bot traffic findings"
format: "md"
---

Bots now make most of the requests for web pages. The Cloudflare Radar 2026 Year in Review, published on December 16, 2026, found that 60% of requests for HTML content on Cloudflare's network came from bots this year. Cloudflare's Lai Yi Ohlsen wrote up the findings in [A year in milliseconds](https://blog.cloudflare.com/radar-2026-year-in-review/), and the [full Radar report](https://radar.cloudflare.com/year-in-review/2026) has the charts and tables.

People did not leave. Cloudflare's own explanation is that "bots became the majority because their ranks grew faster, not because people went away." On a fixed set of websites tracked since the week of January 12, human requests grew 27% while automated requests grew 94%.

The report also breaks down who those bots are, what they crawl for and how few sites have prepared for AI agents, which is where SEO teams will find the most to act on.

## Who sends verified bot traffic now

Verified bots are crawlers Cloudflare can tie to a known operator, such as Googlebot or Meta's crawlers. Google still sends the most, but its lead shrank all year. The blog says Google's share "fell from 37% in January to 26% in November." The report text gives the quarterly view, 35% in Q1 against 27% in Q4, and its November table shows 26.1%.

Meta and Anthropic both grew their request volume over the same period. Anthropic and Parallel appear in the November table as new operators for 2026, while Baidu (up 3.2 points) and Apple (up 2.3 points) also gained share. OpenAI fell 3.8 points to 6.2%.

<figure class="src-visual"><img src="/images/charts/chart-cloudflare-radar-2026-bots-1.webp" alt="Bar chart of verified bot request share by operator in November 2026, led by Google at 26.1%"><figcaption>Chart: Brandella Journal, data from <a href="https://radar.cloudflare.com/year-in-review/2026" rel="nofollow noopener" target="_blank">Cloudflare Radar 2026 Year in Review</a></figcaption></figure>

A falling share does not mean Googlebot crawls your site less. Total bot traffic grew sharply, so Google can send the same or more requests while other operators take a bigger slice. What it does mean is that your server logs now carry many more non-Google crawlers than a year ago, and some of them come from companies most SEO audits never check.

If you have not looked at your raw logs this year, our guide to [Python log file analysis for Googlebot crawl behaviour](/python-log-file-analysis-googlebot-crawl-behavior/) shows a simple way to start. Google has also [documented 12 more crawlers and fetchers](/google-crawlers-fetchers-documented/), which helps when you sort Google's own traffic by purpose.

## Search crawlers overtook AI training bots in November

Cloudflare also groups verified bots by what they are for. The swing this year was between bots that train AI models and bots that fetch pages for search. AI training crawlers "began out-crawling Googlebot in February," the blog says, "but in November search crawlers moved ahead."

Googlebot gets its own row because it serves both search and training. Here is the November split, with the change between Q1 and Q4 2026.

| Crawler purpose | Share of verified bot requests, November 2026 | Change, Q1 to Q4 |
|---|---|---|
| Search | 18.5% | +10 points |
| AI training | 17.5% | -2.8 points |
| Googlebot (search and training) | 13.1% | -6.9 points |
| Social and link preview | 11.5% | +4.2 points |
| SEO tools | 9.9% | -2.6 points |
| Monitoring and operations | 9.5% | +0.9 points |
| Ads verification | 8.4% | -2.1 points |
| Mixed purpose | 7.9% | +0.9 points |
| AI agents | 1.0% | -0.1 points |

Search crawlers gained 10 points in a year. Answer engines and AI search products need fresh pages at the moment someone asks a question, and that shows up as search style crawling rather than bulk training. Blocking every AI bot by default in robots.txt can therefore cut you out of products that send visitors, not only out of training sets.

## Claude leads AI agent requests

Agents are a different group again. These are AI tools that visit a page on a user's behalf, for example to read a product page or complete a task. Cloudflare says Claude "overtook ChatGPT in September" and ended the year with about half of all agent requests.

<figure class="src-visual"><img src="/images/charts/chart-cloudflare-radar-2026-bots-2.webp" alt="Bar chart of AI agent request share in Q4 2026, with Claude at 50.2% and ChatGPT at 21.5%"><figcaption>Chart: Brandella Journal, data from <a href="https://radar.cloudflare.com/year-in-review/2026" rel="nofollow noopener" target="_blank">Cloudflare Radar 2026 Year in Review</a></figcaption></figure>

In the Q4 figures, Claude averaged 50.2% (up 46 points since Q1) and ChatGPT 21.5% (down 30 points). TikTok Spider, Muse, Cloudsurf, Google-Agent and DuckAssistBot follow. Cloudflare notes that this chart counts signed or heuristically detected agents, not only verified bots, so treat it as a direction rather than an exact census.

Agent traffic is still small in volume, about 1% of verified bot requests in November. It matters because each visit usually sits close to a decision. Google is building the same pattern into its own products, as our piece on the [Gemini Agent rollout](/gemini-agent-rollout/) explains.

## How ready are sites for AI agents?

The report also scanned the top 200,000 or so domains every week from April 6 to November 30, 2026. It checked only whether each file or signal exists, not what it says.

- robots.txt: 87% of sites, up from 78% in April
- XML sitemap: 73%, up from 62%
- Content signals (machine readable rules on how content may be used): 9.6%, up from 4.0%
- API catalog: 1.0%
- MCP server card: 0.80%, up from 0.01%
- Agent skills files: 0.74%, up from 0.11% in May

Nearly every large site has robots.txt, while the newer agent signals are used by around 1 site in 100. Early adopters have room to stand out, although no standard has clearly won yet.

## What to do with the Cloudflare Radar 2026 data

This is our recommendation, not Cloudflare's. Start with your own logs. Split bot traffic by operator and purpose the way Cloudflare does, and compare it with what Search Console reports for Googlebot. If a crawler uses a lot of server time and sends no visitors, you have a reason to rate limit it. If it belongs to an AI search product your customers use, keep the door open.

Next, read your robots.txt with AI search in mind. If you added AI bot rules in a hurry, check that you are not blocking search and answer crawlers you actually want while trying to stop training bots. Our [robots.txt guide](/robots-txt-complete-guide/) covers the syntax, and [verifying Googlebot properly](/verify-googlebot-reverse-dns-google-cloud/) helps you avoid trusting fake crawlers that copy Google's user agent.

Finally, watch analytics for traffic that does not look like your normal human visitors. With automated requests growing three times faster than human ones, unfiltered bot hits can distort conversion rates and engagement. Our walkthrough on [filtering bot traffic in GA4](/how-to-detect-filter-bot-traffic-ga4/) is a good place to begin.

[Search Engine Journal's summary](https://www.searchenginejournal.com/google-verified-bot-traffic-share-2026/601714/) led with Google's falling share. For planning 2027, the operator and purpose tables are more useful, because they show how many companies besides Google now crawl your pages.
