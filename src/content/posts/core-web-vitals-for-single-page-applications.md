---
title: "Core Web Vitals for Single Page Applications: 2026 Guide"
slug: "core-web-vitals-for-single-page-applications"
date: "2026-10-01T05:06:34"
updated: "2026-12-07T08:46:00+05:30"
author: "santajigade"
categories: ["core-web-vitals"]
primaryCategory: "core-web-vitals"
tags: ["Core Web Vitals", "single page application", "soft navigations", "INP", "LCP"]
description: "Core Web Vitals for single page applications in 2026: how Chrome 151 soft navigations change LCP, INP and CLS, how to measure each route and fix slow ones."
focusKeyword: "core web vitals for single page applications"
takeaways:
  - "Chrome 151 measures SPA route changes as soft navigations, and CrUX has published experimental soft navigation metrics since October 2026."
  - "Google aims to make those metrics stable in May 2027, and Search Console will then switch to the new data."
  - "On a soft navigation, LCP only counts new content, INP and CLS restart at 0, and web-vitals reports TTFB as 0."
  - "Route based code splitting, server rendering for landing pages and breaking long tasks fix most SPA LCP and INP problems."
  - "Google has no preference between SPAs and multi page sites, so do not switch architecture only to chase scores."
image: "/wp-content/uploads/2026/10/Core-Web-Vitals.webp"
imageAlt: "Core Web Vitals"
words: 2815
views: 24
kind: "guide"
format: "md"
---

Core Web Vitals for single page applications work differently from a normal website. A React, Vue or Angular app loads one document, then swaps content with JavaScript on every click, and for years Google's metrics only saw that first load. Since Chrome 151 the browser can measure each in app route change as a "soft navigation", so LCP, INP and CLS can now be scored per route.

Below: what changed in 2026, how each metric behaves inside a single page app (SPA), how to measure every route, and the fixes that move the numbers.

## Why Core Web Vitals for single page applications are a special case

A traditional site loads a fresh HTML document for every page. An SPA boots once and then rewrites the DOM when the user clicks a link, so the browser never fires another full navigation.

Google's article on [how SPA architectures affect Core Web Vitals](https://web.dev/articles/vitals-spa-faq) says the metrics were originally measured per top level navigation, and URL changes made by SPA route transitions did not reset them. That caused two problems:

- **LCP only described the first screen.** Every route after it was invisible.
- **INP and CLS piled up over the whole session.** A slow click on the tenth screen counted against the landing URL, and long lived pages are harsher on SPAs because users stay on one "page".

The same article is clear that Google "does not have any preference as to what architecture or technology is used to build a site." The question is not whether SPAs are bad for Core Web Vitals. It is whether you measure and fix them the right way.

### The passing thresholds

The targets are the same for SPAs and multi page sites. According to web.dev, each metric is judged at the 75th percentile of real visits.

| Metric | Good | Needs improvement | Poor | What it measures in an SPA |
|---|---|---|---|---|
| LCP | 2.5 s or less | 2.5 s to 4 s | Over 4 s | First screen, and new content after each route change |
| INP | 200 ms or less | 200 ms to 500 ms | Over 500 ms | Delay from a tap or click to the next paint |
| CLS | 0.1 or less | 0.1 to 0.25 | Over 0.25 | Unexpected layout shifts on each route |

If you need a refresher on any single metric, see our guides to [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/), [Largest Contentful Paint](/what-is-largest-contentful-paint-lcp/) and [Cumulative Layout Shift](/cumulative-layout-shift-cls-explained/).

## What changed in 2026: soft navigations

Chrome's [Measuring soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations) documentation says soft navigation measurement is on by default from Chrome 151 and Edge 151. Firefox and Safari do not support it.

Chrome counts a soft navigation only when all three of these are true:

1. A user action started it.
2. The visible URL changed.
3. The interaction led to a visible paint.

The same page warns that this definition can give false positives and false negatives on some sites. A route change your app makes on its own, with no user action, is not counted.

### The new APIs

Two new performance entry types do the work:

- `soft-navigation`: emitted after each detected soft navigation. It carries a `navigationId`, the new URL in `name`, the `interactionId` of the click that started it, and `presentationTime`, which gives the navigation's FCP.
- `interaction-contentful-paint`: emitted after interactions that cause a contentful paint. Its `largestContentfulPaint` property is used for soft navigation LCP.

Chrome also adds `navigationId` to paint, LCP, event and layout shift entries, so every measurement can be tied to the route it happened on. Here is Chrome's feature check and observer:

```js
if (PerformanceObserver.supportedEntryTypes.includes('soft-navigation')) {
  // Monitor Soft Navigations
}

const observer = new PerformanceObserver(console.log);
observer.observe({ type: "soft-navigation", buffered: true });
```

Use an observer rather than `getEntriesByType`, because Chrome notes the latter only returns the first 50 buffered entries.

### Experimental metrics in CrUX

The Chrome User Experience Report (CrUX) is the field data behind the Core Web Vitals report. According to the [web.dev announcement of experimental soft navigation metrics](https://web.dev/blog/crux-experimental-soft-navs/), published on 13 October 2026, CrUX now includes:

- `experimental_largest_contentful_paint_with_softnavs`
- `experimental_interaction_to_next_paint_with_softnavs`
- `experimental_cumulative_layout_shift_with_softnavs`

They are in the CrUX BigQuery dataset, the CrUX API and the CrUX History API from the October 2026 release, and the CrUX Vis dashboard shows them too. The stable scores have not changed while the experiment runs. Google aims to make these metrics stable in May 2027, subject to feedback, and after that Search Console will switch to the new data.

![Comparison of how TTFB, LCP, INP and CLS behave on a hard navigation versus a soft navigation in a single page app](/images/infographics/ig-core-web-vitals-for-single-page-applications-1.webp)

## How each metric behaves after a route change

When Chrome detects a soft navigation, the previous route's metrics are finalised and reported against the previous URL, and measurement starts again for the new one. Chrome's documentation describes each metric like this.

| Metric | Hard navigation (full load) | Soft navigation (route change) |
|---|---|---|
| TTFB | Time to the server response | Reported as 0 by web-vitals, because no new document is requested |
| FCP | From navigation start | From the soft navigation, using `presentationTime` |
| LCP | Any large element on the page | Only new content painted after the click; an unchanged hero image does not count |
| INP | Worst interactions over the page's life | Restarts at 0 for the new route |
| CLS | Shifts over the page's life | Restarts at 0 and counts shifts since the last navigation |

One detail trips people up: timings stay relative to the original hard navigation start. Subtract the soft navigation's `startTime` to get values for the route itself.

### Will soft navigations change your scores?

For most sites, very little. The CrUX announcement says around 70% of origins get fewer than 5% of their page views as soft navigations, and only 7.0% of origins on Android and 10.6% on desktop use soft navigations for more than half their page views. Among the top 1,000 sites that share is much higher: 35% on Android and 42% on desktop.

For SPA heavy sites the changes are large:

- **LCP:** for origins with 75% to 100% soft navigations, "good" LCP on Android rises from 26% to 87%. Google says this reflects follow up views reusing assets that are already downloaded, not SPAs being faster than multi page sites.
- **INP:** the Android pass rate roughly doubles for these sites, but they still trail multi page sites. Heavy main thread JavaScript during route transitions still causes INP problems.
- **CLS:** expected to improve, bringing SPA heavy sites in line with multi page sites on desktop and close to them on Android.

Soft navigation data is fairer to SPAs, but it will not hide a slow app.

## How to measure Core Web Vitals in a single page app

Lab tools such as Lighthouse test one page load. For an SPA you need field data split by route, plus traces of the clicks that feel slow. Our guide on [how to measure Core Web Vitals](/how-to-measure-core-web-vitals-tools-guide/) covers PageSpeed Insights, CrUX and Search Console; the steps below add the SPA layer.

### Step 1: report soft navigations with web-vitals

Chrome's documentation says soft navigation support arrived in the `web-vitals` library in version 6.0.0. Pass `{reportSoftNavs: true}` to each metric function. Without the option, only the initial page load is reported, which matches how CrUX reports stable data.

```js
import { onLCP, onINP, onCLS } from 'web-vitals';

function sendToAnalytics(metric) {
  // metric.navigationId and metric.navigationURL tell you which route it belongs to
  navigator.sendBeacon('/analytics', JSON.stringify(metric));
}

onLCP(sendToAnalytics, { reportSoftNavs: true });
onINP(sendToAnalytics, { reportSoftNavs: true });
onCLS(sendToAnalytics, { reportSoftNavs: true });
```

Each callback entry includes `navigationId` and `navigationURL`, so you can group results by route in your analytics tool.

### Step 2: separate landing pages from in app routes

Google suggests assessing cross origin and same origin visits separately. That stops fast in app navigations from hiding a slow first load. In practice, keep two views in your dashboard: hard navigations (landing traffic from search) and soft navigations (people moving around inside the app).

### Step 3: trace the slow clicks in DevTools

Chrome DevTools shows soft navigations in the Performance panel's Live Metrics view and in the trace view through Insights and markers.

Record a trace while clicking through your busiest routes and look for long tasks right after each click. A long task is any task over 50 milliseconds, according to web.dev. These are what push INP past 200 ms.

## Fix 1: split JavaScript by route

The highest value fix for both LCP and INP is to stop shipping the whole app in one file. web.dev's code splitting guidance recommends loading only the code the first route needs at startup, using dynamic `import()`, and calls splitting at the route or component level the simpler approach in a client side framework.

In React, route level splitting with `React.lazy` and `Suspense` looks like this:

```jsx
import { lazy, Suspense } from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';

const Home = lazy(() => import('./routes/Home'));
const Pricing = lazy(() => import('./routes/Pricing'));
const Dashboard = lazy(() => import('./routes/Dashboard'));

export default function App() {
  return (
    <BrowserRouter>
      <Suspense fallback={<div className="route-skeleton" />}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/pricing" element={<Pricing />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}
```

The same guidance suggests putting third party dependencies in a separate vendor bundle. It changes less often, so the browser can keep it cached between deploys.

## Fix 2: server render or pre-render the pages people land on

A fully client rendered app sends a near empty HTML shell. The browser has to download and run the bundle before any real content exists, so the LCP element waits for JavaScript. web.dev's code splitting guidance says that if your site relies entirely on client side rendering, you should use server side rendering so the browser gets meaningful markup early.

This matters for crawling too. Google's [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) explains that Googlebot crawls, then queues pages for rendering in a headless Chromium, and that rendering can take seconds or longer. Google calls server side rendering or pre-rendering "still a very good option", because it makes the site faster for users and crawlers.

A hybrid setup usually works best. Render marketing, blog and product pages on the server or at build time, and keep the logged in dashboard client rendered.

The same Google page has two SPA rules that are easy to miss:

- Use the History API (`pushState`) with real `<a href="/path">` links. Googlebot cannot reliably resolve hash fragment URLs like `#/products`.
- SPAs often cannot return a real 404 status. Either redirect with JavaScript to a server URL that returns 404, or add a `noindex` robots meta tag to error views.

## Fix 3: hydrate in pieces with Suspense

Hydration attaches event handlers to HTML the server already sent. If the whole page must hydrate before anything responds, early clicks wait.

Vercel documented this on its own site in [Improving INP with React 18 and Suspense](https://vercel.com/blog/improving-interaction-to-next-paint-with-react-18-and-suspense). By wrapping major sections of the nextjs.org home page in `Suspense` boundaries so they hydrate independently, Total Blocking Time in Lighthouse dropped from 430 ms to 80 ms. Field INP after the rollout was 48 ms, well inside the 200 ms "good" limit.

Chrome's article on INP in frameworks recommends `startTransition` and `Suspense` for React and Next.js, and notes that Next.js routing uses `startTransition` by default.

## Fix 4: break up long tasks in route transitions

One click on a nav link can trigger route matching, data fetching, component teardown and a fresh render, all on the main thread. Datadog points out that SPAs with heavy animations and complex layouts also tend to produce many long animation frames, which Google defines as frames over 50 ms.

web.dev's guide to [optimizing long tasks](https://web.dev/articles/optimize-long-tasks) recommends doing the user visible work first, then yielding with `scheduler.yield()` so the browser can paint:

```js
async function saveSettings () {
  // Do critical work that is user-visible:
  validateForm();
  showSpinner();
  updateUI();

  // Yield to the main thread:
  await scheduler.yield()

  // Work that isn't user-visible, continued in a separate task:
  saveToDatabase();
  sendAnalytics();
}
```

`scheduler.yield()` works in Chrome 129, Edge 129 and Firefox 142, but not Safari, so web.dev suggests a fallback that wraps `setTimeout` in a Promise. In loops, yield about every 50 ms rather than on every pass, because each yield has a cost. Our explainer on the [JavaScript event loop](/javascript-event-loop/) covers why this frees the browser to paint.

## Fix 5: keep layout stable after each route change

With soft navigations, CLS restarts on every route, so each screen must be stable on its own. Reserve space for anything that arrives after the route renders: images and video with width and height, data lists with skeletons the same size as the loaded content, and ad or widget slots with a fixed height. Our [CLS guide](/cumulative-layout-shift-cls-explained/) has the full list of causes.

![Six step plan to fix Core Web Vitals in a single page app, from soft navigation reporting to stable layouts](/images/infographics/ig-core-web-vitals-for-single-page-applications-2.webp)

## How popular frameworks perform

Framework data is old but useful as a baseline. Chrome's INP in frameworks article lists the share of origins passing INP in June 2023 CrUX data:

| Framework | Mobile INP pass rate | Desktop INP pass rate |
|---|---|---|
| Angular (v2+) | 28.6% | 83.6% |
| Next.js | 28.5% | 87.3% |
| Nuxt.js | 32.0% | 91.2% |
| Preact | 48.6% | 92.8% |
| Vue (v2+) | 50.3% | 94.1% |
| Lit | 50.0% | 88.3% |

Astro's 2023 Web Framework Performance Report, built on CrUX and HTTP Archive data, found that roughly one in four Next.js sites and one in five Nuxt sites passed all Core Web Vitals, against a 40.5% average across tested sites. The average INP pass rate was 60.9%.

Both reports predate soft navigation data and warn against picking a framework from these numbers alone. Treat them as a sign that mobile INP is where SPA frameworks struggle most.

## SPA Core Web Vitals checklist

Use this list before each release:

- [ ] `web-vitals` v6 or later is installed and `reportSoftNavs: true` is set for LCP, INP and CLS.
- [ ] Your dashboard splits hard navigations (landing traffic) from soft navigations (in app routes).
- [ ] Every important route, not just the homepage, has p75 LCP of 2.5 s or less, INP of 200 ms or less and CLS of 0.1 or less.
- [ ] Each route loads its own JavaScript chunk through dynamic `import()`.
- [ ] Landing pages from search are server rendered or pre-rendered.
- [ ] Large sections hydrate inside `Suspense` boundaries.
- [ ] No task over 50 ms runs right after a nav click; non visible work comes after `scheduler.yield()`.
- [ ] Links use real `href` paths and the History API, not hash fragments.
- [ ] Error views return a real 404 or carry a `noindex` tag.
- [ ] Content that loads after a route change has reserved space.
- [ ] You check the experimental CrUX soft navigation metrics each month.

## Common mistakes with SPA Core Web Vitals

**Only measuring the homepage.** Lighthouse and stable CrUX mostly see the first load. Soft navigation problems live on the routes after it.

**Reading one blended session score.** Without `reportSoftNavs`, a slow click on the tenth screen counts against the landing URL. Turn it on so results are tied to the route where they happened.

**Shipping one giant bundle.** Every route pays for code it never uses, and the first LCP waits for all of it.

**Doing all the work inside the click handler.** Analytics, logging and non visible updates can wait until after the next paint.

**Using hash URLs.** Googlebot cannot reliably resolve `#/route` links, and soft navigation detection needs a visible URL change.

**Rewriting the app to chase a score.** Google's SPA FAQ says not to switch from an SPA to a multi page site only to improve Core Web Vitals. Switch only if the new architecture will improve user experience. Hybrid rendering plus code splitting usually solves most of the pain.

**Panicking over the new data.** The CrUX soft navigation metrics are experimental and may move month to month. Watch the trend, and read our [Core Web Vitals 2026 guide](/core-web-vitals-2026/) for the wider changes this year.

## FAQ about Core Web Vitals for single page applications

### Are single page applications bad for Core Web Vitals?

No. Google says it has no preference about architecture or technology. SPAs often struggle with mobile INP and first load LCP because of heavy JavaScript, but route splitting, server rendering and smaller tasks fix most of that.

### Does Google measure Core Web Vitals on SPA route changes?

Chrome 151 measures route changes as soft navigations, and CrUX has published experimental soft navigation metrics since October 2026. Stable scores are unchanged for now. Google aims to make the new metrics stable in May 2027, after which Search Console will use them.

### What is a soft navigation?

It is a route change inside an SPA that a user action starts, that changes the visible URL and that leads to a visible paint, without loading a new HTML document. Chrome resets LCP, INP and CLS for each one.

### Why does INP get worse in my React or Vue app?

A single click can trigger route matching, data fetching, teardown and a new render on the main thread. Any task over 50 ms delays the next paint. Split code by route, hydrate in `Suspense` boundaries and yield with `scheduler.yield()`.

### How do I measure LCP for each route in an SPA?

Use `web-vitals` version 6 or later with `{reportSoftNavs: true}` on `onLCP`. Each report includes `navigationId` and `navigationURL`, so you can group LCP by route. Note that soft navigation LCP only counts new content painted after the click.

### Is TTFB zero for soft navigations?

Yes, in the `web-vitals` library. No new document is requested from the server, so TTFB is reported as 0 for every soft navigation.

### Does server side rendering fix Core Web Vitals on its own?

It fixes most of the first load LCP problem, because real content arrives in the HTML. It does not fix a heavy route transition, so pair it with code splitting and shorter tasks for INP.
