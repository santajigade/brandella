---
title: "Mobile SEO Checklist 2026: 9 Steps, Tools and Pass Marks"
slug: "mobile-seo-checklist-for-faster-rankings-2026"
date: "2026-08-07T14:31:14"
updated: "2026-12-15T12:00:00+05:30"
author: "santajigade"
categories: ["mobile-seo", "seo"]
primaryCategory: "mobile-seo"
tags: ["mobile SEO", "mobile-first indexing", "Core Web Vitals", "technical SEO"]
description: "Mobile SEO checklist for 2026 in 9 steps: viewport, crawl access, content parity, Core Web Vitals on mobile, tap targets, pop-ups and free tools to test."
focusKeyword: "Mobile SEO Checklist"
takeaways:
  - "Google now crawls and indexes sites with Googlebot Smartphone only, so the mobile version of each page is the one that ranks."
  - "Mobile pages need the same content, headings, structured data, titles and image alt text as desktop, and Google must be able to crawl their CSS, JavaScript and images."
  - "Aim for LCP within 2.5 seconds, INP under 200 milliseconds and CLS under 0.1, measured at the 75th percentile of real visits."
  - "Google retired the Mobile-Friendly Test and Mobile Usability report in December 2023; test with Lighthouse, PageSpeed Insights and URL Inspection instead."
  - "Swap full page pop-ups for small banners, and keep tap targets at 48 by 48 pixels so buttons and links are easy to hit."
image: "/wp-content/uploads/2026/08/Mobile-SEO-Checklist.webp"
imageAlt: "Mobile SEO Checklist"
words: 3000
views: 87
kind: "guide"
format: "md"
---

A mobile SEO checklist makes sure Google can crawl, read and rank the version of your site that people see on a phone. In 2026 that is the version that counts: Google completed mobile-first indexing in October 2023, and since July 2024 it crawls sites with Googlebot Smartphone only.

This guide covers the nine checks that matter, in the order we would fix them. Each one comes with what to look for, the tool to use and the pass mark, and most rules link to Google's own documentation so you can check them yourself.

## What changed in mobile SEO by 2026

Mobile SEO used to mean having a separate "mobile friendly" layout. Today Google treats your mobile page as the main page. Its [mobile-first indexing best practices](https://developers.google.com/search/mobile-sites/faq) say Google uses the mobile version of a site, crawled with the smartphone agent, for indexing and ranking.

The last step came in a June 2024 post by John Mueller. Google wrote that [after July 5, 2024 it would crawl and index the remaining sites with only Googlebot Smartphone](https://developers.google.com/search/blog/2024/06/mobile-indexing-vlast-final-final.doc), and that "if your site's content is not accessible at all with a mobile device, it will no longer be indexable."

| Date | What happened | What it means for you |
|---|---|---|
| 2016 | Google started mobile-first crawling and indexing | Mobile pages began to shape rankings |
| October 31, 2023 | Google said the move to mobile-first indexing was complete | Nearly every site is crawled as a smartphone |
| December 1, 2023 | Mobile-Friendly Test, its API and the Mobile Usability report were retired | You need other tools to test mobile pages |
| July 5, 2024 | Remaining desktop-crawled sites moved to Googlebot Smartphone | Content that does not work on mobile cannot be indexed |

Search Engine Land reported that Google dropped the Mobile Usability report, Mobile-Friendly Test tool and API on December 1, 2023, and pointed people to Lighthouse from Chrome instead. If an old guide tells you to run the Mobile-Friendly Test, it is out of date.

For the background on how Google crawls a phone version of your page, read our guide to [mobile first indexing explained](/mobile-first-indexing-explained/).

## The mobile SEO checklist at a glance

Here is the full list. The sections below explain each step.

| # | Check | How to test | Pass mark |
|---|---|---|---|
| 1 | Mobile setup is responsive (or dynamic serving or separate URLs done correctly) | View source, check URLs | Same URL and HTML for all devices, or correct Vary, canonical and alternate tags |
| 2 | Viewport meta tag is set | View source | `width=device-width, initial-scale=1`, zoom not blocked |
| 3 | Googlebot Smartphone can crawl everything | robots.txt, URL Inspection | CSS, JavaScript and images not blocked, same robots meta as desktop |
| 4 | Content matches desktop | Compare both versions | Same main content, headings, structured data, title and description |
| 5 | Core Web Vitals pass on mobile | PageSpeed Insights, Search Console | LCP 2.5 s or less, INP under 200 ms, CLS under 0.1 |
| 6 | Easy to use with a thumb | Lighthouse, a real phone | Tap targets 48 by 48 px, no sideways scrolling |
| 7 | No intrusive pop-ups or heavy ads | A real phone | Small banners only, main content visible |
| 8 | Search appearance works on a small screen | Search results on a phone | Clear titles and descriptions, valid structured data |
| 9 | Keywords fit how people search on phones | Keyword tools, Search Console | Question and local queries covered |

![Mobile SEO checklist in 7 steps: responsive design and viewport, crawl access, content parity, Core Web Vitals, tap targets, small banners and testing](/images/infographics/ig-mobile-seo-checklist-for-faster-rankings-2026-1.webp)

## 1. Choose the right mobile setup

Google describes three ways to serve mobile pages, and it recommends one of them. Its documentation says "Google recommends Responsive Web Design because it's the easiest design pattern to implement and maintain."

| Setup | How it works | Extra work for SEO |
|---|---|---|
| Responsive design | Same URL and same HTML on every device; CSS changes the layout | None beyond the normal checks |
| Dynamic serving | Same URL, different HTML picked by user agent | Send the `Vary: User-Agent` header |
| Separate URLs (m-dot) | Different HTML on a different URL, such as m.example.com | Canonical and alternate tags, matching status codes, redirects and robots.txt |

If you run separate mobile URLs, Google's rules are strict. The desktop page links to the mobile page with `rel="alternate"` and a media query, and the mobile page points back with a canonical tag:

```html
<!-- On the desktop page: https://www.example.com/page -->
<link rel="alternate" media="only screen and (max-width: 640px)"
      href="https://m.example.com/page">

<!-- On the mobile page: https://m.example.com/page -->
<link rel="canonical" href="https://www.example.com/page">
```

Google also says error status codes must match on both versions, mobile URLs should not contain `#` fragments, and hreflang should link mobile to mobile and desktop to desktop. Redirecting many desktop URLs to one mobile page, or to the mobile home page, removes those pages from the index. All of that is easy to get wrong, which is why most sites are better off on responsive design.

## 2. Set the viewport meta tag

Without a viewport tag, phones render the page at desktop width and shrink it. web.dev's responsive web design basics say a page without the viewport meta tag "loads very zoomed out, making the text hard to read." The tag it recommends is:

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Leave out `minimum-scale`, `maximum-scale` and `user-scalable`. web.dev advises against them because "they can prevent the user from zooming the viewport."

The same guide says people are used to scrolling down, not sideways. Give images `max-width: 100%` so they shrink to fit, and add `width` and `height` attributes so the browser reserves space before the image loads. Our step by step guide to the [meta viewport tag](/meta-viewport-tag-explained/) covers the edge cases.

## 3. Let Googlebot Smartphone crawl everything

Googlebot Smartphone needs the same access a phone browser gets. Google's best practices list three rules:

- Use the same robots meta tags on mobile and desktop. A `noindex` or `nofollow` on the mobile version only can stop the page from being indexed.
- Do not disallow CSS, JavaScript or image files in robots.txt that Google needs to render the page.
- Do not lazy load primary content that only appears after a swipe, click or typing, because Google does not load content that needs user interaction.

To confirm what Google sees, run the URL through the URL Inspection tool in Search Console and look at the rendered page and the list of resources that could not load.

## 4. Keep mobile and desktop content the same

Google warns that if the mobile page has less content than the desktop page, you may lose traffic, because Google can only rank what the mobile version shows.

Check each item on both versions:

- Main content: the same primary text. Accordions and tabs are fine on mobile as long as the content is in the page.
- Headings: the same clear, meaningful headings.
- Structured data: the same markup on both versions. Google names Breadcrumb, Product and VideoObject as priorities. With separate URLs, the URLs inside the structured data should point to the mobile pages.
- Metadata: an equivalent title and meta description.
- Images: high quality images (not small or low resolution ones), in supported formats, with stable URLs and the same alt text, titles, captions and file names as desktop.
- Videos: stable URLs, a supported format and tag (`video`, `embed` or `object`), the same video structured data, and a position on the page where they are easy to find on a phone.

A quick way to check parity is to open the page on a phone and on desktop side by side and scroll both to the end. Anything the desktop shows that the phone does not, Google does not see either.

## 5. Pass Core Web Vitals on mobile

Core Web Vitals measure loading, responsiveness and visual stability for real users. Google's Core Web Vitals page says good scores, "along with other page experience aspects, aligns with what our core ranking systems seek to reward."

| Metric | What it measures | Good | Poor |
|---|---|---|---|
| LCP (Largest Contentful Paint) | Loading of the main content | 2.5 s or less | Over 4 s |
| INP (Interaction to Next Paint) | Response to taps and clicks | 200 ms or less | Over 500 ms |
| CLS (Cumulative Layout Shift) | How much the layout jumps | 0.1 or less | Over 0.25 |

These thresholds come from web.dev's explanation of [how the Core Web Vitals thresholds were defined](https://web.dev/articles/defining-core-web-vitals-thresholds). A page passes a metric when at least 75 percent of page views meet the "good" mark. web.dev also notes the thresholds are the same for mobile and desktop, and were set mostly by what is achievable on mobile, since phones are more constrained.

![Mobile pass marks: LCP 2.5 seconds, INP 200 milliseconds, CLS 0.1 and 48 pixel tap targets](/images/infographics/ig-mobile-seo-checklist-for-faster-rankings-2026-2.webp)

Use [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about) to check them. It shows two kinds of data:

- Field data from the Chrome UX Report, collected from real users over the previous 28 days. If a page has too few visits, it falls back to data for the whole site.
- Lab data from Lighthouse, a simulated load on a mid tier Moto G4 over a mobile network.

Field data shows what real visitors on real phones experience, so fix problems there first. Lab data helps you find the cause. Our guide on [how to improve mobile page speed](/how-to-improve-mobile-page-speed/) goes through the fixes.

## 6. Make every page easy to use with a thumb

A phone user taps with a finger, not a mouse pointer. Chrome's Lighthouse [tap targets audit](https://developer.chrome.com/docs/lighthouse/seo/tap-targets) says "tap targets that are 48 px by 48 px never fail the audit." It suggests 8 px of space between targets as a starting point, while noting that this is not always enough for very small targets.

Check these on a real phone, not only in a desktop browser window:

- Buttons, menu items and links are big enough to hit first time.
- Links inside paragraphs are not packed so tightly that you hit the wrong one.
- No part of the page makes you scroll sideways.
- Text is readable without zooming. web.dev cites classic readability advice of 70 to 80 characters per line.

Our guide to [mobile UX best practices for SEO](/mobile-ux-best-practices-for-seo/) has more on layout, menus and forms.

## 7. Remove intrusive pop-ups and heavy ads

Google's guidance on [intrusive interstitials and dialogs](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials?authuser=1) says they "make it hard for Google and other search engines to understand your content."

What Google recommends instead:

- Do not cover the whole page with an interstitial.
- Use banners that take up only a small part of the screen, such as Safari's Smart App Banners, Chrome's in-app install prompts or a small HTML banner.
- Reuse small banners for other prompts, such as newsletter sign-ups.
- Do not redirect visitors to a separate page to collect consent or data.

Pop-ups required by law, such as age verification, are exempt. Google suggests showing them as an overlay so the content underneath can still be indexed.

Ads matter too. Google's mobile-first guide asks you to follow the Better Ads Standard and notes that ads at the top of the page can take up too much of a phone screen. Its page experience questions ask whether your content avoids "an excessive amount of ads that distract from or interfere with the main content."

## 8. Optimise how your page looks in mobile search

Search results on a phone show less text, so titles and descriptions need to get to the point. SEO tool guides give slightly different targets. Semrush's mobile SEO guide suggests titles of about 50 to 60 characters and meta descriptions under 105, while SEO.com suggests titles of about 55 to 60 characters and descriptions of about 155. Treat these as ranges and put the most important words first.

Structured data helps here as well. It can make a result eligible for rich results, and Google wants the same markup on mobile and desktop. A simple breadcrumb example in JSON-LD looks like this:

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "SEO", "item": "https://www.example.com/seo/" },
    { "@type": "ListItem", "position": 2, "name": "Mobile SEO", "item": "https://www.example.com/seo/mobile/" }
  ]
}
```

Semrush's guide also suggests tracking rankings on mobile separately from desktop and comparing mobile and desktop traffic in Google Analytics. The two can differ a lot for the same page.

## 9. Match how people search on phones

People search differently on a phone. WP Rocket's mobile SEO checklist notes that mobile searches tend to be more conversational, are often spoken, and often include local terms such as "near me." It suggests using conversational keywords in headings.

In practice that means:

- Answer the question early. Semrush and SEO.com both recommend short introductions that answer the question near the top.
- Cover question style queries ("how do I", "what is", "is it worth") as headings with a direct answer below.
- For local businesses, claim your Google Business Profile, use local keywords and manage reviews, as WP Rocket recommends.

## How to test mobile SEO without the Mobile-Friendly Test

Since Google retired its mobile test, you need a small set of tools. All of these are free.

| Tool | What it tells you | Use it for |
|---|---|---|
| PageSpeed Insights | Real user Core Web Vitals plus a Lighthouse lab test | Steps 5 and 6 |
| Lighthouse in Chrome DevTools | Performance, accessibility, best practices and SEO audits, including tap targets | Steps 2, 5 and 6 |
| Search Console URL Inspection | How Googlebot Smartphone renders the page, blocked resources | Steps 3 and 4 |
| Search Console Core Web Vitals report | Real user Core Web Vitals for groups of similar pages | Step 5 |
| A real phone | Pop-ups, tap targets, readability, missing content | Steps 4, 6 and 7 |

PageSpeed Insights runs its lab tests from Google data centres in North America, Europe or Asia, which can change the numbers. Use the trend over time rather than a single run. For a step by step walkthrough, see [how to test mobile friendliness of a website](/how-to-test-mobile-friendliness-website/).

## Worked example: auditing one blog post on a phone

Here is how we would run the checklist on a single article. Take a typical blog post with a cookie banner, a newsletter pop-up and a table of contents that is collapsed on mobile.

1. Setup and viewport: View source. The theme is responsive and the viewport tag is present with `initial-scale=1`. Pass.
2. Crawl access: URL Inspection shows the rendered page, but one JavaScript file is blocked in robots.txt. Fix: remove that disallow rule.
3. Parity: The comparison table is hidden on mobile with `display: none`. That table is main content. Fix: make it scroll inside a wrapper instead of hiding it.
4. Core Web Vitals: PageSpeed Insights field data shows LCP over 2.5 s. The lab report points to a large hero image. Fix: compress it and serve a smaller size to phones.
5. Usability: Lighthouse flags footer links that are too close together. Fix: add padding so each link has a bigger tap area.
6. Pop-ups: The newsletter pop-up covers the whole screen on load. Fix: replace it with a small banner. The cookie banner stays.
7. Search appearance: The title runs to 74 characters, so the main keyword gets cut. Fix: move the keyword to the start.

None of these fixes needs a redesign.

## Common mobile SEO mistakes

We cover more in [common mobile SEO mistakes to avoid](/common-mobile-seo-mistakes-to-avoid-2026/).

- Hiding content on mobile to "clean up" the design. Google ranks what the mobile page shows, and less content on mobile can cost you traffic.
- Blocking CSS or JavaScript in robots.txt. Googlebot cannot render the page the way users see it.
- A different robots meta tag on mobile. A stray `noindex` on the mobile template can drop pages from the index.
- Disabling zoom in the viewport tag. `user-scalable=no` stops users from zooming in.
- Redirecting all desktop URLs to the mobile home page. Those pages drop out of the index.
- Full screen pop-ups on page load. Use a small banner instead.
- Testing only on a fast office connection. Check field data, which reflects real phones and networks.
- Still relying on the Mobile-Friendly Test. It was retired in December 2023.

## Do you still need AMP for mobile SEO?

No. AMP used to be required to appear in the Top Stories carousel on mobile. Search Engine Land reported that Google said "AMP will no longer be necessary for stories to be featured in Top Stories on mobile; it will be open to any page", a change tied to the 2021 page experience update. AMP pages can still appear there, but you do not need AMP to be eligible.

## FAQ about the mobile SEO checklist

### What is a mobile SEO checklist?

It is a list of checks that make sure your site's mobile version can be crawled, indexed and ranked, and that it is easy to use on a phone. It covers setup, viewport, crawl access, content parity, Core Web Vitals, tap targets, pop-ups, search appearance and mobile keywords.

### Does Google still use mobile-first indexing in 2026?

Yes. Google said mobile-first indexing was complete in October 2023, and after July 5, 2024 it crawls and indexes sites with only Googlebot Smartphone. Content that cannot be reached on a mobile device cannot be indexed.

### How do I check if my site is mobile friendly now?

Use Lighthouse in Chrome, PageSpeed Insights and the URL Inspection tool in Search Console. Google retired the Mobile-Friendly Test, its API and the Mobile Usability report on December 1, 2023, and pointed people to Lighthouse.

### What is a good mobile page speed score?

Focus on Core Web Vitals rather than the overall score: LCP of 2.5 seconds or less, INP of 200 milliseconds or less and CLS of 0.1 or less, met by at least 75 percent of page views. The thresholds are the same for mobile and desktop.

### How do I see Core Web Vitals for mobile only?

Open the Core Web Vitals report in Search Console. Google's [Core Web Vitals report help](https://support.google.com/webmasters/answer/9205520?hl=en) says it breaks the data down by device, Mobile or Desktop, using real user data from the Chrome UX Report. Each URL group takes the status of its slowest metric, and groups without enough data are left out.

### Is mobile SEO different from desktop SEO?

Most of the work is the same, but Google uses the mobile version of your page to index and rank it. So mobile needs the same content, structured data and metadata as desktop, plus a layout, speed and pop-up behaviour that work on a small screen.

### What size should buttons and links be on mobile?

Lighthouse says tap targets of 48 by 48 pixels never fail its audit, and it suggests about 8 pixels of space between targets as a starting point.

### Do pop-ups hurt mobile rankings?

Google says intrusive interstitials make it hard for search engines to understand your content, and its page experience guidance asks whether pages avoid them. Use small banners instead. Legally required pop-ups, such as age checks, are exempt.
