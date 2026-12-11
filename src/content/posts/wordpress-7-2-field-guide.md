---
title: "WordPress 7.2 Field Guide: What Site Owners Should Check"
slug: "wordpress-7-2-field-guide"
date: "2026-11-22T07:05:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "php"
tags: ["WordPress 7.2", "WordPress", "random redirect", "Secrets API", "WordPress release"]
description: "WordPress 7.2 shipped December 8, 2026. The field guide lists a new /random/ redirect, database and jQuery changes, and the Secrets API was pulled late."
focusKeyword: "wordpress 7.2"
takeaways:
  - "WordPress 7.2 was released on December 8, 2026, the last major release of the year."
  - "The field guide counts more than 440 Core Trac tickets, 21 new hooks and 2,947 changed files since 7.1.4."
  - "A new /random/ endpoint redirects visitors to a random published post; the wp_enable_random_content_redirect filter turns it off."
  - "The planned Secrets API was removed from 7.2 on November 17, and jQuery 4 is not included."
image: "/images/covers/wordpress-7-2-field-guide.webp"
imageAlt: "WordPress 7.2 field guide and release checklist"
updated: "2026-12-11T12:49:00+05:30"
format: "md"
---

WordPress 7.2, code-named "Vince", was [released on December 8, 2026](https://wordpress.org/news/2026/12/vince/), the date the [WordPress 7.2 release page](https://make.wordpress.org/core/7-2/) had set for what it calls the final major release of 2026. The announcement leads with Ipsum, a minimal new default theme, refreshed admin icons, a random post endpoint and PHP 8.6 support.

For anyone running client sites, the more useful document is the [WordPress 7.2 Field Guide](https://make.wordpress.org/core/2026/11/20/wordpress-7-2-field-guide/), which release coordinator David Baumwald published on November 20, three days after Release Candidate 1. It is the developer summary of what changed, and a few of those changes touch URLs, redirects and database settings, which is where SEO and plugin trouble usually starts.

The release followed the posted schedule: Beta 1 on October 20, Release Candidate 1 on November 17, several more release candidates, then a dry run and 24 hour code freeze on December 7. The release page said enhancement patches would not be committed after the posted dates, so the field guide was close to final when it was published.

The guide counts "more than 440 Core Trac tickets", about 150 of them enhancements and over 260 bug fixes, plus about 700 Gutenberg enhancements and nearly 500 Gutenberg bug fixes. The chart shows the focus areas with the most Core Trac tickets, next to the 40 tickets for the Editor.

<figure class="src-visual"><img src="/images/charts/chart-wordpress-7-2-field-guide-1.webp" alt="Bar chart of WordPress 7.2 Core Trac tickets: accessibility 48, Editor 40, tests 34, performance 26"><figcaption>Chart: Brandella Journal, data from <a href="https://make.wordpress.org/core/2026/11/20/wordpress-7-2-field-guide/" rel="nofollow noopener" target="_blank">Make WordPress Core</a></figcaption></figure>

![WordPress 7.2 by the numbers from the field guide](/images/infographics/ig-wordpress-7-2-field-guide-1.webp)

## The WordPress 7.2 /random/ redirect

This is the change most likely to surprise site owners. The field guide says "WordPress 7.2 introduces a new `/random/` endpoint that redirects visitors to a randomly selected published post." It works across eligible post types, taxonomies and author archives, and the random URL base can be changed in Permalink Settings.

Developers get three controls: a new `randomable` argument in `register_post_type()` to opt a custom post type in or out, a `wp_enable_random_content_redirect` filter to switch the feature off, and a `wp_is_random_content_query()` helper.

[Search Engine Journal](https://www.searchenginejournal.com/wordpress-7-2-seo-ai-changes/597616/), citing the original developer note, reports that the redirect is a 302, is on by default with no dashboard switch, and sends `X-Robots-Tag: noindex, follow` on the redirect response only. It also reports that the random pick does not skip posts an SEO plugin has set to noindex, and that sites behind a page cache or CDN may see a cached 404 at `/random/` until caches are purged. For how temporary redirects are treated, see our explainer on [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/).

## Smaller changes, and what was cut

- Database: `NO_BACKSLASH_ESCAPES` joins the incompatible SQL modes that WordPress disables by default through `wpdb::set_sql_mode()`.
- jQuery: jQuery Migrate moves to 3.6.0. WordPress 7.2 does not include jQuery 4, which is tentatively targeted for 7.3.
- Media: client-side media processing works in Chromium 137 and later, while Firefox and Safari fall back to server-side processing.
- Admin: the admin bar and menu switch from Dashicons glyphs to SVG icons.
- Blocks: a new `textShadow` block support arrives with Light and Strong presets.
- REST API: the comments `status` parameter is now an array, and revision metadata is limited to registered revision meta.
- Sitemaps: Trac [ticket 65593](https://core.trac.wordpress.org/ticket/65593) removes the XSLT stylesheet from core sitemaps, which Chrome 158 had already stopped rendering. Our post on the [Chrome 158 XSLT removal](/chrome-158-xslt-xml-sitemaps/) explains why that is cosmetic.

The [Roadmap to 7.2](https://make.wordpress.org/core/2026/09/18/roadmap-to-7-2/) also lists a suggestion mode for Notes in the editor. Collaborative editing is not part of 7.2, the roadmap says.

The Secrets API, a planned way to store credentials such as API keys, was removed from 7.2 on November 17, according to Search Engine Journal, which reports design questions and a finding that the capability checks were never enforced. Its developer note had been published on November 11, so anyone who built against it during the beta should check their code.

## Should you update now? A decision table

![What to do now before updating to WordPress 7.2](/images/infographics/ig-wordpress-7-2-field-guide-2.webp)

These are our recommendations for agencies and site owners. Whatever your situation, test on a staging copy with your real theme and plugins before production.

| If your site... | Do this |
|---|---|
| Is not yet on 7.1.5 | Move to 7.1.5 first. It fixed a batch of security issues, covered in our [WordPress 7.1.5 security release](/wordpress-7-1-5-security-release/) post |
| Should not have a /random/ URL | Add the `wp_enable_random_content_redirect` filter in a must-use plugin before you update, and check that no existing page uses the slug `random` |
| Has custom post types you want left out | Set the `randomable` argument in `register_post_type()` |
| Sits behind a page cache or CDN | Purge both after updating, then load `/random/` to confirm it behaves as you expect |
| Runs older form, slider or page builder plugins | Ask the vendors about the `NO_BACKSLASH_ESCAPES` change and jQuery Migrate 3.6.0 |
| Has code that used the Secrets API from the betas | Remove that dependency, since the API is not in 7.2 |

After you update, keep auto updates and security monitoring on. Our post on [Gootloader SEO poisoning](/gootloader-seo-poisoning-fbi-wordpress/) shows why unpatched WordPress sites are a target.
