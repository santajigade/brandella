---
title: "AI-Built Sites Fail Core Web Vitals: Only 18.8% Pass"
slug: "ai-built-sites-core-web-vitals"
date: "2026-12-14T17:50:00+05:30"
author: "santajigade"
categories: ["seo", "core-web-vitals"]
primaryCategory: "core-web-vitals"
tags: ["Core Web Vitals", "AI website builders", "Chrome UX Report", "page speed", "LCP"]
description: "Google Chrome data shows only 18.8% of AI-built sites pass Core Web Vitals on Android, against 52.1% of similar sites. Here is why, and what fixes it."
focusKeyword: "ai-built sites"
takeaways:
  - "Only 18.8% of AI-built sites passed all three Core Web Vitals on Android, against 52.1% of popularity matched sites."
  - "Most builder sites render in the browser, while 81.0% of the matched web renders on the server."
  - "Static generation, an eagerly loaded hero image and under 300 KB of JavaScript brought 933 sites ahead of the matched web."
  - "53.7% of the sites were brochures or landing pages, and only 11.5% needed a stateful single page app."
image: "/images/covers/ai-built-sites-core-web-vitals.webp"
imageAlt: "AI-built sites Core Web Vitals pass rate"
format: "md"
---

AI-built sites are much slower than the rest of the web, according to Chrome's own field data. Annie Sullivan, a senior staff software engineer at Google who works on Core Web Vitals, looked at more than 100,000 sites made with AI builders such as Lovable, Base44, Manus, v0, Bolt and Replit. On Android, only 18.8% of them passed all three Core Web Vitals.

She presented the study, titled "Does AI Build Fast Websites?", at the performance.now() conference in Amsterdam on November 19 and 20, 2026. The [recording went up on YouTube](https://www.youtube.com/watch?v=Msc09f87CXI) on December 11, and [PPC Land wrote up the slides](https://ppc.land/fast-to-build-slow-to-load-81-of-ai-built-sites-fail-googles-speed-test/) on December 13. The figures below come from that talk and PPC Land's report.

If a client or your own team has launched a landing page with a prompt and a publish button, this applies to you. Speed affects how people use a page, and Core Web Vitals sit inside Google's page experience signals.

## How slow are AI-built sites?

Sullivan compared three groups: sites hosted on the AI builder platforms, sites built with the same four libraries but hosted elsewhere, and a set of sites matched for popularity. The chart below shows how many in each group were "good" on Largest Contentful Paint (LCP 2.5 seconds or less), Interaction to Next Paint (INP 200 ms or less) and Cumulative Layout Shift (CLS 0.1 or less).

<figure class="src-visual"><img src="/images/charts/chart-ai-built-sites-core-web-vitals-1.webp" alt="Share of AI builder sites, off platform sites and matched web sites passing all Core Web Vitals"><figcaption>Chart: Brandella Journal, data from <a href="https://ppc.land/fast-to-build-slow-to-load-81-of-ai-built-sites-fail-googles-speed-test/" rel="nofollow noopener" target="_blank">Annie Sullivan's performance.now() talk, as reported by PPC Land</a></figcaption></figure>

The biggest gap is in loading. Builder sites averaged an LCP of 3,697 ms, against 2,993 ms for the off platform group and 2,415 ms for the matched web. PPC Land works out that this is 1,282 ms slower than the matched web, and that 81.2% of builder sites fail at least one check.

Responsiveness is weak in both library groups. INP averaged 228 ms for builder sites and off platform sites alike, against 149 ms for the matched web. Layout shift was fine everywhere: 0.060, 0.066 and 0.052. All averages are means of each site's 75th percentile score, which is how Google judges a page. Our guide on [measuring Core Web Vitals with PageSpeed Insights, Lighthouse and CrUX](/how-to-measure-core-web-vitals-tools-guide/) explains where those field numbers come from.

## Where the data comes from

Sullivan started with the October 2026 HTTP Archive crawl and found 7,913 origins on the builders' default subdomains: 6,298 on lovable.app, 937 on base44.app, 323 on manus.space, 185 on v0 Vercel subdomains, 95 on bolt.host and 75 on replit.app. She then followed traces such as folder paths and injected analytics to find the same builders on custom domains. That brought the total to 91,796 origins, 83,883 of them on their own domains.

Speed data came from the Chrome User Experience Report for September 2026, Android only. About 52,000 builder sites had enough traffic to appear there, and the matched baseline had about 50,500. Gemini 3.5 Flash was used to sort sites into types.

Sullivan listed the limits herself. The data covers Android only, it is a single point in time, and it is correlational. She also cannot confirm that every site was written by AI, there is no breakdown by builder, and there is no conversion data. So this does not tell you that Lovable is faster than Bolt, or that slow builder pages lose sales. It tells you how the group behaves in real Chrome sessions.

## App architecture for brochure sites

Part of the gap comes from the stack. Builders default to the stack of a single page app, even when the site is a brochure. React showed up on 93.5% of builder sites against 15.4% of the matched web. Tailwind was on 75.6% against 7.4%, and shadcn/ui on 73.0% against 1.7%.

How those pages render is the bigger difference:

| Rendering | AI builder sites | Same libraries, other hosts | Matched web |
|---|---|---|---|
| Client side rendering | 52.3% | 31.5% | 15.0% |
| Server side rendering | 43.5% | 41.4% | 81.0% |
| Static generation | 4.2% | 27.1% | 3.9% |

Client side rendering makes the browser download and run JavaScript before the main content can paint. That cost is worth paying when visitors move around inside an app without full page loads (soft navigations). Sullivan put the break even at roughly four soft navigations for every full load, or 80% of page views.

Very few builder sites get there. Only 1.9% had 80% or more soft navigations, against 3.7% of off platform sites, and 19.2% had none at all. "Less than 2% of these sites are getting enough soft navigations," she said. We cover how Chrome measures this in [Core Web Vitals for single page applications](/core-web-vitals-for-single-page-applications/).

Gemini's sorting shows why. Brochures and landing pages made up 53.7% of the sites, catalogs and directories 16.1%, content and event sites 14.0%, multi view apps 11.8% and one page tools 4.4%. By her count, 69.5% would suit plain multi page HTML and only 11.5% need a stateful single page app.

## Three changes that closed the gap

Sullivan then filtered builder sites step by step to see which choices separated fast sites from slow ones.

### Static generation

Of 52,172 builder sites, 2,185 used static generation. Their average LCP was about 2,502 ms, roughly 1,195 ms faster than the builder average.

### A hero image that loads straight away

On static sites whose LCP element was an image, a plain hero image without lazy loading cut LCP from 3,085 ms to 2,375 ms. But 74% of static sites had a text LCP element, so across the group this step saved only 33 ms. Our guide to [lazy loading images without hurting LCP](/lazy-loading-images-explained-lcp-seo/) explains why the first image in view should not be lazy loaded.

### Less JavaScript

Sites shipping under 300 KB of JavaScript averaged 2,317 ms, against 2,594 ms above that line. The median builder site ships 447 KB, and only 34% stay under 300 KB.

![Key numbers from Google's study of AI-built sites and Core Web Vitals](/images/infographics/ig-ai-built-sites-core-web-vitals-1.webp)

The 933 sites that did all three averaged 2,317 ms, faster than the matched web's 2,415 ms. That is only 1.8% of builder sites on Android, so the builders can produce fast pages, but their defaults usually do not.

## What to do if an AI builder made your site

Start with field data rather than a lab score. Put the live URL into PageSpeed Insights and look at the mobile Core Web Vitals assessment. If the origin has no CrUX data yet, Lighthouse will still show which element is the LCP and how much JavaScript loads before it.

If the page is a brochure, a landing page or a catalog, ask the builder, in plain words, for a static or server rendered multi page site rather than a client rendered app. Sullivan suggested that AI coding tools could infer the site type from the prompt and "decide when to use a multi-page architecture", but you do not need to wait for that. This is our advice rather than hers: tell the tool what the page is for and what it does not need, such as client side routing.

Next, look at the hero. If the LCP element is an image, make sure it is not lazy loaded and is not waiting on a script. Then check the JavaScript bundle against the 300 KB line from the study, and remove unused components and libraries. Our [mobile page speed guide](/how-to-improve-mobile-page-speed/) covers the usual fixes.

Teams that build with coding agents can also point them at Google's [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance), which Sullivan mentioned as the place for industry work on better defaults. We covered its first release in [Google Modern Web Guidance 1.0 for AI coding agents](/modern-web-guidance-ai-coding-agents/). Her closing slide said: "Today's defaults aren't inevitable." Until the defaults change, ask the builder for a fast page and check what it gives you.
