---
title: "GA4 Ecommerce Events: All 14 Events With Code Examples"
slug: "ga4-ecommerce-events-examples"
date: "2026-09-01T04:37:11"
updated: "2026-12-07T08:48:57+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
tags: ["GA4", "ecommerce tracking", "Google Tag Manager", "dataLayer"]
description: "GA4 ecommerce events explained with gtag and GTM dataLayer code for all 14 events, plus the value, currency and ecommerce: null rules that break revenue."
focusKeyword: "GA4 ecommerce events"
takeaways:
  - "GA4 has 14 recommended ecommerce events, from view_item_list to refund, and they are not sent automatically."
  - "Every event sends a currency, a value and an items array; each item needs an item_id or item_name, up to 200 items per event."
  - "Set value to the sum of price times quantity as a number, with currency at event level; tax and shipping go in their own fields."
  - "Purchase and refund need a transaction_id, and in GTM you push ecommerce: null before every ecommerce event."
  - "Test each event in GTM Preview and DebugView; reports can take up to 24 hours to show ecommerce data."
image: "/wp-content/uploads/2026/09/GA4-ecommerce-events.webp"
imageAlt: "GA4 ecommerce events"
words: 2631
views: 39
kind: "guide"
format: "md"
---

GA4 ecommerce events are the 14 recommended events, such as view_item, add_to_cart and purchase, that tell Google Analytics 4 what shoppers do on your store. Each one sends an event name, a currency, a value and an items array that lists the products involved. Send them with the exact names and structure Google documents and the Monetization reports fill in on their own.

This guide gives working code for every stage of the funnel, in both gtag.js and Google Tag Manager (GTM) dataLayer form. It also covers the parameter rules Google spells out in its [Measure ecommerce developer guide](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?client_type=gtm), and the small mistakes that cause missing or doubled revenue.

## What are GA4 ecommerce events?

Ecommerce events are recommended events. GA4 does not collect them for you: Google's [Measure ecommerce help page](https://support.google.com/analytics/answer/12200568?hl=en) says plainly that "the events aren't sent automatically." You, your developer or your store platform has to send each one.

On Shopify, some of these events are tracked automatically through the Shopify Pixel, according to the same help page. On a custom site, or when you build tracking yourself in GTM, you write them.

GA4 recognizes 14 standard ecommerce event names. Your custom events stay in GA4, but a custom name like product_added will not feed the cart metrics that the real add_to_cart event feeds, however well you structure its items array. If you are still unsure how events differ from key events, read our explainer on [GA4 events vs conversions](/ga4-events-vs-conversions-difference/) first.

## The full GA4 ecommerce events list

Here are all 14 events, grouped by where they happen in the shopping journey.

| Event | When to send it | Key extra parameters |
|---|---|---|
| view_item_list | A list or grid of products is shown | item_list_id, item_list_name |
| select_item | A user clicks a product in a list | item_list_id, item_list_name |
| view_promotion | A banner or internal promotion is shown | promotion_id, promotion_name, creative_name, creative_slot |
| select_promotion | A user clicks that promotion | Same as view_promotion |
| view_item | A product detail page is viewed | currency, value |
| add_to_wishlist | A product is saved to a wishlist | currency, value |
| add_to_cart | A product is added to the cart | currency, value |
| view_cart | The cart page or drawer is opened | currency, value |
| remove_from_cart | A product is removed from the cart | currency, value |
| begin_checkout | Checkout starts | coupon |
| add_shipping_info | Shipping details are submitted | shipping_tier |
| add_payment_info | Payment details are submitted | payment_type |
| purchase | The order is completed | transaction_id, tax, shipping, customer_type |
| refund | An order is fully or partly refunded | transaction_id |

Every event in the table carries an items array. In the [GA4 events reference](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtm), items is marked required for every event except refund. Google still recommends adding items on refund so you get item level refund metrics.

![The 14 GA4 ecommerce events grouped by funnel stage, from product lists to order](/images/infographics/ig-ga4-ecommerce-events-examples-1.webp)

Google also notes that purchase replaces the old ecommerce_purchase event, and refund replaces ecommerce_refund. If your tracking plan still uses the old names, rename them.

## Which GA4 ecommerce events do you need first?

You do not have to ship all 14 events on day one. Google's Ecommerce setup Q&A treats begin_checkout, add_shipping_info, add_payment_info and purchase as the purchase funnel, and suggests adding view_item, select_item and add_to_cart. That gives a sensible order of work.

| Priority | Events | What you get |
|---|---|---|
| 1. Revenue | purchase, refund | Correct revenue, orders and returns, deduplicated by transaction_id |
| 2. Checkout funnel | begin_checkout, add_shipping_info, add_payment_info | Where buyers drop out between starting checkout and paying |
| 3. Product interest | view_item, add_to_cart, select_item | Which products get viewed and added, and from which list |
| 4. Full detail | view_item_list, view_cart, remove_from_cart, add_to_wishlist, view_promotion, select_promotion | List and banner performance, cart behaviour and wishlist interest |

Start with purchase, because it is the event that creates revenue in your reports. Once it passes the tests further down, work down the table.

### Which page or action fires each event

Planning the trigger for each event before you write code saves a lot of rework. Use this as a starting map for a typical store and adjust it to your templates.

| Page or action | Event to send | Typical GTM trigger |
|---|---|---|
| Category, search results or related products block loads | view_item_list | Custom Event pushed by the page template |
| Click on a product card | select_item | Custom Event pushed by the click handler |
| Product detail page loads | view_item | Custom Event pushed on page load |
| Add to cart button succeeds | add_to_cart | Custom Event pushed after the cart update succeeds |
| Cart page or mini cart opens | view_cart | Custom Event pushed when the cart is shown |
| Order confirmation page loads | purchase | Custom Event pushed once per order, with transaction_id |

Push add_to_cart after the cart has actually updated, not on the button click alone. Otherwise a failed request still counts as a cart addition.

## The structure every ecommerce event shares

Every GA4 ecommerce event has the same shape:

1. An event name from the list above.
2. Event level parameters: currency and value, plus extras like coupon or transaction_id.
3. An items array, with one object per product.

### Required and optional parameters

The events reference marks each parameter as required or optional. These rules apply to all ecommerce events.

| Parameter | Level | Required? | What Google says |
|---|---|---|---|
| currency | Event | Yes, when value is set | Needed "for revenue metrics to be computed accurately" |
| value | Event | Yes* | "Typically required for meaningful reporting"; the sum of price times quantity for all items |
| items | Event | Yes (refund: recommended) | The products the event applies to |
| transaction_id | Event | Yes on purchase and refund | Helps you avoid duplicate purchase events |
| item_id or item_name | Item | One of the two | Google recommends sending both |
| price | Item | No | The unit price; if discounted, send the discounted price |
| discount | Item | No | The unit discount amount |
| quantity | Item | No | Defaults to 1 if not set |

### Items array limits

The items array can hold up to 200 elements per event, and you can add up to 27 custom parameters inside it on top of the prescribed ones. Google lists the prescribed item parameters as item_id, item_name, affiliation, coupon, discount, index, item_brand, item_category to item_category5, item_list_id, item_list_name, item_variant, location_id, price, quantity, promotion_id and promotion_name.

Fill the five category fields in a real hierarchy. A shirt filed as Apparel, then Shirts, then Short Sleeve can be filtered at each level in reports, which a single flat category cannot do.

A few scope rules are easy to miss. affiliation and location_id are only available at item scope. Event level and item level coupon are independent of each other. For item_list_id, the item level value wins: if it is set on the item, the event level value is ignored.

## GA4 ecommerce events examples: browsing and product views

The examples below use Google's demo product, the "Stan and Friends Tee" at 10.01 USD, so you can compare them with the official docs. Each gtag example is followed by the GTM version where the push differs.

### view_item_list and select_item

Send view_item_list when a category page, search results page or "related products" block loads.

```js
// gtag.js
gtag("event", "view_item_list", {
  item_list_id: "related_products",
  item_list_name: "Related products",
  items: [
    {
      item_id: "SKU_12345",
      item_name: "Stan and Friends Tee",
      index: 0,
      item_category: "Apparel",
      price: 10.01
    }
  ]
});
```

select_item has the same shape. Send it when the user clicks one of those products, and list only the clicked product in items.

### view_item

```js
gtag("event", "view_item", {
  currency: "USD",
  value: 30.03,
  items: [
    {
      item_id: "SKU_12345",
      item_name: "Stan and Friends Tee",
      item_category: "Apparel",
      price: 10.01,
      quantity: 3
    }
  ]
});
```

value is 30.03 because Google's rule is value equals the sum of price times quantity: 10.01 x 3.

### view_promotion and select_promotion

Google suggests measuring promotion impressions when the screen first loads. The click gets select_promotion with the same fields.

```js
gtag("event", "view_promotion", {
  creative_name: "Summer Banner",
  creative_slot: "featured_app_1",
  promotion_id: "P_12345",
  promotion_name: "Summer Sale",
  items: [{ item_id: "SKU_12345", item_name: "Stan and Friends Tee" }]
});
```

add_to_wishlist uses the same structure as add_to_cart, shown next.

## GA4 ecommerce events examples: cart and checkout

### add_to_cart, view_cart and remove_from_cart

```js
gtag("event", "add_to_cart", {
  currency: "USD",
  value: 30.03,
  items: [
    {
      item_id: "SKU_12345",
      item_name: "Stan and Friends Tee",
      price: 10.01,
      quantity: 3
    }
  ]
});
```

view_cart sends every product currently in the cart, with value set to the cart total. remove_from_cart sends only the removed product and its value. One product turning up across view_item, add_to_cart and view_cart is expected. Each event records a separate step in the session.

### begin_checkout

```js
gtag("event", "begin_checkout", {
  currency: "USD",
  value: 30.03,
  coupon: "SUMMER_FUN",
  items: [
    { item_id: "SKU_12345", item_name: "Stan and Friends Tee", price: 10.01, quantity: 3 }
  ]
});
```

### add_shipping_info and add_payment_info

These two mark the steps between starting checkout and paying. Google's examples use shipping_tier values like Ground, Air or Next-day, and payment_type values like Credit Card.

```js
gtag("event", "add_shipping_info", {
  currency: "USD",
  value: 30.03,
  shipping_tier: "Ground",
  items: [{ item_id: "SKU_12345", item_name: "Stan and Friends Tee", price: 10.01, quantity: 3 }]
});

gtag("event", "add_payment_info", {
  currency: "USD",
  value: 30.03,
  payment_type: "Credit Card",
  items: [{ item_id: "SKU_12345", item_name: "Stan and Friends Tee", price: 10.01, quantity: 3 }]
});
```

The [Ecommerce setup Q&A](https://support.google.com/analytics/answer/14143583?hl=en) defines a purchase funnel as begin_checkout, add_shipping_info, add_payment_info and purchase. It suggests adding view_item, select_item and add_to_cart too.

## GA4 purchase event example with GTM dataLayer

The purchase event matters more than any other because it creates revenue. Here is Google's GTM example, slightly trimmed. Note the line that clears the ecommerce object first.

```js
dataLayer.push({ ecommerce: null });  // Clear the previous ecommerce object.
dataLayer.push({
  event: "purchase",
  ecommerce: {
    transaction_id: "T_12345",
    value: 72.05,        // Sum of (price * quantity) for all items
    tax: 3.60,
    shipping: 5.99,
    currency: "USD",
    coupon: "SUMMER_SALE",
    customer_type: "new",
    items: [
      {
        item_id: "SKU_12345",
        item_name: "Stan and Friends Tee",
        price: 10.01,
        quantity: 3
      },
      {
        item_id: "SKU_12346",
        item_name: "Google Grey Women's Tee",
        price: 21.01,
        quantity: 2,
        promotion_id: "P_12345",
        promotion_name: "Summer Sale"
      }
    ]
  }
});
```

Check the arithmetic: 10.01 x 3 is 30.03, and 21.01 x 2 is 42.02, which adds up to 72.05. Tax and shipping go in their own fields and are not part of value.

customer_type takes new or returning. Google says to leave it unset when you cannot tell, for example on a guest checkout.

### Setting up the GTM tag

According to Google's GTM instructions, you need:

1. A Google tag (GA4 configuration) already on the site.
2. A tag of type **Google Analytics: GA4 Event** with the event name purchase.
3. In the tag's More Settings, under Ecommerce, tick **Send Ecommerce data** and set the data source to **Data Layer**. You can also map each field yourself with Data Layer Variables.
4. A **Custom Event** trigger whose event name matches purchase.

If GTM containers and triggers are new to you, our [beginner's guide to Google Tag Manager](/google-tag-manager-explained-for-beginners/) covers them, and the guide to [GA4 custom event tracking with GTM](/ga4-custom-event-tracking-google-tag-manager/) shows the same tag pattern step by step.

## GA4 refund event example

A refund event takes the original transaction_id. Google's Ecommerce setup Q&A says to send it with one or more items defined by item_id and quantity, and to include item information to see item level refund metrics.

```js
dataLayer.push({ ecommerce: null });
dataLayer.push({
  event: "refund",
  ecommerce: {
    currency: "USD",
    transaction_id: "T_12345", // Required for purchases and refunds
    value: 30.03,
    coupon: "SUMMER_FUN",
    shipping: 3.33,
    tax: 1.11,
    items: [
      { item_id: "SKU_12345", item_name: "Stan and Friends Tee", price: 10.01, quantity: 3 }
    ]
  }
});
```

If you skip refund events, returned orders stay counted as revenue in your reports.

## Why you must clear the ecommerce object

Of all the mistakes here, this one does the most damage. In GTM, every dataLayer push is merged into a single data model rather than replacing it. Simo Ahava's [GA4 ecommerce guide for GTM](https://simoahava.com/analytics/google-analytics-4-ecommerce-guide-google-tag-manager/) warns you to "be mindful of recursive merge" when you read ecommerce data with Data Layer Variables.

In practice, leftover fields from one event can attach themselves to the next. A transaction_id or an old items list from a purchase can then show up on a later view_item. The fix is the line Google puts before every example:

```js
dataLayer.push({ ecommerce: null });
```

Push it right before every ecommerce event, every time. Our [GTM data layer guide](/gtm-data-layer-explained/) explains how this merging works with real examples.

![Six checks for every GA4 ecommerce event before you trust revenue data](/images/infographics/ig-ga4-ecommerce-events-examples-2.webp)

## Value, currency and price rules

Most revenue problems come from value, currency and price.

- Set currency at the event level whenever you send value. Google calls it the primary currency used for standard reporting. A store that sells in one currency still has to send it.
- Send value as a number. A price read from an HTML element or data attribute is a string like "72.05", not 72.05. Convert it with Number() or parseFloat() before it goes into the event.
- Watch the locale format. A European price shown as "1.234,56" means 1234.56. Pass that text straight into a conversion and the result is wrong, so build value from your raw backend numbers, not from the formatted price on the page.
- Send the discounted price. If a discount applies, Google says to set price to the discounted unit price and put the unit discount in the discount parameter.

## How to test GA4 ecommerce events

Do not assume the code works just because the browser console shows no errors. A missing parameter fails silently. Test each event, one at a time.

1. Open GTM Preview mode and walk through the funnel: list, product, cart, checkout, purchase. Our [GTM Preview mode debugging tips](/gtm-preview-mode-debugging/) show what to look for in each step.
2. For each dataLayer push, check that the event name is exact and the ecommerce object holds only the current event's data.
3. In GA4, open DebugView with debug mode on. The help page recommends it for checking data in real time.
4. Open each event and confirm currency, value, transaction_id and the items with their item_id.
5. Refresh the order confirmation page. The purchase event should not fire again, or at the very least it must send the same transaction_id so GA4 can deduplicate it.
6. Wait. Google says reports and explorations "can take up to 24 hours to populate" with ecommerce data. Then check the Ecommerce purchases and Monetization overview reports.

## Common mistakes with GA4 ecommerce events

- Custom event names. product_added or checkout_start will not fill the ecommerce reports. Use the 14 standard names exactly.
- No ecommerce: null before each push. Old fields leak into the next event.
- value as a string, or value without currency. Revenue goes missing or comes out wrong.
- Items with neither item_id nor item_name. GA4 needs one of them to know which product the event refers to.
- Missing or reused transaction_id on purchase. A page refresh can count one order twice. Google's own Q&A sample uses a fresh transaction ID for each test precisely so Analytics does not deduplicate test events.
- More than 200 items in one event. Split very large lists into several view_item_list events.
- Tax and shipping added into value. Google defines value as price times quantity summed over the items; tax and shipping have their own fields.
- No refund events. Returns stay counted as sales.

For tracking problems outside ecommerce, see our list of [common GTM mistakes that break tracking](/common-gtm-mistakes-tracking/).

## FAQ about GA4 ecommerce events

### What are the ecommerce events in GA4?

There are 14: view_item_list, select_item, view_item, add_to_wishlist, add_to_cart, view_cart, remove_from_cart, begin_checkout, add_shipping_info, add_payment_info, purchase, refund, view_promotion and select_promotion. Google documents them as recommended events in its Measure ecommerce guide.

### Are GA4 ecommerce events tracked automatically?

No. Google's help page says the events are not sent automatically, so you have to add them with gtag.js, GTM or your store platform. Shopify tracks some of them automatically through the Shopify Pixel.

### Is value required in GA4 ecommerce events?

The events reference marks value and currency as conditionally required. It says value is "typically required for meaningful reporting," and if you set value then currency is required for revenue metrics to be computed accurately.

### Do I need both item_id and item_name?

No. Each item needs only one of them, but Google recommends sending both. item_name also makes the reports much easier to read.

### Why push ecommerce: null before each event?

GTM merges each push into its data model instead of replacing the old ecommerce object. Clearing it first stops fields like transaction_id or an old items list from leaking into the next event.

### How many items can one GA4 ecommerce event include?

Up to 200 items per event, and up to 27 custom parameters inside the items array in addition to the standard item parameters.

### How long until ecommerce data shows in GA4 reports?

Events appear in DebugView in real time when debug mode is on. Reports and explorations can take up to 24 hours to show the data, according to Google.
