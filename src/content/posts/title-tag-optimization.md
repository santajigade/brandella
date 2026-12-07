---
title: "Title Tag Optimization: 7 Rules, Examples and HTML Code"
slug: "title-tag-optimization"
date: "2026-10-01T04:47:05"
updated: "2026-12-07T08:49:25+05:30"
author: "santajigade"
categories: ["on-page-seo"]
primaryCategory: "on-page-seo"
tags: ["title tags", "on-page SEO", "SERP"]
description: "Title tag optimization guide: the HTML code, the right length in pixels, 7 rules, before and after examples and how to stop Google rewriting your titles."
focusKeyword: "title tag optimization"
takeaways:
  - "Google builds the title link from several sources, including the title element, the main heading, og:title and anchor text, so a clear, matching H1 helps your title survive."
  - "Studies show Google rewrites a large share of titles: Zyppy measured 61.6 percent, Portent 63 percent and a Q1 2025 study 76 percent."
  - "Google truncates by pixel width, so aim for about 50 to 60 characters and check the result in a pixel preview."
  - "Put the main keyword once near the start, keep every title unique, and add the brand at the end only when there is room."
  - "Find pages to fix in Search Console: high impressions with low CTR, or a displayed title that differs from your HTML title."
image: "/wp-content/uploads/2026/10/title-tag-optimization.webp"
imageAlt: "title tag optimization"
words: 3278
views: 21
kind: "guide"
format: "md"
---

Title tag optimization means writing the HTML `<title>` element of each page so it describes the page accurately, puts the main keyword near the start and fits the space Google shows in search results. Done well, it helps Google understand the page and gives searchers a reason to click your result instead of the one above it.

The catch is that Google does not always show the title you wrote, so the rules below focus on titles Google is likely to keep.

## What is a title tag?

A title tag is the `<title>` element inside the `<head>` of an HTML page. It names the document. Browsers show it in the tab, search engines use it as the main source for the clickable headline in results, and screen readers read it to tell users which page they are on.

[MDN's reference for the title element](https://developer.mozilla.org/en-US/docs/HTML/Element/title) says a document can have only one `<title>`, it can contain only text, and both the opening and closing tags are required. Any HTML tags you put inside it are shown as plain text.

### Title tag HTML code example

This is all the code a title tag needs. It goes inside `<head>`, usually near the top:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Title Tag Optimization: 7 Rules, Examples and HTML Code | Brandella Journal</title>
  <meta name="description" content="How to write title tags that Google keeps and people click.">
  <meta property="og:title" content="Title Tag Optimization: 7 Rules and Examples">
</head>
<body>
  <h1>Title Tag Optimization: 7 Rules, Examples and HTML Code</h1>
</body>
</html>
```

Notice three things. The title and the `<h1>` say the same thing. The brand sits at the end after a pipe. And the `og:title` used by social networks is a shorter version of the same idea, not a different topic.

### Is a title tag the same as a meta title?

People often say "meta title" or "SEO title", and most SEO plugins label the field that way. Technically it is not a meta tag. [Semrush's title tag guide](https://www.semrush.com/blog/title-tag/) points out that calling it a meta title is incorrect because the title tag isn't a meta tag. In practice all three names mean the same field.

## Title tag vs H1 vs og:title

These three are easy to mix up because they often contain the same words. Each one has a different job.

| Element | Where it lives | Where people see it | Main job |
|---|---|---|---|
| `<title>` | Inside `<head>` | Browser tab, search result headline, bookmarks | Tell search engines and users what the page is |
| `<h1>` | Inside `<body>` | Top of the page itself | Tell the reader they landed in the right place |
| `og:title` | Meta tag in `<head>` | Link previews on Facebook, LinkedIn and chat apps | Control the shared link headline |
| Site name | `WebSite` structured data on the home page | Next to the favicon in results | Name the whole site, not the page |

[Ahrefs' title tag guide](https://ahrefs.com/blog/title-tag-seo) says the title and H1 can differ for keyword, click through or branding reasons, but they should match in topic and intent. Semrush goes further and recommends keeping them the same or very similar so users are not confused. If you want a deeper look at heading order on the page itself, see our guide to [HTML heading structure best practices](/html-heading-structure-best-practices/).

## How Google builds the title link you see in search

Google calls the blue headline in results the "title link". According to [Google's title link documentation](https://developers.google.com/search/docs/appearance/title-link), it builds that link automatically from several sources:

- the content of the `<title>` element
- the main visual title shown on the page
- heading elements such as `<h1>`
- `og:title` meta tags
- other large and prominent text on the page
- anchor text of links pointing to the page
- `WebSite` structured data

Google said in 2021 that title elements are now used around 87 percent of the time, rather than around 80 percent before, as [Search Engine Roundtable reported](https://www.seroundtable.com/google-titles-percentage-32107.html). Independent studies that count partial changes find much higher rewrite rates, as the table further down shows.

### Why Google rewrites title tags

Google's documentation lists the situations in which it is most likely to replace your title, each with an example.

| Problem | Example from Google | What Google may show instead |
|---|---|---|
| Half empty title | `<title>\| Site Name</title>` | Product Name \| Site Name |
| Obsolete title | "2020 admissions criteria" while the page shows 2021 | 2021 admissions criteria |
| Inaccurate title | "Giant stuffed animals, teddy bears, polar bears" | Stuffed animals |
| Micro boilerplate | Many pages titled "My so-called amazing TV show" | Season 1, Season 2 and so on added |
| No clear main title | Several headings with equal weight | The first heading |
| Language mismatch | Hindi page with an English or transliterated title | Text in the page's main language |
| Repeated site name | Site name already shown in the result | Title without the site name |

The fix for most of these is the same: make the title accurate, unique and consistent with the visible main heading. Changes can take a few days to a few weeks to show, and Google notes you can request a recrawl.

### How often Google changes titles

| Study | Sample | Share of titles changed |
|---|---|---|
| [Zyppy](https://zyppy.com/seo/google-title-rewrites/), early 2022 | 80,959 titles from 2,370 sites | 61.6% |
| [Portent](https://portent.com/blog/seo/how-often-google-rewrites-our-title-tags.htm) | 1,469,373 URLs from 32,000+ keywords | 63% (67% desktop, 59% mobile) |
| [Search Engine Land contributor study](https://searchengineland.com/google-changed-76-of-title-tags-in-q1-2025-heres-what-that-means-454847), Q1 2025 | Top 20 results for a keyword set of about 30,000 | 76% |

The Q1 2025 study found that removing the brand name accounted for 63 percent of the changes, clarity rewrites about 30 percent and length adjustments about 8 percent. So the most common change was simply dropping the brand name.

![Google title rewrite rates from Zyppy, Portent and a Q1 2025 study, plus the 99.9 percent rewrite rate for titles over 70 characters](/images/infographics/ig-title-tag-optimization-1.webp)

## How long should a title tag be?

There is no hard limit on the element itself. Google's documentation says there is no limit on how long a `<title>` element can be, but title links are truncated to fit the device width. Gary Illyes of Google has called title length "an externally made-up metric", as quoted by [Search Engine Land](https://searchengineland.com/title-tag-length-388468).

Truncation is the real limit, and it works by pixel width, not character count. A title full of narrow letters like "i" and "l" fits more characters than one full of "m" and "w". Here is what the main sources recommend:

| Source | Recommended length | Based on |
|---|---|---|
| Google Search Central | No fixed limit | Be descriptive and concise |
| Ahrefs | 50 to 60 characters | About 600 pixels of display width |
| Semrush | 50 to 60 characters | 550 pixels or fewer |
| Zyppy study | 51 to 60 characters | Lowest rewrite rate, 39% to 42% |
| Portent study | 40 to 60 characters | Titles of 40 to 65 characters most often shown as is |
| Backlinko CTR study | 40 to 60 characters | Best organic click through rate |

The extremes are where trouble starts. Zyppy found titles of 1 to 5 characters (like "Home") were rewritten 96.6 percent of the time, and titles over 70 characters 99.9 percent of the time. So the working rule is simple: write a natural title of roughly 50 to 60 characters, then check it in a pixel based SERP preview rather than trusting a counter alone.

If a title runs long, Semrush suggests a few quick trims: capitalise only where needed, drop the brand if it is not essential, use "&" instead of "and", and use a colon or pipe instead of longer separators.

## 7 title tag optimization rules that work in 2026

These rules combine Google's own best practices with what the rewrite studies show. Apply them in order on any page, new or old.

### 1. Start from the search query, not from your headline

Find the phrase people actually type before you write anything. A [keyword research tool](/best-keyword-research-tools-compared/) shows which wording has demand: Ahrefs' example compares "best video doorbell" at 19K monthly searches with "best smart doorbell" at 1.5K. Then look at the top results to see the format searchers expect (a list, a guide, a comparison). Our guide to [search intent](/what-is-search-intent-practical-guide/) explains how to read that.

### 2. Put the main keyword near the start, once

Ahrefs recommends front loading keywords, and Semrush recommends using the primary keyword once. Google warns against keyword stuffing with a clear example: "Foobar, foo bar, foobars, foo bars" doesn't help users and can look spammy.

### 3. Write one unique title for every page

Google's guidance says each page needs distinct title text, and titles that differ by only one detail are weak. Ahrefs says blogs should write a unique title for every post, and Google itself shows how a shared title gets a detail such as "Season 1" added from the page. Large sites can use templates such as "Product Name | Category" or "Service | Location", as long as the variable part is truly specific.

### 4. Match the title to the visible H1

Google uses the main visual title and headings as sources, and it lists "no clear main title" as a rewrite trigger. Zyppy found that when the title and H1 both contained a number, Google kept a number in the title 97.3 percent of the time.

### 5. Brand concisely at the end, only when it fits

Google recommends putting the site name at the start or end of the title, separated by a hyphen, colon or pipe. On inner pages the topic matters more, so the end is usually the better place. Remember the Q1 2025 study: brand removal was the most common rewrite, which means a long brand suffix is often the first thing Google drops.

### 6. Keep it accurate and current

Do not promise what the page does not deliver, and update years and numbers when the page changes. Google's "obsolete title" example shows a 2020 title being replaced by the 2021 wording found on the page. Google also advises against putting fast changing details such as flight prices in titles.

### 7. Make it worth clicking

A title has to win a click against nine other results. [Backlinko's analysis of about 4 million results](https://backlinko.com/google-ctr-stats) found positive titles had a 4.1 percent higher absolute CTR than negative ones, while question titles showed no significant difference (15.5% vs 16.3%). Specific benefits, numbers and the right format usually beat clever wording.

![Seven title tag optimization rules from keyword choice to click appeal](/images/infographics/ig-title-tag-optimization-2.webp)

## Title tag examples: before and after

Here are realistic rewrites that apply the rules above. Lengths are character counts including spaces.

| Page type | Weak title | Better title | Why it is better |
|---|---|---|---|
| Blog guide | Home \| Our Blog | What Is Link Building? A Clear Definition + Examples | Specific, matches a real query, under 60 characters |
| Beginner guide | The Ultimate Complete Guide to Fitness Tips, Workouts, Nutrition and More for Beginners | Fitness Tips for Beginners: Easy Workouts & Nutrition Advice | Shorter, keyword first, uses "&" to save space |
| SaaS page | Solutions That Work for the Modern Business | CRM Software for Small Businesses \| Free Trial Available | Says what the product is and who it is for |
| Email guide | Email, Email Marketing, Email Campaigns, Email Tips | Email Marketing Guide for Beginners (2026 Edition) | No stuffing, clear audience and freshness |
| Product page | [SALE] Shoes \| Shop \| Brand | Men's Trail Running Shoes, Waterproof \| Brand | Removes brackets, names the product clearly |

The first two "better" examples come from Semrush's guide and the SaaS and email pairs from [Search Engine Land's title tag guide](https://searchengineland.com/guide/title-tags). Zyppy's data explains the last row: titles with square brackets were rewritten 77.6 percent of the time, and the bracketed text was removed 32.9 percent of the time.

### Title tag formulas by page type

| Page type | Formula | Example |
|---|---|---|
| How to guide | How to [Task]: [Number] Steps for [Result] | How to Fix Broken Links: 5 Steps for Cleaner SEO |
| Definition | What Is [Term]? [Benefit or Format] | What Is Schema Markup? Guide With JSON-LD Examples |
| List post | [Number] Best [Thing] for [Audience] in [Year] | 9 Best SEO Tools for Small Businesses in 2026 |
| Product | [Product] [Key attribute] \| [Brand] | Men's Trail Running Shoes, Waterproof \| Brand |
| Category | [Category] for [Audience] \| [Brand] | Office Chairs for Back Pain \| Brand |
| Local service | [Service] in [City] \| [Brand] | AC Repair in Pune \| Brand |

Use a formula as a starting point, then check that the final title reads like something a person would say.

## How to change a title tag in WordPress, Shopify and HTML

Where you edit the title depends on your platform. Semrush's guide gives these steps:

- **WordPress:** with a plugin such as Yoast SEO, open the post, type the new title into the "SEO title" field and click Update or Publish.
- **Shopify:** open the page or product, edit the "Page title" field in the "Search engine listing" section and click Save.
- **Static HTML:** replace the text inside `<title>` in the `<head>` section and upload the file.

On custom sites, titles are often built by a template. If you run a PHP site, our guide to [dynamic meta tags in PHP](/dynamic-meta-tags-php/) shows how to generate a unique title for every page from your data instead of hard coding one.

To control the site name Google shows next to your favicon, add `WebSite` structured data to your home page. [Google's site name documentation](https://developers.google.com/search/docs/appearance/site-names?authuser=9) requires `name` and `url`, and accepts an `alternateName`:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Example Company",
  "alternateName": "EC",
  "url": "https://example.com/"
}
</script>
```

Site names work for domains and subdomains, not for subfolders. For more on this kind of markup, read [what schema markup is and how it works](/what-is-schema-markup/).

## How to find pages that need title tag optimization

Do not rewrite every title at once. Start with pages where a better title can change the result.

1. **Open the Search Console Performance report.** [Google's help page](https://support.google.com/webmasters/answer/7576553) defines CTR as the click count divided by the impression count. Switch the table to Pages and sort by impressions.
2. **Pick pages with many impressions and a low CTR.** Search Engine Land recommends exactly this audit. Our [Search Console Performance report guide](/search-console-performance-report/) shows how to filter it.
3. **Prioritise positions 4 to 10.** Ahrefs suggests targeting pages that already rank in this range, because a better title can lift clicks without a big ranking jump.
4. **Search the query yourself.** Compare the displayed title link with your HTML title. If they differ, fix the cause (mismatched H1, brand suffix, brackets, stale year) before you write a new title.
5. **Run a crawler for technical issues.** Site audit tools flag missing, duplicate, too long and multiple titles.
6. **Change one thing and wait.** Note the date, then compare CTR over the next 4 to 8 weeks against the same period before.

Ahrefs' Site Audit data across more than a million sites shows how common the basic problems are:

| Issue | Share of sites affected |
|---|---|
| Page and SERP titles do not match | 68.54% |
| Title too long | 63.19% |
| Title too short | 32.76% |
| Title tag missing or empty | 5.55% |
| Multiple title tags | 3.04% |

## Title tags in 2026: AI headlines and AI search

In March 2026, Google confirmed a small test that replaced some article headlines and website titles in search results, [as 9to5Google reported](https://9to5google.com/2026/03/21/google-search-test-replaces-headlines-and-website-titles-with-ai/). Google said the goal was to "identify content on a page that would be a useful and relevant title to a users' query", and that if it launched something based on the test, "it would not be using a generative model".

Google picks title text from your own page, so a clear title, H1 and prominent text give it better text to choose from. Ahrefs also recommends keeping your brand in titles where it fits, to help brand control in AI search.

AI Overviews raise the stakes for the title too. Search Engine Land cites Pew Research Center data showing users are roughly half as likely to click a traditional result when an AI Overview appears. With fewer clicks available, a title that matches the query exactly matters more.

## Common title tag mistakes

- **Keyword stuffing.** Repeating the same phrase three or four times looks spammy to Google and to readers. Use it once and let the rest of the title add meaning.
- **Burying the keyword.** A long brand name or filler words at the start push the topic out of view.
- **Duplicate titles.** Category, tag and paginated pages with the same title give Google no way to tell them apart.
- **Very short titles.** "Home" or a lone brand name is almost always rewritten.
- **Very long titles.** Over 70 characters, Zyppy saw nearly every title rewritten.
- **Square brackets and clutter.** Bracketed tags like [SALE] are often removed, and Zyppy found pipes were removed or replaced 41 percent of the time.
- **Stale details.** An old year or price in the title gives Google a reason to pull fresher text from the page.
- **A title that disagrees with the H1.** If the two describe different things, Google has to choose, and it may not choose yours.
- **Trusting character count alone.** A 60 character title full of wide letters can still be cut off. Check a pixel preview.

## Title tag optimization checklist

Run through this list before you publish or update a page:

- [ ] The page has exactly one `<title>` element inside `<head>`
- [ ] The main keyword appears once, near the start
- [ ] The title matches the search intent of the top results
- [ ] Length is about 50 to 60 characters and fits a pixel preview
- [ ] The title is unique across the whole site
- [ ] The title and the visible H1 describe the same topic
- [ ] The brand, if used, is short and at the end
- [ ] No square brackets, stuffing or all caps words
- [ ] Years, numbers and prices match the page today
- [ ] The title is written in the page's main language
- [ ] `og:title` tells the same story for social shares
- [ ] You noted the change date to compare CTR in Search Console later

For the rest of the page, pair this checklist with our guide to [writing SEO friendly blog posts](/how-to-write-seo-friendly-blog/).

## FAQ about title tag optimization

### What is title tag optimization in SEO?

It is the work of writing a page's HTML `<title>` element so it accurately describes the content, includes the main keyword near the start, stays unique on the site and fits the width Google shows. The aim is to help search engines understand the page and to win the click.

### What is the ideal title tag length?

Aim for about 50 to 60 characters. Google truncates by pixel width, around 550 to 600 pixels according to Semrush and Ahrefs, so check the result in a pixel preview. Studies show titles over 70 characters are almost always rewritten.

### Why does Google rewrite my title tag?

Google rewrites titles that are half empty, outdated, inaccurate, repeated across pages, in a different language from the page, or competing with several equally prominent headings. Long brand suffixes are also often removed. A title that matches the H1 and the page content is far more likely to be kept.

### Should the title tag and H1 be the same?

They do not have to be identical, but they should describe the same topic and intent. Many sites use the same text for both, which removes a common reason for Google to rewrite the title. You can make the H1 slightly longer or the title slightly more keyword focused.

### Does the title tag still affect rankings?

Yes. Ahrefs notes that Google's John Mueller confirmed in 2021 that title tags are a ranking factor. The title also shapes click through rate, so even when Google rewrites it, a clear title helps Google pick better text from your page.

### What is an example of a good title tag?

"What Is Link Building? A Clear Definition + Examples" is a good title for a definition page: it matches the query, promises a specific format and stays under 60 characters. In HTML it looks like `<title>What Is Link Building? A Clear Definition + Examples</title>`.

### How long does it take for a new title tag to show in Google?

Google says changes to title links can take a few days to a few weeks to appear after it recrawls the page. You can request indexing of the URL in Search Console to speed this up.
