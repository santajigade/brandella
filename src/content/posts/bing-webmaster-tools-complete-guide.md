---
title: "Bing Webmaster Tools Guide: Setup, IndexNow and AI Data"
slug: "bing-webmaster-tools-complete-guide"
date: "2026-08-08T13:53:55"
updated: "2026-12-29T12:51:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
description: "Bing Webmaster Tools guide: set up and verify your site, send IndexNow pings with JSON, read the AI Performance citation reports and run a monthly check."
focusKeyword: "Bing Webmaster Tools"
takeaways:
  - "You can sign in to Bing Webmaster Tools with a Microsoft, Google or Facebook account and import sites already verified in Google Search Console."
  - "Bing offers five ways to verify a site and recommends Domain Connect when your domain provider supports it."
  - "IndexNow tells Bing about changed URLs at once, but it does not guarantee crawling or indexing, so send only URLs that really changed."
  - "AI Performance shows how often Copilot and Bing AI summaries cite your pages, with grounding queries, intents, topics and citation share."
  - "Bing ignores changefreq and priority in sitemaps, so keep lastmod accurate and change it only when the content changes."
image: "/wp-content/uploads/2026/08/Bing-Webmaster-Tools-1.webp"
imageAlt: "Bing Webmaster Tools"
words: 2378
views: 59
format: "md"
kind: "guide"
---

Bing Webmaster Tools is Microsoft's dashboard for checking how Bing crawls, indexes and ranks your site. Since February 2026 it also shows how often Microsoft Copilot and Bing's AI summaries cite your pages.

This guide covers the parts that matter in practice: setting up and verifying a site, sending IndexNow pings (with a JSON example and every response code), reading the AI Performance reports, the sitemap rules Bing actually follows, and a 30 minute routine you can run once a month.

Every fact below comes from Bing's own documentation and the Bing Webmaster Blog, linked where it appears. If your site is on Google Search Console already, most of the setup takes a few clicks.

## What you get inside Bing Webmaster Tools

Bing's own [getting started post from June 2025](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/) lists the reports and tools in the dashboard. Here they are grouped by the job you would open them for.

| Job | Report or tool | What it gives you |
|---|---|---|
| See search traffic | Search Performance | Impressions, clicks and average position, with up to 16 months of data |
| Check one page | URL Inspection | How Bing sees a single URL |
| Get pages crawled | IndexNow and URL Submission, Sitemaps | Ways to tell Bing about new and changed URLs |
| Find site problems | Site Scan, Robots.txt Tester, Top Recommendations | An on demand scan, a robots.txt check and a list of suggested fixes |
| Control crawling | Crawl Control | Settings for how Bingbot crawls your site |
| Research | Keyword Research, Backlinks, Site Explorer | Search terms, links pointing to you and a view of your site's structure |
| Ask questions | Copilot in Bing Webmaster Tools | An assistant inside the dashboard |
| AI visibility | AI Performance (preview) | Citations of your pages in Copilot and Bing AI answers |

If you already use Google Search Console, the first row will feel familiar. Our walkthrough of the [Search Console performance report](/search-console-performance-report/) explains impressions, clicks and position in more depth, and the same ideas carry over to Bing's version.

## How to set up Bing Webmaster Tools

Setup is five steps. You need access to the site's files, its HTML head, its DNS or an existing Search Console property, depending on which verification route you pick.

1. Go to [bing.com/webmasters](https://www.bing.com/webmasters) and sign in. Bing accepts a Microsoft, Google or Facebook account, so you do not need a new Microsoft account just for this.
2. Add your site. If it is already verified in Google Search Console, choose the import option and pick the properties you want. Otherwise, type the site URL and add it by hand.
3. Verify that you own it, using one of the methods in the table below. Sites imported from Search Console skip this step.
4. Open Sitemaps and submit your XML sitemap URL. The sitemap section further down covers what Bing reads in it.
5. Set up IndexNow, so new and changed URLs reach Bing as soon as you publish them rather than on the next sitemap read.

![Bing Webmaster Tools setup in 5 steps: sign in, add site, verify, submit sitemap, set up IndexNow](/images/infographics/ig-bing-webmaster-tools-complete-guide-1.webp)

Once the site is in, Search Performance starts to fill up. Give it some time before you draw conclusions from a few days of numbers.

## Verification methods compared

Bing gives you five ways to prove you own a site. Its [setup post](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/) recommends Domain Connect when it is available. The other columns below are our own notes on when each method fits.

| Method | What you do | Good fit when | Watch out for |
|---|---|---|---|
| Domain Connect | Approve the connection with your domain provider | Your DNS provider supports it (Bing's recommended route) | Not every provider offers it |
| Import from Google Search Console | Sign in with Google and pick verified properties | The site is already verified in Search Console | You only see properties that Google account can access |
| XML file | Upload the file Bing gives you to the site root | You can add files to the root, such as a `public` folder on a static site | A redesign or new host can drop the file |
| Meta tag | Paste a tag into the `<head>` of your home page | Your CMS lets you edit the head but not upload files | A theme change can remove the tag |
| DNS TXT record | Add a TXT record at your DNS provider | You manage DNS and want verification that survives site rebuilds | DNS changes can take a while to show up |

A practical tip: if a teammate set up Search Console with their own Google account, the import route only works when you sign in with an account that can see those properties. Ask for access first, or use the DNS record instead.

The old version of this page said Bing offered a DNS CNAME option. Bing's current post lists a DNS TXT record, so use that.

## How to use IndexNow with Bing Webmaster Tools

IndexNow is a protocol that lets you tell search engines a URL was added, changed or deleted, instead of waiting for them to find out. Bing's [IndexNow getting started page](https://www.bing.com/indexnow/getstarted) describes four steps. For the background on how the protocol works and how Google treats it, see our explainer on [whether IndexNow helps Google index faster](/indexnow-explained-can-it-help-google-index-faster/).

### Step 1: Create a key and host the key file

Generate an API key (a string of letters and numbers). Save it in a UTF-8 text file named after the key, for example `a1b2c3d4e5.txt`, containing only the key, and put it at your site root so it loads at `https://www.example.com/a1b2c3d4e5.txt`.

### Step 2: Send your URLs

For a single URL, a GET request is enough:

```
https://api.indexnow.org/IndexNow?url=https://www.example.com/new-page/&key=a1b2c3d4e5
```

For several URLs at once, send a POST request with a JSON body:

```json
POST https://api.indexnow.org/IndexNow
Content-Type: application/json; charset=utf-8

{
  "host": "www.example.com",
  "key": "a1b2c3d4e5",
  "keyLocation": "https://www.example.com/a1b2c3d4e5.txt",
  "urlList": [
    "https://www.example.com/new-page/",
    "https://www.example.com/updated-guide/"
  ]
}
```

Every URL in `urlList` must belong to the `host` you name, and the key must match the file at `keyLocation`.

### Step 3: Read the response code

The API answers with a status code. Bing documents five of them:

| Code | Meaning | What to do |
|---|---|---|
| 200 | OK, the URLs were received | Nothing more; check the IndexNow report later |
| 400 | Bad request, invalid format | Fix the JSON syntax or the GET parameters |
| 403 | Forbidden, the key is not valid | Check the key file is live at the URL you gave and holds the same key |
| 422 | Unprocessable, URLs do not belong to the host or the key does not match | Remove URLs from other hosts and recheck the key |
| 429 | Too many requests | Slow down and stop resending URLs that did not change |

![IndexNow response codes 200, 400, 403, 422 and 429 and what to do for each](/images/infographics/ig-bing-webmaster-tools-complete-guide-2.webp)

### Step 4: Confirm it in Bing Webmaster Tools

Open the IndexNow section of the dashboard to see the URLs Bing received from you. That is where you spot a broken setup, such as a plugin that stopped sending pings after an update.

### Rules that keep IndexNow useful

Bing's page is clear on three points. IndexNow does not guarantee that a URL will be crawled or indexed. You should submit only URLs that changed. And every crawl that follows a ping counts toward your site's crawl quota, so pinging unchanged pages spends crawls on nothing.

### Let your platform or deploy do it

Some platforms send IndexNow pings for you. Bing lists Wix Studio, Duda, the GoDaddy website builder, XenForo, Milestone and Shopify as having it built in, and Cloudflare supports it through Crawler Hints.

On a static site you can wire it into your deploy. Brandella works this way: after each upload, the deploy job lists the articles that were added or changed in that push, builds the JSON body above with our host, key, key file location and those URLs, and POSTs it to api.indexnow.org. Nobody has to remember to ping, and unchanged pages are never sent. If your site runs on PHP, our tutorial on the [IndexNow API in PHP](/indexnow-api-in-php/) shows the same idea in code.

## AI Performance: see when Copilot cites your pages

This is the report that makes Bing Webmaster Tools worth opening even if Bing sends you little traffic. Bing [introduced AI Performance as a public preview on February 10, 2026](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview). It shows how your content appears across Microsoft Copilot, AI generated summaries in Bing and select partner integrations.

### The core metrics

| Metric | What it tells you | How to use it |
|---|---|---|
| Total Citations | How many times your pages were cited in AI answers | Watch the trend after you publish or rework a page |
| Average Cited Pages | Unique pages cited per day | Shows whether citations come from many pages or a handful |
| Grounding queries | A sample of the queries the AI used when it pulled your content | Read them as real questions people ask about your topic |
| Page level citation activity | Citations per URL | Find which pages earn citations and which never do |
| Visibility trends | Citation activity over time | Spot drops after a site change or a new competitor |

Two details from the announcement are easy to miss. Grounding queries are a sample, not a full list. And the report respects your robots.txt preferences, so pages you block from crawling will not show up here. If you are unsure what your robots.txt allows, our [robots.txt guide](/robots-txt-complete-guide/) walks through the rules.

### Intents, Topics, Citation Share and Compare

On June 16, 2026 Bing [added four preview features](https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare), available globally:

- **Intents** sorts your grounding queries into types such as Informational, Commercial, Navigational, Learn and Solve, Research, Creation and Local.
- **Topics** groups grounding queries into clusters, so you see themes instead of single queries.
- **Citation Share** shows your share of citations for the same grounding query.
- **Compare** overlays the previous period on the current one.

Citation Share has limits worth knowing before you show it to a client. Bing says it does not reveal competitor domains, traffic share or quality scores. It tells you how much of the citation pie you hold for a query, not who holds the rest.

There is also a feedback dialog inside the dashboard if a number looks wrong.

### A worked way to read the report

Say you run a site about home loans. In Topics you see a cluster about prepayment, and in Intents most of its queries are Learn and Solve. Your Citation Share for the top grounding queries in that cluster is low, and page level activity shows your prepayment calculator is never cited while an old blog post is.

That tells you two things. People asking Copilot about prepayment want an explanation, not a tool. And the page Bing trusts on the topic is the old post, so that is the page to improve and link from the calculator. Run Compare a month later to see whether citations moved.

Bing's February post also recommends IndexNow, and Bing Places for local businesses. If you want to go further on what Bing does with your content in AI answers, read our piece on [Bing AI grounding preferences](/bing-ai-grounding-preferences/).

## Sitemap rules Bing actually follows

Bing set out its sitemap expectations in a [July 2025 post on sitemaps in AI powered search](https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/). The short version:

| Rule | Bing's guidance |
|---|---|
| Size | Up to 50,000 URLs per sitemap file, and up to 50,000 child sitemaps in one sitemap index |
| Format | XML is preferred; gzip compressed (.gz) files are supported |
| lastmod | Use ISO 8601 with date and time, and change it only when the content changed |
| changefreq and priority | Ignored by Bing |
| Fetching | Bing fetches a sitemap as soon as you submit it, then typically at least once a day |

The lastmod rule is the one most sites get wrong. Many CMS plugins and build tools stamp every URL with the time the sitemap was generated. Bing asks you not to do that, because it makes every page look changed every day.

A correct entry looks like this:

```xml
<url>
  <loc>https://www.example.com/updated-guide/</loc>
  <lastmod>2026-12-29T12:51:00+05:30</lastmod>
</url>
```

After you submit, check the sitemap's status, its last read date and any errors in the Sitemaps report. If the last read date is old, something is blocking the fetch. Our guide to [XML sitemaps in the AI search era](/what-is-xml-sitemap-ai-search-era/) covers how to build one that stays accurate.

## A 30 minute monthly routine

You do not need to live in Bing Webmaster Tools. One focused session a month catches most problems. Here is how we would split the time.

| Minutes | Report | What to check |
|---|---|---|
| 0 to 5 | Sitemaps | Status is fine, last read date is recent, no errors |
| 5 to 10 | IndexNow | Pings from the last month arrived and match what you published |
| 10 to 15 | URL Inspection | Two or three new or updated pages: how does Bing see them? |
| 15 to 20 | Search Performance | Compare clicks, impressions and position with last month; note pages that fell |
| 20 to 27 | AI Performance | Citations trend, new grounding queries, Topics and Intents, Citation Share with Compare on |
| 27 to 30 | Top Recommendations and Site Scan | Pick one fix to do this month |

Write down three things at the end: the page that gained the most citations, the page that lost the most, and the one fix you chose. After a few months that log shows what actually moves your Bing and Copilot visibility.

## FAQ about Bing Webmaster Tools

### Can I import my site from Google Search Console?

Yes. Bing lets you import sites already verified in Google Search Console, which skips manual verification. You need to sign in with a Google account that can see those properties.

### Which verification method does Bing recommend?

Bing recommends Domain Connect when your domain provider supports it. The other options are an XML file at the site root, a meta tag in the home page head, a DNS TXT record or the Search Console import.

### Does IndexNow guarantee my page will be indexed?

No. Bing says IndexNow does not guarantee crawling or indexing. It tells Bing a URL changed, and Bing still decides what to crawl. Send only changed URLs, because each crawl counts toward your crawl quota.

### How often does Bing read my sitemap?

Bing fetches a sitemap right after you submit it and then typically at least once a day. Its June 2025 post says sitemaps are read at least once every 24 hours.

### Does Citation Share show which competitors are cited?

No. Bing says Citation Share does not expose competitor domains, traffic share or quality scores. It only shows your share of citations for a grounding query.

### Which AI products does AI Performance cover?

Bing's announcement names Microsoft Copilot, AI generated summaries in Bing and select partner integrations. The report is still a preview, so expect it to change.
