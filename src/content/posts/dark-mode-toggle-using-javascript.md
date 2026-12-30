---
title: "Dark Mode Toggle in JavaScript: No Flash, Saved Choice"
slug: "dark-mode-toggle-using-javascript"
date: "2026-08-24T06:39:49"
updated: "2026-12-30T12:53:00+05:30"
author: "santajigade"
categories: ["javascript"]
primaryCategory: "javascript"
tags: ["dark mode", "prefers-color-scheme", "color-scheme", "localStorage", "accessibility"]
description: "Build a dark mode toggle in JavaScript with a no flash head script, Light, Dark and System options, aria-pressed, OS change sync and full working code."
focusKeyword: "Dark Mode Toggle"
takeaways:
  - "Store only an explicit choice. Saving the OS theme on first load breaks the live system theme sync in many tutorials."
  - "A tiny inline script in the head, after a color-scheme meta tag and before your CSS, sets the theme before first paint."
  - "Give users Light, Dark and System, or one button with aria-pressed that keeps the same label in both states."
  - "Set color-scheme to the resolved theme, not light dark, or form controls follow the OS when the user picked the other theme."
  - "Listen for prefers-color-scheme changes and the storage event, so the page follows the OS and every open tab stays in sync."
image: "/wp-content/uploads/2026/08/Dark-Mode-Toggle.webp"
imageAlt: "Dark Mode Toggle"
words: 2292
views: 58
kind: "guide"
format: "md"
---

A dark mode toggle in JavaScript has three jobs: apply the right theme before the page paints, remember the user's explicit choice, and keep following the operating system when the user has not made one. The button is the easy part. Most bugs come from the order in which things run and from what gets saved.

This guide covers the JavaScript side: the head script that prevents a flash of the wrong theme, accessible toggle markup, a theme controller that syncs with OS changes and other tabs, and fixes for bugs found in a lot of copied tutorial code. The complete file is at the end. For the CSS side (palette tokens, semantic tokens and contrast in both themes), read our [dark mode CSS architecture](/dark-mode-css-architecture/) guide alongside this one.

## Decide first: two states or three?

Before writing code, decide what the toggle controls. If you only want to follow the operating system, you do not need JavaScript at all. A `prefers-color-scheme` media query in CSS does that on its own, and [MDN marks it](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme) widely available since January 2020, with the values `light` and `dark`. JavaScript comes in when users can override the system setting and the site remembers that choice.

| Toggle model | What the user can choose | Good for | Watch out for |
|---|---|---|---|
| No toggle, CSS only | Nothing; the page follows the OS | Simple sites | No way to override the OS |
| One button (two states) | Light or dark | Blogs, docs, most content sites | Once clicked, the page stops following the OS unless you add a reset |
| Light, Dark, System (three states) | Light, dark or follow the OS | Apps, dashboards, sites people visit daily | Slightly more UI to build |

The two state button is what most people expect, and it is what the original version of this article built. Its weak spot is that clicking it always saves a fixed theme, so there is no way back to "follow my system". The three state version keeps that option. The controller below supports both, so you can start with one button and add a System option later without rewriting it.

The order of priority stays the same in both models, the "preference cascade" from the first version of this guide: an explicit saved choice wins, then the OS preference, then a default (light).

## Stop the flash of the wrong theme

If the theme is applied by a script at the end of the page, the browser first paints the default light theme and then switches. Dark mode users see a white flash on every page load. The fix is to decide the theme before the first paint, which means a small script that runs early in the `<head>`.

```html
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- 1. Tell the browser both schemes are supported, before any CSS -->
  <meta name="color-scheme" content="light dark">

  <!-- 2. Resolve the theme before the stylesheet and the first paint -->
  <script>
    (function () {
      var pref = 'system';
      try { pref = localStorage.getItem('theme') || 'system'; } catch (e) {}
      if (pref !== 'light' && pref !== 'dark') pref = 'system';
      var dark = pref === 'dark' ||
        (pref === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches);
      var root = document.documentElement;
      root.dataset.theme = dark ? 'dark' : 'light';
      root.dataset.themePref = pref;
      root.style.colorScheme = dark ? 'dark' : 'light';
    })();
  </script>

  <!-- 3. Your CSS comes after -->
  <link rel="stylesheet" href="/css/site.css">
</head>
```

Why each piece is there:

- The meta tag. [web.dev explains](https://web.dev/articles/color-scheme) that `<meta name="color-scheme" content="dark light">` lets the browser use the right scheme before the CSS is even parsed. [MDN's color-scheme page](https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme) gives the same advice: put the meta tag before any CSS to help prevent flashes. [Chrome for Developers](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/dark-mode) adds that it helps but may not remove the flash completely, which is why the script is still needed.
- The inline script. Keep it inline rather than in a separate file, which would cost an extra request before first paint, and never give it `defer` or `async`. A small blocking script is the one case where blocking is what you want; our guide to [render blocking resources](/render-blocking-resources-css-javascript/) explains why other scripts should not do this. Keep it this short.
- The `try` and `catch`. Reading `localStorage` can throw when storage is blocked, for example by strict privacy settings. Without the guard, the script stops and the page falls back to the light theme for everyone.
- The value check. Anything other than `light` or `dark` counts as `system`, so an old or broken stored value cannot leave the page in a strange state.
- Writing `colorScheme` inline. This makes native parts of the page (scrollbars, form controls) match the chosen theme from the first frame.

It is the same idea as a flicker free A/B test: the change must happen before the browser shows anything. Our [JavaScript A/B testing script](/javascript-ab-testing-script/) guide uses the same early timing for a different job.

![Page load order for a flash free dark mode toggle: color-scheme meta tag, inline theme script, stylesheet, first paint, then the toggle controller](/images/infographics/ig-dark-mode-toggle-using-javascript-1.webp)

## Toggle markup that screen readers understand

The visual design of the switch is up to you. The markup decides whether people using a screen reader or a keyboard can use it.

### Option A: one button with aria-pressed

For a two state toggle, use a real `<button>` with `aria-pressed`. A screen reader then announces it as a toggle button and says whether it is pressed.

```html
<button type="button" id="theme-toggle" aria-pressed="false">
  <svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24">
    <path fill="currentColor" d="M12 3a9 9 0 1 0 9 9 7 7 0 0 1-9-9z"/>
  </svg>
  <span>Dark mode</span>
</button>
```

The rule that is easy to get wrong: with `aria-pressed`, the label stays the same in both states. "Dark mode, pressed" and "Dark mode, not pressed" are clear. If you also flip the label to "Light mode", a screen reader user hears "Light mode, pressed", which could mean either theme. Pick one approach: a fixed label with `aria-pressed`, or a changing label such as "Switch to light theme" with no `aria-pressed` at all.

Hide the icon from assistive technology with `aria-hidden="true"`, since the text already names the button. If your design shows only an icon, keep the text and hide it visually with a screen reader only class.

### Option B: Light, Dark and System as a radio group

For three states, plain radio buttons are the most robust choice. They need no ARIA, arrow keys move between options by default, and screen readers announce "1 of 3".

```html
<fieldset class="theme-picker">
  <legend>Theme</legend>
  <label><input type="radio" name="theme" value="light"> Light</label>
  <label><input type="radio" name="theme" value="dark"> Dark</label>
  <label><input type="radio" name="theme" value="system"> System</label>
</fieldset>
```

You can style the labels as a segmented control. Do not replace the inputs with `<div>` elements; you would then have to rebuild keyboard support and states by hand.

## The theme controller

This script runs after the page loads (put it at the end of `<body>` or load it with `defer`). It works with either option above, or with both on the same page.

```js
(function () {
  const KEY = 'theme';
  const media = window.matchMedia('(prefers-color-scheme: dark)');
  const root = document.documentElement;
  const button = document.getElementById('theme-toggle');
  const radios = document.querySelectorAll('input[name="theme"]');

  function readPref() {
    try {
      const v = localStorage.getItem(KEY);
      return v === 'light' || v === 'dark' ? v : 'system';
    } catch (e) {
      return 'system';
    }
  }

  function savePref(pref) {
    try {
      if (pref === 'system') localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, pref);
    } catch (e) {
      // Storage blocked: the theme still applies for this page view
    }
  }

  function resolve(pref) {
    if (pref === 'system') return media.matches ? 'dark' : 'light';
    return pref;
  }

  function apply(pref) {
    const theme = resolve(pref);
    root.dataset.theme = theme;
    root.dataset.themePref = pref;
    root.style.colorScheme = theme;
    if (button) button.setAttribute('aria-pressed', String(theme === 'dark'));
    radios.forEach((r) => { r.checked = r.value === pref; });
  }

  function choose(pref) {
    savePref(pref);
    apply(pref);
  }

  // Two state button: flip the theme the user currently sees
  if (button) {
    button.addEventListener('click', () => {
      choose(root.dataset.theme === 'dark' ? 'light' : 'dark');
    });
  }

  // Three state radio group
  radios.forEach((r) => {
    r.addEventListener('change', () => { if (r.checked) choose(r.value); });
  });

  // Follow the OS, but only while the user has no explicit choice
  media.addEventListener('change', () => {
    if (readPref() === 'system') apply('system');
  });

  // Another tab changed the theme: match it
  window.addEventListener('storage', (e) => {
    if (e.key === KEY || e.key === null) apply(readPref());
  });

  // Sync the controls with what the head script already set
  apply(readPref());
})();
```

### Following the operating system

Some people switch their OS between light and dark while your page is open. Chrome for Developers notes that the preference can change at any time, so you should listen for changes. The `change` listener on the media query does that.

The check inside it matters. If the user has picked a theme on your site, an OS change must not overwrite it. The controller only reacts while the saved preference is `system`. Very old Safari versions only supported the older `media.addListener()` method; if you still support them, call that when `addEventListener` is missing.

### Keeping open tabs in sync

The `storage` event fires in every other tab of the same site when `localStorage` changes. Without that listener, someone with three tabs open switches to dark in one and still sees light in the other two until they reload. With it, all tabs switch together. The event does not fire in the tab that made the change, which is why `choose()` applies the theme directly.

### When storage is blocked

If `localStorage` throws, `savePref()` fails quietly and the theme still changes for the current page. The next page load falls back to the OS preference. Without a server there is no better option, and a toggle that crashes the whole script would be worse.

## What the CSS needs from the toggle

The JavaScript sets two things on `<html>`: `data-theme="light"` or `data-theme="dark"`, and an inline `color-scheme`. All colours live in CSS custom properties, so the script never touches individual colours and adding a third theme later is a CSS change only.

```css
:root {
  color-scheme: light;
  --bg: #ffffff;
  --text: #1a1a1a;
  --border: #e0e0e0;
  --link: #0b57d0;
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #1a1a1a;
  --text: #f0f0f0;
  --border: #3a3a3a;
  --link: #8ab4f8;
}

body {
  background-color: var(--bg);
  color: var(--text);
}

a { color: var(--link); }

@media (prefers-reduced-motion: no-preference) {
  body { transition: background-color .2s ease, color .2s ease; }
}
```

Four details here fix real problems:

- `color-scheme` follows the chosen theme. The first version of this guide set `color-scheme: light dark` on `:root` for every user. That tells the browser both schemes are fine, so native controls follow the OS. A user who picks light mode on a dark OS then gets dark checkboxes and scrollbars on a light page. Setting `light` or `dark` per theme fixes it. MDN and Chrome for Developers both say to set it on `:root` or `html`, not only on `body`, because it also affects the canvas surface, default scrollbar colours and form controls.
- Links get their own dark colour. web.dev points out that the default link blue, `rgb(0, 0, 238)`, on black has a contrast ratio of only 2.23:1, which fails WCAG. If you only swap the background and text colours, every link becomes hard to read.
- Form controls can use `accent-color`. Chrome for Developers recommends it to tint checkboxes, radios and range sliders to match your theme.
- The transition respects motion settings. A short colour transition is fine for most people, but users who ask for reduced motion should get an instant switch.

web.dev puts the relationship this way: `color-scheme` "exclusively determines the default appearance", while `prefers-color-scheme` "determines the stylable appearance", and you should always combine the two. Because our script sets `color-scheme` directly, there is a shortcut for newer browsers: the `light-dark()` function. MDN's example is `color: light-dark(black, white)`, which picks the first colour under a light scheme and the second under a dark one. With it, one declaration like `--bg: light-dark(#ffffff, #1a1a1a)` replaces both theme blocks. It is newer than `color-scheme` itself (widely available since January 2022), so check support for your audience before relying on it.

## Bugs in common dark mode toggle code

Much of the dark mode code copied between tutorials, including the first version of this page, has the same few bugs.

| Bug | What the user sees | Fix |
|---|---|---|
| Saving the theme on first page load, before any click | The page never follows OS changes again, because a "choice" is always stored | Save only inside the click or change handler; on load, only read |
| `color-scheme: light dark` on `:root` with a manual override | Dark form controls on a light page, or the reverse | Set `color-scheme` to the resolved theme |
| Theme applied in a deferred or end of body script | White flash on every load for dark mode users | Inline head script before the stylesheet |
| No `try` and `catch` around `localStorage` | Toggle does nothing when storage is blocked | Guard every read and write |
| Label changes and `aria-pressed` changes together | Screen reader users cannot tell which theme is on | Keep a fixed label with `aria-pressed`, or drop `aria-pressed` |
| Toggle built from a `<div>` or `<span>` | Not reachable with Tab, does nothing with Enter or Space | Use `<button>` or radio inputs |
| Only the background and text colours change | Default blue links on dark backgrounds fail contrast | Define a dark link colour |

The first bug is the sneaky one. The original code called `applyTheme(getInitialTheme())` on load, and `applyTheme()` wrote to `localStorage` every time. From the first visit, the OS preference was stored as if the user had chosen it. The OS change listener checked for a saved value, always found one, and never ran. The controller above avoids this by keeping two separate functions: `apply()` changes the page, and only `choose()` saves.

![Two state dark mode button compared with a Light, Dark and System picker: markup, saved values, OS sync and reset](/images/infographics/ig-dark-mode-toggle-using-javascript-2.webp)

## Where to store the choice

`localStorage` suits most sites. It needs no backend and the head script can read it synchronously before first paint. It has limits, though, and two other options solve them.

| Storage method | Persists across | Server can read it | Best for |
|---|---|---|---|
| localStorage | Visits in the same browser | No | Most content sites, no backend needed |
| Cookie | Visits in the same browser | Yes, on every request | Server rendered sites that want to send the right theme in the HTML |
| User account setting on the server | Devices, when the user is logged in | Yes | Apps that want the theme to follow the user to a new device |
| Nothing stored, OS only | Follows the OS every time | Not needed | Simple sites with no manual override |

With a cookie, the server can write `data-theme` straight into the `<html>` tag, so the page is correct even before any script runs. You still want the head script as a backup for cached pages.

## Test both themes without changing your OS

You do not need to flip your system setting to test this. In Chrome DevTools, open the Rendering panel and use the option to emulate `prefers-color-scheme`. This lets you check both branches quickly.

Work through these cases with DevTools open:

1. Clear `localStorage`, emulate dark, reload. The page should load dark with no white flash, and `aria-pressed` should be `true`.
2. Switch the emulation to light without reloading. The page should follow, because nothing is saved yet.
3. Click the toggle, then switch the emulation again. The page should now stay on the theme you clicked.
4. Choose System in the radio group (if you have one) and switch the emulation once more. The page should follow the OS again.
5. Open a second tab, change the theme in the first, and check that the second tab switches too.
6. Tab to the toggle with the keyboard, press Enter and Space, and listen with a screen reader for "pressed" and "not pressed".

To spot a flash, throttle the network to a slow profile and reload. If you see even a brief light frame in dark mode, check that nothing sits above the inline script in the `<head>` that could delay it.

## The complete dark mode toggle in one file

Here is everything above in one HTML file you can save and open in a browser. It includes the head script, both toggle options and the controller. In production, move the CSS and the controller into your own files and keep only the head script inline.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <title>Dark mode toggle demo</title>
  <script>
    (function () {
      var pref = 'system';
      try { pref = localStorage.getItem('theme') || 'system'; } catch (e) {}
      if (pref !== 'light' && pref !== 'dark') pref = 'system';
      var dark = pref === 'dark' ||
        (pref === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches);
      var root = document.documentElement;
      root.dataset.theme = dark ? 'dark' : 'light';
      root.dataset.themePref = pref;
      root.style.colorScheme = dark ? 'dark' : 'light';
    })();
  </script>
  <style>
    :root { color-scheme: light; --bg: #fff; --text: #1a1a1a; --border: #e0e0e0; --link: #0b57d0; }
    :root[data-theme="dark"] { color-scheme: dark; --bg: #1a1a1a; --text: #f0f0f0; --border: #3a3a3a; --link: #8ab4f8; }
    body { background: var(--bg); color: var(--text); font: 18px/1.6 system-ui, sans-serif; max-width: 40rem; margin: 2rem auto; padding: 0 1rem; }
    a { color: var(--link); }
    button, fieldset { border: 1px solid var(--border); border-radius: 8px; padding: .5rem 1rem; }
    button { background: transparent; color: inherit; font: inherit; cursor: pointer; display: inline-flex; gap: .5rem; align-items: center; }
    button:focus-visible, input:focus-visible { outline: 3px solid var(--link); outline-offset: 2px; }
    @media (prefers-reduced-motion: no-preference) { body { transition: background-color .2s, color .2s; } }
  </style>
</head>
<body>
  <button type="button" id="theme-toggle" aria-pressed="false">
    <svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24">
      <path fill="currentColor" d="M12 3a9 9 0 1 0 9 9 7 7 0 0 1-9-9z"/>
    </svg>
    <span>Dark mode</span>
  </button>

  <fieldset>
    <legend>Theme</legend>
    <label><input type="radio" name="theme" value="light"> Light</label>
    <label><input type="radio" name="theme" value="dark"> Dark</label>
    <label><input type="radio" name="theme" value="system"> System</label>
  </fieldset>

  <p>Some text with <a href="#">a link</a> and a <input type="checkbox" aria-label="sample"> native checkbox.</p>

  <script>
    (function () {
      const KEY = 'theme';
      const media = window.matchMedia('(prefers-color-scheme: dark)');
      const root = document.documentElement;
      const button = document.getElementById('theme-toggle');
      const radios = document.querySelectorAll('input[name="theme"]');
      const readPref = () => {
        try { const v = localStorage.getItem(KEY); return v === 'light' || v === 'dark' ? v : 'system'; }
        catch (e) { return 'system'; }
      };
      const savePref = (p) => {
        try { p === 'system' ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, p); } catch (e) {}
      };
      const resolve = (p) => (p === 'system' ? (media.matches ? 'dark' : 'light') : p);
      function apply(pref) {
        const theme = resolve(pref);
        root.dataset.theme = theme;
        root.dataset.themePref = pref;
        root.style.colorScheme = theme;
        button.setAttribute('aria-pressed', String(theme === 'dark'));
        radios.forEach((r) => { r.checked = r.value === pref; });
      }
      const choose = (p) => { savePref(p); apply(p); };
      button.addEventListener('click', () => choose(root.dataset.theme === 'dark' ? 'light' : 'dark'));
      radios.forEach((r) => r.addEventListener('change', () => { if (r.checked) choose(r.value); }));
      media.addEventListener('change', () => { if (readPref() === 'system') apply('system'); });
      window.addEventListener('storage', (e) => { if (e.key === KEY || e.key === null) apply(readPref()); });
      apply(readPref());
    })();
  </script>
</body>
</html>
```

On pages with lots of code samples, pair the toggle with a [copy to clipboard button](/copy-to-clipboard-button-javascript/) so readers can grab snippets in one click. For long articles, a script that [highlights the current heading while scrolling](/auto-highlight-current-heading-scrolling/) works well with both themes, as long as its active colour comes from the same custom properties.
