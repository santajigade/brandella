---
title: "Amazon Ad Tag Adds aatSession First-Party Cookie"
slug: "amazon-ad-tag-aatsession-cookie"
date: "2026-11-16T08:00:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media-analytics"
tags: ["Amazon Ads", "Amazon Ad Tag", "first-party cookies", "conversion tracking", "consent"]
description: "The Amazon Ad Tag now sets a first-party aatSession cookie on North American advertiser sites. What it does, how consent works and how to turn it off."
focusKeyword: "amazon ad tag"
takeaways:
  - "Amazon's release notes, dated November 16, 2026, say the Amazon Ad Tag now sets a first-party aatSession cookie in North America."
  - "The cookie links a visitor's events for conversion measurement, and advertisers can turn it off with one line of code."
  - "Per PPC Land, the cookie lasts 30 days after the last page view and only works when consent signals allow it."
  - "Advertisers should update cookie policies and consent banners and decide whether to keep or disable the cookie."
image: "/images/covers/amazon-ad-tag-aatsession-cookie.webp"
imageAlt: "Amazon Ad Tag aatSession first-party cookie"
updated: "2026-12-10T12:45:00+05:30"
format: "md"
---

The Amazon Ad Tag now drops a new first-party cookie on advertiser websites. In its [Amazon Ads release notes](https://advertising.amazon.com/API/docs/en-us/release-notes/index#amazon-ad-tag-adds-a-first-party-session-identifier-cookie), in an entry dated November 16, 2026, Amazon says: "In North America, the Amazon Ad Tag now sets a first-party aatSession cookie". The note says the cookie links a visitor's events for conversion measurement, and that one line of code switches it off.

Nothing needs to be triggered. Sites that already run the tag get the cookie automatically, which turns this into a job for two teams: paid media gets better connected conversion data, and whoever owns privacy and the cookie banner gets a new cookie to list, explain and control.

![Amazon Ad Tag aatSession cookie at a glance](/images/infographics/ig-amazon-ad-tag-aatsession-cookie-1.webp)

## Inside the aatSession cookie

The release note links to the session identifier section of Amazon's [Ads Data Manager guide for the Amazon Ad Tag](https://advertising.amazon.com/API/docs/en-us/guides/ads-data-manager/data-sources/amazon-ad-tag/validate-and-share#session-identifier). The finer details below come from [PPC Land's review of that guide](https://ppc.land/amazon-ad-tag-adds-a-30-day-first-party-cookie-to-advertiser-websites/), which first spotted the entry on November 14.

The cookie is called aatSession and it is set on the advertiser's own domain, which is what makes it first-party. It holds a session identifier, and that identifier is what lets Amazon connect one visitor's events: a page view, an add to cart and a purchase can now be tied together more reliably. Because the cookie lives on your domain, it is less exposed to browser limits on third-party cookies. Our explainer on [first-party data and privacy](/data-privacy-and-first-party-data/) covers why advertisers are moving in this direction.

PPC Land adds three details from the guide. The cookie lasts 30 days after the visitor's last page view, and every new page view pushes that expiry out again. It applies in North America only, with no country list given. And it is set, read and sent only when consent signals allow it, whether those come through TCF, GPP or the Amazon Consent Signal.

That consent design is the good news. If your consent platform already passes TCF or GPP signals, or you use the Amazon Consent Signal, the cookie should follow the visitor's choice. Our guide to [Consent Mode v2 for website owners](/consent-mode-v2-explained-website-owners/) explains how consent signals flow into ad tags in general.

## The opt out line and how to test it

PPC Land reports that the guide gives this opt out line, which goes in the base code on every page, before the first event:

```js
amzn("disableAATSessionCookie", true);
```

Adding it deletes any existing aatSession cookie and stops new ones from being set. One detail is easy to miss: per PPC Land, passing `false` does not turn the cookie back on. To re enable it, you have to remove the line completely.

Placement is where this usually goes wrong. If you load the Amazon Ad Tag through Google Tag Manager, the line has to run before any event fires, otherwise the cookie may be set on the first hit. Our list of [common GTM mistakes that break tracking](/common-gtm-mistakes-tracking/) shows how firing order problems creep in.

![Checklist for the Amazon Ad Tag aatSession cookie](/images/infographics/ig-amazon-ad-tag-aatsession-cookie-2.webp)

Testing takes a few minutes per site. Start by listing every North American site that runs the tag, including landing pages an agency built for you, since those are the ones most often forgotten. Open each in a browser, accept consent, and look for aatSession in the developer tools cookie list. Then clear cookies, reject consent and load the page again. The cookie should not appear. If it does, the problem is in how your consent platform passes signals to the tag, not in the tag itself.

## Keep the Amazon Ad Tag cookie or switch it off?

For most advertisers the sensible default is to keep it. Better linked data usually means better optimisation, and the cookie already waits for consent. The case for adding the opt out line is narrower: if your policy bars new cookies until someone reviews them, switch it off for now and remove the line once the review is done. Remember that removal, not `false`, is what brings it back.

Either way, your cookie policy is out of date if it lists cookies by name. Add aatSession, say what it is for and give its 30 day lifetime, so the page matches what the site actually sets. This is our recommendation, not legal advice; if you are unsure what your local privacy rules require, ask your privacy or legal team.

Then watch the numbers. Compare Amazon conversion reports for a few weeks before and after the change, so you can tell whether linked sessions shift what you see. If reported conversions move, tell finance and your agency why before holiday season budgets are judged on them.

There is a wider reason to stay alert. Amazon's ad business is under close watch, as our coverage of the [Amazon Ads FTC lawsuit details](/amazon-ads-ftc-lawsuit-auction-surcharges/) shows, and a change that quietly adds data collection to advertiser sites deserves a careful look even when it is useful. A first-party session cookie gives Amazon better linked signals from your site, which is the stated goal. Get the banner and the policy right first, and the cleaner numbers are worth having.
