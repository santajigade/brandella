---
title: "Perplexity Time Machine API: Search the Web as It Was"
slug: "perplexity-time-machine-api"
date: "2026-11-26T06:44:00+05:30"
updated: "2026-12-12T12:45:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["Perplexity", "Perplexity API", "Time Machine", "AI agents", "Search API"]
description: "The Perplexity Time Machine API returns search results and pages as they were up to 365 days ago. How it works, its limits and how marketers can use it."
focusKeyword: "perplexity time machine"
takeaways:
  - "Perplexity added a snapshot_as_of setting to its Search API and Context API in November 2026, called Time Machine."
  - "Results come from copies Perplexity saved at or before the cutoff, which can be up to 365 days in the past."
  - "Time Machine requests never fetch live pages, and pages with no stored copy are left out or return no_content."
  - "It cannot be combined with recency or date filters, and snapshot reads return text but not HTML or links."
  - "Perplexity built it for testing agents and backtesting forecasts; marketers can also use it to check past search visibility."
image: "/images/covers/perplexity-time-machine-api.webp"
imageAlt: "Perplexity Time Machine API returning past web search results"
format: "md"
---

Perplexity Time Machine lets developers search the web as it looked on a past date. The [Perplexity API changelog](https://docs.perplexity.ai/docs/resources/changelog) for November 2026 says the Search API and the Context API now accept a `snapshot_as_of` cutoff up to 365 days in the past, and each result comes from the copy Perplexity saved at or before that time.

[The Next Web](https://thenextweb.com/news/perplexity-time-machine-ai-agents-past-web) reported the launch on November 25, 2026, a day after Epochal, a startup from three of xAI's co-founders, launched a similar product.

It is a developer feature, but it answers a question marketers keep asking about AI search: what would an answer engine have found about my brand last month? Until now that meant screenshots or third party trackers. Below we compare Time Machine with a normal Perplexity search, with Exa in Perplexity's own test, and with the tools marketers already use.

![Perplexity Time Machine at a glance: cutoff up to 365 days back, Search API and Context API plus Agent API tools, never fetches live, 1 request per second default rate limit](/images/infographics/ig-perplexity-time-machine-api-1.webp)

## Time Machine search versus a normal Perplexity search

The request looks almost the same. You add `snapshot_as_of` to a `POST /search` request with an RFC 3339 time that includes a time zone, such as `2026-11-01T00:00:00Z`. The [Time Machine documentation](https://docs.perplexity.ai/docs/search/time-machine.md) says search then only looks at copies saved by that cutoff, and each result's title, snippet and date come from that copy. The response format matches a normal search, except `last_updated` is left out.

The behaviour is where the two part ways:

| Setting or behaviour | With Time Machine |
|---|---|
| Cutoff range | Not in the future, not more than 365 days ago |
| Live fetching | Never |
| Domain and language filters | Allowed |
| Recency and date filters | Not allowed |
| People search | Not allowed |
| Context formats | Markdown and highlights only, no HTML or links |
| Default rate limit | 1 request per second |

Two details change how you read the results. The cutoff is compared with when Perplexity saved the page, not with a date printed on it. And if Perplexity has no stored copy from before the cutoff, search drops the page, so you can get fewer results than `max_results` or none at all.

A search result is only a snippet. To read full pages as they were, send the URLs to `POST /v1/context` with the same `snapshot_as_of`. The Context API returns `status.type` as `no_content` when there is no stored copy, and also when the page returned 404 or 410 at the time. Stored copies keep the page text but not its HTML or links, which is why those formats are missing. Inside the Agent API, the setting goes in the `filters` of the `web_search` and `fetch_url` tools, and the Python library from version 0.50.0 and the TypeScript SDK from 0.45.0 accept a date object.

On cost, the Context docs say only successful results are billed, and The Next Web reports that Time Machine costs the same as Perplexity's other API calls.

## Perplexity Time Machine versus Exa, by Perplexity's numbers

Perplexity's docs name two uses: evaluating an agent on questions with known answers, and backtesting a forecast. According to The Next Web, Perplexity trained a model on the tool to forecast 2026 Polymarket political events, and it scored 0.80 in Perplexity's own test against the market's 0.79.

Its launch blog also compared Time Machine with Exa on 1,000 queries per set. These are Perplexity's figures, not an independent test. The first chart shows how many results carried a publication date.

<figure class="src-visual"><img src="/images/charts/chart-perplexity-time-machine-api-1.webp" alt="Bar chart: share of search results with a publication date, Perplexity Time Machine 98.8 to 99.5 percent vs Exa 66.1 to 77.7 percent"><figcaption>Chart: Brandella Journal, data from <a href="https://perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine" rel="nofollow noopener" target="_blank">Perplexity</a></figcaption></figure>

The second shows how often a query returned at least one page flagged for content from after the cutoff, which is the leak a backtest cannot afford.

<figure class="src-visual"><img src="/images/charts/chart-perplexity-time-machine-api-2.webp" alt="Bar chart: queries with a page flagged for post cutoff content, Time Machine 1.8, 2.0 and 3.8 percent vs Exa 6.2, 2.2 and 5.2 percent"><figcaption>Chart: Brandella Journal, data from <a href="https://perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine" rel="nofollow noopener" target="_blank">Perplexity</a></figcaption></figure>

## Time Machine versus screenshots and rank trackers

Perplexity built this for AI testing. The marketing uses below are our ideas, not features Perplexity promotes.

![How to use Perplexity Time Machine for search checks: pick 10 to 20 queries, choose cutoff dates, run with snapshot_as_of, compare your URLs, read stored text, log missing pages as no stored copy](/images/infographics/ig-perplexity-time-machine-api-2.webp)

A screenshot only exists if someone took it at the time. Time Machine lets you go back after the fact. Pick 10 to 20 queries that matter for your brand, choose two or three cutoff dates inside the last 365 days, such as before and after a content update, a PR push or a site migration, and run each query with `snapshot_as_of`. Add `search_domain_filter` if you want to focus on certain sites. Save the results with the cutoff date, compare which of your URLs appear at each point and which competitor pages replaced them, then send the URLs that matter to the Context API to read the text Perplexity stored.

Two cautions keep this honest. Coverage depends on when Perplexity happened to save a page, so log a missing page as "no stored copy" rather than "not ranking." And these are Perplexity API results, not what Google, ChatGPT or even the Perplexity consumer app showed users, so a rank tracker still answers a different question. Rank tracking has had its own reliability problems lately, as our post on the [Google sign-in wall test](/google-sign-in-wall-rank-trackers/) showed, and for how Perplexity picks sources in the first place, see [how Perplexity AI finds and ranks sources](/how-perplexity-ai-finds-ranks-sources/).

## Which tool to use for which question

| Your question | Use | Why |
|---|---|---|
| Did my pages show up in Perplexity's results before and after a change? | Search API with `snapshot_as_of` | Results come from copies saved at the cutoff |
| What did a page say on a past date? | Context API with the same cutoff | Returns the stored text as markdown or highlights |
| What were a page's old markup or internal links? | Not Time Machine | Stored copies keep no HTML or links |
| What results appeared in the last few days? | Normal search with a recency filter | Recency filters cannot be combined with `snapshot_as_of` |
| How did my AI agent score on a fixed set of questions? | Agent API tools with `snapshot_as_of` in `filters` | The snapshot does not drift as the web changes |
| What did Google or ChatGPT show users? | Screenshots or a rank tracker | Time Machine covers Perplexity API results only |
| What did the web look like more than a year ago? | Not Time Machine | The cutoff cannot be older than 365 days |

If you are thinking about how AI tools read your site more broadly, our [AI friendly website setup guide](/ai-friendly-website-chatgpt-gemini-claude-perplexity/) covers the basics, and [Perplexity Teammates](/perplexity-teammates-ai-agents-for-work/) explains Perplexity's agents for work.
