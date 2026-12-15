---
title: "JavaScript AB Testing Script: Build a Flicker Free A/B Test"
slug: "javascript-ab-testing-script"
date: "2026-08-27T12:15:48"
updated: "2026-12-07T08:51:11+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "javascript"
tags: ["A/B testing", "JavaScript", "GA4", "conversion rate optimization"]
description: "Build a javascript ab testing script that keeps every visitor in one bucket, avoids flicker, sends results to GA4 and tells you when a winner is real."
focusKeyword: "javascript ab testing script"
takeaways:
  - "A test only means something if each visitor stays in the same bucket, so store a visitor ID and hash it with the test name."
  - "Plain FNV-1a split our 3 way test unevenly on sequential IDs; adding MurmurHash3's final mix brought every bucket within 1 point of target."
  - "Pick the variant in a tiny head script and let CSS show it through a data attribute, so visitors never see the wrong version flash."
  - "Custom GA4 parameters such as variant only appear in reports after you register them as custom dimensions."
  - "At a 3% conversion rate you need about 13,900 visitors per variant to detect a 20% lift, so plan sample size before you start."
image: "/wp-content/uploads/2026/08/javascript-ab-testing-script.webp"
imageAlt: "javascript ab testing script"
words: 2614
views: 39
kind: "guide"
format: "md"
---

A javascript ab testing script splits visitors into a control group and a variant group, keeps each person in the same group on every visit, and records which group converts better. You can build one in about 40 lines: a stored visitor ID, a hash that turns the ID into a bucket, a data attribute that shows the right version, and a dataLayer event for GA4.

We ran every JavaScript example below in Node.js 22 before publishing, and the outputs shown are what it printed. After the script itself, we cover flicker, Google's SEO rules, sample size and how to tell whether a winner is real. Our [JavaScript live search filter](/javascript-live-search-filter-7-steps-to-build-one-from-scratch/) tutorial follows the same approach, with real keystroke by keystroke output.

If you are new to testing in general, our [conversion rate optimization guide](/conversion-rate-optimization/) explains where A/B tests fit in a wider CRO plan.

## What a JavaScript AB testing script has to do

Every A/B test does four jobs, whether it comes from a paid platform or 40 lines of your own code. If one is missing, the final numbers can't be trusted.

| Job | What goes wrong without it | How this guide handles it |
|---|---|---|
| Assign | Groups are not random, so they differ before the test even starts | Hash of test name plus visitor ID |
| Persist | A returning visitor sees control today and the variant tomorrow | Visitor ID kept in localStorage or a cookie |
| Display | The old version flashes before the new one appears | Head script sets a data attribute, CSS does the rest |
| Measure | You know who saw what, but not who converted | Exposure and conversion events in the dataLayer |

Take a store testing a green checkout button against its current blue one. The test only teaches you something if every visitor who saw green keeps seeing green for the whole test. A visitor who flips halfway through checkout belongs to neither group, and enough of them ruin the result.

## Why Math.random() on every page load breaks your test

The most common homemade script rolls a new random number each time the page loads. A quick test looks fine, because the overall split still lands near 50/50, but the same visitor keeps changing groups.

```javascript
function assignNaive() {
  return Math.random() < 0.5 ? 'control' : 'variant'; // new roll on every page load
}

const TEST_KEY = 'ab_test_homepage-cta-color';
function assignPersisted() {
  const stored = localStorage.getItem(TEST_KEY);
  if (stored) return stored;
  const fresh = Math.random() < 0.5 ? 'control' : 'variant';
  localStorage.setItem(TEST_KEY, fresh);
  return fresh;
}
```

When we first published this guide, we ran both functions for five page loads of the same visitor in real Chromium with Playwright. The naive version changed its answer between loads and the persisted version did not:

![Playwright output: five reloads of the naive script flip between control and variant, the localStorage version stays on control every time](/images/infographics/ig-javascript-ab-testing-script-reloads.webp)

Saving the first roll fixes the flip for one test. You still can't recreate that assignment anywhere else, such as on your server or in a data export. A hash can.

## Deterministic bucketing with a hash

A hash function turns a string into a number, and the same string always gives the same number. Feed it `homepage-cta-color:user_47291` and you get the same bucket on every page, on any device that shares the ID, and on your server.

The classic choice in small scripts is FNV-1a. Its 32-bit version starts from the offset basis 2166136261 (hex 0x811c9dc5) and multiplies by the prime 16777619 (hex 0x01000193), as the [Fowler Noll Vo hash function reference](https://en.wikipedia.org/wiki/Fowler%E2%80%93Noll%E2%80%93Vo_hash_function) shows. It is fast and small. It isn't a cryptographic hash, and bucketing doesn't need one.

```javascript
// FNV-1a hash plus MurmurHash3's final mix: same string in, same number out
function hashString(str) {
  let h = 0x811c9dc5;                 // FNV offset basis
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 0x01000193);     // FNV prime
  }
  h ^= h >>> 16;                      // final mix spreads small input
  h = Math.imul(h, 0x85ebca6b);       // changes across all 32 bits
  h ^= h >>> 13;
  h = Math.imul(h, 0xc2b2ae35);
  h ^= h >>> 16;
  return h >>> 0;                     // unsigned 32-bit integer
}

function assignVariant(userId, testName, weights = { control: 0.5, variant: 0.5 }) {
  const ratio = hashString(`${testName}:${userId}`) / 4294967296; // 0 to just under 1
  let cumulative = 0;
  for (const [name, weight] of Object.entries(weights)) {
    cumulative += weight;
    if (ratio < cumulative) return name;
  }
  return Object.keys(weights)[0];     // safety net if weights add up to less than 1
}
```

`Math.imul` does a [C like 32-bit integer multiplication, according to MDN](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/Math/imul), which keeps the hash inside 32 bits without slow BigInt maths. The `>>> 0` at the end turns the result into a positive number, so dividing by 2 to the power of 32 gives a ratio from 0 up to just under 1.

### Why we added a final mixing step

The first version of this article used plain FNV-1a. When we tested it with a three way split on 100,000 sequential IDs (`user_0` to `user_99999`), one bucket came out at 31.7% instead of 33%. That gap is far too big to be chance on 100,000 visitors. Sequential IDs differ by only a character or two, and plain FNV-1a does not spread those small changes evenly across the top bits.

The fix is the five line finalizer from [MurmurHash3's reference code](https://chromium.googlesource.com/external/smhasher/+/58dd8869da8c95f5c26ec70a6cdd243a7647c8fc/MurmurHash3.cpp), whose comment says it exists to "force all bits of a hash block to avalanche". Here is our test script and its real output:

```javascript
const { assignVariant } = require('./bucket.js');

function count(testName, weights) {
  const totals = {};
  for (let i = 0; i < 100000; i++) {
    const v = assignVariant(`user_${i}`, testName, weights);
    totals[v] = (totals[v] || 0) + 1;
  }
  return totals;
}

console.log('50/50:', count('homepage-cta-color'));
console.log('80/20:', count('checkout-flow', { control: 0.8, variant: 0.2 }));
console.log('A/B/C:', count('pricing-layout', { control: 0.34, b: 0.33, c: 0.33 }));

const repeat = Array.from({ length: 5 }, () => assignVariant('user_47291', 'homepage-cta-color'));
console.log('same user, 5 calls:', repeat);
```

```text
$ node distribution_demo.js
50/50: { variant: 49917, control: 50083 }
80/20: { control: 79930, variant: 20070 }
A/B/C: { c: 32987, b: 33080, control: 33933 }
same user, 5 calls: [ 'variant', 'variant', 'variant', 'variant', 'variant' ]
```

| Split tested on 100,000 IDs | Target | Plain FNV-1a | FNV-1a plus final mix |
|---|---|---|---|
| 50/50, control share | 50% | 50.11% | 50.08% |
| 3 way, bucket B share | 33% | 31.74% | 33.08% |
| 3 way, control share | 34% | 34.34% | 33.93% |
| Same user, 5 calls | Same answer | Same answer | Same answer |

Both versions are deterministic, but only the mixed one is also even, and that matters once you test more than two versions.

## Weighted splits: ramping a risky change safely

Not every test should start at 50/50. A change to a checkout flow is safer at 90/10 or 80/20 first, so a bug only reaches a small slice of real buyers while you watch the numbers.

The `assignVariant` function already supports this. Pass `{ control: 0.8, variant: 0.2 }` and the cumulative check moves the cut point. Our run above landed at 79.93% and 20.07%.

Two rules keep weighted tests honest. First, only compare people who entered under the same weights: if you move from 90/10 to 50/50 midway, early visitors were assigned under different odds, so start a new test name or analyse each period separately.

Second, check the observed split against the target. A test set to 50/50 that settles at 60/40 almost always points to a bug, such as a redirect that drops one group or a bot filter that hits one variant harder.

## The full browser script, step by step

Here are the pieces in one small script that goes inline in the page `<head>`. It runs before the body paints, so the right version shows from the first frame.

```javascript
(function () {
  var TEST = 'homepage-cta-color';
  var WEIGHTS = { control: 0.5, variant: 0.5 };

  function hashString(str) {
    var h = 0x811c9dc5;
    for (var i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 0x01000193);
    }
    h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b);
    h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35);
    h ^= h >>> 16;
    return h >>> 0;
  }

  function pick(id) {
    var ratio = hashString(TEST + ':' + id) / 4294967296, sum = 0;
    for (var name in WEIGHTS) {
      sum += WEIGHTS[name];
      if (ratio < sum) return name;
    }
    return 'control';
  }

  function getUserId() {
    try {
      var id = localStorage.getItem('ab_uid');
      if (!id) {
        id = Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
        localStorage.setItem('ab_uid', id);
      }
      return id;
    } catch (e) {
      return null; // storage blocked: show control, do not count this visitor
    }
  }

  // QA override: add ?ab=variant or ?ab=control to the URL
  var forced = new URLSearchParams(location.search).get('ab');
  var id = getUserId();
  var variant = WEIGHTS.hasOwnProperty(forced) ? forced : (id ? pick(id) : 'control');

  document.documentElement.setAttribute('data-ab-' + TEST, variant);
  window.abVariant = variant;

  if (id && !forced) {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: 'ab_test_exposure', test_name: TEST, variant: variant });
  }
})();
```

Then CSS does the visual change. Nothing in the DOM moves, so there is no late swap:

```html
<style>
  [data-ab-homepage-cta-color="variant"] .cta { background: #2e9e44; }
</style>
```

We tested the script in Node with a fake `localStorage`, `document` and `location`. Real output:

```text
$ node test_browser.js
5 page loads, same visitor: [ 'control', 'control', 'control', 'control', 'control' ]
html attribute: { 'data-ab-homepage-cta-color': 'control' } dataLayer: [{"event":"ab_test_exposure","test_name":"homepage-cta-color","variant":"control"}]
QA override ?ab=variant: variant | dataLayer: undefined
storage blocked: control | dataLayer: undefined
20,000 new visitors: { control: 10049, variant: 9951 }
```

A few choices in that script are deliberate:

- The try and catch around localStorage: [MDN's localStorage page](https://developer.mozilla.org/Web/API/Window/localStorage) says it can throw a `SecurityError`, for example when the user has set the browser to block sites from storing data. Without the catch, one blocked visitor would crash the whole script.
- Blocked visitors see control and are not counted, because their bucket can't be kept.
- QA previews with `?ab=variant` don't fire events, so your own checks stay out of the data.
- Exposure is logged on every page view, because you need the number of people who saw each version, not just the ones who converted.

### Server side bucketing with Node.js

If your pages are rendered on a server, run the same hash there and put the variant in the first HTML response. The visitor ID lives in a cookie instead of localStorage:

```javascript
const http = require('http');
const crypto = require('crypto');
const { assignVariant } = require('./bucket.js');

const server = http.createServer((req, res) => {
  const cookies = Object.fromEntries((req.headers.cookie || '')
    .split(';').filter(Boolean).map(c => c.trim().split('=')));
  const uid = cookies.ab_uid || crypto.randomUUID();
  const variant = assignVariant(uid, 'homepage-cta-color');

  res.setHeader('Set-Cookie', `ab_uid=${uid}; Path=/; Max-Age=7776000; SameSite=Lax`);
  res.setHeader('Content-Type', 'text/html');
  res.end(`<html data-ab-homepage-cta-color="${variant}"><body>
    <a class="cta" href="/signup">Start free trial</a></body></html>`);
});
module.exports = server;
if (require.main === module) server.listen(3000);
```

In our test, a first request got a new cookie and the variant, and four repeat requests with that cookie returned the variant every time. Because the hash is the same on both sides, browser code and server code always agree on a visitor's bucket.

![Seven steps of a JavaScript A/B testing script, from storing a visitor ID to running a z-test at the planned sample size](/images/infographics/ig-javascript-ab-testing-script-1.webp)

## Avoiding flicker without hurting Core Web Vitals

Flicker is the flash of the original page before the script swaps in the variant. It looks broken, and people in the variant group end up seeing both versions.

Chrome's guide to [flicker free client side A/B testing](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/flicker-free-client-side-ab-testing) gives clear advice:

- Put the experiment script in the `<head>` with `blocking="render"`, and keep its execution under 100 ms.
- Apply variants with a data attribute on `<html>` and CSS keyed to it, rather than direct DOM edits. Our guide to [HTML data attributes](/html-data-attributes-explained/) covers the naming rules and CSS selectors.
- Don't use `blocking="render"` on analytics or other scripts that change nothing visual.
- Prefer server side testing where you can, because it removes flicker entirely.

Our inline script follows those rules: it runs before the body exists and only sets an attribute. The older anti flicker trick hides the whole page until a vendor script loads, which swaps flicker for a blank screen. Chrome's guide uses a hide and a 4 second timeout only as a fallback for browsers without `blocking` support, and tells you not to combine `blocking="render"` with legacy anti flicker snippets. Our guide to [Core Web Vitals in 2026](/core-web-vitals-2026/) explains how to measure the paint metrics such delays affect.

## Sending results to GA4 with the dataLayer

Bucketing is half the job; the other half is recording who converted. If GA4 already runs through Google Tag Manager, push a conversion event when the goal action happens:

```javascript
function trackConversion(testName, variant) {
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    event: 'ab_test_conversion',
    test_name: testName,
    variant: variant
  });
}
// call once, when the goal action really happens (for example a form submit)
trackConversion('homepage-cta-color', window.abVariant);
```

```text
$ node track.js
[
  {
    event: 'ab_test_conversion',
    test_name: 'homepage-cta-color',
    variant: 'variant'
  }
]
```

In GTM, create a Custom Event trigger for `ab_test_exposure` and one for `ab_test_conversion`, with GA4 event tags that pass `test_name` and `variant` as parameters. Our walkthrough of [GA4 custom event tracking with Google Tag Manager](/ga4-custom-event-tracking-google-tag-manager/) shows each screen.

One step is easy to forget. Google's [event parameters documentation](https://developers.google.com/analytics/devguides/collection/ga4/event-parameters?client_type=gtm) says custom parameters must be registered as custom dimensions, and that without this "the parameter data is collected but isn't available for reporting." Registered data can take up to 48 hours to show. Our step by step guide to [custom dimensions in GA4](/custom-dimensions-in-ga4/) covers the setup.

## How many visitors you need and when a winner is real

The most damaging mistake in A/B testing isn't in the code: it's stopping too early. Evan Miller's well known article [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) shows that if you stop the first time a result looks significant, a test with no real difference can give a false positive 26.1% of the time, instead of the 5% you expected. His advice: fix the sample size in advance.

This function works out the visitors you need per variant at 95% confidence and 80% power:

```javascript
// Visitors needed per variant (two sided, 95% confidence, 80% power)
function sampleSizePerVariant(baseRate, relativeLift) {
  const zAlpha = 1.959964, zBeta = 0.841621;
  const p1 = baseRate, p2 = baseRate * (1 + relativeLift);
  const pBar = (p1 + p2) / 2;
  const a = zAlpha * Math.sqrt(2 * pBar * (1 - pBar));
  const b = zBeta * Math.sqrt(p1 * (1 - p1) + p2 * (1 - p2));
  return Math.ceil(((a + b) ** 2) / ((p2 - p1) ** 2));
}

// Two proportion z-test: is the gap between A and B bigger than chance?
function zTest(convA, visitorsA, convB, visitorsB) {
  const pA = convA / visitorsA, pB = convB / visitorsB;
  const pool = (convA + convB) / (visitorsA + visitorsB);
  const se = Math.sqrt(pool * (1 - pool) * (1 / visitorsA + 1 / visitorsB));
  const z = (pB - pA) / se;
  const pValue = 2 * (1 - normalCdf(Math.abs(z)));
  return { rateA: pA, rateB: pB, z: +z.toFixed(2), pValue: +pValue.toFixed(4) };
}

function normalCdf(x) { // Abramowitz and Stegun approximation
  const t = 1 / (1 + 0.2316419 * x);
  const d = 0.3989423 * Math.exp(-x * x / 2);
  return 1 - d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
}
```

```text
$ node stats.js
3% base, +20% lift: 13914
3% base, +10% lift: 53211
5% base, +20% lift: 8158
10% base, +20% lift: 3841
{ rateA: 0.03, rateB: 0.036071428571428574, z: 2.84, pValue: 0.0045 }
{ rateA: 0.03, rateB: 0.031785714285714285, z: 0.86, pValue: 0.3879 }
```

The 13,914 figure matches the roughly 13,900 visitors per variant that [Clickport's guide to testing without tools](https://clickport.io/blog/ab-testing-without-tools) gives for the same inputs. Halving the lift you want to detect almost quadruples the traffic you need.

![Visitors needed per variant at 95 percent confidence and 80 percent power for four conversion rate and lift combinations](/images/infographics/ig-javascript-ab-testing-script-2.webp)

Reading the two z-tests: 420 against 505 conversions out of 14,000 each gives a p value of 0.0045, well under 0.05, so that lift is very likely real. 420 against 445 gives 0.39, which is noise. Clickport also suggests running at least two weeks so weekday and weekend behaviour both show up.

## A/B testing and SEO: Google's rules

Testing does not hurt rankings if you follow Google's guide to [minimizing A/B testing impact in Google Search](https://developers.google.cn/search/docs/crawling-indexing/website-testing?hl=en):

- Don't cloak. Don't show one set of URLs to Googlebot and another to people.
- If the variant lives on a separate URL, give it a rel="canonical" pointing to the original. Google recommends this over a `noindex` tag.
- Use 302, not 301, redirects when you send visitors to a variant URL, so the original stays indexed.
- End the test when you have enough data, then update the page and remove the test script. Google warns that a test run for an unnecessarily long time may be read as an attempt to deceive search engines.

The data attribute approach in this guide keeps one URL, so canonical and redirect rules don't come into play at all.

## Your own script or a testing platform?

Google Optimize used to be the free default. [Google's sunset notice](https://support.google.com/analytics/answer/12979939) confirms that Optimize and Optimize 360 stopped working on 30 September 2023, and Google now points users to third party tools that connect to GA4, naming AB Tasty, Optimizely and VWO.

| Need | This script | Testing platform |
|---|---|---|
| One page test, a few versions | Yes | Yes |
| Stable buckets in browser and server | Yes, same hash | Yes |
| Visual editor for marketers | No, needs a developer | Usually yes |
| Built in significance maths | Manual, functions above | Built in |
| Same bucket across devices | Only with a logged in user ID | Usually yes |
| Running many tests that overlap | Needs extra planning | Built in |
| Cost | Free | Paid plans, some open source options |

A small script is enough for a developer running a handful of clear tests. A platform starts to make sense once marketers want to launch tests without code, or several teams test on the same pages. If you test ad copy too, our guide to [PPC ad copy testing](/ppc-ad-copy-testing/) covers the Google Ads side.

## Checklist before you launch a test

1. Write one hypothesis and one main metric, such as "green button raises checkout starts".
2. Work out the sample size with `sampleSizePerVariant()` and note the end date.
3. Give the test a unique name. Never reuse an old name, or old buckets carry over.
4. Put the inline script in the `<head>` and use CSS on the data attribute for the change.
5. Preview both versions with `?ab=control` and `?ab=variant`.
6. Confirm `ab_test_exposure` and `ab_test_conversion` arrive in GA4 DebugView.
7. Register `variant` and `test_name` as custom dimensions in GA4.
8. After a day, check the split is close to the target weights.
9. Don't peek and stop early. Read the result with `zTest()` at the planned size.
10. Ship the winner, then remove the test code and CSS.

## Common mistakes when building your own A/B test

- Rolling Math.random() on every page load, so visitors switch groups, as the Playwright test above showed.
- Swapping DOM content after the page paints, which causes flicker.
- Using plain FNV-1a for three or more variants. On similar IDs it tilted our split; add the final mix.
- Stopping the moment a result looks good. In Evan Miller's simulation, peeking pushed false positives to 26.1%.
- Counting only conversions. Without exposure events you can't work out a conversion rate per group.
- Counting your own visits. Use the QA override, which skips tracking, when you check your pages.
- Forgetting the GA4 custom dimension. Events arrive, but `variant` never becomes a report column.
- Changing weights midway without starting a new test, so visitors from different periods are no longer comparable.

## FAQ about JavaScript A/B testing scripts

### How do I do A/B testing with JavaScript without a tool?

Give each visitor a stored ID, hash it with the test name to pick a bucket, set a data attribute on the `<html>` tag in the head, and style each version with CSS. Then push exposure and conversion events to the dataLayer and analyse them in GA4.

### Is Math.random() good enough for A/B testing?

Only if you save the first result. Calling it on every page load puts the same visitor into different groups. Storing the result in localStorage works for one test, but a hash of a stored ID is better because the server can reproduce it.

### How do I stop flicker in client side A/B tests?

Choose the variant in a small inline script in the `<head>` and apply it through CSS on a data attribute. Chrome's guidance also suggests `blocking="render"` for small experiment scripts, and server side testing where possible.

### Does A/B testing hurt SEO?

Not if you follow Google's rules: no cloaking, rel="canonical" on alternate URLs, 302 redirects for variant URLs, and remove the test once it ends.

### How long should an A/B test run?

Until it reaches the sample size you worked out before starting, and ideally at least two full weeks. At a 3% conversion rate, detecting a 20% lift needs about 13,900 visitors per variant.

### Can I run an A/B test with Google Tag Manager?

Yes, GTM can send the script's exposure and conversion events to GA4 as custom events. Keep the bucketing script itself inline in the page head, though: Chrome's guidance is to run experiment scripts in the `<head>` before paint, and to keep analytics scripts out of that render blocking step.

### Does the same visitor get the same variant on another device?

Not with localStorage alone, because it belongs to one browser on one device. To keep the bucket across devices, hash a logged in user ID instead, on the server or in the browser.
