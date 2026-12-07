---
title: "Broken Link Building: 5 Steps to Earn Real Backlinks"
slug: "broken-link-building"
date: "2026-10-01T05:13:49"
updated: "2026-12-07T08:50:00+05:30"
author: "santajigade"
categories: ["link-building"]
primaryCategory: "link-building"
tags: ["broken link building", "link building", "backlinks", "outreach"]
description: "Broken link building in 2026: how to find dead pages with backlinks, vet them, build a better replacement and send outreach emails that get replies."
focusKeyword: "broken link building"
takeaways:
  - "Broken link building means finding a dead page that other sites still link to, publishing a better replacement and asking those sites to swap their link to yours."
  - "Competitor 404 pages, resource pages found with search operators and Wikipedia dead link tags are the three most reliable places to find opportunities."
  - "Vet every prospect: keep dofollow links from relevant sites with real traffic, and skip dead pages built on original research you cannot recreate."
  - "Only 8.5% of outreach emails get a reply, but one follow up lifted replies by 65.8% and a personalized body by 32.7% in a 12 million email study."
  - "It is white hat when you offer a genuine fix; paying for the swap turns it into link spam under Google's policies."
image: "/wp-content/uploads/2026/10/broken-link-building.webp"
imageAlt: "broken link building"
words: 3131
views: 15
kind: "guide"
format: "md"
---

Broken link building is a link building tactic where you find a page that has gone dead but still has backlinks, publish a better page on the same topic, and ask the sites linking to the dead page to point to yours instead. The site owner gets a working link back and you get a relevant backlink.

You have probably met the raw material already. You click a link on a trusted resource page and land on a 404. Most people hit the back button. This guide shows how to turn that dead end into a link, step by step, with search operators, an email template, the numbers from a 12 million email outreach study and the mistakes that sink most campaigns.

## What is broken link building?

[Ahrefs describes broken link building](https://ahrefs.com/blog/broken-link-building) as finding a dead page with backlinks, creating a similar or better page, and asking the people who link to the dead page to link to you. [Semrush puts it](https://www.semrush.com/blog/broken-link-building) as finding dead links on other sites and persuading the owners to replace them with working links to your content.

It works because pages die all the time while the links pointing at them stay put. A 2024 Pew Research study, cited by TechCrunch, found that nearly 40% of links that existed in 2013 were no longer active. Every one of those dead pages with backlinks is a possible opportunity.

The method has three parts:

1. Find a page that now returns a 404 or another error but still has real sites linking to it.
2. Publish a page that covers the same ground better.
3. Email the people who linked to the dead page, tell them the link is broken and offer your page as the fix.

If you are new to links in general, start with our guide to [what link building is](/what-is-link-building/) and come back.

### A quick example

Say a popular marketing blog once published a page of local SEO statistics. The page was deleted, but 200 sites still link to it. You check an archived copy, see it listed 30 statistics from 2019, and publish a page with current statistics, sources and a chart. Then you email the sites that linked to the old page.

Each owner has a broken link they did not know about, and you hand them a ready replacement. Fixing it is one edit in their CMS. In HTML, the whole change looks like this:

```html
<!-- Before: the link points to a page that returns 404 -->
<a href="https://old-site.example/local-seo-stats/">local SEO statistics</a>

<!-- After: the owner swaps in your working page -->
<a href="https://yoursite.example/local-seo-statistics/">local SEO statistics</a>
```

## Is broken link building still worth it in 2026?

Yes, with realistic expectations. Ahrefs cites an Aira survey of more than 250 marketers that ranked broken link building as the fifth most widely used link building tactic. The same Ahrefs guide is honest that it "isn't easy. Sometimes, it works well. Sometimes, it doesn't."

[Search Engine Journal's broken link building guide](https://www.searchenginejournal.com/link-building-guide/broken-link-building/) says the hard part has moved. Finding broken links is easy; converting them is harder than ever, because webmasters get these requests constantly and template emails convert far worse than they used to. SEJ suggests working on it monthly and expecting results over 4 to 12 months.

Here is how it compares with other common tactics:

| Tactic | What you offer | Effort | Main risk |
|---|---|---|---|
| Broken link building | A fix for a dead link plus a better page | Medium to high | Low reply rates if the page or pitch is weak |
| Guest posting | A free article for their site | High | Paid or keyword stuffed guest post links count as link spam |
| Digital PR | Data or a story journalists want | High | Unpredictable pickup |
| Resource page outreach | A useful addition to their list | Medium | Easy to ignore without a reason to update |

For a deeper look at the last two, see our [digital PR vs traditional link building](/digital-pr-vs-traditional-link-building/) comparison.

### Is broken link building white hat?

It is white hat when you do it honestly. [Google's spam policies](https://developers.google.com/search/docs/essentials/spam-policies) define link spam as creating links "primarily for the purpose of manipulating search rankings", and the examples include buying or selling links, excessive link exchanges and automated link creation. Pointing out a real broken link and offering a relevant replacement is none of those.

It stops being white hat when you pay for the swap, offer a link back in exchange, or automate thousands of identical emails. If money changes hands, Google says the link must carry `rel="nofollow"` or `rel="sponsored"`.

![Broken link building in 5 steps: find dead pages with backlinks, vet linking sites, build a better replacement, send a specific email, follow up once](/images/infographics/ig-broken-link-building-1.webp)

## Step 1: Find dead pages that still have backlinks

You need a page that returns an error and still has real sites linking to it. There are five dependable ways to find one.

### Method 1: Your competitors' 404 pages

In Ahrefs Site Explorer, enter a competitor's domain, open the "Best by links" report, filter for "404 not found" and sort by referring domains. Ahrefs found 134 dead pages on Content Marketing Institute's site this way, some with more than 50 referring domains.

Semrush users can do the same with the Backlinks tool and the Broken Pages report. Not sure who your competitors are? Our guide to [competitor backlink analysis](/competitor-backlink-analysis/) shows how to list them and pull their link profiles.

### Method 2: Broken pages on a topic

In Ahrefs Content Explorer, enter a broad topic, set the search mode to "In title", filter for broken pages and require 20 or more referring domains. Check the "Page traffic" column too. Ahrefs notes that a page with past traffic usually had stronger backlinks than one that never got visits.

### Method 3: Broken outbound links on competitor sites

Big sites link out to thousands of pages, and some of those die. In Site Explorer, open a competitor's "Broken Links" report, export it and paste the URLs into Batch Analysis to see which dead targets have the most referring domains. One example Ahrefs found this way was Google's discontinued mobile friendly test, with 2,654 referring domains.

### Method 4: Resource pages with search operators

Resource pages exist to link out, so they collect dead links over time. Backlinko points out that a page with 187 external links is far more likely to contain a dead one than a page with 5. Find them with Google search operators like these:

```text
KEYWORD intitle:resources inurl:links.html
KEYWORD inurl:resources intitle:resources
"KEYWORD" intitle:links
"KEYWORD" "useful resources"
"KEYWORD" "helpful resources"
"useful links" AND KEYWORD
```

Open each result and scan it with a free checker. Check My Links is a Chrome extension with about 100K users and a 4.8 rating that highlights valid, broken and redirected links on the page. The free Ahrefs SEO Toolbar does the same from its "Links" tab. If you would rather script it, see our [Python script to check broken links](/python-script-to-check-broken-links/).

### Method 5: Wikipedia dead links

Wikipedia tags references that no longer work with "dead link". Backlinko suggests this search, using a broad keyword such as "marketing" rather than "SEO":

```text
site:wikipedia.org "KEYWORD" intext:"dead link"
```

Do not try to add your own link to Wikipedia; those links are nofollow and get removed quickly. Instead, take the dead URL into a backlink tool and pitch the other sites that link to it.

### Which tool to use

| Tool | What it finds | Cost | Best use |
|---|---|---|---|
| Ahrefs Site Explorer and Content Explorer | Dead pages on any domain or topic, with referring domains and traffic history | Paid | Scanning competitors and whole topics at once |
| Semrush Backlinks and Site Audit | Broken pages and broken external links on a domain | Paid | Same job inside Semrush |
| Check My Links | Every broken link on the page open in Chrome | Free | Auditing one resource page quickly |
| Ahrefs SEO Toolbar | Link status on the page you are viewing | Free | Checking resource pages without a paid plan |
| Wayback Machine | Archived copies of what a dead page contained | Free | Matching your replacement to the original |
| Screaming Frog | Broken links across a crawled site | Free and paid | Larger audits |

## Step 2: Vet every opportunity before you build anything

Not every dead page is worth a new article. Check two things: the quality of the links and the reasons people linked.

### Check link quality

Ahrefs' filter set is a good starting point. Open the backlinks to the dead URL, show one link per domain, hide lost links, then keep only dofollow links, exclude subdomains, and require a Domain Rating of 5 or more and domain traffic of 20 or more. In the Ahrefs example, this cut 100 backlinks down to 29 that were worth pitching.

Semrush suggests sorting by Authority Score, a 0 to 100 scale, then reading each link in context. Skip abandoned sites; Backlinko notes that dead sites rarely reply. To understand which metrics matter, see our guide on [how to analyze your backlink profile](/how-to-analyze-your-backlink-profile/), and our explainer on [link equity](/link-equity-explained/) for why a dofollow link from a relevant page carries more value.

### Find out why people linked

Ahrefs splits linkers into two groups:

- **General linkers** recommend the page without saying why.
- **Deep linkers** mention a specific point, such as a statistic or a method.

Look at the anchor text and the sentence around each link. If a dozen sites link with the same phrase, that tells you what their readers expected to find. Our guide to [anchor text optimization](/anchor-text-optimization-best-practices/) explains how to read these patterns. Note each reason and how many links share it.

### Know when to walk away

Ahrefs advises skipping dead pages whose links depend on original research you cannot repeat, such as a study of 1 million top ranking pages. Semrush lists other reasons owners will not switch: a better alternative is easy to find, your content looks outdated, you are a competitor, the original link was sponsored or went to a partner, or the link sits in user generated content.

## Step 3: Build a replacement that is clearly better

Most campaigns fail here before a single email goes out. If your page is thinner or older than what disappeared, nobody has a reason to switch.

Start with the Wayback Machine. An archived copy shows the old headings, the data it cited and the angle it took. Use it as a floor, not something to copy. Backlinko says to write a better, updated version and not copy the original, and that a very close replacement can lift conversion rates two, three or even five times.

Build your outline around the dead page's purpose, then add every "deep link" reason you found in Step 2, since those are the points people actually linked for. Ahrefs suggests four ways to make the new page better:

| Approach | What it means | Example |
|---|---|---|
| Simplify | Explain the topic more clearly | Shorter steps, plain definitions |
| Visualize | Add charts, diagrams or tables | A chart of the statistics the old page only listed |
| Templatize | Give a ready to use template | A spreadsheet or checklist readers can copy |
| Rectify | Fix errors and outdated data | Replace 2019 statistics with current ones and cite sources |

Ahrefs also stresses accuracy: replace outdated statistics with current ones.

## Step 4: Find the right person and send a specific pitch

Send your email to the person who maintains the page: the author, an editor or the site's content manager. Generic addresses like info@ or sales@ rarely work, according to SEJ. Semrush recommends a staff writer or another named person.

### Shotgun, sniper or hybrid outreach

Ahrefs describes three approaches. Shotgun outreach sends the same email to everyone; it converts poorly and can burn bridges. Sniper outreach personalizes every email; it converts better but is slow. Ahrefs recommends a hybrid: group your prospects by the reason they linked, then write one template per group.

### What 12 million outreach emails tell us

The [Backlinko and Pitchbox email outreach study](https://backlinko.com/email-outreach-study) analyzed 12 million emails. Only 8.5% got any reply, so 91.5% were ignored. Link building, guest post and roundup pitches did better than average.

| Finding | Effect on replies |
|---|---|
| Personalized email body | 32.7% more replies |
| Personalized subject line | 30.5% more replies |
| One extra follow up | 65.8% more replies |
| Emailing several contacts at the same organization | 93% more replies than one contact |
| Subject line of 36 to 50 characters | Best performing length |
| Weekdays vs weekends | Weekdays did 23.3% better |

![Outreach email statistics: 8.5% reply rate, 65.8% more replies from one follow up, 32.7% from a personalized body, 93% from emailing several contacts](/images/infographics/ig-broken-link-building-2.webp)

### Broken link building email template

Keep it short, name the exact page and the exact dead link, and make the fix easy. SEJ suggests a plain subject line. Here is a template for a deep linker, built from the Ahrefs and Semrush advice. Change every bracket before you send it.

```text
Subject: Broken link on your [topic] guide

Hi [first name],

I was reading your post "[their article title]" and found that the link
to [dead page name] in the [section name] section goes to a 404 page.
I have attached a screenshot so you can see where it is.

You linked to it for [the specific point they cited]. We published a
guide that covers the same point with [what is better: current data,
a template, a clearer chart]: [your URL]

If it fits, it could be a quick swap for the dead link. Either way,
thanks for a useful post.

[Your name]
[Your role, site]
```

For general linkers, use one shorter template that lists two or three ways your page is better than the old one. Backlinko also suggests mentioning every broken link you found on their page, not only the one you want replaced, so your email reads as help first.

## Step 5: Follow up, track and scale

A quiet inbox is not a no. Semrush suggests following up if nothing changes after three working days, and the outreach study found one follow up lifted replies by 65.8%. Keep it to one or two lines and stay polite; Backlinko warns against being pushy.

Keep a simple log with these columns: prospect URL, contact, reason segment, date sent, follow up date, reply and result. After a few campaigns you will see which niches reply, which templates work and which dead pages were worth the effort.

### Broken link building checklist

- [ ] The dead page returns a 404 or similar error and has links from relevant, live sites.
- [ ] Links are filtered to dofollow, non subdomain sites with real traffic.
- [ ] You checked the archived copy and listed the reasons people linked.
- [ ] The dead page was not built on original research you cannot repeat.
- [ ] Your replacement matches the original intent and is clearly better.
- [ ] Every statistic on your page is current and links to its source.
- [ ] Prospects are grouped by link reason, with one template per group.
- [ ] Each email names the exact page, the dead link and your replacement.
- [ ] You are emailing a named person, not info@ or sales@.
- [ ] One follow up is scheduled for about three working days later.
- [ ] No payment or link exchange is offered for the swap.

## Common broken link building mistakes

1. **Sending a generic template.** Name the exact broken link and the page it sits on every time. Personalized bodies got 32.7% more replies in the outreach study.
2. **Pitching a loose match.** If your page only partly overlaps the dead one, the owner has no reason to switch. Backlinko says a very close replacement converts far better.
3. **Offering a weaker page.** A thinner or older replacement gives the owner nothing. Use the four improvements from Step 3.
4. **Skipping the archive.** Without the archived copy you are guessing what readers expected when they clicked.
5. **Ignoring link quality.** Chasing every link wastes time. Filter as in Step 2 first.
6. **Pitching dead or abandoned sites.** Nobody is there to update the link.
7. **Never following up.** One polite follow up lifted replies by 65.8%.
8. **Paying for the swap.** Under Google's spam policies a paid link that passes ranking credit is link spam.

### Fix broken links on your own site too

The same idea works in reverse. Semrush suggests starting with your own broken backlinks: pages on your site that others link to but that now return errors. Google's [404 errors help page](https://support.google.com/webmasters/answer/2445990?hl=en) says 404s do not harm indexing or ranking, but "if the content has moved, add a redirect". It also warns against redirecting deleted pages to the homepage, which creates soft 404s.

So if a page with backlinks moved, redirect it to its new URL and you keep those links working. Our guide to [HTTP status codes for SEO](/http-status-codes-for-seo-explained/) explains when to use 301, 404 and 410.

There is a 2026 twist as well. In February, the Internet Archive and Automattic released the Wayback Machine Link Fixer, a WordPress plugin that checks outbound links in your posts and sends readers to an archived copy when a linked page goes offline. It scans every three days by default. Sites that use it may show fewer visible 404s, so always open the link yourself before you pitch.

## Key terms

| Term | Meaning |
|---|---|
| Broken link | A link that points to a page returning an error, usually 404 |
| 404 error | The status code a server returns when a page does not exist |
| Referring domain | A unique website that links to a page |
| Link equity | The ranking value a link passes from one page to another |
| Resource page | A page built to list and link to helpful content on a topic |
| Anchor text | The clickable words of a link |
| Link rot | Links on the web going dead over time |

## FAQ about broken link building

### What is broken link building in SEO?

It is a way to earn backlinks by finding dead pages that other sites still link to, publishing a better page on the same topic and asking those sites to replace the broken link with yours. The site owner fixes a dead link and you gain a relevant backlink.

### Is broken link building still effective in 2026?

Yes, but it is slower than it used to be. Pages keep going offline, so new opportunities appear all the time. Webmasters get many of these emails, though, so generic templates convert poorly. SEJ suggests working on it monthly and expecting results over 4 to 12 months.

### Is broken link building white hat?

Yes, when you offer a genuine fix and a relevant page. Google's spam policies count paid links, excessive link exchanges and automated link creation as link spam, so never pay for the swap or offer a link in return.

### How do I find broken link building opportunities for free?

Use search operators such as `KEYWORD intitle:resources inurl:links.html` to find resource pages, then scan them with the free Check My Links extension or the Ahrefs SEO Toolbar. The Wikipedia search `site:wikipedia.org "KEYWORD" intext:"dead link"` also surfaces dead pages, and the Wayback Machine shows what they contained.

### What should a broken link building email say?

Name the article and the exact dead link, say briefly what your replacement covers and why it is better, include your URL and keep the tone polite. A screenshot of the broken link helps. Send it to a named person and follow up once after about three working days.

### How long does a broken link building campaign take?

Finding prospects and building a replacement page can take days to a few weeks, depending on the topic. Replies arrive slowly, and SEJ's guide puts the timeframe for results at 4 to 12 months for an ongoing monthly effort.

### Do I need Ahrefs or Semrush for broken link building?

No. Free tools cover single pages: Check My Links, the Ahrefs SEO Toolbar, Google search operators and the Wayback Machine. Paid tools mainly save time when you want to scan whole competitor domains or topics and check referring domains in bulk.
