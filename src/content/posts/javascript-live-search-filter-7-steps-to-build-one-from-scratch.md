---
title: "JavaScript Live Search Filter: Build It in 3 Versions"
slug: "javascript-live-search-filter-7-steps-to-build-one-from-scratch"
date: "2026-08-30T01:16:17"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Build a JavaScript live search filter in 3 versions: a plain filter, a debounced one with highlighting, and an accessible one with a live result count."
focusKeyword: "javascript live search filter"
takeaways:
  - "Trim and lowercase both the query and each item, then use Array.prototype.filter for a case insensitive substring match."
  - "A 200 ms debounce turned 10 real keystrokes into 1 filter run in our Chromium test."
  - "Highlight matches with the mark element, and escape the query and items before using innerHTML."
  - "Put a role=\"status\" live region in the initial HTML and update only its text so screen readers hear the result count."
  - "A plain filter suits a few hundred items; fuzzy libraries add typo tolerance and server search handles data too big for the browser."
image: "/wp-content/uploads/2026/08/JavaScript-Live-Search-Filter.webp"
imageAlt: "JavaScript Live Search Filter"
words: 2086
views: 46
kind: "guide"
format: "md"
---

A JavaScript live search filter listens to a text field, compares what the visitor typed with every item in a list, and shows only the items that match, with no page reload and no framework. This guide builds one three times. Version 1 is a plain filter, version 2 adds a debounce and highlighted matches, and version 3 makes the results accessible with a live result count that screen readers announce.

Each version fixes a real problem the one before it has, so you can stop at whichever fits your page. The code is plain JavaScript with no dependencies, and the same pattern works inside a framework component if your page already uses one.

You'll see the pattern everywhere once you look for it: a product catalog narrowing as a shopper types a model number, a documentation site jumping to the matching page title, a settings screen with dozens of options shrinking to the two that matter. The mechanics are the same in all three.

## Version 1: a plain JavaScript live search filter

Start with the markup: a search field and an empty list for the results.

```html
<input id="search" type="search" autocomplete="off">
<ul id="results"></ul>
```

The matching logic is a case insensitive substring check, run once per item with the built in `Array.prototype.filter`.

```js
function normalize(str) {
  return str.trim().toLowerCase();
}

function filterItems(items, query) {
  const q = normalize(query);
  if (!q) return items;
  return items.filter((item) => normalize(item).includes(q));
}
```

Trimming and lowercasing both sides matters more than it looks. Without it, a visitor typing "bluetooth" misses "Bluetooth Speaker" just because of the capital letter, and a stray space pasted in with the query hides every result. The empty string check also means that clearing the field brings back the full list straight away, with no extra code.

Rendering comes next. Version 1 builds each list item with `textContent`, which treats the product name as text and never as HTML:

```js
const products = [
  'Wireless Mechanical Keyboard', 'Mechanical Mouse Pad',
  'Bluetooth Mechanical Keyboard', 'Portable Bluetooth Speaker',
  '27 inch 4K Monitor', 'Curved Ultrawide Monitor'
  // ...the rest of your list
];

const searchInput = document.getElementById('search');
const resultsEl = document.getElementById('results');

function renderResults(matches) {
  const frag = document.createDocumentFragment();
  for (const name of matches) {
    const li = document.createElement('li');
    li.textContent = name;
    frag.appendChild(li);
  }
  resultsEl.replaceChildren(frag);
}

searchInput.addEventListener('input', (e) => {
  renderResults(filterItems(products, e.target.value));
});

renderResults(products);
```

Only the results container gets replaced. Rebuilding more of the page than that causes extra layout work and can even reset focus on the input, which is one of the most common bugs in a homemade filter. The `input` event fires for typing, pasting and clearing alike, and it has had support in every mainstream browser for well over a decade, so you need no fallback or polyfill.

When we first published this guide we ran the function against 15 real product names and 5 queries: mixed case, extra whitespace, a query with no matches and an empty query. It behaved as expected every time.

![Real Node.js output showing the filter function matching against 15 products across 5 queries, including case insensitive and whitespace trimmed matches](/images/infographics/ig-javascript-live-search-filter-7-steps-to-build-one-from-scratch-filter-output.webp)

Version 1 has two weaknesses. It filters and renders the whole list again on every character typed, and it gives the visitor no hint of why an item matched. Version 2 fixes both.

## Version 2: debounced input and highlighted matches

Wiring the filter straight to every keystroke works, but on a long list or a slow phone it wastes work. A debounce waits until the visitor pauses, then runs the filter once. It is the same pattern covered in our guide to [debounce vs throttle in JavaScript](/javascript-debounce-vs-throttle/).

```js
function debounce(fn, delay) {
  let timer = null;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

function runFilter(query) {
  renderResults(filterItems(products, query), query);
}

const debouncedFilter = debounce(runFilter, 200);
searchInput.addEventListener('input', (e) => debouncedFilter(e.target.value));
```

We tested this in real Chromium through Playwright, not a simulated timeline. Ten keystrokes, 60 milliseconds apart, all landed inside the 200 millisecond window. The filter ran once and rendered 2 results.

![Real Playwright output showing 10 keystrokes fired but the debounced filter function running only once](/images/infographics/ig-javascript-live-search-filter-7-steps-to-build-one-from-scratch-debounce-output.webp)

### Highlighting the matched text

Showing which part of each result matched makes the filter feel finished. The right tag for it is `<mark>`, which the [HTML Living Standard defines](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-mark-element) for a run of text marked as relevant in the current context. A search match is exactly that, and browsers give `<mark>` a highlight by default, so you don't need any CSS.

Highlighting means inserting HTML, and that brings back a risk version 1 avoided. If you drop the visitor's query or an item name into `innerHTML` unescaped, a query such as `<img src=x onerror=alert(1)>` runs as code. Escape every piece of text first:

```js
function escapeHtml(str) {
  return str.replace(/[&<>"']/g, (ch) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  })[ch]);
}

function highlightMatch(item, query) {
  const q = normalize(query);
  const idx = q ? item.toLowerCase().indexOf(q) : -1;
  if (idx === -1) return escapeHtml(item);
  return escapeHtml(item.slice(0, idx))
    + '<mark>' + escapeHtml(item.slice(idx, idx + q.length)) + '</mark>'
    + escapeHtml(item.slice(idx + q.length));
}
```

Two details differ from many tutorials, including the first version of this one. The index is looked up in `item.toLowerCase()`, not in a trimmed copy of the item, so the position still lines up if an item starts with a space. And the slice uses the length of the normalized query, so a query typed with trailing spaces doesn't stretch the highlight past the match.

`highlightMatch` only wraps the first occurrence. That is fine for product names and titles. For longer text, such as a paragraph of description, loop over every match:

```js
function highlightAll(item, query) {
  const q = normalize(query);
  if (!q) return escapeHtml(item);
  const lower = item.toLowerCase();
  let out = '';
  let from = 0;
  let idx;
  while ((idx = lower.indexOf(q, from)) !== -1) {
    out += escapeHtml(item.slice(from, idx))
      + '<mark>' + escapeHtml(item.slice(idx, idx + q.length)) + '</mark>';
    from = idx + q.length;
  }
  return out + escapeHtml(item.slice(from));
}
```

The same index can also feed a simple relevance sort. Results where the match starts earlier in the string are usually more relevant to the visitor than results where it turns up near the end:

```js
function sortByMatchPosition(matches, query) {
  const q = normalize(query);
  return [...matches].sort(
    (a, b) => a.toLowerCase().indexOf(q) - b.toLowerCase().indexOf(q)
  );
}
```

The render function now takes the query and uses the escaped, highlighted string:

```js
function renderResults(matches, query = '') {
  resultsEl.innerHTML = matches
    .map((m) => `<li>${highlightMatch(m, query)}</li>`)
    .join('');
}
```

### Debouncing and INP

Each keypress counts as an interaction for [Interaction to Next Paint](https://web.dev/articles/inp), the Core Web Vital that replaced First Input Delay. INP observes clicks, taps and keyboard input and splits each interaction into input delay, processing duration and presentation delay. A score of 200 ms or less is good, above 500 ms is poor, and it's measured at the 75th percentile of page loads, with mobile and desktop counted separately.

A debounced handler keeps each keypress cheap, because the handler only resets a timer. The filter itself still runs later as its own task, and a long task on the main thread delays whatever the visitor does next. web.dev's guide to [optimizing INP](https://web.dev/articles/optimize-inp) suggests updating the UI first and pushing the rest of the work into a new task with `requestAnimationFrame` followed by `setTimeout`. That lets the browser paint the typed character before the filter starts:

```js
searchInput.addEventListener('input', (e) => {
  const value = e.target.value;
  requestAnimationFrame(() => {
    setTimeout(() => runFilter(value), 0);
  });
});
```

You can combine the two: keep the debounce so the filter doesn't run on every key, and schedule the debounced call this way. Our [INP explainer](/interaction-to-next-paint-inp-explained/) covers how to measure the metric, and the guide to the [JavaScript event loop](/javascript-event-loop/) explains why a long task blocks typing in the first place.

## Version 3: accessible results with a live count

A sighted visitor sees the list shrink. A screen reader user hears nothing unless the page tells them. Versions 1 and 2 are silent, so version 3 adds a label and a status line that announces the number of results.

```html
<label for="search">Search products</label>
<input id="search" type="search" autocomplete="off">
<p id="result-count" role="status" aria-live="polite" aria-atomic="true"></p>
<ul id="results"></ul>
```

MDN's guide to [ARIA live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions) explains each attribute in that status line:

| Attribute | Value used here | Why |
|---|---|---|
| `role` | `status` | Marks an advisory status area. MDN suggests adding `aria-live="polite"` as well for compatibility |
| `aria-live` | `polite` | Announces the change when the screen reader is free. `assertive` is meant only for time critical notifications, and a result count isn't one |
| `aria-atomic` | `true` | Reads the whole region, so the visitor hears "3 results for mechanical" and not just the number that changed |
| `aria-relevant` | left out | The default, "additions text", already covers a count whose text changes |

One rule from MDN is easy to miss: establish the live region before you update its content. The most reliable way is to put it in the initial HTML, as above, and only ever change its text.

Announce the count, not the list. Reading every result aloud after each pause would bury the visitor in noise, and they can move into the list when they are ready.

### Empty and loading states

A query that matches nothing is not an error, but a blank area looks like a broken filter. Show a clear message in the list and in the count. Also separate "nothing matched" from "nothing loaded yet". A search box rendered before its data has arrived should say it is loading, because the two situations mean different things to the visitor.

### The complete version 3

```js
const searchInput = document.getElementById('search');
const resultsEl = document.getElementById('results');
const countEl = document.getElementById('result-count');
let products = null; // null until the data has loaded

function normalize(str) {
  return str.trim().toLowerCase();
}

function escapeHtml(str) {
  return str.replace(/[&<>"']/g, (ch) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  })[ch]);
}

function filterItems(items, query) {
  const q = normalize(query);
  if (!q) return items;
  return items.filter((item) => normalize(item).includes(q));
}

function highlightMatch(item, query) {
  const q = normalize(query);
  const idx = q ? item.toLowerCase().indexOf(q) : -1;
  if (idx === -1) return escapeHtml(item);
  return escapeHtml(item.slice(0, idx))
    + '<mark>' + escapeHtml(item.slice(idx, idx + q.length)) + '</mark>'
    + escapeHtml(item.slice(idx + q.length));
}

function updateCount(n, query) {
  const q = query.trim();
  if (!q) countEl.textContent = `${n} products`;
  else if (n === 0) countEl.textContent = `No results for ${q}`;
  else countEl.textContent = `${n} result${n === 1 ? '' : 's'} for ${q}`;
}

function runFilter(query) {
  if (products === null) {
    resultsEl.innerHTML = '<li class="loading">Loading products</li>';
    return;
  }
  const matches = filterItems(products, query);
  if (matches.length === 0) {
    resultsEl.innerHTML = `<li class="empty">No results for "${escapeHtml(query.trim())}"</li>`;
  } else {
    resultsEl.innerHTML = matches
      .map((m) => `<li>${highlightMatch(m, query)}</li>`)
      .join('');
  }
  updateCount(matches.length, query);
}

function debounce(fn, delay) {
  let timer = null;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

const debouncedFilter = debounce(runFilter, 200);
searchInput.addEventListener('input', (e) => debouncedFilter(e.target.value));

runFilter(''); // shows the loading state
fetch('/products.json')
  .then((res) => res.json())
  .then((data) => {
    products = data;
    runFilter(searchInput.value);
  });
```

You can check the result in Chrome DevTools: the Accessibility panel shows the status element and its live region properties. The same principles apply to every other form control on the page, which our guide to [accessible HTML forms](/accessible-html-forms-practical-guide/) covers.

![Comparison of the three versions of a JavaScript live search filter, what each one adds and the problem it fixes](/images/infographics/ig-javascript-live-search-filter-7-steps-to-build-one-from-scratch-1.webp)

## Client filter, fuzzy library or server search?

A plain `filter` scan of the whole list on every run is fine for hundreds of items. Past that, the size of the list, the cost of each match and the need to forgive typos start to decide the approach.

| | Plain client filter (this guide) | Prebuilt index, such as a Map by first letter | Fuzzy search library, such as Fuse.js | Server search |
|---|---|---|---|---|
| List size it suits | Up to a few hundred items | A few thousand items | Lists that already live in the browser and need typo tolerance | More data than you want to send to the browser |
| Typo tolerance | No | No | Yes, with fuzzy scoring | Depends on the backend |
| Network request per query | None | None | None | One per query, so debounce it |
| Main cost | Scans the whole list every run | More setup code | One more dependency to load and maintain | A round trip and a backend query for every search |

For typo tolerant matching, a small dedicated library like [Fuse.js](https://github.com/krisk/Fuse) does fuzzy scoring that a hand rolled substring check was never designed for. The price is one extra dependency.

A client filter also has a cost advantage over server search. Every keystroke handled inside the browser is one less request to a backend, one less database query and one less round trip for a slow connection to wait through. That matters most when the list is already on the page as plain data. Memory is rarely the bottleneck: even several thousand short strings are a trivial amount for a browser to hold.

When you do need server search, the same rules apply, only with higher stakes. web.dev's [redBus case study](https://web.dev/case-studies/redbus-inp?hl=en) is a good example. The team debounced a scroll handler, used `requestAnimationFrame`, and fetched 10 results instead of 30. INP on the search page dropped from 870 to 900 ms to 350 to 370 ms. Syncing Redux state only on blur, not during input, improved INP by 72%, and redBus reported a 7% increase in sales overall.

![Live search responsiveness figures: 10 keystrokes to 1 filter run, INP thresholds of 200 ms and 500 ms, and the redBus INP drop](/images/infographics/ig-javascript-live-search-filter-7-steps-to-build-one-from-scratch-2.webp)

### Measure before you switch

Measure the filter before assuming you need a library. The Chrome DevTools Performance panel times each filter and render cycle on your actual list. On most product catalogs and documentation sites the plain substring approach finishes in well under a millisecond, far below anything a visitor could notice.

If the render is the slow part, look at the DOM, not the matching. web.dev notes that a large DOM raises rendering cost, that `content-visibility` lets the browser skip rendering off screen elements, and that reading layout right after changing styles in the same task causes layout thrashing. Rendering a large block of HTML on the client also blocks the main thread until it finishes. If a result list runs to thousands of rows, show the first screenful and let the visitor refine the query, or page through the rest as our comparison of [infinite scroll and pagination](/infinite-scroll-vs-pagination-7-real-javascript-differences/) describes.

## Mistakes that break a live search filter

Most bugs in a homemade filter come from a short list of habits. Each one is easy to catch with a quick test against a handful of real queries before you ship.

- Comparing without normalizing. A query typed in the wrong case, or with a stray space, silently misses results that should match.
- Skipping the debounce. The whole list gets filtered and rendered on every keystroke, work our test showed is avoidable.
- Putting raw text into `innerHTML`. Once you add highlighting, escape the query and the items, or the search box becomes an injection point.
- Rebuilding more than the results list. Extra DOM work causes layout cost and can reset focus on the input.
- No empty state. A visitor who finds zero matches sees a blank area and can't tell whether the filter is broken.
- Treating "not loaded" as "no results". Show a loading state until the data has arrived.
- A silent result count. Without a live region, screen reader users get no sign that the results changed. Put the region in the initial HTML and update only its text.
- Using `assertive`. A result count isn't time critical, so `polite` is the right setting.

## Where live search is heading

Responsiveness while typing now shows up in a Core Web Vital. INP replaced First Input Delay, which only measured the first interaction's input delay, and it counts every keypress in a search box. It is measured at the 75th percentile of page loads, with mobile and desktop counted separately, so a filter that stalls on phones shows up even if it feels instant on a laptop. The three versions above cover most lists: plain matching for small ones, a debounce and careful rendering as they grow, a live region for everyone, and a fuzzy library or server search only when measurements say the list has outgrown the browser.
