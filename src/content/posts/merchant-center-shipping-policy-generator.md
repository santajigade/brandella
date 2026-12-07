---
title: "Merchant Center Shipping Policy Generator Spotted"
slug: "merchant-center-shipping-policy-generator"
date: "2026-12-07T06:44:00+05:30"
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

Google Merchant Center now has a shipping policy generator: instead of pasting a link to your own policy page, you can answer a few questions and let Merchant Center draft the policy for you. Menachem Ani spotted it on December 4, 2026 and shared screenshots on X with the caption "New in Google Merchant Center: Generate your shipping policy," as reported by [Search Engine Roundtable](https://www.seroundtable.com/google-merchant-center-generate-your-shipping-policy-42669.html).

Google has not announced it. As of December 5, [Ecommerce Paradise](https://ecommerceparadise.com/merchant-center-shipping-policy-generator/) found no Google help page or announcement for the merchant center shipping policy generator, and no list of which accounts have it.

If you run Shopping ads, Performance Max with a feed or free listings, this affects you. [Adriaan Dekker notes](https://adriaan-dekker.nl/merchant-center-can-now-generate-your-shipping-policy-for-you/) that shipping information feeds Shopping and Performance Max, and Merchant Center's own preview says the policy is shown to customers along with your products when they shop on Google.

![Merchant Center shipping policy generator: what is known and what is not](/images/infographics/ig-merchant-center-shipping-policy-generator-1.webp)

## How the shipping policy generator works

The screenshots show a short guided flow. The first screen says: "Start by adding shipping details for one country. You can add them for other countries and specific products later." A second prompt asks you to "Enter the basics of your shipping policy below. Start with your primary location."

You then choose to upload your own policy or let Google create one. A preview on the left shows the result, labelled "This is where customers will see your shipping policy along with your products when shopping on Google." Extra countries and product exceptions are added later under Shipping and Returns.

Search Engine Roundtable says the tool "seems" to use AI and appears to already understand the merchant's website and products. That is an observation from the screenshots. Google has not described how the draft is written.

## What is confirmed and what is not

| Question | What we know on December 7, 2026 |
|---|---|
| Does the option exist? | Yes, seen in Merchant Center screenshots on December 4 |
| Is it AI generated? | Likely, but not stated by Google |
| Who has it? | Unknown; no rollout or eligibility details |
| Help documentation | None published for the generator |
| Can you skip it? | Yes, you can upload your own policy instead |

[Rudra Kasturi's blog](https://blog.rudrakasturi.com/google-merchant-center-ai-shipping-policy-generator-december-2026/) calls it "an observed feature, not a formal Google product announcement." Until Google documents it, expect it to change.

## Where Google gets your shipping data

A generated policy is only one of several places Google reads shipping information from. Google's [ShippingService structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/shipping-policy) explains that you can describe your standard shipping at the organization level with `hasShippingService`, and override it per product with `shippingDetails` on an `Offer`.

The same page sets an order of precedence when several sources exist. Content API for Shopping account settings come first, then Merchant Center or Search Console settings, then product level merchant listing markup, then organization level markup. So whatever you save in Merchant Center will usually win over the markup on your site, including a generated policy that gets your delivery times wrong.

## What merchants should do now

![Steps to check a Merchant Center shipping policy before you publish it](/images/infographics/ig-merchant-center-shipping-policy-generator-2.webp)

These steps are Brandella's recommendations, not official Google guidance.

1. Open Shipping and Returns in Merchant Center. See whether the generate option shows for your account and what your current policy says.
2. Write down your real terms first. List rates, free shipping thresholds, handling time, transit time and countries you ship to. Use them to check the draft line by line.
3. Compare the draft with your checkout. The price and delivery time a shopper sees on Google must match what they pay and get on your site.
4. Keep your own policy page. A clear page on your site still helps shoppers and gives you a version you control.
5. Add product exceptions. Bulky, fragile or made to order items often ship differently. The flow lets you add these after the first country.
6. Check your structured data. Make sure organization and product markup tell the same story, even though Merchant Center settings take priority.
7. Recheck after promotions. Holiday shipping cut offs and free shipping offers change often. Update the policy when they do.

Our posts on [Merchant Center promotion title rules](/merchant-center-promotion-titles-no-dates/) and the [Promotion Mode beta for Shopping campaigns](/promotion-mode-shopping-campaigns/) cover the other half of holiday feed hygiene. If you sell into Italy, also read about [Shopping ads in Italy pausing from December 16](/google-shopping-ads-italy-removal/).

## FAQ about the Merchant Center shipping policy generator

### Is the Merchant Center shipping policy generator available to everyone?

Google has not said. It was spotted on December 4, 2026, and no rollout list or eligibility rules have been published.

### Do I have to use the generated policy?

No. The screens show a choice between uploading your own policy and letting Google create one.

### Does a generated policy affect Shopping ads?

Merchant Center says the policy is shown with your products when people shop on Google, and shipping information feeds Shopping and Performance Max. Check the draft against your real rates before saving it.

### Does Merchant Center override my shipping markup?

Usually yes. Google's documentation ranks Merchant Center and Search Console settings above product and organization level markup.
