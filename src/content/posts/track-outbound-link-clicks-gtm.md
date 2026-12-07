---
title: "Track Outbound Link Clicks in GTM and GA4: 2026 Guide"
slug: "track-outbound-link-clicks-gtm"
date: "2026-09-01T04:42:52"
updated: "2026-12-07T08:46:06+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
tags: ["Google Tag Manager", "GA4", "outbound links", "click tracking"]
description: "Track outbound link clicks in GA4 with Enhanced Measurement or a GTM trigger: setup steps, Wait for Tags, reports, custom dimensions and fixes."
focusKeyword: "outbound link clicks"
takeaways:
  - "GA4 Enhanced Measurement already records outbound link clicks as an event called click, with outbound set to true and the link URL and domain attached."
  - "Build a GTM setup when you need the link text, your own event name, tighter domain rules or Wait for Tags on same tab links."
  - "In GTM, use an Element URL variable set to Is Outbound with a Click, Just Links trigger, and list your own subdomains as Affiliated Domains."
  - "Register link_url as an event scoped custom dimension or use an Exploration, because the standard click report does not show which links were clicked."
  - "Turn off the Enhanced Measurement outbound toggle once a GTM tag replaces it, or every outbound click gets counted twice."
image: "/wp-content/uploads/2026/09/outbound-link-clicks.webp"
imageAlt: "outbound link clicks"
words: 3167
views: 53
kind: "guide"
format: "md"
---

You can track outbound link clicks in two ways. The quick one is GA4's Enhanced Measurement, which logs every click to another website as an event called `click` with no code. The other is a Google Tag Manager setup (an Is Outbound variable, a Just Links trigger and a GA4 Event tag), and that one gives you link text, your own event name and better control over timing.

This guide covers both. You will see what GA4 collects on its own, how to build the GTM version step by step, where the data shows up in reports, and the mistakes that cause missing or doubled outbound link clicks. If you are new to containers and tags, read our [Google Tag Manager guide for beginners](/google-tag-manager-explained-for-beginners/) first.

## What are outbound link clicks?

An outbound link click happens when a visitor clicks a link that takes them to a different website. Google's [About outbound clicks](https://support.google.com/analytics/answer/13566436?hl=en) page says any link counts, whether it sits in body text or is styled as a button.

Some typical examples:

- An affiliate link to a store or a SaaS signup page
- A "Book a call" button that opens a client's booking site
- A link to a partner, a source you cite, or a social profile
- A "Download on the App Store" badge

On an affiliate site, a referral program or a lead generation page, these clicks are often the conversion itself. Once the visitor leaves, the outbound click is the last thing your analytics records about them.

### What does not count as outbound

Not every link that leaves the page is outbound in GA4's eyes. [Google's Enhanced Measurement reference](https://support.google.com/analytics/answer/9216061?hl=en) says links to domains set up for cross-domain measurement do not trigger outbound click events, because GA4 treats them as part of your site. Our [cross domain tracking guide](/cross-domain-tracking-ga4-setup-guide/) explains how to set that list up.

Email and phone links are a grey area. [KRM Digital's outbound clicks guide](https://krmdigital.uk/blog/outbound-clicks-in-ga4/) says outbound tracking "won't track email and telephone clicks", and Simo Ahava notes that GTM's Is Outbound check needs a valid URL, so `mailto:` and `javascript:void(0)` links are not treated as outbound. Analytics Mania still reports seeing `mailto:`, `tel:` and `javascript:void(0)` values turn up in click data, so filter them out when you build reports.

## Option 1: Track outbound link clicks with GA4 Enhanced Measurement

If you only want totals and destination URLs, you may not need GTM at all. Enhanced Measurement is a set of automatic events in GA4, and outbound clicks is one of them. Our [GA4 Enhanced Measurement guide](/ga4-enhanced-measurement-explained/) covers the other six.

### How to turn it on

[Analytics Mania's outbound clicks walkthrough](https://www.analyticsmania.com/post/where-to-find-outbound-click-data-in-google-analytics-4/) gives the path:

1. In GA4, open **Admin**, then **Data streams**, and pick your web stream.
2. Make sure **Enhanced measurement** is on, then click the gear icon.
3. Check that **Outbound clicks** is switched on and save.

According to Google, no page code changes are needed. When Enhanced Measurement is on, Analytics detects outbound clicks and fills in the link dimensions for you. Give it around 24 hours before new data appears in standard reports.

### What GA4 collects for each outbound click

Google's reference says the event fires "each time a user clicks a link that leads away from the current domain." The event name is plain `click`, not something like `outbound_click`, and it carries these parameters:

| Parameter | What it holds | Example |
|---|---|---|
| `link_url` | Full destination URL | https://partner-site.com/pricing |
| `link_domain` | Destination domain | partner-site.com |
| `link_classes` | The link's class attribute | btn btn-primary |
| `link_id` | The link's id attribute | hero-cta |
| `outbound` | Boolean flag for outbound links | true |

Notice what is missing: `link_text`. In Google's list, link text only shows up for file download events, not outbound clicks. [Analytics Mania confirms](https://www.analyticsmania.com/post/where-to-find-outbound-click-data-in-google-analytics-4/) that link text is missing from outbound click data, and its fix is to switch off the automatic version and build your own in GTM.

### Limits of the automatic version

Enhanced Measurement falls short in four places:

- **No link text.** If one page links to the same partner three times, you can't tell the header button from the footer link.
- **Generic event name.** Every outbound click is just `click`, so you have to filter on `outbound` = true wherever you report.
- **No timing control.** You can't make the browser wait for the hit before it opens the new page.
- **Domain rules are fixed.** Only your cross-domain list decides what counts as internal.

If none of that bothers you, stop here and skip to the reporting section. If any of it does, build the GTM version below.

## Option 2: Track outbound link clicks with Google Tag Manager

The GTM method uses a built-in auto-event variable that checks whether a clicked link points to another domain. [Simo Ahava's outbound link tip](https://www.simoahava.com/gtm-tips/track-outbound-links-google-tag-manager/) is the standard reference for this setup, and the steps below follow it.

![Six steps to track outbound link clicks in Google Tag Manager, from enabling click variables to testing in Preview mode](/images/infographics/ig-track-outbound-link-clicks-gtm-1.webp)

### Step 1: Enable the built-in click variables

In GTM, go to **Variables**, click **Configure** under Built-In Variables, and tick the Clicks group. [Google's built-in variables page](https://support.google.com/tagmanager/answer/7182738?hl=en) lists six of them, each reading a key that click triggers push to the data layer:

| Variable | Data layer key | Use for outbound links |
|---|---|---|
| Click URL | `gtm.elementUrl` | The destination, sent as `link_url` |
| Click Text | `gtm.elementText` | The anchor text, sent as `link_text` |
| Click ID | `gtm.elementId` | Tells two links to the same place apart |
| Click Classes | `gtm.elementClasses` | Filters by button style or section |
| Click Target | `gtm.elementTarget` | Shows whether the link opens a new tab |
| Click Element | `gtm.element` | The clicked DOM element, for custom JavaScript |

To see how these keys land in the data layer, read our [GTM data layer guide](/gtm-data-layer-explained/).

### Step 2: Create the Is Outbound variable

Go to **Variables**, then **New**, and pick **Auto-Event Variable**. Set:

- **Variable Type:** Element URL
- **Component Type:** Is Outbound
- **Affiliated Domains:** any other domains you own, comma separated
- **Name:** Is Outbound Link

The variable returns `true` when the clicked link points away from the domain where the container runs, and `false` otherwise.

### Step 3: Add your affiliated domains

This step stops your own properties from being counted as outbound link clicks. If your blog links to `shop.yoursite.com`, `docs.yoursite.com` or a separate booking domain you own, list them under Affiliated Domains. Type the bare domain with no `https://` in front.

Any domain you leave off will be reported as outbound. On a site with a separate checkout domain, that can quietly turn your top conversion path into "traffic you sent away".

### Step 4: Create the Just Links trigger

Go to **Triggers**, then **New**, and choose **Click, Just Links**. [Google's click trigger help](https://support.google.com/tagmanager/answer/7679320?hl=en) explains that Just Links listens only for clicks on HTML `<a>` elements, while All Elements catches clicks on anything, including images and buttons.

Use these settings:

| Setting | Value | Why |
|---|---|---|
| Trigger type | Click, Just Links | Only `<a>` links have a destination URL |
| Wait for Tags | On, max wait time 2000 ms | Gives the hit time to send on same tab links |
| Check Validation | Off to start | When on, tags fire only if the click is a "valid action" |
| This trigger fires on | Some Link Clicks | So it never fires on internal links |
| Condition | Is Outbound Link equals true | The outbound check from Step 2 |

The 2000 millisecond value comes from the examples in [Google's own event tracking help](https://support.google.com/tagmanager/answer/6106716?hl=en), which enables Wait for Tags and disables Check Validation for link clicks.

When you tick Wait for Tags or Check Validation, GTM shows an extra "Enable this trigger when" condition. Simo Ahava explains in his [trigger enabling tip](https://www.simoahava.com/gtm-tips/enable-fire-triggers-google-tag-manager/) that this decides which pages the trigger works on in the first place. Set it to Page URL matches RegEx `.*` to cover every page.

### Step 5: Create the GA4 Event tag

Go to **Tags**, then **New**, and pick **Google Analytics: GA4 Event**. Enter your measurement ID or pick your Google tag, then set:

- **Event name:** `outbound_click` (or reuse `click` if you want it to match the automatic event)
- **Event parameters:**

| Parameter name | Value | Example |
|---|---|---|
| `link_url` | `{{Click URL}}` | https://partner-site.com/pricing |
| `link_text` | `{{Click Text}}` | See their pricing |
| `link_domain` | `{{Link Domain}}` (custom variable below) | partner-site.com |
| `link_id` | `{{Click ID}}` | hero-cta |

Attach the Just Links trigger from Step 4 and save. Using the same parameter names as the automatic event lets you compare the old and new data side by side while you switch over. Our [GA4 custom event tracking guide](/ga4-custom-event-tracking-google-tag-manager/) covers the GA4 Event tag in more depth.

GTM has no built-in variable for the domain alone, so add a small Custom JavaScript variable named **Link Domain**:

```javascript
function () {
  var url = {{Click URL}};
  try {
    return new URL(url).hostname.replace(/^www\./, '');
  } catch (e) {
    return undefined;
  }
}
```

The `www.` strip matters. Without it, `www.partner-site.com` and `partner-site.com` show up as two rows in your reports.

### Step 6: Test, publish and remove duplicates

Click **Preview** in GTM and open your site. [Measureschool's outbound link guide](https://measureschool.com/track-outbound-link-clicks/) suggests a simple test: click an internal link first (the tag should not fire), then an outbound link (it should). Our [GTM Preview mode guide](/gtm-preview-mode-debugging/) has more debugging tips.

Then check in GA4. Under **Admin**, open **DebugView** and look for your event with the right `link_url` and `link_text` values. When it works, publish the container.

Last, go back to the Enhanced Measurement settings and switch off **Outbound clicks**. [Analytics Mania advises](https://www.analyticsmania.com/?p=29581) doing this whenever GTM takes over, or each click will be counted twice.

## The Wait for Tags problem: why outbound clicks go missing

When a visitor clicks a link that opens in the **same tab**, the browser starts loading the new page right away. If the GA4 hit has not been sent yet, it can be cut off, and the click never reaches your reports.

Wait for Tags fixes that. Google's help says it holds the link's action until all tags have fired or the max wait time has passed. Set the cap too short and slow connections lose hits. Set it too long and visitors notice a pause. The 2000 ms in Google's examples is a ceiling, not a fixed delay: the browser moves on as soon as the tags finish.

Some things to know:

- Links that open in a **new tab** (`target="_blank"`) leave your page open, so the hit has time to send anyway.
- [GTM Helper's outbound guide](https://gtmhelper.pages.dev/blog/track-outbound-links-gtm) points out that All Elements triggers do not support Wait for Tags, which is one more reason to use Just Links.
- Simo Ahava warns that Wait for Tags "can be hazardous in some contexts (e.g. a React-driven single-page site)" because it does invasive things to make sure tags send. If links break on a single page app, untick Wait for Tags and Check Validation first.

### A browser level alternative: sendBeacon

If you send hits with your own code, the browser has an API built for this. The [W3C Beacon specification](https://w3c.github.io/beacon) describes `navigator.sendBeacon()` as "asynchronous and non-blocking delivery of data", and says these requests "do not block or compete with time-critical work".

The same spec warns developers to "avoid relying on unload event because it will not fire whenever a page is in a background state", and calls `visibilitychange` "the only event that is guaranteed to fire on mobile devices when the page transitions to background state". A simple pattern looks like this:

```javascript
document.addEventListener('visibilitychange', function () {
  if (document.visibilityState === 'hidden') {
    navigator.sendBeacon('/collect-outbound', JSON.stringify(pendingClicks));
  }
});
```

For most GA4 setups you will never need this, because Wait for Tags handles the common case. It is useful when you also log outbound link clicks to your own server, for example to reconcile affiliate payouts.

## Enhanced Measurement or GTM: which should you use?

![Comparison of GA4 Enhanced Measurement and a custom Google Tag Manager setup for outbound link clicks](/images/infographics/ig-track-outbound-link-clicks-gtm-2.webp)

Use this quick decision check:

- **Use Enhanced Measurement** if you only need to know which external sites people visit and how often.
- **Use GTM** if you need link text, want to see which button or position earned the click, run an affiliate site, or have subdomains that need custom rules.
- **Use both for a short time** only while you are testing, then turn the automatic toggle off.

GTM Helper also suggests an optional `link_position` parameter (header, footer, sidebar, content or other) built with a Custom JavaScript variable. It is worth adding if you are testing where affiliate links work best.

## Where to see outbound link clicks in GA4

GA4 does not show the destination URL in standard reports by default, so you need one of the three views below.

### The standard Events report

Go to **Reports**, then **Engagement**, then **Events**, and click the `click` event. Analytics Mania notes that this shows how many clicks happened, but not which links were clicked.

### A custom dimension for link URL

To see URLs in standard reports, register `link_url` as an **event scoped** custom dimension under **Admin**, then **Custom definitions**. If you send `link_text` and `link_domain` from GTM, register those as well. Data appears after 24 to 48 hours and only for clicks from that point on, so set this up early. Our guide to [custom dimensions in GA4](/custom-dimensions-in-ga4/) walks through it.

### An Exploration (works on past data)

Google's own steps for an outbound clicks exploration:

1. Click **Explore** and choose the blank template.
2. Under Dimensions, import **Link domain**, **Link URL** and **Outbound**.
3. Under Metrics, import **Event count**.
4. Add Link domain, Link URL and Outbound to Rows, and Event count to Values.

Add **Page path** as a row to see which pages send the most outbound traffic. Explorations read the built-in link dimensions, so they work on historical data even without a custom dimension. Our [GA4 free form exploration guide](/ga4-free-form-exploration/) explains the layout.

A few reporting quirks from Analytics Mania to watch for: high cardinality URLs can be grouped into "(other)" in standard reports, long URLs get cut off in explorations, and exploration date ranges are limited to about two months unless you raise data retention to 14 months.

### Mark key outbound clicks as conversions

If one partner link is a real business goal, create a narrower event. KRM Digital shows how to create a custom event under **Admin**, then **Events**, matching `event_name` equals `click` and `link_url` contains the partner's domain. You can then mark that event as a key event. Our article on [GA4 events vs conversions](/ga4-events-vs-conversions-difference/) explains the difference.

## Outbound link clicks setup checklist

Before you call the setup done, check each item:

- [ ] Click URL, Click Text and Click ID built-in variables are enabled
- [ ] Is Outbound Link variable uses Element URL with component type Is Outbound
- [ ] Every domain you own is in Affiliated Domains, written as a bare domain
- [ ] Trigger is Click, Just Links, firing on Some Link Clicks where Is Outbound Link equals true
- [ ] Wait for Tags is on with a max wait time of about 2000 ms
- [ ] GA4 Event tag sends `link_url`, `link_text` and `link_domain`
- [ ] Preview mode shows the tag firing on outbound links and not on internal links
- [ ] DebugView shows the event with the right parameter values
- [ ] Enhanced Measurement's Outbound clicks toggle is off once GTM is live
- [ ] `link_url` and `link_text` are registered as event scoped custom dimensions

## Common mistakes when tracking outbound link clicks

These come from the sources above and from our own [list of common GTM mistakes](/common-gtm-mistakes-tracking/).

**Leaving both tracking methods on.** If Enhanced Measurement and your GTM tag both run, every outbound click is reported twice. Turn the automatic toggle off once GTM takes over.

**Forgetting your own subdomains.** A checkout, docs or booking subdomain will be counted as outbound until you add it to Affiliated Domains.

**Skipping Wait for Tags on same tab links.** Without it, whether a click is counted depends on the visitor's connection speed. A test on fast office Wi-Fi can look perfect while clicks from slow mobile connections go missing.

**Using All Elements instead of Just Links.** All Elements is meant for any clickable element and doesn't support Wait for Tags, so you lose the timing fix.

**Letting `mailto:` and `tel:` links fire the tag.** GTM Helper recommends an extra trigger condition: Click URL starts with `http`. Track email and phone clicks with their own trigger if you need them.

**Not registering custom dimensions.** Without them, `link_url` and `link_text` are collected but never appear in standard reports. Remember the dimension only applies to new data.

**Missing JavaScript driven navigation.** If a button sends users away with `window.location` instead of an `<a>` link, a Just Links trigger will not see it. GTM Helper suggests a Custom HTML tag or a Custom Event trigger for those cases.

Once outbound link clicks work, the same pattern covers [button clicks in GA4](/track-button-clicks-ga4/), [PDF downloads](/track-pdf-downloads-ga4/) and [scroll depth](/track-scroll-depth-gtm/).

## FAQ about outbound link clicks

### Does GA4 track outbound link clicks automatically?

Yes. With Enhanced Measurement on, GA4 sends an event named `click` with `outbound` set to true every time a visitor clicks a link to another domain. It includes `link_url`, `link_domain`, `link_classes` and `link_id`, but not the link text.

### How do I track outbound link clicks in Google Tag Manager?

Create an Auto-Event Variable of type Element URL with component type Is Outbound. Then add a Click, Just Links trigger that fires on Some Link Clicks where that variable equals true, and attach a GA4 Event tag that sends Click URL and Click Text.

### Where can I see outbound clicks in GA4?

The Events report under Engagement shows the `click` count. To see which links were clicked, register `link_url` as an event scoped custom dimension, or build a blank Exploration with Link domain, Link URL and Outbound as rows and Event count as the value.

### Why is link text missing from my outbound click data?

The automatic outbound event does not include a `link_text` parameter. Google lists link text only for file download events. To capture it, send `{{Click Text}}` as `link_text` from a GTM tag.

### What does Wait for Tags do in GTM?

It delays the link's navigation until all tags on the trigger have fired or the max wait time has passed. Google's examples use 2000 ms. It matters most for links that open in the same tab, where the browser would otherwise leave before the hit is sent.

### Do mailto and tel links count as outbound clicks?

GTM's Is Outbound check needs a valid URL, so `mailto:` links are not treated as outbound, and KRM Digital says GA4's outbound tracking does not cover email and phone clicks. Some sites still see them in click data, so filter them out and track them with a separate trigger.

### Will links to my own subdomain count as outbound?

They can. In GTM, add the subdomain to Affiliated Domains in the Is Outbound variable. In GA4 Enhanced Measurement, only domains in your cross-domain measurement list are excluded from outbound click events.
