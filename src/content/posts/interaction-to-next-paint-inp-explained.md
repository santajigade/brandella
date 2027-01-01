---
title: "Interaction to Next Paint (INP): Find and Fix the Slow Phase"
slug: "interaction-to-next-paint-inp-explained"
date: "2026-07-29T02:59:49"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["core-web-vitals", "seo"]
primaryCategory: "seo"
description: "Interaction to Next Paint as a diagnostic flow: measure INP in the field, find the slow phase, fix it, with redBus's INP drop from 900 ms to 370 ms."
focusKeyword: "Interaction to Next Paint"
takeaways:
  - "Interaction to Next Paint reports the slowest click, tap or key press on a page, ignoring one outlier per 50 interactions. Hover, scroll and zoom do not count."
  - "Good is 200 ms or less at the 75th percentile of page loads, split by mobile and desktop. Above 500 ms is poor."
  - "Every interaction has three phases: input delay, processing duration and presentation delay. Find which one is slow before you change any code."
  - "The core fix is yielding: update the UI in the handler, then push non critical work into a later task with requestAnimationFrame and setTimeout."
  - "redBus cut search page INP from 870 to 900 ms to 350 to 370 ms and saw a 7% increase in sales overall."
image: "/wp-content/uploads/2026/07/Interaction-to-Next-Paint.webp"
imageAlt: "Interaction to Next Paint"
words: 2041
views: 322
format: "md"
kind: "guide"
---

Interaction to Next Paint (INP) measures how long a page takes to show a visual response after someone clicks, taps or presses a key. The browser watches every such interaction during a visit and reports the slowest one, so a single sluggish menu or filter can fail a page that loads fast. This guide works through INP the way you would debug it: measure in the field, find which phase of the interaction is slow, then fix that phase, with redBus's numbers as the worked example.

## What Interaction to Next Paint counts

According to [web.dev's INP documentation](https://web.dev/articles/inp), INP observes the latency of all click, tap and keyboard interactions on a page. Hovering, scrolling and zooming are not counted. The reported value is the longest interaction, with outliers ignored: for every 50 interactions, the single highest one is dropped. On a short visit with a handful of clicks, that means the worst one.

The same page sets the thresholds. They are judged at the 75th percentile of page loads, and mobile and desktop are measured separately.

| INP at the 75th percentile | Rating |
|---|---|
| 200 ms or less | Good |
| Above 200 ms, up to 500 ms | Needs improvement |
| Above 500 ms | Poor |

The 75th percentile matters when you read your own report. A P75 INP of 250 ms means a quarter of visits had something slower than 250 ms, so the page needs improvement even if most visitors never notice.

### Why INP replaced First Input Delay

INP replaced First Input Delay (FID) as a Core Web Vital on March 12, 2024, and web.dev now lists it as a stable Core Web Vital. FID only measured the input delay of the first interaction. It ignored the time spent running the handler and painting the result, and it ignored every interaction after the first.

That gap is why some sites that scored well under FID fail INP without any code change. A page could answer its first click quickly and still feel slow on every click after it. We covered INP alongside LCP and CLS in our [Core Web Vitals overview](/core-web-vitals-2026/), and did the same deep dive for loading in our [LCP guide](/what-is-largest-contentful-paint-lcp/).

## Step 1: measure INP in the field, not on your laptop

Start with Google Search Console's Core Web Vitals report. It groups URLs into Good, Needs improvement and Poor, separately for mobile and desktop, using real visits. If a template shows up as Poor on mobile only, that already narrows the search.

Lab tests on a fast development machine tell an optimistic story. Phones have far less processing power than desktop chips, so the same JavaScript takes longer to run, and the gap is widest on lower end devices, which make up a meaningful share of real traffic in many markets. A handler that feels instant on your laptop can push a page over 200 ms on a cheap phone without any change to the code. Our guide on [how to measure Core Web Vitals](/how-to-measure-core-web-vitals-tools-guide/) compares the field and lab tools in detail.

Field data in Search Console needs enough traffic to appear. If your site is too small, or you need to know which interaction is slow, collect the data yourself. [WP Rocket's guide to the INP insight](https://wp-rocket.me/google-core-web-vitals-wordpress/interaction-to-next-paint-insight/) points to real user monitoring with the open source web-vitals JavaScript library, which can identify the specific interaction causing the slowdown. Its attribution build splits each slow interaction into the three phases:

```js
import { onINP } from 'web-vitals/attribution';

onINP(({ value, attribution }) => {
  // Send to your analytics endpoint and group by element and phase.
  navigator.sendBeacon('/rum', JSON.stringify({
    inp: Math.round(value),
    target: attribution.interactionTarget,       // CSS selector of the element
    inputDelay: Math.round(attribution.inputDelay),
    processing: Math.round(attribution.processingDuration),
    presentation: Math.round(attribution.presentationDelay),
  }));
});
```

After a few days you have a list of slow elements and, for each, which phase eats the time. That list is what the rest of this guide works from.

## Step 2: find the slow phase

web.dev splits every interaction into three phases that run between the input and the next frame. Each has a different cause and a different fix, so working out which one dominates saves effort.

| Phase | What is happening | Common causes | Where to look |
|---|---|---|---|
| Input delay | The input has arrived, but the main thread is busy with something else | Long tasks from other scripts, script evaluation during load, third party tags | Tasks running just before the interaction |
| Processing duration | Your event handlers are running | Heavy logic in the handler, analytics or state syncing done before the UI update | The handler's own call stack |
| Presentation delay | The browser is working out styles and layout and painting the next frame | Large DOM, layout thrashing, big client side HTML updates | Style, layout and paint after the handler ends |

Any task that runs longer than 50 milliseconds blocks the browser from responding until it finishes. If one shows up right before a slow interaction, you are looking at input delay. If the handler itself is long, it is processing. If the handler is short but the frame is still late, it is presentation.

![Diagnostic table pairing each Interaction to Next Paint phase, input delay, processing duration and presentation delay, with the first fixes to try](/images/infographics/ig-interaction-to-next-paint-inp-explained-1.webp)

## Step 3: fix by phase

Work on the phase that the field data blames, on the interactions people use most. Fixing the common paths on a page does more for the reported value than polishing an edge case a handful of users ever trigger.

### Input delay: free up the main thread

The [Optimize INP guide on web.dev](https://web.dev/articles/optimize-inp) says to reduce long tasks on the main thread, including script evaluation during page load. Every script that runs when the user tries to interact adds to input delay.

Third party scripts are a frequent source. A typical page builder site with a form plugin and a tag manager loads many third party scripts before any of its own code runs, and each one competes for the main thread. Audit what loads, defer what is not needed for the first interaction, and remove what nobody uses. For how the main thread schedules this work, see our explainer on the [JavaScript event loop](/javascript-event-loop/).

### Processing duration: update the UI, then yield

This is where most fixes land. Event handlers often run analytics logging or state synchronisation that has nothing to do with the visible response, as [SitePoint's INP guide](https://www.sitepoint.com/core-web-vitals-2026-fix-interaction-to-next-paint/) points out, and all of it delays the paint the user is waiting for.

web.dev's pattern is to do the visible update in the handler, then move everything else into a new task:

```js
button.addEventListener('click', () => {
  // 1. The part the user is waiting to see.
  updateCartBadge();

  // 2. Everything else runs after the next frame has painted.
  requestAnimationFrame(() => {
    setTimeout(() => {
      sendAnalytics();
      syncStateToServer();
    }, 0);
  });
});
```

`setTimeout` works because its callback runs in a new task, so the browser can paint in between. web.dev's advice is blunt: yielding indiscriminately is better than not yielding at all, and the best place to yield is right after the UI update. The same thinking applies when you plan a new feature. Ask which work has to happen synchronously to change the screen, and defer the rest: analytics calls, background syncing and logging are the usual candidates.

### Presentation delay: make the next frame cheap

Once the handler is lean, the browser still has to render the result. web.dev names several ways this phase grows:

- Layout thrashing: changing styles in JavaScript and then reading layout values in the same task, which forces the browser to recalculate layout early.
- A large DOM, which raises the cost of style and layout work after every interaction, even a simple one.
- Large client side HTML rendering, which blocks yielding. HTML streamed from the server is parsed incrementally instead.

For long pages, the `content-visibility` CSS property lets the browser skip rendering off screen elements until they are needed:

```css
.review-list > article {
  content-visibility: auto;
}
```

Complex animations or large content swaps triggered straight from a click belong here too. Simplify what changes on screen, or split the update so the first frame shows something quickly.

## Worked example: how redBus fixed INP

The [web.dev redBus case study](https://web.dev/case-studies/redbus-inp?hl=en) is useful because it touches two phases and reports the results.

On the search results page, redBus debounced its scroll handler, used `requestAnimationFrame`, and fetched 10 results at a time instead of 30. Search page INP went from 870 to 900 ms down to 350 to 370 ms. Read against the thresholds above, that moved the page from Poor to Needs improvement, a large gain that still left room under the 200 ms line.

Look at what each change targets. Scroll is not an interaction INP counts, but a busy scroll handler keeps the main thread occupied, so a tap that arrives during scrolling waits longer: an input delay problem. Fetching and rendering 10 results instead of 30 should mean less work per update, which helps processing and presentation time.

The second fix was about processing. redBus synced its Redux state only on blur, that is, when the user leaves the field. That one change improved INP by 72%. The likely reason is simple: less work runs while the user is still typing.

Across the work, redBus reported a 7% increase in sales overall.

![redBus Interaction to Next Paint results: search page INP from 870 to 900 ms down to 350 to 370 ms, a 72% gain from syncing Redux on blur, and 7% more sales](/images/infographics/ig-interaction-to-next-paint-inp-explained-2.webp)

If your own attribution data looks like redBus's, with slow taps during scrolling or slow key presses in a form, the same two moves are the first things to try: calm the scroll work, and stop syncing state on every keystroke.

### Debounce or throttle?

redBus debounced a scroll handler, which raises a fair question about click handlers. Debouncing delays execution until a rapid stream of events stops, which suits search inputs where work should run only once the user pauses typing. Throttling runs work at a fixed interval, which suits scroll or resize updates that still need some response during the stream.

Neither fixes a slow click handler. A click is one discrete event, not a stream, so delaying it changes nothing. The fix for clicks is less work inside the handler, or moving that work after the paint as shown above. Our [debounce vs throttle guide](/javascript-debounce-vs-throttle/) has the code for both.

## Mistakes that waste INP effort

Chasing rare interactions is the most common one. INP reports roughly the worst interaction, but the pages where you can win are the ones where common interactions are slow for many visitors.

Expecting a CDN to fix INP is the second. As [LinkGraph's INP guide](https://www.linkgraph.com/blog/interaction-to-next-paint-optimization/) notes, a CDN mainly helps loading, while INP measures responsiveness after the page has loaded.

The third is treating INP as a one time fix. Every new script, plugin or feature can bring the same problems back, so keep the field monitoring running after the first round of fixes. Single page apps face this more than most, since every route change is JavaScript; our guide to [Core Web Vitals for single page applications](/core-web-vitals-for-single-page-applications/) covers that case.

## Where to start on your own site

Open the Core Web Vitals report in Search Console and find the templates rated Poor or Needs improvement for INP, mobile first. If the report has no data, add the web-vitals snippet and let it collect for a few days.

Then take the slowest common interaction and look at its phases. If input delay dominates, look at what else is running at that moment, usually third party or startup scripts. If processing dominates, move everything except the visible update behind `requestAnimationFrame` and `setTimeout`. If presentation dominates, cut the DOM work the update causes.

Change one thing, wait for field data to move, and then take the next interaction. INP is judged on real visits at the 75th percentile, so the lab will tell you a fix works before the report does, but only the report tells you it worked for your visitors.

## FAQ about Interaction to Next Paint

### What is a good INP score?

200 milliseconds or less at the 75th percentile of page loads, measured separately for mobile and desktop. Between 200 and 500 ms needs improvement, and above 500 ms is poor.

### Why did my site start failing Core Web Vitals after passing before?

Usually because INP replaced First Input Delay in March 2024. FID only measured the delay before the first interaction was handled. INP covers the full response time of every click, tap and key press, so slow handlers that FID never saw now count.

### Does scrolling count toward INP?

No. Scrolling, hovering and zooming are not measured. A heavy scroll handler can still hurt INP indirectly, because it keeps the main thread busy when the user taps, as the redBus example shows.

### Can I check INP without much website traffic?

Yes. Search Console needs enough traffic before field data appears, but real user monitoring with the open source web-vitals library measures INP on any site and tells you which element and phase were slow.
