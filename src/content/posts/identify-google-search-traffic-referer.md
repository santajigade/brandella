---
title: "Identify Google Search Traffic: Google's New Referer Guide"
slug: "identify-google-search-traffic-referer"
date: "2026-11-13T17:45:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Google Search Central", "Referer header", "analytics", "Search Console"]
description: "Google published a guide to identify Google Search traffic with the Referer header. Here are the values, why visits show as direct, and what to check."
focusKeyword: "identify google search traffic"
takeaways:
  - "Google added a Search Central page on November 12, 2026 on how to identify Google Search traffic, and on December 1 added the googsrc=ai-uk parameter."
  - "Google Search uses the origin referrer policy, so the Referer shows only the scheme and host, never the search query."
  - "Referer values include www.google.com, local domains such as google.co.uk, and an android-app value for the Google app on Android."
  - "Private browsing, privacy extensions, ad blockers and consent settings can drop the Referer, making some real Google visits appear as direct."
  - "Analytics and Search Console differ because of privacy settings, redirects, different counting methods and paid traffic included in analytics totals."
image: "/images/covers/identify-google-search-traffic-referer.webp"
imageAlt: "Identify Google Search traffic with the Referer header"
format: "md"
---

If you have ever tried to identify Google Search traffic in a report and found fewer visits than Search Console clicks, or a suspicious pile of "direct", Google now has an official answer. Its Search Central page [Identify traffic from Google Search](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic) was added on November 12, 2026, according to the [documentation updates log](https://developers.google.com/search/updates).

It is a measurement guide, not a ranking change. Read closely, though, it explains a design choice by Google that shapes every SEO report you build, and it gives you an official page to cite when someone asks why two numbers disagree.

![Google Search Referer values for web, Android and iOS, compared](/images/infographics/ig-identify-google-search-traffic-referer-1.webp)

## Why Google sends only its origin

The HTTP `Referer` header tells your server which page sent a visitor. Google says Search uses the `origin` referrer policy, so the header carries only the scheme and host, such as `https://www.google.com/`, and never the path or query string.

The consequence is blunt: you cannot see the search query in the Referer. Google says so directly and points site owners to the [Search Console Performance report](/search-console-performance-report/) for query data. Any tool that claims to pull Google keywords from referrer data deserves a sceptical look.

That splits the work cleanly. Search Console is the record of searches and clicks, and analytics is the record of what visitors did after they arrived. Trying to make either do the other's job is where most reporting confusion starts.

## The values that identify Google Search traffic

Google lists the Referer values by surface:

| Where the visit started | Referer value Google sends |
|---|---|
| Google Search on the web | `https://www.google.com/` or a local domain such as `https://www.google.co.uk/` |
| Google app on Android | `android-app://com.google.android.googlequicksearchbox/https/www.google.com` when the link opens in a browser tab, or `https://www.google.com/` or a local domain |
| Google app on iOS | `https://www.google.com/` or a local domain |
| Discover | The same value as the surface where the user saw it |
| Google Images and other Google services | The same origins, so the same values |

Two of these trip up custom setups. The Android app value starts with `android-app://`, which hand written filters often miss. And local domains such as google.co.in or google.co.uk count too, so a rule that matches only `www.google.com` will undercount.

Google also notes that most analytics tools already classify these visits as organic Google traffic. If yours shows them as referral or direct, the guide suggests checking custom channel rules, referral exclusions and filters. In GA4 that means your channel groups; our guide to [GA4 metrics](/google-analytics-4-metrics-explained-beginners/) shows where they live.

## The December addition for AI features in the UK

The page has already grown. On December 1, 2026, Google added a section on a `googsrc=ai-uk` URL parameter, per the [updates log](https://developers.google.com/search/updates). When users in the UK click an organic link in AI Overviews, AI Mode or Discover AI features, Google adds that parameter, and the guide says it is not added to Google Ads links. You can filter on the `googsrc` key with the value `ai-uk`, as long as your redirects keep it. We covered the rule behind it in our post on [Search Console AI click data](/search-console-ai-click-data/).

## How real Google visits end up as direct

Google explains that browsers and operating systems may drop the header or block `document.referrer` for privacy or security. The cases it names are private browsing, anti fingerprinting features, some new tab behaviour, moving from a native mobile widget into a browser, and privacy extensions or strict settings. JavaScript tracking can also miss visits because of consent management or ad blockers.

So a slice of genuine Google traffic will always look like "direct" or not appear at all. That is normal, not a broken setup.

Your own redirects are the part you control. Client side redirects can replace the Referer with your own URL, redirects that drop the query string lose parameters such as `gclid` and `googsrc`, and a stricter `Referrer-Policy` on a redirect hop can remove the Referer entirely. This is why a jump in "direct" after you [move a site to a CDN](/moving-to-cdn-googlebot-crawl-spike/) or rework redirect rules is often a referrer problem, not a traffic win. Our post on [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/) covers the server side basics.

![Checklist to identify Google Search traffic in analytics and logs](/images/infographics/ig-identify-google-search-traffic-referer-2.webp)

## Four reasons analytics and Search Console disagree

Google lists four:

- **Privacy and client settings.** Extensions, ad blockers and consent choices can block scripts, strip parameters or suppress the Referer.
- **Redirects.** As above, they can swap or remove the Referer and drop parameters.
- **Counting methods.** Search Console counts a click when someone selects a result. Analytics counts a visit only after the page loads and the tracking code runs. Google's [help page on clicks and impressions](https://support.google.com/webmasters/answer/7042828?hl=en-GB) adds that a click is counted when it sends the user to a page outside Google Search, Discover or News.
- **Paid traffic.** Search Console reports only organic clicks, while your analytics totals may include Google Ads, depending on setup.

Put these four in client reports and the expectation of a perfect match goes away. When you compare the two, remove Google Ads traffic first; UTM parameters and auto tagging make that easier.

## FAQ about identifying Google Search traffic

### Can I see the search query in the Referer header?

No. Google Search uses the `origin` referrer policy, so only the scheme and host are sent. Query data comes from the Search Console Performance report.

### How do I count Google visits in server logs?

Match the Referer field against the values in the table above, including local domains and the `android-app://` value. Count only landing page requests, because images, CSS and JavaScript files carry your own page URL as the Referer.

### Should I add Google domains to a referral exclusion list?

Check that none was added by mistake. Google suggests reviewing referral exclusions, custom channel rules and filters when Google visits show up as referral or direct, and an excluded Google domain can push organic visits out of the organic channel.
