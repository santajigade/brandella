---
title: "Robots.txt Explained: Syntax, Rule Tester and Examples"
slug: "robots-txt-complete-guide"
date: "2026-08-04T03:29:42"
updated: "2027-01-02T12:50:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "seo"
description: "Robots.txt explained with Google's rules: where the file lives, how * and $ match, which rule wins a conflict, 15 tested URL cases and AI crawler examples."
focusKeyword: "robots.txt"
takeaways:
  - "Robots.txt must sit at the root of each host, protocol and port it controls. A copy in a subfolder is not valid."
  - "Google reads only user-agent, allow, disallow and sitemap. Crawl-delay and other fields are ignored, and anything past 500 KiB is dropped."
  - "When rules clash, the longest matching path wins. If an allow and a disallow are equally long, Google picks the allow."
  - "Disallow stops crawling, not indexing. A blocked URL can still show up without a description, so use noindex or a password instead."
  - "A 4xx robots.txt means no limits at all, while a 5xx or 429 can stop Google crawling your site for hours."
image: "/wp-content/uploads/2026/08/robots.txt.webp"
imageAlt: "robots.txt"
words: 2168
views: 109
format: "md"
kind: "guide"
---

Robots.txt is a plain text file at the root of a website that tells crawlers which URLs they may request. It follows the Robots Exclusion Protocol, published as RFC 9309 in 2022, and Google, Bing and most AI crawlers respect it. One misplaced line can stop crawlers from reaching your whole site, so this page works as a reference: the syntax first, then a rule tester table with 15 worked cases, then what Google does when the file breaks.

Robots.txt controls crawling before a page is fetched. The [meta robots tag](/meta-robots-tags-explained-2/) controls indexing after it is fetched. Keep that difference in mind, because most robots.txt mistakes come from mixing the two up.

## Robots.txt quick reference

Here is a typical file:

```txt
User-agent: *
Disallow: /admin/
Disallow: /cart/
Allow: /admin/public/

Sitemap: https://www.example.com/sitemap.xml
```

Google's [robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) supports exactly four fields. Everything else in the file is ignored by Google.

| Field | What it does | Google support |
|---|---|---|
| `user-agent` | Names the crawler the following rules apply to. `*` means any crawler without a more specific group | Supported |
| `disallow` | Blocks crawling of a path. An empty value blocks nothing | Supported |
| `allow` | Makes an exception inside a broader disallow | Supported |
| `sitemap` | Points to a sitemap. It can go anywhere in the file and applies to all crawlers | Supported |
| `crawl-delay` | Asks for a pause between requests | Not supported by Google |
| Any other field | Host, noindex and similar lines | Not supported by Google |

Field names such as `User-agent` and `Disallow` are not case sensitive. Path values are, so `Disallow: /Admin/` does not block `/admin/`. The file can be up to 500 KiB. Google ignores anything past that point.

If you build the file from code, our guide to a [dynamic robots.txt in PHP](/dynamic-robots-txt-php/) shows how to serve different rules on staging and live.

### Where the file must live

The file has to be in the top-level directory of the host, and its rules apply only to that exact host, protocol and port. A file at `/blog/robots.txt` is not valid and crawlers never read it.

| File location | Does it control this URL? |
|---|---|
| `https://example.com/robots.txt` | `https://example.com/shop/` yes |
| `https://example.com/robots.txt` | `http://example.com/shop/` no, different protocol |
| `https://example.com/robots.txt` | `https://m.example.com/shop/` no, different host |
| `https://example.com/robots.txt` | `https://example.com:8080/shop/` no, different port |
| `https://example.com/blog/robots.txt` | Nothing. A file in a subfolder is not valid |

So if both the HTTP and HTTPS versions of a site answer, or you run subdomains, each one needs its own file.

## Wildcards: how * and $ match

Two characters give you pattern matching. `*` stands for zero or more of any character, and `$` marks the end of the URL. Without `$`, a rule matches any URL that starts with the pattern.

```txt
User-agent: *
Disallow: /*.pdf$
Disallow: /*?sort=
Disallow: /search
```

The first line blocks every URL ending in `.pdf`. The second blocks any URL that contains `?sort=`. The third blocks `/search` and every path that starts with those seven characters.

The spec adds three details that catch people out:

- `/*` is the same as `/`, so `Disallow: /*` blocks the whole site.
- A trailing `*` does nothing. `/private*` behaves like `/private`.
- `$` means the URL ends there, query string included. `/*.php$` matches `/index.php` but not `/index.php?id=1`.

That last point matters for the PDF rule above. A link to `/files/guide.pdf?v=2` slips past `/*.pdf$`.

## Robots.txt rule tester: 15 worked cases

The old version of this page had a small in-page tester. This table does the same job in a form you can scan, and the Python function below it lets you run your own cases. Every result here came from running that function, which follows Google's matching and conflict rules.

| Rules in the group | URL path tested | Result | Why |
|---|---|---|---|
| `Disallow: /admin/` | `/admin/settings` | Blocked | Path starts with `/admin/` |
| `Disallow: /admin/` + `Allow: /admin/public/` | `/admin/public/logo.png` | Allowed | The allow rule is longer |
| `Disallow: /*.pdf$` | `/files/guide.pdf` | Blocked | Ends in `.pdf` |
| `Disallow: /*.pdf$` | `/files/guide.pdf?v=2` | Allowed | The query string means it no longer ends in `.pdf` |
| `Disallow: /*?sort=` | `/shoes?sort=price` | Blocked | Contains `?sort=` |
| `Disallow: /search` | `/search-tips/` | Blocked | Prefix match, no slash to stop it |
| `Disallow: /search/` | `/search-tips/` | Allowed | The trailing slash narrows the rule |
| `Disallow: /Admin/` | `/admin/` | Allowed | Paths are case sensitive |
| `Allow: /folder` + `Disallow: /folder` | `/folder/page` | Allowed | Equal length, so the less restrictive rule wins |
| `Disallow: /` | `/any/page/` | Blocked | Matches every path |
| `Disallow:` (empty) | `/any/page/` | Allowed | An empty disallow blocks nothing |
| `Disallow: /*` | `/` | Blocked | `/*` equals `/` |
| `Disallow: /private*` | `/private-notes` | Blocked | A trailing `*` is ignored, prefix still matches |
| `Disallow: /*.php$` | `/index.php` | Blocked | Ends in `.php` |
| `Disallow: /*.php$` | `/index.php?id=1` | Allowed | Does not end in `.php` |

Rows 6 and 7 are the ones to remember. A rule meant for your search results page, `Disallow: /search`, also blocks a blog post at `/search-tips/`.

Here is the tester. It needs only Python's standard library:

```python
import re

def pattern_to_regex(path):
    """Turn a robots.txt path rule into a regex: * is any run of characters, $ ends the URL."""
    anchored = path.endswith("$")
    if anchored:
        path = path[:-1]
    regex = "".join(".*" if ch == "*" else re.escape(ch) for ch in path)
    return re.compile(regex + ("$" if anchored else ""))

def is_allowed(rules, url_path):
    """rules: list of ("allow" | "disallow", path). Longest match wins; on a tie, allow wins."""
    best = None  # (length, is_allow)
    for kind, path in rules:
        if path == "":
            continue  # an empty Disallow blocks nothing
        if pattern_to_regex(path).match(url_path):
            candidate = (len(path), kind == "allow")
            if best is None or candidate > best:
                best = candidate
    return True if best is None else best[1]

rules = [("disallow", "/admin/"), ("allow", "/admin/public/")]
print(is_allowed(rules, "/admin/public/logo.png"))  # True
print(is_allowed(rules, "/admin/settings"))         # False
```

It tests the rules of one group only. Picking the right group is a separate step, covered next. Python's built-in `urllib.robotparser` is not a good stand-in here: it stops at the first matching rule instead of the longest one, so it can disagree with Google on files that mix allow and disallow.

## Which rule wins when rules conflict

Google resolves clashes with two rules from its spec:

1. The most specific rule wins, meaning the one with the longest matching path.
2. If two rules are equally specific, Google uses the least restrictive one.

With `Allow: /folder` and `Disallow: /folder`, the URL `/folder/page` is allowed. Both rules match and both are the same length, so allow wins. Other crawlers may break ties differently, so avoid writing equal-length pairs when you can.

![Infographic showing the six steps Google uses to decide whether a robots.txt rule blocks a URL, from picking the user-agent group to the longest match rule](/images/infographics/ig-robots-txt-complete-guide-1.webp)

## How user-agent groups work

A group is one or more `User-agent` lines followed by rules. A crawler obeys only one group: the one with the most specific user-agent that matches its name. It falls back to the `*` group only when no group names it.

Three details from the spec change how you write the file:

- Groups for the same crawler merge. If `User-agent: Googlebot` appears twice, Google combines both sets of rules.
- The `*` group is not merged with specific groups. Once Googlebot has its own group, it ignores everything under `*`. Repeat any shared rules inside the specific group.
- Several crawlers can share a group: list the `User-agent` lines one after another, then write the rules once.

```txt
User-agent: *
Disallow: /cart/

User-agent: Googlebot
Disallow: /cart/
Disallow: /internal-search/
```

Without the repeated `Disallow: /cart/` line, Googlebot could crawl the cart, because its own group replaces the `*` group.

### Blocking or allowing AI crawlers

Most AI companies now run their own crawlers. Some collect training data, some fetch pages live when a user asks a question, and some do both. Bots from the same company often have different jobs, so treat each one separately. This file lets Googlebot crawl as normal, blocks OpenAI's training crawler GPTBot, and allows Anthropic's on-demand fetcher Claude-User while blocking its training crawler ClaudeBot:

```txt
User-agent: Googlebot
Allow: /

User-agent: GPTBot
Disallow: /

User-agent: Claude-User
Allow: /

User-agent: ClaudeBot
Disallow: /
```

Whether to block them depends on your goals. Publishers who worry about their content training AI models without payment, or who protect a paywalled business, have good reason to block training crawlers. On the other side, blocking the bots that fetch pages for AI answers can cost you visibility and referral traffic from those tools. We cover bots, firewalls and user-agent names in more depth in our [AI friendly website setup guide](/ai-friendly-website-chatgpt-gemini-claude-perplexity/).

Remember that robots.txt is a request. A bot can choose to ignore it, although major search engines and reputable AI crawlers follow it in practice.

## What robots.txt cannot do

Google's [introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro) says the file exists mainly to stop crawlers overloading your site with requests, and that "it is not a mechanism for keeping a web page out of Google".

A disallowed URL can still be indexed if other pages link to it. It then appears in results without a description, because Google never fetched the page. Worse, if the page carries a `noindex` tag, Google cannot see the tag, because it is not allowed to fetch the page.

| You want to | Use | Not |
|---|---|---|
| Keep a page out of Google results | `noindex` meta tag or [X-Robots-Tag header](/what-is-x-robots-tag-when-to-use-it/), with crawling allowed | Disallow |
| Keep private content private | Password protection | Disallow |
| Reduce crawl load on low value URLs such as filters | Disallow | Noindex |
| Remove a page for good | A 404 or 410 status | Disallow |

Google's [guide to HTTP status codes](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) puts 410 in the same group as 404: both tell Google the content does not exist, and indexed URLs with those codes are removed.

If you are cleaning up pages that are already indexed, our comparison of [noindex, 404 and robots.txt for removing content](/remove-ai-content-google-noindex-404/) walks through the choice.

## How Google reacts when robots.txt fails

The file itself can return errors, and Google treats each case differently. Depending on the error, a broken robots.txt can either lift all limits or stop crawling entirely.

| Status when Google fetches robots.txt | What Google does |
|---|---|
| 2xx success | Reads and applies the file |
| 3xx redirect | Follows at least five redirects, then treats it as a 404. Meta refresh and JavaScript redirects are not followed |
| 4xx except 429 | Acts as if no valid robots.txt exists, so there are no crawl restrictions |
| 429 or 5xx | For the first 12 hours, stops crawling the site while it keeps trying to fetch the file. Then uses the last cached copy for up to 30 days. With no cached copy, it stops crawling |
| 429 or 5xx for about 30 days | If the rest of the site is generally reachable, acts as if there is no robots.txt |
| DNS error, timeout, network error | Usually stops crawling the site until the problem is resolved |

Two practical points follow from this. Do not return 401 or 403 for robots.txt to slow Google down: those count as 4xx, so Google reads them as "no rules". And a server that throws 500 errors on robots.txt can pause crawling of your whole site, even if every other page works.

Google also caches the file, generally for up to 24 hours, and longer if a refresh fails with a 5xx or 429. It can follow a `Cache-Control: max-age` header. A fix you deploy now may take up to a day to be seen. Google corrected this part of its documentation on 2 December 2026, moving 429 in with the 5xx errors. We covered the change in our [robots.txt error handling update](/robots-txt-error-handling-update/).

![Infographic comparing robots.txt fetch results, such as 3xx, 4xx, 5xx, 429 and DNS errors, with what Google does in each case](/images/infographics/ig-robots-txt-complete-guide-2.webp)

## A starter robots.txt for a typical site

Most small sites need very little. This file keeps crawlers out of the admin area, the cart and internal search results, leaves one public admin folder open and lists the sitemap:

```txt
User-agent: *
Disallow: /admin/
Allow: /admin/public/
Disallow: /cart/
Disallow: /search/

Sitemap: https://www.example.com/sitemap.xml
```

`Disallow: /search/` has a trailing slash, so a post at `/search-tips/` stays crawlable. The allow rule works because `/admin/public/` is longer than `/admin/`. The sitemap line can sit anywhere, and it helps every crawler find your URLs.

What the file leaves out matters too. There is no `crawl-delay`, because Google ignores it, and no attempt to hide pages that should not be indexed, because disallow cannot do that. If you have nothing to block, an empty file, or no file at all, is fine: a 404 for robots.txt simply means no restrictions.

## Common robots.txt mistakes

| Mistake | What happens |
|---|---|
| `Disallow: /` left over from staging | Blocks the whole live site for every crawler |
| Blocking CSS or JavaScript folders | Google cannot render the page properly to evaluate it |
| Using disallow to hide indexed pages | They stay indexed, now without a description. Use noindex instead |
| File placed anywhere but the root | Ignored. It must be at the top level of each host |
| Relying on `crawl-delay` for Googlebot | Google does not support the field |
| Rules only in the `*` group after adding a Googlebot group | Googlebot ignores the `*` rules |
| `Disallow: /search` to block site search | Also blocks `/search-tips/` and any other path starting with `/search` |
| `/*.pdf$` to block PDFs | Misses PDF links with a query string |
| Returning 403 for robots.txt | Treated as no robots.txt at all |

Before you deploy a change, run your important URLs through the tester function above, or any syntax checker, against the new file. A quick check catches typos a read-through misses.

## FAQ about robots.txt

### Does robots.txt stop a page being indexed?

No. It only stops crawling. A blocked page can still appear in results without a description if other sites link to it. Use a noindex tag, with crawling allowed, to keep it out.

### Where must the robots.txt file be located?

At the top-level directory of the host, such as `https://www.example.com/robots.txt`. It applies only to that host, protocol and port. A file in a subfolder is not valid.

### Is robots.txt case sensitive?

Path values are, so `Disallow: /Admin/` is different from `Disallow: /admin/`. Field names like `User-agent` and `Disallow` are not.

### Does Google support crawl-delay?

No. Google supports only user-agent, allow, disallow and sitemap, and ignores other fields including crawl-delay.

### What is the maximum size of a robots.txt file?

Google reads up to 500 KiB. Anything after that is ignored.

### How long does Google take to see a robots.txt change?

Google generally caches the file for up to 24 hours. It can be longer if fetching the file fails with a server error or a 429.
