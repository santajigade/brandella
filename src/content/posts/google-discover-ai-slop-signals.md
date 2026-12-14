---
title: "Google Discover AI Slop Signals Now Filter Weak Content"
slug: "google-discover-ai-slop-signals"
date: "2026-12-06T20:00:00+05:30"
updated: "2026-12-14T12:50:00+05:30"
author: "santajigade"
categories: ["seo", "on-page-seo"]
primaryCategory: "on-page-seo"
tags: ["Google Discover", "AI content", "E-E-A-T", "Search Central Live", "Content quality"]
description: "Google Discover AI slop signals from Search now filter low quality AI content, Google showed at Search Central Live Zurich. What publishers should check."
focusKeyword: "google discover ai slop"
takeaways:
  - "Slides at Search Central Live Zurich on December 4 said Discover is aligned to Search signals that target AI slop."
  - "A slide said user feedback reports and negative card interactions fell substantially after the change, with no figures given."
  - "An eligibility gate slide showed content failing policy or a quality and E-E-A-T check is filtered before it can reach Discover."
  - "Google's Discover documentation still asks for large images at least 1200 px wide and warns against clickbait."
image: "/images/covers/google-discover-ai-slop-signals.webp"
imageAlt: "Google Discover AI slop signals from Search"
format: "md"
---

Google Discover AI slop is now handled by the same signals Google uses in Search. At Search Central Live in Zurich on December 4, a slide said Discover is "aligned to Search signals that precisely target AI slop," according to [Search Engine Journal's report](https://www.searchenginejournal.com/google-brings-search-ai-slop-signals-to-discover/600238/), which was based on slide photos that attendees posted on X.

The presenter was not named in the coverage, and Google has not published a blog post about it. So the answers below separate what the event slides showed from what Google has put in writing.

![Google Discover AI slop signals shown at Search Central Live Zurich](/images/infographics/ig-google-discover-ai-slop-signals-1.webp)

## What did Google say about Google Discover AI slop in Zurich?

One slide set out the problem: "Spammers use generative AI to scale production of 'AI Slop,' harming user trust in the Discover experience." Google's answer was to bring the Search signals that already target this kind of content into Discover.

Google also said it worked. Per the report, a slide said user feedback reports and negative card interactions "decreased substantially" after the change. No figure or date came with it, so we can't say how big the drop was or when the change went live.

The slide publishers should study is the "Eligibility Gate." It showed content that violates policy, or fails a "Quality, EEAT" check, being filtered out before it can appear in Discover at all. Another slide tied small thumbnails to lower click-through rates.

Search Central Live is Google's event series for site owners, listed on the [Google Search Central events page](https://developers.google.com/search/events).

## Why does a quality gate matter more in Discover than in Search?

Discover has no query and no search intent. Google picks what to show, so a filter at the gate decides whether a story gets any Discover traffic at all. Weak content doesn't sit lower in the feed; it never gets in.

Google already warns that this traffic is fragile. The [Get on Discover documentation](https://developers.google.com/search/docs/appearance/google-discover) says "Traffic from Discover is less predictable or dependable when compared to keyword-driven search visits," and tells publishers to treat it as "supplemental to your keyword-driven search traffic." A gate that keeps whole stories out is one more reason to plan that way.

Search Engine Journal noted that the public documentation does not describe this gate or use the term E-E-A-T. The page does say Discover uses Search signals and points publishers to Google's guidance on helpful, reliable, people-first content. Our guide to [E-E-A-T and how experience, expertise, authority and trust affect SEO](/eeat-experience-expertise-authority-trust/) covers what those signals look like on a page.

## Is Google banning AI content in Discover?

No. The slides talk about filtering low quality AI slop made at scale, not about how an article was written.

Google's written [guidance on generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content), last updated December 1, 2026, draws the same line. Using generative AI tools to produce many pages without adding value for users may violate Google's spam policy on scaled content abuse. The same page asks publishers to fact check and review AI generated content before publishing, and that includes metadata such as title elements, meta descriptions, structured data and image alt text.

If you publish AI-assisted content at scale, read our notes on [Google's AI content guidelines](/google-ai-content-guidelines-2026/).

## What does Google already ask of Discover publishers?

The Discover page was last updated on December 1, 2026. It says content is eligible "if it is indexed by Google and meets Discover's content policies," and that no special tags or structured data are needed. Eligibility is "not a guarantee of appearing."

On images, Google asks for pictures "at least 1200 px wide," with "more than 300,000 total pixels" and a 16x9 aspect ratio, enabled by the max-image-preview:large setting. You can name a representative image with schema.org markup or og:image. The Zurich thumbnail slide points the same way: small images lose clicks.

On titles, the page tells publishers to avoid clickbait and to "use page titles and headlines that capture the essence of the content." It also asks for timely or insightful content and a good page experience.

None of this is new this month. Google's [February 2026 Discover core update](https://developers.google.com/search/blog/2026/02/discover-core-update), announced on February 5, set out to show more locally relevant content from sites based in the user's country, cut sensational content and clickbait, and show more in-depth, original and timely content from sites with expertise in a topic. It launched for English language users in the US, and Google said it would expand to all countries and languages in the months after. Because Discover now leans on Search quality signals as well, a site that lost ground in the [Google December 2026 core update](/google-december-2026-core-update/) may see Discover move too.

## What should publishers check first?

These are Brandella recommendations based on the slides and Google's Discover documentation.

![Steps for publishers to protect Google Discover traffic from AI slop filters](/images/infographics/ig-google-discover-ai-slop-signals-2.webp)

Start with the Discover performance report in Search Console. It shows impressions, clicks and CTR for content that appeared in Discover in the last 16 months, once you pass a minimum impressions threshold. Compare recent weeks with earlier months and list the pages that dropped out.

Then look hard at those pages. Were they thin, rewritten or mass produced with AI? Add what only you can: original reporting, your own data, named authors with real bios and first hand testing. Cut or merge low value pages that exist only to chase trends, because one weak section can drag down trust in the whole site.

Two technical fixes are quick. Use large, original images at least 1200 px wide with max-image-preview:large allowed, and rewrite headlines that overpromise, since Google's own Discover guidance calls out clickbait. Last, open Security and Manual actions in Search Console, where Google says Discover manual actions show up.

## Where Discover quality is heading

Google has not put the eligibility gate in writing. Until it does, the slides and the February core update point the same way: Discover wants original, expert, well illustrated stories and now filters the rest before they reach the feed.

The Discover documentation changed as recently as December 1, so it is worth checking again in the next few weeks. If Google adds the gate or the E-E-A-T wording there, it becomes a documented rule rather than a slide.
