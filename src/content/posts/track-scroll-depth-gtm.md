---
title: "Track Scroll Depth in GTM: Thresholds, Setup and GA4 Reports"
slug: "track-scroll-depth-gtm"
date: "2026-09-01T04:44:36"
updated: "2027-01-02T12:51:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Track scroll depth with GTM's Scroll Depth trigger: plan thresholds per page type, build the trigger and GA4 tag, test in Preview and read drop off in GA4."
focusKeyword: "track scroll depth"
takeaways:
  - "GA4's automatic scroll event fires once per page, the first time 90% of the page's depth becomes visible. It cannot report 25%, 50% or 75%."
  - "GTM's Scroll Depth trigger takes your own comma separated thresholds in percentages or pixels and fires each one once per page."
  - "A threshold already visible when the page loads fires without any scrolling, so short pages report inflated depth."
  - "Leave the trigger on Window Load, Google's default, because it needs the page's full dimensions. Use an element visibility trigger for infinite scroll pages."
  - "Skip a custom 90% threshold while enhanced measurement's scroll event is on, or the same checkpoint reports twice."
image: "/wp-content/uploads/2026/09/track-scroll-depth.webp"
imageAlt: "track scroll depth"
words: 2101
views: 48
kind: "guide"
format: "md"
---

To track scroll depth beyond GA4's single 90% mark, use Google Tag Manager's built in Scroll Depth trigger. You give it thresholds such as 25, 50 and 75 percent, it fires once when a visitor reaches each one, and a GA4 event tag sends the threshold to your reports. No custom JavaScript is needed.

This guide is a build along. You plan thresholds for each page type first, then build the trigger, the variables and the tag, test them in Preview mode and finish by reading the drop off in GA4. Keep GTM open in another tab and work through it in order.

## Why track scroll depth with GTM when GA4 has a scroll event

Enhanced measurement already sends a `scroll` event. Google's [enhanced measurement reference](https://support.google.com/analytics/answer/9216061) says it fires "the first time a user reaches the bottom of each page (i.e., when a 90% vertical depth becomes visible)". It fills the Percent scrolled dimension and carries an `engagement_time_msec` parameter.

That single event is a fair "did they reach the end" signal and costs nothing. It cannot tell you whether readers leave at a quarter of the way down or make it to three quarters, and GA4 has no setting to add more checkpoints. That gap is why you track scroll depth with GTM.

| Question you want answered | GA4 scroll event | GTM Scroll Depth trigger |
|---|---|---|
| Did the visitor reach the bottom of the page? | Yes, at 90% | Yes, if you add a threshold near the end |
| Where do readers stop: 25%, 50% or 75%? | No | Yes |
| Depth in pixels, for example after the first screen | No | Yes |
| Horizontal scrolling, such as a wide gallery | No | Yes |
| Setup needed | Switch on in the data stream | Trigger, variables, tag, testing |

Keep enhanced measurement's scroll event on if you already use it, and plan your GTM thresholds around it. The worksheet below shows how.

## Step 1: plan thresholds for each page type

Thresholds are a planning decision, not a GTM one. GTM accepts a list of positive integers separated by commas, in percentages or pixels, such as `10, 50, 90`, according to the [Scroll Depth trigger help page](https://support.google.com/tagmanager/answer/7679218). What goes in that list should depend on the page.

Fill in a row for every template you want to measure. This is the worksheet with sensible starting values:

| Page template | Units | Thresholds | Why |
|---|---|---|---|
| Long guide or blog post | Percentages | `25, 50, 75` | Quarter steps show where readers leave; GA4 already covers 90% |
| Short landing page | Percentages | `50` or none | The first screen may already show half the page |
| Product or pricing page | Pixels | One value at the start of the pricing block | Measures whether people reached a fixed section |
| Wide carousel or gallery | Horizontal percentages | `50, 100` | Vertical depth says nothing about this layout |
| Infinite scroll feed | Do not use Scroll Depth | Element visibility trigger | Google advises this for pages whose length changes |

Two rules shape the worksheet. First, leave 90 out of your percentage list while GA4's automatic scroll event is on; otherwise the same checkpoint reports twice under two event names. Second, think carefully before using pixels on content pages. A fixed pixel depth means something different on a phone than on a wide desktop monitor, while a percentage scales with the page.

### A worked example for a short page

Take a landing page 1,600 pixels tall viewed on a screen that shows 800 pixels at once. The first screen already shows half the page. Google's help page says a threshold that is visible when the page loads fires without any scrolling, so on this page 25% and probably 50% would fire for every visitor, including those who never touch the scroll wheel.

That is the reason the worksheet suggests one threshold, or none, for short pages. If you keep a threshold there, read it as "saw the page" rather than "scrolled".

![Worksheet for choosing scroll depth thresholds in GTM by page type: long guides, short landing pages, product pages, carousels and infinite scroll](/images/infographics/ig-track-scroll-depth-gtm-1.webp)

## Step 2: enable the scroll depth variables

GTM ships three built in variables for this trigger. Enable all three in your container's list of built in variables:

- **Scroll Depth Threshold**: the number just reached, from 0 to 100 for percentages or a pixel value. A value of 0 shows as `(not set)`.
- **Scroll Depth Units**: `percent` or `pixels`.
- **Scroll Direction**: `vertical` or `horizontal`.

The old version of this guide called the last one "Scroll Depth Direction". Google's help page names it Scroll Direction, which is what you will see in the list.

When a threshold is reached, GTM pushes an event to the data layer that these variables read:

```js
// What GTM pushes when a scroll threshold is reached
{
  event: 'gtm.scrollDepth',
  'gtm.scrollThreshold': 50,
  'gtm.scrollUnits': 'percent',
  'gtm.scrollDirection': 'vertical'
}
```

You do not write this code. It is useful to recognise it in Preview mode, and our [GTM data layer guide](/gtm-data-layer-explained/) explains how variables pick up values like these.

## Step 3: create the Scroll Depth trigger

Create a new trigger and choose Scroll Depth as the type. Then set it up from your worksheet row:

1. Tick Vertical Scroll Depths, Horizontal Scroll Depths or both.
2. Choose Percentages or Pixels.
3. Type your thresholds separated by commas, for example `25, 50, 75`.
4. Under "Enable this trigger on", keep Window Load.
5. Limit where it fires with a Page Path condition that matches the template the thresholds were planned for.

For step 4, Google lists three options, Container Load (`gtm.js`), DOM Ready (`gtm.dom`) and Window Load (`gtm.load`), and recommends the default Window Load because the trigger has to calculate the page's dimensions. If it starts earlier, the page may not have its final size yet.

Step 5 is how the worksheet becomes real. One trigger per template, each with its own threshold list, keeps short pages from inheriting the quarter steps meant for long guides.

### Once per threshold, once per page

Each threshold fires only once per page. Google's help page says scrolling back up and down again does not re-fire a threshold that was already reached, unless the page reloads. A reader who scrolls up and down while reading counts once at each checkpoint, which is what makes the numbers usable.

### Pages that load part way down

The flip side is the page load case. [Simo Ahava's write up on the Scroll Depth trigger](https://www.simoahava.com/analytics/scroll-depth-trigger-google-tag-manager/) describes pages that load already scrolled: a browser restoring the position on refresh, or an anchor link landing mid page. GTM then fires every threshold already crossed at once, with no scrolling at all. On long guides that get many anchor link visits from a table of contents, expect some of those instant hits in your 25% and 50% counts.

## Step 4: send the threshold to GA4

Create a GA4 Event tag, attach the Scroll Depth trigger and map the built in variables to event parameters. Use your own event name, such as `scroll_depth`, so these events stay separate from enhanced measurement's `scroll` event.

| GA4 event parameter | GTM variable | Example value |
|---|---|---|
| `percent_scrolled` | `{{Scroll Depth Threshold}}` | `50` |
| `scroll_units` | `{{Scroll Depth Units}}` | `percent` |
| `scroll_direction` | `{{Scroll Direction}}` | `vertical` |

Reusing the name `percent_scrolled` keeps your custom event consistent with the parameter GA4's own scroll event uses. Check Google's [GA4 events reference](https://developers.google.com/tag-platform/gtagjs/reference/events) for other standard names before inventing new ones. If the parameter does not show up in your reports, register it as an event scoped custom dimension; our guide to [custom dimensions in GA4](/custom-dimensions-in-ga4/) shows how.

If a page uses pixel thresholds, the same `percent_scrolled` name would hold pixel values. Either send pixel triggers to a separate event name or rely on `scroll_units` to tell them apart in every report.

## Step 5: test it in Preview mode

Publish nothing until you have clicked through these checks in GTM Preview:

1. Open a long guide at the top. Scroll slowly to the bottom. You should see one `gtm.scrollDepth` event for each threshold in your list, in order, and your GA4 tag should fire on each.
2. Scroll back to the top and down again. No new scroll depth events should appear.
3. Reload the page with the browser already scrolled half way, or open it through an anchor link. Note which thresholds fire at once. This is the page load case.
4. Open a short landing page. Check which thresholds fire before you scroll.
5. Open a page outside the trigger's Some Pages condition. No scroll depth tag should fire.
6. Click on a scroll depth event in Preview and confirm the variables show the threshold, `percent` and `vertical` values you expect.

If step 2 shows repeat events, something other than the native trigger is pushing them, such as an old custom scroll script still in the container. Our [GTM Preview mode guide](/gtm-preview-mode-debugging/) covers reading the event list in more detail.

When a check fails, this table points to the usual cause:

| What you see in Preview | Likely cause | Fix |
|---|---|---|
| No `gtm.scrollDepth` events at all | Trigger limited to the wrong pages, or built in variables not enabled | Check the Page Path condition and the variables list |
| All thresholds fire before you scroll | The page is short, or it loaded part way down | Use fewer thresholds on that template, or read them as "saw the page" |
| Threshold shows `(not set)` | The value reached was 0 | Remove 0 from the threshold list |
| Tag fires on pages outside the plan | Trigger set to fire on all pages | Add the Page Path condition from step 3 |
| The same threshold fires twice | Another script pushes its own scroll events | Remove the old script or its tag |
| A 90% custom event next to GA4's `scroll` | 90 left in the threshold list | Drop 90 while enhanced measurement's scroll is on |

![Build and test steps to track scroll depth with GTM: plan thresholds, enable variables, create the trigger, send to GA4 and test in Preview](/images/infographics/ig-track-scroll-depth-gtm-2.webp)

## Step 6: read the drop off in GA4

Give the data a few days, then build a report that shows how many users reached each threshold. A free form exploration works well: put Page path in rows, your `percent_scrolled` dimension in columns, filter to the event name `scroll_depth` and use Total users as the value. Our [GA4 free form exploration guide](/ga4-free-form-exploration/) walks through the builder.

Read each row left to right. Here is a made up example for one guide, to show the arithmetic:

| Threshold | Users | Share of the 25% group | Lost since the last step |
|---|---|---|---|
| 25% | 1,000 | 100% | |
| 50% | 620 | 62% | 380 |
| 75% | 410 | 41% | 210 |
| 90% (GA4 `scroll`) | 300 | 30% | 110 |

The biggest loss in this example sits between 25% and 50%. That points to the second quarter of the article: a long intro, a slow table or a section that answers the question too early. Open the page, scroll to that depth and look at what sits there.

Compare pages of the same template, not a guide with a landing page. A short page will always look better at 25% because of the page load case, and a very long guide will always look worse at 75% simply because there is more to read. Within one template, the pages whose curve drops earlier than their neighbours are the ones worth editing first.

After an edit, leave the thresholds alone and compare the same period before and after. Changing the threshold list and the content at the same time makes the two curves impossible to compare.

Two cautions when you read these numbers. The 90% row comes from a different event, so compare it with care. And on pages with many anchor link visits, the first thresholds include people who landed part way down, so the real drop off in the first quarter is likely steeper than it looks.

## Mistakes to check for after launch

- Running a custom 90% threshold next to GA4's automatic event, so one checkpoint reports twice.
- Using one trigger with quarter steps on every page, including short ones where they fire on load.
- Mixing pixel and percentage thresholds under one parameter without `scroll_units` to separate them.
- Forgetting that horizontal depth exists on carousel or gallery layouts, and leaving the trigger on vertical only out of habit.
- Using Scroll Depth on infinite scroll pages. Google recommends an element visibility trigger there, because the page length keeps changing.
- Never revisiting the thresholds. A redesign that changes page length changes what 25% or 75% means for readers.

For the underlying maths, MDN's reference for [scrollHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight) explains the DOM property that measures a page's full height. If you are building a fuller engagement picture, pair scroll data with enhanced measurement's other events from our [GA4 enhanced measurement guide](/ga4-enhanced-measurement-explained/) and with [PDF download tracking](/track-pdf-downloads-ga4/), so scroll, click and download signals come from the same property.
