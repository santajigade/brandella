---
title: "301 vs 302 Redirects: Which One Passes Ranking Signals"
slug: "301-vs-302-redirects-google-ranking-signals"
date: "2026-11-09T08:40:00+05:30"
updated: "2026-12-15T12:48:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["redirects", "canonicalization", "technical SEO"]
description: "301 vs 302 redirects: Google's Gary Illyes says only a 301 passes ranking signals to the new URL. What that means and how to audit your redirects today."
focusKeyword: "301 vs 302 redirects"
takeaways:
  - "Google's Gary Illyes explained that a 301 redirect passes ranking signals to the new URL, while a 302 keeps the old URL in results."
  - "Google indexes a page whichever redirect type is used, but only a permanent redirect signals that the target should be canonical."
  - "Google treats 301 and 308 as permanent and 302, 303 and 307 as temporary, with 307 and 308 keeping POST data intact."
  - "Google prefers server side redirects and calls JavaScript redirects a last resort because they may never be seen if rendering fails."
  - "A 302 still suits genuinely temporary moves, but many platforms default to 302, so permanent moves often end up temporary by accident."
image: "/images/covers/301-vs-302-redirects-google-ranking-signals.webp"
imageAlt: "301 vs 302 redirects and Google ranking signals"
format: "md"
---

The 301 vs 302 redirects question comes up in almost every site migration, and Google has answered it again. In a discussion between Google's Gary Illyes and Cherry Prommawin, reported by [Search Engine Journal](https://www.searchenginejournal.com/google-explains-how-redirects-affect-ranking-signals/595967/) on November 5, 2026, Illyes explained that a 301 passes ranking signals from the old URL to the new one, while a 302 does not.

That matches Google's [redirects and Google Search documentation](https://developers.google.com/search/docs/crawling-indexing/301-redirects): a permanent redirect is a signal that the target should be canonical, and a temporary redirect is not.

Anyone who changes URLs runs into this: site migrations, HTTPS moves, slug changes, merged articles and retired product pages. The wrong redirect type will not stop a page from being indexed, but it can decide which URL Google shows and where the signals end up. This guide covers what Google said, how to audit your own redirects, and which type to pick for each situation.

## What Illyes said about 301 vs 302 redirects

According to Search Engine Journal's report, Google will index a page whichever redirect type you use. The choice mainly affects which URL appears in results.

The reason is clustering. Google groups similar pages into clusters and picks one canonical URL for each. Both 301 and 302 redirects help with that clustering, but only the 301 has a canonicalization effect. A 301 passes ranking signals to the new URL. With a 302, Illyes said, Google keeps the old URL in results and largely ignores the new one.

He also covered the newer codes. 307 and 308 are the modern equivalents of 302 and 301, and the key difference is that they keep submitted POST data, such as form data, intact during the redirect. Google prefers server side redirects over JavaScript or meta refresh redirects, which are slower and need the browser to do more work.

## How Google sorts permanent and temporary redirects

Google's documentation puts every redirect method into one of two groups.

- **Permanent, usually showing the new URL:** HTTP 301 and 308, a meta refresh or HTTP refresh with a 0 second delay, and a JavaScript location redirect if Google renders it.
- **Temporary, usually showing the old URL:** HTTP 302, 303 and 307, and a meta refresh or HTTP refresh with a delay.

Server side redirects are the most reliably understood. Google calls JavaScript redirects a last resort, because it may never see them if rendering fails, and its advice is to use a permanent server side redirect, 301 or 308, whenever a URL change is lasting.

Redirects also carry more weight than other canonical hints. Google's guide to [consolidating duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) ranks redirects as the strongest canonical signal, ahead of rel canonical, with sitemap inclusion as a weak signal. That is why a redirect is the right tool for retiring a duplicate page. Our [canonical tag explainer](/what-is-canonical-tag/) covers when a canonical tag is the better choice.

## Auditing your redirects step by step

These steps are Brandella's recommendations based on the guidance above.

1. Crawl your site with an SEO crawler and export every 3xx response, or pull the list from your server config or redirect plugin.
2. For each redirect, ask one question: will this old URL ever come back? If not, it should be a 301 or 308.
3. Fix permanent moves sent as 302 or 307 at the server level. These are the ones most likely to leave the old URL in results and stop signals from moving. If you manage redirects in code, our [redirect manager in PHP](/redirect-manager-in-php/) guide shows one way to do it.
4. Remove chains by pointing each old URL straight to its final destination. Fewer hops also help crawling, as covered in [crawl budget explained](/crawl-budget-explained/).
5. Replace JavaScript and delayed meta refresh redirects with server side redirects where you can.
6. Link to the final URL internally and list only final URLs in your sitemap, so every signal points the same way.
7. Run URL Inspection in Search Console on a few old and new URLs to see which one Google picked as canonical.

Step 3 deserves the most attention: many platforms and plugins default to 302, so permanent moves often end up temporary by accident.

## Old URLs that linger after a correct 301

Even with a correct 301, Google's documentation says it may sometimes still show the old URL as an alternate name for the canonical URL. It calls this normal after a domain move and says it typically fades over time.

So if an old URL appears for a while after a move, do not panic and switch redirect types.

## Which redirect to use: a decision table

None of this makes 302 a bad redirect. Google's documentation says temporary redirects suit short term situations, such as a service being briefly unavailable, because the original URL keeps its place in results. The mistake is using one for a move you never plan to undo. Match the redirect to the situation, and keep your [canonical tags](/canonical-tag-implementation-guide/) pointing at the same final URLs.

| Situation | Use | Why |
|---|---|---|
| Slug change or merged article that will not come back | 301 | Passes signals and makes the new URL canonical |
| Site migration or HTTPS move | 301 or 308 | Google's advice for any lasting URL change |
| Permanent move where POST data, such as a form, must survive | 308 | Permanent, and keeps POST data intact |
| Retired duplicate page | 301 | Redirects are the strongest canonical signal |
| Temporary sale page or page under maintenance | 302 | The original URL keeps its place in results |
| Temporary move where POST data must survive | 307 | Temporary, and keeps POST data intact |
| Location or language redirect that should not replace the main URL | 302 | Keeps the main URL in results |
| Server side redirect not possible | Meta refresh with 0 second delay, or JavaScript as a last resort | Treated as permanent, but JavaScript can be missed if rendering fails |
