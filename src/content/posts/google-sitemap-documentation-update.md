---
title: "Google Sitemap Documentation Update Revives 2006 Advice"
slug: "google-sitemap-documentation-update"
date: "2026-12-08T06:40:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["XML sitemaps", "Lastmod", "Robots.txt", "Multilingual SEO", "Google documentation"]
description: "This Google sitemap documentation update moves 2006 advice into the docs: lastmod time zones, curly quotes, blocked redirects and accented words."
focusKeyword: "google sitemap documentation update"
takeaways:
  - "On December 7, 2026 Google moved still-relevant guidance from its 2006 blog posts into the Search Central documentation."
  - "A lastmod value that includes a time must also include a time zone offset, or Google treats the date as invalid."
  - "Google checks robots.txt at every redirect hop, so a redirect to a blocked URL makes the original URL blocked too."
  - "Google Search considers pages with either the accented or unaccented spelling of a word, such as Mexico and México."
image: "/images/covers/google-sitemap-documentation-update.webp"
imageAlt: "Google sitemap documentation update with lastmod and robots.txt rules"
format: "md"
---

The latest Google sitemap documentation update has nothing new in it, and that is the point. On December 7, 2026 the Search Central team "ported still-relevant guidance from our 2006 blog posts to our documentation," according to the [Search Central documentation changelog](https://developers.google.com/search/updates). The reason given is short: "To preserve still-accurate guidance from early Search Central blog posts in our documentation."

Three topics moved: how redirects to robots.txt-blocked URLs get reported, the time zone rule for `<lastmod>` plus a warning about curly quotes in hand-written XML sitemaps, and how Google matches words with and without accents on multilingual sites. None of this describes a change in how Googlebot behaves. These rules were already in force, but until now they mostly lived in blog posts that few people read twenty years later.

## What the Google sitemap documentation update moved

| Topic | Page that changed | The rule as Google now states it |
|---|---|---|
| Redirects to blocked URLs | Troubleshoot crawling errors | Robots.txt is checked at every redirect hop |
| Lastmod format | Build and submit a sitemap | W3C Datetime; a time needs a time zone offset |
| Hand-written sitemaps | Build and submit a sitemap | Avoid word processors that create curly quotes |
| Accented words | Managing multi-regional and multilingual sites | Pages with either spelling are considered |

[Search Engine Roundtable](https://www.seroundtable.com/google-updates-seo-docs-42696.html) also spotted the time zone rule on the large sitemaps page, which covers sitemap index files. The changelog does not list that page, so treat that part as reported rather than confirmed by Google.

## Lastmod with a time needs a time zone

The [build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) page now says the lastmod value "must use W3C Datetime format, as specified by the Sitemaps protocol." You can leave out the time entirely. A value like `2026-02-21` "defaults to midnight UTC."

If you do include a time, Google says "you must also specify a time zone offset," as in `2026-02-21T18:00:15+00:00`, "or the date is treated as invalid." That last clause is the one worth acting on. A sitemap that writes `2026-02-21T18:00:15` with no offset is giving Google a date it will not use, which defeats the purpose of sending lastmod at all.

This trips up custom generators more than plugins. If you built your own, as in our guide to a [PHP sitemap index generator](/php-sitemap-index-generator/), check that the date function outputs the offset. In PHP the `DATE_ATOM` format includes it, while a hand-built `Y-m-d H:i:s` string does not.

The same page adds a small warning for anyone writing a sitemap by hand: "Avoid word processors that can convert straight quotes (`'` or `"`) into curly quotes and cause XML parsing errors." Google suggests checking your word processor's documentation to switch curly quotes off. A plain text editor avoids the problem altogether.

For a wider refresher on what a sitemap still does for you, see [what an XML sitemap is and whether it still matters in AI search](/what-is-xml-sitemap-ai-search-era/).

## Redirects that end at a blocked URL

The [troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#not_crawled_should_be) page now says: "Google's crawlers check `robots.txt` at every redirect hop, so if a destination URL is blocked, the original URL is also considered blocked, and reported as such in Search Console."

In practice, a perfectly crawlable URL can show up as blocked because of where it redirects. A common case is an old product URL redirecting into a filtered or parameter URL that robots.txt disallows. Another is a migration where the new section sits under a path that was blocked during staging and never unblocked.

When Search Console says a URL is blocked by robots.txt and the URL itself looks fine, follow its redirect chain before you edit robots.txt. Fix the redirect target or the disallow rule, whichever was the mistake. Our explainer on [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/) covers how Google treats each hop, and last week's [robots.txt error handling correction](/robots-txt-error-handling-update/) covers what happens when the robots.txt file itself fails to load.

## Accented words in multilingual search

The [multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites#multilingual) page gained a short section titled "Accented characters and searcher language." It says that when a query contains words that can be spelled with or without accents, "for example, Mexico and México," Google Search "considers pages using either form, applying language-specific rules based on the searcher's language settings."

So you do not need duplicate pages or awkward keyword variants to catch both spellings. Write the word the way your audience writes it in that language. Spanish pages can say México and still be considered for "mexico" searches, with Google applying the searcher's language rules. Language targeting is still handled the usual way, which our [hreflang tags guide](/hreflang-tags-explained/) walks through.

## A short check for your own site

These are Brandella recommendations based on the ported guidance, not new Google requirements.

1. Open your sitemap and look at a few lastmod values. If they contain a time, confirm each ends with an offset such as `+00:00` or `+05:30`.
2. If your generator writes times without an offset, either add the offset or drop the time and keep only the date.
3. Validate any hand-edited sitemap in an XML checker, and look for curly quotes in attributes and the XML declaration.
4. In the Search Console Page indexing report, open URLs marked as blocked by robots.txt and test where each one redirects.
5. On multilingual sites, remove pages created only to target the unaccented spelling of a word your audience normally writes with accents.

Most sites will find nothing to fix. The ones that do usually have a custom sitemap script or an old redirect map nobody has looked at since a migration, and both are quick to correct once you know the rule. If you would rather rebuild the script, our [XML sitemap generator in PHP](/build-xml-sitemap-generator-php/) guide has four working versions.
