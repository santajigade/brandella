---
title: "Google SerpApi Lawsuit Dropped: What It Means for SEO Tools"
slug: "google-serpapi-lawsuit-dropped"
date: "2026-12-19T06:46:00+05:30"
author: "santajigade"
categories: ["seo", "seo-tools"]
primaryCategory: "seo-tools"
tags: ["Google Search", "SerpApi", "rank tracking", "SERP data", "scraping"]
description: "The Google SerpApi lawsuit ended December 17 after two court losses. What the dismissal settles, what it leaves open, and what SEO tool users should check."
focusKeyword: "google serpapi lawsuit"
takeaways:
  - "Google filed a notice of voluntary dismissal on December 17, 2026, ending its DMCA lawsuit against SerpApi without prejudice, 363 days after filing."
  - "The court had already granted SerpApi's motions to dismiss in July and November 2026."
  - "Google says it is keeping its legal options open, so the legality of scraping search results is still unsettled."
  - "Since December 16, signed out desktop searchers reportedly see only about 30 organic positions before a sign-in prompt, which affects rank trackers more than the lawsuit did."
image: "/images/covers/google-serpapi-lawsuit-dropped.webp"
imageAlt: "Google drops its lawsuit against search results scraper SerpApi"
format: "md"
---

Google has walked away from the Google SerpApi lawsuit. On December 17, 2026, it filed a notice of voluntary dismissal in the U.S. District Court for the Northern District of California, dropping every claim in its second amended complaint against the search results API company. Google gave no reason, [Search Engine Land reports](https://searchengineland.com/google-drops-lawsuit-against-serpapi-504645).

The case mattered well beyond one company. Many rank trackers, competitor research tools and AI visibility monitors depend on automated access to Google's results, either directly or through providers like SerpApi. A win for Google could have made that access legally risky. The dismissal removes that threat for now, but it settles nothing about the law.

## How the Google SerpApi lawsuit fell apart

Google sued on December 19, 2025. Its claims were under the Digital Millennium Copyright Act: it alleged that SerpApi got around "SearchGuard", Google's anti-scraping technology, to collect and resell search results. Here is how it went from there, based on the court timeline reported by Search Engine Land, [Search Engine Roundtable](https://www.seroundtable.com/google-drops-lawsuit-against-serpapi-42792.html) and [SerpApi itself](https://serpapi.com/blog/google-v-serpapi-google-drops-its-lawsuit/).

<figure class="src-visual"><img src="/images/charts/chart-google-serpapi-lawsuit-dropped-1.webp" alt="Timeline chart of the Google v SerpApi case in days after the December 19, 2025 filing: motion to dismiss at 63 days, first dismissal at 213, second dismissal at 325, second amended complaint at 356, voluntary dismissal at 363"><figcaption>Chart: Brandella Journal, days counted from dates reported by <a href="https://searchengineland.com/google-drops-lawsuit-against-serpapi-504645" rel="nofollow noopener" target="_blank">Search Engine Land</a> and <a href="https://serpapi.com/blog/google-v-serpapi-google-drops-its-lawsuit/" rel="nofollow noopener" target="_blank">SerpApi</a></figcaption></figure>

### February 20, 2026: SerpApi asks for dismissal

SerpApi's position was that DMCA claims fail where the search results contain no copyrighted content. It moved to dismiss two months after the suit was filed.

### July 20, 2026: first loss for Google

The court granted the motion. According to Search Engine Land, the parts of the case about search results without copyrighted content were dismissed permanently. Google was allowed to revise its claims about copyrighted content.

### November 9, 2026: second loss

Google amended its complaint, and the court granted SerpApi's second motion to dismiss, finding the new allegations still fell short.

### December 10 and 17, 2026: one more try, then a walk away

On December 10, the last day the court allowed according to SerpApi, Google filed a second amended complaint. This time it named Getty Images and Musixmatch as licensing partners and expanded its claims about copyrighted content. SerpApi's response was due on January 11, 2027. Seven days later Google dropped the case.

## What each side said

Search Engine Roundtable quotes the filing: "Plaintiff Google hereby voluntarily dismisses this action, including all claims asserted in the Second Amended Complaint." The dismissal is without prejudice, which means Google can bring the same claims again. [RuntimeWire reports](https://runtimewire.com/article/google-drops-serpapi-lawsuit-a-week-after-amending-its-complaint) that the notice was signed by David H. Kramer of Wilson Sonsini, Google's outside counsel. SerpApi sums up the case as 363 days, three complaints and two dismissals.

A Google spokesperson told Search Engine Land and Search Engine Roundtable: "We remain committed to protecting our services and partners from unauthorized access. We are keeping our legal options open as other similar cases continue to move forward in this area."

SerpApi's CEO Julien Khaleghy was blunter. "Google filed this lawsuit to intimidate a smaller competitor, and when it came time to defend its claims, it walked away," he said. "Its voluntary dismissal is an admission that the case never had merit." He added that "SerpApi sells structured access to the same webpages that anyone with a browser can read."

## Does this make scraping Google results legal?

No. A voluntary dismissal is not a ruling on the merits, and Google's statement points to "other similar cases" that are still moving. Search Engine Land also notes the case ended without answering a central question in the final complaint: whether copyright owners had authorised Google to use SearchGuard to protect their content in search results.

What the case did show is that a DMCA claim over plain search results had a hard time in this court. The July ruling permanently removed claims about results with no copyrighted content. That is useful context, but it is one district court and one set of facts, and this is not legal advice. The reporting describes only DMCA claims, so other legal routes, such as contract claims over terms of service, were never part of this case.

## The sign-in wall is the bigger problem for rank data

For SEO teams, the court case was always slower than Google's technical changes. SerpApi lists the ones that have already hit data collection: from January 2025 Google required JavaScript to load results, and in September 2025 it stopped honouring the parameter that returned 100 results on one page. Since September 2026, SerpApi says, rank tracking companies have reported pages that look normal but list the wrong websites. Nozzle, which analysed 27.5 million results pages, calls them "poisoned". SerpApi says Google has not commented on that.

The newest change landed a day before the dismissal. Since December 16, 2026, SerpApi says, Google asks signed out desktop users to sign in before showing anything past the third page, which leaves about 30 organic positions per keyword. Search Engine Roundtable's weekly recap also reports Google forcing sign-in after page three, and calls the impact on SEO tools obvious. We first covered the wall when it showed up on page one in November, in our report on the [Google sign-in wall and rank trackers](/google-sign-in-wall-rank-trackers/).

Google lost in court but keeps tightening access in the product. Rankings beyond position 30 may now be patchy or missing in third party tools.

## Checks for teams that rely on rank data

Our suggestions, based on the changes above:

- Ask your rank tracking vendor how it handles the page three sign-in prompt and whether it now reports positions past 30. Get the answer in writing.
- Flag keywords where you rank between 31 and 100. Treat sudden "lost" rankings there since December 16 as a possible data gap, not a ranking drop.
- Use Search Console as the reference for your own site. It does not depend on scraping, and the [Search Console API now includes generative AI data](/search-console-api-generative-ai-data/) too.
- Annotate December 16 and 17 in dashboards, next to the end of the [December 2026 core update](/december-2026-core-update-complete/), so later reports do not blame the update for a tooling change.
- If you run your own scripts, such as a [simple rank tracker in Python](/simple-rank-tracker-python/), check them against Google's terms and expect more blocks, not fewer. The dismissal does not change Google's terms.
