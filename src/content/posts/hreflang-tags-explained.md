---
title: "Hreflang Tags Explained: Examples, Code and Common Mistakes"
slug: "hreflang-tags-explained"
date: "2026-10-01T04:21:30"
updated: "2026-12-07T08:45:53+05:30"
author: "santajigade"
categories: ["technical-seo"]
primaryCategory: "technical-seo"
description: "Hreflang tags tell Google which language and country version of a page to show. See HTML, sitemap and header examples, x-default and the mistakes to avoid."
focusKeyword: "hreflang tags"
takeaways:
  - "Hreflang tags tell Google which language and region each version of a page serves, so searchers see the right one."
  - "Every version must list itself and all the others, and links must go both ways, or Google ignores the pair."
  - "Codes are an ISO 639-1 language plus an optional ISO 3166-1 region: en-GB works, en-UK and a region alone do not."
  - "HTML head tags, HTTP headers and XML sitemaps are equal to Google, so pick one method and keep it in sync."
  - "Ahrefs found 67% of 374,756 domains using hreflang had at least one issue, so audit after every change."
image: "/wp-content/uploads/2026/10/hreflang-tags.webp"
imageAlt: "hreflang tags"
words: 2785
views: 22
kind: "guide"
format: "md"
---

Hreflang tags are small pieces of markup that tell search engines which language, and optionally which country, each version of a page is written for. When a page exists in English for the UK, English for the US and German, hreflang tags let Google show each searcher the version that fits them.

If you run a site in more than one language, or keep separate pages for different countries, this is the markup that keeps your French page out of Canadian results and your US prices away from UK shoppers. This guide covers what the tags do, the exact code for all three methods, how x-default works, the rules Google enforces and the mistakes that break most setups.

Everything here is checked against Google's own guide, [Tell Google about localized versions of your page](https://developers.google.com/search/docs/specialty/international/localized-versions), last updated in September 2026.

## What are hreflang tags?

Hreflang is an attribute on a link that points to an alternate version of the same page. Each annotation pairs a URL with a language code, such as `en-GB` or `de`. Google might find your language versions without help, but its documentation still recommends that you mark them up explicitly.

You need hreflang when you have the same content in several languages, or the same language written for different regions. The second case is the one teams forget: a US page and a UK page in English look almost identical to a crawler, and without hreflang Google has to guess which one to show in each country.

One thing hreflang does not do is tell Google what language a page is in. Google says it uses the visible content of the page for that, and it does not use the hreflang attribute or the HTML `lang` attribute to detect language. Hreflang only describes how the versions relate to each other and who each one is for.

### Hreflang meaning in one line

`rel="alternate"` says "another version of this page exists", `hreflang` says "this version is for these readers" and `href` says where it lives. Read together, `<link rel="alternate" hreflang="de" href="...">` means "the German version of this page is at this URL".

### Do hreflang tags stop duplicate content problems?

Partly. Google says localized versions of a page are only considered duplicates if the main content stays untranslated. So a properly translated German page is not a duplicate of the English one. Two English pages for the US and the UK, however, can look like duplicates, and hreflang is how you tell Google they serve different audiences. If you are still unsure where hreflang ends and canonical tags begin, our guide on [what a canonical tag is](/what-is-canonical-tag/) explains the canonical side.

## How hreflang tags work: the rules Google applies

Google's documentation sets out a short list of rules. Break one and Google may ignore part or all of the set.

| Rule | What it means in practice |
|---|---|
| Self reference | Each version lists itself as well as every other version |
| Return links | If page A points to page B, page B must point back to page A |
| Same set everywhere | Every version carries the identical set of annotations |
| Fully qualified URLs | Use `https://example.com/foo`, not `//example.com/foo` or `/foo` |
| Valid codes | ISO 639-1 language first, optional ISO 3166-1 Alpha 2 region |
| Fallback | Add `x-default` or a generic language page for everyone else |

The return link rule is the one that trips up experienced teams. Google says that if two pages don't both point to each other, the tags will be ignored. That is deliberate: it stops another site from claiming your pages as its alternates. It also means one forgotten page in a cluster can quietly break the pairs around it.

Alternate pages don't have to sit on the same domain. A set can mix `example.de`, `fr.example.com` and `example.com/es/`, as long as every page in it carries the full set.

You can also leave some languages off some pages. If you add a new variant, Google asks that you link it both ways with your main language version, not only with the other new pages.

## Hreflang code examples: three ways to add the tags

There are three accepted places to declare hreflang. Google says the three methods are equivalent from its perspective, and using all of them at once gives no extra benefit in Search.

![Three ways to add hreflang tags: HTML link tags, HTTP Link headers and XML sitemaps compared](/images/infographics/ig-hreflang-tags-explained-1.webp)

### 1. Hreflang HTML code in the head

This is the most common method. Put a `<link>` element in the `<head>` of every version, one per variant, including the page itself. Here is Google's own example for a page with UK English, US English, generic English and German versions plus a fallback:

```html
<head>
  <title>Widgets, Inc</title>
  <link rel="alternate" hreflang="en-GB" href="https://en-gb.example.com/page.html" />
  <link rel="alternate" hreflang="en-US" href="https://en-us.example.com/page.html" />
  <link rel="alternate" hreflang="en" href="https://en.example.com/page.html" />
  <link rel="alternate" hreflang="de" href="https://de.example.com/page.html" />
  <link rel="alternate" hreflang="x-default" href="https://www.example.com/" />
</head>
```

The exact same block goes on all five pages. Keep the `<head>` well formed, and don't add other attributes such as `media` to the same `<link>` element. If the `rel` values in general are new to you, our guide to the [link rel attribute](/link-rel-attribute-explained/) covers `alternate`, `canonical` and the rest.

### 2. Hreflang in HTTP headers

Files with no HTML head, such as PDFs, can carry hreflang in the HTTP response instead. The server returns a `Link` header with every variant, and each URL sits inside `<` and `>`:

```http
Link: <https://example.com/file.pdf>; rel="alternate"; hreflang="en",
      <https://de-ch.example.com/file.pdf>; rel="alternate"; hreflang="de-CH",
      <https://de.example.com/file.pdf>; rel="alternate"; hreflang="de"
```

As with the HTML method, the same header goes out for every version of the file.

### 3. Hreflang in an XML sitemap

On large sites the sitemap is often easier, because one file can describe every language cluster without adding lines to each page. Declare the `xhtml` namespace, then give each `<url>` a child `<xhtml:link>` for every variant, including itself:

```xml
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://www.example.de/deutsch/page.html</loc>
    <xhtml:link rel="alternate" hreflang="de" href="https://www.example.de/deutsch/page.html"/>
    <xhtml:link rel="alternate" hreflang="de-ch" href="https://www.example.de/schweiz-deutsch/page.html"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://www.example.com/english/page.html"/>
  </url>
  <url>
    <loc>https://www.example.com/english/page.html</loc>
    <xhtml:link rel="alternate" hreflang="de" href="https://www.example.de/deutsch/page.html"/>
    <xhtml:link rel="alternate" hreflang="de-ch" href="https://www.example.de/schweiz-deutsch/page.html"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://www.example.com/english/page.html"/>
  </url>
</urlset>
```

The Swiss German URL needs its own `<url>` block with the same three links. The order of the child elements doesn't matter. Google also notes that a sitemap can only list URLs that are descendants of the directory it is hosted in. For the basics of the file itself, see our explainer on [what an XML sitemap is](/what-is-xml-sitemap-ai-search-era/).

### Which method should you choose?

| Your situation | Sensible choice | Why |
|---|---|---|
| Small or mid sized site, pages built from templates | HTML head | Easy to add in a template, easy to see in the source |
| PDFs or other non HTML files | HTTP header | There is no `<head>` to put tags in |
| Thousands of URLs in many languages | XML sitemap | One file holds every cluster, page source stays light |
| Already using one method | Stay with it | No ranking gain from a second copy, only more to keep in sync |

Pick one method and stick to it. Two copies in different places tend to drift apart over time, and then you are sending Google conflicting signals.

## Hreflang language and region codes

The value of the attribute follows a strict format. Google supports only language codes from ISO 639-1 and region codes from ISO 3166-1 Alpha 2. The language always comes first, and the region is optional.

| Value | Valid? | What it means |
|---|---|---|
| `en` | Yes | English speakers anywhere |
| `en-GB` | Yes | English speakers in the United Kingdom |
| `en-UK` | No | `UK` is a reserved code; use `GB` |
| `de-CH` | Yes | German speakers in Switzerland |
| `be` | Yes, but | This is Belarusian, not Belgium |
| `es-419` | No | Not supported by Google |
| `zh-Hant` | Yes | Chinese in Traditional script (ISO 15924 script code) |
| `zh-Hans-US` | Yes | Simplified Chinese for readers in the US |
| `x-default` | Yes | Fallback when nothing else matches |

A few details from Google's documentation are worth remembering:

- You can't give the country on its own. `hreflang="be"` targets Belarusian speakers, not Belgium.
- Codes are case insensitive, though region codes are usually written in capitals.
- If you use a code reserved for something else, such as `EU`, `UN` or `UK`, Google ignores that part of the annotation.
- `zh-TW` works without a script code, because Google infers the script from the region.

Don't be more specific than you need to be. Yoast's hreflang guide gives the example of using `de` rather than `de-de` when the page serves all German speakers. Region codes only make sense when the content really changes between countries, such as prices, currency, spelling or delivery terms.

## What x-default does (and when to use it)

`x-default` is a reserved value with no language code. Google describes it as the version used when no other language or region matches the user's browser setting. It recommends it for language selector pages and for home pages that redirect visitors automatically.

```html
<link rel="alternate" hreflang="x-default" href="https://www.example.com/" />
```

The fallback should be a page that works for anyone: a global home page, a "choose your country" page or a generic English version. It is not a label for your biggest market. If you have no selector page, Google says a generic language page such as `en` can do the job.

Strictly, x-default is optional. In practice it is the most commonly missing piece. The [Ahrefs hreflang study](https://ahrefs.com/blog/hreflang-study) of 374,756 domains found that 56.3% of sites using hreflang had no x-default at all.

## Hreflang and canonical tags together

Many hreflang setups break here. Every URL in a hreflang set should be the canonical version of that page, and each language version should normally canonicalize to itself.

The conflict is easy to create. If the UK page carries a canonical tag pointing to the US page, you are telling Google two opposite things: hreflang says "this is the UK version", while the canonical says "this page is not the real one, use the US page". Yoast's guide warns that pointing the `en-gb` page's canonical at another URL breaks the implementation.

A clean setup for one cluster looks like this on the UK page:

```html
<link rel="canonical" href="https://www.example.com/en-gb/pricing/" />
<link rel="alternate" hreflang="en-GB" href="https://www.example.com/en-gb/pricing/" />
<link rel="alternate" hreflang="en-US" href="https://www.example.com/en-us/pricing/" />
<link rel="alternate" hreflang="x-default" href="https://www.example.com/pricing/" />
```

The US page carries its own self canonical and the same three hreflang lines. For more worked canonical examples, see our [canonical tag implementation guide](/canonical-tag-implementation-guide/).

## Hreflang, redirects and URL structure

Google's page on [managing multi-regional and multilingual sites](https://developers.google.com/search/docs/advanced/crawling/managing-multi-regional-sites) adds context that affects how hreflang behaves.

First, avoid redirecting people automatically by guessed language or location. Google says "Don't use IP analysis to adapt your content", and calls IP location analysis generally not reliable. Googlebot usually crawls from the USA and doesn't send an `Accept-Language` header, so automatic rerouting can hide your other versions from Google entirely. Let hreflang and a visible language switcher do the work instead.

Second, every hreflang target should return a 200 status. A target that redirects or returns a 404 breaks the pair. Our guides to [HTTP status codes for SEO](/http-status-codes-for-seo-explained/) and [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/) cover how to check them.

Third, your URL structure doesn't set the audience on its own. Google says a subdomain name like `en-gb` does not define who the page is for; hreflang has to state it. Google compares the options this way:

| Structure | Example | Google's notes |
|---|---|---|
| Country domain | `example.de` | Clear geotargeting, but costly and can only target one country |
| Subdomain | `de.example.com` | Easy to set up, but users may not see the targeting from the URL alone |
| Subdirectory | `example.com/de/` | Easy to set up and low maintenance on one host |
| URL parameter | `site.com?loc=de` | Not recommended |

## Common hreflang mistakes

Hreflang errors are common. The Ahrefs study found that 67% of domains using hreflang had at least one issue. A [Semrush study of 20,000 multilingual sites](https://www.semrush.com/blog/the-most-common-hreflang-mistakes-infographic/) found hreflang conflicts in the source code of 58% of them, and among sites with a conflict, 96% involved a missing self referencing tag.

![How often hreflang goes wrong: 67% of sites have an issue, 56.3% miss x-default, 16.9% point to redirected or broken pages, 15.3% miss return tags](/images/infographics/ig-hreflang-tags-explained-2.webp)

These are the mistakes behind those numbers, roughly in the order Ahrefs found them:

1. **No x-default.** Visitors whose language matches nothing in your set get whatever Google picks. Ahrefs counted this on 56.3% of domains.
2. **No self reference.** Each page must list itself in its own set. Ahrefs found 18% missing it. Ahrefs quotes Google's John Mueller calling the self reference optional but good practice, so add it.
3. **Pointing to redirected or broken pages.** 16.9% of domains in the Ahrefs study did this. Check that every target returns 200.
4. **Missing return tags.** 15.3% of domains had one sided links, which Google ignores.
5. **Pointing to non canonical URLs.** 8% of domains, per Ahrefs. The target should be the canonical URL, not a variant with parameters or a page that canonicalizes elsewhere.
6. **Wrong codes.** Ahrefs found incorrect hreflang values on 4.6% of domains. Typical slips: `en-UK` instead of `en-GB`, a country code on its own, or the region before the language. Semrush's study lists underscores and reversed value order among the value errors.
7. **One page for several languages, or several pages for one language.** Each showed up on 2.5% of domains in the Ahrefs study. Every language code should map to exactly one URL in a set.
8. **Relative URLs.** Google's guide asks for fully qualified URLs with the protocol.
9. **Forgetting the rest of the cluster.** Yoast lists not updating the other versions when a page is deleted or redirected. Change one page and you have to update every page that points to it.

## How to check hreflang tags

You can't eyeball every pair across hundreds of pages, so use a tool. The old International Targeting report in Search Console has gone: Google says [the report has been deprecated](https://support.google.com/webmasters/answer/12474899), while Google will continue to support and use hreflang tags on your pages.

Options that work today:

- **Site crawlers.** Semrush Site Audit and Ahrefs Site Audit both run hreflang checks across a whole site, which is the only practical way to confirm every return link.
- **Single page testers.** Google's guide points to two third party tools: Aleyda Solis's hreflang generator and Merkle's hreflang testing tool for live pages. Yoast also mentions a Hreflang Tag Checker extension for Chrome.
- **URL Inspection and DevTools.** Ahrefs suggests Google's URL Inspection tool and Chrome DevTools to see the tags in the rendered `<head>`, which matters when JavaScript adds them.

### Hreflang tags checklist

Run through this list before launch and after every migration, new locale or URL change:

1. List every cluster: one row per page, one column per language or region.
2. Confirm each URL returns 200 and is its own canonical.
3. Check that every page lists itself and every other version.
4. Check that every link has a return link from the other side.
5. Validate each code: ISO 639-1 language first, optional ISO 3166-1 Alpha 2 region, no `UK` or `EU`.
6. Add one `x-default` per cluster that points to a selector or generic page.
7. Use absolute URLs with `https://`.
8. Use one method only (head, header or sitemap).
9. Remove automatic IP or language redirects and offer a visible switcher.
10. Crawl the site with an hreflang checker and fix every one sided pair.
11. Set the HTML `lang` attribute to match the page language.

## Hreflang for Bing and other search engines

Hreflang is mainly a Google signal. Bing treats it as a weak one: Fabrice Canel of Microsoft Bing said in 2020 that [hreflang is a far weaker signal than content-language at Bing](https://www.seroundtable.com/bing-hreflang-weak-signal-30099.html). Ahrefs adds that Yandex uses hreflang, while Baidu doesn't and relies on the content-language attribute.

So if Bing traffic matters to you, also set the page language clearly, for example with the HTML `lang` attribute. Ahrefs notes that Google ignores `lang` but other search engines and browsers use it, so keep it consistent with your hreflang values.

## FAQ about hreflang tags

### What are hreflang tags used for?

They tell search engines which language and region each version of a page is meant for, so Google can show the right version to each searcher. They are needed when you have translated pages or same language pages for different countries.

### Do hreflang tags need to point both ways?

Yes. Google says that if two pages don't both point to each other, the tags will be ignored. Every page in a cluster has to list every other page and itself.

### What is x-default in hreflang?

`x-default` is the fallback version Google uses when no other language or region in your set matches the user's browser setting. It usually points to a language selector or a global home page.

### Is it en-UK or en-GB in hreflang?

Use `en-GB`. `UK` is a reserved code, and Google ignores reserved region codes in hreflang annotations. Region codes must come from ISO 3166-1 Alpha 2.

### Should hreflang go in the sitemap or the HTML head?

Either works, because Google treats the HTML head, HTTP headers and XML sitemaps as equivalent. Small sites usually find head tags easier to manage, while large multilingual sites often prefer the sitemap.

### Are hreflang tags still used by Google?

Yes. When Google retired the International Targeting report in Search Console, it said it will continue to support and use hreflang tags on your pages. Its hreflang documentation was last updated in September 2026.

### Can hreflang point to pages on another domain?

Yes. Google says alternate versions don't need to be on the same domain, so `example.de` and `example.com/en/` can sit in one set, as long as both pages link to each other.
