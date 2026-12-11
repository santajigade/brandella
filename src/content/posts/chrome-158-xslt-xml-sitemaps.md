---
title: "Chrome 158 XSLT Removal: Why XML Sitemaps Look Broken"
slug: "chrome-158-xslt-xml-sitemaps"
date: "2026-11-22T07:00:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Chrome 158", "XSLT", "XML sitemaps", "WordPress sitemaps", "Technical SEO"]
description: "Chrome 158 XSLT removal means styled XML sitemaps now show as raw code. Why the file still works for crawlers, which plugins are affected and what to do."
focusKeyword: "chrome 158 xslt"
takeaways:
  - "Chrome 158, released November 17, 2026, stopped running XSLT for most users, so styled XML sitemaps now show raw XML."
  - "Chrome removed XSLT for security reasons; it says only about 0.02% of page loads use it."
  - "The sitemap file itself is unchanged. Crawlers read the XML, not the stylesheet."
  - "WordPress core, Yoast, Rank Math and AIOSEO sitemaps are affected in different ways; check Search Console before changing anything."
image: "/images/covers/chrome-158-xslt-xml-sitemaps.webp"
imageAlt: "Chrome 158 XSLT removal and unstyled XML sitemaps"
updated: "2026-12-11T12:49:00+05:30"
format: "md"
---

The Chrome 158 XSLT removal is why your XML sitemap suddenly looks like a wall of code. Google's Chrome team planned to remove XSLT "from version 158 (November 17, 2026)", according to its developer guide [Removing XSLT for a more secure browser](https://developer.chrome.com/docs/web-platform/deprecating-xslt). From that release, XSLT stops working on Chrome Stable for everyone except sites in an origin trial and companies using an enterprise policy.

Most XML sitemaps made by WordPress and SEO plugins ship with an XSLT stylesheet that turns the XML into a readable table in the browser. Chrome 158 skips that step, so you see raw tags plus a warning, and clients start emailing that the sitemap is broken.

<figure class="src-visual"><img src="/images/source/chrome-158-xslt-xml-sitemaps-1.webp" alt="The message Chrome shows when XSLT is detected on a page"><figcaption>Image: <a href="https://developer.chrome.com/docs/web-platform/deprecating-xslt" rel="nofollow noopener" target="_blank">Google Chrome</a></figcaption></figure>

It isn't broken. The XML is the same file it was before the update; only the browser view changed. That distinction decides both what you tell clients and what, if anything, you fix.

![Chrome 158 XSLT removal: key dates and numbers from Chrome](/images/infographics/ig-chrome-158-xslt-xml-sitemaps-1.webp)

## A security cleanup, not an SEO change

Chrome's guide says keeping XSLT 1.0 in browsers "presents a significant and unnecessary security risk". The feature runs on [libxslt](https://github.com/GNOME/libxslt), which Chrome describes as one of several complex, aging C and C++ codebases prone to memory safety bugs, and the guide cites CVE-2025-7425 and CVE-2022-22834 as examples.

Usage, set against that risk, is tiny. Chrome's [usage data](https://chromestatus.com/metrics/feature/timeline/popularity/79) puts XSLT at about 0.02% of page loads, and pages using the XSLT processing instruction at under 0.001%.

Two things stay. Chrome says "we won't be removing XML from the browser", and CSS stylesheets attached to raw XML with `type="text/css"` keep working. That leaves a route for anyone who wants a styled view without XSLT.

## Why the Chrome 158 XSLT change is permanent

Chrome spread the removal over several releases.

| Chrome version | Date | What happened |
|---|---|---|
| Chrome 143 | December 2, 2025 | Official deprecation, warnings in console and Lighthouse |
| Chrome 146 | March 10, 2026 | Enterprise policy available for testing |
| Chrome 152 | August 25, 2026 | Origin trial opens to keep XSLT past removal |
| Chrome 158 | November 17, 2026 | XSLT stops working on Stable for most users |
| Chrome 176 | August 17, 2027 | Origin trial and enterprise policy end, XSLT off for everyone |

The origin trial and the enterprise policy only buy time until August 2027. Chrome's guide also says the Firefox and WebKit projects have indicated plans to remove XSLT from their engines too, though it gives no dates for them. For most sites, the unstyled view is the new normal.

## What crawlers read, and what they never read

The stylesheet was always a display layer for people. A crawler fetching your sitemap reads the `<loc>` and `<lastmod>` entries in the XML itself. [Search Engine Journal](https://www.searchenginejournal.com/your-wordpress-sitemap-isnt-broken-chrome-158-has-dropped-xslt/597549/), which first looked at the WordPress impact, puts it plainly: "Search engines do not use XSLT." Nothing in Chrome's announcement touches how crawlers fetch sitemaps.

If a client wants proof, the Sitemaps report in Google Search Console is it: the status should still read Success. We cover what sitemaps do for discovery in [what an XML sitemap is in the AI search era](/what-is-xml-sitemap-ai-search-era/).

## How WordPress and the big plugins responded

Search Engine Journal's Dan Taylor checked the main WordPress setups. Two have since shipped fixes.

| Sitemap source | URL | Status |
|---|---|---|
| WordPress core | `/wp-sitemap.xml` | [Trac ticket 65593](https://core.trac.wordpress.org/ticket/65593) removes the XSLT in WordPress 7.2, [released on December 8](https://wordpress.org/news/2026/12/vince/) |
| Yoast SEO | `/sitemap_index.xml` | Version 28.9, released November 18, "Removes the stylesheet from the XML sitemaps as browsers drop XSLT support" ([changelog](https://developer.yoast.com/changelog/yoast-seo/28.9/)) |
| Rank Math | plugin sitemap | Raw XML; users raised it in a [support thread](https://wordpress.org/support/topic/xslt-deprecation-warning-on-rank-math-xml-sitemap-in-google-chrome/) on November 4 |
| All in One SEO | plugin sitemap | Raw XML, no alternative stylesheet announced when Search Engine Journal checked |

Search Engine Journal had reported that the 28.9 release candidate swapped XSLT for pure CSS. The final changelog line only mentions removing the stylesheet, so expect plain XML from Yoast either way. Rank Math users should keep the plugin current for security reasons as well; see our roundup of [Rank Math vulnerabilities in 2026](/rank-math-vulnerabilities-2026/). The rest of the WordPress release is in our [WordPress 7.2 field guide](/wordpress-7-2-field-guide/).

## Where the real work is

For most sites the change costs support time, not rankings. Our view, not an official Google statement: treat it as cosmetic for SEO and spend the time on real sitemap problems, such as missing URLs or wrong `lastmod` dates.

The exception is anyone who built their own styled sitemap or feed. Chrome recommends moving the transform to the server with server-side XSLT that sends HTML, using a JavaScript library such as SaxonJS, or a WASM polyfill. For RSS and Atom feeds, it suggests linking them from your HTML pages with `<link rel="alternate" type="application/rss+xml">`. If you generate sitemaps in code, our [PHP sitemap generator tutorial](/build-xml-sitemap-generator-php/) shows the plain XML you actually need.

WordPress sites still on an older core version have a stopgap. Search Engine Journal suggests a small must-use plugin that returns false for the `wp_sitemaps_stylesheet_url` and `wp_sitemaps_stylesheet_index_url` filters to stop the warnings. It notes WordPress 7.2 deprecates both filters, so remove that file once you update.

## Checklist for your sites

![What to do now about Chrome 158 and XML sitemaps](/images/infographics/ig-chrome-158-xslt-xml-sitemaps-2.webp)

- Leave the sitemap alone if it only looks unstyled. The file crawlers read has not changed.
- In Search Console, open Indexing, then Sitemaps, and confirm each submitted sitemap shows Success and a recent read date.
- Brief clients before they find it themselves: Chrome 158 stopped styling XML in the browser, and search engines never used the styling.
- Update to WordPress 7.2 and Yoast SEO 28.9 or later, and check your SEO plugin's changelog if you use Rank Math or All in One SEO.
- Offer an HTML sitemap if people need a readable page. Our guide to [HTML sitemap vs XML sitemap](/html-sitemap-vs-xml-sitemap-difference/) explains when that helps.
- Move any custom XSLT transform to the server or a JavaScript library before Chrome 176 in August 2027.
