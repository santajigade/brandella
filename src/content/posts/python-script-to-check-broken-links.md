---
title: "Python Script to Check Broken Links: Tested Code and Fixes"
slug: "python-script-to-check-broken-links"
date: "2026-08-25T03:46:25"
updated: "2027-01-02T12:50:00+05:30"
author: "santajigade"
categories: ["development", "python"]
primaryCategory: "development"
description: "A Python script to check broken links with no installs: crawl your site, test every URL, record redirects, read each result and fix the usual false alarms."
focusKeyword: "python script to check broken links"
takeaways:
  - "The script below uses only Python's standard library: it crawls your site, checks every unique link and writes a CSV with problems first."
  - "A 404 or 410 means broken. Treat 403, 429, 5xx and timeouts as unconfirmed until a second check or a browser says otherwise."
  - "A 301 or 308 that ends on a working page is not broken, but updating the link to the final URL removes a hop."
  - "Always set a timeout and your own User-Agent, and catch HTTPError before URLError, or 404s get misreported."
  - "Run it weekly in GitHub Actions. The script exits with code 1 when it finds broken links, so the run fails and flags them."
image: "/wp-content/uploads/2026/08/python-script-to-check-broken-links.webp"
imageAlt: "python script to check broken links"
words: 2111
views: 53
format: "md"
kind: "guide"
---

A Python script to check broken links crawls your site from the home page, collects every link it finds, requests each one and reports the ones that fail. The version on this page needs nothing beyond Python's standard library. This guide is built around the question you will have once it runs: what does each result mean, and which ones are really broken?

Clicking through a 500 page site by hand is not a real option, and it misses far more than it catches. A [JavaScript checker in the browser](/how-to-detect-broken-links-javascript/) works well for one page. A Python script covers the opposite case: the whole site, checked the same way every time.

## Read the results first: what each status means

Most of the work with a link checker is deciding what to trust. A status code alone does not tell you whether a link is broken, so the script gives every link a verdict. Here is what each verdict means and what to do about it.

| Verdict in the report | Status behind it | What it means | What to do |
|---|---|---|---|
| `broken` | 404, 410 or another 4xx | The page does not exist | Fix or remove the link on every page in `found_on` |
| `redirect: update link` | 301 or 308, then a working page | Moved for good | Point the link at `final_url` to save a hop |
| `redirect: temporary` | 302 or 307, then a working page | Moved for now | Usually leave it |
| `redirect loop or too many hops` | 3xx with no end | urllib gave up following | Fix the redirect rules on the target site |
| `blocked: check in a browser` | 401 or 403 | Often a bot block, sometimes a login | Open it in a browser before reporting |
| `temporary: recheck` | 429 or 5xx after one retry | Server busy or failing | Check again later |
| `error: retry later` | Timeout | Server too slow this time | Rerun with a longer timeout |
| `error: check DNS or URL` | Connection refused, unknown host | Domain gone or URL mistyped | Check the URL; a dead domain is broken |
| `soft 404: check the page` | 200 with "not found" in the title | A success code on an error page | Look at the page and fix the status |
| `ok` | 200 with no redirect | Works | Nothing |

The split follows how Google reads these codes. Google's [HTTP status code documentation](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) handles every 4xx except 429 the same way: the content does not exist, indexed URLs are removed and newly found 404s are not processed. A 429 or 5xx is different. It asks crawlers to slow down for a while, and URLs are dropped only if the errors continue. That is why the script treats 429 and 5xx as "recheck", not "broken".

The same document defines a soft 404 as a 2xx response whose content suggests an error, such as an empty page or an error message. The script's soft 404 test is a simple guess, a title containing "not found", so treat it as a prompt to look, not proof. Our guide to [soft 404 errors](/soft-404-errors-explained/) covers the real fixes.

![Infographic listing link check results such as 404, 301, 302, 403, 429 and soft 404, with what to do about each one](/images/infographics/ig-python-script-to-check-broken-links-1.webp)

Internal broken links go to the top of the fix list, because they are entirely yours to fix. External ones matter too: a page full of dead outbound links looks neglected even when your own content is current.

## The complete script

Save this as `check_links.py`. It runs on Python 3.9 or later, with no `pip install`.

```python
"""check_links.py: crawl a site and report broken links. Standard library only (Python 3.9+)."""
import csv
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlparse

USER_AGENT = "BrandellaLinkAudit/2.0 (+https://example.com/bot)"
TIMEOUT = 10          # seconds; without one, a request can hang forever
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")


class LinkParser(HTMLParser):
    """Collect href values from <a> tags and the page <title>."""
    def __init__(self):
        super().__init__()
        self.links, self.title, self._in_title = [], "", False

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href.strip())
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


class RecordRedirects(urllib.request.HTTPRedirectHandler):
    """Follow redirects as usual, but remember each hop and its status code."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None and hasattr(req, "hops"):
            req.hops.append(code)   # the same list travels with every hop
            new.hops = req.hops
        return new


opener = urllib.request.build_opener(RecordRedirects)


def request(url, method):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
    req.hops = []
    return req


def fetch(url):
    """GET a page for crawling: status, final URL, content type, body."""
    with opener.open(request(url, "GET"), timeout=TIMEOUT) as resp:
        return resp.status, resp.url, resp.headers.get_content_type(), resp.read()


def check_once(url):
    """One attempt: HEAD first, GET if the server refuses HEAD."""
    result = {"url": url, "status": None, "final_url": url, "hops": [], "error": ""}
    for method in ("HEAD", "GET"):
        req = request(url, method)
        try:
            with opener.open(req, timeout=TIMEOUT) as resp:
                result.update(status=resp.status, final_url=resp.url)
        except urllib.error.HTTPError as e:      # must come before URLError
            if method == "HEAD" and e.code in (405, 501):
                continue                         # HEAD not allowed: try GET
            result.update(status=e.code, final_url=e.url)
        except urllib.error.URLError as e:
            result["error"] = str(e.reason)
        except OSError as e:                     # includes a timeout while reading
            result["error"] = repr(e)
        result["hops"] = req.hops
        return result


def check(url):
    """Check a URL, with one polite retry for timeouts, 429 and 5xx."""
    result = check_once(url)
    status = result["status"]
    if status is None or status == 429 or status >= 500:
        time.sleep(5)
        result = check_once(url)
    return result


def verdict(r):
    s = r["status"]
    if s is None:
        return "error: retry later" if "timed out" in r["error"] else "error: check DNS or URL"
    if s == 429 or s >= 500:
        return "temporary: recheck"
    if s in (401, 403):
        return "blocked: check in a browser"
    if s >= 400:
        return "broken"
    if s >= 300:
        return "redirect loop or too many hops"   # urllib gave up following
    if r.get("soft_404"):
        return "soft 404: check the page"
    if r["hops"]:
        return "redirect: update link" if r["hops"][0] in (301, 308) else "redirect: temporary"
    return "ok"


def crawl(start, max_pages=500, delay=0.2):
    """Breadth first crawl of one host. Returns {link: set(pages it was found on)}, soft 404 suspects."""
    host = urlparse(start).netloc
    queue, seen_pages = deque([start]), {start}
    found_on, soft_404 = defaultdict(set), []
    while queue and len(seen_pages) <= max_pages:
        page = queue.popleft()
        try:
            status, final, ctype, body = fetch(page)
        except (urllib.error.URLError, OSError):
            continue                    # the check step reports it
        if ctype != "text/html" or urlparse(final).netloc != host:
            continue
        parser = LinkParser()
        parser.feed(body.decode("utf-8", "replace"))
        if status == 200 and "not found" in parser.title.lower():
            soft_404.append(page)
        for href in parser.links:
            if href.lower().startswith(SKIP_SCHEMES) or href.startswith("#"):
                continue
            link = urldefrag(urljoin(final, href)).url
            if urlparse(link).scheme not in ("http", "https"):
                continue
            found_on[link].add(page)
            if urlparse(link).netloc == host and link not in seen_pages:
                seen_pages.add(link)
                queue.append(link)
        time.sleep(delay)
    return found_on, soft_404


def main(start, out="link_report.csv", workers=10):
    found_on, soft_404 = crawl(start)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(check, sorted(found_on)))
    for r in results:
        if r["url"] in soft_404:
            r["soft_404"] = True
    host = urlparse(start).netloc
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["url", "type", "status", "verdict", "final_url", "hops", "found_on", "error"])
        for r in sorted(results, key=lambda r: (verdict(r) == "ok", r["url"])):
            kind = "internal" if urlparse(r["url"]).netloc == host else "external"
            pages = sorted(found_on[r["url"]])
            w.writerow([r["url"], kind, r["status"], verdict(r), r["final_url"],
                        " > ".join(map(str, r["hops"])), " | ".join(pages[:5]), r["error"]])
    bad = [r for r in results if verdict(r) == "broken"]
    print(f"Checked {len(results)} unique links, {len(bad)} broken. Report: {out}")
    return len(bad)


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)   # a failed run flags broken links in CI
```

Run it with your home page as the only argument:

```bash
python3 check_links.py https://example.com/
```

It prints one line, such as `Checked 15 unique links, 4 broken. Report: link_report.csv`, and writes the CSV. Rows with a problem come first. The `found_on` column lists up to five pages where the link appears, so whoever fixes it knows where to look. The same broken URL on ten pages is one row, so the count means unique broken links, not total occurrences.

![Infographic showing the six steps of the Python broken link checker, from crawling HTML pages to writing the CSV report and exit code](/images/infographics/ig-python-script-to-check-broken-links-2.webp)

## What we got when we tested it

We ran the script against a small local test site built with Python's `http.server`. It had one page for every case in the table above, plus a second server on another port standing in for an external site. These are the verdicts the script gave:

| Test link | What the server did | Verdict |
|---|---|---|
| `/missing/`, linked from two pages | 404 | `broken`, one row, both pages in `found_on` |
| `/gone/` | 410 | `broken` |
| `/old/` | 301 to `/ok/` | `redirect: update link`, hops `301` |
| `/temp/` | 302 to `/ok/` | `redirect: temporary`, hops `302` |
| `/chain1/` | 301, 301, then 404 | `broken`, hops `301 > 301`, final URL `/missing/` |
| A pair of URLs redirecting to each other | 301 forever | `redirect loop or too many hops` |
| `/nohead/` | 405 for HEAD, 200 for GET | `ok` after the GET fallback |
| `/error/` | 500 | `temporary: recheck` after one retry |
| `/slow/` | Answers after 4 seconds | `ok` with a 10 second timeout, `error: retry later` with 2 seconds |
| `/bots-blocked/` | 403 only for the default Python-urllib User-Agent | `ok`, because the script sends its own |
| `/soft/` | 200 with the title "Page not found" | `soft 404: check the page` |
| External `/dead` | 404 | `broken`, type `external` |
| `mailto:`, `tel:` and `#section` links | Not requested | Skipped |

The chain row is worth a second look. A link that redirects twice and then lands on a 404 is broken, even though the first response was a 301. A checker that stops at the first status code would call it fine.

## Troubleshooting false alarms and missed links

Most wrong results come from a handful of causes. Each one below shows up in real crawls, and each is handled by a specific line in the script.

### The script hangs on one URL

Python's [urllib HOWTO](https://docs.python.org/3.13/howto/urllib2.html) warns that "by default the socket module has no timeout and can hang". One slow server can stall a whole run. The script passes `timeout=TIMEOUT` to every request, and the `OSError` branch catches a timeout that happens while reading. If a slow but working site keeps showing `error: retry later`, raise `TIMEOUT` rather than marking it broken. A slow response is not a dead link.

### Working pages come back as 403

By default urllib identifies itself as `Python-urllib/x.y`, and some servers block that. In our test, the same URL returned 403 to the default User-Agent and 200 to the script. The HOWTO shows how to send your own header with `urllib.request.Request(url, data, headers)`, which is what `request()` does. Use a name that says who you are. If a site still returns 403 or 401, it may block all automated requests or need a login, so open it in a browser before you report it.

### 404s are reported as connection errors

This is an ordering bug. `HTTPError` is a subclass of `URLError`, raised for HTTP error codes, and the HOWTO is blunt: "except HTTPError must come first", otherwise `except URLError` catches it too. We checked what happens with the wrong order:

```python
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

try:
    urlopen("http://127.0.0.1:8901/missing/", timeout=10)
except URLError as e:
    print("URLError caught it:", repr(e.reason), "| is HTTPError?", isinstance(e, HTTPError))
```

It printed `URLError caught it: 'Not Found' | is HTTPError? True`. The 404 was swallowed by the wrong branch and its `.code` never read. In `check_once()`, the `HTTPError` branch comes first, so a 404 is recorded as a 404 and only real network problems, which carry a `.reason`, land in `URLError`.

### HEAD requests fail but the page works

A HEAD request asks for the headers only, not the page body, which is faster and lighter for both sides when you check thousands of links. Some servers refuse it. The script retries with GET when HEAD returns 405 (method not allowed) or 501 (not implemented). In the test, `/nohead/` returned 405 to HEAD and 200 to GET, and the report showed `ok`.

### Redirects look broken, or broken links look like redirects

urllib follows redirects on its own. The `RecordRedirects` handler adds each hop's code to a list, so the report shows `301 > 301` instead of hiding the chain. A redirect that ends on a working page is not broken. Only update it if it is permanent: Google's [redirects guide](https://developers.google.com/search/docs/crawling-indexing/301-redirects) lists 301 and 308 as permanent and 302, 303 and 307 as temporary.

Loops are the exception. urllib gives up after too many hops and raises an `HTTPError` carrying the last 3xx code, which is why the script has a separate verdict for a 3xx final status. Googlebot follows up to 10 redirect hops by default, so a loop is a dead end for Google as well. If you manage redirects on your own site, our [redirect manager in PHP](/redirect-manager-in-php/) rejects loops and flattens chains when a rule is saved.

### The crawl misses pages or finds too many

The crawler only follows links inside `<a href>` tags on your own host, and only reads pages served as `text/html`. Links added by JavaScript after the page loads are invisible to it, because it reads the raw HTML. Fragments are stripped, so `/page2/#top` and `/page2/` count as one URL, and `mailto:`, `tel:`, `javascript:` and bare `#` links are skipped because there is nothing to request.

On a large site, raise `max_pages` in `crawl()`. To keep the run polite, the crawler pauses `delay` seconds between pages, and the checker uses 10 workers. Ten to twenty workers checks a large site quickly without hammering your server or someone else's hard enough to trigger a block. The script does not read your robots.txt, so run it on sites you own. Pages behind a login need a logged in session, which is outside the scope of a routine audit like this one.

## Fixing what the Python script to check broken links finds

Work through the report in this order, because the first rows cost you the most and are the easiest to fix:

1. Internal links with the verdict `broken`. Open each page in `found_on` and either point the link at the right page or remove it. If the target page was deleted by mistake, restore it. If it moved, add a permanent redirect from the old URL to the closest replacement as well, so old backlinks and bookmarks keep working.
2. Internal links with `redirect: update link`. Each one still works, but sends every visitor and crawler through an extra hop. Replace the link with the `final_url` value. On a site that changed its URL structure, this is often the longest list.
3. `soft 404` pages. These are your own pages answering 200 with an error message. Make them return a real 404 or 410, or give them real content.
4. External links with `broken`. Find the new location of the page if it has one, link to another source if not, or drop the link.
5. Everything marked `blocked`, `temporary` or `error`. Rerun the script a day later. Whatever still fails after a second run and a browser check moves up to step 1 or 4.

Rerun the script after each batch of fixes. The broken count should fall, and any new `redirect` rows tell you a fix pointed at a URL that itself redirects. For what each status code means for indexing, see our guide to [HTTP status codes for SEO](/http-status-codes-for-seo-explained/).

## Which link checking approach fits

A standard library script is not the only option. Pick by how often you check and how much you want to maintain.

| Approach | Setup effort | Speed at scale | Best for |
|---|---|---|---|
| This urllib script | None, standard library only | Fast with the thread pool | Most sites, scheduled checks, CI |
| requests, single threaded | Low, one `pip install` | Slow on large sites | Small sites, quick one off checks |
| requests with `concurrent.futures` | Low | Fast | Teams that already use requests |
| Scrapy | Moderate | Very fast | Recurring, large scale crawling jobs |
| Screaming Frog or a similar desktop tool | None, install and run | Fast | One off audits without writing code |

The thread pool is what makes the script practical. [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html) ships with Python, and `pool.map(check, ...)` runs many checks at once instead of waiting for each one to finish before starting the next. For a broader crawl with rendering and reports, our [Screaming Frog guide](/screaming-frog-seo-spider-beginners-guide/) covers the desktop route.

## Run it every week with GitHub Actions

A one time run catches what is broken today. Content ages, pages move and external sites disappear, so the script is most useful on a schedule.

```yaml
name: Weekly Broken Link Audit
on:
  schedule:
    - cron: "0 7 * * 1"   # every Monday at 07:00 UTC
  workflow_dispatch: {}
jobs:
  run_audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: python check_links.py https://example.com/
```

There is no install step, because the script has no dependencies. When it finds a broken link, it exits with code 1, so the [GitHub Actions](https://docs.github.com/en/actions) run shows as failed in the Actions tab. New broken links get caught within days instead of months, without anyone remembering to run the script. When a run fails, open the log for the summary line, and work through the verdict table at the top of this page for each row.
