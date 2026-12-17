---
title: "Google Favorites Replaces Preferred Sources and Follows"
slug: "google-favorites-preferred-sources"
date: "2026-12-02T06:39:00+05:30"
updated: "2026-12-17T12:45:00+05:30"
author: "santajigade"
categories: ["seo", "on-page-seo"]
primaryCategory: "on-page-seo"
tags: ["Google Favorites", "Preferred Sources", "Google Discover", "Top Stories", "AI Mode", "publishers"]
description: "Google Favorites merges Preferred Sources in Search and Discover follows into one feature. What changes for publishers and how to add the new button."
focusKeyword: "google favorites"
takeaways:
  - "On December 1, 2026, Google combined Preferred Sources in Search and Follows in Discover into one feature called Favorites."
  - "Existing Preferred Sources picks and Discover follows become Favorites automatically."
  - "A favorited site can show a Favorite badge in Top Stories and is more likely to appear as a supporting link in AI Mode and AI Overviews."
  - "Google says Preferred Sources use grew more than 7x this year and people are 2x more likely to click those sites."
  - "Existing JavaScript buttons switch to the Add to favorites label on their own; custom images and deeplinks with Preferred Sources wording need updating."
image: "/images/covers/google-favorites-preferred-sources.webp"
imageAlt: "Google Favorites feature combining Preferred Sources and Discover follows"
format: "md"
---

Google Favorites is now the one way for people to pick the sites they want to see more of in Google Search and Discover. Google announced it on December 1, 2026 in [Build your audience and measure performance with new Search updates](https://blog.google/products-and-platforms/products/search/discovery-updates-insights/), a post by Mrinalini Loew, General Manager of the Google Search Ecosystem. It combines "Preferred Sources in Search and Follows in Discover into one simple feature."

Nobody has to start over. Google says existing selections "will automatically become Favorites," so a reader who picked your site as a preferred source or followed you in Discover is already counted. For publishers, the real change is that one reader action now reaches Top Stories, AI features in Search and Discover at once.

![Google Favorites before and after: Preferred Sources in Search and Follows in Discover now merge into one Favorites feature that works across Top Stories, AI Mode, AI Overviews and Discover](/images/infographics/ig-google-favorites-preferred-sources-1.webp)

## Two features that did nearly the same job

Before December 1, a reader who liked your site had two separate ways to say so. Preferred Sources lived in Search: people marked sites they wanted to see more of in Top Stories. Follows lived in Discover: people followed a publisher or creator inside the Discover feed.

Each choice stayed on its own surface. A reader could prefer you in Search without following you in Discover, and the reverse. Publishers who promoted Preferred Sources were asking for one signal in one place.

## Google Favorites vs Preferred Sources, side by side

Favorites keeps what both features did and joins them. Here is how the old setup compares with the new one.

| | Preferred Sources | Follows | Google Favorites |
|---|---|---|---|
| Lived in | Search | Discover | Search and Discover |
| Where the choice counted | Top Stories | The Discover feed | Top Stories, AI features in Search and Discover |
| Existing selections | Become Favorites automatically | Become Favorites automatically | Includes both |
| Wording on publisher buttons | "Preferred Sources" | Not covered in Google's post | "Add to favorites" |

Google also shared two numbers. Use of Preferred Sources "has grown more than 7x this year," and people are "2x more likely to click through to these sites." Those are figures for the old feature, not results for Favorites yet.

<figure class="src-visual"><img src="/images/charts/chart-google-favorites-preferred-sources-1.webp" alt="Bar chart of Google figures: Preferred Sources use grew more than 7x this year and people are 2x more likely to click these sites"><figcaption>Chart: Brandella Journal, data from <a href="https://blog.google/products-and-platforms/products/search/discovery-updates-insights" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

## Where a favorite counts now

Google's publisher guide, [Help your readers find your site through favorites in Google Search](https://developers.google.com/search/docs/appearance/favorites), spells out the effect. In Top Stories, a favorited site gets a "Favorite" badge. In AI Mode and AI Overviews, it is "more likely to appear as a supporting link, highlighted with a 'Favorite' badge." More likely is not always, so favorites help your odds of being cited without promising it. Our post on [how Google AI Mode decides which websites to cite](/how-google-ai-mode-decides-cite-websites/) covers the other factors.

Favorites in Top Stories work globally in every language Google Search supports. In AI Mode and AI Overviews they work wherever those features exist, but only if your site is included in the Search generative AI features data in Search Console, which we covered in our post on [Search Console AI click data](/search-console-ai-click-data/).

Only domain level and subdomain level sites can be favorited. Google's example: `https://www.example.com/` and `https://code.example.com/` are eligible, but `https://www.example.com/blog` is not. If your publication lives in a subfolder of a bigger brand site, readers will be favoriting the whole domain.

## The Favorites button after Google's December 4 update

Google's guide was last updated on December 4, 2026, two days after we first covered it, and the button code now uses a new attribute. All three options are optional; the guide says "It's not required to do them to appear as a favorite."

1. The standard JavaScript button, which Google recommends. Add the `publisher.js` script from `https://news.google.com/swg/js/v1/` and a `div` with the new `google-favorites-btn` attribute. You can set `data-theme` (for example dark) and `data-lang` to force a language.
2. Advanced JavaScript with your own design: import `preferredSource` from `publisher.mjs`, call `preferredSource.init()` and then `preferredSource.addPreferredSource()` when a reader clicks your own button.
3. A deeplink with no JavaScript: link to `https://www.google.com/preferences/favorites?q=example.com`, replacing the domain with yours, as a text or image link.

If you already added the button with the older `google-add-preferred-source-btn` attribute, the updated guide says it keeps working and shows the new "Add to favorites" label automatically, so no code change is needed. Custom work is different. Google says: "If you have a custom design asset or deeplink implementation with 'Preferred Sources' branding, update your implementation to use the 'Add to favorites' text."

The same December 1 announcement also confirmed that Search profiles are rolling out worldwide, which we follow in our [Google Search profiles timeline](/google-search-profiles-global-rollout/). Google's Search Central post [How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation), published the same day, repeats the Favorites figures and says the SEO guidance Google has given over the years still applies to AI Overviews and AI Mode.

## What to update on your site

![Google Favorites checklist for publishers: check eligibility, replace Preferred Sources wording, add the button or deeplink, claim your Search profile and watch Search Console](/images/infographics/ig-google-favorites-preferred-sources-2.webp)

Start by checking your domain in the favorites tool at `google.com/preferences/favorites`. Then search your templates, newsletters, image buttons and social bios for "Preferred Sources" and change the visible wording to "Add to favorites". A standard script button needs nothing; a custom one does.

If you have no button yet, the standard JavaScript button on article pages is the least work, and the deeplink suits newsletters and social posts. Confirm your site appears in the Search Console generative AI reports, because that decides whether favorites count in AI features, and claim your Search profile if you are eligible. None of this replaces useful, people first content, and our guide to [E-E-A-T](/eeat-experience-expertise-authority-trust/) covers the trust signals Google looks for.

## FAQ about Google Favorites

### Do I lose readers who added my site as a Preferred Source?

No. Google says existing Preferred Sources selections and Discover follows automatically become Favorites.

### Do I have to change my existing Preferred Sources button code?

Not if you use Google's standard script with the `google-add-preferred-source-btn` attribute. Google's updated guide says it keeps working and shows the new label. Custom images and deeplinks with Preferred Sources wording should be changed by hand.
