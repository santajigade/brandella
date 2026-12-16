---
title: "Meta Commercial Terms Paused: What It Means for Your Website"
slug: "meta-commercial-terms-paused-crawling"
date: "2026-11-11T17:55:00+05:30"
author: "santajigade"
categories: ["social"]
primaryCategory: "social"
tags: ["Meta", "Meta Business", "web crawlers", "robots.txt", "publishers"]
description: "Meta commercial terms due November 20 are paused with no new date. What the terms would have allowed, which Meta crawlers exist and what to check now."
focusKeyword: "meta commercial terms"
takeaways:
  - "Meta paused its updated commercial terms, which were due on November 20, 2026, and has not given a new date."
  - "The pause covers the Commercial Terms, Product Catalog Terms, Self-Serve Ad Terms and Ad Creative Generative AI Terms, and existing terms remain in effect."
  - "Nieman Lab reported the proposed version would have let Meta scrape websites connected to Meta Business account users."
  - "Meta lists five crawlers, and blocking FacebookExternalHit can break link previews while blocking Meta-ExternalAgent concerns AI training."
  - "On November 18, Meta set out a three phase consultation, with further engagement in early 2027 and notice to account holders before new terms apply."
image: "/images/covers/meta-commercial-terms-paused-crawling.webp"
imageAlt: "Meta commercial terms update paused"
updated: "2026-12-16T12:43:00+05:30"
format: "md"
---

The updated Meta commercial terms that were due to take effect on November 20, 2026, are paused, and Meta has not given a new date. According to [Nieman Lab's November 5 report](https://www.niemanlab.org/?p=254971), Meta's Business Help Center now says the changes "are now paused and will not take effect on November 20, 2026," and that "our existing terms remain in effect."

The pause covers four documents: the [Meta Commercial Terms](https://www.facebook.com/legal/commercial_terms), the Product Catalog Terms, the [Self-Serve Ad Terms](https://www.facebook.com/legal/self_service_ads_terms) and the Ad Creative Generative AI Terms. Nieman Lab reported that the proposed version would have let Meta scrape websites connected to Meta Business account users. If you run ads on Facebook or Instagram, sell through a product catalog, or link a website to a Meta Business account, nothing changes for now. But a pause is not a cancellation.

![Timeline of the paused Meta commercial terms update, October to November 2026](/images/infographics/ig-meta-commercial-terms-paused-crawling-1.webp)

## How the Meta commercial terms fight unfolded

The terms went from proposal to pause in about three weeks, and then Meta set out how it plans to try again. The dates below come from Nieman Lab's reporting and Meta's own posts.

### October 15 to 23: the proposal draws fire

On October 15, Nieman Lab reported that the proposed terms would allow scraping of news sites. A day later, on October 16, Meta removed the word "train" and limited the use of scraped content to ads and business products. On October 23, it moved the effective date from October 30 to November 20.

### Late October: regulators and senators step in

Meta pledged to consult publishers, and two US senators asked it to withdraw the terms. Nieman Lab also reported that courts in Norway and Brazil issued preliminary injunctions against the terms, and that the UK Competition and Markets Authority opened a formal investigation.

On October 28, Meta's VP of communications Andy Stone said on X that the company does "not plan to make policy changes without a full consultation with industry groups and leaders."

<figure class="src-visual"><blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/andymstone/status/2115470598809735602"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script><figcaption>Post: <a href="https://x.com/andymstone/status/2115470598809735602" rel="nofollow noopener" target="_blank">Andy Stone, Meta, on X</a></figcaption></figure>

### November 5 to 10: the pause

On November 5, Meta paused the terms indefinitely and removed the preview page for the proposed version. A Meta spokesperson told Nieman Lab: "We're pausing the changes as we continue to engage with stakeholders and take our time to get this right." [Search Engine Journal covered the pause on November 10](https://www.searchenginejournal.com/meta-pauses-updated-business-ad-terms/596493/) and noted that no new effective date has been set, so advertisers have nothing new to accept right now.

### November 18: Meta sets out a consultation plan

On November 18, Meta published [its approach to updating the commercial terms](https://about.fb.com/news/2026/11/our-approach-to-updating-our-commercial-terms-of-service/). It describes three phases: listening to stakeholder concerns over "the next few months", gathering feedback "with the goal of revising the terms", and then, "in early 2027", further engagement with news publishers, other stakeholders and regulators. Meta says it will notify account holders before new terms take effect, and that it "follows the industry standard robots.txt mechanism." The post gives no effective date.

## Which Meta crawlers can visit your site today

The terms debate is about permission, but Meta's published bots already crawl the web. Meta's [web crawler documentation](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) lists five user agents:

- **FacebookExternalHit** fetches shared links to build the title, description and thumbnail preview on Facebook, Instagram and Messenger.
- **Meta-WebIndexer** crawls to improve Meta AI search results and help Meta AI cite and link to content.
- **Meta-ExternalAds** crawls to improve advertising and other business products.
- **Meta-ExternalAgent** crawls to train foundation AI models or improve products by indexing content.
- **Meta-ExternalFetcher** fetches single links when a user asks for them, and Meta says it may bypass robots.txt.

Meta also says FacebookExternalHit may ignore robots.txt for security or integrity checks, and that robots.txt changes can take up to 24 hours to apply because crawlers cache the file.

![Five checks for your website and Meta Business account while the terms are paused](/images/infographics/ig-meta-commercial-terms-paused-crawling-2.webp)

Our suggestions, which are not official Meta guidance (for legal questions about the terms, speak to your own adviser): start with your server logs and search for the five user agents above, so you know which ones already visit and how often. Then decide crawler by crawler. Blocking FacebookExternalHit can break link previews on Facebook and Instagram, which hurts social traffic, while blocking Meta-ExternalAgent is a separate choice about AI training. Our [robots.txt guide](/robots-txt-complete-guide/) shows how user agent groups work.

Use exact rules. Meta's documentation shows the format, for example a `User-agent: meta-externalagent` group with `Disallow: /`. Test the file after any change and allow for the 24 hour cache. Finally, list which websites, catalogs and pixels are connected to your Business account, since the proposed terms were tied to sites linked to Meta Business accounts.

## What to expect from the next version

Platforms now ask for content access through business and ad terms, not only through robots.txt. That moves the decision from your developer to whoever clicks accept in an ad account, so marketing and web teams need to talk before the next draft arrives.

Going by Meta's own plan, that draft is unlikely before its early 2027 round of engagement, and account holders should get notice and a review period first. When it lands, compare it with the paused version before you accept, especially anything about crawling or AI use. Until then, keep your current terms, crawler rules and account links documented.

For the same question on other platforms, see our explainer on the [Google AI search opt out](/google-ai-search-opt-out/) and [llms.txt explained](/llms-txt-explained/), which looks at another file sites are adding for AI systems.
