---
title: "Cloudflare Search for Agents: Site Search Built for AI"
slug: "cloudflare-search-for-agents"
date: "2026-11-30T18:00:00+05:30"
author: "santajigade"
categories: ["development"]
primaryCategory: "development"
tags: ["Cloudflare", "Search for Agents", "AI Search", "AI agents", "AI crawlers"]
description: "Cloudflare Search for Agents gives any site a search endpoint for AI agents. How it works, the defaults, the December 1 billing start and what to check."
focusKeyword: "cloudflare search for agents"
takeaways:
  - "Cloudflare Search for Agents indexes your site and serves results at /.well-known/search, returning page content in Markdown, not a generated answer."
  - "It is available on all plans, including Free with limits. The docs call it a beta."
  - "AI Search billing begins on December 1, 2026, with free monthly allowances and per use prices after that."
  - "Requests to the endpoint still go through your AI Crawl Control and WAF settings."
image: "/images/covers/cloudflare-search-for-agents.webp"
imageAlt: "Cloudflare Search for Agents search endpoint for AI agents"
format: "md"
---

Cloudflare Search for Agents lets a website offer AI agents its own search box. Cloudflare announced it on November 25, 2026 in a blog post, [Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents/). You switch it on for a zone, Cloudflare builds an AI Search index of the site, and agents can query it at a standard address on your domain.

The blog says the feature is "available to all customers, including Free (with limits)." The [Search for Agents documentation](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) describes it as "available in beta on all plans."

It matters now because of timing. Cloudflare's [AI Search limits and pricing page](https://developers.cloudflare.com/ai-search/platform/limits-pricing/) says "AI Search billing begins on December 1, 2026." Anyone who turns it on should know what it costs past the free allowance.

![Cloudflare Search for Agents in numbers: 100,000 page default crawl limit, 500 pages a day on Workers Free, 10 results per query, billing from December 1, 2026](/images/infographics/ig-cloudflare-search-for-agents-1.webp)

## How Cloudflare Search for Agents works

Once enabled, the search endpoint lives at `/.well-known/search` on your domain. An agent sends a GET request with a `q` parameter, or a QUERY request with a plain text body or JSON with a `q` field.

The response is not an AI answer. Cloudflare's blog says: "this search endpoint returns retrieved content, in Markdown, not a generated answer." The agent gets your own text and works with it.

Here is how it looks when a coding agent, OpenCode, gets its answer through Search for Agents.

<figure class="src-visual"><img src="/images/source/cloudflare-search-for-agents-1.webp" alt="OpenCode coding agent getting its answer while using Cloudflare Search for Agents"><figcaption>Image: <a href="https://blog.cloudflare.com/search-for-agents/" rel="nofollow noopener" target="_blank">Cloudflare</a></figcaption></figure>

To help agents find the endpoint, Cloudflare adds four tags to your page `<head>`: `agent:instructions`, `agent:endpoint`, `agent:method` and `agent:documentation`. If you also use Cloudflare's Markdown for Agents, the same details go into YAML front matter.

You can enable it from the domain's Overview page under Quick Actions, or through the API. Your domain must already be onboarded to the Cloudflare account. Unlike Search for Agents, Cloudflare's newer [page insights sharing setting](/cloudflare-page-insights-sharing/) is on by default, so check it too.

Here is the switch in the Cloudflare dashboard.

<figure class="src-visual"><img src="/images/source/cloudflare-search-for-agents-2.webp" alt="Cloudflare dashboard Quick Actions with the toggle for enabling Search for Agents on a zone"><figcaption>Image: <a href="https://blog.cloudflare.com/search-for-agents/" rel="nofollow noopener" target="_blank">Cloudflare</a></figcaption></figure>

## The default index settings

The documentation lists the defaults Cloudflare uses when it creates the index:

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

Because discovery starts from sitemaps and links, a clean sitemap helps. Our guide to [XML sitemaps in the AI search era](/what-is-xml-sitemap-ai-search-era/) covers what to include. Pages that aren't in the sitemap or linked internally may not reach the index.

## What it costs after December 1

Every account gets a monthly allowance: 5 million ingestion tokens, 10 GB-month of storage, 1,000 semantic queries and 1,000 full text queries. Beyond that, the pricing page lists:

- $0.75 per million tokens for ingestion
- $2.00 per GB-month for storage
- $0.75 per 1,000 semantic, vector or hybrid queries
- $0.10 per 1,000 full text queries

The Workers Free plan has a lower ceiling. Cloudflare says that "On Workers Free, the daily limit of 500 pages is the binding one", so a large site on Free will take a long time to index fully. The Paid plan has no daily page cap.

## Security and access control

Search for Agents doesn't bypass your existing rules. The docs say: "Requests to the search endpoint remain subject to your AI Crawl Control and Web Application Firewall (WAF) configurations."

That means the same choices you make about AI crawlers apply here. If you block an agent at the firewall, it can't use the endpoint either. Our post on [Google-Agent traffic](/google-agent-traffic-allow-guide/) explains why some sites now allow certain agents through, and [Google's newly documented crawlers](/google-crawlers-fetchers-documented/) is worth reading before you change any bot rules.

## What site owners should do now

![Steps for site owners: decide if agents should search your site, check your sitemap and links, review AI Crawl Control and WAF rules, turn it on, test the endpoint, watch usage after December 1](/images/infographics/ig-cloudflare-search-for-agents-2.webp)

These steps are our recommendations, based on Cloudflare's documentation.

1. Decide whether you want AI agents to search your content at all. For a publisher, that's a business choice as much as a technical one.
2. Check your XML sitemap and internal links, since the index is built from them.
3. Review your AI Crawl Control and WAF rules first, so the endpoint follows the access policy you actually want.
4. Turn it on from Quick Actions and review the default settings and pricing notice before you confirm.
5. Test it yourself with a request to `/.well-known/search?q=` plus a query, and read the Markdown that comes back.
6. Watch AI Search usage after December 1 and compare it with the free allowance.

If you are new to making a site readable for AI tools, our [llms.txt explainer](/llms-txt-explained/) covers a related approach that works on any host.

## FAQ about Cloudflare Search for Agents

### Does Search for Agents give AI agents a written answer?

No. Cloudflare says the endpoint returns retrieved content in Markdown, not a generated answer.

### Is Cloudflare Search for Agents free?

It is available on all plans, including Free with limits. AI Search billing starts on December 1, 2026, with a monthly allowance before charges apply.

### Can I block some agents from using it?

Yes. Requests to the endpoint follow your AI Crawl Control and WAF configuration.

### Does it index subdomains?

Not by default. The documentation lists subdomains as off in the default settings.
