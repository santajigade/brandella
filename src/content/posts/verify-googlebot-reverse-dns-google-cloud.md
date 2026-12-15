---
title: "Verify Googlebot Properly: Google Cloud VMs Can Pass Weak Checks"
slug: "verify-googlebot-reverse-dns-google-cloud"
date: "2026-11-08T17:55:00+05:30"
updated: "2026-12-15T12:47:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Googlebot", "reverse DNS", "bot verification", "log file analysis"]
description: "How to verify Googlebot without being fooled: loose reverse DNS checks let Google Cloud VMs pass as Google's crawler. What changed and how to fix your setup."
focusKeyword: "verify googlebot"
takeaways:
  - "Open source bot verification tools patched a gap where any Google Cloud VM could pass as a verified Googlebot through reverse DNS checks."
  - "The weakness is googleusercontent.com, an accepted Google domain that is also assigned to ordinary Google Cloud machines."
  - "The agentry library fix now accepts only googlebot.com and google.com in the reverse DNS step and covers user triggered fetchers through published IP ranges."
  - "Real Googlebot always resolves to googlebot.com, so site owners should match Googlebot to that domain and always run the forward lookup."
  - "Gary Illyes said anyone can fake a Googlebot user agent in about 30 seconds, making strict verification rules more important."
image: "/images/covers/verify-googlebot-reverse-dns-google-cloud.webp"
imageAlt: "Reverse DNS check to verify Googlebot in server logs"
format: "md"
---

If your server, firewall or log tool tries to verify Googlebot with a reverse DNS lookup, it may be trusting far more machines than Google's crawler. In early November, developers of open source bot verification tools patched a gap where any server rented on Google Cloud could pass as a verified Googlebot.

Nothing changed at Google. The problem is in how the check is written. Google's own [guide to verifying Google crawlers and fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests?hl=en) lists three accepted domains, and one of them, googleusercontent.com, is also used for ordinary Google Cloud machines. If you whitelist Googlebot in a firewall, exclude it from rate limits or analyse crawl behaviour from logs, a loose rule can let scrapers in with a Googlebot badge and quietly pollute your crawl data.

## A Google Cloud VM that passed as Googlebot

On November 6, 2026, the maintainers of the Ruby bot detection library agentry merged [pull request #43](https://github.com/levups/agentry/pull/43), titled "A Google Cloud VM no longer passes as a verified Googlebot." According to the pull request, its reverse DNS check had accepted any hostname under googleusercontent.com, and every Google Cloud VM gets a name in that domain.

So anyone could rent a VM, send a Googlebot user agent and be treated as Google's crawler. The fix accepts only googlebot.com and google.com in the reverse DNS step, and covers Google's user triggered fetchers through the published IP ranges instead.

agentry was not alone. An issue in the spiderhead log tool is titled "[Log bot verification accepts Google Cloud VMs (*.bc.googleusercontent.com) as Googlebot](https://github.com/PavloSEO/spiderhead/issues/1532)." If two separate tools made the same mistake, many custom scripts and server rules probably did too.

## How to verify Googlebot, and where the shortcut breaks

Google's manual method has four steps: run a reverse DNS lookup on the IP, confirm the hostname ends in googlebot.com, google.com or googleusercontent.com, run a forward lookup on that hostname, and confirm it returns the original IP.

The forward lookup stops simple spoofing, because a faker cannot make Google's DNS point to their own IP. It does not help when the IP genuinely belongs to a Google Cloud customer. That machine passes both lookups honestly; it just is not a Google crawler.

The detailed table in Google's guide is more precise than the short rule:

| Crawler type | Reverse DNS pattern Google lists | Follows robots.txt |
|---|---|---|
| Common crawlers, such as Googlebot | crawl-\*\*\*-\*\*\*-\*\*\*-\*\*\*.googlebot.com or geo-crawl-\*\*\*-\*\*\*-\*\*\*-\*\*\*.geo.googlebot.com | Yes, for automatic crawls |
| Special case crawlers, such as AdsBot | rate-limited-proxy-\*\*\*-\*\*\*-\*\*\*-\*\*\*.google.com | May or may not |
| User triggered fetchers | \*\*\*-\*\*\*-\*\*\*-\*\*\*.gae.googleusercontent.com or google-proxy-\*\*\*-\*\*\*-\*\*\*-\*\*\*.google.com | No, a user requested the fetch |

Real Googlebot always resolves to googlebot.com. Google also notes that IPs from its user triggered fetchers list may appear when a site running on Google Cloud fetches content such as RSS feeds because one of its users asked for it. None of that is Googlebot crawling your site for Search.

## Why fake Googlebot traffic is growing

Google's Gary Illyes recently said AI has made bot impersonation worse. As [reported by Relevant Audience](https://www.relevantaudience.com/seo/gary-illyes-ai-scraping-fake-googlebot-verification/), citing his podcast interview, Illyes said anyone can fake a Googlebot user agent in about 30 seconds and that his honeypots logged such requests from IP addresses unrelated to Google.

He also described robots.txt as a suggestion rather than an enforceable rule and pointed to network level tools such as a web application firewall. Your verification rule is often the only thing deciding who gets special treatment, so its quality matters.

We covered the cost side in [AI bot traffic is exploding](/ai-bot-traffic-is-exploding/). A broken Googlebot check makes that worse, because the bots you most want to slow down can claim the one identity you never block.

## What a loose rule did to your crawl data

If your old rule trusted googleusercontent.com, your past crawl reports may include fake visits. Rerun the analysis with a strict check and compare request counts.

Our tutorial on [Python log file analysis for Googlebot crawl behaviour](/python-log-file-analysis-googlebot-crawl-behavior/) shows how to group requests by user agent and status code, and it is easy to add the verification function below to that script. Compare the verified totals with the [Search Console Crawl Stats report](/understanding-crawl-stats-report/), which only counts real Google crawling.

A big gap between "claims to be Googlebot" and "verified Googlebot" shows how much scraper traffic was hiding behind the name. If real crawl volume is lower than you thought, our guide to [crawl budget](/crawl-budget-explained/) explains what to prioritise.

## Tightening your Googlebot check

This setup is Brandella's recommendation based on Google's documentation; adjust it to your stack. A minimal Python version of the strict check looks like this:

```python
import socket

def is_googlebot(ip):
    try:
        host = socket.gethostbyaddr(ip)[0]
        if not host.endswith(".googlebot.com"):
            return False
        return ip in socket.gethostbyname_ex(host)[2]
    except OSError:
        return False
```

Then work through your own setup:

- Search your firewall, CDN rules, server config and log scripts for "googleusercontent". Any rule that trusts the whole domain as Googlebot needs fixing.
- For requests that claim to be Googlebot, require a reverse DNS hostname ending in googlebot.com. Do not accept googleusercontent.com for this check.
- Always run the forward lookup and confirm it returns the same IP. Skipping it lets anyone who controls their own reverse DNS pass.
- Cache the result per IP, since DNS lookups on every hit will slow your server down.
- At scale, match against Google's published JSON IP range files instead, such as [common-crawlers.json](https://developers.google.com/static/crawling/ipranges/common-crawlers.json) for Googlebot, and refresh them on a schedule.
- If you allow user triggered fetchers, match them against their own JSON files and do not give them the same treatment as Googlebot.
