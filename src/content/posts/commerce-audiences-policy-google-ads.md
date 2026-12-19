---
title: "Commerce Audiences Policy: Google Ads Rules From Jan 18"
slug: "commerce-audiences-policy-google-ads"
date: "2026-12-19T17:45:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "commerce media", "retail media", "Display & Video 360", "advertising policy"]
description: "Google's Commerce Audiences policy becomes a standalone Google Ads and DV360 rule on January 18, 2027. What it requires and what brands should check."
focusKeyword: "commerce audiences policy"
takeaways:
  - "From January 18, 2027, Google's Commerce Audiences policy is a standalone policy for Google Ads and Display & Video 360."
  - "Ads on Google's own inventory that use a retailer's shared audience must send users to that retailer's domains."
  - "Google says current participants should not need to change active campaigns, but asks them to read the full policy before January 18."
  - "Commerce Audiences are not available in the EEA, Switzerland or the UK, which matters for brands selling through Altex in Romania."
image: "/images/covers/commerce-audiences-policy-google-ads.webp"
imageAlt: "Google Ads Commerce Audiences policy from January 18, 2027"
format: "md"
---

Google will turn its Commerce Audiences policy into a standalone advertising policy for Google Ads and Display & Video 360 on January 18, 2027. The [policy update notice](https://support.google.com/adspolicy/answer/19048431?hl=en), posted on December 18, 2026, covers ads that use audience segments a retailer or marketplace shares with the brands selling through it.

The core rule is short. Every ad on Google's own inventory that uses one of these commerce audiences has to send people to that commerce partner's domains. Google also says the policy "clarifies eligibility for new advertisers that sell through commerce partners."

For most brands already in the program this is paperwork, not a new restriction. [Search Engine Land describes it](https://searchengineland.com/google-to-introduce-standalone-commerce-audiences-advertising-policy-504698) as Google "formalizing existing program requirements." A written policy can be enforced like any other, though, so read the wording.

## What the Commerce Audiences policy says

On January 18, Google "will update its policy for use of Commerce Audiences on Google's owned and operated properties." The sentence that matters most follows: "All ads served on Google's owned and operated inventory using commerce audiences must direct users to that commerce partner's domains."

Google speaks directly to advertisers already running these campaigns: "we do not expect you to need to change your active campaigns, though please review the full policy before January 18, 2027 to confirm ongoing compliance." The notice also repeats a regional limit: "Commerce Audiences are not available in the European Economic Area (EEA), Switzerland, and the United Kingdom."

January 18 is also when Shopping campaigns in portfolio bid strategies start inheriting Smart Bidding Exploration, which we covered in [our piece on exploration reaching Shopping portfolios](/smart-bidding-exploration-shopping-portfolios/). If you manage retail accounts, put both changes on the same calendar entry.

## How do shared commerce audiences work?

Google's help page on [commerce audience sharing](https://support.google.com/google-ads/answer/16966242) explains the mechanics. Commerce partners such as retailers or marketplaces can "share first-party data segments with their advertising partners, such as brands or sellers." The policy turns one line from that page into a formal rule: a campaign using a partner's audience "can only direct traffic back to the commerce partner's website."

### The link comes first

Nothing can be shared until the brand's Google Ads account is linked to the retailer's Google Merchant Center account and its advertising data sharing account. Both links are checked in Data Manager, under Tools and "Connected Products." Accepting a data sharing link creates new conversion actions, such as purchases reported by the partner. It does not give the retailer direct access to the brand's account.

If the retailer uses Customer Match to build a segment, both accounts have to meet Google's Customer Match criteria. The segment also has to exist in the retailer's data sharing account, and it can only go to brands with an active link.

### Sharing and using a segment

The retailer opens Audience Manager, selects segments, clicks "Share with partners" and picks the brands. Those segments then show a "Shared" badge. On the brand side, you select the shared segment in Audience Manager, click "Add to" and choose campaigns.

Brands can layer their own first-party lists on top. Google's guidance is that "all campaigns using a shared audience must direct back to the approved domain." If your team usually thinks in terms of signals rather than hard targeting, our explainer on [Google Ads audience signals](/google-ads-audience-signals-explained/) covers how the two differ.

Each side sees different data from the same campaigns.

![What the commerce partner and the advertising partner each see when audiences are shared in Google Ads](/images/infographics/ig-commerce-audiences-policy-google-ads-1.webp)

## Where can brands use Commerce Audiences?

Only eligible commerce media network campaigns can use shared audiences, and only with partners Google has approved. Google's [list of participating commerce partners](https://support.google.com/google-ads/answer/18761515) currently names ten retailers and marketplaces. The chart below counts them by market.

<figure class="src-visual"><img src="/images/charts/chart-commerce-audiences-policy-google-ads-1.webp" alt="Bar chart of the ten live Google Ads commerce partners by market, led by India with four"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/google-ads/answer/18761515" rel="nofollow noopener" target="_blank">Google Ads Help</a></figcaption></figure>

India leads with Blinkit, Instamart, Myntra and Zepto. Brazil has Drogasil and Droga Raia, and Noon (United Arab Emirates), PCHome (Taiwan) and Shopee (Southeast Asia) complete most of the list.

Altex is the exception. It is listed for Romania, which is in the EEA, and the policy notice says Commerce Audiences are not available there. Going by the two Google pages, a brand selling through Altex can be part of Google's commerce media program but should not plan on shared audiences from that partner. Check with your Google rep before you build a plan that relies on them.

Retailers on the list already have a reporting view of their brand partners. Our breakdown of [commerce media reporting in Google Ads](/google-ads-commerce-media-reporting/) explains what that screen shows, and why brands should match their own numbers to it.

## What the notice leaves open

The notice points advertisers to the full policy, but it does not spell out every detail. These points are not covered in the material Google published with the update:

- How violations will be enforced, and whether a warning period comes before suspensions.
- What the new eligibility rules for advertisers selling through commerce partners actually require.
- Whether subdomains, apps or shortened links count as the partner's domain.
- Whether DV360 buys outside Google's own inventory follow different rules, since the notice talks about Google's owned and operated properties.

Until Google says more, treat each of these as unknown. Shared retailer segments are first-party data, so the wider rules in our explainer on [first party data and privacy](/data-privacy-and-first-party-data/) still apply to how you handle them.

## Our advice before January 18

This is our recommendation, not Google's guidance. Start with an audit of final URLs. Open every campaign that uses a shared commerce audience and check that every ad, sitelink and final URL points to the partner's domain. A campaign that mixes a partner's segment with ads pointing to your own direct to consumer store is the clearest risk once the rule is formal.

Next, look at automation. [Relevant Audience reports](https://www.relevantaudience.com/google-ads-en/google-commerce-audiences-policy-january-2027/) that Google's commerce media setup guide asks brands to keep Final URL expansion off for these campaigns. If anyone switched it on during testing, turn it off, because a system choosing landing pages on your own site would break the domain rule.

Agencies should keep commerce campaigns separate from a brand's regular campaigns, with clear names, so a reviewer can see which audiences sit where. If you run accounts in Europe or the UK, remove any plans that depend on shared retailer audiences there.

Finally, read the full policy before the date and note any eligibility wording that applies to new sellers. If you sell health products through a marketplace, Google's [January 2027 healthcare policy changes](/google-ads-healthcare-policy-january-2027/) arrive in the same month, so review both together.
