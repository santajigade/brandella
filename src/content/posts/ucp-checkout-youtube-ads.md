---
title: "UCP Checkout on YouTube Ads: Buy Without Leaving the Ad"
slug: "ucp-checkout-youtube-ads"
date: "2026-12-11T06:40:00+05:30"
updated: "2026-12-28T13:30:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Universal Commerce Protocol", "UCP", "YouTube Ads", "Google Pay", "Demand Gen", "Performance Max"]
description: "UCP checkout on YouTube Ads is rolling out to all US advertisers: viewers pay with Google Pay inside Demand Gen and Performance Max ads on TV and mobile."
focusKeyword: "ucp checkout on youtube ads"
takeaways:
  - "Google says UCP checkout on YouTube Ads, on mobile and connected TV, is rolling out to general availability in the US from the week of December 10, 2026."
  - "It works inside Demand Gen and Performance Max campaigns bought through Google Ads and Display & Video 360, with products pulled from the Merchant Center feed."
  - "Shopify is opening UCP checkout on Google to all eligible merchants in the US, Canada and Australia; BigCommerce, Salesforce and Stripe merchants are also onboarding."
  - "Retailers stay the merchant of record, but only listings with the checkout eligibility attribute show the Buy button."
image: "/images/covers/ucp-checkout-youtube-ads.webp"
imageAlt: "UCP checkout on YouTube Ads with Google Pay on TV and mobile"
format: "md"
---

UCP checkout on YouTube Ads is now rolling out to general availability in the US. In a [Google blog post](https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/) dated December 10, 2026, Ashish Gupta, VP and GM of Merchant Shopping, said viewers can buy a product from a YouTube ad on their phone or on a connected TV and pay with Google Pay, without opening a new tab or typing in their card details again.

The checkout runs on the Universal Commerce Protocol (UCP), the open standard Google already uses for purchases in the Gemini app, AI Mode and organic product listings on Search. Google says "hundreds of thousands of brands" are already active on UCP across Google. This update takes that checkout into paid YouTube video and adds new ways for smaller stores to sign up. Sierra's [Personal Agent Protocol, Poppy 1.0](/personal-agent-protocol-poppy-1-0/), also builds on UCP.

If you sell products and run YouTube campaigns in the US, the sale can now close inside the ad.

<figure class="src-visual"><blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/NewsFromGoogle/status/2131074885405335970"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script><figcaption>Google's announcement of the UCP updates. Post: <a href="https://x.com/NewsFromGoogle/status/2131074885405335970" rel="nofollow noopener" target="_blank">News from Google on X</a></figcaption></figure>

## What UCP checkout on YouTube Ads changes

Google's wording is short: "UCP-powered checkout on YouTube Ads in living rooms and on mobile is rolling out to general availability in the U.S." [TechCrunch](https://techcrunch.com/2026/12/10/google-updates-its-shopping-protocol-to-let-users-buy-directly-from-youtube-ads/) reports that this follows a testing period and that users can buy an item they see in an ad "in just a few steps."

The checkout works inside two campaign types, Demand Gen and Performance Max, whether you buy them in Google Ads or in Display & Video 360. No new campaign type is mentioned.

The same day, Google's [December Demand Gen Drop](https://blog.google/products/ads-commerce/demand-gen-drop-december-2026/) listed Shoppable CTV and Demand Gen in Commerce Media Suite as ways to "shorten the path from discovery to purchase." We covered the rest of that release, including the new budget guidance, in our post on the [Demand Gen guidance panel](/demand-gen-guidance-panel-budgets/). If Demand Gen is new to you, start with our [Demand Gen campaigns explainer](/demand-gen-campaigns-explained/).

## Where the products and payments come from

The products in the ad come from your Google Merchant Center feed. In Google's words: "what viewers see reflects your own catalog and inventory." That makes feed quality a checkout problem now, not only a Shopping ads problem. A wrong price or a stale stock level will show up at the moment a viewer is ready to pay, which is one more reason to keep an eye on the [Merchant Center unified pricing view](/merchant-center-unified-pricing-view/).

Payment runs through Google Pay. Google's [About UCP help page](https://support.google.com/merchants/answer/16837055?hl=en) says customers "can checkout quickly with Google Pay, using payment methods and shipping information already saved in Google Wallet." For now, the credentials passed to you are standard card numbers (FPANs) stored in Google Wallet, and Google says more forms may come later.

You stay the merchant of record. The blog post says retailers keep "direct customer relationships while expanding their reach," and the help page adds that merchants "may be able to customize the integration." Merchant Center remains the hub for product data and brand assets.

## Three ways to sell through Google, compared

Google now has three checkout routes, and they are easy to confuse. The help page separates them like this.

| Option | Where the purchase happens | Who is merchant of record |
|---|---|---|
| Existing checkout button | On your own website | You |
| UCP-powered checkout | On Google surfaces (YouTube Ads, Gemini, AI Mode, Search listings) | You |
| Agentic checkout | An agent buys on your own website for the shopper | You |

UCP checkout is the only one where the shopper never reaches your site. That is the trade: fewer steps for the buyer, and less of your own checkout page, upsells and email capture in the path. Google's post also names two other UCP features, Cart Transfer and Identity Linking, and says UCP complements agentic browsing.

## Getting a store ready for UCP checkout

How you join depends on how your store is built. Google says many merchants can already enrol through the UCP integration hub in Merchant Center, and it is adding platform integrations aimed at small and medium-sized businesses.

### If you run on Shopify

Shopify is expanding UCP-powered checkout on Google to all eligible merchants in the US, Canada and Australia, according to the blog post. If you are on Shopify, this is the shortest route in.

### If you use BigCommerce, Salesforce or Stripe

Google names three examples of new integrations: KONG via BigCommerce (part of Commerce Inc.), SharkNinja powered by Salesforce, and various merchants using Stripe. PayPal and WooCommerce onboarding is coming "in the near future," with no date given.

### If you build the integration yourself

The help page describes the path for a direct setup. Meet the requirements on the [UCP developer site](https://developers.google.com/merchant/ucp), submit the interest form (Google calls this an early access program that "will be available in phases"), complete the technical guides, create a Google Pay and Wallet Console account and onboard through the integration hub in Merchant Center.

Two details are easy to miss. Only listings that use the `native_commerce(checkout_eligibility)` product attribute "will display the 'Buy' button." And if your payment provider isn't integrated with the Google Pay API, it can onboard through Google's developer program; processing payments directly without a provider needs encryption setup and PCI compliance documents.

Merchants who build directly also get onboarding access in Merchant Center with a sandbox, where they can test cart transfer and native checkout before going live, according to Google's [onboarding page](https://support.google.com/merchants/answer/16992327?hl=en). The page asks for the technical work from the developer guide to be done "before you begin onboarding". The [UCP developer guide](https://developers.google.com/merchant/ucp) also says UCP is expanding into new industries, starting with lodging and food.

## Where UCP checkout applies, country by country

The YouTube Ads rollout itself is US only. For the wider UCP checkout, Google's own pages do not tell one story about countries yet. The Merchant Center page titled [Universal Commerce Protocol Checkout Terms of Service (US, Canada, Australia, and United Kingdom)](https://support.google.com/merchants/answer/17515932?hl=en) says: "This Terms of Service applies to the United States, Canada, Australia, and United Kingdom." The other help pages are narrower, when we last checked on December 13, 2026.

| Google page | US | Canada | Australia | UK |
|---|---|---|---|---|
| Checkout Terms of Service | Covered | Covered | Covered | Covered |
| About UCP (eligibility) | Yes | Yes | Yes | Not mentioned |
| Onboarding page | Rolling out gradually | Next year | Next year | Not mentioned |

The onboarding page says: "The Merchant Center integration is gradually rolling out in the U.S., with Australia and Canada to follow next year." The About page says checkout is "available for select merchants at this time." So the UK sits in the legal terms but in no rollout statement we could find. The terms give no effective date, so check the linked Checkout Addendum for fees, refunds and tax with whoever handles your contracts.

| If you sell in | What to do now |
|---|---|
| United States | Follow the direct setup steps above, starting with a small product set |
| Canada or Australia | Shopify is opening it to eligible stores; others plan the attribute and payment setup and watch the onboarding page |
| United Kingdom | Read the Addendum and wait for an official rollout note before you build anything |

Google's help pages also name India for checkout in AI Mode, which we covered in [AI Mode checkout for Australia and India retailers](/ai-mode-checkout-australia-india/).

## Will viewers actually buy inside an ad?

That part is still open. TechCrunch points to a CNBC report from December 3 that found people use AI to search and track prices but "don't want to use agents just yet" for payments, and to Adyen's figure that AI agents made up under 0.5% of online retail transactions over Black Friday and Cyber Monday.

A YouTube ad with a Buy button is less of a leap than handing a purchase to an agent, because the viewer still taps to pay. Google hasn't published conversion data for the format yet, so treat early campaigns as a test. Our advice: start with impulse products that have clean feed data, compare them with the standard site checkout, and watch returns as closely as sales.

Google says more features, categories and agentic experiences are coming, "including Tasks in Gemini." Payment by agent is moving in the same direction elsewhere too, as our look at [ChatGPT Wallet and agent purchases](/chatgpt-wallet-ai-agent-purchases/) shows. For now, the practical step is getting your feed and the checkout eligibility attribute right.
