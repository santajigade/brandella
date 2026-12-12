---
title: "Cloudflare Page Insights Sharing Goes On by Default"
slug: "cloudflare-page-insights-sharing"
date: "2026-12-12T07:10:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Cloudflare", "AI crawlers", "crawl budget", "robots.txt", "AI search"]
description: "Cloudflare page insights sharing sends page metadata to AI and search services by default from January 15, 2027. What is shared and how to opt out."
focusKeyword: "cloudflare page insights sharing"
takeaways:
  - "Cloudflare will share page and site metadata with approved search and AI services for every site on every plan, starting January 15, 2027 for existing sites."
  - "Page content and visitor data are not shared. Recipients get things like page addresses, page types, traffic summaries and change fingerprints."
  - "A new Cloudflare-Verifier ignores wildcard robots.txt disallows when sharing is on, so blocking it means naming its user agent or using a WAF rule."
  - "One switch under Agent Readiness, Overview turns sharing off. Turning it off before January 15 means nothing is shared for an existing site."
image: "/images/covers/cloudflare-page-insights-sharing.webp"
imageAlt: "Cloudflare page insights sharing setting for AI and search discovery"
format: "md"
---

Cloudflare page insights sharing is about to switch on for every website on Cloudflare. In a [blog post published on December 8, 2026](https://blog.cloudflare.com/ai-discovery/), Cloudflare said it will share metadata about public pages on its network with search and AI services, so they can find pages they have missed and stop fetching pages that have not changed.

The setting is on unless you turn it off. Cloudflare's announcement says new sites are included from signup starting December 8, and existing sites start sharing on January 15, 2027. If you run SEO or the website for a business behind Cloudflare, you have about a month to decide whether you want this, and to check one detail in your robots.txt that most people will miss.

## What Cloudflare page insights sharing changes, and when

The new switch is called "Share site and page insights" and sits in the dashboard under Agent Readiness, then Overview. Cloudflare's [developer documentation](https://developers.cloudflare.com/agent-readiness/features/page-insights/), last updated December 10, puts it plainly: "Sharing is on for a domain unless you turn it off." The blog post says the change covers every plan, and that a site which turns the setting off before January 15 will have nothing shared.

<figure class="src-visual"><img src="/images/source/src-cloudflare-page-insights-sharing-1.webp" alt="Cloudflare dashboard card for the Share site and page insights setting"><figcaption>The Share site and page insights setting in the Cloudflare dashboard. Image: <a href="https://blog.cloudflare.com/ai-discovery/" rel="nofollow noopener" target="_blank">Cloudflare</a></figcaption></figure>

Cloudflare is selling it on two results from a pilot. The post says the pilot used insights from about 1% of its network and helped discover "hundreds of millions of new pages", with OpenAI named as the service that found and indexed pages it had not seen before. The second point is about waste: Cloudflare says more than 30% of requests from named crawlers in November were redundant, meaning bots kept coming back to pages that had not changed, had moved or were broken.

That second number is the one site owners should care about. If you have dealt with a [crawl spike after moving to a CDN](/moving-to-cdn-googlebot-crawl-spike/), you know how much server time goes on bots refetching the same URLs.

## What do recipients see, and what stays private?

Insights only go to services whose crawlers follow Cloudflare's [responsible AI bot principles](https://blog.cloudflare.com/building-a-better-internet-with-responsible-ai-bot-principles/), a set of five rules it proposed in September 2025: public disclosure, self identification, a declared single purpose, respecting site owners' preferences and acting with good intent. The documentation calls the data "metadata" and adds: "Cloudflare does not publish your page content or share it with recipients." Insights are sent in batches, and each batch summarises 24 hours.

| Shared with recipients | Not shared |
|---|---|
| Page addresses, with query strings removed | Page text, images and files |
| Page type labels and content and security categories | Visitor IP addresses, cookies or account details |
| Traffic and response summaries, request counts by country and status code | Addresses meant for one person, such as unsubscribe or password reset links (filtered on a best effort basis) |
| Share of requests with bot scores from 1 to 29 (likely automated traffic) | Any permission to access your pages |
| Content fingerprints that show whether a page changed, over 1 hour to 30 days | |
| Domain registration date from public records | |

The documentation also lists a count of pages withheld because they fall under CIPA covered categories. In practice, this is closer to a detailed, verified sitemap than to a content feed. It tells a crawler which public URLs exist, which ones get real traffic, and which have changed since the last visit, which is the same problem [IndexNow](/indexnow-explained-can-it-help-google-index-faster/) tries to solve with pings you send yourself.

## Cloudflare-Verifier and your robots.txt

Sharing comes bundled with a new bot. The documentation describes Cloudflare verification as part of the same setting, so you cannot turn one on without the other. Its user agent is Cloudflare-Verifier, and Cloudflare says it "is not a web crawler". According to the blog post, it only visits sites that share insights and fetches pages Cloudflare already knows about, instead of following links, to check that they load and to note changes.

When sharing is on, the verifier ignores wildcard disallow rules in robots.txt. A `User-agent: *` block with `Disallow: /private/` will not stop it. The documentation says a site or page is left out only when the verifier is blocked by a WAF rule or by robots.txt rules that name its user agent explicitly. If your [robots.txt setup](/robots-txt-complete-guide/) relies on a catch all group to keep bots out of staging folders, search results pages or customer areas, that assumption no longer holds for this bot.

Your other settings stay as they are. The documentation says sharing does not change Crawler Hints, IndexNow, Bot Preference Sync, managed robots.txt, your own robots.txt or AI crawler blocking rules, and existing WAF rules, bot management and AI Crawl Control "continue to apply". Turning sharing off also does not block any crawler. As the blog post puts it, crawlers you allow will still visit.

## How to turn it off

### In the dashboard

Log in to Cloudflare, pick the account and domain, go to Agent Readiness, then Overview, and switch off the "Share site and page insights" card. It is a per domain setting, so agencies and teams with many zones need to repeat it for each one.

### With the API or Terraform

The zone setting ID is `site_insights_sharing`, with the values "on" and "off". You can read it with a GET request to `/zones/{zone_id}/settings/site_insights_sharing` and change it with a PATCH request whose body is `{"value": "off"}`. The API token needs Zone Settings Read and Edit permissions. Terraform users can manage it through `cloudflare_zone_setting` with `setting_id` set to `site_insights_sharing`, which is the cleaner route if you manage dozens of domains.

Two limits from the documentation are worth knowing before you decide. Turning sharing off does not recall insights that were already shared, and insights are not a complete list of your pages.

## Should you leave it on?

For most public sites that want to be found in AI answers and search, leaving it on is a reasonable bet. Our view is that it costs you nothing in content, and if services really do stop refetching unchanged pages, your server logs should get quieter. Cloudflare is careful not to promise more: its documentation says "Discovery is not indexing", and that no traffic increase should be assumed. A page still has to be worth citing, which is why [structuring HTML for AI crawlability](/structuring-html-for-ai-crawlability/) matters more than any switch.

There are good reasons to opt out, though. Sites with sensitive URL patterns, membership areas that leak public URLs, or legal teams that want a say on any data sharing should switch it off before January 15 and review it later. Publishers who are negotiating with AI companies over access may also prefer not to hand over traffic data for free.

Whichever way you go, do three things this month. Check every zone you manage, because the default applies per domain. Add an explicit `User-agent: Cloudflare-Verifier` group to robots.txt, or a WAF rule, if there are paths you never want it to fetch. And note January 15 in your crawl monitoring so you can compare bot traffic before and after, alongside the other [Cloudflare tools for AI agents](/cloudflare-search-for-agents/) the company has added this year.
