---
title: "Merchant Center Shipping Policy Generator Spotted"
slug: "merchant-center-shipping-policy-generator"
date: "2026-12-07T06:44:00+05:30"
updated: "2026-12-14T12:50:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Merchant Center", "Shipping policy", "Shopping ads", "Free listings"]
description: "A Merchant Center shipping policy generator now drafts a policy from a few answers. How it works, what Google has not confirmed and what merchants should check."
focusKeyword: "merchant center shipping policy generator"
takeaways:
  - "Merchant Center now offers to generate a shipping policy, first spotted by Menachem Ani on December 4, 2026."
  - "Merchants start with one country, enter the basics and choose between uploading their own policy or letting Google create one."
  - "Google has not published a help page, announcement or rollout list for the feature."
  - "Any generated policy must match your real rates and delivery times before it goes live."
image: "/images/covers/merchant-center-shipping-policy-generator.webp"
imageAlt: "Google Merchant Center shipping policy generator screen"
format: "md"
---

Google Merchant Center now has a shipping policy generator. Instead of pasting a link to your own policy page, you answer a few questions and Merchant Center drafts the policy for you. Nobody at Google announced it; a merchant found it.

## How the Merchant Center shipping policy generator came to light

On December 4, 2026, Menachem Ani shared screenshots on X with the caption "New in Google Merchant Center: Generate your shipping policy," as reported by [Search Engine Roundtable](https://www.seroundtable.com/google-merchant-center-generate-your-shipping-policy-42669.html).

A day later, [Ecommerce Paradise](https://ecommerceparadise.com/merchant-center-shipping-policy-generator/) went looking for documentation. As of December 5, it found no Google help page or announcement for the merchant center shipping policy generator, and no list of which accounts have it. [Rudra Kasturi's blog](https://blog.rudrakasturi.com/google-merchant-center-ai-shipping-policy-generator-december-2026/) summed up its status as "an observed feature, not a formal Google product announcement."

That would be a footnote if shipping were a minor setting. It isn't. [Adriaan Dekker notes](https://adriaan-dekker.nl/merchant-center-can-now-generate-your-shipping-policy-for-you/) that shipping information feeds Shopping and Performance Max, and Merchant Center's own preview says the policy is shown to customers along with your products when they shop on Google. If you run Shopping ads, Performance Max with a feed or free listings, whatever this tool writes ends up in front of buyers.

## What the screenshots show

The flow is short. The first screen says: "Start by adding shipping details for one country. You can add them for other countries and specific products later." A second prompt asks you to "Enter the basics of your shipping policy below. Start with your primary location."

Then comes the choice: upload your own policy, or let Google create one. A preview on the left shows the result, labelled "This is where customers will see your shipping policy along with your products when shopping on Google." Extra countries and product exceptions are added later under Shipping and Returns.

Search Engine Roundtable says the tool "seems" to use AI and appears to already understand the merchant's website and products. That is a reading of the screenshots, not something Google has said.

## What Google has and has not confirmed

![Merchant Center shipping policy generator: what is known and what is not](/images/infographics/ig-merchant-center-shipping-policy-generator-1.webp)

The option exists; the December 4 screenshots show it. You can skip it, because the same screens offer an upload of your own policy. Beyond that, the list of unknowns is long. Google has not said whether the draft is written by AI, which accounts have the option or when everyone will, and it has published no help documentation for the generator. Until it does, expect the flow to change.

Google's help page on [setting up shipping for an entire account](https://support.google.com/merchants/answer/12577710?hl=en) describes only the manual route, with no mention of a generate option. You go to Shipping and returns under "Products & store," open the Shipping policies tab and select "Add shipping policy." From there you pick countries, choose all products or specific ones, and set speed and cost. You can create up to 20 shipping policies per country.

That manual page is a useful map of what a generated policy has to get right. Handling time is a minimum and maximum number of days. There is an order cutoff time for same day processing. Rates can be flat, free, or based on price, weight, quantity, destination or carrier. Not every option works everywhere: carrier calculated rates are limited to Australia, Germany, the United Kingdom and the United States, and destination based costs to a list of ten countries that includes India. Letting Google set shipping speed by carrier is US only. When a country has several options, Google calculates the lowest shipping cost and shows it to customers with its shipping speed. Products may be disapproved if no shipping service matches the product's currency.

## Why Merchant Center usually wins

A generated policy is only one of several places Google reads shipping information from. Google's [ShippingService structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/shipping-policy) explains that you can describe your standard shipping at the organization level with `hasShippingService`, and override it per product with `shippingDetails` on an `Offer`.

The same page sets an order of precedence. Content API for Shopping account settings come first, then Merchant Center or Search Console settings, then product level merchant listing markup, then organization level markup. So whatever you save in Merchant Center will usually beat the markup on your site, including a generated policy that gets your delivery times wrong.

Take a simple case. Your product markup says delivery takes 3 to 5 days, but the draft you accepted in Merchant Center says 5 to 7. By that order, the Merchant Center setting is the stronger source, so the slower promise is the one Google would usually go with, and your own markup would not correct it. The fix has to happen in Merchant Center.

Getting it wrong in the other direction costs too. Google's page on [fixing missing shipping costs](https://support.google.com/merchants/answer/12157544?hl=en) says affected products "won't show to customers until you add a shipping cost," and that changes can take 24 to 72 hours to appear.

## Before you save a generated policy

![Steps to check a Merchant Center shipping policy before you publish it](/images/infographics/ig-merchant-center-shipping-policy-generator-2.webp)

These checks are Brandella's recommendations, not official Google guidance. Keep them next to you when you open the draft.

- Open Shipping and Returns and see whether the generate option shows for your account, and what your current policy says.
- Write down your real terms first: rates, free shipping threshold, handling time, transit time, order cutoff and countries. Check the draft against them line by line.
- Match the draft to your checkout, so the price and delivery time a shopper sees on Google is what they pay and get on your site.
- Keep your own policy page on your site, so you have a version you control.
- Add exceptions for bulky, fragile or made to order items once the first country is done.
- Make sure your organization and product markup tell the same story, even though Merchant Center takes priority.
- Recheck after every promotion or holiday cutoff, and allow 24 to 72 hours for changes to show.

Our posts on [Merchant Center promotion title rules](/merchant-center-promotion-titles-no-dates/) and the [Promotion Mode beta for Shopping campaigns](/promotion-mode-shopping-campaigns/) cover the rest of holiday feed hygiene. If you sell into Italy, also read about [Shopping ads in Italy pausing from December 16](/google-shopping-ads-italy-removal/). If product counts look off for early November, our checklist for the [Google Merchant Center outage](/google-merchant-center-outage-november-6/) on November 6 shows what to verify.
