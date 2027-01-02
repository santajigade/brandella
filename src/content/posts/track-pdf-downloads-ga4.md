---
title: "Track PDF Downloads in GA4: Enhanced Measurement or GTM"
slug: "track-pdf-downloads-ga4"
date: "2026-09-01T04:46:29"
updated: "2027-01-02T12:51:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Track PDF downloads in GA4 with the built in file_download event or a GTM trigger. Compare both, see the 6 parameters, fill the gaps and test before publishing."
focusKeyword: "track PDF downloads"
takeaways:
  - "Enhanced measurement sends a file_download event when someone clicks a link to a file with a common extension, PDF included. Google's regex covers 29 extensions."
  - "The event carries six parameters: file_extension, file_name, link_classes, link_id, link_text and link_url."
  - "Use GTM only for the gaps: file types outside Google's list, JavaScript buttons with no link, and file URLs longer than the 100 characters link_url keeps."
  - "Never add a GTM trigger for a file type enhanced measurement already covers, or one click is counted twice."
  - "A file_download event records a click on a file link. It does not prove the file finished downloading or was read."
image: "/wp-content/uploads/2026/09/track-PDF-downloads.webp"
imageAlt: "track PDF downloads"
words: 2078
views: 58
kind: "guide"
format: "md"
---

You can track PDF downloads in GA4 without Google Tag Manager for most sites. Enhanced measurement sends a `file_download` event when a visitor clicks a link to a file with a common extension, and PDF is on Google's list. You need GTM only when a download falls outside that rule: an unusual file type, a button that opens the file with JavaScript, or a file URL too long for the default parameter.

So the real question is which method covers your files. Start with that decision below; the rest of the guide shows what the automatic event records, how to switch it on, how to build the GTM fallbacks and how to test both before you trust the numbers.

## Enhanced measurement vs GTM: which one should track PDF downloads?

Start with the table. Find the row that matches how your site serves files, and use the method in the last column.

| How the file is served | Enhanced measurement | GTM needed? | What to use |
|---|---|---|---|
| Plain `<a href="guide.pdf">` link | Yes, sends `file_download` | No | Leave enhanced measurement on |
| Link to `.docx`, `.xlsx`, `.csv`, `.zip` or another listed type | Yes | No | Leave enhanced measurement on |
| Link to a type not on Google's list, such as `.epub` | No | Yes | Just Links trigger with a Click URL regex |
| Button that opens the file with `window.open()` and has no `<a>` | No | Yes | All Elements trigger scoped to the button |
| Link with a file URL longer than 100 characters | Partly, `link_url` is cut | Optional | Custom event that sends the full URL |
| PDF shown inside an embedded viewer | Depends on the viewer | Maybe | Test it; see the viewer section below |

If every file on your site sits in the first two rows, you are done once you have confirmed the event in GA4. Most content sites land there: a whitepaper, a price list and a brochure linked from ordinary anchor tags.

The GTM rows are worth setting up only when they apply. Building a GTM trigger "just in case" for files the automatic event already sees is the most common way to double your download count by accident.

![Comparison of enhanced measurement and GTM for tracking PDF downloads in GA4: setup, file types covered, JavaScript buttons and URL length](/images/infographics/ig-track-pdf-downloads-ga4-1.webp)

## What GA4's file_download event records

Google's [enhanced measurement reference](https://support.google.com/analytics/answer/9216061) describes the event plainly: it fires "when a user clicks a link leading to a file (with a common file extension)". Detection is based on the click and the link's URL, which is why a JavaScript button with no link behind it is invisible to it.

### The extension list

The help page gives the exact regular expression GA4 matches against the end of the link URL:

```text
pdf|xlsx?|docx?|txt|rtf|csv|exe|key|pp(s|t|tx)|7z|pkg|rar|gz|zip|avi|mov|mp4|mpe?g|wmv|midi?|mp3|wav|wma
```

Expanded, that is 29 extensions: pdf, xls, xlsx, doc, docx, txt, rtf, csv, exe, key, pps, ppt, pptx, 7z, pkg, rar, gz, zip, avi, mov, mp4, mpg, mpeg, wmv, mid, midi, mp3, wav and wma. There is no setting in GA4 to add to it. An `.epub`, `.dwg`, `.svg` or `.json` link does not match, so those clicks send nothing.

The list is written in lowercase, and the help page does not say how it treats a link ending in `.PDF`. Older uploads in some content systems keep whatever case the editor used, so include one uppercase link in your test below and see what arrives.

### The six parameters

Each `file_download` event carries these parameters, per the same Google page. The old version of this guide listed four; Google documents six.

| Parameter | What it holds | Example value |
|---|---|---|
| `file_extension` | The matched extension | `pdf` |
| `file_name` | The linked file, taken from the URL | `annual-report.pdf` or its path |
| `link_text` | The visible text of the link | `Download the Annual Report (PDF)` |
| `link_url` | The full link URL, cut at 100 characters | `https://brandella.in/files/annual-report.pdf` |
| `link_id` | The link's `id` attribute, if it has one | `report-download` |
| `link_classes` | The link's `class` attribute, if it has one | `btn btn-primary` |

`link_id` and `link_classes` are handy for telling two links to the same PDF apart, say a header button and an inline text link. Give the important download links an `id` and you can split them in an exploration without any GTM work.

The 100 character limit on `link_url` comes from [Analytics Mania's testing of GA4 file downloads](https://www.analyticsmania.com/post/track-file-downloads-with-google-analytics-4/). It matters for files buried a few folders deep or links carrying long query strings. The file name usually survives; the tail of a long URL does not.

## Turn on and check the automatic event

Enhanced measurement is set per web data stream. To check it, go to **Admin > Data collection and modification > Data streams**, pick your web stream and open **Enhanced measurement**. The gear icon lets you switch individual events on or off, and you need the Editor role or above to change them, according to [Google's setup steps](https://support.google.com/analytics/answer/9216061).

Make sure "File downloads" is on. If someone switched it off to avoid duplicates from an old GTM setup, decide now which method stays. Running both for the same files is the duplicate problem this guide keeps coming back to.

Our guide to [GA4 enhanced measurement](/ga4-enhanced-measurement-explained/) covers the other automatic events on the same screen, including scrolls and outbound clicks, if you want to review them all at once.

## Fill the gaps with Google Tag Manager

Each GTM setup below covers one row of the decision table. Scope every trigger to its own gap and nothing else.

### File types outside Google's list

GTM's [click trigger documentation](https://support.google.com/tagmanager/answer/7679320) describes two click trigger types: All Elements, which listens to clicks on any element, and Just Links, which listens only to `<a>` elements. For a file link, use Just Links, set it to fire on Some Link Clicks and add a condition on Click URL.

The old version of this guide used this condition for ebooks, and it still works as a pattern for any extension you need:

```text
Click URL   matches RegEx (ignore case)   \.epub([?#].*)?$
```

It matches a URL ending in `.epub`, in any letter case, with or without a query string or fragment after it. To cover several types in one trigger, group them: `\.(epub|dwg|svg)([?#].*)?$`. Keep PDF out of that group, because enhanced measurement already reports it.

Two options on Just Links are worth knowing. Wait for Tags holds the link's default action until the tags have fired or a timeout passes, and Check Validation fires the trigger only when the click is a valid action, per Google's click trigger page.

### JavaScript buttons with no link

A button that calls `window.open()` has no `href` for a Click URL condition to read. Use an All Elements trigger instead, scoped to the button's ID or class so it does not fire on every click on the page. Our guide to [tracking button clicks in GA4](/track-button-clicks-ga4/) walks through the same All Elements versus Just Links choice in more depth.

For the file URL itself, create a Custom JavaScript variable that returns the same URL your code is about to open, and pass it to the event tag as a parameter. If you control the page code, pushing the values to the data layer is cleaner:

```js
// Run this in the button's click handler, before window.open()
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'js_file_download',
  file_extension: 'pdf',
  file_name: '/files/price-list-2027.pdf',
  link_url: 'https://www.example.com/files/price-list-2027.pdf',
  link_text: 'Get the price list'
});
```

Then use a Custom Event trigger on `js_file_download` and read the values with Data Layer Variables. Our [GTM data layer guide](/gtm-data-layer-explained/) explains where these pushes go and how variables read them.

If the site uses gtag.js without GTM, send the event straight from the handler with the same parameter names:

```js
gtag('event', 'file_download', {
  file_extension: 'pdf',
  file_name: '/files/price-list-2027.pdf',
  link_url: 'https://www.example.com/files/price-list-2027.pdf',
  link_text: 'Get the price list'
});
```

### File URLs longer than 100 characters

If the full path matters for your reports, send it in a separate custom parameter such as `file_url_full` from a GTM event tag, built the same way as the JavaScript button case. Register it as a custom dimension if you want to see it in reports. Only do this for the links that are actually long, so your normal PDF links stay on the automatic event.

### Build the GA4 event tag

Whichever trigger fired, the tag is the same: a GA4 Event tag with a clear event name and one row per parameter. Name it `file_download` if you want custom and automatic downloads to sit in the same reports, and reuse Google's parameter names from the [GA4 events reference](https://developers.google.com/tag-platform/gtagjs/reference/events) instead of inventing your own. Google's [tag best practices](https://web.dev/articles/tag-best-practices) make the same case for predictable names: the fewer one-off event names you have, the less reporting logic you maintain later.

| Event tag field | Value for a custom file download |
|---|---|
| Event name | `file_download` |
| `file_extension` | From the regex match or a Data Layer Variable |
| `file_name` | Click URL path, or a Data Layer Variable |
| `link_url` | `{{Click URL}}`, or a Data Layer Variable |
| `link_text` | `{{Click Text}}`, or a Data Layer Variable |
| Trigger | The one scoped to your gap, never all file clicks |

For the full tag walkthrough, see our guide to [GA4 custom event setup in Google Tag Manager](/ga4-custom-event-tracking-google-tag-manager/).

## Test before you trust the count

Testing catches most mistakes before they reach a report. Run it after the first setup and after any template or trigger change.

1. Open GTM Preview mode on a page that has a normal PDF link, an uppercase `.PDF` link if your site has one, any unlisted file type you added and any JavaScript download button.
2. Click the plain PDF link. Your custom tags should not fire; this click belongs to enhanced measurement.
3. Click the unlisted file type. Your custom tag should fire once, with the extension and URL you expect.
4. Click the JavaScript button. Your All Elements or Custom Event trigger should fire once, with the file values filled in.
5. Click an ordinary link and an ordinary button. Nothing file related should fire.
6. Check that the events arrive in GA4 with the parameters filled in, including one long URL if you built the long URL fix.

If step 2 shows your custom tag firing, your trigger is too broad and GA4 will count that click twice. Our [GTM Preview mode guide](/gtm-preview-mode-debugging/) has more on reading what fired and why.

![Six step test plan to track PDF downloads in GA4 using GTM Preview mode before publishing](/images/infographics/ig-track-pdf-downloads-ga4-2.webp)

## Limits of download tracking

A PDF opened inside an embedded viewer may never produce a normal link click or file request, depending on how the viewer is built. If clicks inside a custom viewer are not caught, check how its click listeners find the link; most use [Element.closest()](https://developer.mozilla.org/en-US/docs/Web/API/Element/closest) to find the nearest matching element, and a viewer that renders buttons instead of links will not match a link based trigger.

Gated files need the same caution. A `file_download` event tells you someone clicked a file link. It does not tell you the file finished downloading, that the visitor opened it or that they found what they needed inside.

## Mistakes that break download numbers

- Adding a GTM trigger for PDF on top of enhanced measurement. Every PDF click then reports twice, so scope custom triggers to the gaps only.
- Leaving the regex case sensitive. `matches RegEx` without ignore case misses `.EPUB` or `.Epub` links.
- Running an All Elements trigger with no filter. It fires on every click; limit it to the button's ID or class.
- Testing only the easy link. Click the long URL, the odd file type and the JavaScript button, because those are where setups fail.
- Treating clicks as reads. Report downloads as clicks on file links, not as completed downloads.

For the wider list of setup errors, see [common GTM mistakes that break tracking](/common-gtm-mistakes-tracking/).

## FAQ about tracking PDF downloads in GA4

### Do I need Google Tag Manager to track PDF downloads in GA4?

Not for plain links. With enhanced measurement's file download option on, GA4 sends `file_download` when someone clicks a link to a PDF. GTM is for the gaps: unlisted file types, JavaScript buttons and very long URLs.

### Which file types does GA4 track automatically?

The 29 extensions in Google's regex: pdf, xls, xlsx, doc, docx, txt, rtf, csv, exe, key, pps, ppt, pptx, 7z, pkg, rar, gz, zip, avi, mov, mp4, mpg, mpeg, wmv, mid, midi, mp3, wav and wma. You cannot add more inside GA4.

### Why is my file URL cut off in GA4 reports?

The automatic `link_url` parameter keeps only the first 100 characters. Send the full URL in a separate custom parameter from a GTM tag if you need it.

### Why does my download button not show up in GA4?

Enhanced measurement only reacts to clicks on links that point to a file. A button that opens the file through JavaScript has no such link, so it needs an All Elements trigger or a data layer push.
