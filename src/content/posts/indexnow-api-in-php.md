---
title: "IndexNow API in PHP: Working cURL Code and Response Codes"
slug: "indexnow-api-in-php"
date: "2026-09-01T04:35:04"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
description: "IndexNow API in PHP with working cURL code: the key file, a single GET, batch POSTs of up to 10,000 URLs, publish hooks and what each response code means."
focusKeyword: "IndexNow API in PHP"
takeaways:
  - "IndexNow needs only a key file at your site root and one HTTP request per change: a GET for one URL or a JSON POST for up to 10,000."
  - "A submission to one endpoint such as api.indexnow.org is shared with every participating engine. Google is not on the list."
  - "A 200 only means the URL was received. 202 is normal on the first request while the key is checked, and 403 or 422 point to the key file or the host."
  - "On a 429, wait at least 10 minutes and respect Retry-After. Never resend unchanged URLs or ping the same URL more often than every 5 minutes."
  - "Hook the client into publish, update and delete events, and queue the request so a slow ping never holds up the save."
image: "/wp-content/uploads/2026/09/IndexNow-API-in-PHP.webp"
imageAlt: "IndexNow API in PHP"
words: 2080
views: 45
format: "md"
kind: "guide"
---

To use the IndexNow API in PHP, you host a text file containing your key at the root of your site, then send an HTTP request to an IndexNow endpoint each time a URL is added, updated or deleted. One URL goes as a GET request; up to 10,000 go in one JSON POST. This guide starts with the complete cURL client, then walks through each part, the response codes and when a ping is worth sending.

One thing to know before you build: IndexNow does not reach Google. The [IndexNow FAQ](https://www.indexnow.org/faq) lists Amazonbot, Bing, Naver, Seznam, Yandex and Yep as endpoints, and Google is not among them. For Google you still rely on sitemaps and Search Console.

## The complete IndexNow client in PHP

Here is the whole thing first. It is a single class with no dependencies beyond the cURL extension. It validates the key, sends single URLs by GET, sends batches by POST in chunks of 10,000, refuses URLs from other hosts before they cause a 422, and returns the status code and any `Retry-After` header so your code can react.

```php
<?php
// IndexNowClient.php: submit changed URLs to IndexNow with cURL.
final class IndexNowClient
{
    private const MAX_URLS = 10000;

    public function __construct(
        private string $host,              // e.g. 'brandella.in'
        private string $key,               // 8 to 128 chars: a-z, A-Z, 0-9, dashes
        private ?string $keyLocation = null, // only if the key file is not at the root
        private string $endpoint = 'https://api.indexnow.org/indexnow'
    ) {
        if (!preg_match('/^[a-zA-Z0-9-]{8,128}$/', $key)) {
            throw new InvalidArgumentException('IndexNow key must be 8 to 128 letters, digits or dashes');
        }
    }

    /** One URL: a plain GET request. */
    public function submitOne(string $url): array
    {
        $query = ['url' => $url, 'key' => $this->key];
        if ($this->keyLocation !== null) {
            $query['keyLocation'] = $this->keyLocation;
        }
        return $this->send($this->endpoint . '?' . http_build_query($query));
    }

    /** Many URLs: POST a JSON body, in chunks of up to 10,000. */
    public function submitBatch(array $urls): array
    {
        $errors = $this->validateUrlList($urls);
        if ($errors) {
            return [['status' => 0, 'errors' => $errors]];
        }
        $results = [];
        foreach (array_chunk(array_values(array_unique($urls)), self::MAX_URLS) as $chunk) {
            $body = ['host' => $this->host, 'key' => $this->key, 'urlList' => $chunk];
            if ($this->keyLocation !== null) {
                $body['keyLocation'] = $this->keyLocation;
            }
            $results[] = $this->send($this->endpoint, json_encode($body, JSON_UNESCAPED_SLASHES));
        }
        return $results;
    }

    /** Catch a 422 before it happens: every URL must be on the key file's host. */
    public function validateUrlList(array $urls): array
    {
        $errors = [];
        foreach (array_values($urls) as $i => $url) {
            $host = parse_url($url, PHP_URL_HOST);
            if ($host !== $this->host) {
                $errors[] = "url at index $i (host: $host) does not match the key file host";
            }
        }
        return $errors;
    }

    private function send(string $url, ?string $json = null): array
    {
        $retryAfter = null;
        $ch = curl_init($url);
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => 10,
            CURLOPT_HEADERFUNCTION => function ($ch, $line) use (&$retryAfter) {
                if (stripos($line, 'Retry-After:') === 0) {
                    $retryAfter = trim(substr($line, 12));
                }
                return strlen($line);
            },
        ]);
        if ($json !== null) {
            curl_setopt_array($ch, [
                CURLOPT_POST       => true,
                CURLOPT_POSTFIELDS => $json,
                CURLOPT_HTTPHEADER => ['Content-Type: application/json; charset=utf-8'],
            ]);
        }
        $body   = curl_exec($ch);
        $status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        $error  = curl_error($ch);
        curl_close($ch);

        return ['status' => $status, 'retryAfter' => $retryAfter, 'body' => $body, 'error' => $error];
    }
}
```

Using it takes three lines:

```php
require 'IndexNowClient.php';
$client = new IndexNowClient('brandella.in', getenv('INDEXNOW_KEY'));
$result = $client->submitOne('https://brandella.in/new-post/');
```

We ran this class on PHP 8.3 against a small local server that copies the IndexNow rules. It got 200 for a valid GET, 403 for a wrong key, 429 with the `Retry-After` value passed through, and it split a list of 10,001 URLs into two POSTs with the right content type. Treat that as a check of the PHP, not of any live engine's behaviour.

The rest of this guide explains each piece, starting with the key.

## Step 1: generate and host the key file

The [IndexNow documentation](https://www.indexnow.org/documentation) says a key must be 8 to 128 characters, using only lowercase a to z, uppercase A to Z, digits 0 to 9 and dashes. The constructor above enforces exactly that regex. [PHP's random_bytes()](https://www.php.net/manual/en/function.random-bytes.php) gives you a cryptographically secure key in one line:

```php
function generateIndexNowKey(int $length = 32): string {
    return bin2hex(random_bytes((int) ceil($length / 2)));
}
echo generateIndexNowKey(32);
// -> 1510d26204d2d9799e3b22c60cdb1e90
```

Hex output only uses digits and lowercase letters, so it always passes the format check.

Now host it. The option the documentation strongly recommends is a UTF-8 text file named `{key}.txt` at the root of the host, containing only the key. For the key above that is `https://brandella.in/1510d26204d2d9799e3b22c60cdb1e90.txt`. Search engines crawl this file to confirm that the site really authorised the submission, so a request alone proves nothing.

```php
// Run once, from the project root, with the web root as the target.
$key = generateIndexNowKey(32);
file_put_contents(__DIR__ . "/public/$key.txt", $key);
echo "Store this in INDEXNOW_KEY: $key\n";
```

Before sending a single URL, check that the file is live and holds exactly the key. This catches most 403s before they happen:

```php
$key = getenv('INDEXNOW_KEY');
$served = @file_get_contents("https://brandella.in/$key.txt");
if ($served === false || trim($served) !== $key) {
    exit("Key file missing or wrong. IndexNow would answer 403.\n");
}
echo "Key file OK\n";
```

Run it after every deploy that touches the web root, since a clean rebuild that drops the file is an easy way to lose it.

You can place the file somewhere else on the same host and declare it with `keyLocation`. There is a catch: the location limits the scope. A key file under `/catalog/` only covers URLs that start with `/catalog/`. Subdomains count as separate hosts, the [FAQ](https://www.indexnow.org/faq) notes, and each one needs its own key file.

Generate the key once and keep it in one place, such as an environment variable or a config file outside the web root, not pasted into every script. If you ever rotate it, change the stored value and the hosted file together. Otherwise every submission starts failing with 403.

## Step 2: submit a single URL with GET

The documented format for one URL is `https://<searchengine>/indexnow?url=<url-escaped url>&key=<key>`, plus `&keyLocation=...` when the key file is not at the root. The shortest PHP version needs no library at all:

```php
$url = urlencode('https://brandella.in/new-post/');
$key = '1510d26204d2d9799e3b22c60cdb1e90';
$endpoint = "https://api.indexnow.org/indexnow?url=$url&key=$key";
$response = file_get_contents($endpoint);
```

It works, but it never looks at the status code, and the status code is the only feedback IndexNow gives you. That is why the class uses cURL and `http_build_query()`, which escapes the URL for you and returns the code.

Which endpoint should you use? The FAQ says to submit to one, because participating engines share submitted URLs with all the others. The client defaults to `api.indexnow.org`; `www.bing.com/indexnow` or `yandex.com/indexnow` work the same way, so pick one and stay with it.

These are the endpoints the FAQ lists. Swap any of them into the fourth constructor argument; the request format does not change.

| Endpoint | Run by |
|---|---|
| `https://api.indexnow.org/indexnow` | IndexNow.org (shared endpoint) |
| `https://indexnow.amazonbot.amazon/indexnow` | Amazon (Amazonbot) |
| `https://www.bing.com/indexnow` | Microsoft Bing |
| `https://searchadvisor.naver.com/indexnow` | Naver |
| `https://search.seznam.cz/indexnow` | Seznam |
| `https://yandex.com/indexnow` | Yandex |
| `https://indexnow.yep.com/indexnow` | Yep |

Sending the same URL to several of them gains nothing, since each one passes it on to the rest.

### When the key file cannot sit at the root

Some hosts or frameworks make the web root awkward to write to. Then pass the file's full URL as `keyLocation`, and remember the scope rule: the key only covers URLs under the folder that holds the file.

```php
// Key file at https://brandella.in/catalog/1510d26204d2d9799e3b22c60cdb1e90.txt
$client = new IndexNowClient(
    'brandella.in',
    '1510d26204d2d9799e3b22c60cdb1e90',
    'https://brandella.in/catalog/1510d26204d2d9799e3b22c60cdb1e90.txt'
);
$client->submitOne('https://brandella.in/catalog/red-shoes/'); // covered
$client->submitOne('https://brandella.in/blog/new-post/');     // outside /catalog/, not covered
```

If you can put the file at the root, do. It covers every URL on the host and removes one thing that can go wrong.

## Step 3: submit URLs in bulk with a JSON POST

For more than a few URLs, send one POST to `/indexnow` with `Content-Type: application/json; charset=utf-8` and a body like this:

```json
{
  "host": "brandella.in",
  "key": "1510d26204d2d9799e3b22c60cdb1e90",
  "urlList": [
    "https://brandella.in/new-post/",
    "https://brandella.in/updated-guide/",
    "http://brandella.in/old-page/"
  ]
}
```

Add `"keyLocation"` only when the key file is not at the root. Each POST can carry up to 10,000 URLs, and you may mix `http://` and `https://` URLs in the same list. What you cannot mix is hosts: every URL has to belong to the host the key file proves. `validateUrlList()` checks that before anything goes over the wire:

```php
$client->validateUrlList(['https://brandella.in/a/', 'https://other-site.com/b/']);
// -> ['url at index 1 (host: other-site.com) does not match the key file host']

$results = $client->submitBatch(array_fill(0, 10001, 'https://brandella.in/page/'));
// array_unique() collapses the duplicates to 1 URL, so this sends one small POST
```

Bulk submission fits a migration or a large import, when hundreds of URLs change at once and a loop of GET requests would be that many separate calls. `submitBatch()` chunks the list at 10,000, so one call covers even a big move.

![Seven steps to run the IndexNow API in PHP: generate a key, host the key file, send GET or POST requests, hook into publish events, read status codes and verify in Bing Webmaster Tools](/images/infographics/ig-indexnow-api-in-php-1.webp)

## Step 4: fire the ping when content publishes

A script you run by hand now and then misses the point. The useful version is called by whatever already marks a page as changed: a CMS hook after save, a static site build step, or a worker triggered by your publish endpoint.

On WordPress, the [publish_post action hook](https://developer.wordpress.org/reference/hooks/publish_post/) is the natural place, because it fires when a post goes live and not on every draft save. Queue the URL there instead of calling IndexNow inside the publish request, so a slow or failed ping never holds up the save:

```php
add_action('publish_post', function ($post_id) {
    $url = get_permalink($post_id);
    // Queue it; a cron job sends the batch a minute later.
    file_put_contents(WP_CONTENT_DIR . '/indexnow-queue.txt', $url . PHP_EOL, FILE_APPEND | LOCK_EX);
});
```

Then a small script on a schedule drains the queue with one POST:

```php
// send_queue.php, run every few minutes by cron
$file = '/path/to/wp-content/indexnow-queue.txt';
if (!is_file($file)) exit;
$urls = array_filter(array_map('trim', file($file)));
unlink($file);
$client = new IndexNowClient('brandella.in', getenv('INDEXNOW_KEY'));
foreach ($client->submitBatch($urls) as $r) {
    error_log('IndexNow ' . $r['status'] . ' for ' . count($urls) . ' URLs');
}
```

Our guide to [PHP cron jobs](/php-cron-jobs/) covers scheduling that script reliably. If your site builds its URL list for a sitemap, the same list feeds IndexNow; see the [XML sitemap generator in PHP](/build-xml-sitemap-generator-php/) and, for clean URLs in the first place, [SEO friendly URLs in PHP](/generate-seo-friendly-urls-php/).

You may not need custom code at all. According to the FAQ, Cloudflare has a native integration, and WordPress, Shopify, Wix, Drupal, Joomla and others support IndexNow. Custom PHP makes sense on hand built sites, or when you want control over what gets sent and when.

Static sites can do the same at deploy time. Brandella Journal is a static site, and its deploy workflow pings api.indexnow.org with every new or changed post after each upload, with the key file sitting at the site root. The idea carries over to any build: work out which URLs changed in this deploy, and send only those in one POST.

Deletions and redirects count too. The FAQ asks you to submit URLs that now redirect or return 404 or 410, so hook your delete and unpublish events as well as publish.

For values that change constantly, such as review counts, [Bing's webmaster blog](https://blogs.bing.com/webmaster/September-2024/IndexNow-When-and-How-Websites-Should-Notify-Search-Engines) suggests an incremental pattern: notify at each change from 1 to 20, then every 5th change from 20 to 100, then every 10th from 100 to 1,000, instead of pinging for every tiny update.

## IndexNow response codes and how to handle each

Treating every response as "worked" or "failed" throws away the information that tells you whether the problem is the key file, the URL or the pace. These are the codes in the [documentation](https://www.indexnow.org/documentation), with the FAQ's guidance on timing added.

| Code | What IndexNow means | Likely cause in a PHP setup | What your script should do |
|---|---|---|---|
| 200 OK | URL submitted | Nothing wrong | Log it. It means received, not crawled or indexed |
| 202 Accepted | Received, key validation pending | First request with a new key | Expected on the first request while the key is verified. Nothing to fix |
| 400 Bad request | Invalid format | Broken JSON, missing `host` or `urlList`, unescaped URL in a GET | Fix the request. Do not resend it unchanged |
| 403 Forbidden | Key not valid | Key file missing, at the wrong path, or its content differs from the key | Open `https://yourhost/{key}.txt` in a browser and compare. Stop sending until fixed |
| 422 Unprocessable Entity | URLs do not belong to the host, or the key does not match the schema | URL from another domain or subdomain, or a key with characters outside a to z, A to Z, 0 to 9 and dashes | Run `validateUrlList()` and the key regex, then resend only valid URLs |
| 429 Too Many Requests | Potential spam | Pinging the same URLs too often, resubmitting unchanged pages | Wait at least 10 minutes, longer if `Retry-After` says so |
| 0 (from cURL) | No HTTP response at all | DNS, TLS or timeout on your server | Read `$result['error']` and retry later |

The last row is not an IndexNow code. It is what `curl_getinfo()` returns when the request never reached a server, and it is worth handling separately so a network blip is not logged as a key problem.

A 429 is a rate limit, not a rejection. A script that treats it like a 403 and keeps sending at the same pace makes the limit worse. The FAQ says rate limits are not public, so the safe rule is to honour `Retry-After` and otherwise wait at least 10 minutes, unless the URL has changed significantly since. In code:

```php
$r = $client->submitOne($url);
switch (true) {
    case in_array($r['status'], [200, 202], true):
        break; // received
    case $r['status'] === 429:
        $wait = is_numeric($r['retryAfter']) ? max(600, (int) $r['retryAfter']) : 600;
        requeue($url, time() + $wait); // your own queue function
        break;
    case in_array($r['status'], [403, 422], true):
        alertAdmin("IndexNow {$r['status']}: check key file and host"); // config problem, do not retry
        break;
    case $r['status'] === 400:
        error_log('IndexNow 400: malformed request for ' . $url);
        break;
    default:
        requeue($url, time() + 600); // network error or unexpected code
}
```

![What each IndexNow response code means for a PHP script, from 200 OK to 429 Too Many Requests](/images/infographics/ig-indexnow-api-in-php-2.webp)

## Confirming that it works

A 200 only tells you the request arrived. To see what the engines did with it, use Bing. Its [IndexNow get started page](https://www.bing.com/indexnow/getstarted) lists four steps: generate an API key, host the key, submit URLs, and verify in Bing Webmaster Tools. Our [Bing Webmaster Tools guide](/bing-webmaster-tools-complete-guide/) shows where that report sits.

Keep expectations honest. The FAQ says submitting does not guarantee crawling or indexing. IndexNow tells engines something changed; whether they crawl and index the page is still up to them. And as covered in [whether IndexNow can help Google index faster](/indexnow-explained-can-it-help-google-index-faster/), Google is not a participating engine.

## Common mistakes with the IndexNow API in PHP

- Expecting Google to react. It is not on the endpoint list. Use sitemaps and Search Console for Google.
- Key file at the wrong path or with extra content. It belongs at the root, named `{key}.txt`, containing only the key.
- URLs from another host in the list. The result is a 422, not a silent skip. Subdomains are separate hosts.
- Ignoring the status code. A 403 and a 422 point to different problems and need different fixes.
- Pinging inside the publish request. Queue it so a slow IndexNow response never blocks the save.
- The key copied into every script. Keep it in one place, so a rotation does not mean hunting down copies.
- Resubmitting the whole site on a schedule. That is what sitemaps are for, and it invites 429s.

None of this replaces a sitemap or good internal linking. IndexNow speeds up discovery on top of those basics; it does not stand in for them. If you run a large site, keep your sitemap `lastmod` values accurate too; our [PHP sitemap index generator](/php-sitemap-index-generator/) guide covers that side.

## When to ping and when not to

The [FAQ](https://www.indexnow.org/faq) is specific about what deserves a submission. This table turns it into rules your hook can follow.

| Situation | Ping? | Why |
|---|---|---|
| New page published | Yes | Content added |
| Existing page meaningfully updated | Yes | Content updated |
| Page deleted, now 404 or 410 | Yes | Deletions should be submitted |
| URL now redirects elsewhere | Yes | Submit redirected URLs too |
| Same URL changed again within 5 minutes | Wait | Leave at least 5 minutes between updates of one URL |
| Page unchanged, you just want a recrawl | No | Do not resubmit unchanged URLs |
| Old edits from months ago never sent | No | Do not submit past changes retroactively |
| Whole site, on a schedule | No | Use sitemaps with accurate lastmod instead |
| Whole site after a migration or redesign | Yes, in batches | The one case where bulk submission is expected |
| Just received a 429 | Wait | At least 10 minutes, or what Retry-After says |
