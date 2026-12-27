---
title: "Google-Agent Traffic: Google Guide to Allowing AI Agents"
slug: "google-agent-traffic-allow-guide"
date: "2026-11-18T06:50:00+05:30"
updated: "2026-12-27T13:00:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Google-Agent", "AI agents", "CDN", "web application firewall", "bot detection"]
description: "Google-Agent traffic now has an official allow guide. Learn how Google-Agent identifies itself and the six setups that still block it on CDNs and firewalls."
focusKeyword: "google-agent traffic"
takeaways:
  - "Google published a technical guide on November 17, 2026 explaining how to allow Google-Agent traffic through CDNs, firewalls and bot tools."
  - "Google-Agent requests carry a Google-Agent user agent token and come from IPs listed in user-triggered-agents.json."
  - "Some requests are also signed with Web Bot Auth, but only a subset, so IP checks still matter."
  - "Rule order, CAPTCHAs, API endpoints, shared IP rate limits, stale IP lists and proxy headers can still block allowed traffic."
image: "/images/covers/google-agent-traffic-allow-guide.webp"
imageAlt: "Google-Agent traffic allow guide for CDN and firewall rules"
format: "md"
---

Google-Agent traffic now has its own official setup guide. On November 17, 2026, Google added a page called [Allow Google-Agent traffic](https://developers.google.com/crawling/docs/crawlers-fetchers/allow-google-agent) to its crawling documentation. It explains how site owners can let Google's AI agents through their content delivery network (CDN), web application firewall (WAF) or bot detection service without switching off security.

This matters for any site where an AI agent might search, filter, book or add to cart for a real person. If your security stack treats that visit like a scraper, the user's task fails and you never get the lead or the sale.

![Infographic comparing how Google-Agent identifies itself by user agent, IP list and Web Bot Auth signature](/images/infographics/ig-google-agent-traffic-allow-guide-1.webp)

## What is Google-Agent, and why does it need an allow guide?

Google describes Google-Agent as "the name used by agents hosted on Google infrastructure" that browse the web and act on requests from users. It is not Googlebot. Googlebot crawls pages for Google Search, while Google-Agent visits because a person asked it to do something.

The agent itself is not new. [Search Engine Roundtable](https://www.seroundtable.com/google-agent-bot-42559.html) noted that it was first documented in March, so the news is the practical allow guide. Google says that explicitly allowing this traffic "helps prevent legitimate requests from being blocked while preserving your existing security controls." The aim is a narrow exception for verified agents, not an open door.

## How can you tell a real Google-Agent request from a fake one?

Google gives three signals, and they work best together.

The first is the User-Agent header, which contains the token Google-Agent. The Chrome version in the same string is a placeholder, so match the token, not the version. The second is the source IP, which should be in Google's user-triggered-agents.json file. Google refreshes that file, so a list you copied once will go stale.

The third is a Web Bot Auth signature. Signed requests carry a Signature-Agent header for agent.bot.goog and use RFC 9421 HTTP Message Signatures, as described on Google's separate [Web Bot Auth page](https://developers.google.com/crawling/docs/crawlers-fetchers/web-bot-auth). Google calls this experimental, and only a subset of requests are signed, so IP checks still carry the weight. A user agent string alone is never enough, since anyone can fake it.

We covered the same weakness for Googlebot when Google warned that [cloud VMs can pass weak verification checks](/verify-googlebot-reverse-dns-google-cloud/). The lesson carries over: verify by network data, not by a name in a header.

## What Google-Agent looks like in your logs

Google's [user-triggered fetchers page](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) lists the exact strings, which helps when you search server or CDN logs. Google-Agent was added to the docs on March 20, 2026, according to the [crawling changelog](https://developers.google.com/crawling/docs/changelog), which said it would roll out "over the next few weeks." Google says it "is used by agents hosted on Google infrastructure to navigate the web and perform actions upon user request." It comes in a mobile and a desktop form:

```text
Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/W.X.Y.Z Mobile Safari/537.36 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)

Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko; compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent) Chrome/W.X.Y.Z Safari/537.36
```

`W.X.Y.Z` stands for the Chrome version, which changes. A log filter on `Google-Agent` catches both forms.

Google publishes three IP files for user-triggered traffic, and only one of them belongs to Google-Agent:

| File | Used for |
|---|---|
| `user-triggered-agents.json` | Google-Agent |
| `user-triggered-fetchers.json` | Other user-triggered fetchers |
| `user-triggered-fetchers-google.json` | Other user-triggered fetchers |

All three sit under `https://developers.google.com/static/crawling/ipranges/`. If you check reverse DNS as well, the same page says user-triggered fetchers on Google-owned addresses resolve to hostnames ending in `gae.googleusercontent.com`, and those on user-owned addresses to `google-proxy-...google.com` names. Google's [verification guide](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) covers the full check. A rule that allows the whole fetcher list instead of `user-triggered-agents.json` lets in more traffic than you meant to.

## In what order should your rule check requests?

Google's page first suggests using your provider's built in Google-Agent verification if it has one. If it does not, the order is the one [PPC Land's walkthrough of the page](https://ppc.land/google-lists-six-ways-sites-still-block-its-ai-agent-after-allowing-it/) lays out: confirm the user agent, confirm the IP range, verify the signature if one is present, and then skip bot challenges for requests that pass.

![Infographic with five steps to allow Google-Agent traffic safely](/images/infographics/ig-google-agent-traffic-allow-guide-2.webp)

Everything else in your security setup stays on. Rate limits for unverified traffic, login protection and spam filters do not change because one verified agent gets through.

## Why do allowed agents still get blocked?

The most useful part of the guide is its troubleshooting list: six cases where a site has an allow rule but legitimate Google-Agent visits still fail.

1. **Rule priority.** The allow rule must run before broad blocks on cloud or data center networks, managed bot rules or "AI agent" category blocks.
2. **Interactive challenges.** CAPTCHAs and JavaScript challenges must be skipped for verified requests, including widgets that only appear after a search or form submit.
3. **Actions and APIs.** Search, filters, product pages, add to cart, booking and the XHR, GraphQL or api endpoints behind them all need the exception, not just the homepage.
4. **Shared IP rate limits.** Google notes that "concurrent requests from multiple users share the same egress pool," so per IP limits can throttle many real users at once.
5. **IP range updates.** Rules based on IPs must stay in sync with user-triggered-agents.json.
6. **Proxy headers.** Load balancers and proxies must pass along the client IP, the User-Agent header and any signature headers.

If you recently put your site behind a CDN, read our note on how [moving to a CDN can cause overblocking](/moving-to-cdn-googlebot-crawl-spike/), because many of the same managed rules are involved.

## Does robots.txt or your ranking come into it?

Not according to Google's documents. The new page does not mention robots.txt, and Google's fetcher list says user triggered fetchers "generally ignore robots.txt rules," as PPC Land points out. The visit starts with a person asking for something, not with an automatic crawl, so your [robots.txt file](/robots-txt-complete-guide/) is not the control point. Access is decided at the CDN, firewall and bot detection layer.

The guide also says nothing about rankings. The risk it describes is practical: a real user's search or booking fails on your site. If you do want to limit agent actions, do it deliberately at the edge. Our story on the [United Airlines AI agents ban](/united-airlines-ai-agents-ban/) shows how one brand chose a stricter path.

## Which Google-Agent traffic fix fits your setup?

This table is our recommendation based on Google's guide, not an official Google statement. Start by asking your developer, host or CDN provider where bot and WAF rules live and who can change them, then search your server or CDN logs for the Google-Agent token and check the status codes it gets.

| If you see this | Do this |
|---|---|
| Your CDN or bot tool has built in Google-Agent verification | Turn that on before writing your own rule |
| No built in option | Build the rule in Google's order: token, then IP in user-triggered-agents.json, then signature if present |
| Logs show challenges, 403 or 429 errors for Google-Agent | Move the allow rule above broad bot and data center blocks, and skip challenges for verified requests |
| IP ranges were pasted in once | Pull the JSON file on a schedule instead |
| The exception only covers page views | Extend it to search, cart, booking and form endpoints |
| You run your own per IP rate limiter | Exempt verified Google-Agent IPs; our [PHP rate limiting](/php-rate-limiting/) guide shows how to key limits by user or API key instead |
| A load balancer or proxy sits in front of the site | Check it forwards the client IP, User-Agent and signature headers |
| Agent visits are mixing with human sessions in reports | Separate them using our guide to [filtering bot traffic in GA4](/how-to-detect-filter-bot-traffic-ga4/) |
