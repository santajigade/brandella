---
title: "UCP Checkout Terms Now Cover UK, Canada and Australia"
slug: "ucp-checkout-terms-uk-canada-australia"
date: "2026-11-30T17:55:00+05:30"
updated: "2026-12-13T22:54:00+05:30"
author: "ankush-guleria"
categories: ["digital-marketing"]
primaryCategory: "digital-marketing"
tags: ["Universal Commerce Protocol", "UCP", "Google Merchant Center", "agentic commerce", "AI Mode"]
description: "Google's UCP checkout terms now list the UK, Canada and Australia next to the US. What changed, what is still US first, and how retailers can prepare."
focusKeyword: "ucp checkout terms"
takeaways:
  - "Google's Universal Commerce Protocol Checkout Terms of Service page now says it applies to the United States, Canada, Australia and the United Kingdom."
  - "UCP checkout lets shoppers buy on eligible listings in AI Mode and Gemini while the retailer stays merchant of record."
  - "Google's onboarding page says the integration is rolling out gradually in the US, with Australia and Canada to follow next year."
  - "The UK appears only on the terms page, and Google gives no launch date for it."
image: "/images/covers/ucp-checkout-terms-uk-canada-australia.webp"
imageAlt: "Google UCP checkout terms for UK, Canada and Australia"
format: "md"
---

Google's UCP checkout terms now cover four countries. The Merchant Center help page is titled [Universal Commerce Protocol Checkout Terms of Service (US, Canada, Australia, and United Kingdom)](https://support.google.com/merchants/answer/17515932?hl=en) and says: "This Terms of Service applies to the United States, Canada, Australia, and United Kingdom." It points merchants to a Checkout Addendum to the Merchant Center Terms of Service.

[PPC Land reported](https://ppc.land/google-adds-the-uk-canada-and-australia-to-its-ai-checkout-terms/) on November 29, 2026 that the page previously covered the US only. Google's page shows no date, so we can't confirm when it changed.

A terms page is not a launch, though. Google's other help pages still describe the checkout as US first, with Canada and Australia next year, and they don't mention the UK. When we checked them again on December 13, 2026, that was still the case. So the useful question for a retailer is how the four markets compare today.

![UCP checkout status by country: US rolling out gradually, Canada and Australia onboarding next year, UK in the terms only with no rollout date](/images/infographics/ig-ucp-checkout-terms-uk-canada-australia-1.webp)

## UCP checkout terms compared across four countries

Three Google pages talk about where UCP checkout applies, and they don't agree yet.

| Google page | US | Canada | Australia | UK |
|---|---|---|---|---|
| Checkout Terms of Service | Covered | Covered | Covered | Covered |
| About UCP (eligibility) | Yes | Yes | Yes | Not mentioned |
| Onboarding page | Rolling out gradually | Next year | Next year | Not mentioned |

The [About UCP page](https://support.google.com/merchants/answer/16837055?hl=en) says it "only applies to products with eligibility in the United States, Canada, and Australia, and for participating merchants and partners." The [onboarding page](https://support.google.com/merchants/answer/16992327?hl=en) says: "The Merchant Center integration is gradually rolling out in the U.S., with Australia and Canada to follow next year."

The UK sits in the legal terms but in no eligibility or rollout statement we could find, so treat UK availability as unconfirmed. Canada and Australia have a stated direction but no exact date. Only the US has an active rollout, and even there access is narrow: "The checkout feature enabled by UCP is available for select merchants at this time."

## Old checkout button versus UCP checkout

Google's About page calls the Universal Commerce Protocol "a new open standard for agentic commerce." A retailer that integrates with it can put a checkout button on eligible product listings in AI Mode in Google Search and in Gemini. In December 2026 Google also brought [UCP checkout to YouTube Ads](/ucp-checkout-youtube-ads/) in the US.

The difference from the checkout button retailers already know is where the sale happens. Google puts it this way: "With the existing checkout button, the transaction occurs on your site. With the new checkout experience enabled, the checkout happens directly on Google's surfaces while keeping you the merchant of record."

| | Existing checkout button | UCP checkout |
|---|---|---|
| Where the purchase happens | Retailer's site | Google's surfaces (AI Mode, Gemini) |
| Merchant of record | Retailer | Retailer |
| Button shown | Checkout button that leads to your site | "Buy", on listings with `native_commerce(checkout_eligibility)` |
| Payment | Your own checkout | Cards stored in Google Wallet |

The [UCP developer guide](https://developers.google.com/merchant/ucp) adds that retailers keep "all of your customer data and relationships", and that UCP is expanding into new industries, starting with lodging and food. We explained the wider setup in our post on [Google Connected Apps and the Universal Commerce Protocol](/google-connected-apps-target-experian-hr-block/).

<figure class="src-visual"><img src="/images/source/ucp-checkout-terms-uk-canada-australia-1.webp" alt="Google graphic listing Universal Commerce Protocol categories and brands"><figcaption>Image: <a href="https://blog.google/products-and-platforms/products/shopping/shopping-updates-google-marketing-live" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

The image above is Google's own overview of UCP categories and brands.

## What every market needs, wherever it sits

Some requirements are the same in all four countries, according to the About page. You don't need a Google Pay button on your own checkout, but you do need a Google Pay and Wallet Console account. Merchants who process payments directly, without a payment service provider, need extra encryption and PCI documentation. The onboarding page says the technical implementation from the developer guide must be done "before you begin onboarding". Once selected through Google's interest form, merchants get onboarding access in Merchant Center with a sandbox to test cart transfer and native checkout.

Some things are open for every market too. The terms page gives no effective date, and we couldn't read the Checkout Addendum itself because the file is blocked to automated access. Check its fees, refund and tax terms with whoever handles your contracts.

## Which retailers should move now

Here is our recommendation by market, based on what Google's pages say today.

![Steps for retailers: read the Checkout Addendum, check Merchant Center country, share the developer guide, plan the checkout attribute, set up Google Pay and Wallet Console, fill in the interest form](/images/infographics/ig-ucp-checkout-terms-uk-canada-australia-2.webp)

| If you sell in | Status | What to do now |
|---|---|---|
| United States | Rolling out to select merchants | Give developers the guide, set up the Wallet Console account, add the checkout attribute to a small product set and fill in the interest form |
| Canada or Australia | Next year, no date | Read the Checkout Addendum, plan the product attribute and payment setup, and watch the onboarding page |
| United Kingdom | Terms only, no rollout stated | Read the Addendum and wait for an official rollout note before you build anything |
| Several of these | Mixed | Start with your US products, and treat the other markets as above |

Clean product data matters whichever surface sells your products. Our post on [ChatGPT Wallet and AI agent purchases](/chatgpt-wallet-ai-agent-purchases/) covers the same groundwork for OpenAI's side, the [Personal Agent Protocol](/personal-agent-protocol-poppy-1-0/) post explains how UCP fits with other agent standards, and [purchase signal annotations in Shopping ads](/purchase-signal-annotations-shopping-ads/) covers another recent change to how Google presents products.
