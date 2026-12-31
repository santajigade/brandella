---
title: "HTML Semantic Elements Explained: Refactor Div Soup"
slug: "html-semantic-elements-explained"
date: "2026-08-30T04:27:24"
updated: "2026-12-31T14:30:00+05:30"
author: "santajigade"
categories: ["development", "html"]
primaryCategory: "development"
description: "HTML semantic elements explained through a real before and after refactor of div soup, with a landmark role table and an honest look at SEO effects."
focusKeyword: "html semantic elements"
takeaways:
  - "Semantic elements such as header, nav, main, article, aside and footer describe what content is. A div or span has no semantic value."
  - "Several elements carry implicit roles: main is main, nav is navigation, and a top level header and footer are banner and contentinfo."
  - "Google says heading order does not affect Search, so semantic HTML is not a direct ranking boost. The gains are accessibility, machine readability and crawlable links."
  - "Use one main per page, give each section a heading, and keep article for content that stands on its own."
  - "Refactoring is mostly swapping tags and keeping class names, so the CSS keeps working."
image: "/wp-content/uploads/2026/08/html-semantic-elements.webp"
imageAlt: "html semantic elements"
words: 2011
views: 61
kind: "guide"
format: "md"
---

HTML semantic elements are tags that say what a piece of content is, not how it looks: `<nav>` for navigation, `<main>` for the main content, `<article>` for a self-contained piece. A `<div>` says only "here is a box." The fastest way to see the difference is to take a page built from divs and rebuild it, so that is what this guide does, line by line.

We'll be straight about SEO too. Google says heading order doesn't affect Search, so semantic tags are not a direct ranking boost. The real gains are accessibility, markup that machines can read without guessing, and links that crawlers can follow.

## The div soup page we start with

Here is a typical article page. It looks fine in a browser, because the CSS does all the work. To a screen reader or any other tool reading the markup, every part of it is the same generic box.

```html
<div class="header">
  <div class="logo">Example Journal</div>
  <div class="nav">
    <div class="navlink" onclick="go('/')">Home</div>
    <div class="navlink" onclick="go('/guides/')">Guides</div>
  </div>
</div>

<div class="content">
  <div class="post">
    <div class="title">How to Brew Pour-Over Coffee</div>
    <div class="date">12 March 2026</div>
    <div class="subtitle">What you need</div>
    <div class="text">A kettle, a dripper and fresh beans.</div>
    <div class="photo-box">
      <img src="/img/dripper.jpg">
      <div class="caption">A ceramic dripper on a mug</div>
    </div>
  </div>
  <div class="sidebar">
    <div class="subtitle">Popular guides</div>
  </div>
</div>

<div class="footer">© 2026 Example Journal</div>
```

Three problems sit in this markup. Nothing marks the navigation, the main content or the footer as such. The headings are divs styled to look like headings. And the menu items are divs with `onclick`, so there is no `href` for a crawler to follow.

People rarely build pages like this on purpose. A component library ships everything as a generic box, a design handoff only covers visual styling, or nobody revisits the markup once the CSS looks right.

## The same page with semantic HTML elements

Same content, same class names, different tags:

```html
<header class="header">
  <p class="logo"><a href="/">Example Journal</a></p>
  <nav class="nav" aria-label="Main">
    <a class="navlink" href="/">Home</a>
    <a class="navlink" href="/guides/">Guides</a>
  </nav>
</header>

<main class="content">
  <article class="post">
    <h1 class="title">How to Brew Pour-Over Coffee</h1>
    <p><time class="date" datetime="2026-03-12">12 March 2026</time></p>
    <h2 class="subtitle">What you need</h2>
    <p class="text">A kettle, a dripper and fresh beans.</p>
    <figure class="photo-box">
      <img src="/img/dripper.jpg" alt="A ceramic pour-over dripper on a white mug">
      <figcaption class="caption">A ceramic dripper on a mug</figcaption>
    </figure>
  </article>
</main>

<aside class="sidebar">
  <h2 class="subtitle">Popular guides</h2>
</aside>

<footer class="footer">© 2026 Example Journal</footer>
```

The class names survived. CSS selectors such as `.post` or `.subtitle` don't care which tag they're attached to, so every style rule keeps working. Only the tags changed, and the tags are what a screen reader and a crawler read.

The sidebar also moved out of `<main>`. "Popular guides" is related to the page but is not part of the article, which is what `<aside>` is for.

## What changed, element by element

Each swap maps to a meaning, and several elements come with an implicit ARIA role that assistive technology uses for navigation. The roles below come from web.dev's [semantic HTML lesson](https://web.dev/learn/html/semantic-html) and its [headings and sections lesson](https://web.dev/learn/html/headings-and-sections).

| Before | After | Implicit role | Is it a landmark? |
|---|---|---|---|
| `div.header` | `<header>` | `banner` | Only at the top level. Inside `main`, `article` or `section` it is not a landmark |
| `div.nav` | `<nav>` | `navigation` | Yes |
| `div.content` | `<main>` | `main` | Yes. Use only one per page |
| `div.post` | `<article>` | `article` | No, but it marks self-contained, independently reusable content |
| `div.sidebar` | `<aside>` | `complementary` | Yes, for tangential content |
| `div.footer` | `<footer>` | `contentinfo` | Only at the top level |
| `div.title`, `div.subtitle` | `<h1>`, `<h2>` | `heading` | No, but screen reader users can jump between headings |
| `div.navlink` with `onclick` | `<a href>` | `link` | No, but now crawlable |
| a section-like `div` | `<section>` | `region` | Only when it has an accessible name |
| `div.photo-box` | `<figure>` with `<figcaption>` | `figure` | No |

web.dev's advice is to use an element that already has the role you need instead of adding a `role` attribute to a div. A `<button>` already has the button role, and `<nav>` already has the navigation role, so you write no ARIA for them.

![Infographic comparing div soup wrappers with the semantic HTML element and implicit role that replaces each one](/images/infographics/ig-html-semantic-elements-explained-1.webp)

### Headers and footers inside an article

A `<header>` or `<footer>` isn't only for the top of the page. An article can have its own header with the title and date, and its own footer with the author or tags. web.dev's lesson explains the difference: a top level header is the banner landmark, but a header nested in `main`, `article` or `section` is not a landmark. So this is fine, and it won't give screen reader users a second banner:

```html
<main>
  <article>
    <header>
      <h1>How to Brew Pour-Over Coffee</h1>
      <p>Published <time datetime="2026-03-12">12 March 2026</time></p>
    </header>
    <p>A kettle, a dripper and fresh beans.</p>
    <footer>
      <p>Filed under Coffee guides</p>
    </footer>
  </article>
</main>
```

### When a section becomes a landmark

A `<section>` maps to the `region` role, but web.dev notes it is only a region landmark when it has an accessible name. The usual way to give it one is to point `aria-labelledby` at its heading:

```html
<section aria-labelledby="needs-heading">
  <h2 id="needs-heading">What you need</h2>
  <p>A kettle, a dripper and fresh beans.</p>
</section>
```

Don't name every section. If every block on the page is a landmark, the landmark list stops being a shortcut. Name the few sections a reader might want to jump to.

### Native elements before ARIA roles

You can make a div announce itself as navigation with `role="navigation"`. web.dev's advice is not to, when an element already carries the role you need:

```html
<!-- Works, but you are rebuilding what HTML already gives you -->
<div class="nav" role="navigation">...</div>

<!-- Same role, no ARIA needed -->
<nav class="nav">...</nav>
```

Keep ARIA for the gaps HTML can't fill, such as the `aria-expanded` state on a menu button.

### The smaller elements matter too

`<figure>` and `<figcaption>` pair an image, chart or code sample with its caption as one unit, instead of two blocks that only look related. `<time datetime="2026-03-12">` gives machines a standard date while visitors still read "12 March 2026". Neither is a landmark, but both remove guesswork for anything reading the page.

## What a browser actually exposes

When we first published this guide, we built the same content two ways, once as div soup and once with semantic elements, and read each page's accessibility tree in Chromium. The div soup page exposed none of the structural roles we looked for. The semantic page exposed six: banner, navigation, main, article, heading and contentinfo, with no ARIA written by hand.

![Real Chromium output comparing the accessibility tree roles of the same page built as div soup and with HTML semantic elements](/images/infographics/ig-html-semantic-elements-explained-a11y.webp)

*Our Chromium test output. Note that article and heading are roles, not landmarks; the landmarks in the list are banner, navigation, main and contentinfo.*

The check itself is short. With Playwright, for example:

```js
// Read the accessibility tree and list the roles we care about.
const snapshot = await page.accessibility.snapshot({ interestingOnly: false });
const wanted = ['banner', 'navigation', 'main', 'article', 'heading', 'contentinfo', 'complementary'];
const found = [];
(function walk(node) {
  if (!node) return;
  if (wanted.includes(node.role) && !found.includes(node.role)) found.push(node.role);
  (node.children || []).forEach(walk);
})(snapshot);
console.log(found);
```

In the [WebAIM Screen Reader User Survey](https://webaim.org/projects/screenreadersurvey10/), 31.7% of respondents said they always or often navigate by landmarks when a page has them. A div soup page gives them nothing to jump to.

## Do HTML semantic elements help SEO?

Some, but not the way it is often sold.

MDN's [glossary entry on semantics](https://developer.mozilla.org/en-US/docs/Glossary/Semantics) lists three benefits: search engines consider the contents of semantic elements as important keywords, screen readers use them as signposts, and developers find meaningful code faster than "endless divs." It also notes that a span styled to look like an h1 has no semantic value.

Google's own [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) is more cautious. It recommends breaking long content into sections with headings, but says heading order doesn't affect Google Search. So swapping divs for semantic tags is not a ranking boost you can count on. Treat it as an accessibility and code quality fix.

The part that clearly does matter for Search is links. Google's [guide to crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) says it needs `<a>` elements with an `href`. A `<span href>` or an `<a onclick>` is not crawlable. In our "before" page, the menu was invisible to a crawler. In the "after" page, it isn't.

| Claim you will see | What the sources support |
|---|---|
| "Semantic tags boost rankings" | No Google source says this. Google says heading order doesn't affect Search |
| "Search engines read semantic structure" | MDN says search engines treat semantic element contents as important keywords |
| "Semantic HTML helps accessibility" | Yes. Implicit roles and landmarks let screen reader users navigate |
| "Machines understand the page better" | web.dev says semantic markup helps automated tools decipher a page |
| "Real links matter for crawling" | Yes. Google needs `<a href>` links to follow them |

![Infographic comparing common claims about semantic HTML and SEO with what Google, MDN and web.dev actually say](/images/infographics/ig-html-semantic-elements-explained-2.webp)

AI answer engines face a similar task to any automated tool: working out which part of the page is the answer and which part is navigation or boilerplate. Our guide on [structuring HTML for AI crawlability](/structuring-html-for-ai-crawlability/) goes further into that angle. Once the structure is right, [JSON-LD schema markup](/how-to-add-schema-markup-json-ld/) can describe the page's facts explicitly. Semantic HTML says what each part of the page is; structured data says what the page is about.

## Refactoring a real page, in five passes

The refactor is mostly mechanical once you know the mapping. Working in passes keeps each change small enough to test.

### Pass 1: the landmarks

Start with `header`, `nav`, `main` and `footer`. Those four fix most of a typical div soup page. Keep the class names, change only the tag. Check that there is exactly one `<main>`. Chrome's Lighthouse still flags a missing main landmark as an accessibility failure, so this pass alone clears a common audit item.

### Pass 2: the headings

Replace styled divs with real `h1` to `h6` elements. web.dev's rules: don't skip heading levels, and don't pick a heading level for its size. Use CSS for size. Browsers don't build an automatic outline from sections, so the heading levels are the outline. Our guide to [HTML heading structure](/html-heading-structure-best-practices/) covers this pass in depth.

### Pass 3: links and buttons

Anything that goes to another URL becomes `<a href>`. Anything that does something on the page, such as opening a menu or submitting, becomes `<button>`. Links get an `href` that crawlers can follow, and controls get the native button role. Form controls follow the same idea; see our guide to [accessible HTML forms](/accessible-html-forms-practical-guide/).

```html
<!-- Before -->
<div class="btn" onclick="openMenu()">Menu</div>
<div class="link" onclick="go('/pricing/')">Pricing</div>

<!-- After -->
<button type="button" class="btn" aria-expanded="false" aria-controls="menu">Menu</button>
<a class="link" href="/pricing/">Pricing</a>
```

### Pass 4: article, section and aside

Now decide what the content blocks are. Use the table in the next section. Add a heading to every `<section>`; a section without one is usually a div wearing the wrong tag.

### Pass 5: figures, dates and the final check

Wrap images with captions in `<figure>`, mark dates with `<time datetime>`, and give every image useful `alt` text. Then run Lighthouse and read the accessibility tree again. Semantic tags are a strong base, not a replacement for accessibility testing.

## Section, article, aside or div?

This is where most teams get stuck. web.dev's definitions settle it: an `article` is self-contained and could be reused on its own, a `section` is a thematic group that should have a heading, an `aside` holds content that is tangential to the main content, and a `div` has no meaning at all.

| The block is... | Use | Example |
|---|---|---|
| Complete on its own and could be syndicated | `<article>` | A blog post, a news story, a user comment |
| One titled part of a larger page | `<section>` with a heading | "What you need" inside a recipe |
| Related but not part of the main content | `<aside>` | Popular guides, an author box |
| Only there for layout or styling | `<div>` | A grid wrapper, a card container |
| The one main content area of the page | `<main>` | Everything between header and footer |

A comment can be its own `article` nested inside the post's `article`, because a comment stands alone. A caption cannot, and neither can a block of supporting text.

List pages follow the same logic. On a home or category page, each post preview can be its own `article`, because each one is complete and points to a full post. The list sits inside `main`, usually in a `section` with a heading such as "Latest guides", and a sidebar of popular posts goes in an `aside`.

## Checking a page after the refactor

Visual testing won't catch markup problems, because a good refactor looks exactly like the page before it. Check the structure instead. These checks follow the rules in this guide, and each one takes a minute or two.

| Check | How | Passes when |
|---|---|---|
| One main landmark | Run a Lighthouse accessibility audit | No missing or duplicate main warning |
| Landmarks exposed | Open the accessibility tree in your browser's developer tools, or run the script above | banner, navigation, main and contentinfo all appear |
| Heading levels | List every `h1` to `h6` in order | No skipped levels, headings chosen for structure not size |
| Crawlable links | Search the HTML for `onclick` on non-button elements | Every navigation item is an `<a>` with an `href` |
| Sections named | Look at each `<section>` | Each one has a heading |
| Images | Check each `<img>` | Useful `alt` text, captions inside `<figure>` |

Run the same checks on new templates and components as they are added. Most div soup comes back one component at a time, long after the first cleanup.

## Mistakes to avoid when you refactor

- More than one `<main>`. Some frameworks add a second one by accident. Keep exactly one visible main per page.
- `<section>` used as a generic wrapper. If it has no heading, it should usually be a div.
- `<article>` around content that cannot stand alone, such as an image caption.
- Headings chosen for their size. Pick the level for the structure, then style it with CSS.
- A `role` attribute on a div when a native element already has that role.
- Links built with `onclick`. Without an `href`, Google can't follow them.
- Expecting a ranking jump. The work pays off in accessibility and clean, crawlable markup. Measure it there.

A div is still the right choice for anything that exists only for styling or layout, and anywhere nothing more specific fits.
