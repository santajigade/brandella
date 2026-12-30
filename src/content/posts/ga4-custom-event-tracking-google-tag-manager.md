---
title: "GA4 Custom Event Setup in Google Tag Manager, Step by Step"
slug: "ga4-custom-event-tracking-google-tag-manager"
date: "2026-08-02T08:46:42"
updated: "2026-12-30T12:52:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "seo"
description: "Build a GA4 custom event in Google Tag Manager: dataLayer code, trigger, variables, GA4 Event tag, DebugView tests, custom dimensions, limits and naming."
focusKeyword: "custom event"
takeaways:
  - "A GA4 custom event needs three parts in Google Tag Manager: a dataLayer.push() on your site, a Custom Event trigger and a GA4 Event tag."
  - "The trigger's event name must match the dataLayer event value exactly, because GTM matching is case sensitive."
  - "Parameters only show up in GA4 reports after you register them as custom dimensions or metrics."
  - "GA4 event names are case sensitive, start with a letter, use only letters, numbers and underscores, and stop at 40 characters."
  - "Google says an existing automatic or recommended event is always better, so build a custom event only when none fits."
image: "/wp-content/uploads/2026/08/custom-event.webp"
imageAlt: "custom event"
words: 2042
views: 90
kind: "guide"
format: "md"
---

A custom event in GA4 is an event you define yourself to record an interaction that matters to your business and that GA4 does not collect on its own. In Google Tag Manager you build one in three parts: your site pushes the event into the dataLayer, a Custom Event trigger catches it, and a GA4 Event tag sends it to your property with the parameters you choose.

This guide is the hands on half of the topic. It gives you the code, every GTM setting, how to test in Preview and DebugView, how to make parameters show up in reports, and the limits and naming rules that quietly break custom events. If you are still deciding which events deserve to count as key events, read our [GA4 events vs key events and conversions guide](/ga4-events-vs-conversions-difference/) first.

## Do you need a custom event at all?

Check what GA4 already collects before you write any code. Google's own [custom events help page](https://support.google.com/analytics/answer/12229021) is blunt about it: "It's always better to use an existing event", meaning an automatically collected or recommended one, because those come with defined parameters and work in more reports.

Run through this order:

1. **Automatic and enhanced measurement events.** Page views, scrolls, outbound clicks, file downloads and video engagement are already tracked once enhanced measurement is on. Our [GA4 enhanced measurement guide](/ga4-enhanced-measurement-explained/) lists what each one records.
2. **Recommended events.** Google publishes names such as `sign_up` and the ecommerce set. If you sell online, use the names in our [GA4 ecommerce events guide](/ga4-ecommerce-events-examples/) rather than inventing your own `checkout_done`.
3. **Custom events.** Only when nothing above fits. Typical cases are interactions unique to your product, such as expanding a pricing comparison table or finishing a multi step configurator.

There is one more trap. The same Google page warns that if you create an event both in code and in the GA4 interface for the same action, you can count it twice. Pick one place per action.

## How a custom event travels from click to report

A visitor does something: clicks a button, submits a form, finishes a video. A small JavaScript snippet pushes that moment into the dataLayer. A Custom Event trigger in GTM is listening for that exact event name, and when it hears it, it fires your GA4 Event tag, which sends the event and its parameters to your property.

![Six steps to build a GA4 custom event in Google Tag Manager, from dataLayer push to custom dimensions](/images/infographics/ig-ga4-custom-event-tracking-google-tag-manager-1.webp)

The walkthrough below uses one running example: a SaaS sign up form. When registration succeeds, we want a GA4 event called `sign_up` with two parameters, `plan` and `user_type`.

## Step 1: push the event to the dataLayer

Every custom event starts with a `dataLayer.push()` call, as Google's [Tag Manager data layer documentation](https://developers.google.com/tag-platform/tag-manager/datalayer) describes. You either write it into your site's code or fire it from a form library's success callback.

```js
window.dataLayer = window.dataLayer || [];
dataLayer.push({
  'event': 'registrationComplete',
  'plan': 'pro_monthly',
  'user_type': 'new'
});
```

Fire it only when the registration really succeeds, not when the button is clicked. A click on a form with an error is not a sign up.

Send the context with the event, not just the name. [CustomerLabs' guide to sending events to GTM](https://www.customerlabs.com/blog/send-event-to-google-tag-manager-setup/) points out that variables such as a product ID or page URL are what make the reports useful later. An event that only says "something happened" answers very few questions.

Use `dataLayer.push()` even if a developer offers to call gtag directly. [TAGGRS' GTM data layer documentation](https://taggrs.io/docs/server-side-tracking/setup/gtm-data-layer) notes that routing events through the dataLayer keeps the setup portable, whether the container later moves to server side tracking or stays in the browser. Our [server side tagging guide](/what-is-server-side-tagging-guide/) explains that move in plain terms.

Here is a second push for the product interaction mentioned earlier, so you can see the pattern with different data:

```js
dataLayer.push({
  'event': 'pricingTableExpand',
  'table_name': 'compare_plans',
  'section': 'pricing_page'
});
```

## Step 2: create the Custom Event trigger

In GTM, go to Triggers, click New and pick Custom Event as the type. [Analytics Mania's custom event trigger guide](https://www.analyticsmania.com/post/google-tag-manager-custom-event-trigger/) stresses the one rule that matters here: the event name in the trigger must match the `event` value in your push exactly, because GTM's matching is case sensitive. `registrationcomplete` will never fire on `registrationComplete`.

| GTM setting | Value for the example |
|---|---|
| Trigger type | Custom Event |
| Event name | registrationComplete |
| This trigger fires on | All Custom Events |
| Trigger name (your label) | CE - registrationComplete |

## Step 3: create a Data Layer Variable for each parameter

GTM cannot read `plan` or `user_type` until you tell it where to look. Create one variable per parameter:

| Field | Value |
|---|---|
| Variable type | Data Layer Variable |
| Data Layer Variable Name | plan |
| Variable name in GTM | DLV - plan |

Repeat it for `user_type`, and for every other key you push. The Data Layer Variable Name has to match the key in the push exactly. The name in GTM is only your label, and a fixed prefix such as `DLV -` keeps a long variable list readable.

## Step 4: build the GA4 Event tag

This tag is what actually sends data to Google Analytics.

1. In GTM, go to Tags, click New and choose Google Analytics: GA4 Event as the tag type.
2. Point it at your property's Measurement ID. Older containers did this by selecting the existing GA4 Configuration tag. Either way, a wrong ID is a common setup error that, as [DataTrue's GA4 event tracking guide](https://datatrue.com/en/ga4-event-tracking-set-up/) notes, silently stops events from ever reaching the property.
3. Enter `sign_up` as the event name.
4. Under event parameters, add `plan` with the value `{{DLV - plan}}` and `user_type` with `{{DLV - user_type}}`.
5. Under Triggering, select CE - registrationComplete.
6. Save, but do not publish yet.

### The dataLayer event name and the GA4 event name are different things

They do not have to match, and mixing them up causes a lot of confusion. [Owntag's custom event tracking guide](https://www.owntag.eu/blog/custom-event-tracking-ga4/) explains that the dataLayer event name is internal: it only fires the GTM trigger and never appears in GA4 reports.

The GA4 event name, the one you type into the tag, is what shows up in your reports. That is why the example pushes `registrationComplete` but sends `sign_up`, which is Google's recommended name for this action.

| | dataLayer event name | GA4 event name |
|---|---|---|
| Where it is set | In the `dataLayer.push()` code | In the GA4 Event tag |
| Who sees it | GTM only, to fire the trigger | Everyone reading GA4 reports |
| Example | registrationComplete | sign_up |
| Naming rules | Your own convention; must match the trigger exactly | GA4 rules: letters, numbers, underscores, start with a letter, 40 characters |

## Step 5: test in Preview mode, then DebugView

Click Preview in GTM and complete a test sign up on your site. Analytics Mania's guide describes what to look for: `registrationComplete` appears in the event list on the left. Click it to confirm your GA4 Event tag actually fired, and check that the variables hold the values you pushed, such as `pro_monthly` for `DLV - plan`.

Then open DebugView in GA4. The `sign_up` event should arrive with both parameters and the right values. Only after both checks pass should you publish the container to real visitors.

After publishing, the Realtime report shows the event within minutes. Standard reports can take up to 24 hours, so an empty Events report the same afternoon is normal and not a sign that something is broken.

## Step 6: register parameters you want to see in reports

This is the step most tutorials skip, and it is why people say "my parameters are missing". GA4 collects the `plan` value, but per Google's [custom events help page](https://support.google.com/analytics/answer/12229021), you need to create a custom dimension or metric for a parameter before its values appear in reports.

Create one custom dimension for `plan` and another for `user_type`. Our [custom dimensions in GA4 guide](/custom-dimensions-in-ga4/) walks through the screens.

Watch the cardinality. The same Google page flags a dimension with more than 500 unique values as high cardinality. `plan` with four or five values is fine. A parameter holding an email address, order ID or timestamp is not something to register.

## GA4 custom event limits

Google lists the limits on its [event collection limits page](https://support.google.com/analytics/answer/9267744). Check your tracking plan against them before you build ten events.

| What | Limit for web data streams |
|---|---|
| Distinct event names | No limit on web (apps: 500) |
| Event name length | 40 characters |
| Parameters per event | 25 |
| Parameter name length | 40 characters |
| Parameter value length | 100 characters |
| Exceptions to value length | page_title 300, page_referrer 420, page_location 1,000 |
| User properties | 25 per property |
| User property name / value | 24 characters / 36 characters |

![GA4 custom event limits: 40 character event names, 25 parameters, 100 character values and 25 user properties](/images/infographics/ig-ga4-custom-event-tracking-google-tag-manager-2.webp)

Watch the 100 character value limit in particular. A parameter carrying a full product name or a long search query can easily go past it, so send short codes rather than long text.

## Naming rules for a GA4 custom event

Google's [event naming rules](https://support.google.com/analytics/answer/13316687) are short:

- Names are case sensitive, so `Sign_Up` and `sign_up` are two separate events.
- A name must start with a letter.
- Use only letters, numbers and underscores. No spaces.
- Do not reuse reserved names such as `page_view`, `scroll`, `click`, `file_download`, `form_start`, `form_submit`, `session_start`, `user_engagement` or `first_visit`.
- Parameter names cannot start with `_`, `firebase_`, `ga_`, `google_` or `gtag`.

Here is how a few candidate names fare against those rules:

| Proposed name | Valid? | Why |
|---|---|---|
| Pricing Table Expand | No | Contains spaces |
| 2step_config_done | No | Starts with a number |
| click | No | Reserved name |
| pricing_table_expand | Yes | Letters and underscores, starts with a letter |
| configurator_complete | Yes | Clear, under 40 characters |
| ga_plan (as a parameter) | No | Parameter names cannot start with ga_ |

Lowercase with underscores (snake case) matches Google's own recommended events, which makes life easier for the next analyst. Keep a simple reference sheet with every dataLayer event name, its GTM trigger and its GA4 event name. Owntag recommends exactly this to stop naming drift once several people start adding tracking.

## Why a custom event does not show up

Most problems fall into a handful of causes. Work down this table before rebuilding anything.

| Symptom | Likely cause | Fix |
|---|---|---|
| Trigger never fires in Preview | Event name in the trigger does not match the push (case or spelling) | Copy the exact value from the Preview event list into the trigger |
| Tag fires but nothing in DebugView | Wrong Measurement ID in the tag | Check the ID against the property's web data stream |
| Parameter empty in DebugView | Data Layer Variable Name does not match the pushed key | Fix the variable name, then test again |
| Event in DebugView, missing in reports | Standard reports lag up to 24 hours | Check Realtime now and the Events report tomorrow |
| Parameter collected but not in reports | Not registered as a custom dimension | Create the custom dimension |
| Counts look doubled | Two GA4 Event tags on one trigger, often left over from testing, or the same event also created in the GA4 interface | Keep one tag and one source per action |
| Event rejected or renamed | Name breaks a rule: space, leading number, reserved name | Rename to snake case under 40 characters |

If the event is a button click on a normal page, you may not need a developer at all. Our guide to [tracking button clicks in GA4 with GTM](/track-button-clicks-ga4/) uses GTM's built in click triggers instead of a dataLayer push.

## From custom event to key event

Once `sign_up` arrives cleanly for a few days, you can mark it as a key event, the name GA4 now uses for what used to be called conversions. Google's [key events help page](https://support.google.com/analytics/answer/13128484) says you do this in Admin, under Data display, Events, by clicking the star next to the event (you need the Editor role). A standard property allows up to 30 key events.

Marking it only counts sign ups from that moment on, not for past dates. Whether `sign_up` deserves the star, and whether it should go on to become a Google Ads conversion for bidding, is a business decision rather than a GTM setting. Our [GA4 events vs key events and conversions guide](/ga4-events-vs-conversions-difference/) works through that choice with an example store. For the full list of automatically collected and recommended events, see Google's [GA4 events overview](https://support.google.com/analytics/answer/9267735).
