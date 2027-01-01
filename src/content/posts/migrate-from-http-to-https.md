---
title: "Migrate from HTTP to HTTPS: A Phased Runbook for SEO"
slug: "migrate-from-http-to-https"
date: "2026-03-20T09:37:58"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "seo"
tags: ["301 redirects", "HTTP to HTTPS Migration", "HTTPS Ranking", "HTTPS SEO Guide", "Secure Website", "SEO Migration Guide", "SSL Certificate Setup", "Technical SEO"]
description: "Migrate from HTTP to HTTPS without losing rankings: a phased runbook with redirect and verification tables, from certificate setup to the first year after."
focusKeyword: "Migrate from HTTP to HTTPS"
takeaways:
  - "Google treats a move from HTTP to HTTPS as a site move with URL changes, so every URL has to be recrawled and its signals moved."
  - "Use server side permanent redirects (301 or 308) from each HTTP page to the matching HTTPS page. Google says they do not cause a loss in PageRank."
  - "Verify both the HTTP and HTTPS properties in Search Console. The Change of Address tool does not apply to this move."
  - "A medium sized site can take a few weeks or more to settle. A dip during that time is not a penalty, so do not switch back."
  - "Keep the redirects as long as you can, and generally for at least a year."
image: "/wp-content/uploads/2026/03/Migrate-from-HTTP-to-HTTPS.webp"
imageAlt: "Migrate from HTTP to HTTPS"
words: 2250
views: 486
kind: "guide"
format: "md"
---

To migrate from HTTP to HTTPS without losing rankings, install a TLS certificate, point every HTTP URL at its HTTPS twin with a server side 301 or 308 redirect, update your own links, canonicals and sitemap, and then watch Search Console until Google has recrawled the site. Google's [guide to site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) treats HTTP to HTTPS as exactly that, a site move, so the work is about moving signals cleanly rather than flipping one switch.

This runbook splits the job into four phases: before the switch, switch day, the first 30 days, and the year after. Each phase ends with something you can check, and there is a redirect table and a verification table you can keep open while you work.

## Why migrate from HTTP to HTTPS, and what Google changes

HTTPS is the secure version of HTTP. It encrypts the connection with the SSL or TLS protocols, which gives you three things: encryption, so nobody in the middle can read the data; authentication, because the certificate proves the site is who it says it is; and integrity, so the data cannot be changed in transit. The padlock in the browser means those protections are on.

For search, Google announced [HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal) back in 2014, as a lightweight one. The bigger wins are trust and avoiding the "Not secure" label Chrome shows on HTTP pages, which can put people off filling in a form or paying. If you handle personal data, rules such as GDPR expect appropriate security measures, HIPAA security rules apply to healthcare data, and PCI DSS requires secure transmission of cardholder data, so staying on HTTP carries legal risk too.

What changes for Google is the URL. To Google, `http://example.com/page/` and `https://example.com/page/` are two different addresses. Every old URL has to be crawled again, every redirect followed, and every signal moved to the new address. That is why the move needs a plan.

## Phase 1: before the switch

Most problems on switch day come from skipped preparation. Do these in the week before.

### Pick and get a certificate

The type of certificate sets how much the certificate authority checks about you:

| Certificate type | What it validates | Good fit |
|---|---|---|
| Domain Validated (DV) | Domain ownership only, the quickest option | Blogs, portfolios, small sites |
| Organization Validated (OV) | The domain and the organisation behind it | Business websites |
| Extended Validation (EV) | The highest level of validation | E-commerce, finance, enterprise |
| Wildcard | A domain and all its subdomains on one certificate | Sites with many subdomains |
| Multi-Domain (SAN) | Several different domain names on one certificate | Companies running several domains |

Free certificates cover most sites. [Let's Encrypt](https://letsencrypt.org/) issues free DV certificates, most hosts support it and many renew it automatically. Cloudflare offers free Universal SSL for sites on its network. Paid certificates from providers such as DigiCert, Sectigo (formerly Comodo) and GeoTrust add OV and EV validation, warranty cover and support. Check your hosting plan first: many hosts already bundle Let's Encrypt at no extra cost and offer one click installation.

### Prepare the site

1. Take a full backup of files and databases so you can restore quickly.
2. Update your CMS, plugins and themes. Outdated components can break once HTTPS is on.
3. Audit internal links, images, scripts, stylesheets and media paths. Any hardcoded `http://` address will cause mixed content errors later.
4. List every third party tool on the site (analytics, payment gateway, tracking pixels, CDN) and confirm each one supports HTTPS.
5. Crawl the site and export every HTTP URL. You need this list to build and test redirects.
6. Check server capacity. Google's site move guide warns that the move brings extra crawling, so make sure the server can handle it.

### Set up Search Console

Add and verify both the HTTP and the HTTPS versions of the site in Search Console, as Google's [site move guide](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) asks. Add the HTTPS site to Bing Webmaster Tools as well.

One thing you will not need: the Change of Address tool. Google says it does not apply to HTTP to HTTPS moves.

### Choose a quiet week

Move to HTTPS on its own. If the theme, hosting, URL structure or content change in the same week and rankings drop, you will not know which change caused it. Do HTTPS first, let it settle, then make the next change.

## Phase 2: switch day

Work through these steps in order, on a day when someone can watch the site for a few hours afterwards.

![Infographic listing the switch day steps to migrate from HTTP to HTTPS in order, from installing the certificate to submitting the new sitemap](/images/infographics/ig-migrate-from-http-to-https-1.webp)

### 1. Install the certificate

Install it from your hosting panel (cPanel, Plesk or your host's own dashboard), or generate a free one with Let's Encrypt. Visit the site on `https://` and confirm the padlock shows before you go further.

### 2. Update your own URLs

Change every `http://` reference you control to `https://`:

- CMS settings (site URL and home URL).
- Internal links and navigation menus.
- Images, scripts and stylesheets.
- URLs stored in the database.
- Canonical tags, hreflang tags and structured data that name full URLs.

On WordPress, go to Settings, then General, and change both WordPress Address (URL) and Site Address (URL) from `http://` to `https://`. You may be logged out and asked to log in again over HTTPS. This makes WordPress generate secure URLs across themes, plugins and media. WordPress also keeps its own guide to [HTTPS for WordPress](https://wordpress.org/documentation/article/https-for-wordpress/).

Leftover HTTP resources cause mixed content warnings. A checker such as Why No Padlock, or the console in your browser's developer tools, will show them.

### 3. Add the redirects

Redirect every HTTP URL to the matching HTTPS URL, not to the home page. Google's [redirects documentation](https://developers.google.com/search/docs/crawling-indexing/301-redirects) prefers server side redirects and lists which types it treats as permanent:

| Redirect type | Permanent or temporary for Google | Use it for the HTTPS move? |
|---|---|---|
| 301 Moved Permanently (server side) | Permanent | Yes, the usual choice |
| 308 Permanent Redirect (server side) | Permanent | Yes |
| 302 Found | Temporary | No, the HTTP URL can stay in results |
| 303 See Other | Temporary | No |
| 307 Temporary Redirect | Temporary | No |
| Instant meta refresh or instant HTTP refresh | Permanent | Only if you cannot redirect on the server |
| JavaScript location redirect | Permanent | Only if nothing else is possible |
| Delayed meta refresh | Temporary | No |

A permanent redirect tells Google the target should become the canonical URL; a temporary one keeps the source URL in results. Google's site move guide says "301 and other permanent redirects don't cause a loss in PageRank."

![Infographic comparing permanent and temporary redirect types and how Google treats each during an HTTP to HTTPS migration](/images/infographics/ig-migrate-from-http-to-https-2.webp)

Keep chains short. Google suggests ideally no more than 3 hops and fewer than 5. The cleanest setup is one hop: `http://example.com/page/` straight to `https://example.com/page/`, with no stop at `http://www.` or a trailing slash fix on the way. On Apache, a common way is a rule in `.htaccess`:

```apache
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]
```

Test it on a staging copy first, and merge it with any www or non www rule so a request does not bounce twice. For a deeper look at status codes, see our guide to [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/). If you run many redirects by hand, a [redirect manager in PHP](/redirect-manager-in-php/) keeps them in one place.

### 4. Update the sitemap and robots.txt

Regenerate the XML sitemap with HTTPS URLs only and submit it in Search Console for the HTTPS property. Make sure robots.txt points to the HTTPS sitemap and does not block any HTTPS URL. Our guide to [XML sitemaps](/what-is-xml-sitemap-ai-search-era/) covers what a clean sitemap should contain.

### 5. Consider HSTS

HTTP Strict Transport Security tells browsers to load the site over HTTPS only, which blocks protocol downgrade attacks. It is optional but recommended. Switch it on only once HTTPS works on every subdomain, because browsers will refuse the HTTP version afterwards. [hstspreload.org](https://hstspreload.org/) explains the details.

### 6. Update everything outside the site

Change the URL in Google Analytics settings, your CDN settings, social media bios, email templates, paid ads and marketing automation tools. These all send traffic, and every old link adds a redirect hop.

## Phase 3: the first 30 days

Now you check, fix and wait. Use this table in the first few days and again at the end of the month.

| What to verify | How to check | Passes when |
|---|---|---|
| Certificate | SSL Labs Server Test, then visit in several browsers and devices | No certificate warnings anywhere |
| Redirects | Request a sample of old HTTP URLs with a header checker or crawler | Each returns 301 or 308 straight to the matching HTTPS URL |
| Redirect chains | Crawl the HTTP URL list and follow redirects | One hop, and never more than Google's suggested 3 |
| Mixed content | Browser developer tools console on key templates | No HTTP images, scripts or fonts |
| Canonicals | View source on key pages | Every canonical names the HTTPS URL |
| Internal links | Crawl the HTTPS site | No internal link points to `http://` |
| Sitemap | Sitemaps report in Search Console | HTTPS sitemap read with no errors, HTTP URLs gone from it |
| robots.txt | Fetch `https://yoursite/robots.txt` | HTTPS sitemap listed, no HTTPS pages blocked |
| Indexing | Page indexing report for the HTTPS property | HTTPS pages being indexed, HTTP pages shown as redirects |
| Traffic | Performance report for both properties | Clicks shifting from HTTP to HTTPS |

### Why rankings can dip

Many site owners expect rankings to rise on switch day. Instead traffic sometimes dips for a while, and that is not a penalty. It is Google reprocessing the move. The usual technical causes of a longer or deeper dip are:

- Internal links still pointing to `http://` pages, so Google keeps finding the old versions.
- Canonical tags still naming the HTTP URL. Our [canonical tag implementation guide](/canonical-tag-implementation-guide/) shows the correct markup.
- An XML sitemap that still lists HTTP URLs.
- Redirect chains, such as HTTP to HTTPS to another URL, instead of one direct redirect.
- Mixed content warnings that make pages look broken or insecure.

### How long it takes

Google's site move guide says a medium sized site can take a few weeks or more for new URLs to show in search, and larger sites take longer. Sites that get crawled often tend to settle faster, because each URL has to be recrawled before its signals move.

While you wait, watch the Page indexing and Performance reports for the HTTPS property, and read our guide to the [Search Console Performance report](/search-console-performance-report/) if you need help comparing periods. Fix 404s and redirect errors as soon as they appear. Do not use the URL removal tool on the old HTTP pages: the redirects already tell Google which version to keep.

### Should you switch back to HTTP?

No. Reverting creates a second URL move, can cause redirect loops and usually makes recovery longer. Fix the redirects, canonicals, sitemap and internal links instead, and give Google time to recrawl.

## Phase 4: after a year

Google asks you to keep redirects for as long as possible, and generally for at least one year. Old links, bookmarks and other sites will point to HTTP addresses for years, so the safest plan is to keep the redirect rule in place for good.

Once a year, or after any server or hosting change:

- Re-run the redirect check on a sample of old HTTP URLs. Server migrations and new CDN rules can quietly break a working redirect.
- Confirm the certificate renews automatically and check its expiry date.
- Crawl for new `http://` links in content, templates and emails.
- Check that new subdomains have HTTPS before you add or extend HSTS.
- Keep using HTTPS in ads, social profiles and printed material.

## Common HTTPS migration mistakes

- Using 302 or 307 redirects instead of 301 or 308, so Google keeps the HTTP URLs in results.
- Redirecting every HTTP page to the HTTPS home page instead of the matching page.
- Forgetting to add and verify the HTTPS property in Search Console, or expecting the Change of Address tool to handle it.
- Leaving the HTTP sitemap in place, or never submitting the new one.
- Blocking HTTPS pages in robots.txt by mistake.
- Leaving images, scripts or fonts on `http://`, which causes mixed content warnings.
- Building chains through several hops instead of one direct redirect.
- Not updating links in ads, emails, social profiles and analytics settings.
- Removing the redirects after a few months.

## FAQ about migrating from HTTP to HTTPS

### Does moving to HTTPS hurt SEO permanently?

No. A temporary dip is common while Google recrawls and moves signals to the new URLs. A lasting loss usually means something is wrong with the redirects, canonicals or internal links.

### Is HTTPS a ranking factor?

Yes. Google announced HTTPS as a lightweight ranking signal in 2014. The bigger benefits are user trust and avoiding the "Not secure" warning in browsers.

### Should I use a 301 or a 308 redirect?

Either works. Google treats both as permanent and prefers server side redirects. What matters more is that each HTTP URL goes to its matching HTTPS URL in a single hop.

### How long should I keep the HTTP redirects?

Google says as long as possible, and generally at least one year. Keeping them permanently is the safest choice, because old links keep sending visitors to HTTP addresses.

### Do I need the Change of Address tool?

No. Google says the Change of Address tool does not apply to HTTP to HTTPS moves. Verify both properties in Search Console, redirect, and submit the new sitemap instead.

### Should I change my theme or URLs during the HTTPS move?

It is better not to. Make the HTTPS move on its own so you can spot and fix problems quickly, then make other changes later.
