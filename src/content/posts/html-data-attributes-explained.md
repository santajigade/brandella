---
title: "HTML Data Attributes Explained with Examples and Checklist"
slug: "html-data-attributes-explained"
date: "2026-08-30T04:30:57"
updated: "2026-12-07T08:45:58+05:30"
author: "santajigade"
categories: ["development", "html"]
primaryCategory: "html"
tags: ["HTML", "JavaScript", "CSS", "data attributes", "dataset"]
description: "HTML data attributes explained with code examples: naming rules, reading and writing values with dataset, CSS selectors, typed attr(), SEO and mistakes."
focusKeyword: "html data attributes"
takeaways:
  - "HTML data attributes are custom attributes starting with data- that hold values for your own JavaScript and CSS, never shown on the page."
  - "Names must be lowercase with hyphens; element.dataset turns data-user-id into userId, while names like data-test-1 are not reachable through dataset."
  - "Every dataset value is a string, so convert it with Number() or JSON.parse() before comparing or calculating."
  - "CSS can select by a data attribute value, and since Chrome 133 attr() works in any property with typed values and a fallback."
  - "Custom data attributes do not help rankings and are visible in the page source; only Google's reserved data-nosnippet has a search meaning."
image: "/wp-content/uploads/2026/08/html-data-attributes.webp"
imageAlt: "html data attributes"
words: 2581
views: 53
kind: "guide"
format: "md"
---

HTML data attributes are custom attributes whose names start with `data-`, such as `data-user-id="482"`. They hold small pieces of information that your own JavaScript or CSS needs but that the browser never shows on the page. You read them in JavaScript through `element.dataset` and select them in CSS with attribute selectors like `[data-status="active"]`.

If you have ever hidden a value inside a class name like `js-hook-user-482` just so a script could find it, data attributes are the tool built for that job. Below you'll find the syntax, naming rules, the `dataset` API, CSS use (including the newer typed `attr()`), real examples, SEO and the most common mistakes.

## What are HTML data attributes?

The [WHATWG HTML standard](https://html.spec.whatwg.org/multipage/dom.html) defines a custom data attribute as an attribute in no namespace whose name starts with `data-`, has at least one character after the hyphen and contains no ASCII uppercase letters. It says they are meant to store custom data, state or annotations "private to the page or application, for which there are no more appropriate attributes or elements."

So a data attribute is the fallback for information that has no native home in HTML. If a real attribute already exists for the job, use that instead.

The standard also says browsers must not derive any behaviour from these attributes. They are a global attribute, so you can add them to any HTML element: a `div`, a `button`, an `li`, an `img` or a `section`.

### Data attribute meaning in one line

In plain words, the `data-*` attribute meaning is: "extra information about this element that only my own code will read." The value is always text, and the browser just stores it.

## HTML data attribute syntax and example

The syntax is the prefix `data-`, then a name you choose, then a value in quotes. Here is the card example from our original version of this guide:

```html
<div class="card" data-user-id="482" data-status="active">
  Card content
</div>
```

You can put as many data attributes on one element as you need. [MDN's guide to using data attributes](https://developer.mozilla.org/docs/Web/HTML/How_to/Use_data_attributes) uses a set of articles like this:

```html
<article
  id="electric-cars"
  data-columns="3"
  data-index-number="12314"
  data-parent="cars">
  Electric car content
</article>
```

A data attribute can also have no value at all, for example `<div data-date-of-birth>`. In JavaScript that reads back as an empty string.

### Naming rules for data-* attributes

The `dataset` conversion depends on the name, so get it right. The table below combines the rules from the WHATWG standard, MDN and [web.dev's HTML attributes course](https://web.dev/learn/html/attributes?hl=en).

| Rule | Valid example | Avoid |
|---|---|---|
| Starts with `data-` and has at least one character after it | `data-id` | `data-` |
| Lowercase letters only | `data-user-id` | `data-userId` |
| Words joined by single hyphens | `data-max-retry-count` | `data--test` |
| No number straight after a hyphen | `data-test-one` | `data-test-1` |
| Does not start with `xml` after the prefix | `data-feed` | `data-xmlfeed` |
| No colon in the name | `data-lang-de` | `data-lang:de` |

MDN notes that some of these are recommendations, not hard errors. The browser still keeps the attribute if you break them. But names like `data-test-1` and `data--test` are not recognised by `dataset`, so you lose easy JavaScript access.

The standard also encourages JavaScript library authors to prefix their attribute names, for example `data-doquery-range`, so two libraries on one page do not clash.

## Reading HTML data attributes with the dataset API

JavaScript reads every data attribute on an element through one property: `element.dataset`. According to [MDN's dataset reference](https://developer.mozilla.org/en/DOM/element.dataset), it returns a `DOMStringMap` with one entry for each `data-*` attribute.

```js
const card = document.querySelector('.card');

card.dataset.userId;   // "482"
card.dataset.status;   // "active"
card.dataset['status']; // bracket notation works too
```

The browser removes the `data-` prefix and turns each hyphen followed by a lowercase letter into an uppercase letter. So `data-user-id` becomes `userId` and `data-max-retry-count` becomes `maxRetryCount`. The rule works in reverse when you write a new value.

![How HTML data attribute names map to element.dataset properties in JavaScript](/images/infographics/ig-html-data-attributes-explained-1.webp)

### Values are always strings

Every value you read from `dataset` is a string, even when it looks like a number or a boolean. `data-user-id="482"` comes back as `"482"`, not `482`.

We tested this in a real browser for the first version of this guide. The conversion rule held for five real attribute names, and every value came back as a string.

![Terminal output showing five data attribute names converted into their camelCase dataset property names](/images/infographics/ig-html-data-attributes-explained-3.webp)

### Writing, checking and deleting values

You can assign to a property of `dataset`, but not to `dataset` itself. MDN notes that any value you set is converted to a string, so `el.dataset.example = null` creates `data-example="null"`.

```js
const el = document.querySelector('#user');

el.dataset.dateOfBirth = '1960-10-03'; // adds data-date-of-birth
delete el.dataset.dateOfBirth;          // removes the attribute

// safe ways to check that an attribute exists
Object.hasOwn(el.dataset, 'user');
el.dataset.user !== undefined;
```

You can also check with `'user' in el.dataset`. MDN warns that the `in` operator walks the prototype chain, so `Object.hasOwn` is the safer choice if other scripts on the page could pollute it.

In our browser test, setting `el.dataset.retryCount = "3"` created a real `data-retry-count="3"` attribute in the DOM. A selector for `.widget[data-status="active"]` matched exactly 2 of 3 elements.

![Chromium output showing dataset values read as strings, a written value creating a data attribute and a selector matching two of three elements](/images/infographics/ig-html-data-attributes-explained-4.webp)

### dataset vs getAttribute

`getAttribute` and `setAttribute` still work with the full attribute name. MDN's data-* reference says `element.getAttribute("data-test")` is equivalent to `element.dataset.test`.

| Task | dataset | getAttribute / setAttribute |
|---|---|---|
| Read a value | `el.dataset.userId` | `el.getAttribute('data-user-id')` |
| Write a value | `el.dataset.userId = '9'` | `el.setAttribute('data-user-id', '9')` |
| Remove a value | `delete el.dataset.userId` | `el.removeAttribute('data-user-id')` |
| Name format | camelCase, no prefix | Full name with `data-` |
| Loop over all data attributes | Yes, it is an object | No, you need `el.attributes` |
| Works with odd names like `data-test-1` | No | Yes |

Use `dataset` for everyday code because it is shorter and lets you loop over every data attribute without knowing the names in advance. Fall back to `getAttribute` when a name does not convert cleanly.

### Storing JSON in a data attribute

[CSS-Tricks' complete guide to data attributes](https://css-tricks.com/?p=302917) shows that you can store a JSON string in a data attribute and parse it when you need it:

```html
<button data-product='{"id": 17, "price": 499}'>Add to cart</button>
```

```js
const btn = document.querySelector('[data-product]');
const product = JSON.parse(btn.dataset.product);
product.price; // 499, now a real number
```

Keep the JSON small. Once you are passing around large objects, a JavaScript variable or a data file is easier to maintain.

## Using data attributes in CSS

Data attributes are ordinary HTML attributes, so CSS reads them without any JavaScript.

### Attribute selectors

You can select elements by whether a data attribute exists or by its value. MDN points out that values are strings, so number values must be quoted in the selector for the style to apply.

```css
article[data-columns="3"] { width: 400px; }
article[data-columns="4"] { width: 600px; }
.widget[data-status="active"] { border-color: #5DB92E; }
```

CSS-Tricks lists the most useful selector forms:

| Selector | What it matches |
|---|---|
| `[data-size]` | Any element that has the attribute, whatever the value |
| `[data-state="open"]` | Exactly the value `open` |
| `[data-version^="3"]` | Values that start with `3` |
| `[data-company*="google"]` | Values that contain `google` anywhere |
| `[data-state="open" i]` | `open` in any letter case |

A single attribute selector has the same specificity as a class (0,0,1,0), according to CSS-Tricks. So `[data-state="open"]` and `.is-open` win or lose against other rules in the same way.

### Style variants with data attributes

MDN recommends a `data-variant` attribute over a stack of modifier classes like `callout--note` and `callout--warning`. One attribute can hold only one value, so you cannot accidentally apply two variants at once. Switching is also a single line: `el.dataset.variant = "warning"`.

The same idea powers theming. In our guide to [dark mode CSS architecture](/dark-mode-css-architecture/), one `data-theme` attribute on the root element becomes the single source of truth the whole theme reads from. Our [dark mode toggle using JavaScript](/dark-mode-toggle-using-javascript/) shows the script side of that switch.

### Showing values with attr()

The CSS `attr()` function pulls an attribute's value into generated content:

```css
.tooltip::after {
  content: attr(data-label);
}
```

For years that was all it could do: return a string, and only inside `content`.

### The 2025 attr() upgrade

Chrome changed that. The [Chrome for Developers post on the attr() upgrade](https://developer.chrome.com/blog/advanced-attr), published on 15 January 2025, says that from Chrome 133 `attr()` works in any CSS property, can parse values into types other than strings and can take a fallback value.

```css
.swatch { color: attr(data-color type(<color>), red); }
.label  { font-size: attr(data-size px); }
```

With `data-size="10"`, the second rule gives a 10 pixel font size. Without a type, `attr()` still returns a string as before. The post does not cover other browsers, so check support before you depend on typed `attr()` in production and keep a fallback.

## Real world uses for data attributes

These patterns come from the official examples and guides.

- Filtering and sorting lists. The WHATWG standard's music example puts `data-length="2m11s"` on each track so the site can sort or filter by length. Our [JavaScript live search filter tutorial](/javascript-live-search-filter-7-steps-to-build-one-from-scratch/) is a full working build of this kind of filter.
- Lazy loading images. MDN's carousel example keeps the image address in `data-src` and only copies it to the real `src` when the image scrolls into view.
- Record IDs on buttons. CSS-Tricks uses a "Like" button with `data-id` so one click handler knows which record to update.
- Game or app state. The standard's spaceship example stores `data-ship-id`, `data-weapons` and `data-shields` on each element and updates them as the game runs.
- Feature detection. The standard's example sets `data-has-payment-request` on the page after a script checks for a browser feature, so the rest of the page can react to it.
- Theme and variant switches. One attribute, many styles, as in the dark mode example above.

## HTML data attributes vs other options

Before data attributes existed, developers put values in class names, ids or hidden inputs. Those work, but each is the wrong tool.

| Option | Problem | Better choice |
|---|---|---|
| Value inside a class name | Mixes styling with data and is hard to parse | A data attribute |
| Value inside an id | Ids must be unique, so repeating values do not fit | A data attribute |
| Hidden input field | Adds a form control just to hold one value | A data attribute, unless the value is sent with a form |
| Data attribute for a disabled state | A native attribute already exists | `disabled` |
| Data attribute for accessibility state | Assistive technology reads ARIA, not data | An ARIA attribute such as `aria-expanded` |
| Data attribute for search engine data | Search engines do not treat it as meaning | Structured data with schema.org |

The real question is who reads the value. If only your own code on the same page needs it, a data attribute is right. If a search engine or outside system needs to understand it, the standard says data attributes are "not a generic extension mechanism for publicly-usable metadata." That job belongs to [schema markup](/what-is-schema-markup/).

The same thinking applies to structure. Before you add a `data-role="nav"` to a `div`, check whether a real element like `<nav>` does the job. Our guide to [HTML semantic elements](/html-semantic-elements-explained/) covers those choices.

## HTML data attributes and SEO

Custom data attributes are not visible text, and search engines do not treat their values as page content. MDN's guide warns that search crawlers may not index data attribute values. Putting keywords in a data attribute will not help your rankings.

There is one data attribute Google reads on purpose: `data-nosnippet`. [Google Search Central's list of supported meta tags and attributes](https://developers.google.com/search/docs/advanced/crawling/special-tags) says it can be used on `div`, `span` and `section` elements to keep part of a page out of search snippets.

```html
<p>This text can be shown in a snippet.</p>
<div data-nosnippet>
  <p>However, this is not in snippet.</p>
</div>
```

Google's [robots meta tag and data-nosnippet specification](https://developers.google.com/webmasters/control-crawl-index/docs/robots_meta_tag) adds a few rules worth knowing:

- It is a boolean attribute, so any value is ignored. `data-nosnippet="false"` still hides the text.
- The HTML must be valid and closed. An unclosed `div` pulls in everything after it.
- Do not add or remove it with JavaScript on existing content. If a script creates the element, include the attribute when it is first created.

Unlike your own custom attributes, `data-nosnippet` is a reserved name with a meaning Google defined. Your custom ones stay invisible to search by design.

## How to add a data attribute: a step by step checklist

![Six steps to add an HTML data attribute the right way, from naming to styling](/images/infographics/ig-html-data-attributes-explained-2.webp)

1. Check for a native option first. Is there an HTML attribute, an ARIA attribute or a semantic element that already means this? If yes, use it.
2. Pick a clear, lowercase name. Use `data-` plus words joined by single hyphens, such as `data-order-status`. Avoid numbers right after a hyphen.
3. Prefix names in shared code. If you write a library or plugin, add your own prefix like `data-mylib-` so names do not clash.
4. Read and write with `dataset`. Use camelCase in JavaScript: `el.dataset.orderStatus`.
5. Convert before you compare. Use `Number()`, a boolean check or `JSON.parse()` on the string value.
6. Select with CSS when you can. An attribute selector often replaces a whole JavaScript filter.
7. Keep secrets and visible text out. If people or screen readers need to see it, put it in the HTML content.

## Common mistakes with HTML data attributes

### Comparing a string to a number

This is the bug the `dataset` API causes most often. A string never strictly equals a number in JavaScript, so this check fails without any error:

```js
// wrong: dataset.userId is a string, this never matches
if (card.dataset.userId === 482) { /* ... */ }

// correct: convert first
if (Number(card.dataset.userId) === 482) { /* ... */ }
```

The same goes for booleans. `data-is-featured="false"` is the string `"false"`, which is truthy. Compare against the string, or check whether the attribute exists.

### Using uppercase or odd names

`data-userId` becomes `data-userid` in HTML, so `dataset.userId` will not find it. Names like `data-test-1` and `data--test` are not available through `dataset` at all.

### Storing sensitive information

Every data attribute is in plain sight in the page source and in browser developer tools. A session token, email address or price rule that users should not see does not belong there.

### Putting visible content in a data attribute

MDN warns that assistive technology may not read data attributes. If text must be read or seen, put it in the page itself, then style or hide it in an accessible way. For forms, our [accessible HTML forms guide](/accessible-html-forms-practical-guide/) covers accessible ways to label content.

### Treating attr() as universal

Classic `attr()` only works inside `content`. The typed version is newer, so test it in every browser you support before you rely on it.

### Using data attributes as a database

Data attributes are best for small values tied to one element. MDN notes that many web apps keep their UI state in JavaScript and only use HTML attributes for rendering. Large data sets belong in JavaScript or a JSON file.

## Browser support for data attributes and dataset

Support is not a concern in 2026. MDN marks the `dataset` property as Baseline "widely available," working across browsers since July 2015. CSS-Tricks lists desktop support for data attributes from Chrome 7, Firefox 6, Safari 5.1, Edge 12 and Internet Explorer 11.

The only area to watch is the typed `attr()` function, which arrived in Chrome 133.

## FAQ about HTML data attributes

### What is the data-* attribute in HTML?

It is a global attribute that lets you store custom data on any HTML element. The name starts with `data-` followed by your own lowercase name, and the value is always a string that your JavaScript or CSS can read.

### How do I get a data attribute value in JavaScript?

Use `element.dataset` with the camelCase name, for example `el.dataset.userId` for `data-user-id`. You can also use `el.getAttribute('data-user-id')`.

### Are custom data attribute values always strings?

Yes. Every value comes back as a string, and any value you set is converted to a string. Convert it with `Number()` or `JSON.parse()` before you compare or calculate.

### Can CSS select elements by a data attribute?

Yes. An attribute selector such as `[data-status="active"]` matches elements directly. You can also match presence, prefixes or substrings, and show the value with `attr()` in `content`.

### Do data attributes affect SEO?

Not directly. Search engines do not treat custom data attribute values as page content. The one exception is Google's reserved `data-nosnippet`, which keeps marked text out of search snippets.

### Is it safe to store sensitive data in a data attribute?

No. Data attributes are fully visible in the page source and in developer tools. Never put tokens, passwords or private details in them.

### Can I make up my own HTML attributes without the data- prefix?

It is discouraged. web.dev recommends the `data-` form because it avoids clashing with real attribute names that may be added to HTML later.
