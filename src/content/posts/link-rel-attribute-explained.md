---
title: "Link Rel Attribute: All HTML Values With Examples"
slug: "link-rel-attribute-explained"
date: "2026-08-30T04:32:36"
updated: "2026-12-07T08:45:00+05:30"
author: "santajigade"
categories: ["development", "html"]
primaryCategory: "html"
tags: ["link rel", "HTML head", "resource hints", "canonical", "preload"]
description: "The link rel attribute explained: what rel means, every common value with HTML code (stylesheet, icon, preload, preconnect, canonical, alternate) and mistakes."
focusKeyword: "link rel attribute"
takeaways:
  - "The rel attribute on a link element says how the linked URL relates to the current page, and the value decides what the browser or Google does with it."
  - "Stylesheet, icon and manifest load files the page uses; preload, preconnect, dns-prefetch, modulepreload and prefetch only change when things are fetched."
  - "Canonical and alternate describe other URLs: Google reads canonical as a signal, not an order, and hreflang alternates must link back to each other."
  - "Preload needs a correct as value and crossorigin for fonts, otherwise the file can be fetched twice."
  - "Link rel prerender no longer prerenders anything; use the Speculation Rules API instead."
image: "/wp-content/uploads/2026/08/link-rel-attribute.webp"
imageAlt: "link rel attribute"
words: 2690
views: 55
kind: "guide"
format: "md"
---

The link rel attribute tells the browser what the URL in a `<link>` element is to the current page: a stylesheet to apply, an icon to show, a file to fetch early, or the preferred address of the page itself. Change one word in `rel` and the same `href` does something completely different.

That is why the line in your page head that starts with `<link rel=` matters more than it looks. Get the value wrong and you lose either load speed or search visibility, usually without any error message.

## What does rel mean in HTML?

`rel` is short for relationship. [MDN's rel reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel) defines it as the attribute that "defines the relationship between a linked resource and the current document." It is valid on `<link>`, `<a>`, `<area>` and `<form>`, and the values you can use depend on the element.

A few rules apply to every value:

- The value is a list of keywords separated by spaces, and each keyword should appear only once.
- Values are case insensitive, so `rel="Stylesheet"` works, although lowercase is the norm.
- There is no default. If `rel` is missing or none of its values is supported, the browser treats the link as having no particular relationship.

```html
<link rel="stylesheet" href="/css/main.css">
<link rel="icon" href="/favicon.ico">
<link rel="canonical" href="https://www.example.com/shoes/">
```

The first line applies CSS, the second sets the tab icon, and the third tells search engines which URL is the preferred one.

### Link rel on the link element vs the a tag

This page is about `rel` on the `<link>` element in the page head. The same attribute on an `<a>` tag in the body does different work: values such as `nofollow`, `sponsored`, `ugc`, `noopener` and `noreferrer` describe a clickable link. MDN marks `nofollow`, `noopener` and `noreferrer` as not allowed on `<link>`, and `canonical`, `preload` and `stylesheet` as not allowed on `<a>`.

If you came here for nofollow, sponsored or ugc, read our guide to [dofollow vs nofollow links](/nofollow-vs-dofollow-links/), which covers anchor rel values with HTML code.

## The link element in brief

The `<link>` element is a void element: it has no content and no closing tag. It belongs in the `<head>`. MDN says it can sit in the `<body>` only when its link type is "body ok", such as `stylesheet`, and even then it is not good practice.

Most link tags use only `rel` and `href`, but a handful of other attributes change how the fetch behaves.

| Attribute | What it does | Used with |
|---|---|---|
| `href` | URL of the linked resource | Every link |
| `as` | Type of content being fetched, which sets priority and request headers | Required for `preload`, optional for `modulepreload` |
| `crossorigin` | CORS mode, `anonymous` or `use-credentials` | Fonts, cross origin scripts and styles |
| `media` | Media query; the resource applies only when it matches | `stylesheet` and other link types |
| `sizes` | Icon sizes such as `32x32` or `any` | `icon`, `apple-touch-icon` |
| `hreflang` | Language of the linked page (BCP 47 tag) | `alternate` |
| `type` | MIME type; can be left out for CSS | `stylesheet`, `icon`, `preload` |
| `fetchpriority` | `high`, `low` or `auto` (default) | Any link that fetches a file |
| `integrity` | Subresource Integrity hash | `stylesheet`, `preload`, `modulepreload` |
| `blocking` | `render` blocks rendering until the resource arrives | `stylesheet`, `expect` |

## Link rel attribute values: the full list you will actually meet

MDN lists about 30 rel keywords. A useful way to sort them is by what the browser does with each one. Some load a file the page uses, some only change when things are fetched, and some describe another URL without fetching anything.

| rel value | Group | What it does |
|---|---|---|
| `stylesheet` | Loads a file | Imports a CSS style sheet |
| `icon` | Loads a file | Icon that represents the page (favicon) |
| `manifest` | Loads a file | Web app manifest for installable apps |
| `preload` | Resource hint | Fetches a file the current page needs, early |
| `modulepreload` | Resource hint | Fetches a JavaScript module and its dependencies |
| `preconnect` | Resource hint | Opens a connection to another origin early |
| `dns-prefetch` | Resource hint | Resolves the DNS of another origin early |
| `prefetch` | Resource hint | Fetches something a likely next page will need |
| `canonical` | Relationship | Preferred URL for the current page |
| `alternate` | Relationship | Another version of the page (language, format, feed) |
| `prev` / `next` | Relationship | Previous or next page in a series |
| `author` | Relationship | Author of the document |
| `license` | Relationship | License that covers the main content |
| `search` | Relationship | Search resource, such as an OpenSearch file |
| `privacy-policy` / `terms-of-service` | Relationship | Legal pages for the site |
| `me` | Relationship | The page represents the person who owns the linked profile |
| `pingback` | Loads a file | Address of the pingback server |
| `expect` | Rendering | With `blocking="render"`, holds rendering until key parts are parsed |
| `compression-dictionary` | Loads a file | Dictionary that makes later downloads smaller |

Before writing this guide we checked our own sorting logic against five real cases, `preload`, `canonical`, `stylesheet`, `alternate` and `dns-prefetch`, and all five landed in the expected group. The quick test for any value: does it change what the browser fetches and when, or does it describe how this page relates to another URL? The first is performance. The second is mostly SEO.

## Values that load files: stylesheet, icon and manifest

### rel="stylesheet"

The oldest and most common link rel value. It imports a CSS file.

```html
<link rel="stylesheet" href="/css/main.css">
<link rel="stylesheet" href="/css/print.css" media="print">
<link rel="stylesheet" href="/css/mobile.css" media="screen and (width <= 600px)">
```

MDN notes that `type="text/css"` is not needed because it is the default. A stylesheet whose `media` does not match is not used. If you add a `title`, the sheet becomes a named default, and `rel="alternate stylesheet"` with its own title gives users an alternate style to pick.

Stylesheets in the head block rendering, which is why heavy CSS hurts first paint. Our guide to [render blocking resources](/render-blocking-resources-css-javascript/) explains how CSS and JavaScript hold up the page and what to do about it.

### rel="icon" and apple-touch-icon

`rel="icon"` sets the favicon shown in the browser tab and bookmarks.

```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

When there are several icon links, MDN says the browser picks one using `media`, `type` and `sizes`, and if several fit equally well it uses the last one. iOS ignores `rel="icon"` and uses `apple-touch-icon`, which is non standard but widely used. The old `rel="shortcut icon"` spelling is non conforming, and MDN says authors must not use `shortcut`.

### rel="manifest"

```html
<link rel="manifest" href="/site.webmanifest">
```

This points to a web app manifest, the JSON file that lets a site be installed as an app.

## Resource hints: preload, preconnect, dns-prefetch, modulepreload and prefetch

Resource hints exist purely for speed. They do not change what the page shows, only when the browser starts work. [MDN's speculative loading guide](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Speculative_loading) describes all of them, and browsers may ignore a hint or apply it only partly.

![Table of link rel resource hints: dns-prefetch, preconnect, preload, modulepreload and prefetch, with what the browser does for each](/images/infographics/ig-link-rel-attribute-explained-1.webp)

### rel="preload"

Preload fetches a file the current page needs, before the browser would normally discover it. [web.dev's guide to preloading critical assets](https://web.dev/articles/preload-critical-assets) says the browser caches the file but does not run the script or apply the stylesheet until something on the page references it.

```html
<link rel="preload" href="/fonts/brand.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/img/hero.webp" as="image">
<link rel="preload" href="/js/app.js" as="script">
```

The `as` attribute is required. It lets the browser set the right priority and headers and check the cache. Leave it out or get it wrong and, according to web.dev, the fetch behaves like an XHR request and a script can be downloaded twice. Fonts need `crossorigin` too: "Fonts preloaded without the `crossorigin` attribute will be fetched twice!"

Good candidates are fonts and background images referenced inside CSS, critical CSS and split JavaScript chunks. A preloaded hero image or web font can also help your [Largest Contentful Paint](/what-is-largest-contentful-paint-lcp/) when it is the LCP element.

You can send the same hint as an HTTP header, so the browser does not even need to parse the HTML to find it:

```http
Link: </css/style.css>; rel="preload"; as="style"
```

### rel="preconnect"

Preconnect opens the connection to another origin early: DNS lookup, TCP and TLS. Nothing is downloaded yet, so the first real request skips that setup time.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
```

[web.dev's article on preconnect and dns-prefetch](https://web.dev/articles/preconnect-and-dns-prefetch) says early connections to important third party origins can save 100 to 500 ms. It also warns that the browser closes any connection not used within 10 seconds, and that fonts need `crossorigin`, because without it the browser only does the DNS lookup.

### rel="dns-prefetch"

This does only the DNS step, which web.dev puts at about 20 to 120 ms. Use it for third party origins that matter less, or as a fallback next to preconnect. Write them as two separate tags: web.dev says combining both values in one tag triggers a Safari bug that cancels the preconnect.

```html
<link rel="preconnect" href="https://cdn.example.com">
<link rel="dns-prefetch" href="https://cdn.example.com">
```

### rel="modulepreload"

A preload made for JavaScript modules. MDN says it does not need `as`, and the browser parses and compiles the module into its module map without running it.

```html
<link rel="modulepreload" href="/js/main.mjs">
```

### rel="prefetch"

Prefetch is for the next navigation, not the current page. MDN describes it as a low priority fetch for same site pages or their subresources, stored in the HTTP cache. Requests carry a `Sec-Purpose: prefetch` header, and `no-cache` or `no-store` can block them.

```html
<link rel="prefetch" href="/pricing/">
```

### rel="prerender" is dead: use speculation rules

MDN says `<link rel="prerender">` was only ever available in Chrome, is now deprecated and "no longer performs a prerender as the name suggests." The Speculation Rules API replaces it, with JSON rules inside a `<script type="speculationrules">` tag.

```html
<script type="speculationrules">
{
  "prerender": [{ "source": "list", "urls": ["/next-article/"] }]
}
</script>
```

For a side by side decision guide on the three main hints, see [preload vs prefetch vs preconnect](/preload-vs-prefetch-vs-preconnect-resource-hints/).

## Proof: browser timing with and without rel preload

We built two identical pages on a local HTTP server, one with a preload link in the head and one without. Both ran the same 300 ms of synchronous JavaScript before calling `fetch()` for a `data.json` file, to imitate a page that does real work before it needs the data. The only difference was the preload link.

![Terminal output from a real Chromium test: the data.json request left the browser at 84 ms with link rel preload and at 369 ms without it](/images/infographics/ig-link-rel-attribute-explained-timing.webp)

With preload, the request left the browser at 84 ms. Without it, at 369 ms. The gap comes from the browser's preload scanner finding `<link rel="preload">` while parsing the head and starting the request in parallel, long before the script that needs the data runs. In the same run we read the canonical and alternate links straight out of the live DOM to confirm the markup was what we expected.

Treat this as an illustration, not a promise. Your gain depends on how late the file would otherwise be discovered.

## SEO values: rel canonical, alternate hreflang and prev/next

The second family of values never changes what loads. It tells search engines how this URL relates to others.

### rel="canonical"

A canonical link names the preferred URL when several URLs show the same or nearly the same content, such as tracking parameters, filtered category pages or HTTP and HTTPS versions.

```html
<link rel="canonical" href="https://www.example.com/dresses/green-dress/">
```

[Google's guide to specifying a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) sets out the rules that matter:

- The element is only accepted in the `<head>`. A canonical in the body is ignored.
- Use absolute URLs. Google says relative paths can cause problems over time.
- Redirects are the strongest canonical signal, then `rel="canonical"`, then sitemap inclusion, which is the weakest. A canonical is a signal Google weighs, not an order it must follow.
- Add a self referencing canonical on the preferred page too.
- For PDFs and other non HTML files, send `Link: <URL>; rel="canonical"` as an HTTP header instead. Pick the header or the element, not both.
- Do not use robots.txt, the URL removal tool or `noindex` to choose a canonical, and do not point to a URL fragment.
- If JavaScript touches the page, put the canonical in the HTML source and make sure scripts do not change it.

Our [canonical tag implementation guide](/canonical-tag-implementation-guide/) walks through pagination, parameters and CMS setups with more code.

### rel="alternate" with hreflang

`alternate` points to another version of the same page. Its best known SEO use is language and region versions.

```html
<link rel="alternate" hreflang="en" href="https://www.example.com/en/page/">
<link rel="alternate" hreflang="hi-IN" href="https://www.example.com/hi/page/">
<link rel="alternate" hreflang="x-default" href="https://www.example.com/page/">
```

[Google's guide to localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) says each language version must list itself and every other version, and tags pointing to a page that does not link back may be ignored. URLs must be fully qualified. The language code is ISO 639-1, optionally followed by an ISO 3166-1 Alpha 2 region code, and a country code cannot be used alone. `x-default` is the fallback when no other language or region matches. Link tags, HTTP headers and sitemaps are equivalent ways to send this to Google.

Google's canonical guide adds that the canonical should be in the same language as the page, or the closest substitute. Our [hreflang tags guide](/hreflang-tags-explained/) covers the rules for multi country sites in more depth.

`alternate` has other uses too, for example `rel="alternate stylesheet"` from earlier, or an RSS feed with `type="application/rss+xml"`.

### rel="prev" and rel="next"

These mark a page as part of a series. MDN notes that `next` on a `<link>` can also act as a resource hint because the browser may fetch it next, and that `previous` is an incorrect spelling.

For SEO, Google announced in March 2019 that it does not use rel prev and next for indexing and had not for years, as Yoast reported at the time. Bing said it uses them as hints for discovering pages and understanding site structure. They are a web standard, so keeping them does no harm.

## How to add and check link rel tags: a 6 step audit

![Six steps to audit the link tags in a page head, from listing every rel value to replacing prerender with speculation rules](/images/infographics/ig-link-rel-attribute-explained-2.webp)

1. Open the page source and note each `<link>` in the head with its rel value.
2. Each `preload` needs a correct `as` value, fonts need `crossorigin`, and the file must be used on this page. Chrome logs a console warning about 3 seconds after the load event for a preload that was never used, according to web.dev.
3. Keep preconnect to the few third party origins the page uses straight away.
4. The canonical should be one absolute URL, inside the head, not changed by JavaScript.
5. In hreflang alternates, every version lists itself and all the others, with an `x-default` if you have a fallback page.
6. Replace `rel="prerender"` with speculation rules and drop the `shortcut` keyword.

## Common mistakes with the link rel attribute

Most mistakes come from picking the value that sounds right instead of checking what the browser or Google does with it.

| Mistake | What happens | Fix |
|---|---|---|
| Using preload for a file on the next page | Bandwidth spent on something this page never uses | Use `prefetch` for the next navigation |
| Missing or wrong `as` on preload | Wrong priority, and the file can be fetched twice | Match `as` to the file type |
| Preloading a font without `crossorigin` | The font is downloaded twice | Add `crossorigin` |
| Preloading too much | web.dev: "If too many resources are prioritized, effectively none of them are" | Preload only what the first render needs |
| Preconnecting to many origins | Extra connections compete with important requests | Keep a few critical origins |
| Relative or body placed canonical | Google may ignore or misread it | Absolute URL in the head |
| One way hreflang links | Tags may be ignored | Make every version link back |
| Putting nofollow on a link tag | Not a valid value for `<link>` | Use rel values on `<a>` tags for links |

One more that trips people up: treating canonical as automatic deduplication. It is a hint. If your redirects, sitemap and internal links point somewhere else, Google can pick a different URL.

## FAQ about the link rel attribute

### What is the difference between preload and prefetch?

Preload fetches a file the current page needs, early and at high priority. Prefetch fetches something a likely next page will need, at low priority, and stores it in the HTTP cache for that navigation.

### What does link rel stylesheet mean?

It tells the browser the linked file is a CSS style sheet to apply to the page. The `type="text/css"` attribute is optional because it is the default.

### Is the rel attribute required on a link element?

In practice, yes. Without a supported rel value the browser does not know what the linked URL is for, so the link has no particular relationship to the page.

### Does a canonical link guarantee Google will drop the other URLs?

No. Google treats `rel="canonical"` as a strong signal, not a directive. Redirects are a stronger signal, and Google can still choose another URL if other signals disagree.

### Can a page use multiple rel values or multiple alternate links?

Yes. `rel` takes a space separated list, as in `rel="alternate stylesheet"`. A page can also carry one `alternate` link per language or region version, each with its own `hreflang` code.

### Is rel nofollow used on the link tag?

No. `nofollow`, `sponsored` and `ugc` belong on `<a>` tags. MDN lists `nofollow` as not allowed on `<link>`. See our [dofollow vs nofollow guide](/nofollow-vs-dofollow-links/) for those values.

### Do all browsers support preload and preconnect?

MDN says preconnect is widely supported and that support for preload and modulepreload is widespread in modern browsers. The exact timing still varies, so measure the gain on your own page.
