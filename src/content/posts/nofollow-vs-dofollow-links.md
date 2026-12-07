---
title: "Dofollow External Links vs Nofollow: HTML Code and Examples"
slug: "nofollow-vs-dofollow-links"
date: "2026-10-01T04:49:08"
updated: "2026-12-07T09:00:00+05:30"
author: "santajigade"
categories: ["off-page-seo"]
primaryCategory: "off-page-seo"
tags: ["dofollow links", "nofollow links", "rel attribute", "link building", "outbound link tracking"]
description: "Dofollow external links explained: meaning, HTML code examples, nofollow vs sponsored vs ugc, how to check any link and how to track outbound clicks in GA4."
focusKeyword: "dofollow external links"
takeaways:
  - "A dofollow link is a normal link with no nofollow, sponsored or ugc value. There is no rel=\"dofollow\" attribute in HTML."
  - "Google treats nofollow, sponsored and ugc as hints, and for crawling and indexing nofollow became a hint on 1 March 2020."
  - "Paid and affiliate links must carry rel=\"sponsored\" or rel=\"nofollow\", or they count as link spam under Google's policies."
  - "An Ahrefs study found 10.6% of backlinks to the top 110,000 sites are nofollow, so a natural profile mixes both types."
  - "GA4 tracks outbound link clicks without code: switch on Outbound clicks in enhanced measurement and read the click event."
image: "/wp-content/uploads/2026/10/nofollow-vs-dofollow-links.webp"
imageAlt: "nofollow vs dofollow links"
words: 2879
views: 19
kind: "guide"
format: "md"
---

Dofollow external links are ordinary links from your page to another website that carry no `nofollow`, `sponsored` or `ugc` value in their `rel` attribute. Search engines can follow them and count them as a vote for the page they point to. A nofollow link adds `rel="nofollow"` and tells Google you do not want to vouch for the destination.

That one word in your HTML decides whether a link can pass ranking credit or mostly just sends visitors. Below you'll find the HTML for each link type, when to use nofollow, sponsored and ugc, how to check any link, and how to track outbound link clicks in GA4.

Every rule below comes from Google's own documentation, mainly the page [Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), checked on 7 December 2026.

## What is a dofollow link?

A dofollow link is a regular hyperlink. It has an `href` and anchor text, and nothing that limits how search engines treat it. Every link on the web is dofollow by default until someone adds a qualifying value.

**"Dofollow" is not an HTML attribute.** SEOs invented the word as the opposite of nofollow. Google's documentation simply calls these regular links and says they need no attribute at all. You will also see them called "follow links".

So when people search for a "do follow tag" or `rel="dofollow"`, the honest answer is that the tag does not exist. A link is dofollow because something is missing, not because something was added.

### Dofollow link meaning in simple words

Think of a dofollow link as a recommendation. When you link to a page without any qualifier, you are telling search engines "this source is worth reading". That recommendation is part of how [link equity flows between pages](/link-equity-explained/), which is why site owners care so much about earning these links.

A nofollow link is closer to "I am pointing at this, but I am not recommending it". Visitors can still click it. It just does not carry the same endorsement.

## Dofollow link HTML code examples

Copy any of these into your page and change the URL and anchor text.

```html
<!-- Dofollow external link: a normal link, no rel value needed -->
<a href="https://example.com/guide/">helpful guide</a>

<!-- Dofollow link that opens in a new tab (still dofollow) -->
<a href="https://example.com/guide/" target="_blank" rel="noopener">helpful guide</a>

<!-- Nofollow link -->
<a href="https://example.com/guide/" rel="nofollow">helpful guide</a>

<!-- Paid or affiliate link -->
<a href="https://example.com/product/" rel="sponsored">product</a>

<!-- Link inside a comment or forum post -->
<a href="https://example.com/" rel="ugc">user's site</a>

<!-- Combined values, separated by a space -->
<a href="https://example.com/" rel="ugc nofollow">user's site</a>
```

The second example has a `rel` attribute, yet it is still a dofollow link, because `noopener` only controls browser behaviour. According to MDN's rel reference, `noopener` makes the new tab behave as if `window.opener` were null, and `noreferrer` hides the Referer header and also acts like `noopener`. Neither one tells search engines anything about endorsement.

The same is true for `rel="external"`, which MDN describes as a way to say the linked document is not part of the current site. Only `nofollow`, `sponsored` and `ugc` change how Google treats a link.

## Nofollow vs dofollow links: the key differences

| Question | Dofollow link | Nofollow link |
|---|---|---|
| HTML | `<a href="...">` with no qualifying rel value | `<a href="..." rel="nofollow">` |
| What it says to Google | A normal link you stand behind | "I don't want to imply any type of endorsement" |
| Passes PageRank? | Yes, it can | Google says no |
| Can Google crawl it? | Yes | Generally not followed, but treated as a hint |
| Sends referral traffic? | Yes | Yes, people can still click it |
| Shows in Search Console Links report? | Yes | Yes |
| Typical use | Sources you trust and cite | Untrusted pages, links you don't want to vouch for |

As [Search Engine Land reported](https://searchengineland.com/google-doesnt-pass-pagerank-on-nofollow-links-heres-why-you-still-see-them-in-gsc-320636), Google's John Mueller said nofollow links do not pass PageRank, even though they appear in your Search Console Links report. His reason for showing them anyway: "it's still a link on the web, and users may be using those to reach your website."

## A short history: why nofollow exists

The nofollow value was proposed in early 2005 by Matt Cutts of Google and Jason Shellen of Blogger. Their goal was to stop comment spam, where people dropped links into blog comments only to collect ranking credit.

For years nofollow worked as a strict rule. Some SEOs even used it on their own internal links to push PageRank toward chosen pages, a trick called PageRank sculpting. Mangools notes that this tactic has been ineffective since 2009.

## How Google's 2019 change turned nofollow into a hint

On 10 September 2019 Google published [Evolving "nofollow": new ways to identify the nature of links](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify). It changed three things.

1. **Two new values arrived.** `rel="sponsored"` for links created as part of advertisements or sponsorships, and `rel="ugc"` for links inside user generated content such as comments and forum posts.
2. **All three values became hints.** Google said that sponsored, ugc and nofollow "are treated as hints" about which links to consider or exclude in Search.
3. **Crawling and indexing changed too.** "For crawling and indexing purposes, nofollow will become a hint as of March 1, 2020."

Two days later, Gary Illyes of Google confirmed on Twitter that the page level version works the same way: "Meta robots nofollow is a hint now, like rel-nofollow," as Search Engine Journal reported on 12 September 2019.

In practice, Google's current docs say links with these values "will generally not be followed", but the linked pages may still be found through other means, such as sitemaps. So nofollow is not a reliable way to hide a page. If you want a page out of search results, Google recommends a `noindex` rule instead.

The 2019 post also says you don't need to redo old work: "There's absolutely no need to change any nofollow links that you already have."

## Nofollow vs sponsored vs ugc: when to use each

![Table comparing dofollow, nofollow, sponsored, ugc and combined rel values with HTML code and when to use each](/images/infographics/ig-nofollow-vs-dofollow-links-1.webp)

Google's guidance is to match the value to the reason the link exists.

| rel value | Google's definition | Real examples | Required? |
|---|---|---|---|
| none (dofollow) | A regular link | Citing official docs, original research, a tool you recommend | No attribute needed |
| `sponsored` | Links that are advertisements or paid placements | Paid guest posts, affiliate links, banner ads, advertorials | Yes for paid links: `sponsored` or `nofollow` |
| `ugc` | Links in user generated content | Blog comments, forum replies, user profiles | Recommended |
| `nofollow` | Use when other values don't apply | A page you need to mention but don't trust | Optional |

Google's docs say you may list several values as a space or comma separated list, such as `rel="ugc nofollow"` or `rel="ugc,nofollow"`. Pairing a newer value with nofollow is a common choice for extra safety with search engines that may not read `sponsored` or `ugc` yet.

### What if you pick the wrong value?

Google's 2019 post is clear: "There's no wrong attribute except in the case of sponsored links." Marking a comment link as sponsored instead of ugc has at most a minor effect. The real risk is a paid link with no qualifier at all.

### Paid links and Google's spam policy

Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) define link spam as creating links "primarily for the purpose of manipulating search rankings". The examples include buying or selling links for ranking purposes, excessive link exchanges, and advertorials where payment is received for links that pass ranking credit.

The same page says buying and selling links is a normal part of the web, and "it's not a violation of our policies to have such links as long as they are qualified with a `rel="nofollow"` or `rel="sponsored"` attribute value". This is the rule every guest post and affiliate deal must follow. Our [guest blogging best practices guide](/guest-blogging-for-seo-best-practices/) explains how to handle links in guest posts without breaking it.

## Do dofollow external links still beat nofollow links?

Yes for direct ranking credit, but nofollow links still have value. Mangools lists the main benefits of a nofollow link: brand exposure, referral traffic and a more natural, diverse backlink profile.

Big publishers nofollow a lot of their outbound links. A [2020 Ahrefs study](https://ahrefs.com/blog/nofollow-ugc-sponsored/) of the top 110,000 sites found:

- **10.6%** of all backlinks to those sites were nofollow.
- Only **0.44%** of referring domains used `rel="ugc"` and **0.01%** used `rel="sponsored"`.
- Wikipedia, Forbes, Entrepreneur, CNN and the NFL use mostly nofollow on external links.
- **35.3%** of the sites still used nofollow on some internal links.

A nofollow mention on a site your customers actually read can bring more real visitors than a dofollow link on a page nobody visits. Judge every link opportunity on relevance, audience and traffic first, and the rel value second.

### Should your own external links be dofollow?

For most outbound links, yes. Semrush recommends follow links for high quality external resources, cited research and data, extra information for readers, and your own social profiles. It also warns: "You shouldn't apply the nofollow attribute to all external links pointing from your site."

Use a qualifier only when there is a reason: money changed hands, a user wrote the link, or you cannot vouch for the destination. Mangools adds a blunt rule: never use dofollow links for low quality, irrelevant or spammy pages.

### What about internal links?

Do not nofollow your own internal links. Semrush says plainly that you shouldn't use the nofollow attribute for internal links. Google's docs suggest a robots.txt disallow rule for pages on your own site that you don't want crawled, and `noindex` for pages you want out of search.

## Link level nofollow vs the robots meta tag

There are two ways to apply nofollow. The `rel` attribute affects one link. The robots meta tag applies to every link on the page.

```html
<!-- In the <head>: do not follow any link on this page -->
<meta name="robots" content="nofollow">

<!-- Combined with noindex -->
<meta name="robots" content="noindex, nofollow">
```

Google's robots meta reference describes the `nofollow` rule as "Do not follow the links on this page." You can send the same rule as an HTTP header, for example `X-Robots-Tag: googlebot: nofollow`, which is handy for PDFs and other non HTML files. Our guide to the [meta robots tag](/meta-robots-tags-explained-2/) covers every rule in detail.

Page level nofollow is rarely the right tool for a normal article, because it removes your endorsement from good sources too. Use it on pages such as login screens or thin auto generated pages, and qualify single links everywhere else.

## How to check if a link is dofollow or nofollow

![Six steps to check whether a link is dofollow and track its clicks in GA4 enhanced measurement](/images/infographics/ig-nofollow-vs-dofollow-links-2.webp)

Checking a link means looking for what is missing. If you find no `nofollow`, `sponsored` or `ugc` value, it is a dofollow link.

1. **Inspect the link.** Right click it in Chrome, choose Inspect and read the highlighted `<a>` tag. No qualifying rel value means it is a follow link.
2. **View the page source.** Press Ctrl+U, then Ctrl+F and search for `rel=` to see every link attribute on the page.
3. **Use a browser extension.** HubSpot lists free options such as MozBar and SEOquake, which highlight nofollow links so you can scan a page in seconds.
4. **Crawl the whole site.** An SEO crawler lists every outbound link with its rel value. Mangools points to Screaming Frog SEO Spider, which shows Follow and Rel columns for every link.
5. **Check your backlinks.** Backlink tools let you filter your incoming links by follow and nofollow. Our guide on [how to analyze your backlink profile](/how-to-analyze-your-backlink-profile/) walks through the full export.

Google doesn't notice a new link straight away. HubSpot says dofollow links are generally recognised within two to four days, while Mangools gives a wider range of a few days to a few weeks, depending on how often Google crawls the page.

### How to make a link dofollow or nofollow in WordPress

In the WordPress editor, switch the block to HTML view and add or remove the `rel` value by hand. Mangools also points to SEO plugins such as Yoast SEO, which add nofollow and sponsored options to the link dialog, and the External Links plugin for site wide rules.

To make a link dofollow, remove `nofollow`, `sponsored` and `ugc` from its `rel` attribute. Leave `noopener` or `noreferrer` in place, since they do not affect SEO. If you want a link on someone else's site changed to dofollow, only that site's owner can do it.

## Outbound link tracking: track external link clicks in GA4

GA4 can track outbound links without any code, so you can see which external links readers click and where your content sends traffic.

According to [Google Analytics Help](https://support.google.com/analytics/answer/9216061?hl=en), enhanced measurement logs a `click` event "each time a user clicks a link that leads away from the current domain". Each event carries these parameters:

| Parameter | What it holds |
|---|---|
| `link_url` | The full URL of the clicked link |
| `link_domain` | The destination domain |
| `link_id` | The link's HTML id, if it has one |
| `link_classes` | The link's CSS classes |
| `outbound` | true for outbound clicks |

Set it up in four steps:

1. **Turn it on.** In GA4 go to Admin, then Data collection and modification, then Data streams. Open your web stream and make sure Outbound clicks is on under Enhanced measurement. You need Editor access or higher.
2. **Wait for data.** Standard reports can take up to 24 hours to fill, as Measureschool notes. Then open Reports, Engagement, Events and find the `click` event.
3. **See which links were clicked.** In Explore, build a free form report, filter event name to `click` and add the Link URL dimension with Event count and Total users.
4. **Optional: rename it.** Measureschool shows how to use Admin, Events, Modify event to match `click` where `outbound` is true and save it as `outbound_click`, so it gets its own row in reports.

One catch: links to domains you set up for cross domain measurement do not trigger outbound click events. Our guide to [GA4 enhanced measurement](/ga4-enhanced-measurement-explained/) covers the other automatic events. If you need more control, such as tracking only sponsored links, see [how to track outbound link clicks with GTM](/track-outbound-link-clicks-gtm/).

## Common mistakes with dofollow and nofollow links

- **Adding `rel="dofollow"`.** It does nothing. The value does not exist, so it adds noise to your code without changing anything.
- **Leaving paid links unqualified.** Guest posts you paid for, affiliate links and advertorials need `sponsored` or `nofollow`. Without it they are link spam under Google's policies.
- **Nofollowing every external link.** This stops you endorsing good sources and goes against Semrush's advice. Cite trusted pages with normal links.
- **Nofollowing internal links.** PageRank sculpting stopped working in 2009. Use robots.txt or noindex for pages you want to keep out of crawling or search.
- **Using nofollow to hide a page.** Since March 2020 nofollow is a crawling hint, and Google can still find the page through sitemaps or other links.
- **Thinking `noopener` makes a link nofollow.** It only changes browser behaviour. The link still passes signals.
- **Chasing only dofollow backlinks.** A natural profile mixes both. Judge each opportunity by relevance and real traffic.
- **Never auditing comment sections.** If users can post links, make sure your theme adds `ugc` or `nofollow` automatically.

## Quick checklist for every external link

Run through this list before you publish any article with outbound links.

- [ ] Is the source trustworthy and genuinely useful to readers? If yes, a normal dofollow link is right.
- [ ] Did anyone pay, gift or reward you for the link? Add `rel="sponsored"`.
- [ ] Is it an affiliate link? Add `rel="sponsored"`.
- [ ] Was the link written by a user in a comment or forum? Add `rel="ugc"`, optionally with `nofollow`.
- [ ] Do you need to mention a page you cannot vouch for? Add `rel="nofollow"`.
- [ ] Opening in a new tab? Add `rel="noopener"` for security; it does not change SEO.
- [ ] Is enhanced measurement on in GA4 so you can see which external links get clicked?
- [ ] Have you crawled the site this quarter to catch plugin or theme changes that removed qualifiers?

## FAQ about dofollow and nofollow links

### What is a dofollow link?

A dofollow link is a normal hyperlink with no `nofollow`, `sponsored` or `ugc` value in its `rel` attribute. Search engines can follow it and treat it as an endorsement of the page it points to, so it can pass ranking credit.

### What is the HTML code for a dofollow link?

The HTML is a plain anchor tag: `<a href="https://example.com/">anchor text</a>`. You do not add anything to make a link dofollow, because every link is dofollow by default.

### Is there a rel="dofollow" tag?

No. There is no dofollow attribute in HTML and Google does not use one. Adding `rel="dofollow"` does nothing. To make a link dofollow, remove the `nofollow`, `sponsored` and `ugc` values instead.

### Do nofollow links help SEO?

They do not pass PageRank, according to Google's John Mueller. They can still help indirectly through referral traffic, brand exposure and a natural mix of backlinks, which is why big sites such as Wikipedia and Forbes are still worth a mention.

### Should affiliate links be nofollow or sponsored?

Google prefers `rel="sponsored"` for affiliate and other paid links, though `nofollow` is also acceptable. You can use both together, as in `rel="sponsored nofollow"`. Leaving paid links with no qualifier breaks Google's link spam policy.

### How do I track outbound links in Google Analytics 4?

Turn on Outbound clicks in enhanced measurement under Admin, Data streams. GA4 then logs a `click` event with `link_url`, `link_domain` and `outbound` set to true, which you can break down in a free form exploration.

### What is a good ratio of dofollow to nofollow backlinks?

Google publishes no ideal ratio. As a reference point, Ahrefs found that 10.6% of backlinks to the top 110,000 sites were nofollow. A profile that is close to 100% dofollow or 100% nofollow looks less natural than a mix.
