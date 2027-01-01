---
title: "JavaScript Lightbox Gallery With the Native Dialog Element"
slug: "javascript-lightbox-gallery-7-steps-to-build-one-without-libraries"
date: "2026-08-30T01:24:48"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Build a javascript lightbox gallery on the native dialog element: showModal, Esc, focus, backdrop clicks, preloading and an accessibility test checklist."
focusKeyword: "javascript lightbox gallery"
takeaways:
  - "The native dialog element opened with showModal() closes on Esc, moves focus inside and makes the rest of the page inert, with no library."
  - "closedby=\"any\" lets a click outside close the dialog. The default for showModal() is closerequest, which does not close on outside clicks."
  - "Navigation wraps with modulo math, and adding the total inside prevIndex stops negative indexes when going back from the first image."
  - "Preloading the next and previous images with new Image() makes navigation feel instant, because the neighbour is already in the browser cache."
  - "You still lock page scroll and send focus back to the thumbnail that opened the lightbox, following the WAI-ARIA dialog pattern."
image: "/wp-content/uploads/2026/08/javascript-lightbox-gallery.webp"
imageAlt: "javascript lightbox gallery"
words: 2106
views: 36
kind: "guide"
format: "md"
---

A JavaScript lightbox gallery shows one image at a time in a full screen overlay, over a dimmed page, with a way to move to the next or previous image and a way to close it. You can build one without any library, and today the best base for it is the native `<dialog>` element opened with `showModal()`. The browser then handles Esc, initial focus, the backdrop and locking out the page behind it, and you write the gallery logic.

The first version of this guide built the overlay from a styled div and handled all of that by hand. This rebuild keeps everything from it that still holds (the wraparound math, the preloading, focus return, the tests) and moves the overlay onto `<dialog>`.

## What a lightbox has to do, and who does it now

A lightbox has four real jobs: show the right image, respond to the keyboard, keep the page underneath from scrolling while it is open, and return focus to where the visitor started when it closes. With a div overlay, every one of those is your code. With a modal dialog, the platform takes a large share.

MDN's [dialog element reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) and its [showModal() page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal) list what a modal dialog does on its own:

| Job | Div overlay | `<dialog>` with `showModal()` |
|---|---|---|
| Close on Esc | Your `keydown` handler | Built in. Esc fires a `cancel` event, then closes |
| Move focus into the overlay | Your code calls `focus()` | Focus goes to the first focusable element, or the one with `autofocus` |
| Keep Tab and clicks off the page behind | A focus trap you write | Everything outside the dialog becomes inert |
| Dim the page | A full screen div you position and stack | The `::backdrop` pseudo element, in the top layer |
| Tell screen readers it is modal | You add `role` and `aria-modal` | A modal dialog already has `aria-modal="true"` |
| Close on a click outside | Your click handler | `closedby="any"` |
| Lock page scroll | Your code | Still your code |
| Return focus to the thumbnail | Your code | Still your code, one line |

![Infographic comparing a hand built div overlay with the native dialog element: Esc, focus, inert background, backdrop and aria-modal come built in with showModal](/images/infographics/ig-javascript-lightbox-gallery-7-steps-to-build-one-without-libraries-1.webp)

The same mechanics serve a photography portfolio, a product page with several angles of one item and a blog post with an image grid. Only the page design around them changes. None of it needs a framework: the code below runs against plain DOM elements, so it works in a static HTML page, a WordPress theme, or a React or Vue component with small changes.

## Step 1: thumbnails that work without JavaScript

Start with a list of links. Each link points at the full size image and wraps a small thumbnail. If the script fails to load, a click still opens the large image, so nothing is lost.

```html
<ul class="gallery">
  <li>
    <a href="/img/harbour-large.jpg">
      <img src="/img/harbour-thumb.jpg" alt="Fishing boats moored in a harbour at sunrise"
           width="300" height="200" loading="lazy">
    </a>
  </li>
  <li>
    <a href="/img/market-large.jpg">
      <img src="/img/market-thumb.jpg" alt="A fruit stall at a covered market"
           width="300" height="200" loading="lazy">
    </a>
  </li>
  <!-- more thumbnails -->
</ul>
```

Links are focusable and open with Enter, so keyboard users can reach every thumbnail from the start. The thumbnails can use native lazy loading; our guide to [lazy loading images with native JavaScript](/lazy-load-images-native-javascript/) covers the options. The alt text on each thumbnail also becomes the caption and alt text inside the lightbox, so write it once and write it well.

## Step 2: one dialog for the whole gallery

You need a single `<dialog>`, reused for every image:

```html
<dialog id="lightbox" class="lightbox" aria-label="Image viewer" closedby="any">
  <button type="button" class="lb-close" autofocus>Close</button>
  <figure>
    <img id="lb-img" alt="">
    <figcaption id="lb-caption"></figcaption>
  </figure>
  <button type="button" class="lb-prev" aria-label="Previous image">Previous</button>
  <button type="button" class="lb-next" aria-label="Next image">Next</button>
</dialog>
```

A few details here come straight from MDN's dialog reference. `autofocus` on the close button decides where focus lands when the dialog opens; without it, focus goes to the first focusable element. Don't add `tabindex` to the `<dialog>` itself. And `closedby="any"` allows the dialog to close from a close request such as Esc or from a click outside it.

The `<figure>` and `<figcaption>` pair keeps the image and its caption together as one unit. Our guide to [HTML semantic elements](/html-semantic-elements-explained/) explains why that pairing, and real `<button>` elements for actions, matter.

## Step 3: open with showModal() and remember the trigger

```js
const links = [...document.querySelectorAll('.gallery a')];
const images = links.map((a) => a.href);
const captions = links.map((a) => a.querySelector('img').alt);

const lightbox = document.getElementById('lightbox');
const lightboxImg = document.getElementById('lb-img');
const caption = document.getElementById('lb-caption');

let currentIndex = 0;
let lastFocusedThumb = null;

links.forEach((link, index) => {
  link.addEventListener('click', (e) => {
    e.preventDefault(); // stay on the page and open the lightbox instead
    openLightbox(index, link);
  });
});

function openLightbox(index, triggerEl) {
  lastFocusedThumb = triggerEl;
  showImage(index);
  document.body.style.overflow = 'hidden'; // stop the page scrolling underneath
  lightbox.showModal();
}
```

`showModal()` puts the dialog in the top layer with a `::backdrop` behind it and makes the rest of the document inert. That last part replaces the focus trap the div version needed: Tab can't wander onto the thumbnails hidden behind the overlay, because they are inert.

Use `showModal()`, not `show()`. `show()` opens a non modal dialog, which does not close on Esc and does not make the page inert. MDN also notes that calling `showModal()` on a dialog that is already open as non modal through `show()` throws an `InvalidStateError`.

The scroll lock stays. Without it, a visitor can scroll the page underneath a full screen overlay without realising it, which feels broken the moment you notice it.

## Step 4: navigation that wraps around

Pressing next on the last image should loop back to the first, not stop or throw an error. Two small functions handle both directions:

```js
function nextIndex(current, total) {
  return (current + 1) % total;
}

function prevIndex(current, total) {
  return (current - 1 + total) % total;
}
```

The `+ total` inside `prevIndex` is the detail worth pausing on. Without it, going back from index 0 gives `-1 % 4`, which is `-1` in JavaScript. The `%` operator does not wrap a negative result back into range the way some other languages do.

![Terminal output from the navigation demo: pressing next from index 0 on a 4 image gallery gives 0, 1, 2, 3, 0, 1 and pressing previous gives 0, 3, 2, 1, 0, 3](/images/infographics/ig-javascript-lightbox-gallery-7-steps-to-build-one-without-libraries-output-1.webp)

*Real output from the navigation functions on a 4 image gallery, in both directions.*

Test that edge case on purpose. A gallery of two or three images shows a wraparound bug at once, but a gallery of dozens can hide one for a long time, because most visitors browse a few images near where they started and never reach either end.

## Step 5: preload the neighbours

When the lightbox opens on an image, it already knows which two images the visitor is most likely to ask for next: the ones on either side.

```js
const preloadedCache = {};

function preload(index) {
  if (preloadedCache[index]) return;
  const img = new Image();
  img.src = images[index];
  preloadedCache[index] = img;
}

function showImage(index) {
  currentIndex = index;
  lightboxImg.src = images[index];
  lightboxImg.alt = captions[index];
  caption.textContent = captions[index];
  preload(nextIndex(index, images.length));
  preload(prevIndex(index, images.length));
}
```

Creating an [`Image()` object](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image) and setting its `src` is enough to make the browser fetch and cache the file, even though the object is never added to the page. When the visitor then moves to that image, it comes from the browser's HTTP cache instead of a new network request. You can watch these preload requests happen in the Network panel of Chrome DevTools.

When we first published this guide, we drove a real Chromium browser through the div based version with Playwright, with real clicks and key presses, and tracked every network request:

![Chromium test output: opening on thumbnail 1 loaded img1 and preloaded img2 and img4, pressing ArrowRight onto img2 did not request it again, img3 was fetched as the new neighbour, and Escape closed the lightbox with focus back on the original thumbnail](/images/infographics/ig-javascript-lightbox-gallery-7-steps-to-build-one-without-libraries-output-2.webp)

*Our original Chromium test of the preloading and focus return logic, which this dialog version keeps unchanged.*

The preloaded neighbour was not requested a second time when shown. This also means gallery size doesn't change how much loads at once: only the current image and its two neighbours are fetched, whether the gallery has 4 images or 400.

## Step 6: arrow keys, Esc and backdrop clicks

Arrow keys are the one piece of keyboard support you still write:

```js
lightbox.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowRight') showImage(nextIndex(currentIndex, images.length));
  if (e.key === 'ArrowLeft') showImage(prevIndex(currentIndex, images.length));
});

lightbox.querySelector('.lb-next').addEventListener('click', () => {
  showImage(nextIndex(currentIndex, images.length));
});
lightbox.querySelector('.lb-prev').addEventListener('click', () => {
  showImage(prevIndex(currentIndex, images.length));
});
lightbox.querySelector('.lb-close').addEventListener('click', () => lightbox.close());
```

The listener sits on the dialog rather than the document, so the old "is the lightbox open?" check is gone. Keep these handlers light: INP counts keyboard interactions as well as clicks, so a slow handler shows up in your [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/) score. Our guide to the [JavaScript event loop](/javascript-event-loop/) explains why.

Esc needs no code. A modal dialog closes on Esc by default, and MDN notes that Esc, like `requestClose()`, fires a `cancel` event first. Listen for `cancel` only if you need to react before the dialog closes.

For backdrop clicks, `closedby` decides the behaviour. Its values are `any` (close button, Esc or a click outside), `closerequest` and `none`, and the default for a dialog opened with `showModal()` is `closerequest`, which does not close on an outside click. That is why the markup in Step 2 sets `closedby="any"`. Check current browser support for `closedby` before relying on it alone. A common fallback listens for clicks on the dialog and closes when the click target is the dialog element itself rather than its content.

## Step 7: close, unlock and return focus

Every way of closing (the Close button, Esc, a backdrop click) ends in the dialog's `close` event, so the clean up goes in one place:

```js
lightbox.addEventListener('close', () => {
  document.body.style.overflow = '';
  if (lastFocusedThumb) lastFocusedThumb.focus();
});
```

Returning focus to the trigger is what the [WAI-ARIA Authoring Practices dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) describes, and component libraries build their modals against the same reference. In the Chromium test above, focus landed back on the thumbnail that opened the lightbox after Escape. Without this, a keyboard user who closes the lightbox loses their place and has to tab through the page again.

![Infographic listing the 6 build steps for a dialog based lightbox: thumbnail links, one dialog, showModal with the trigger saved, wraparound and preloading, arrow keys with closedby, and focus return on close](/images/infographics/ig-javascript-lightbox-gallery-7-steps-to-build-one-without-libraries-2.webp)

## Styling the backdrop and the fade

```css
.lightbox {
  border: 0;
  padding: 0;
  background: transparent;
  max-width: 90vw;
  max-height: 90vh;
}

.lightbox::backdrop {
  background: rgb(0 0 0 / 0.85);
}

.lightbox[open] {
  animation: lb-fade 200ms ease-out;
}

@keyframes lb-fade {
  from { opacity: 0; }
  to { opacity: 1; }
}

@media (prefers-reduced-motion: reduce) {
  .lightbox[open] { animation: none; }
}

.gallery a:focus-visible {
  outline: 3px solid #5DB92E;
  outline-offset: 3px;
}
```

The fade needs one more thought. A visitor with `prefers-reduced-motion` turned on, a setting [caniuse.com](https://caniuse.com/prefers-reduced-motion) shows is supported everywhere, should see the lightbox appear at once rather than animate. Motion sensitivity is an accessibility need, not a style preference to override.

The visible focus outline on the thumbnails matters just as much. Without one, a keyboard user tabbing through the gallery can't see which thumbnail is selected before pressing Enter.

## JavaScript lightbox gallery options: native dialog, div overlay or library

| Feature | Native `<dialog>` build | Div overlay build | A dedicated library |
|---|---|---|---|
| Esc to close | Built in | You write it | Yes |
| Focus moves in, Tab stays inside | Built in (`autofocus`, inert page) | You write a focus trap | Usually |
| Keyboard navigation and focus return | A few lines | A few lines | Yes |
| Backdrop | `::backdrop` | A positioned div | Yes |
| Neighbour preloading | Yes | Yes | Usually |
| Video and zoomable images | No, images only | No, images only | Often built in |
| Touch swipe gestures on mobile | Needs extra code | Needs extra code | Usually included |
| Bundle size added | Zero | Zero | A real dependency |

The dialog build covers a straightforward gallery well. A photo heavy site with many galleries across many pages can outgrow any hand rolled version. An open source library such as lightGallery covers swipe gestures, video embeds and zoom out of the box, and it is worth adding once a project really needs those.

Bundle size is what usually tips the decision. The build above adds zero extra kilobytes, while even a lean library adds weight to every page that loads it, and that weight costs the most on a slow mobile connection. Loading every full size image up front has the same problem in a different form: it throws away the point of preloading only the neighbours and slows the first load, which can hurt [Largest Contentful Paint](/what-is-largest-contentful-paint-lcp/).

## Mistakes that still happen with a dialog

- No focus return on close. In this build the `close` listener handles it with one stored reference.
- No scroll lock. The page underneath keeps scrolling while the visitor thinks they are scrolling the lightbox.
- Mouse only navigation. According to [WebAIM's keyboard accessibility guidance](https://webaim.org/techniques/keyboard/), missing keyboard support alone can make a whole gallery unusable for a meaningful share of visitors. Arrow keys plus the dialog's Esc cover it.
- Opening with `show()` instead of `showModal()`. You lose Esc, the inert page and the backdrop.
- `tabindex` on the `<dialog>`. MDN says not to add it; use `autofocus` on the element that should get focus.
- Loading every full size image when the page loads instead of the current image and its neighbours.
- No visible focus outline on the thumbnails.
- A `closedby` value that doesn't match the design: the `showModal()` default, `closerequest`, ignores backdrop clicks.

## Accessibility test checklist for your lightbox

Visual checks won't catch most of these problems, because a broken lightbox can look perfect. Run this pass before you ship. It takes a few minutes, and most gaps show up in the first one.

1. Open the gallery with a mouse, then close it with Esc. The page should be exactly where you left it.
2. Repeat using only Tab and Enter. Every thumbnail should show a visible focus outline as you reach it.
3. Press Enter on a thumbnail. Focus should land on the Close button (or whichever element has `autofocus`).
4. Press Tab repeatedly while the lightbox is open. Focus should stay on the Close, Previous and Next buttons and never reach the page behind.
5. Press the right arrow on the last image and the left arrow on the first. Both should wrap around.
6. Try to scroll with the wheel or trackpad while it is open. The page behind should not move.
7. Click the dimmed backdrop. With `closedby="any"` it should close; with the default it should stay open.
8. Close it each way (button, Esc, backdrop). Each time, focus should return to the thumbnail that opened it.
9. Turn on reduced motion in your operating system settings and open the lightbox. It should appear without the fade.
10. Open the Network panel, open an image and press next. The neighbour should not be requested a second time.
11. Use a screen reader to open the lightbox. It should announce a dialog named "Image viewer", and the image should be announced with its alt text.

The same keyboard and focus checks apply to forms; our practical guide to [accessible HTML forms](/accessible-html-forms-practical-guide/) covers those.
