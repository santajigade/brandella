---
title: "AI Web Development Mistakes: Chrome Lists the Top 10 Fixes"
slug: "ai-web-development-mistakes-chrome-top-10"
date: "2026-11-13T18:15:00+05:30"
updated: "2026-12-16T12:43:00+05:30"
author: "santajigade"
categories: ["development", "html_css"]
primaryCategory: "html_css"
tags: ["Chrome", "AI coding agents", "Modern Web Guidance", "Core Web Vitals", "accessibility"]
description: "Chrome listed the top 10 AI web development mistakes coding agents make, from focus traps to layout shifts. What each fix means for your marketing site."
focusKeyword: "ai web development mistakes"
takeaways:
  - "The Chrome team published a list of the top 10 things AI coding agents get wrong in web development on November 11, 2026."
  - "Chrome's evals show agents pass about 52% of Modern Web Guidance checks without guidance and 91% with it installed."
  - "Common mistakes include custom JavaScript for focus traps, swipe gestures and overlays where native features like popover and Scroll Snap work better."
  - "Videos without explicit width and height and old A/B testing anti flicker snippets cause layout shifts and can delay LCP on landing pages."
  - "Teams should install the guidance, audit top templates, fix media sizes, test with a keyboard and add a strict CSP."
image: "/images/covers/ai-web-development-mistakes-chrome-top-10.webp"
imageAlt: "Top 10 AI web development mistakes listed by Chrome"
format: "md"
---

Unguided coding agents pass about half of Chrome's web quality checks. With the right guidance installed, they pass about nine in ten. That gap is the starting point of [Top 10 things AI gets wrong in web development](https://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev), a post by Philip Walton published on Chrome for Developers on November 11, 2026, which lists the most common AI web development mistakes and the native browser features that fix them.

It follows the Modern Web Guidance 1.0 release we covered in [our earlier post](/modern-web-guidance-ai-coding-agents/). If an AI agent builds your landing pages, forms or theme, these are the bugs most likely hiding in that code, and several of them touch accessibility, Core Web Vitals and conversion rates.

![Chrome evals: AI agents pass about 52% of checks without guidance and 91% with it](/images/infographics/ig-ai-web-development-mistakes-chrome-top-10-1.webp)

## 52% versus 91%: what Chrome's evals measured

Chrome says unguided agents pass about 50% of the Modern Web Guidance eval checks and about 90% once the guidance is installed. The chart in the post gives the exact averages: 52% and 91%.

<figure class="src-visual"><img src="/images/source/ai-web-development-mistakes-chrome-top-10-1.webp" alt="Chrome chart of average eval pass rates for coding agents, 52% without Modern Web Guidance and 91% with it"><figcaption>Image: <a href="https://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev" rel="nofollow noopener" target="_blank">Google Chrome</a></figcaption></figure>

These are Chrome's own evals, run against Chrome's own guidance, so read them as a direction rather than an independent benchmark. The direction is still clear: most of the failures come from agents writing custom code for things the browser already handles.

The ten items fall into four groups. Three are accessibility, three are user experience, two are performance and two are security.

## The ten areas where agents slip

| Area | What AI agents often do | Chrome's recommended fix |
|---|---|---|
| Keyboard focus | Manual JavaScript focus traps, every item a tab stop | Modal `<dialog>` or `inert`, roving `tabindex`, 3:1 focus contrast |
| Reduced motion | Smooth scroll and view transitions always on | Gate them behind `prefers-reduced-motion` |
| Forms | Errors on untouched fields, placeholders as hints | `:user-invalid`, persistent hints above inputs with `aria-describedby` |
| Swipe gestures | Custom `touchmove` logic on the main thread | CSS Scroll Snap and scroll driven animations |
| Dialogs and popovers | Fixed overlays with click outside handlers | `popover` attribute, `<dialog>`, `@starting-style` |
| Dark mode | No `color-scheme`, white flash, no system option | Color scheme meta tag, `light-dark()`, a system default choice |
| Responsiveness (INP) | Custom `setTimeout()` queues | `scheduler.yield()`, `content-visibility: auto` |
| Layout shifts (CLS) | Videos without size, static `vh` units | Set `width` and `height`, use `dvh` and `svh`, `font-size-adjust` |
| Security | Hand rolled sanitizers, loose Trusted Types | Native `setHTML()`, strict nonce based CSP with `'strict-dynamic'` |
| Passkeys | Manual Base64URL conversion | `parseCreationOptionsFromJSON()`, `getClientCapabilities()` |

Read down the right hand column and a pattern shows. Almost every fix is a built in element, attribute or API: `<dialog>`, `popover`, Scroll Snap, `setHTML()`. Custom focus traps, swipe handlers and overlay scripts add code and bugs, and they often break keyboard and screen reader users. The native versions are lighter and accessible by default.

Dark mode is a good example. Chrome's advice matches our [dark mode CSS architecture](/dark-mode-css-architecture/) guide: set `color-scheme` so form controls and scrollbars follow the theme, instead of patching each one.

## AI web development mistakes that cost marketing sites most

Not all ten matter equally to a marketing team. Three map straight onto metrics you already report.

### Layout shifts on landing pages

Chrome notes that a `<video>` element without explicit `width` and `height` defaults to 300 by 150 pixels and shifts the layout once its metadata loads. It also flags old anti flicker snippets used by client side A/B testing tools: they hide the page with `opacity: 0` or `visibility: hidden` plus multi second timeouts, which delays LCP and leaves invisible elements clickable. Chrome suggests scripts with `blocking="render"` where browsers support it.

Both problems are common on campaign pages. Chrome points to the [web.dev CLS article](https://web.dev/articles/cls) for background, and our guide to [Cumulative Layout Shift](/cumulative-layout-shift-cls-explained/) explains why it affects rankings and user trust.

### Slow responses on mid range phones

Agents tend to skip `content-visibility: auto` on long grids and lean on scroll listeners. That makes pages feel slow on mid range phones, and it shows up in [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/). Chrome's fix is to break up long work with `scheduler.postTask()` and `scheduler.yield()`, and to hide inactive views with `content-visibility: hidden` plus `inert`.

For truly heavy calculations, [JavaScript web workers](/javascript-web-workers/) move the work off the main thread. The [web.dev INP article](https://web.dev/articles/inp) explains how the metric is measured, and for React or Vue apps our guide to [Core Web Vitals for single page applications](/core-web-vitals-for-single-page-applications/) shows how to measure INP on each route.

### Forms that lose leads

Validation that flags fields before anyone has typed, and hints hidden under autofill popovers, cost leads. Chrome's fix is `:user-invalid`, an `aria-invalid` value kept in sync, and hints placed above inputs. Our guide to [accessible HTML forms](/accessible-html-forms-practical-guide/) covers the same ground.

## Pre launch checks for AI built pages

![Six steps to audit AI written code for the top 10 mistakes](/images/infographics/ig-ai-web-development-mistakes-chrome-top-10-2.webp)

These are our recommendations, based on the Chrome post. Run them on your homepage, main landing page and contact form first.

- Install the guidance for your coding agent with `npx modern-web-guidance@latest install`, the command Chrome gives in the post.
- Add `width` and `height` to every image and video, and swap static `vh` for `dvh` or `svh`. These are quick CLS wins.
- Tab through menus, dialogs and forms. Focus should move into each new view and return when it closes.
- Remove old A/B test anti flicker code that hides the page with `opacity: 0` and long timeouts.
- Ask your developer for a strict CSP. Chrome notes that agents do not add CSP headers unless asked.
- Send feedback or report gaps on [GitHub](https://github.com/GoogleChrome/modern-web-guidance-src/issues), where Chrome invites it, and expect the list and guides to keep changing.
