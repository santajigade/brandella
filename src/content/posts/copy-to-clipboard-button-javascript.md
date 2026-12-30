---
title: "Copy to Clipboard Button in JavaScript: Full Working Code"
slug: "copy-to-clipboard-button-javascript"
date: "2026-08-24T05:55:33"
updated: "2026-12-30T12:53:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "javascript"
tags: ["Clipboard API", "JavaScript", "accessibility", "execCommand"]
description: "Build a copy to clipboard button in JavaScript: copy paste component, execCommand fallback table, aria-live feedback and fixes for silent failures."
focusKeyword: "Copy to Clipboard Button"
takeaways:
  - "navigator.clipboard.writeText() returns a Promise and only works in a secure context (HTTPS or localhost) from the window that has focus."
  - "Keep a hidden textarea plus document.execCommand('copy') fallback for plain HTTP pages, and a select the text fallback when both fail."
  - "Announce the result in an aria-live region. A copy button is an action, so it does not need aria-pressed."
  - "writeText() works in about 97% of browsers worldwide: Chrome 66, Edge 79, Firefox 63, Safari 13.1 and iOS Safari 13.4 onwards."
  - "Do not trust a timer to wipe copied passwords. A Clear clipboard button the user clicks works far more reliably."
image: "/wp-content/uploads/2026/08/Copy-to-Clipboard-Button.webp"
imageAlt: "Copy to Clipboard Button"
words: 2245
views: 66
kind: "guide"
format: "md"
---

A copy to clipboard button in JavaScript needs one line at its core: `await navigator.clipboard.writeText(text)`. That call returns a Promise, works only on HTTPS or localhost, and fails when the page does not have focus. A button you can ship also needs a fallback for plain HTTP pages, visible and spoken feedback, and a plan for the moment both methods fail.

The full component comes first, ready to paste. After it we go through what each part does, which copy method runs in which situation, why copy buttons fail without any error, and how to make the result clear to screen reader users. Every browser fact here comes from [web.dev's guide to copying text](https://web.dev/articles/clipboard/copy-text), the [MDN page for writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText) and [Can I use](https://caniuse.com/mdn-api_clipboard_writetext).

## The complete copy to clipboard button

The component has three parts: HTML for the button and a status region, a little CSS, and one script that handles every copy button on the page. Put a `data-copy-target` attribute on any button and point it at the element whose text it should copy.

### HTML

```html
<div class="copy-box">
  <pre><code id="snippet-install">npm install --save my-package</code></pre>
  <button type="button" class="copy-btn" data-copy-target="#snippet-install">
    <span class="copy-label">Copy</span>
  </button>
</div>

<!-- One status region for the whole page, read out by screen readers -->
<p id="copy-status" class="sr-only" role="status" aria-live="polite"></p>
```

To copy a fixed value instead of an element's text, use `data-copy-text="the value"` on the button.

### CSS

```css
.copy-box { position: relative; }
.copy-btn {
  position: absolute; top: .5rem; right: .5rem;
  font: inherit; padding: .35rem .75rem; cursor: pointer;
  border: 1px solid currentColor; border-radius: 6px;
  background: #fff; color: #1a1a1a;
}
.copy-btn:focus-visible { outline: 3px solid #0b57d0; outline-offset: 2px; }
.copy-btn[data-state="ok"]   { background: #e6f4ea; }
.copy-btn[data-state="fail"] { background: #fce8e6; }

/* Visually hidden but still read by screen readers */
.sr-only {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}
```

### JavaScript

```js
// Copy button component: async Clipboard API, execCommand fallback,
// manual fallback, and accessible feedback.
(function () {
  const status = document.getElementById('copy-status');
  const timers = new WeakMap();

  async function copyText(text) {
    // 1. Modern path: needs a secure context and a focused window
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return 'clipboard';
      } catch (err) {
        // NotAllowedError and friends: try the legacy path below
        console.warn('writeText failed, trying fallback:', err);
      }
    }
    // 2. Legacy path: works on plain HTTP, must still run from a click
    return legacyCopy(text) ? 'execCommand' : null;
  }

  function legacyCopy(text) {
    const active = document.activeElement;
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');          // no on screen keyboard on phones
    ta.style.position = 'fixed';              // no page jump
    ta.style.top = '0';
    ta.style.left = '0';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.focus({ preventScroll: true });
    ta.select();
    ta.setSelectionRange(0, text.length);     // iOS needs an explicit range
    let ok = false;
    try {
      ok = document.execCommand('copy');      // returns true or false
    } catch (err) {
      ok = false;
    }
    document.body.removeChild(ta);
    if (active && active.focus) active.focus({ preventScroll: true });
    return ok;
  }

  function selectForManualCopy(el) {
    if (!el) return;
    const range = document.createRange();
    range.selectNodeContents(el);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
  }

  function announce(message) {
    status.textContent = '';                  // clear first so a repeat is read again
    requestAnimationFrame(() => { status.textContent = message; });
  }

  function showResult(btn, state, message) {
    const label = btn.querySelector('.copy-label') || btn;
    if (!btn.dataset.label) btn.dataset.label = label.textContent;
    btn.dataset.state = state;
    label.textContent = state === 'ok' ? 'Copied' : 'Press Ctrl+C';
    announce(message);
    clearTimeout(timers.get(btn));
    timers.set(btn, setTimeout(() => {
      label.textContent = btn.dataset.label;
      delete btn.dataset.state;
    }, 2000));
  }

  document.addEventListener('click', async (event) => {
    const btn = event.target.closest('[data-copy-target], [data-copy-text]');
    if (!btn) return;
    const source = btn.dataset.copyTarget
      ? document.querySelector(btn.dataset.copyTarget)
      : null;
    const text = btn.dataset.copyText ?? (source ? source.textContent : '');
    if (!text) return;

    const method = await copyText(text);
    if (method) {
      showResult(btn, 'ok', 'Copied to clipboard');
    } else {
      selectForManualCopy(source);
      showResult(btn, 'fail', 'Copy failed. The text is selected, press Ctrl+C or Command+C.');
    }
  });
})();
```

Load the script at the end of `<body>` or with `defer`. It listens once on the document, so buttons added later (for example by a [sticky table of contents](/sticky-table-of-contents-css-javascript/) or a live search) work without extra code.

## How the copy button works, part by part

### The modern path: navigator.clipboard.writeText()

According to web.dev, `writeText()` "takes a string and returns a Promise that resolves when text is successfully written to the clipboard". MDN adds the two rules that cause most bugs: writing to the clipboard "can only be done in a secure context", and when writing is not allowed the Promise rejects with a `NotAllowedError` DOMException.

web.dev also notes that the call "can only be used from the window object that has focus". If someone clicks the button and quickly switches to another window, or DevTools has focus while you test, the write can fail. That is why the call sits inside `try` and `catch`. If you want to know how the `await` fits into the click handler's timing, our guide to the [JavaScript event loop](/javascript-event-loop/) covers promises and microtasks.

The check `navigator.clipboard && window.isSecureContext` is the feature test. On a plain HTTP address that is not localhost, `navigator.clipboard` is `undefined`, so calling `writeText()` without the check throws a TypeError before your `catch` around the Promise can help.

### The legacy path: a hidden textarea and execCommand

`document.execCommand('copy')` is the older way, and it is still the usual fallback. web.dev lists its limits. It returns a boolean, not a Promise. It must run inside a user gesture such as a click handler. It only copies what is selected in the DOM, which is why we create a temporary textarea. It is synchronous, so a very large copy can block the page.

The original version of this guide used `left: -9999px` to hide the textarea. Fixing it at `top: 0` with `opacity: 0` does the same job without risking a scroll jump in some layouts. `readonly` stops phones from opening the keyboard, and `setSelectionRange()` covers iOS, where `select()` alone may not select anything. After the copy, the code returns focus to the button, so keyboard users do not lose their place.

### The last resort: select the text and tell the user

If both methods fail, the code selects the snippet and the button says "Press Ctrl+C". The reader still gets the text out with one key press. Many copy buttons skip this step and do nothing at all when the copy fails, which is the worst outcome.

![How a copy to clipboard button picks a method: check secure context, try writeText, fall back to execCommand, then select text for manual copy](/images/infographics/ig-copy-to-clipboard-button-javascript-1.webp)

## Fallback decision table: which method runs when

| Situation | What happens | Method that copies | What you can do |
|---|---|---|---|
| HTTPS or localhost, modern browser, page focused | `writeText()` resolves | Async Clipboard API | Nothing, this is the normal case |
| Plain HTTP on a non localhost address | `navigator.clipboard` is undefined | execCommand fallback | Move the site to HTTPS |
| HTTPS, but the window lost focus during the click | `writeText()` rejects | execCommand fallback, if the browser still allows it | Nothing in code; the manual fallback covers the rest |
| Copy started by a timer or on page load | Both methods are blocked without a user gesture | None | Only copy inside a click or key handler |
| Very old browser with no Clipboard API | Feature test fails | execCommand fallback | Keep the fallback until your analytics show no such visitors |
| Both methods fail | `copyText()` returns null | Manual: text is selected | Keep the "Press Ctrl+C" message |
| You need formatted HTML, not plain text | `writeText()` only takes a string | `navigator.clipboard.write()` with `ClipboardItem` | Feature test, then fall back to plain text |

## Why a copy button fails without an error

Most copy failures are silent: no crash, nothing in the console, and the user sees nothing happen. The original version of this article described a real case: copy buttons that worked for most users but did nothing for people who self hosted the app over plain HTTP on a non localhost address. The Clipboard API does not exist on such pages, so there was nothing to call and nothing to log.

| What you see | Likely cause | Fix |
|---|---|---|
| Works on localhost, fails on a staging server | Staging uses plain HTTP, so there is no secure context | Use HTTPS on staging, keep the execCommand fallback |
| Works in the browser, fails while you test in DevTools | DevTools had focus, not the page | Click the page first, or test with the console closed |
| Fails when the copy runs after a fetch() | The user gesture ended before the copy | Fetch the text before the click, or copy only what is already on the page |
| Copies extra spaces or line numbers | `innerText` or hidden line number elements were copied | Copy `textContent` from the `<code>` element only |
| Nothing happens and no error is shown | No `try` and `catch`, no feedback | Always show "Copied" or a failure message |
| Works in a page, fails inside an embedded iframe | The iframe is not allowed to use the clipboard | Allow clipboard access on the iframe, or open the content in its own page |

The third row matters most in single page apps. Both methods depend on the click that started them. The old advice still holds: never call `writeText()` from a `setTimeout` callback or a promise chain that starts on page load. If the text to copy comes from a server, load it before the user clicks.

The iframe row is the one you can control with markup: on the `<iframe>` element, an `allow="clipboard-write"` attribute gives the embedded page permission to write in Chromium based browsers.

## Accessible feedback: aria-live, not aria-pressed

A small "Copied!" tooltip next to the button means nothing to someone using a screen reader. They pressed the button and heard nothing back. The component solves this with one status region:

```html
<p id="copy-status" class="sr-only" role="status" aria-live="polite"></p>
```

When the script puts text into this element, screen readers read it out without moving focus. Three details make it work reliably:

- The region exists before the first copy. Live regions added to the page at the same moment as their text are often not announced. Put the empty `<p>` in the HTML from the start.
- Polite, not assertive. `aria-live="assertive"` cuts into whatever the screen reader is saying. A copy confirmation is not urgent, so polite is right. `role="status"` already means polite; the explicit attribute helps older screen readers.
- Clear, then set. If someone copies twice, the text "Copied to clipboard" does not change, and some screen readers stay silent. Emptying the region and writing the message on the next frame makes each copy announce again.

What about `aria-pressed`? It marks a toggle button that stays on or off, like a mute button or a [dark mode toggle](/dark-mode-toggle-using-javascript/). A copy button does not stay on. It performs an action once, so `aria-pressed` would make a screen reader announce "Copy, toggle button, pressed", which is wrong. Keep it a plain `<button type="button">`.

The visible label does change to "Copied" for two seconds. That helps sighted users, but do not rely on it alone, because screen readers usually do not announce a change to the name of the focused button. Use a real `<button>` element, not a `<div>` with a click handler, so Enter and Space work and the button is in the tab order.

## Browser support in numbers

`writeText()` is no longer an edge case. MDN marks it Baseline widely available, working across browsers since March 2020. Can I use puts global support at about 97%.

![Clipboard writeText browser support: about 97% global support, Chrome 66, Firefox 63, Safari 13.1 and iOS Safari 13.4, Baseline since March 2020](/images/infographics/ig-copy-to-clipboard-button-javascript-2.webp)

| Browser | First version with writeText() |
|---|---|
| Chrome | 66 |
| Edge | 79 |
| Firefox | 63 |
| Safari (desktop) | 13.1 |
| Safari on iOS | 13.4 |

So why keep the fallback at all? Mostly because of secure context, not old browsers. Every intranet tool, local network device page and self hosted app served over plain HTTP has no `navigator.clipboard`, however new the browser is. A few lines of fallback code cover those cases.

## writeText() vs execCommand('copy')

| Factor | navigator.clipboard.writeText() | document.execCommand('copy') |
|---|---|---|
| Returns | A Promise | true or false |
| Runs | Asynchronously | Synchronously, can block on large copies |
| Secure context needed | Yes, HTTPS or localhost | No |
| Needs DOM selection | No | Yes, a selected element such as a textarea |
| User gesture | Needed in practice, and the window must have focus | Must run inside a user gesture |
| Rich content | Yes, through `navigator.clipboard.write()` and `ClipboardItem` | Mostly plain text |
| Status | Current standard, Baseline since March 2020 | Deprecated, kept only as a fallback |

## Copying formatted HTML with ClipboardItem

Sometimes plain text is not enough. When readers copy a formatted snippet into Google Docs or Notion, you may want the bold text and links to survive, while a plain text editor still gets clean text. `navigator.clipboard.write()` takes a `ClipboardItem` that holds several formats of the same content:

```js
async function copyRich(html, plain) {
  if (!navigator.clipboard || typeof ClipboardItem === 'undefined') {
    return copyPlainOnly(plain);   // e.g. the copyText() from the component
  }
  try {
    const item = new ClipboardItem({
      'text/html': new Blob([html], { type: 'text/html' }),
      'text/plain': new Blob([plain], { type: 'text/plain' })
    });
    await navigator.clipboard.write([item]);
    return true;
  } catch (err) {
    console.warn('Rich copy failed, copying plain text:', err);
    return copyPlainOnly(plain);
  }
}
```

Support for `ClipboardItem` and multiple formats varies more than plain `writeText()`, so feature test it and fall back to plain text, as the code does.

## Copying passwords, tokens and API keys

A copied password or API key stays on the clipboard until something else replaces it, and other apps on the device can read it. The first version of this guide suggested a timer that reads the clipboard after 30 seconds and clears it if it still holds the secret. In practice that is not reliable:

- `readText()` needs permission. Depending on the browser it may show a prompt or paste menu at a moment the user did not expect.
- The timer fires without a user gesture, and often after the user has moved to another window. web.dev notes that the API only works from the window that has focus, so the clear call fails exactly when the user has left to paste the secret elsewhere.

A button the user clicks works reliably, because the click is a fresh user gesture:

```html
<button type="button" id="clear-clipboard">Clear clipboard</button>
```

```js
document.getElementById('clear-clipboard').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText('');
    announce('Clipboard cleared');   // reuse the status region from the component
  } catch (err) {
    announce('Could not clear the clipboard');
  }
});
```

You can still add the timer as a best effort extra. Wrap it in `try` and `catch`, run it only when `document.hasFocus()` is true, and never make it the only protection.

## Checking clipboard permissions

Writing from a click usually needs no permission check. Reading does. If you build a paste feature, the Permissions API lets you ask first:

```js
async function clipboardPermission(name) {   // 'clipboard-read' or 'clipboard-write'
  if (!navigator.permissions) return 'unknown';
  try {
    const result = await navigator.permissions.query({ name });
    return result.state;                     // 'granted', 'denied' or 'prompt'
  } catch (err) {
    return 'unknown';                        // some browsers reject these names
  }
}
```

The `catch` is not optional. Browsers that do not know the permission name reject the query, so treat "unknown" as "try it and handle the error".

## Testing the button before you ship

Test the failure paths, not only the happy path. Load the page over HTTPS and check that "Copied" appears and the status region updates. Then load it over plain HTTP on a local network address, where `navigator.clipboard` is undefined, and confirm the execCommand fallback copies. Remove the fallback temporarily to see the manual path select the text and show "Press Ctrl+C".

Then test with a keyboard only: Tab to the button, press Enter and Space, and check that focus stays on the button after the copy. Finally, turn on a screen reader (VoiceOver, NVDA or TalkBack) and copy the same snippet twice. You should hear "Copied to clipboard" both times.

If the page has many code samples, a copy button pairs well with a script that checks the page's links still work; our guide to [detecting broken links with JavaScript](/how-to-detect-broken-links-javascript/) shows one.

## FAQ about the copy to clipboard button

### Why does navigator.clipboard.writeText() fail on my test site?

It needs a secure context. Over plain HTTP on any address other than localhost, `navigator.clipboard` is undefined, so there is nothing to call. It also fails when the window does not have focus, for example while DevTools is focused.

### Can I copy text to the clipboard automatically on page load?

No. Both `writeText()` and `execCommand('copy')` need a real user action such as a click or key press. Browsers block silent clipboard writes on purpose.

### Is document.execCommand('copy') still safe to use?

It is deprecated and not guaranteed to keep working, but it is still the standard fallback for pages without a secure context. Use it only after the modern API is missing or has failed, as the component above does.

### How do I copy the text of a code block without line numbers?

Point the button at the `<code>` element itself and copy its `textContent`. If your syntax highlighter puts line numbers inside that element, render them with CSS counters or in a separate element instead.

### Does a copy button need aria-pressed?

No. `aria-pressed` is for toggle buttons that stay on or off. A copy button performs a one time action, so use a plain button and announce the result in an `aria-live` status region.
