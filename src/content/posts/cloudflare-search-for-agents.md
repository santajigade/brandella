---
title: "Cloudflare Search for Agents: Site Search Built for AI"
slug: "cloudflare-search-for-agents"
date: "2026-11-30T18:00:00+05:30"
updated: "2026-12-13T22:54:00+05:30"
author: "santajigade"
categories: ["development"]
primaryCategory: "development"
tags: ["Cloudflare", "Search for Agents", "AI Search", "AI agents", "AI crawlers"]
description: "Cloudflare Search for Agents gives any site a search endpoint for AI agents. How it works, the defaults, AI Search billing since December 1 and what to check."
focusKeyword: "cloudflare search for agents"
takeaways:
  - "Cloudflare Search for Agents indexes your site and serves results at /.well-known/search, returning page content in Markdown, not a generated answer."
  - "It is available on all plans, including Free with limits. The docs still call it a beta."
  - "AI Search billing began on December 1, 2026, with free monthly allowances and per use prices after that."
  - "Requests to the endpoint still go through your AI Crawl Control and WAF settings."
image: "/images/covers/cloudflare-search-for-agents.webp"
imageAlt: "Cloudflare Search for Agents search endpoint for AI agents"
format: "md"
---

Cloudflare Search for Agents lets a website offer AI agents its own search box. Cloudflare announced it on November 25, 2026 in a blog post, [Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents/). You switch it on for a zone, Cloudflare builds an AI Search index of the site, and agents can query it at a standard address on your domain.

The blog says the feature is "available to all customers, including Free (with limits)." The [Search for Agents documentation](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/), last updated on December 11, 2026, still says it is "available in beta on all plans."

Cloudflare's reason for building it is setup work. Its blog notes that "setting up an AI Search instance for your website requires manually creating and configuring it initially", plus integration work on top. Search for Agents skips that by "automatically creating an index for your zone and exposing APIs that any AI agent can discover and use."

Below are the questions a site owner is likely to ask before turning it on, answered from Cloudflare's own pages.

![Cloudflare Search for Agents in numbers: 100,000 page default crawl limit, 500 pages a day on Workers Free, 10 results per query, billing from December 1, 2026](/images/infographics/ig-cloudflare-search-for-agents-1.webp)

## What does Cloudflare Search for Agents return to an agent?

Your own content, not an answer. Cloudflare's blog says: "this search endpoint returns retrieved content, in Markdown, not a generated answer." The agent gets passages of your text and decides what to do with them.

The endpoint lives at `/.well-known/search` on your domain. An agent sends a GET request with a `q` parameter, or a QUERY request with a plain text body or JSON with a `q` field.

Here is a coding agent, OpenCode, getting its answer through Search for Agents.

<figure class="src-visual"><img src="/images/source/cloudflare-search-for-agents-1.webp" alt="OpenCode coding agent getting its answer while using Cloudflare Search for Agents"><figcaption>Image: <a href="https://blog.cloudflare.com/search-for-agents/" rel="nofollow noopener" target="_blank">Cloudflare</a></figcaption></figure>

## How do agents find the endpoint?

Cloudflare's blog is blunt about why this step exists: "Search isn't much use if the agents don't know it's there." So it advertises the endpoint on every page. It adds four tags to your page `<head>`: `agent:instructions`, `agent:endpoint`, `agent:method` and `agent:documentation`. If you also use Cloudflare's Markdown for Agents, the same details go into YAML front matter. The instructions tag tells agents: "Use this search API to find relevant content across this site with keywords or natural-language queries."

## How do you switch it on?

From the domain's Overview page under Quick Actions, or through the API. The domain must already be onboarded to the Cloudflare account. It is off until you enable it, unlike Cloudflare's newer [page insights sharing setting](/cloudflare-page-insights-sharing/), which is on by default and worth checking while you are in the dashboard.

<figure class="src-visual"><img src="/images/source/cloudflare-search-for-agents-2.webp" alt="Cloudflare dashboard Quick Actions with the toggle for enabling Search for Agents on a zone"><figcaption>Image: <a href="https://blog.cloudflare.com/search-for-agents/" rel="nofollow noopener" target="_blank">Cloudflare</a></figcaption></figure>

## Which pages end up in the index?

The ones Cloudflare can reach from your sitemaps and links. The documentation lists these defaults for a new index:

| Setting | Default |
|---|---|
| How pages are found | Sitemaps and links (Discover) |
| Crawl page limit | 100,000 pages |
| Crawl depth | Five link hops |
| Sync interval | Every 24 hours |
| Subdomains | Off |
| Search type | Hybrid |
| Maximum results | 10 chunks per query |
| Chunk size | 1,024 tokens |

Pages missing from the sitemap and not linked internally may never be indexed, and subdomains are left out unless you turn them on. Our guide to [XML sitemaps in the AI search era](/what-is-xml-sitemap-ai-search-era/) covers what a clean sitemap should include.

## What does it cost now that billing has started?

Cloudflare's [AI Search limits and pricing page](https://developers.cloudflare.com/ai-search/platform/limits-pricing/) said "AI Search billing begins on December 1, 2026", so anything past the free allowance is now charged. Every account gets 5 million ingestion tokens, 10 GB-month of storage, 1,000 semantic queries and 1,000 full text queries a month. After that:

- $0.75 per million tokens for ingestion
- $2.00 per GB-month for storage
- $0.75 per 1,000 semantic, vector or hybrid queries
- $0.10 per 1,000 full text queries

Size matters on the free tier. Cloudflare says that "On Workers Free, the daily limit of 500 pages is the binding one", so a large site on Free will take a long time to index fully. The Paid plan has no daily page cap.

## Can you stop some agents from using it?

Yes. The docs say: "Requests to the search endpoint remain subject to your AI Crawl Control and Web Application Firewall (WAF) configurations." If you block an agent at the firewall, it can't use the endpoint either.

So the choices you have already made about AI crawlers carry over. Our post on [Google-Agent traffic](/google-agent-traffic-allow-guide/) explains why some sites now let certain agents through, and [Google's newly documented crawlers](/google-crawlers-fetchers-documented/) is worth reading before you change any bot rules.

## Checks before you flip the switch

![Steps for site owners: decide if agents should search your site, check your sitemap and links, review AI Crawl Control and WAF rules, turn it on, test the endpoint, watch usage after December 1](/images/infographics/ig-cloudflare-search-for-agents-2.webp)

Our own checklist, based on Cloudflare's documentation:

- Agreed internally that AI agents should be able to search your content. For a publisher that is a business decision as much as a technical one.
- Sitemap and internal links cover the pages you want found.
- AI Crawl Control and WAF rules match the access policy you actually want.
- Default settings and the pricing notice reviewed in Quick Actions before you confirm.
- Endpoint tested with a request to `/.well-known/search?q=` plus a query, and the returned Markdown read through.
- AI Search usage compared with the free allowance each month.

New to making a site readable for AI tools? Our [llms.txt explainer](/llms-txt-explained/) covers a related approach that works on any host.
