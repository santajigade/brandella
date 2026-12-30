---
title: "GA4 Events vs Key Events vs Conversions: What Each Means"
slug: "ga4-events-vs-conversions-difference"
date: "2026-07-30T14:58:49"
updated: "2026-12-30T12:52:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media"
description: "GA4 events, key events and Google Ads conversions explained: how they differ, a comparison table, a worked store example and which events to mark."
focusKeyword: "GA4 Events"
takeaways:
  - "Every action GA4 records is an event. A key event is one you star as important, and a Google Ads conversion is created from a key event for bidding."
  - "Google renamed conversions in GA4 to key events; the word conversion now belongs to Google Ads measurement and bidding."
  - "A standard GA4 property allows up to 30 key events, and marking one only counts data from that moment on."
  - "Mark a small set of actions with real business value, plus a few micro conversions on longer B2B funnels."
  - "Only turn a key event into a Google Ads conversion if you want campaigns to bid on it, because bidding follows whatever signal you give it."
image: "/wp-content/uploads/2026/07/GA4-events.webp"
imageAlt: "GA4 events"
words: 2107
views: 118
kind: "guide"
format: "md"
---

GA4 events are every action Google Analytics records on your site, from a page view to a scroll to a purchase. A key event is an event you have marked as important to your business, and a Google Ads conversion is a separate object created from a key event so ad campaigns can measure results and bid on them.

So every key event is an event, but most events are not key events. And a key event only becomes a conversion when you deliberately bring it into Google Ads. Most confusion about "events vs conversions" comes from older tutorials written before Google split those last two ideas apart.

This is the concept and decision guide. If you need to build the event itself, our [GA4 custom event setup in Google Tag Manager](/ga4-custom-event-tracking-google-tag-manager/) has the code and every GTM setting.

## Three layers: event, key event, conversion

Google's help page [About key events](https://support.google.com/analytics/answer/13965727) describes a chain with three links.

**Event.** Any interaction GA4 collects. Many are recorded automatically whether anyone ever looks at them or not.

**Key event.** An event you flag because it matters to the business, such as a purchase or a lead form. Key events appear in GA4's reports as key events and use the key event lookback window.

**Google Ads conversion.** Google's page says a conversion is for measuring ad campaign performance and for bidding. You create one from a key event, which requires a linked Google Ads account. Each key event can become one web conversion and one app conversion per linked Ads account. Those conversions show in GA4's Advertising section, and they are not part of the BigQuery export.

Think of it as a funnel of intent. The event layer is everything that happened. The key event layer is what you care about. The conversion layer is what you are willing to let an ad algorithm optimize towards.

## What counts as an event in GA4

GA4 records almost everything as an event, in four groups:

- **Automatically collected events**, such as `page_view`, `session_start` and `first_visit`.
- **Enhanced measurement events**, which track scrolls, outbound clicks, file downloads and video engagement without extra code. Our [GA4 enhanced measurement guide](/ga4-enhanced-measurement-explained/) covers each one.
- **Recommended events**, names Google defines for common actions, such as `sign_up` and the ecommerce events listed in our [GA4 ecommerce events guide](/ga4-ecommerce-events-examples/).
- **Custom events**, which Google's [custom events page](https://support.google.com/analytics/answer/12229021) defines as "an event that you define so you can collect information about an interaction that's important to your business". The same page says it is always better to use an existing event when one fits.

None of these is more "valuable" by type. A custom event can be your most important key event, and an automatic one can be noise you never open.

## Why Google renamed conversions to key events

Early GA4 documentation, and most tutorials still online, called marked events conversions. That word came straight from the Universal Analytics vocabulary marketers already knew.

Google now calls them key events inside GA4. The idea did not change: an event you mark because it has business value. What changed is where the word conversion lives. It now means the Google Ads object used for campaign measurement and bidding, as the [About key events](https://support.google.com/analytics/answer/13965727) page explains.

You will still see "conversions" all over Google Ads and in most third party tools, so both terms stay in daily use. When a colleague says "conversion", ask which one they mean: the starred event in GA4, or the imported goal in Google Ads.

## GA4 events vs key events vs conversions compared

| | Event | Key event | Google Ads conversion |
|---|---|---|---|
| What it is | Any interaction GA4 records | An event you mark as important | A measurement created from a key event |
| Who creates it | GA4, your tags, or you | You, with the Editor role | You, in a linked Google Ads account |
| Main use | Understanding behaviour | Reporting business outcomes in GA4 | Measuring campaigns and bidding |
| Limit | No limit on event names for web | Up to 30 (50 on Analytics 360) | 1 web and 1 app conversion per key event per Ads account |
| Where you see it | Events and other GA4 reports | GA4 reports, as key events | Advertising section in GA4, and Google Ads |
| BigQuery export | Yes | Yes | No |

![Comparison of GA4 events and key events with Google Ads conversions, including limits and where each appears](/images/infographics/ig-ga4-events-vs-conversions-difference-1.webp)

## A worked example: Kesari Leaf, a fictional online tea store

Kesari Leaf sells loose tea online, runs Google Ads, and has a newsletter. Its GA4 property already collects page views, scrolls, outbound clicks and file downloads through enhanced measurement, plus the ecommerce events its developer added. Here is how the team decided what each event should be.

| Event | What it means for Kesari Leaf | Decision | Why |
|---|---|---|---|
| page_view | Someone saw a page | Event only | Volume, not an outcome |
| scroll | Someone reached the bottom of a page | Event only | Useful for content, not a business result |
| view_item | Someone opened a product page | Event only | Interest, far from revenue |
| add_to_cart | Someone added tea to the cart | Event only for now | A funnel step; watched in funnel reports |
| begin_checkout | Someone started checkout | Key event | Shows buying intent the team reports on weekly |
| purchase | An order was paid | Key event and Google Ads conversion | The revenue action; campaigns should bid on it |
| newsletter_signup | Someone joined the list | Key event | Durable audience intent, but not bid on |
| file_download (brewing guide PDF) | Someone downloaded the guide | Event only | Nice to know, low business value for this store |

Three things stand out.

First, `purchase` needed no work. Google's [key events setup page](https://support.google.com/analytics/answer/13128484) lists it as a default key event.

Second, only one event became a Google Ads conversion. Automated bidding optimizes towards whatever signal it gets. If Kesari Leaf also fed `newsletter_signup` to Ads as a bidding goal, campaigns could chase cheap sign ups instead of orders.

Third, the team used three key events out of the 30 a standard property allows. Plenty of room is left, and that headroom is the point: the list stays readable.

A B2B software company would make different calls. There, a whitepaper download often signals qualification before anyone fills in a lead form, so `file_download` may well earn the star.

## Which GA4 events to mark as key events

No single list fits every business, but the same few actions keep coming up.

| Business type | Recommended key event | Why it matters |
|---|---|---|
| Lead generation or B2B | form_submit | Direct signal of a genuine prospect |
| Ecommerce | purchase | The core revenue action |
| SaaS or trial based | sign_up | Marks the top of the activation funnel |
| Content or publisher | newsletter_signup | Shows durable audience intent |
| Any site | file_download (whitepaper, PDF) | Often signals qualification before a lead form |

Start from clear business objectives, not from the Events report. [Ignite Digital's guide to events and conversions](https://ignitedigital.com/resources/blog/ga-4/understanding-events-vs-conversions-in-ga4-for-better-user-insights/) makes this point: decide what the business needs to measure first, instead of tracking everything technically possible. Most sites do well with one primary key event, such as a purchase or a lead form, and a few supporting micro conversions that show genuine intent.

![Six steps for deciding which GA4 events to mark as key events and when to import them into Google Ads](/images/infographics/ig-ga4-events-vs-conversions-difference-2.webp)

## How to mark a key event in GA4

Google's [key events help page](https://support.google.com/analytics/answer/13128484) gives two ways:

1. **For an event GA4 already collects:** go to Admin, then Data display, then Events, and click the star next to the event. You need the Editor role.
2. **For an event that does not exist yet:** go to Admin, then Events, click Create event, and tick "Mark as key event".

The older instruction, toggling "Mark as conversion" and checking a Conversions report, belongs to the earlier interface. You will still find it in many tutorials.

Two timing details matter here. Marking an event applies from that moment, not to past data. And the key event can take up to 24 hours to show in standard reports, while Realtime picks it up within minutes.

## When a key event should become a Google Ads conversion

Bring a key event into Google Ads only if you want campaigns to measure and bid on it. Google Ads, Meta and other ad platforms increasingly use conversion data from GA4 or from connected server side sources rather than relying only on their own pixels, so a badly defined event can quietly skew bidding everywhere it flows.

Before you import, check three things from Google's [About key events](https://support.google.com/analytics/answer/13965727) page:

- Your GA4 property is linked to the Google Ads account.
- You accept the one web and one app conversion per key event per linked account limit.
- Your team knows that these conversions appear in the Advertising section and do not reach your BigQuery export, so warehouse reports will not match them line for line.

If you also run enhanced conversions, note Google's [enhanced conversions setup page](https://support.google.com/google-ads/answer/13262500): as of April 2026, enhanced conversions for web and for leads are combined into one setting. Our [enhanced conversions setup with GTM guide](/enhanced-conversions-setup-gtm/) walks through it.

## Mistakes that distort GA4 events and key events

**Marking too many events.** [2POINT Agency's guide to conversions and key events](https://www.2pointagency.com/glossary/ga4-conversions-vs-key-events-explained-understanding-the-differences-and-their-impact/) puts it simply: key events should reflect meaningful outcomes, not every button click a designer thought might be interesting someday.

**Ignoring micro conversions.** [Incremys' guide to moving from Universal Analytics goals](https://www.incremys.com/en/resources/blog/google-analytics-goals) warns that B2B sites can wrongly conclude content "doesn't convert" when it drives upstream signals, like pricing page views or whitepaper downloads, that matter even without an immediate form submission.

**Expecting Universal Analytics numbers.** The same Incremys guide notes that consent settings, deduplication and counting rules differ enough that exact parity with old goals should never be expected.

**Judging a channel on a weak definition.** [InfluenceFlow's GA4 conversion tracking guide](https://influenceflow.io/resources/google-analytics-4-conversion-tracking-complete-guide-for-2026/) points out that a poorly defined conversion event can make a whole channel, such as influencer or affiliate partnerships, look better or worse than it really is.

**Counting the same action twice.** Google's custom events page warns that creating an event both in code and in the GA4 interface for one action can double count it. A doubled key event doubles every rate built on it.

## Auditing a GA4 property you inherited

If someone else set up the property, audit before you change anything, or you can break the continuity of historical data.

Start with the full Events report to see what actually fires. Then compare it with the list of starred key events. It is common to find key events that no longer reflect business priorities, and important events that were never marked at all. Finally, open Google Ads and check which key events feed conversions there, and whether each one is a goal you really want campaigns to bid on.

[2POINT Agency's step by step guide](https://www.2pointagency.com/glossary/ga4-conversions-vs-key-events-explained/) sums up where the effort goes: the setup is straightforward once you know where to look, and the harder part is deciding which events deserve the status at all. If two tools send the same purchase, read our note on [multi source event deduplication in Google Analytics](/ga4-multi-source-event-deduplication/) before you trust the totals.

## FAQ about GA4 events and key events

### What is the simplest way to explain GA4 events vs conversions?

Events are every recorded action, from a page view to a click. Key events are the events you have marked as having business value, like a completed purchase. Conversions, in current Google terms, are Google Ads measurements created from key events for campaign reporting and bidding.

### Did Google rename conversions in GA4?

Yes. Inside GA4, marked high value events are now called key events. The word conversion still appears throughout Google Ads and many third party tools, where it means the object used for bidding.

### How many key events can a GA4 property have?

Up to 30 on a standard property and 50 on Analytics 360, according to Google's key events help page. There is no fixed number you should aim for: most sites do well with one primary key event and a few supporting micro conversions.

### Can every event be marked as a key event?

Technically you can mark any event up to the limit, but it defeats the purpose. Key events should stand for a small number of meaningful actions, not everything GA4 happens to record.

### Why does GA4 show different numbers than my old Universal Analytics goals?

GA4 uses different counting rules, consent handling and deduplication logic, so exact parity should not be expected even when you track similar actions.

### Do I need Google Tag Manager to set up key events?

Not always. Many events are collected automatically, especially with enhanced measurement on, and you can star them directly in GA4. Google Tag Manager becomes useful for custom events that need specific triggers or conditions.
