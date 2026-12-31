---
title: "How to Add Schema Markup With JSON-LD: Step by Step"
slug: "how-to-add-schema-markup-json-ld"
date: "2026-07-31T09:48:05"
updated: "2026-12-31T14:30:00+05:30"
author: "santajigade"
categories: ["on-page-seo", "seo"]
primaryCategory: "seo"
description: "Add schema markup with JSON-LD in 5 steps: pick a Google supported type, copy a template, add it by HTML, CMS, GTM or JavaScript, then test it."
focusKeyword: "JSON-LD"
takeaways:
  - "Google supports JSON-LD, Microdata and RDFa, and recommends JSON-LD because it sits in one script tag instead of being mixed into your text."
  - "Start from Google's search gallery, which lists 25 features. FAQ and HowTo are not listed in Google's current search gallery."
  - "Include every required property, and mark up only content visitors can see on the page."
  - "You can add JSON-LD in the HTML, through a CMS, with a Google Tag Manager Custom HTML tag or with JavaScript."
  - "Test with the URL input of the Rich Results Test. Google does not guarantee rich results even when markup is valid."
image: "/wp-content/uploads/2026/07/JSON-LD.webp"
imageAlt: "JSON-LD"
words: 2152
views: 94
kind: "guide"
format: "md"
---

To add schema markup with JSON-LD, pick a type that Google supports, write the facts about the page in a `<script type="application/ld+json">` block, add that block to the page, then test the live URL in the Rich Results Test. You don't need a developer for most pages. One script tag and a template you trust will do, and nothing changes in how the page looks.

This is the hands-on build. If you want the background first, read our explainer on [what schema markup is](/what-is-schema-markup/). If your site runs on PHP and you want to generate markup from your database, our guide to [PHP schema markup](/php-schema-markup-json-ld/) covers that. Here we go through the five steps in order, with code you can copy for Article, Organization, BreadcrumbList, Product and LocalBusiness.

## Why JSON-LD is the format to use

Google's [introduction to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) lists three formats it reads: JSON-LD, Microdata and RDFa. All three work equally well if the markup is valid. Google recommends JSON-LD, because the data sits in its own script tag instead of being woven through your visible HTML.

| Format | Where the data lives | Editing it later | Can JavaScript add it? |
|---|---|---|---|
| JSON-LD (recommended) | One `<script type="application/ld+json">` block | Change one block, no layout work | Yes, Google can read JSON-LD injected by JavaScript |
| Microdata | Attributes on your visible HTML elements | Edit the page template itself | Possible, but tied to the markup |
| RDFa | Attributes on your visible HTML elements | Edit the page template itself | Possible, but tied to the markup |

Because JSON-LD is separate from the layout, you can add, change or remove it without touching the design.

### What schema markup can and cannot do

Valid markup makes a page eligible for rich results. It does not promise them. Google's [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) say it plainly: "Google does not guarantee that your structured data will show up in search results." Schema markup is not a direct ranking factor either. It helps search engines understand the page and can make it eligible for enhanced results.

When rich results do appear, the gains can be large. Google's introduction quotes these case studies:

![Infographic with four structured data case studies from Google: Rotten Tomatoes, Food Network, Rakuten and Nestle](/images/infographics/ig-how-to-add-schema-markup-json-ld-1.webp)

- Rotten Tomatoes measured a 25% higher click-through rate on 100,000 pages with structured data.
- Food Network saw a 35% increase in visits after enabling search features on 80% of its pages.
- Rakuten found users spent 1.5 times more time on pages with structured data.
- Nestle measured an 82% higher click-through rate for pages that show as rich results.

These are other companies' results, not a forecast for your site.

## Step 1: Pick a schema type Google supports

Schema.org has hundreds of types, but Google shows rich results for only some of them. Start from Google's [search gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) (last updated October 16, 2026). It lists 25 features: Article, Breadcrumb, Carousel, Course list, Dataset, Discussion forum, Education Q&A, Employer aggregate rating, Event, Image metadata, Job posting, Local business, Math solver, Movie, Organization, Product, Profile page, Q&A, Recipe, Review snippet, Software app, Speakable, Subscription and paywalled content, Vacation rental and Video.

FAQ and HowTo are not listed in Google's current search gallery.

Match the type to what the page is:

| Page | Schema type to start with | Gallery feature |
|---|---|---|
| Blog post or news story | `Article` (or `BlogPosting`, `NewsArticle`) | Article |
| Home page or About page | `Organization` | Organization |
| Any page with a breadcrumb trail | `BreadcrumbList` | Breadcrumb |
| Single product page | `Product` with an `Offer` | Product |
| Shop, office or clinic page | `LocalBusiness` or a more specific subtype | Local business |
| Event page | `Event` | Event |
| Job opening | `JobPosting` | Job posting |
| Video page | `VideoObject` | Video |

Then open the feature's own documentation page and note its required properties. Google says a page must include all required properties to be eligible.

## Step 2: Write the JSON-LD

Each block starts with `@context` and `@type`, then lists the properties. Two rules apply to every template below. Mark up only what visitors can see on the page, and keep each value identical to the visible text, including prices, dates and names.

The examples use made-up details. Swap in your own.

### Article

Use it on individual posts and stories, not on category or home pages.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "How to Add Schema Markup to Any Website",
  "image": ["https://www.example.com/images/schema-guide.jpg"],
  "datePublished": "2026-07-31T09:48:05+05:30",
  "dateModified": "2026-12-31T14:30:00+05:30",
  "author": {
    "@type": "Person",
    "name": "Santaji",
    "url": "https://www.example.com/author/santaji/"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Example Journal",
    "logo": {
      "@type": "ImageObject",
      "url": "https://www.example.com/logo.png"
    }
  }
}
</script>
```

### Organization

Put it on the home page or the About page. `sameAs` links to your official profiles elsewhere.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Journal",
  "url": "https://www.example.com/",
  "logo": "https://www.example.com/logo.png",
  "sameAs": [
    "https://www.linkedin.com/company/example-journal",
    "https://x.com/examplejournal"
  ]
}
</script>
```

### BreadcrumbList

The trail in the markup should match the breadcrumb visitors see. Positions start at 1.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://www.example.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "SEO",
      "item": "https://www.example.com/category/seo/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "How to Add Schema Markup"
    }
  ]
}
</script>
```

### Product

One block per product page. The price and availability must match what the page shows, and they need updating whenever the page changes.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Wireless Keyboard",
  "image": ["https://www.example.com/images/keyboard.jpg"],
  "description": "A compact wireless keyboard with backlit keys.",
  "sku": "KB-2026",
  "brand": {
    "@type": "Brand",
    "name": "Example"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/products/wireless-keyboard",
    "priceCurrency": "USD",
    "price": "49.99",
    "availability": "https://schema.org/InStock"
  }
}
</script>
```

### LocalBusiness

Use it on the home page of a single location business or on each location's own page. Our full [local business schema guide](/localbusiness-schema-markup/) covers subtypes, service areas and multiple locations.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Pune Coffee House",
  "url": "https://www.example.com/",
  "telephone": "+91-20-0000-0000",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "12 MG Road",
    "addressLocality": "Pune",
    "addressRegion": "MH",
    "postalCode": "411001",
    "addressCountry": "IN"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
      "opens": "09:00",
      "closes": "20:00"
    }
  ]
}
</script>
```

### More than one type on a page

A page can carry several types. A blog post, for example, can have Article and BreadcrumbList. Use separate script blocks, or put both in one block with `@graph`:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "headline": "How to Add Schema Markup to Any Website",
      "datePublished": "2026-07-31T09:48:05+05:30"
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.example.com/" },
        { "@type": "ListItem", "position": 2, "name": "SEO", "item": "https://www.example.com/category/seo/" }
      ]
    }
  ]
}
</script>
```

A typical post only needs its own Article block and a BreadcrumbList. Organization details can live in one shared block instead of being rewritten by hand on every page.

## Step 3: Add the JSON-LD to the page

You have four ways to get the block onto the page. Google's guide to [generating structured data with JavaScript](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript) covers the last two and server side rendering.

| Method | How it works | Best for | Watch out for |
|---|---|---|---|
| Directly in the HTML | Paste the block in the `<head>`, or before `</body>` | Static sites and hand-built pages | Updating values by hand on every page |
| CMS or theme | An SEO plugin's custom schema field, or the theme template | WordPress, Shopify and similar | Duplicate blocks from a plugin and the theme |
| Google Tag Manager | A Custom HTML tag that outputs the block | Sites where you can't edit templates | Use GTM variables, not copied values |
| JavaScript | A script builds the block and adds it to the page | Single page apps and data-driven pages | Dynamic Product markup can make Shopping crawls less frequent and less reliable |

### In the HTML

On a static site, paste the full script block between the `<head>` tags. If editing the head is awkward, just before the closing `</body>` tag also works. No plugin is needed.

### In a CMS

WordPress users can paste JSON-LD into an SEO plugin's custom schema field, or into the theme's `header.php` just before the closing `</head>` tag. In Shopify, JSON-LD usually goes in `theme.liquid`, inside the head section, or comes from a schema app if you'd rather not edit theme code. Check that the plugin and the theme don't both output the same type.

### With Google Tag Manager

Create a Custom HTML tag and fire it on the pages it describes. Google's advice is to use GTM variables, such as the page title, instead of typing the same data a second time. That way the markup changes when the page changes.

```html
<script>
  (function () {
    var data = {
      "@context": "https://schema.org",
      "@type": "Article",
      "headline": {{Page Title}},
      "datePublished": {{Publish Date}}
    };
    var s = document.createElement('script');
    s.type = 'application/ld+json';
    s.text = JSON.stringify(data);
    document.head.appendChild(s);
  })();
</script>
```

`{{Page Title}}` and `{{Publish Date}}` are GTM variables you set up in the container. GTM fills them in before the tag runs.

### With JavaScript

Google can read JSON-LD that JavaScript adds after the page loads. A small function can build it from what is already on the page:

```js
function addArticleSchema() {
  const data = {
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: document.querySelector('h1').textContent.trim(),
    datePublished: document.querySelector('time[datetime]').getAttribute('datetime'),
  };
  const script = document.createElement('script');
  script.type = 'application/ld+json';
  script.textContent = JSON.stringify(data);
  document.head.appendChild(script);
}
addArticleSchema();
```

For product pages, server side markup is the safer choice, because of the Shopping crawl warning in the table. Our look at the [Google JavaScript SEO update](/google-javascript-seo-update/) explains how Google renders scripts like this one.

![Infographic showing the five steps to add JSON-LD schema markup, from choosing a type to monitoring reports](/images/infographics/ig-how-to-add-schema-markup-json-ld-2.webp)

## Step 4: Test before and after publishing

Testing catches broken syntax and missing required properties.

1. View the page source and search for `application/ld+json`. This only works for blocks in the HTML. Markup added by GTM or JavaScript won't show in the source, which is normal.
2. Run the live URL through the Rich Results Test. For JavaScript or GTM markup, use the URL input, not the code input, so the tool renders the page first.
3. Check that every type you added is detected, with no errors on required properties.
4. Optionally, run the Schema.org validator. It checks the markup against schema.org itself rather than Google's rich result rules, so it can catch problems the Rich Results Test does not report.
5. After publishing, inspect the URL in Search Console. Our guide to the [URL Inspection tool](/url-inspection-tool-diagnose-indexing-problems/) shows where to find the detected structured data.

## Step 5: Monitor and keep it accurate

Once Google crawls the pages, Search Console shows rich result status reports for the types it found. Check them after each release, and fix errors before they spread across a template.

Treat structured data as part of the page, not a one-time setup. When a price, date or author changes on the page, the markup has to change with it. After a redesign or a platform move, re-test your main templates, because a broken block can quietly stop earning rich results across every page that uses it.

## A worked plan for a small site

Here is how the five steps come together for a made-up site: Pune Coffee House, with a home page, a blog and a small online shop selling beans and equipment.

| Page | Types | How it gets added | What to test |
|---|---|---|---|
| Home page | `LocalBusiness` (it is a café with an address) | Pasted once in the theme header for the home page only | Name, address and hours match the page |
| Blog posts | `Article` and `BreadcrumbList` | Generated by the CMS from the post's title, dates and author | Dates match the visible dates |
| Category pages | `BreadcrumbList` only | CMS template | Trail matches the visible breadcrumb |
| Product pages | `Product` with an `Offer` | Rendered on the server, not injected by JavaScript | Price and stock match the page |

Three choices in that plan come from the rules above. The café uses `LocalBusiness` instead of a plain `Organization`, because it has a physical address and opening hours that people need. Product markup is rendered on the server because dynamic Product markup can make Shopping crawls less frequent and less reliable. And category pages get no Article markup, because they are lists, not articles.

The plan also shows what to leave out. The blog has an FAQ section on some posts, but FAQ and HowTo are not listed in Google's current search gallery, so the time goes into getting Article and Product right instead.

## Policy rules that cost rich results

Google's structured data policies decide whether valid markup is allowed to show. The ones that catch people most often:

- Don't mark up content readers can't see on the page.
- Don't add misleading content, such as fake reviews.
- Put the markup on the page it describes, and use the same markup on duplicate versions of a page.
- Make image URLs crawlable.
- Don't block marked-up pages with robots.txt or noindex.

Breaking these can lead to a structured data manual action. That removes the page's eligibility for rich results. It does not affect how the page ranks in web search.

## Common JSON-LD mistakes

| Mistake | What happens |
|---|---|
| Trailing comma after the last property | Invalid JSON, so the whole block fails |
| Smart quotes pasted from Word or Google Docs | Invalid JSON, the parser can't read the values |
| Marking up content that isn't visible on the page | Breaks Google's structured data policies |
| Two blocks describing the same entity differently | Conflicting or redundant signals |
| Price or date in the markup differs from the page | Misleading data that can lead to warnings or a manual action |
| Missing a required property | The page is not eligible for that rich result |
| Expecting FAQ or HowTo rich results | FAQ and HowTo are not listed in Google's current search gallery |

## FAQ about JSON-LD schema markup

### Do I need a developer to add JSON-LD?

No, not for most pages. You can paste a JSON-LD block into the HTML, an SEO plugin's schema field, a theme file or a Google Tag Manager tag. A developer helps when markup has to be generated from a database or an app.

### Where should JSON-LD go on the page?

Anywhere in the HTML works. The `<head>` is the usual place, and just before the closing `</body>` tag is also common. Put it on the page the markup describes.

### Is FAQ schema still worth adding?

FAQ and HowTo are not listed in Google's current search gallery, so don't add them expecting a rich result in Google. Spend your time on the types the gallery lists.

### Can I use more than one schema type on a page?

Yes. A post can carry Article and BreadcrumbList together, in separate script blocks or in one block with `@graph`.

### Why is my valid markup not showing as a rich result?

Google does not guarantee rich results, even for valid markup. Check that every required property is there, that the marked-up content is visible, and that the page is indexed and not blocked.

### Does schema markup improve rankings?

It is not a direct ranking factor. It helps search engines understand the page and can make it eligible for rich results. A structured data manual action removes that eligibility but does not affect web ranking.
