---
title: "Robots.txt Error Handling: Google Corrects 429 and DNS Rules"
slug: "robots-txt-error-handling-update"
date: "2026-12-04T06:55:00+05:30"
updated: "2026-12-14T12:49:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["robots.txt", "Googlebot", "Crawling", "HTTP status codes", "Google documentation"]
description: "Google corrected its robots.txt error handling docs on December 2, 2026: 429 now sits with 5xx, and DNS or network errors usually stop crawling."
focusKeyword: "robots.txt error handling"
takeaways:
  - "Google updated its robots.txt error handling documentation on December 2, 2026. It says crawler behavior has not changed."
  - "A 429 response for robots.txt is now grouped with 5xx errors, so Google pauses crawling instead of ignoring the file."
  - "DNS and network failures on robots.txt generally stop crawling until fixed, and Google generally does not fall back to a cached copy."
  - "Other 4xx codes still mean no robots.txt, so Google assumes there are no crawl restrictions."
image: "/images/covers/robots-txt-error-handling-update.webp"
imageAlt: "Google robots.txt error handling documentation update"
format: "md"
---

Google has corrected the part of its documentation that explains robots.txt error handling. The [crawling documentation changelog entry dated December 2, 2026](https://developers.google.com/crawling/docs/changelog) says the update "adds 429 alongside 5xx errors, corrects how uncached 5xx errors are handled, removes the note about 503 retry frequency," makes the time a robots.txt can stay unreachable more general, and spells out how DNS and network errors are treated.

Google is careful to say nothing changed on its side: "Google's crawler behavior hasn't changed; we're correcting documentation inaccuracies." The page now matches what Googlebot was already doing and RFC 9309, the robots exclusion standard. So this is a story about old rules that were described wrongly, and about outage plans that may have been built on them.

## Old vs corrected robots.txt error handling

The rules live in the "Handling of errors and HTTP status codes" section of [How Google interprets the robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec). Google does not republish the old wording, so the left column below only states what the changelog says was wrong or missing.

| Topic | Before December 2 | Corrected documentation |
|---|---|---|
| 429 Too Many Requests | Not listed next to server errors | Grouped with 5xx: Google stops crawling and retries |
| 5xx with no cached copy | Described inaccurately, per the changelog | Google stops crawling |
| 503 retries | A note on how often Google retries | Note removed |
| How long robots.txt can stay unreachable | A more specific period | Generalised, with the outcome depending on whether the site is generally available |
| DNS and network errors | Less clearly described | Google "generally stops crawling the site until the issue is resolved" and does not use a cached copy |

![Robots.txt error handling by status code in Google's corrected documentation](/images/infographics/ig-robots-txt-error-handling-update-1.webp)

## 429 moves from "no robots.txt" to "back off"

Read the old way, a 429 looked like any other 4xx code, and a 4xx on robots.txt means Google acts as if there is no file and crawls without restrictions. The page now says Google treats "all 4xx errors, except 429, as if a valid robots.txt file didn't exist," and that apart from 429, 4xx codes "have no effect on crawl rate."

The practical gap is wide. Under the misreading, a rate limiter answering robots.txt with 429 seemed to leave the whole site open. In fact, and now in the documentation, it pauses crawling of the whole site, just as a 500 or 503 would. Google's page on [how HTTP status codes affect its crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) agrees: 429 is "considered a server error," and 5xx and 429 errors make Google's crawlers "temporarily slow down with crawling." Once the server returns 2xx again, Google gradually raises the crawl rate.

The old warning about other codes stands: "Don't use 401 and 403 status codes for limiting the crawl rate." On robots.txt those codes still mean "no robots.txt," so Google crawls without restrictions. Google made the same point in 2023 in [Don't use 403s or 404s for rate limiting](https://developers.google.com/search/blog/2023/02/dont-404-my-yum).

## Uncached 5xx errors and the 30 day mark

For 5xx and 429 errors, Google stops crawling for the first 12 hours and keeps trying to fetch the file. If it still cannot get a fresh copy, it uses the last good cached version for up to 30 days while it keeps retrying. With no cached version, it stops crawling. That last case is the one the changelog says was described wrongly before.

After about 30 days of errors, the outcome depends on the rest of the site. If the site is generally available, Google behaves as if there is no robots.txt and keeps checking. If the site has wider availability problems, Google stops crawling and requests the file from time to time.

## DNS and network failures get no grace period

When robots.txt fails because of DNS problems, timeouts, or reset or interrupted connections, Google "generally stops crawling the site until the issue is resolved." Unlike 5xx and 429, Google's crawlers "generally don't fall back to a cached copy."

Set side by side, a clean 503 during maintenance gets 12 hours of retries and then a cached file, while a DNS outage or a hanging connection gets neither. If you have moved hosts or CDNs recently, our post on [Googlebot crawl spikes after a CDN move](/moving-to-cdn-googlebot-crawl-spike/) is worth a reread.

## What the correction left alone

Several rules on the same page did not move, and they are worth knowing next to the corrected ones:

- A 2xx response means Google processes the file "as provided by the server."
- For 3xx, Google follows at least five redirect hops, then treats the result as a 404. It does not follow logical redirects such as frames, JavaScript or meta refresh.
- Google "generally caches the contents of a robots.txt file for up to 24 hours," may keep it longer during 5xx or 429 errors, and may adjust that based on max-age Cache-Control headers.
- Google enforces a 500 KiB size limit and ignores content after it.

Two days later, on December 4, the same changelog moved Storebot-Google to the special-case crawlers page, noting that it was "mistakenly listed on the common crawlers page." Google says that crawler works under Merchant Center agreements and may ignore robots.txt rules, so shops should not expect robots.txt to control it. Our guide to [robots.txt basics and examples](/robots-txt-complete-guide/) covers how the file itself works, and our post on the [Google sitemap documentation update](/google-sitemap-documentation-update/) explains how robots.txt is checked at every redirect hop.

## Robots.txt error handling checks for your site

These are Brandella's suggestions based on the corrected documentation:

- Request /robots.txt yourself and confirm it returns 200 quickly, from more than one location if you can.
- Make sure your WAF, bot manager and rate limiter never serve verified Googlebot a 429, 401 or 403 on robots.txt. Our guide to [verifying Googlebot properly](/verify-googlebot-reverse-dns-google-cloud/) helps you avoid blocking the real crawler.
- Search server logs for robots.txt requests that got 429, 5xx or timeouts. Our [Python log file analysis guide](/python-log-file-analysis-googlebot-crawl-behavior/) shows one way.
- Monitor DNS and uptime as part of crawling, and plan host or nameserver changes so robots.txt is never unreachable.
- To slow Google down, return 503 or 429 briefly instead of 401 or 403, and fix the cause within hours.
- Check host status for robots.txt fetch problems in the Crawl stats report in Search Console.
