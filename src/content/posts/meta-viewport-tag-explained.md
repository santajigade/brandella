---
title: "Meta Viewport Tag: HTML Code, Values and Mobile SEO"
slug: "meta-viewport-tag-explained"
date: "2026-08-30T04:29:31"
updated: "2026-12-07T08:49:20+05:30"
author: "santajigade"
categories: ["development", "html"]
primaryCategory: "development"
tags: ["meta viewport", "responsive design", "mobile SEO", "HTML"]
description: "Meta viewport tag explained: the HTML code to copy, what each content value does, zoom and accessibility rules, and how to test it for mobile SEO."
focusKeyword: "meta viewport tag"
takeaways:
  - "Put one meta viewport tag in the head with width=device-width, initial-scale=1. It is the value MDN, web.dev and Lighthouse all show."
  - "Without the tag, our emulated iPhone 12 laid the page out at 980 pixels and shrank it to about 0.4x. With it, the layout was 390 pixels at 1x."
  - "Do not use user-scalable=no or a maximum-scale below 2. The W3C ACT rule and axe both treat that as a failure for low vision users."
  - "Google retired the Mobile Usability report in December 2023, so check the tag with Lighthouse and a real phone instead."
  - "The tag only sets the width. Your CSS still needs flexible images, relative widths and media queries."
image: "/wp-content/uploads/2026/08/meta-viewport-tag.webp"
imageAlt: "meta viewport tag"
words: 2628
views: 75
kind: "guide"
format: "md"
---

The meta viewport tag is one line of HTML in the `<head>` that tells a mobile browser how wide the page layout should be and how far zoomed in it should start. The version almost every site needs is `<meta name="viewport" content="width=device-width, initial-scale=1">`. Leave it out and phones lay the page out like a desktop screen, then shrink everything until the text is too small to read.

Below you'll find the code to copy, every value the tag accepts, and a real browser test of the difference it makes. We also cover the zoom rules that fail accessibility audits, how Lighthouse checks the tag in 2026, and the mistakes we see most often on live sites.

## Meta viewport tag HTML code to copy

Here is the standard tag inside a minimal page head:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Your page title</title>
</head>
```

Put it inside `<head>` once, near the top. The [MDN reference for the viewport meta element](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Viewport_meta_element) describes it as a `<meta>` element with `name="viewport"` whose `content` attribute holds a comma separated list of `key=value` pairs.

### What width=device-width, initial-scale=1 means

The two parts do different jobs:

- `width=device-width` makes the page as wide as the screen in device independent pixels, so your content can reflow to fit. That is how [web.dev's responsive design basics](https://web.dev/articles/responsive-web-design-basics) describes it.
- `initial-scale=1` keeps a 1:1 ratio between CSS pixels and device independent pixels in every orientation, so a phone turned to landscape uses the full width instead of zooming.

Lighthouse, MDN and web.dev all show this exact value. The Lighthouse documentation also notes that an `initial-scale` below 1 can switch on double tap to zoom, which makes the browser wait up to 300 milliseconds after each tap.

## Layout viewport vs visual viewport

A mobile browser tracks two viewports. The layout viewport is the width the browser uses to work out your CSS layout. The visual viewport is the part of that layout you can actually see right now, and it shrinks when someone pinches to zoom in.

The meta viewport tag controls the layout viewport. When there is no tag, browsers fall back to a wide, desktop style layout so that old sites built before responsive design still render. Apple's Safari documentation states it plainly: "The default width is 980 pixels."

MDN gives the consequence with an example. On a phone 640 pixels wide, a page without the tag may be laid out on a virtual 980 pixel viewport and then shrunk to fit. Media queries written for 640 pixels or 480 pixels never trigger, because as far as the browser is concerned the screen is 980 pixels wide.

## Proof: what the tag changes in a real browser

We loaded the same small page in Chromium with Playwright's iPhone 12 emulation, which reports a 390 pixel wide screen. We ran it once without a tag and then with five different tag values. For each run we read the layout width from `document.documentElement.clientWidth` and the zoom level from `window.visualViewport.scale`.

```js
// run once per tag value, same emulated iPhone 12 each time
const layoutWidth = await page.evaluate(() => document.documentElement.clientWidth);
const zoom = await page.evaluate(() => window.visualViewport.scale);
```

![Terminal output from Chromium showing the same emulated iPhone 12 with a 980 pixel layout viewport without a meta viewport tag and 390 pixels with one](/images/infographics/ig-meta-viewport-tag-explained-3.webp)

Here are the full results from our December 2026 rerun:

| Viewport tag on the page | Layout viewport | Starting zoom | What the visitor sees |
|---|---|---|---|
| No tag | 980 px | about 0.4x | Desktop layout shrunk to fit, tiny text |
| `width=device-width, initial-scale=1` | 390 px | 1x | Normal mobile layout |
| `width=device-width` | 390 px | 1x | Normal mobile layout |
| `initial-scale=1` | 390 px | 1x | Normal mobile layout in Chromium |
| `width=600` | 600 px | 0.65x | Layout too wide, zoomed out |
| `width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no` | 390 px | 1x | Looks fine, but pinch zoom is blocked |

That 980 versus 390 gap is the whole "my site looks zoomed out on my phone" complaint. Without the tag the browser believes it has 980 pixels to work with, so it lays the page out at that width and scales the result down to about 40 percent.

Watch the last row. A tag that blocks zoom looks perfect in a screenshot, so nobody notices until an accessibility audit fails (more on that below).

![Comparison of the same iPhone 12 page with no meta viewport tag, giving a 980 pixel layout at about 0.4x zoom, and with width=device-width, initial-scale=1, giving 390 pixels at 1x](/images/infographics/ig-meta-viewport-tag-explained-1.webp)

## All meta viewport tag content values

The `content` attribute accepts more than the two values most people use. This table lists every key on MDN's reference with its allowed values and our advice.

| Key | Allowed values | What it does | Advice |
|---|---|---|---|
| `width` | 1 to 10000, or `device-width` | Sets the layout viewport width (and the `vw` unit) | Always `device-width` |
| `height` | 1 to 10000, or `device-height` | Sets the minimum viewport height (and the `vh` unit) | Rarely needed, leave it out |
| `initial-scale` | 0.0 to 10.0 | Starting zoom level | Use `1`, never below 1 |
| `minimum-scale` | 0.0 to 10.0 | Smallest zoom allowed | Leave it out |
| `maximum-scale` | 0.0 to 10.0 | Largest zoom allowed | Leave it out, or at least 2 |
| `user-scalable` | `yes` or `no` (default `yes`) | Allows or blocks zoom | Never set `no` |
| `interactive-widget` | `resizes-visual`, `resizes-content`, `overlays-content` | How the on screen keyboard affects the viewport | Only when a layout needs it |
| `viewport-fit` | `auto`, `contain`, `cover` | How the page fills screens with notches and rounded corners | `cover` plus safe area padding for full bleed designs |

Two details from MDN matter here. First, when you also set `initial-scale`, `width` works as a minimum width, so `width=500, initial-scale=1` gives a wider viewport on screens wider than 500 pixels instead of zooming in. Second, if you leave out `initial-scale`, the browser chooses the starting zoom itself and may zoom out when content overflows. Adding `initial-scale=1` helps, but the real fix is to stop the overflow.

MDN also notes that browsers may ignore `maximum-scale`, `minimum-scale` and `user-scalable`, and that iOS 10 and later ignore them by default. So don't rely on them.

### viewport-fit=cover for notched screens

On phones with a notch or rounded corners, `viewport-fit=cover` lets your page fill the whole display instead of leaving empty bars at the edges. MDN recommends pairing it with the `env()` safe area inset variables so buttons and text are not hidden behind the cutout:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>
  body {
    padding: env(safe-area-inset-top) env(safe-area-inset-right)
             env(safe-area-inset-bottom) env(safe-area-inset-left);
  }
</style>
```

### interactive-widget and the on screen keyboard

The [Chrome team's post on viewport resize behavior](https://developer.chrome.com/blog/viewport-resize-behavior) explains a change that still catches people out. Since Chrome 108 on Android, the on screen keyboard shrinks only the visual viewport, not the layout viewport, which matches Chrome and Safari on iOS. A footer or chat box fixed to the bottom of the layout can therefore end up behind the keyboard.

If your design depended on the older behavior, you can opt back in:

```html
<meta name="viewport" content="width=device-width, initial-scale=1, interactive-widget=resizes-content">
```

`resizes-visual` is the default, `resizes-content` resizes both viewports (the pre 108 Android behavior), and `overlays-content` resizes neither, so the keyboard simply sits on top of the page. Chrome says the key works in Chrome 108 and later on Android, but not in Chrome on iOS or iPadOS.

## Why the meta viewport tag matters for mobile SEO

Google indexes and ranks the mobile version of your pages. Its [mobile first indexing guide](https://developers.google.com/search/mobile-sites/faq) says the mobile version is crawled with the smartphone agent, recommends responsive design as the easiest setup to maintain, and adds that only content shown on the mobile site is used for indexing.

None of the Google pages we read lists the viewport tag as a ranking factor on its own. The effect is indirect: without it, Googlebot Smartphone and your visitors both get a 980 pixel desktop layout squeezed onto a phone, with tiny text, sideways scrolling and links packed too close together. For the wider picture, see our guide to [mobile first indexing](/mobile-first-indexing-explained/) and our list of [mobile UX best practices for SEO](/mobile-ux-best-practices-for-seo/). Our [mobile SEO checklist](/mobile-seo-checklist-for-faster-rankings-2026/) puts the viewport tag alongside the other eight checks.

### What changed for testing in 2026

Two changes affect how you check the tag today.

1. The Mobile Usability report is gone. Google retired the Search Console Mobile Usability report, the Mobile Friendly Test tool and its API from 1 December 2023, as Search Engine Land reported at the time. Google points people to Lighthouse instead, and old Mobile Friendly Test links redirect there.
2. Lighthouse now treats it as a performance insight. The [Lighthouse viewport documentation](https://developer.chrome.com/docs/lighthouse/best-practices/viewport) says that as of Lighthouse 13 the old "has a viewport tag" audit moved into the "Optimize viewport for mobile" insight in the Performance section. The insight passes when `width` is set and `initial-scale` is 1 or more, and it warns that tap interactions may be delayed by up to 300 milliseconds if the viewport is not optimized for mobile.

So the tag affects how fast taps respond, not just layout. DebugBear notes that Chrome removed the tap delay back in 2014 (Chrome 32) for mobile optimized pages, while pages without a proper viewport keep double tap zoom and so keep the wait. If you are working on [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/), a missing tag is a cheap fix to rule out first.

## The accessibility trap: never disable zoom

The values `user-scalable=no` and `maximum-scale=1` both stop visitors from pinch zooming. Designers sometimes add them to stop iOS from zooming into form fields or to make a page "feel like an app". The cost: people with low vision can no longer enlarge text they cannot read.

The [W3C ACT rule "Meta viewport allows for zoom"](https://www.w3.org/WAI/standards-guidelines/act/rules/b4f0c3) sets two clear tests for any viewport tag that uses these keys:

- `user-scalable` must not be `no`.
- `maximum-scale` must not be less than 2.

The rule maps to WCAG success criterion 1.4.4 Resize text (Level AA). Deque's axe engine runs the same check as its `meta-viewport` rule and rates a failure as Critical. MDN adds that WCAG asks for at least 2x zoom and that 5x is best practice.

| Tag value | ACT rule result | Why |
|---|---|---|
| `width=device-width, initial-scale=1` | Pass (no zoom keys) | Zoom left to the browser |
| `user-scalable=yes` | Pass | Zoom allowed |
| `maximum-scale=2.0` | Pass | Zoom of 2x or more allowed |
| `user-scalable=no` | Fail | Zoom blocked |
| `maximum-scale=1.0` | Fail | No zoom beyond 1x |
| `initial-scale=0.8, maximum-scale=1.5` | Fail | Maximum zoom below 2 |

If a layout seems to need zoom blocked, the fix belongs in the CSS, not in the viewport tag.

## Where to add the meta viewport tag

The tag belongs in the shared template that builds your `<head>`, not in individual posts. On a CMS that is the theme's header or base layout; on a static site generator it is the base layout file. Add it once there and every page gets it. On a PHP site the same template can also print [PHP meta tags](/dynamic-meta-tags-php/) that change per page, such as the title and description.

Then check the final rendered HTML, not just the template. Themes, plugins, page builders and tag managers can each inject their own copy. DebugBear also found a real airline site where JavaScript rewrote a correct tag to `width=480` after the page loaded, so the static HTML passed while the live page failed Lighthouse.

## Step by step: test your meta viewport tag

![Six step checklist for testing a meta viewport tag: find it in the source, confirm one tag in the head, use the standard value, remove zoom blocking, run Lighthouse and test on a real phone](/images/infographics/ig-meta-viewport-tag-explained-2.webp)

1. Open the page, view the rendered source in your browser's developer tools and search for `name="viewport"`.
2. Count the tags. The webhint `meta-viewport` hint expects exactly one viewport tag, placed in `<head>`. A tag in `<body>` or a duplicate fails.
3. Check the value. It should be `width=device-width, initial-scale=1`. A fixed width such as `width=320` or `width=600` is not recommended.
4. Delete `user-scalable=no`, `minimum-scale` and any `maximum-scale` below 2.
5. In Chrome DevTools, run a mobile Lighthouse report and look for the "Optimize viewport for mobile" insight. Our guide to [measuring Core Web Vitals](/how-to-measure-core-web-vitals-tools-guide/) explains where Lighthouse fits next to PageSpeed Insights and CrUX.
6. Load the page on a real phone and scroll. If anything scrolls sideways, an element is wider than the screen. Our walkthrough on [how to test mobile friendliness](/how-to-test-mobile-friendliness-website/) covers more checks.

To see the tag and layout width in one line, paste this into the browser console on a phone or in device emulation:

```js
const tag = document.querySelectorAll('meta[name="viewport"]');
console.log(tag.length + " tag(s):", [...tag].map(t => t.content),
  "layout width:", document.documentElement.clientWidth);
```

## Common mistakes with the meta viewport tag

These are the problems we see most, and they match the issue lists from webhint, the ACT rule and SEO crawler glossaries such as seoClarity's:

- No tag at all. Usually on a page outside the main template, such as a separately built landing page or an old static page.
- Two tags. A theme and a plugin both add one. webhint flags any page with more than one.
- Tag outside the head. webhint fails a viewport tag placed in `<body>`.
- Fixed width. `width=600` or `width=320` forces a layout that does not match the device. In our test, `width=600` produced a 600 pixel layout zoomed out to 0.65x on a 390 pixel phone.
- Initial scale below 1. Lighthouse fails it, and it can bring back the 300 millisecond tap delay.
- Blocking zoom. `user-scalable=no` or `maximum-scale=1` fails the W3C ACT rule and axe.
- JavaScript that rewrites the tag. The static HTML looks right but the live page does not, as in the DebugBear airline example.
- Thinking the tag makes a site responsive. It only sets the width. As web.dev and W3Schools both point out, your CSS still has to fit that width.

## Size your content to the viewport

The tag gives your CSS the right width; your CSS still has to use it. As W3Schools puts it, people expect to scroll down a page, not sideways, so forcing horizontal scrolling or zooming out is a poor experience.

The practical rules from web.dev, W3Schools and digital.gov:

- Avoid large fixed width elements. digital.gov gives the example of an image with `style="width:600px;"`, which gets cut off on narrower screens.
- Give images `max-width: 100%` so they shrink to fit their container without growing past their real size, and set `width` and `height` attributes so the browser reserves space before they load.
- Use relative widths such as `width: 100%` rather than large absolute widths.
- Use CSS media queries to style small and large screens differently. For components that sit in columns of different widths, [CSS container queries](/css-container-queries-explained/) respond to the parent's size instead.

```css
img, video { max-width: 100%; height: auto; }

.container { width: 100%; max-width: 1200px; margin: 0 auto; }

@media (min-width: 768px) {
  .grid { display: grid; grid-template-columns: 1fr 1fr; }
}
```

For images that need different crops on different screens, our guide to the [HTML picture element for responsive images](/html-picture-element-responsive-images/) shows how to serve the right file to each viewport.

## FAQ about the meta viewport tag

### What is the meta viewport tag in HTML?

It is a `<meta name="viewport">` element in the page head whose `content` attribute tells mobile browsers how wide the layout should be and how zoomed in the page should start. Without it, most mobile browsers use a wide desktop layout of about 980 pixels and shrink it to fit.

### What is the correct meta viewport tag code?

For almost every responsive site, use `<meta name="viewport" content="width=device-width, initial-scale=1">`. MDN, web.dev and the Lighthouse documentation all show this value. Add `viewport-fit=cover` only if you design edge to edge for notched screens.

### Is the meta viewport tag a Google ranking factor?

Google does not list it as a ranking factor on its own. Google indexes the mobile version of your page, though, and without the tag that version renders as a shrunken desktop layout that is hard to read and use.

### Is initial-scale=1 required?

Not strictly. webhint only requires it for old Safari on iOS before version 9, and in our Chromium test `width=device-width` alone gave the same result. Keep it anyway, because MDN notes that without it the browser may zoom out when content overflows, and Lighthouse checks for an initial scale of 1 or more.

### Why does my page look zoomed out on mobile?

Most likely the viewport tag is missing, duplicated, or set to a fixed width. Without a tag, our emulated iPhone 12 laid the page out at 980 pixels and scaled it to about 0.4x, which is exactly the zoomed out look. If the tag is correct, look for an element wider than the screen.

### Should I use user-scalable=no?

No. The W3C ACT rule for WCAG 1.4.4 fails any viewport tag with `user-scalable=no` or a `maximum-scale` below 2, and axe rates it Critical. iOS 10 and later ignore it by default anyway, according to MDN.

### Can I check the meta viewport tag with a free tool?

Yes. Lighthouse in Chrome DevTools is free and flags a missing or weak viewport in its "Optimize viewport for mobile" insight. You can also read the tag and layout width with the console snippet above, and accessibility checkers built on axe flag zoom blocking through the `meta-viewport` rule.
