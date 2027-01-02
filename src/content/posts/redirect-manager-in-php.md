---
title: "Redirect Manager in PHP: Build One With MySQL and PDO"
slug: "redirect-manager-in-php"
date: "2026-08-25T12:22:15"
updated: "2027-01-02T12:50:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
description: "Build a redirect manager in PHP with MySQL and PDO: exact and regex rules, 301, 302 and 410 codes, chain flattening, loop checks, CSV import and hit logs."
focusKeyword: "Redirect Manager in PHP"
takeaways:
  - "Let Apache serve real files and send only missing paths to PHP, so the redirect lookup never slows down live pages."
  - "A unique index on source_path keeps lookups fast and stops one old URL mapping to two destinations."
  - "Check exact matches first and regex rules only as a fallback, and store the status code per rule: 301, 302, 307, 308 or 410."
  - "Resolve chains and reject loops when a rule is saved. Googlebot follows up to 10 hops, but one hop is cleaner for everyone."
  - "Log hits with a date, then review rules with no recent hits instead of letting the table only grow."
image: "/wp-content/uploads/2026/08/Redirect-Manager-in-PHP.webp"
imageAlt: "Redirect Manager in PHP"
words: 2149
views: 40
format: "md"
kind: "guide"
---

A redirect manager in PHP stores your old and new URLs in a database table and answers requests for old URLs with the right status code, instead of piling thousands of lines into `.htaccess`. This guide builds one step by step with MySQL and PDO. By the end you have a lookup that handles exact and regex rules, 301, 302 and 410 responses, a save function that flattens chains and blocks loops, a CSV importer for migrations, and hit logging that shows which rules still matter.

Every piece was run on PHP 8.3 against a test database, and the results of those test requests are in step 7. If you only need the theory of which code to use, our comparison of [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/) covers it. This page is about building the thing.

## Why build a redirect manager in PHP instead of using .htaccess

Apache reads an `.htaccess` file from top to bottom on every request, checking each rule until one matches. A few dozen redirect rules barely register. Several thousand, built up over two or three site migrations, add overhead to every page load, including pages that have nothing to do with redirects.

The bigger problem is people. A huge `.htaccess` file is hard to search, risky to edit and almost impossible to hand over. One typo can take the whole site down. A database table can be searched, sorted, imported from a spreadsheet and checked by code before a rule goes live.

That does not mean every site needs one. A few redirects are fine where they are, and a database adds a moving part. Use this table to decide:

| Your situation | Good fit |
|---|---|
| Under a few dozen permanent redirects that rarely change | Plain `.htaccess` or server config |
| A whole host or protocol move, such as HTTP to HTTPS | One server level rule, not a row per URL |
| Hundreds or thousands of old URLs from migrations | A redirect manager in PHP |
| Non developers need to add or change redirects | A redirect manager in PHP with a simple admin form |
| You need to know which old URLs still get visits | A redirect manager in PHP with hit logging |
| Rules change often, such as seasonal campaigns | A redirect manager in PHP, so a 302 can be switched without touching server files |

If two or more of the last four rows describe you, the build below is worth the extra moving part.

Here is what we are building, and the order the pieces run in:

![Infographic showing how the PHP redirect manager answers a request, from Apache serving real files to exact matching, regex fallback, the stored status code and a real 404](/images/infographics/ig-redirect-manager-in-php-1.webp)

The design choice that matters most is in the first box. PHP only runs when the requested file or folder does not exist, so live pages never pay for the lookup.

## Step 1: design the redirects table

One table covers most sites. The columns beyond the old and new path exist to answer questions you will ask later: which rules are temporary, which are regex, and which nobody uses any more.

```sql
CREATE TABLE redirects (
    id              INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    source_path     VARCHAR(500) NOT NULL,
    destination_url VARCHAR(500) NULL,          -- NULL when status_code is 410
    status_code     SMALLINT UNSIGNED NOT NULL DEFAULT 301,
    is_regex        TINYINT(1) NOT NULL DEFAULT 0,
    hit_count       INT UNSIGNED NOT NULL DEFAULT 0,
    last_hit_at     DATETIME NULL,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY idx_source (source_path)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

| Column | Why it is there |
|---|---|
| `source_path` | The old path, such as `/old-guide/`, or a regex pattern. The unique key makes lookups fast and stops one old URL mapping to two destinations |
| `destination_url` | Where to send the visitor. Store pages on your own site as paths starting with `/` so chains can be detected. Empty for a 410 |
| `status_code` | 301, 302, 303, 307, 308 or 410, chosen per rule |
| `is_regex` | Marks pattern rules, which are checked only after exact matches fail |
| `hit_count` and `last_hit_at` | Show whether a rule is still used, and when it was last used |

The unique key does two jobs. It keeps the lookup fast, and it makes the database refuse a second rule for the same old path. [MySQL's guide to how indexes work](https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html) explains why an indexed lookup matters more as a table grows: without the index, every request scans the whole table.

## Step 2: connect with PDO

Use [PDO](https://www.php.net/manual/en/book.pdo.php) with prepared statements. The only input here is the requested path, but it comes from the visitor, so treat it as untrusted. Our guide to [PDO prepared statements](/php-pdo-prepared-statements/) goes deeper on why.

```php
<?php
// db.php: one PDO connection, shared by the front controller and the admin scripts.
function redirect_db(): PDO
{
    static $pdo = null;
    if ($pdo === null) {
        $dsn = getenv('REDIRECT_DSN') ?: 'mysql:host=localhost;dbname=brandella;charset=utf8mb4';
        $pdo = new PDO($dsn, getenv('DB_USER') ?: null, getenv('DB_PASS') ?: null, [
            PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
    }
    return $pdo;
}
```

Keep credentials in environment variables, not in the file. The DSN is also read from the environment, which is how we pointed the same code at a SQLite test database for step 7.

## Step 3: the lookup, exact first and regex second

Not every redirect maps one old URL to one new one. A whole folder of old product pages may need to move to a new folder. Regex rules handle that, but scanning every regex on every request would throw away the speed of the index. So the lookup tries exact matches first and falls back to regex only when they fail.

```php
<?php
// lookup.php: find the rule for a request path. Exact matches first, regex only as a fallback.
const REDIRECT_CODES = [301, 302, 303, 307, 308, 410];

function normalize_path(string $uri): string
{
    $path = parse_url($uri, PHP_URL_PATH) ?: '/';
    return rawurldecode($path);
}

function find_exact(PDO $pdo, string $path): ?array
{
    $stmt = $pdo->prepare('SELECT * FROM redirects WHERE source_path = ? AND is_regex = 0 LIMIT 1');
    foreach ([$path, str_ends_with($path, '/') ? rtrim($path, '/') : $path . '/'] as $candidate) {
        if ($candidate === '') {
            continue;
        }
        $stmt->execute([$candidate]);
        if ($row = $stmt->fetch()) {
            return $row;
        }
    }
    return null;
}

function find_regex(PDO $pdo, string $path): ?array
{
    foreach ($pdo->query('SELECT * FROM redirects WHERE is_regex = 1 ORDER BY id') as $rule) {
        if (@preg_match($rule['source_path'], $path) === 1) {
            if ($rule['destination_url'] !== null) {
                $rule['destination_url'] = preg_replace($rule['source_path'], $rule['destination_url'], $path);
            }
            return $rule;
        }
    }
    return null;
}

function find_redirect(PDO $pdo, string $path): ?array
{
    return find_exact($pdo, $path) ?? find_regex($pdo, $path);
}
```

Three details in the lookup matter:

- `find_exact()` tries the path with and without a trailing slash, so `/old-guide` and `/old-guide/` both match one stored rule.
- Paths are not lowercased. URL paths are case sensitive, and folding case could send a visitor to the wrong page.
- Regex rules run in the order they were added, and the first match wins. Put narrow patterns in before broad ones.

A regex rule is stored with its delimiters, and the destination can use captured groups. `#^/shop/(.+)$#` with destination `/products/$1` sends `/shop/red-shoes` to `/products/red-shoes`.

| Matching strategy | Speed | Best for |
|---|---|---|
| Exact path lookup | Fastest, uses the index directly | Single page moves, most migration rows |
| Exact with trailing slash variant | Two indexed lookups at most | Sites with inconsistent slashes in old links |
| Regex pattern | Slower, checked only as a fallback | Whole folders or URL structure changes |

If two rules could match the same path, the exact rule always wins, because regex rules are only checked once the exact lookup comes back empty.

## Step 4: send the right response

This is the file Apache calls for missing paths. It logs the hit, sends the stored code, keeps the query string, and answers with a real 404 when nothing matches.

```php
<?php
// redirect.php: Apache sends every request for a missing file or folder here.
require __DIR__ . '/db.php';
require __DIR__ . '/lookup.php';

$pdo  = redirect_db();
$path = normalize_path($_SERVER['REQUEST_URI']);
$rule = find_redirect($pdo, $path);

if ($rule && in_array((int) $rule['status_code'], REDIRECT_CODES, true)) {
    $pdo->prepare('UPDATE redirects SET hit_count = hit_count + 1, last_hit_at = CURRENT_TIMESTAMP WHERE id = ?')
        ->execute([$rule['id']]);

    $code = (int) $rule['status_code'];
    if ($code === 410) {
        http_response_code(410);
        echo 'This page has been removed.';
        exit;
    }
    $target = $rule['destination_url'];
    $query  = parse_url($_SERVER['REQUEST_URI'], PHP_URL_QUERY);
    if ($query && !str_contains($target, '?')) {
        $target .= '?' . $query;   // keep UTM tags and other parameters
    }
    header('Location: ' . $target, true, $code);
    exit;
}

http_response_code(404);
echo 'Page not found.';   // or include your theme's 404 template
```

Passing the stored code as the third argument of `header()` means one line handles every redirect type with no extra branching. Google's own [redirects documentation](https://developers.google.com/search/docs/crawling-indexing/301-redirects) shows the same server side approach, a PHP script sending `HTTP/1.1 301 Moved Permanently` with a `Location` header.

The final 404 matters. If this script returned a 200 with a "not found" message, Google could report it as a soft 404, a success response whose content looks like an error. Our guide to [HTTP status codes for SEO](/http-status-codes-for-seo-explained/) explains how each code is read.

### Choosing the status code for each rule

Google's guidance is short: "Use permanent redirects when you're sure that the redirect won't be reverted." A permanent redirect shows the new URL in search results. A temporary one keeps showing the old URL.

| Code | Google treats it as | Store it when |
|---|---|---|
| 301 | Permanent, a strong signal | The page moved for good |
| 308 | Permanent, same as 301 | The page moved for good |
| 302 | Temporary, a weak signal | A seasonal or short term move |
| 303 | Temporary | A temporary move |
| 307 | Temporary, same as 302 | A short term move |
| 410 | The content does not exist, like a 404 | The page is gone and nothing replaces it |

Google's [HTTP status code documentation](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) puts 410 in the same group as 404. Both tell Google the content does not exist, and indexed URLs with either code are removed. Sending a 410 for a page with no replacement is honest. Redirecting it to the home page is not.

![Infographic comparing 301, 308, 302, 307 and 410 status codes, how Google treats each and when to store each one in the redirect manager](/images/infographics/ig-redirect-manager-in-php-2.webp)

## Step 5: route missing paths to PHP

On Apache, four lines in `.htaccess` send every request for a file or folder that does not exist to `redirect.php`. Real pages, images and stylesheets are served as before.

```apache
RewriteEngine On
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule ^ /redirect.php [L]
```

If your site already has a front controller, such as a framework's `index.php`, call `find_redirect()` at the very top of it instead, before any template or heavy code loads. The check has to run first either way.

## Step 6: save rules without chains or loops

A chain forms when one redirect points at a URL that is itself redirected: `/older-guide/` to `/old-guide/` to `/new-guide/`. Googlebot follows up to 10 redirect hops by default, so a short chain still works for Google. But every hop is another request for the visitor, and chains grow quietly with each migration. Catching them when a rule is saved is far easier than untangling them after months live.

`add_redirect()` does two things the old version of this guide did not. It follows the new rule's destination through existing rules, so the rule points straight at the final URL. And it rewrites older rules that pointed at the new rule's source, so they skip the extra hop too. If the path would lead back to itself, it refuses to save.

```php
<?php
// admin.php: save rules safely. Rejects loops and flattens chains before they go live.
require_once __DIR__ . '/lookup.php';

function add_redirect(PDO $pdo, string $source, ?string $destination, int $code = 301, bool $regex = false): string
{
    if (!in_array($code, REDIRECT_CODES, true)) {
        throw new InvalidArgumentException("Unsupported status code $code");
    }
    if ($code === 410) {
        $destination = null;
    } elseif ($destination === null || $destination === '') {
        throw new InvalidArgumentException('A redirect needs a destination');
    }
    if ($regex && @preg_match($source, '') === false) {
        throw new InvalidArgumentException("Invalid regex: $source");
    }

    if ($destination !== null && !$regex && str_starts_with($destination, '/')) {
        // 1. Follow the destination through existing rules so the new rule points at the final URL.
        $seen = [$source];
        $destPath = normalize_path($destination);
        while (($next = find_exact($pdo, $destPath)) && $next['destination_url'] !== null) {
            if (in_array($destPath, $seen, true)) {
                throw new RuntimeException("Existing redirect loop at $destPath");
            }
            $seen[] = $destPath;
            $destination = $next['destination_url'];
            $destPath = normalize_path($destination);
        }
        if (in_array($destPath, $seen, true)) {
            throw new RuntimeException("Redirect loop: $source would lead back to itself");
        }
    }

    $pdo->beginTransaction();
    $stmt = $pdo->prepare('INSERT INTO redirects (source_path, destination_url, status_code, is_regex) VALUES (?, ?, ?, ?)');
    $stmt->execute([$source, $destination, $code, (int) $regex]);

    // 2. Rules that pointed at the old source now skip straight to the new destination.
    $flattened = 0;
    if (!$regex) {
        $update = $pdo->prepare('UPDATE redirects SET destination_url = ?, status_code = CASE WHEN ? = 410 THEN 410 ELSE status_code END WHERE is_regex = 0 AND id <> ? AND destination_url IN (?, ?)');
        $update->execute([$destination, $code, $pdo->lastInsertId(), $source, rtrim($source, '/') . '/']);
        $flattened = $update->rowCount();
    }
    $pdo->commit();
    return $destination === null ? "410 saved for $source" : "Saved $source -> $destination ($flattened older rules flattened)";
}
```

Chain checks only run for destinations that start with `/`, meaning pages on your own site. External destinations are saved as they are. A duplicate source path throws a PDO exception from the unique key, which is what you want: fix the old rule rather than stacking a second one.

### Importing a migration spreadsheet

Site moves usually arrive as a spreadsheet with an old URL column and a new URL column. Save it as CSV with the header `source,destination,code` and run every row through `add_redirect()`, so imported rules get the same loop and chain checks as hand entered ones.

```php
function import_csv(PDO $pdo, string $file): array
{
    $report = [];
    $fh = fopen($file, 'r');
    fgetcsv($fh, null, ',', '"', '');           // skip the header row: source,destination,code
    while (($row = fgetcsv($fh, null, ',', '"', '')) !== false) {
        [$source, $destination, $code] = array_pad($row, 3, '301');
        try {
            $report[] = add_redirect($pdo, trim($source), trim($destination) ?: null, (int) $code);
        } catch (Throwable $e) {
            $report[] = "SKIPPED $source: " . $e->getMessage();
        }
    }
    fclose($fh);
    return $report;
}
```

Bad rows are skipped and reported, not silently dropped. In our test, a row with no destination and code 301 came back as `SKIPPED /bad/: A redirect needs a destination`, while a row with code 410 and no destination saved correctly.

## Step 7: test it before it goes live

We ran the files with PHP 8.3's built-in server, a router that copies the `.htaccess` rules, and a SQLite copy of the table. Then we saved a set of test rules and requested each URL with curl. These are the responses we got:

| Rule saved | Request | Response |
|---|---|---|
| `/old-guide/` to `/new-guide/`, 301 | `/old-guide/` | 301 to `/new-guide/` |
| Same rule | `/old-guide` (no slash) | 301 to `/new-guide/` |
| Same rule | `/old-guide/?utm_source=news` | 301 to `/new-guide/?utm_source=news` |
| `/older-guide/` to `/old-guide/` | `/older-guide/` | 301 straight to `/new-guide/`, one hop |
| `/summer-sale/` to `/sale/`, 302 | `/summer-sale/` | 302 to `/sale/` |
| `/discontinued-product/`, 410 | `/discontinued-product/` | 410 |
| `#^/shop/(.+)$#` to `/products/$1` | `/shop/red-shoes` | 301 to `/products/red-shoes` |
| `/x/` to `/p/`, then `/p/` to `/q/` | `/x/` | 301 to `/q/`, the older rule was flattened |
| `/a/` to `/b/`, then `/b/` to `/a/` | Save attempt | Refused: redirect loop |
| Any rule with code 404 | Save attempt | Refused: unsupported status code |
| No rule | `/nothing-here/` | 404 |
| Real file | `/style.css` | 200, PHP never ran |

You can repeat this on your own server with a loop of curl requests:

```bash
for u in /old-guide/ /older-guide/ /summer-sale/ /discontinued-product/ /nothing-here/; do
  curl -s -o /dev/null -w "$u %{http_code} %{redirect_url}\n" "https://example.com$u"
done
```

For a whole site after a migration, a crawler catches what a list misses. Our [Python script to check broken links](/python-script-to-check-broken-links/) reports every redirect and its final URL.

### When a rule does not fire

If a request that should redirect returns a 404, work through these in order. Is the path really missing on disk? Apache serves a real file or folder before PHP sees the request, so a leftover folder with the old name blocks the rule. Is the stored path exact, including case? `/Old-Guide/` and `/old-guide/` are different rows. Is a regex rule stored without delimiters? `preg_match()` fails on a bare pattern, and the `@` in the lookup hides the warning, so the rule never matches; `add_redirect()` rejects such patterns, but rows inserted by hand skip that check. Finally, is the status code in the allowed list? A row with a code outside `REDIRECT_CODES` is ignored and the visitor gets a 404.

## Step 8: keep the table clean

Some redirects stop getting traffic once old backlinks and bookmarks fade. Because every hit updates `hit_count` and `last_hit_at`, finding them is one query:

```sql
SELECT source_path, destination_url, status_code, hit_count, last_hit_at
FROM redirects
WHERE last_hit_at IS NULL OR last_hit_at < NOW() - INTERVAL 1 YEAR
ORDER BY last_hit_at;
```

Treat the result as a review list, not a delete list. A rule with no hits may still protect a backlink that a crawler has not visited yet, so check before you remove anything that ever carried real traffic. Review quarterly. A smaller table is easier to reason about than one that only grows.

A few more habits keep the system healthy:

- Index `source_path`. Without it, the lookup falls back to a full table scan on every request.
- Keep exact matches ahead of regex. The fast path should stay fast as the table reaches thousands of rows.
- On a high traffic site, put a fast in-memory cache such as [Redis](https://redis.io/docs/latest/) in front of the database check.
- After a large migration, watch the crawl stats in [Search Console](https://search.google.com/search-console/about) to confirm Google is following the new rules.
- Moving a whole site, for example from HTTP to HTTPS, is a different job. Our [HTTP to HTTPS migration runbook](/migrate-from-http-to-https/) covers the server level redirects for that.
