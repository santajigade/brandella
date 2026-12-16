---
title: "Search Term Matchtype ValueTrack: Separate AI Max Clicks Now"
slug: "search-term-matchtype-valuetrack-ai-max"
date: "2026-11-12T18:05:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "ValueTrack", "AI Max", "tracking templates", "search terms"]
description: "The new search term matchtype ValueTrack parameter in Google Ads flags AI Max broad expansion clicks. What it returns and how to add it to tracking."
focusKeyword: "search term matchtype valuetrack"
takeaways:
  - "Google Ads added the {search_term_matchtype} ValueTrack parameter, returning e, p, b, or a for AI Max broad expansions and keywordless matches."
  - "The older {matchtype} parameter reports the keyword match type, so AI Max broad expansion clicks previously looked like normal keyword traffic."
  - "When {matchtype} is e, p or b and {search_term_matchtype} is a, the click came from an AI Max broad expansion."
  - "Advertisers should add the parameter to tracking templates, capture it in GA4 and their CRM, and compare the three traffic types."
  - "The parameter only labels clicks and does not change matching, billing or Smart Bidding, so the search terms report is still needed."
image: "/images/covers/search-term-matchtype-valuetrack-ai-max.webp"
imageAlt: "Search term matchtype ValueTrack parameter separating AI Max clicks in Google Ads"
format: "md"
---

Google Ads has a new search term matchtype ValueTrack parameter, {search_term_matchtype}, and it fills a real gap. Until now, in a tracking URL, an AI Max broad expansion click looked exactly like a normal keyword click.

Google's help page on [setting up tracking with ValueTrack parameters](https://support.google.com/google-ads/answer/6305348?hl=en) describes it as "the match type of the search term that triggered your ad". It returns "e" for exact, "p" for phrase, "b" for broad, or "a" for AI Max broad expansions and keywordless matches. There is no dated announcement. [Relevant Audience](https://www.relevantaudience.com/google-ads-en/google-ads-search-term-matchtype-valuetrack-ai-max/) spotted the addition on November 12, 2026, and noted that archived copies of the help page from October 28 listed only three parameters in the AI Max section, so it arrived after that date.

If you judge AI Max in GA4, a CRM or a BI tool rather than only inside Google Ads, this gives you a way to measure what AI Max adds on top of your keywords.

![Search term matchtype ValueTrack values by traffic type](/images/infographics/ig-search-term-matchtype-valuetrack-ai-max-1.webp)

## The blind spot in {matchtype}

[AI Max for Search campaigns](https://support.google.com/google-ads/answer/15910366?hl=en) bundles several features: search term matching that goes beyond your keywords, keywordless targeting based on your assets and site, text customization of headlines and descriptions, and final URL expansion.

The older {matchtype} parameter reports the match type of the keyword, not the search. For a broad expansion the keyword is still one of yours, so {matchtype} returns e, p or b, the same as a normal click. Keywordless clicks were never the problem: {matchtype} returns "a" and {targetid} starts with kwl-. Broad expansions carried your keyword ID and keyword text, so they blended into traffic you had chosen yourself.

That left one simple question without an answer outside Google Ads: are the extra queries AI Max finds for my keywords as good as the ones I picked?

## Search term matchtype ValueTrack values for each traffic type

Relevant Audience mapped Google's help content into four traffic types. This is the data you will see in your URLs.

| Traffic type | {matchtype} | {search_term_matchtype} | {targetid} | {keyword} |
| --- | --- | --- | --- | --- |
| Standard keyword match | e, p or b | e, p or b | kwd- plus keyword ID | Matched keyword |
| AI Max broad expansion | e, p or b | a | kwd- plus keyword ID | Matched keyword |
| AI Max keywordless expansion | a | a | kwl-3500001 or kwl- plus URL rule ID | Empty |
| AI Max keywordless URL rule | a | a | kwl- plus URL rule criterion ID | Empty |

Read the table by column. The second row is the one that matters: it is the only row where the two match type parameters disagree. So when {matchtype} is e, p or b and {search_term_matchtype} is "a", the click is an AI Max broad expansion on one of your keywords. When both show e, p or b, it is standard keyword traffic. When {matchtype} itself is "a", it is keywordless traffic, and {targetid} tells you whether it came from the default keywordless setup or a URL rule.

Three parameters together, {matchtype}, {search_term_matchtype} and {targetid}, are enough to sort every click into one of those four rows.

## Getting the data into your reports

![Steps to start tracking AI Max clicks with ValueTrack](/images/infographics/ig-search-term-matchtype-valuetrack-ai-max-2.webp)

This is our recommended setup. Test any tracking template change on one campaign before rolling it out across the account.

Append the parameter at account or campaign level as a custom URL parameter, for example `{lpurl}?utm_source=google&utm_medium=cpc&mt={matchtype}&stmt={search_term_matchtype}&tid={targetid}`, and keep your existing [UTM parameters](/utm-parameters-explained/) intact. Use the Test button in Google Ads to confirm the final URL loads and the parameters appear.

In GA4, register stmt and mt as event scoped custom dimensions so you can report on them. With Google Tag Manager, read them from the page URL with a URL variable; our guide to [GA4 custom event tracking with GTM](/ga4-custom-event-tracking-google-tag-manager/) walks through the setup. Then store the values in hidden form fields so leads carry their match type into your CRM. That is where the real answer on lead quality lives.

With the data flowing, build one three way report: standard keyword, AI Max broad expansion and AI Max keywordless traffic, compared on conversion rate, cost per lead and, where you have it, revenue. A [paid media reporting dashboard](/paid-media-reporting-dashboard/) is a natural home for it.

## What the numbers will not tell you

Google has not said when the parameter started returning values on live clicks, and Relevant Audience notes the same gap. Check a few days of data before you draw conclusions.

The parameter only labels the click. It does not change how AI Max matches queries, how you are billed or how Smart Bidding works. It also depends on your landing pages keeping URL parameters, so redirects that strip them will leave you with blanks.

A match type label is not a search term either. You still need the search terms report in Google Ads to see which actual queries the expansions captured. Inside Google Ads, the [Search insights AI Max breakdown](/search-insights-ai-max-report/) now also splits results by feature.

## Decision table: acting on the three way comparison

Many advertisers held back on AI Max because they could not prove what it adds. Once you have a few weeks of labelled clicks, use the table below to turn the comparison into a decision. These are Brandella recommendations, not Google guidance.

| What your data shows | What to do |
| --- | --- |
| Fewer than a few days of labelled clicks | Wait. Google has not said when values started, so early numbers can mislead |
| stmt or mt arrive empty on landing pages | Check redirects for stripped URL parameters before reading any results |
| Broad expansion (mt e, p or b, stmt a) converts worse than standard keywords | Tighten with [negative keywords](/google-ads-negative-keywords/) and brand controls, then review the search terms report |
| Broad expansion converts as well as or better than standard keywords | Keep AI Max on; you now have your own evidence for it |
| Keywordless traffic (mt a) behaves differently from broad expansion | Split it by {targetid} to separate the default keywordless setup from URL rules |
| You need to know which queries to block or add | Use the search terms report; the parameter labels match type, not the query |
