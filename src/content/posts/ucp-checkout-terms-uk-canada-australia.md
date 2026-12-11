---
title: "UCP Checkout Terms Now Cover UK, Canada and Australia"
slug: "ucp-checkout-terms-uk-canada-australia"
date: "2026-11-30T17:55:00+05:30"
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

A terms page is not a launch. Google's other help pages still describe the checkout as US first, with Canada and Australia next year, and they don't mention the UK at all. But for retailers in those markets, it's a sign of where the checkout button in AI Mode and Gemini is heading.

![UCP checkout status by country: US rolling out gradually, Canada and Australia onboarding next year, UK in the terms only with no rollout date](/images/infographics/ig-ucp-checkout-terms-uk-canada-australia-1.webp)

## What UCP checkout is

Google's [About UCP page](https://support.google.com/merchants/answer/16837055?hl=en) calls the Universal Commerce Protocol "a new open standard for agentic commerce." By integrating with it, a retailer can put a checkout button on eligible product listings in AI Mode in Google Search and in Gemini. In December 2026 Google also brought [UCP checkout to YouTube Ads](/ucp-checkout-youtube-ads/) in the US.

The difference from today's checkout button is where the sale happens. Google explains: "With the existing checkout button, the transaction occurs on your site. With the new checkout experience enabled, the checkout happens directly on Google's surfaces while keeping you the merchant of record."

The [UCP developer guide](https://developers.google.com/merchant/ucp) adds that retailers keep "all of your customer data and relationships", and that UCP is expanding into new industries, starting with lodging and food. We explained the wider shopping setup in our post on [Google Connected Apps and the Universal Commerce Protocol](/google-connected-apps-target-experian-hr-block/).

The image below is Google's own overview of UCP categories and brands.

<figure class="src-visual"><img src="/images/source/ucp-checkout-terms-uk-canada-australia-1.webp" alt="Google graphic listing Universal Commerce Protocol categories and brands"><figcaption>Image: <a href="https://blog.google/products-and-platforms/products/shopping/shopping-updates-google-marketing-live" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>

## Where each country stands on UCP checkout terms

Google's pages don't all say the same thing yet. Here is what each one states.

| Google page | US | Canada | Australia | UK |
|---|---|---|---|---|
| Checkout Terms of Service | Covered | Covered | Covered | Covered |
| About UCP (eligibility) | Yes | Yes | Yes | Not mentioned |
| Onboarding page | Rolling out gradually | Next year | Next year | Not mentioned |

The About page says it "only applies to products with eligibility in the United States, Canada, and Australia, and for participating merchants and partners." The [onboarding page](https://support.google.com/merchants/answer/16992327?hl=en) says: "The Merchant Center integration is gradually rolling out in the U.S., with Australia and Canada to follow next year."

So the UK is in the legal terms but not in any eligibility or rollout statement we could find. Treat UK availability as unconfirmed.

## Who can use it today

Access is limited. Google's note on the About page reads: "The checkout feature enabled by UCP is available for select merchants at this time."

A few practical details from the same page:

- Only listings using the `native_commerce(checkout_eligibility)` product attribute show the "Buy" button for this checkout.
- Payments currently use standard card numbers that users have stored in Google Wallet.
- You don't need a Google Pay button on your own checkout, but you do need a Google Pay and Wallet Console account.
- Merchants who process payments directly, without a payment service provider, need extra encryption and PCI documentation.

## What retailers should do now

![Steps for retailers: read the Checkout Addendum, check Merchant Center country, share the developer guide, plan the checkout attribute, set up Google Pay and Wallet Console, fill in the interest form](/images/infographics/ig-ucp-checkout-terms-uk-canada-australia-2.webp)

These steps are our recommendations based on Google's help pages.

1. Read the Checkout Addendum linked from the terms page with whoever handles your contracts. Note that you remain the merchant of record even though the sale happens on Google's surfaces.
2. Check which country your Merchant Center account and products target. US retailers can act now; Canadian and Australian retailers should plan for next year; UK retailers should watch for an official rollout note.
3. Give the [UCP developer guide](https://developers.google.com/merchant/ucp) to your developers. Google's onboarding page says the technical implementation must be done "before you begin onboarding".
4. Plan how you'll add the `native_commerce(checkout_eligibility)` attribute to the products you want to sell this way. Start with a small set.
5. Set up a Google Pay and Wallet Console account if you don't have one.
6. Fill in Google's interest form, linked from the About UCP page. Once selected, you get onboarding access in Merchant Center with a sandbox to test cart transfer and native checkout.

Clean product data matters whichever surface sells your products. Our post on [ChatGPT Wallet and AI agent purchases](/chatgpt-wallet-ai-agent-purchases/) covers the same preparation for OpenAI's side, and the [Personal Agent Protocol](/personal-agent-protocol-poppy-1-0/) post explains how UCP fits with other agent standards.

## Questions Google hasn't answered

Several things are still open. The terms page gives no effective date. Google hasn't said whether UK shoppers will see the checkout at the same time as Canada and Australia. And we couldn't read the Checkout Addendum itself, because the file is blocked to automated access, so check its fees, refund and tax terms yourself.

If you sell through Shopping ads as well, our post on [purchase signal annotations in Shopping ads](/purchase-signal-annotations-shopping-ads/) covers another recent change to how Google presents products.

## FAQ about UCP checkout terms

### Can UK retailers use UCP checkout now?

Google hasn't said so. The UK appears in the checkout terms, but the About and onboarding pages mention only the US, Canada and Australia.

### Does the retailer or Google own the sale?

The retailer. Google says the checkout happens on its surfaces "while keeping you the merchant of record."

### When will Canada and Australia get UCP checkout?

Google's onboarding page says "next year" and gives no exact date.

### Do I need a Google Pay button on my website?

No. Google says you don't need one to take part, but you do need a Google Pay and Wallet Console account.
