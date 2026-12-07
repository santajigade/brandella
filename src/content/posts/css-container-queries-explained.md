---
title: "CSS Container Queries Explained: Syntax, Units and Examples"
slug: "css-container-queries-explained"
date: "2026-08-30T01:38:49"
updated: "2026-12-07T08:49:00+05:30"
author: "santajigade"
categories: ["development", "html_css"]
primaryCategory: "development"
tags: ["CSS", "container queries", "responsive design"]
description: "CSS container queries explained: syntax, cqi units, style and scroll-state queries, 2026 browser support, working examples and the mistakes to avoid."
focusKeyword: "css container queries"
takeaways:
  - "Container queries style a component by the width of its parent box, not the browser window. Set container-type on a wrapper, then write @container rules."
  - "Size queries work in Chrome and Edge 105, Firefox 110 and Safari 16. Caniuse puts global support at about 96%."
  - "Style queries became Baseline in May 2026 with Firefox 151, but they only test custom properties, so use them as an extra layer."
  - "Units like cqi and cqw size things against the container. Wrap them in clamp() so text never gets too small or too big."
  - "A container cannot query itself, size containers collapse without a height, and nested containers need names."
image: "/wp-content/uploads/2026/08/css-container-queries.webp"
imageAlt: "css container queries"
words: 2516
views: 53
kind: "guide"
format: "md"
---

CSS container queries let an element change its style based on the size of its parent container instead of the size of the browser window. You mark a wrapper with `container-type`, then write `@container` rules that look like media queries but measure that wrapper.

So the same card can sit in a wide hero as a row and in a 320px sidebar as a stack, on the same page, at the same viewport width. Below you'll find the syntax, the units, style and scroll-state queries, 2026 browser support, a real Chromium test and the common mistakes.

Most of the facts below come from the [MDN container queries guide](https://developer.mozilla.org/en/docs/Web/CSS/CSS_containment/Container_queries) and the [web.dev Learn CSS module on container queries](https://web.dev/learn/css/container-queries), both checked on 7 December 2026.

## What are CSS container queries?

A media query asks one question: how wide is the viewport? Every element on the page gets the same answer, whether it lives in a full width banner or a narrow sidebar widget.

CSS container queries ask a different question: how much room does this component have right where it sits? A product card, a pricing plan or a nav item rarely cares about the window. It cares about its own slot.

Setup has two parts. First you turn an ancestor into a query container. Then you write rules for its children that apply only when that container matches a condition.

```css
.card-shell {
  container-type: inline-size;
  container-name: card;
}

/* applies only when .card-shell is 500px or wider */
@container card (min-width: 500px) {
  .card {
    flex-direction: row;
  }
}
```

The card itself does not get `container-type`. That goes on the wrapper. A query always looks up at an ancestor that has opted in, never at the element it styles.

Before container queries, developers watched element sizes with `ResizeObserver` and toggled classes by hand. It worked, but it pushed a styling decision into a script.

### Where the idea fits in your toolkit

Think of media queries as page decisions and container queries as component decisions. Smashing Magazine's September 2026 article "Stop Treating CSS Container Queries Like Traditional Media Queries" calls these macro and micro layouts.

Page level choices stay with `@media`: the main grid, the header, print styles, `prefers-color-scheme` and touch input. Reusable pieces such as cards, widgets, forms and navigation belong to `@container`.

![Comparison of media queries and CSS container queries: what each measures, best uses, setup and units](/images/infographics/ig-css-container-queries-explained-1.webp)

## Container queries vs media queries

The two features use almost the same condition syntax, which is why people mix them up. The difference is the box being measured.

| Question | Media queries | Container queries |
|---|---|---|
| What is measured | The viewport or device | The nearest ancestor container (or a named one) |
| Setup needed | None | `container-type` on a wrapper |
| Best for | Page layout, print, dark mode, input type | Cards, widgets, forms, nav items reused in many slots |
| Relative units | `vw`, `vh`, `vi`, `vb` | `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax` |
| Same answer for every element | Yes | No, each container answers for its own children |
| Can query custom properties | No | Yes, with style queries |

Here is the same card written both ways. The media query version breaks as soon as the card moves into a narrow column on a wide screen.

```css
/* Viewport based: wrong answer inside a 300px sidebar on a desktop */
@media (min-width: 1024px) {
  .card { display: flex; }
}

/* Container based: follows the slot the card is in */
.card-wrapper {
  container-name: card;
  container-type: inline-size;
}
@container card (min-width: 450px) {
  .card { display: flex; flex-direction: row; }
}
```

The Smashing Magazine article makes the point with numbers. It cites Viewports.fyi data showing over 2,300 unique viewport sizes across more than 120,000 data points, so guessing component space from the window is unreliable.

Most real projects use both features together. Media queries set the page frame, and container queries let each piece adapt inside it.

Adoption still lags behind awareness. The same Smashing article quotes State of CSS survey figures: 86% of developers know about container queries, but only 41.4% use them.

### Detecting when flex items wrap

One job media queries cannot do at all is tell you when flex items wrap. The Smashing article shows a trick: make each flex item a container with a flexible basis, then let a container query change the card inside it.

```css
.flex-item {
  container-type: inline-size;
  flex: 1 1 390px;
}

@container (min-width: 600px) {
  .card { flex-direction: row; }
}
```

When an item wraps onto its own line, it grows wider, the query matches and the card switches to a row. No JavaScript is involved.

## How to write a container query, step by step

Start with one component. The steps are the same every time.

![Five steps to add a CSS container query: wrap the component, set container-type, name it, write the @container rule, size with cqi](/images/infographics/ig-css-container-queries-explained-2.webp)

### Step 1: Wrap the component

Give the component a parent element that will act as the container. If the component is already inside a grid cell or list item, that element can be the container.

```html
<div class="card-shell">
  <article class="card">
    <img src="product.webp" alt="Product photo">
    <div class="card-body">
      <h3 class="card-title">Wireless sensor</h3>
      <p>Short product description.</p>
    </div>
  </article>
</div>
```

### Step 2: Set container-type

[MDN lists three values](https://developer.mozilla.org/en/docs/Web/CSS/CSS_containment/Container_queries) for `container-type`:

| Value | What you can query | Notes |
|---|---|---|
| `inline-size` | Width (the inline axis) | The safe default for almost every component |
| `size` | Width and height | Applies size containment, so the box needs an explicit size |
| `normal` | No size queries | The default; still works for style queries and name only queries |

Use `inline-size` unless you really need to react to height. The web.dev guide notes that querying `aspect-ratio` needs `container-type: size`.

Why does containment exist at all? MDN explains that it is a performance necessity: if a child's style could change the size of the container it is querying, the browser could get stuck in an infinite loop. Containment cuts that link, so the container's size no longer depends on its children.

### Step 3: Name the container

`container-name` lets a rule target a specific ancestor. Without a name, `@container` uses the nearest ancestor with containment, which gets confusing once cards sit inside grids inside sections.

You can set both at once with the shorthand. The name goes before the slash and the type after it.

```css
.sidebar {
  container: sidebar / inline-size;
}
```

web.dev adds one rule that is easy to forget: the named container must still be an ancestor of the elements you style.

### Step 4: Write the @container rule

Conditions can use `width`, `height`, `inline-size`, `block-size`, `aspect-ratio` or `orientation`. Both the colon form and the newer range form work, and you can combine conditions with `and` or `or`.

```css
@container card (width >= 500px) {
  .card { flex-direction: row; }
}

@container (10em <= width <= 20em) {
  .card-title { font-size: 1.1rem; }
}

@container card (min-width: 400px) and (max-width: 700px) {
  .card img { width: 40%; }
}
```

You can also nest `@container` inside a selector or inside another at-rule such as `@layer`, as the web.dev guide shows.

### Step 5: Size things with container units and test

Use container query units for padding and type, then drag the container narrow and wide in DevTools. Check that the default (no match) state still looks fine on its own.

## A real browser test: same viewport, two layouts

We tested the card rule from the first section in Chromium.

The rule under test: once the container reaches 500px, the card switches from a stacked column to a horizontal row, with no JavaScript reading any width. First we checked the breakpoint logic against five container widths.

![Chromium terminal output: container widths of 320px and 480px give a column layout, 500px, 700px and 940px give a row layout](/images/infographics/ig-css-container-queries-explained-proof-1.webp)

Then we built two containers at fixed widths inside one 1280px viewport and read the computed `flex-direction` straight from the live page.

![Real Chromium output: at the same 1280px viewport a 700px container renders row, a 320px container renders column, and shrinking the wide container to 300px flips it to column](/images/infographics/ig-css-container-queries-explained-proof-2.webp)

The 700px container rendered a row, and the 320px container rendered a column. When we shrank the wide container to 300px, it flipped to a column too. The window never changed; only the container did.

```js
const wideDir = await page.evaluate(() =>
  getComputedStyle(document.querySelector('#wideShell .card')).flexDirection
);
// wideDir === "row", narrowDir === "column", same viewport
```

With css container queries you get two different answers at the same viewport width, which a media query alone can never give.

## Container query units for fluid sizing

Container queries also brought length units that scale with the container. You can use them with or without an `@container` rule. MDN defines each as 1% of a container dimension:

| Unit | 1% of the container's | Typical use |
|---|---|---|
| `cqw` | Width | Widths and gaps |
| `cqh` | Height | Needs a `size` container |
| `cqi` | Inline size | Font size and padding (best default) |
| `cqb` | Block size | Height based sizing |
| `cqmin` | Smaller of `cqi` and `cqb` | Square elements, icons |
| `cqmax` | Larger of `cqi` and `cqb` | Decorative sizing |

A heading sized in `cqi` grows and shrinks smoothly as its container resizes, without the jumps you get from fixed breakpoints. Wrap it in `clamp()` so it never drops below a readable size or grows past a sensible cap.

```css
.card-title {
  font-size: clamp(1rem, 4cqi, 1.5rem);
}

button {
  padding: 2cqi 5cqi; /* bigger container, roomier button */
}
```

This is the same fluid type pattern most teams already use with viewport units, just aimed at the component. It matters because `vw` based type breaks as soon as the component moves into a sidebar.

One detail from MDN: if no eligible container exists, container units fall back to the small viewport unit for that axis (`svw`, `svh` and so on). That is rarely what you want, so make sure an ancestor has `container-type` set.

## Style queries and scroll-state queries

Size is not the only thing a container can report. Two newer query types check styles and scroll position.

### Style queries

Style queries ask what custom property value is set on the container. A component can then react to a design token, like a theme flag, instead of a pixel width.

```css
.card-shell { --theme: dark; }

@container style(--theme: dark) {
  .card {
    background: #111;
    color: #fff;
  }
}
```

According to [MDN's guide to size and style queries](https://developer.mozilla.org/docs/Web/CSS/CSS_containment/Container_size_and_style_queries), the only style feature currently supported is custom properties. Queries on normal properties such as `style(color: green)` are not yet supported in any browser.

You do not need `container-type` for a style query. MDN says all elements can be style query containers. Range comparisons also work on custom properties, for example `@container style(0 < --n < 10)`.

A query with no value, such as `@container style(--theme-color)`, behaves differently depending on how the property was created. MDN says that for a normal, unregistered custom property this kind of query always returns true. If you register the property with `@property`, it only matches when the computed value differs from the `initial-value`.

```css
@property --theme-color {
  syntax: "<color>";
  initial-value: rebeccapurple;
  inherits: true;
}

main { --theme-color: blue; }

/* matches main and its descendants, not :root */
@container style(--theme-color) {
  .badge { outline: 2px solid currentColor; }
}
```

Registering also helps equality checks. For unregistered properties, MDN notes that `blue` and `#0000ff` only match as equal if the property is registered with a `<color>` syntax.

### Scroll-state queries

Scroll-state queries react to scrolling. The [Chrome team's scroll-state post](https://developer.chrome.com/blog/css-scroll-state-queries) says they arrived in Chrome 133. You give the element `container-type: scroll-state` and query states such as `stuck`, `snapped` or `scrollable`.

```css
.stuck-top {
  container-type: scroll-state;
  position: sticky;
  top: 0px;

  > nav {
    @container scroll-state(stuck: top) {
      background: Highlight;
      color: HighlightText;
    }
  }
}
```

The styled child must be a descendant of the container, the same rule as size queries. Check support before relying on this one, since the source we checked only confirms Chrome.

## CSS container queries browser support in 2026

Size queries are safe to use today. Style queries need a little care.

| Feature | Chrome / Edge | Firefox | Safari | Status |
|---|---|---|---|---|
| Size queries and units | 105 | 110 | 16 | Baseline widely available since 14 August 2025 |
| Style queries (custom properties) | 111 | 151 | 18 | Baseline newly available since 19 May 2026 |
| Scroll-state queries | 133 (Chrome) | Not confirmed | Not confirmed | Check before use |

The [web-features explorer](https://web-platform-dx.github.io/web-features-explorer/features/container-style-queries) shows style queries reaching Baseline on 19 May 2026, when Firefox 151 shipped. Its size query page gives the versions above and a widely available date of 14 August 2025.

[Caniuse](https://caniuse.com/css-container-queries,css-container-query-units) puts global support for size container queries at about 96%. It marks Chrome and Edge 105 as partial and full support from 106.

Caniuse is stricter on style queries. It lists Chrome, Edge and Safari as partial and only Firefox 151 and later as full, because no browser yet supports style queries on normal properties. That is why style queries work best as progressive enhancement: ship a good default, then let the query adjust it.

You can also check support at runtime in the browser that renders the page:

```js
if (CSS.supports('container-type: inline-size')) {
  // native container queries are available
}
```

If a browser does not support container queries, it ignores the `@container` block and keeps the base styles. MDN suggests a media query fallback for older browsers, such as switching a two column card grid to one column below 700px.

## Container queries in Tailwind CSS

Tailwind's current breakpoints docs (v4.3) show container queries working with no plugin: add `@container` to the parent and use `@` variants on the children.

```html
<div class="@container">
  <div class="flex flex-col @md:flex-row">
    <!-- card content -->
  </div>
</div>
```

The variants are mobile first, so `@md` applies at that container size and up. Per those docs, `@sm` is 24rem (384px) and `@md` is 28rem (448px). You can also use `@max-md`, named containers like `@container/main` with `@sm/main:`, and arbitrary values like `@min-[475px]`.

## Common mistakes with CSS container queries

1. **Querying the element itself.** A container cannot query its own size. Put `container-type` on a wrapper and style the children. Smashing Magazine shows this exact pattern failing.
2. **Using `size` without a height.** web.dev warns that a size container collapses unless it gets an explicit size, such as `block-size` or `aspect-ratio`. Use `inline-size` by default.
3. **Putting custom properties in size conditions.** `@container (min-width: var(--breakpoint-lg))` does not work, according to the Smashing article. Write the length directly.
4. **Skipping names in nested layouts.** An unnamed query matches the nearest container, which may not be the one you meant.
5. **Forgetting containment side effects.** `inline-size` containment stops children from affecting the wrapper's width. Test the wrapper alone first.
6. **Treating style queries as structural.** They only test custom properties today, so keep layout on size queries and use style queries for extras.
7. **Using container units with no container.** They silently fall back to small viewport units.

If your components already live in a grid built with the [responsive CSS Grid auto fit pattern](/responsive-css-grid-pricing-table/), container queries are the natural next layer. The card reacts to the column it lands in, not only to how many columns the grid renders.

Style queries also pair well with a [dark mode CSS architecture](/dark-mode-css-architecture/) built on custom properties. For state that lives in markup rather than CSS, [HTML data attributes](/html-data-attributes-explained/) remain the simpler hook.

## Container query checklist before you ship

- The wrapper, not the styled element, has `container-type: inline-size`.
- Every container in a nested layout has a `container-name`.
- The default state (no query matched) looks fine on its own.
- Font sizes in `cqi` are wrapped in `clamp()` with a sensible minimum.
- Any `size` container has an explicit height or aspect ratio.
- Style queries only add polish and test custom properties.
- You tested the component in its narrowest and widest real slots.
- Older browser fallback is a media query or nothing, not a JavaScript loop.

### Performance note

Replacing a JavaScript resize script with native CSS removes work from the main thread. That time can go to responding to clicks and taps, which is what [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/) measures.

Layout that settles in CSS also avoids late class toggles that move content, a common cause of [cumulative layout shift](/cumulative-layout-shift-cls-explained/). Both feed into your [Core Web Vitals in 2026](/core-web-vitals-2026/).

## FAQ about CSS container queries

### Can I use CSS container queries in production?

Yes, for size queries. They work in Chrome and Edge 105, Firefox 110 and Safari 16, and caniuse puts global support at about 96%. Style queries are Baseline since May 2026 but only test custom properties.

### What is the difference between container queries and media queries?

Media queries measure the viewport, so every element gets the same answer. Container queries measure the nearest container, so each component adapts to its own slot. Most sites use both.

### What is container-type: inline-size?

It makes an element a query container for its width (the inline axis). Children can then use `@container` width conditions and `cqi` units. It is the best default because `size` needs an explicit height.

### What does cqi mean in CSS?

`cqi` is 1% of the container's inline size, which is its width in normal horizontal text. Other units are `cqw`, `cqh`, `cqb`, `cqmin` and `cqmax`.

### Can an element query its own size?

No. A container cannot query itself, so you need a wrapper element with `container-type`. The `@container` rule then styles the wrapper's children.

### What happens if a browser does not support container queries?

The `@container` block is ignored and the element keeps its base styles. Make that default state usable, or add a media query fallback as MDN suggests.

### Do container queries work in Tailwind CSS?

Yes. Tailwind's docs show `@container` on the parent and variants like `@md:flex-row` on children, with no plugin. Named containers and arbitrary sizes such as `@min-[475px]` are supported too.
