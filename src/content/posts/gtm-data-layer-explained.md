---
title: "GTM Data Layer Explained: Code, Variables and Examples"
slug: "gtm-data-layer-explained"
date: "2026-08-30T04:23:42"
updated: "2026-12-07T08:50:38+05:30"
author: "santajigade"
categories: ["development", "gtm"]
primaryCategory: "gtm"
tags: ["Google Tag Manager", "data layer", "dataLayer.push", "GA4 ecommerce"]
description: "The GTM data layer explained with real code: how dataLayer.push works, where the snippet goes, Data Layer Variables, merging and GA4 ecommerce examples."
focusKeyword: "GTM data layer"
takeaways:
  - "The GTM data layer is a JavaScript array called dataLayer. Your page pushes objects into it and Tag Manager reads them for triggers and variables."
  - "Create it with window.dataLayer = window.dataLayer || [] above the container snippet, and never reset it with = [] after GTM loads."
  - "GTM keeps only the latest value per key and merges objects and arrays recursively, so old keys stay until you overwrite them."
  - "Leave Data Layer Variables on Version 2 and read nested values with dots, such as ecommerce.items.0.price. Square brackets do not work."
  - "For GA4 ecommerce, push { ecommerce: null } before each ecommerce event so items from the last event do not leak into the next one."
image: "/wp-content/uploads/2026/08/GTM-data-layer.webp"
imageAlt: "GTM data layer"
words: 3002
views: 64
kind: "guide"
format: "md"
---

The GTM data layer is a JavaScript array called `dataLayer` that your website uses to hand information to Google Tag Manager. Your code pushes small objects into it, such as `{'event': 'login'}`, and GTM reads them to fire triggers and fill variables. Google's own [data layer developer guide](https://developers.google.com/tag-manager/devguide?hl=en) describes it as the object Tag Manager and gtag.js use to pass information to tags.

This guide shows what the array looks like, where the code goes, how GTM merges one push into the next, how Data Layer Variables read nested values and what a GA4 ecommerce push should contain. It also covers the mistakes that make values come out empty. If you are still setting up your first container, read our [beginner's guide to Google Tag Manager](/google-tag-manager-explained-for-beginners/) first, because this article builds on tags, triggers and variables.

## What is the GTM data layer?

In plain words, the data layer is a list of messages from your website to GTM. Each message is a JavaScript object made of key and value pairs: a key like `pageType` and a value like `"product"`. Simo Ahava puts it simply in his data layer explainer: `dataLayer` is a JavaScript array that holds data in key value pairs, where the keys are strings and the values can be any JavaScript type.

GTM treats that array as a queue. It handles each push in the order it arrives, first in, first out, and keeps a running record of the newest value for every key.

The point of the design is that the two sides stay separate. A developer pushes a structured event that says what happened (a form was sent, a video started, a checkout step finished) and does not need to know which marketing tags will use it. Whoever runs the container can then add, remove or change tags in GTM without touching the page code again.

That is also why the data layer scales well on a large site. One consistent push, wired once by a developer, can feed a dozen tags added over the next year, each reading a different part of the same object.

### Data layer vs scraping the page

Without a data layer, tags have to read values from the page itself: a price from a CSS class, a product name from a heading. Optimize Smart's data layer tutorial calls this DOM scraping and treats it as a short term fallback, because it breaks as soon as the page markup changes. A data layer stays the same when the design changes, so tags keep working.

| Approach | Where the value comes from | What breaks it | Best for |
|---|---|---|---|
| Data layer push | An object your code pushes on purpose | Renaming a key without telling the GTM admin | Ecommerce, logins, form results, anything important |
| DOM scraping | Text or attributes already on the page | Any redesign or change in HTML structure | Quick tests and sites where no developer is available |
| Built-in variables | Values GTM collects itself (Page URL, Click Text) | Limited to what GTM can detect on the page | Clicks, page paths, scroll and visibility |

## How to add the GTM data layer to your site (HTML code)

You do not need to install anything. One line of JavaScript creates the array if it does not exist yet and reuses it if it does.

```html
<head>
  <script>
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      'pageType': 'product',
      'visitorType': 'returning'
    });
  </script>
  <!-- Google Tag Manager container snippet goes below this -->
</head>
```

Google's guide says to create the data layer before the container snippet. Values you want available the moment the container loads must be pushed above the Tag Manager code. If they are pushed later, tags that fire on page load cannot see them.

### Placement checklist

- Put `window.dataLayer = window.dataLayer || [];` in the `<head>`, above the GTM container snippet.
- Push page level values (page type, logged in status, product ID) right after it, still above the container.
- Push interaction events (clicks, form results, add to cart) later, when the action actually happens.
- Repeat page level pushes on every page. Google notes that variables last only for the current page, so values you need across pages must be declared on each one.
- Use one data layer per page. GTM and gtag.js watch only the single `window.dataLayer` array, and extra arrays can stop tags from firing or lose data.

### Does every site need to declare it?

No. Optimize Smart notes that declaring the data layer is not mandatory, because the GTM snippet creates an empty one if none exists. You still want the line above if your page pushes values before the container loads, otherwise the first `push()` has no array to call and throws an error.

## How dataLayer.push works

A push is a plain JavaScript object. The only special key is `event`: when an object has one, GTM treats the push as an event that triggers can listen for. Everything else is data that variables can read.

```javascript
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  'event': 'newsletterSignup',
  'formLocation': 'footer'
});
```

A trigger set to listen for a custom event named `newsletterSignup` fires as soon as this push lands. A Data Layer Variable reading `formLocation` returns `footer` for any tag that trigger fires. There is no build step, framework or library involved.

Google's guide gives the two basic forms:

| You want to | Code | What GTM does |
|---|---|---|
| Send an event | `dataLayer.push({'event': 'event_name'});` | Creates an event a Custom Event trigger can match |
| Set a variable | `dataLayer.push({'variable_name': 'variable_value'});` | Stores the value for Data Layer Variables to read |
| Do both at once | `dataLayer.push({'event': 'login', 'method': 'email'});` | Stores the values and fires the event in one message |

### A button click example

The [custom event trigger help page](https://support.google.com/tagmanager/answer/7679219?hl=en) uses a button that pushes an event in its `onclick` handler:

```html
<a href="#" name="button1" onclick="dataLayer.push({'event': 'button1-click'});">Button 1</a>
```

You then create a Custom Event trigger with the event name `button1-click`. To send extra data with it, the same page pushes `dataLayer.push({'event':'button1-click','conversionValue':25});`. The trigger also has an optional regex mode, and Google warns that the regex `.*` makes the trigger run on every detected event.

For a full GA4 walkthrough of this pattern, see our guide to [GA4 custom event tracking with Google Tag Manager](/ga4-custom-event-tracking-google-tag-manager/).

### Virtual pageviews in single page apps

A single page application changes the route without reloading, so a normal pageview trigger never sees the new page. Pushing an event on each route change fixes that:

```javascript
window.dataLayer.push({
  'event': 'virtualPageview',
  'pagePath': '/pricing'
});
```

A pageview tag fired by a Custom Event trigger on `virtualPageview` can then record each screen.

### The events GTM pushes by itself

Your own pushes are not the only messages in the queue. The container adds its own, and they line up with the page view trigger types. Google's page view trigger help page lists them in this order:

| Trigger type | When it fires |
|---|---|
| Consent Initialization | Before any other trigger, so consent settings are honoured first |
| Initialization | Before all other triggers except Consent Initialization |
| Page View | As soon as the browser begins to load the page |
| DOM Ready | After the browser has finished building the page's HTML |
| Window Loaded | After the page and its images and scripts have fully loaded |

Optimize Smart adds that the container sends `gtm.js`, then `gtm.dom`, then `gtm.load`, and that missing events point to a broken container or data layer.

![Five steps showing how a GTM data layer event travels from dataLayer.push to a trigger, a variable and a tag](/images/infographics/ig-gtm-data-layer-explained-1.webp)

## How GTM merges pushes: the data model

This is the part most tutorials skip, and it explains most strange values. The `dataLayer` array on the page keeps every push. GTM's internal data model is something else: it keeps only the latest value for each key. In his [article on the GTM data model](https://www.simoahava.com/analytics/google-tag-manager-data-model/), Simo Ahava writes that only the most recent value is stored in the data model.

What happens when a new push uses a key that already exists depends on the types:

| Old value | New value | Result in the data model |
|---|---|---|
| String, number or boolean | Same type | New value replaces the old one |
| Any type | A different type | Old value is completely overwritten |
| Plain object | Plain object | Recursive merge: shared keys are updated, other keys are kept |
| Array `[1, 2, 3]` | Array `[4, 5]` | Merged by index, giving `[4, 5, 3]` |

So a new push does not wipe out keys an earlier push set. If the homepage pushes `{'user': {'tier': 'free'}}` and a later push on the same page sends `{'user': {'tier': 'pro'}}`, the data model now says `pro`, while an `ecommerce` key pushed earlier is still readable. That carry over is useful for state such as a logged in user, and dangerous for things like product lists.

The array rule matters most. If one push holds three products and the next holds two, a recursive merge leaves the third product from the old list in place. This is the reason Google asks you to clear the ecommerce object, covered below.

### How to clear a value

Removing a key from the array does not clear the data model. Simo Ahava's advice is to push `undefined` as the value of the key:

```javascript
window.dataLayer.push({ 'formLocation': undefined });
```

### Never reassign the array

Google's guide warns against writing `dataLayer = [{'item': 'value'}]`, because it overwrites existing values. In particular, never reset `window.dataLayer = []` after GTM has loaded. Always use `push()`.

## Data Layer Variables: reading values in GTM

Tags cannot read the array directly. You create a Data Layer Variable for each key you need, in **Variables > New > Data Layer Variable**. The [Data Layer Variable help page](https://support.google.com/tagmanager/answer/6164391?authuser=3) says to enter the key exactly as it is written in the code, such as `bookTitle`, not `book title`.

Names are case sensitive. As Analytics Mania's guide to pulling data from the data layer puts it, `pagePostAuthor` is not the same as `pagepostauthor`. The array name is case sensitive too: Google points out that `datalayer.push` fails while `dataLayer.push` works.

### Reading nested values with dot notation

Real pushes are rarely flat, and an ecommerce event nests a whole list of products under one key. A Data Layer Variable reaches into that structure with dots, walking one segment at a time:

| Value you want | Data Layer Variable Name |
|---|---|
| A top level key | `event` |
| A key inside an object | `user.tier` |
| The first product's name | `ecommerce.items.0.item_name` |
| The second product's price | `ecommerce.items.1.price` |

Square brackets do not work here. Simo Ahava explains that JavaScript's `Array[0].name` becomes `Array.0.name` in GTM, and that you need dot notation all the way through. Analytics Mania confirms that `items[0]` will not work. Array positions start at 0.

The small function below copies how that path lookup works. We ran it against a sample data layer state with five test cases:

```javascript
function resolvePath(state, path) {
  return path.split('.').reduce(
    (cur, seg) => (cur == null ? undefined : cur[seg]),
    state
  );
}
```

![Terminal output of five dot notation lookups against a sample GTM data layer state, including a nested key, two array indexes and a missing path that returns undefined](/images/infographics/ig-gtm-data-layer-explained-3.webp)

A path that does not exist returns `undefined`, which is exactly what you see in Preview mode when a variable name has a typo.

### Version 1 vs Version 2

Every Data Layer Variable has a version setting. Google's advice is short: in most cases, leave it on the default, Version 2.

Simo Ahava's [explanation of the two versions](https://www.simoahava.com/gtm-tips/data-layer-variable-versions-explained) shows the difference. Version 1 reads only the top level key of the most recent push and cannot reach nested keys. A name like `product.price` works in Version 1 only if the dots are literal characters in the key name. When a later push uses the same key, the earlier information is completely overwritten.

Version 2 recursively merges each new push with what is already stored, which is the data model behaviour described above. Simo suggests Version 1 for one narrow case: a Custom JavaScript Variable that should see only the ecommerce payload pushed most recently. Version 2 suits building up state, such as a user object that updates as API calls finish.

![Comparison table of Data Layer Variable Version 1 and Version 2 in Google Tag Manager](/images/infographics/ig-gtm-data-layer-explained-2.webp)

## GTM data layer examples for GA4 ecommerce

GA4 ecommerce is the most common use of a nested data layer. Google's [GA4 ecommerce guide for Tag Manager](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?client_type=gtm) lists the events it supports: view_item_list, select_item, view_item, add_to_cart, add_to_wishlist, view_cart, remove_from_cart, begin_checkout, add_shipping_info, add_payment_info, purchase, refund, view_promotion and select_promotion.

### Add to cart

```javascript
window.dataLayer.push({ ecommerce: null });  // Clear the previous ecommerce object.
window.dataLayer.push({
  event: 'add_to_cart',
  ecommerce: {
    currency: 'USD',
    value: 59.99,
    items: [{
      item_id: 'SKU1234',
      item_name: 'Running Shoes',
      price: 59.99,
      quantity: 1
    }]
  }
});
```

The first line is Google's own pattern. Pushing `ecommerce: null` before each ecommerce event clears the previous object, so the index merge from the last section cannot leave old products inside the new event.

### Purchase

A purchase uses the same shape with a few more fields. Google's example includes a `transaction_id`, `value`, `tax`, `shipping`, `currency` and `coupon`:

```javascript
window.dataLayer.push({ ecommerce: null });
window.dataLayer.push({
  event: 'purchase',
  ecommerce: {
    transaction_id: 'T_12345',
    value: 72.05,
    tax: 3.60,
    shipping: 5.99,
    currency: 'USD',
    coupon: 'SUMMER_SALE',
    items: [{
      item_id: 'SKU1234',
      item_name: 'Running Shoes',
      price: 59.99,
      quantity: 1
    }]
  }
});
```

The same guide sets two limits. Each item needs only `item_id` or `item_name`, though Google recommends both, and the `items` array can hold up to 200 elements.

To send this to GA4, open your GA4 Event tag, go to **More Settings > Ecommerce**, tick **Send Ecommerce data** and set **Data Source** to **Data Layer**. Our post on [GA4 ecommerce events with real code examples](/ga4-ecommerce-events-examples/) walks through the other events one by one.

Using GA4's own schema for every ecommerce event, rather than a new shape per event, keeps the setup maintainable as the number of tracked events grows into the dozens. It also saves remapping work inside every tag.

## How to check the data layer

You can see what the page actually pushed in two places.

1. **Browser console.** Open DevTools, go to Console and type `dataLayer` (or `console.log(window.dataLayer)`). You see every push in order. This is often the fastest way to confirm the data layer received the object a developer thinks they sent.
2. **GTM Preview mode.** Click Preview in your container and open your site. Google's Tag Manager help says the debug view lists every event pushed to the data layer in the order it was pushed, and the Data Layer tab shows the exact message object for the selected event.

When a variable shows `undefined` in Preview, Analytics Mania suggests checking for a case mismatch, a typo, the wrong structure, or timing: if the data is pushed after the tag fires, the variable will be empty. Our list of [GTM Preview mode debugging tips](/gtm-preview-mode-debugging/) goes deeper into reading the event timeline.

## Common GTM data layer mistakes

Most data layer problems come from a handful of causes, each with a simple fix.

| Mistake | What you see | Fix |
|---|---|---|
| Pushing before the array exists | A JavaScript error, no event in GTM | Create the array with `window.dataLayer = window.dataLayer \|\| [];` first |
| Page values pushed below the container | Variables are empty on Page View tags | Move the push above the container snippet |
| `datalayer` or another wrong case | Pushes silently go nowhere | Use `dataLayer` exactly |
| Resetting with `dataLayer = []` | Earlier values vanish, tags misfire | Only ever use `push()` |
| Mixed names (`visitorType` vs `visitor_type`) | Variables work on some pages and not others | Pick one name per concept, as Google recommends |
| Square brackets in the variable name | `undefined` in Preview | Use dots: `items.0.price` |
| No `ecommerce: null` before ecommerce events | Old products appear in new events | Clear the ecommerce object before each push |
| Expecting values to carry to the next page | Values missing after navigation | Push page level values on every page |

Two more come from timing. Google notes that pushes from page code, custom templates or Custom HTML tags are queued after pending messages, so an updated value may not be ready for the very next event. Pair the value with its own event name and fire the tag on a Custom Event trigger. Also keep one naming style for events: mixing camelCase and snake_case makes triggers harder to audit later.

For problems outside the data layer, such as duplicate tags, loose triggers and consent gaps, see [common GTM mistakes that break tracking](/common-gtm-mistakes-tracking/).

### Renaming the data layer

Sometimes another script on the page already uses `dataLayer`. Google lets you rename it by changing only the last argument of the container snippet, for example from `'dataLayer'` to `'myNewName'`, while leaving your `GTM-XXXXXX` ID as it is. After that, every push must use the new name, such as `window.myNewName.push(...)`.

## Server-side tagging and the data layer

Moving to server-side tagging does not replace the data layer. In a server-side setup, web tags in your browser container still read the data layer and send events to a server container, which forwards them to GA4 and other platforms. A clean data layer is still the starting point. Our guide on [what server-side tagging is](/what-is-server-side-tagging-guide/) explains the setup without code.

## FAQ about the GTM data layer

### What is a data layer in Google Tag Manager?

It is a JavaScript array named `dataLayer` that your website pushes objects into. Tag Manager reads each push to fire triggers and fill variables, so tags get values from your code instead of from the page's HTML.

### What is the difference between the data layer and dataLayer.push?

The data layer is the array itself. `dataLayer.push()` is the method you call to add a new object to it. Google recommends always pushing rather than assigning the array again, because reassigning overwrites existing values.

### Where should the data layer code go?

In the `<head>`, above the GTM container snippet. Values pushed there are available as soon as the container loads. Interaction events are pushed later, at the moment the action happens.

### Does a new push overwrite everything already there?

No. GTM's data model keeps the newest value per key and merges objects and arrays recursively, so keys from earlier pushes stay readable. Only the keys a new push sets are updated.

### What is a Data Layer Variable?

It is a user defined variable in GTM that reads one key from the data layer. You enter the key exactly as written in the code, using dots for nested values such as `ecommerce.items.0.price`, and leave the version on Version 2 in most cases.

### How do I see what is in the data layer?

Type `dataLayer` in the browser console to see every push, or open GTM Preview mode, pick an event in the timeline and look at the Data Layer tab.

### Do I need a developer to set up a data layer?

For simple page values, basic HTML and JavaScript knowledge is enough, according to Optimize Smart. Ecommerce data layers usually need a developer, because product and order values come from the site's server side code.
