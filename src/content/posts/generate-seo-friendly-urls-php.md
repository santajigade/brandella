---
title: "SEO-Friendly URLs in PHP: Generate Clean Slugs Automatically"
slug: "generate-seo-friendly-urls-php"
date: "2026-08-02T09:06:33"
updated: "2026-12-07T08:52:26+05:30"
author: "santajigade"
categories: ["on-page-seo", "seo"]
primaryCategory: "seo"
tags: ["SEO-friendly URLs", "PHP", "URL slug", "htaccess", "301 redirect"]
description: "Generate SEO-friendly URLs in PHP with tested code: a slugify function, unique slugs in MySQL, Apache and Nginx rewrites, and 301s when slugs change."
focusKeyword: "SEO-friendly URLs"
takeaways:
  - "A PHP slugify function transliterates the title, lowercases it, swaps other characters for hyphens and trims the ends, with no library needed."
  - "Use the intl Transliterator where you can: in our test, glibc iconv turned Russian words into question marks that then vanished."
  - "Check the database for an existing slug, add -2 or -3, and back it with a UNIQUE index so two requests can't save the same one."
  - "An Apache or Nginx rewrite rule has to route /blog/slug/ to PHP, and unknown slugs should return a real 404."
  - "When a slug changes, store the old one and send a 301, which Google treats as a sign the new URL should be canonical."
image: "/wp-content/uploads/2026/08/SEO-friendly-URLs.webp"
imageAlt: "SEO-friendly URLs"
words: 2564
views: 13103
kind: "guide"
format: "md"
---

To generate SEO-friendly URLs in PHP, turn each title into a slug: transliterate it to plain ASCII, lowercase it, replace everything that isn't a letter or digit with a hyphen, and trim the ends. Then make the slug unique in your database and add a rewrite rule so `/blog/your-slug/` reaches your PHP script.

This guide gives you working code for each of those steps. We ran every PHP example on PHP 8.3 before publishing, and the outputs shown are from that test run.

If you want the writing side of URLs and titles, read our guide to [SEO-friendly blog posts](/how-to-write-seo-friendly-blog/). This page covers the code.

## What makes a URL SEO-friendly?

Google's [URL structure best practices](https://developers.google.com/search/docs/crawling-indexing/url-structure) spell out what a crawlable, readable URL looks like. The points that matter for a slug generator are these:

- Use readable words, not long ID numbers. Google prefers `example.com/wiki/Aviation` to a URL made of IDs.
- Separate words with hyphens, not underscores. Google says underscores are commonly used by programming languages to join names, such as `format_date`.
- Pick one case. Google treats URLs as case sensitive, so `/APPLE` and `/apple` are different URLs to it.
- Use your audience's language. Non-ASCII characters should be percent encoded in links, so `gemüse` becomes `gem%C3%BCse`.
- Drop parameters that don't change the content, and avoid session IDs in URLs where you can.

Google edited the hyphens section of that page in October 2026. [Search Engine Roundtable reported](https://seroundtable.com/google-hyphens-in-urls-doc-42346.html) on 21 October 2026 that the new wording says "hyphens clearly signal a word boundary", and that the overall advice did not change.

Here is what that looks like in practice:

| URL | Problem | Better version |
|---|---|---|
| `/post.php?id=4821` | An ID says nothing to users or search engines | `/blog/seo-friendly-urls-php/` |
| `/blog/SEO_Friendly_URLs` | Underscores and mixed case | `/blog/seo-friendly-urls/` |
| `/blog/10%20Content%20Writing%20Mistakes!` | Spaces and punctuation get encoded | `/blog/10-content-writing-mistakes/` |
| `/blog/seo-tips?sessionid=8f3a` | Session ID creates duplicate URLs | `/blog/seo-tips/` |
| `/blog/#seo-tips` | Google generally doesn't support fragments for changing content | `/blog/seo-tips/` |

A clean slug also helps you. `/blog/seo-friendly-urls-php` makes sense in your code, sitemap and analytics reports, while `/post/4821` needs a database lookup before anyone knows what it is. For how URL shape matters to AI search, see our post on [URL structure for AI SEO](/url-structure-for-ai-seo/).

![Seven steps that turn a page title into an SEO-friendly URL in PHP, from transliteration to 301 redirects](/images/infographics/ig-generate-seo-friendly-urls-php-1.webp)

## Step 1: Write a slugify function in PHP

This function does the whole conversion in one pass. It uses the intl extension's [transliterator_transliterate()](https://www.php.net/manual/en/transliterator.transliterate.php) when it's installed, and falls back to [iconv()](https://www.php.net/manual/en/function.iconv.php) when it isn't.

```php
<?php
declare(strict_types=1);

function slugify(string $text, string $separator = '-', int $maxLength = 60): string
{
    // 1. Turn accented and non-Latin letters into plain ASCII
    if (function_exists('transliterator_transliterate')) {
        $ascii = transliterator_transliterate('Any-Latin; Latin-ASCII; Lower()', $text);
    } else {
        $ascii = iconv('UTF-8', 'ASCII//TRANSLIT//IGNORE', $text);
    }
    $text = ($ascii === false) ? $text : $ascii;

    // 2. Lowercase and drop apostrophes, so "Don't" becomes "dont"
    $text = strtolower($text);
    $text = str_replace(["'", '"', '`'], '', $text);

    // 3. Replace every run of other characters with one separator
    $text = preg_replace('/[^a-z0-9]+/', $separator, $text);
    $text = trim($text, $separator);

    // 4. Cut long slugs at a word boundary
    if (strlen($text) > $maxLength) {
        $text = substr($text, 0, $maxLength);
        $cut = strrpos($text, $separator);
        if ($cut !== false) {
            $text = substr($text, 0, $cut);
        }
    }

    return $text;
}

echo slugify('10 Content Writing Mistakes That Reduce Rankings!');
// 10-content-writing-mistakes-that-reduce-rankings
```

Why it's written this way:

- The regex already collapses repeats. `[^a-z0-9]+` matches a whole run, so `"Hello   World!!"` becomes `hello-world` with no second clean-up pass.
- Apostrophes are removed first. Without that line, "Don't" turns into `don-t`.
- The length cap cuts at a hyphen. A 60 character limit never leaves half a word at the end.
- The `false` check matters. Both transliteration functions return `false` on failure, so the code keeps the original text instead of passing `false` on.

### What the function returns

These are real outputs from our test run, using the intl path:

| Title | slugify() output |
|---|---|
| 10 Content Writing Mistakes That Reduce Rankings! | `10-content-writing-mistakes-that-reduce-rankings` |
| Café Crème: Déjà Vu in São Paulo | `cafe-creme-deja-vu-in-sao-paulo` |
| Don't Use Underscores_In URLs | `dont-use-underscores-in-urls` |
| Größe & Straße 2026 | `grosse-strasse-2026` |
| Москва и Санкт-Петербург | `moskva-i-sankt-peterburg` |
| C++ vs C# in 2026? | `c-vs-c-in-2026` |
| `!!!` | empty string (handled in Step 3) |

Note the C++ row. Symbols that carry meaning disappear, so check slugs for titles like that by hand.

![Real slugify output from a PHP 8.3 test, showing titles with accents, apostrophes and symbols turned into clean slugs](/images/infographics/ig-generate-seo-friendly-urls-php-2.webp)

### Test the function before you trust it

Slug bugs are quiet. A broken regex still returns a string, and you only notice when a URL looks wrong in search results. Keep a small test file next to the function and run it after every change:

```php
<?php
// test-slugify.php: run with "php test-slugify.php" after every change
require __DIR__ . '/slugify.php';

$cases = [
    '10 Content Writing Mistakes That Reduce Rankings!' => '10-content-writing-mistakes-that-reduce-rankings',
    'Café Crème: Déjà Vu in São Paulo'                  => 'cafe-creme-deja-vu-in-sao-paulo',
    "Don't Use Underscores_In URLs"                      => 'dont-use-underscores-in-urls',
    '  ---Hello   World---  '                           => 'hello-world',
    '!!!'                                               => '',
];

$failed = 0;
foreach ($cases as $input => $expected) {
    $actual = slugify($input);
    if ($actual !== $expected) {
        $failed++;
        echo "FAIL: '$input' gave '$actual', expected '$expected'\n";
    }
}

echo $failed === 0 ? "All slug tests passed\n" : "$failed test(s) failed\n";
exit($failed === 0 ? 0 : 1);
```

It exits with code 1 when a case fails, so you can also run it in a deploy script. Add a row every time you meet a title that came out badly, such as one with symbols like C++ or a language you haven't tested.

## Step 2: Choose how to transliterate

Transliteration is where most slug functions go wrong. You have three practical options.

| Method | Needs | Handles | Watch out for |
|---|---|---|---|
| `transliterator_transliterate()` | intl extension | Accented Latin, Cyrillic, Greek and other scripts | Not installed on every shared host |
| `iconv('UTF-8', 'ASCII//TRANSLIT//IGNORE', ...)` | iconv extension | Most accented Latin letters | Behaviour depends on the system iconv |
| `cocur/slugify` (Composer) | mbstring | Rules for many languages, framework bridges | An extra dependency to maintain |

### intl Transliterator

The [PHP manual](https://www.php.net/manual/en/transliterator.transliterate.php) lists the function under the intl extension. A user note on that page shows the rule `Any-Latin; Latin-ASCII; Lower()` turning "Übérmensch på høyeste nivå! И я люблю PHP!" into "ubermensch pa hoyeste niva! i a lublu php!". That's the rule our function uses.

### iconv and its limits

The [iconv manual](https://www.php.net/manual/en/function.iconv.php) says `//TRANSLIT` approximates characters the target encoding can't hold and `//IGNORE` discards them. It also warns that support for these suffixes "depend[s] on the system's iconv implementation", and that the function returns `false` on failure.

We saw that in our test. On a server with glibc iconv, `Café Größe Москва` became `Cafe Grosse ??????`. The Latin letters worked, but the Russian word turned into question marks, which the slug regex then removes. If your titles use non-Latin scripts, install intl.

A user note on the same manual page also reports that `ASCII//TRANSLIT` replaces every non-ASCII character with `?` when the `LC_CTYPE` locale is C or POSIX. If you rely on iconv, set a UTF-8 locale with `setlocale(LC_CTYPE, 'en_US.UTF-8');` and test on the real server.

### A library: cocur/slugify

If you already use Composer, the cocur/slugify README shows this setup:

```php
<?php
// composer require cocur/slugify
use Cocur\Slugify\Slugify;

$slugify = new Slugify();
echo $slugify->slugify('Hello World!');      // hello-world
echo $slugify->slugify('Hello World!', '_'); // hello_world
```

The library has transliteration rules for many languages, including Arabic, German, Turkish, Russian, Chinese and Korean. Rule order matters: by default German turns `ä` into `ae`, and after `activateRuleSet('turkish')` it becomes `a`. The README lists bridges for Symfony, Laravel, Twig and other frameworks.

If you're on Laravel, you don't need it. The Laravel docs show `Str::slug('Laravel 5 Framework', '-')` returning `laravel-5-framework`.

### Keeping non-English words in the URL

Google says to use your audience's language in URLs. If your readers search in German or Hindi, you can keep letters as they are and percent encode the link:

```php
<?php
function slugifyUnicode(string $text, string $separator = '-'): string
{
    $text = mb_strtolower($text, 'UTF-8');
    $text = preg_replace('/[^\p{L}\p{N}]+/u', $separator, $text);

    return trim($text, $separator);
}

echo slugifyUnicode('Gemüse kaufen in München'); // gemüse-kaufen-in-münchen
echo rawurlencode(slugifyUnicode('Gemüse kaufen')); // gem%C3%BCse-kaufen
```

If you do this, the router pattern in Step 5 has to accept Unicode letters too.

## Step 3: Make every slug unique in the database

Two posts with the same title produce the same slug. This code checks the `posts` table and adds `-2`, `-3` and so on until it finds a free one. Both functions use prepared statements; our guide to [PHP PDO prepared statements](/php-pdo-prepared-statements/) explains why.

```php
<?php
function slugExists(PDO $pdo, string $slug, ?int $excludeId = null): bool
{
    $sql    = 'SELECT COUNT(*) FROM posts WHERE slug = :slug';
    $params = ['slug' => $slug];

    if ($excludeId !== null) {
        $sql .= ' AND id != :id';
        $params['id'] = $excludeId;
    }

    $stmt = $pdo->prepare($sql);
    $stmt->execute($params);

    return (int) $stmt->fetchColumn() > 0;
}

function generateUniqueSlug(PDO $pdo, string $title, ?int $excludeId = null): string
{
    $baseSlug = slugify($title);
    if ($baseSlug === '') {
        $baseSlug = 'post'; // a title like "!!!" leaves nothing to use
    }

    $slug    = $baseSlug;
    $counter = 2;

    while (slugExists($pdo, $slug, $excludeId)) {
        $slug = $baseSlug . '-' . $counter;
        $counter++;
    }

    return $slug;
}
```

`$excludeId` matters when you edit a post. Without it, the post finds its own slug and moves to `-2` for no reason. In our test, three posts titled "Hello World", "Hello World!" and "hello world" got `hello-world`, `hello-world-2` and `hello-world-3`.

### Generate the slug once, when the post is saved

Store the slug in the database and treat it as part of the post. Don't build it from the title on every page view. If you did, fixing a typo in a title would quietly change the URL, and every link to the old one would break.

So the rule is simple: create the slug when the post is first saved, and change it only on purpose, through the `changeSlug()` function in Step 6. Editors can then correct titles freely without touching the URL.

### Add a UNIQUE index

The check above has a gap. Two requests can check the same slug at the same moment and both see it as free. Let the database be the final judge:

```sql
CREATE TABLE posts (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    title      VARCHAR(255) NOT NULL,
    slug       VARCHAR(80)  NOT NULL,
    body       TEXT,
    created_at DATETIME     NOT NULL,
    UNIQUE KEY uniq_slug (slug)
);

CREATE TABLE slug_redirects (
    old_slug VARCHAR(80) PRIMARY KEY,
    post_id  INT NOT NULL
);
```

Then catch the duplicate key error and try again. PDO reports it with SQLSTATE `23000`:

```php
<?php
function createPost(PDO $pdo, string $title): string
{
    for ($try = 0; $try < 3; $try++) {
        $slug = generateUniqueSlug($pdo, $title);
        try {
            $stmt = $pdo->prepare(
                'INSERT INTO posts (title, slug, created_at) VALUES (:title, :slug, NOW())'
            );
            $stmt->execute(['title' => $title, 'slug' => $slug]);

            return $slug;
        } catch (PDOException $e) {
            // 23000 = integrity constraint violation: another request took the slug first
            if ($e->getCode() !== '23000') {
                throw $e;
            }
        }
    }

    throw new RuntimeException('Could not save a unique slug');
}
```

This needs PDO in exception mode (`PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`). Validate the title before you save it.

### Backfill slugs for existing posts

If your site already has posts that open at `post.php?id=4821`, you don't need to add slugs by hand. This one-off script finds every post without a slug and gives it a unique one:

```php
<?php
// backfill-slugs.php: give every old post without a slug a unique one
require __DIR__ . '/config.php';   // creates $pdo
require __DIR__ . '/slugify.php';  // slugify(), slugExists(), generateUniqueSlug()

$rows   = $pdo->query("SELECT id, title FROM posts WHERE slug IS NULL OR slug = '' ORDER BY id")
              ->fetchAll(PDO::FETCH_ASSOC);
$update = $pdo->prepare('UPDATE posts SET slug = :slug WHERE id = :id');

foreach ($rows as $row) {
    $slug = generateUniqueSlug($pdo, $row['title'], (int) $row['id']);
    $update->execute(['slug' => $slug, 'id' => $row['id']]);
    echo $row['id'] . ' => ' . $slug . "\n";
}
```

Run it once from the command line and read the printed list before you switch on the new URLs. In our test, a second "Hello World" post got `hello-world-2` because the first already owned `hello-world`, and "Größe 2026" became `grosse-2026`.

After the backfill, the old `post.php?id=` addresses still work, so each post now opens at two addresses. Send each of them a 301 to the matching `/blog/slug/` URL, using the same redirect code as in Step 6. That way, links people already shared keep working and point to one address.

## Step 4: Optional clean-ups

### Remove stop words

Dropping words like "the" and "and" gives a shorter slug. It's optional, and the function below never returns an empty slug:

```php
<?php
function removeStopWords(string $slug, array $stopWords = ['a', 'an', 'and', 'the', 'of', 'to', 'in', 'for', 'on', 'with']): string
{
    $words = explode('-', $slug);
    $kept  = array_filter($words, fn ($w) => !in_array($w, $stopWords, true));

    return $kept ? implode('-', $kept) : $slug;
}

echo removeStopWords(slugify('The Complete Guide to SEO-Friendly URLs in PHP'));
// complete-guide-seo-friendly-urls-php
```

Read the result before you use it. Removing "to" from "how to" titles sometimes changes the meaning.

### Keep slugs short

Google's guide asks for simple, descriptive URLs and doesn't give a word limit. A slug of a few keywords is easy to read in search results and easy to share. The `$maxLength` argument in `slugify()` stops a 15 word title from becoming a 15 word URL. In our test, a long title was cut to `how-to-automatically-generate-seo-friendly-urls-in-php-with`.

## Step 5: Route SEO-friendly URLs to PHP with Apache or Nginx

Generating the slug is only half the job. The server has to send `/blog/your-slug/` to the script that shows the post.

### Apache (.htaccess)

```apache
RewriteEngine On
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule ^blog/([a-z0-9-]+)/?$ blog-post.php?slug=$1 [L,QSA]
```

The [Apache flags documentation](https://httpd.apache.org/docs/2.4/rewrite/flags.html) explains the two flags. `L` stops processing further rules once this one matches. `QSA` keeps the visitor's query string, so `/blog/seo-tips/?ref=mail` still passes `ref=mail` to PHP. The two `RewriteCond` lines skip real files and folders, so your images and CSS still load.

### Nginx

```nginx
location /blog/ {
    rewrite ^/blog/([a-z0-9-]+)/?$ /blog-post.php?slug=$1 last;
}
```

Nginx's config pitfalls page recommends `try_files` for front controllers instead of `if` checks. Its example is `try_files $uri $uri/ /index.php?q=$uri&$args;`. If you route every request through one `index.php`, use that pattern with the front controller below.

### The PHP side: look up the slug

```php
<?php
declare(strict_types=1);
// blog-post.php: show one post by its slug
require __DIR__ . '/config.php'; // creates $pdo

$slug = $_GET['slug'] ?? '';

// Only accept slugs our own function could have made
if (!preg_match('/^[a-z0-9]+(?:-[a-z0-9]+)*$/', $slug)) {
    http_response_code(404);
    exit('Page not found');
}

$stmt = $pdo->prepare('SELECT id, title, body FROM posts WHERE slug = :slug');
$stmt->execute(['slug' => $slug]);
$post = $stmt->fetch(PDO::FETCH_ASSOC);

if (!$post) {
    // Old slug? Send a permanent redirect to the current URL
    $stmt = $pdo->prepare(
        'SELECT p.slug FROM slug_redirects r JOIN posts p ON p.id = r.post_id WHERE r.old_slug = :slug'
    );
    $stmt->execute(['slug' => $slug]);
    $newSlug = $stmt->fetchColumn();

    if ($newSlug !== false) {
        header('Location: /blog/' . $newSlug . '/', true, 301);
        exit;
    }

    http_response_code(404);
    exit('Page not found');
}

echo '<h1>' . htmlspecialchars($post['title'], ENT_QUOTES, 'UTF-8') . '</h1>';
```

A missing post returns a real 404, not a 200 page that says "not found". The title is escaped before output. Our guide to [dynamic meta tags in PHP](/dynamic-meta-tags-php/) covers the title tag and description for the same page.

### Pick one form: with or without the trailing slash

Both rules above accept `/blog/your-slug` and `/blog/your-slug/`, so one post answers at two URLs. Choose one form, use it in every internal link and sitemap, and redirect the other. These lines send the version without a slash to the version with one:

```php
<?php
// Put this at the top of blog-post.php, after the slug check
$path = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/';

if (substr($path, -1) !== '/') {
    $query = $_SERVER['QUERY_STRING'] ?? '';
    header('Location: ' . $path . '/' . ($query !== '' ? '?' . $query : ''), true, 301);
    exit;
}
```

Behind Apache with the `.htaccess` rule above, `REQUEST_URI` still holds the clean URL the visitor asked for, not `blog-post.php`, so the check works there too.

### Front controller alternative

With one `index.php` for every URL, read the path yourself:

```php
<?php
declare(strict_types=1);
// index.php: one front controller for every clean URL
$path = parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/';

if (preg_match('#^/blog/([a-z0-9]+(?:-[a-z0-9]+)*)/?$#', $path, $m)) {
    $_GET['slug'] = $m[1];
    require __DIR__ . '/blog-post.php';
    exit;
}

http_response_code(404);
echo 'Page not found';
```

We tested this with PHP's built-in server. `/blog/hello-new-world/` returned 200, the old `/blog/hello-world` returned a 301 to the new URL, and `/blog/x_y` returned 404.

## Step 6: Change a slug safely with a 301 redirect

Once a URL is indexed, linked or shared, changing its slug breaks those references unless you redirect. Google's [redirects documentation](https://developers.google.com/search/docs/crawling-indexing/301-redirects) says a permanent redirect (301 or 308) tells its indexing pipeline that the target should be canonical. A temporary one (302 or 307) does not. It also says a server side redirect "has the highest chance of being interpreted correctly by Google". For more on the difference, read [301 vs 302 redirects](/301-vs-302-redirects-google-ranking-signals/).

This function updates the slug and stores the old one in `slug_redirects`, which the router above already checks:

```php
<?php
function changeSlug(PDO $pdo, int $postId, string $newTitle): string
{
    $old = $pdo->prepare('SELECT slug FROM posts WHERE id = :id');
    $old->execute(['id' => $postId]);
    $oldSlug = (string) $old->fetchColumn();

    $newSlug = generateUniqueSlug($pdo, $newTitle, $postId);
    if ($newSlug === $oldSlug) {
        return $oldSlug;
    }

    $pdo->beginTransaction();
    $pdo->prepare('UPDATE posts SET slug = :slug WHERE id = :id')
        ->execute(['slug' => $newSlug, 'id' => $postId]);
    $pdo->prepare('INSERT INTO slug_redirects (old_slug, post_id) VALUES (:old, :id)')
        ->execute(['old' => $oldSlug, 'id' => $postId]);
    $pdo->commit();

    return $newSlug;
}
```

Because the redirect row points at the post ID, not at a slug, a post renamed twice still redirects in one hop. For bigger sites, our [redirect manager in PHP](/redirect-manager-in-php/) handles many 301s at once. If you need a one-off rule in Apache, the flags page shows the form `[R=301,L]`; without `=301`, `R` sends a 302.

## Checklist before you go live

1. `slugify()` runs on your real server, and accented titles come out right.
2. The intl extension is installed, or you've tested iconv with your locale.
3. The `slug` column has a UNIQUE index.
4. Editing a post passes its ID as `$excludeId`.
5. Empty slugs fall back to a safe default.
6. The rewrite rule sends `/blog/slug/` to PHP, while images and CSS still load.
7. Unknown slugs return a real 404 status.
8. Every slug change writes a row to `slug_redirects` and returns a 301.
9. Internal links and your XML sitemap use the new URLs.
10. Each URL resolves in a browser when you visit it directly, not just through an internal link.

## Common mistakes with SEO-friendly URLs in PHP

| Mistake | What happens | Fix |
|---|---|---|
| Using auto-increment IDs as the URL | `/post/4821` means nothing to users or search engines | Generate a slug from the title |
| Using underscores | Google recommends hyphens as word separators | Separate words with `-` |
| Mixed case URLs | Google treats `/APPLE` and `/apple` as different URLs | Lowercase every slug |
| Relying on iconv with non-Latin titles | Words turn into `?` and vanish | Use intl `Transliterator` |
| No UNIQUE index | Two posts can save the same slug at the same time | Add the index and catch `23000` |
| Changing a slug with no redirect | Backlinks and search results hit a 404 | Store the old slug and send a 301 |
| Returning 200 for missing posts | Error pages look like real content | Send `http_response_code(404)` |
| All-numeric slugs | Some routers treat pure numbers as IDs | Make sure a slug contains words |

## FAQ about SEO-friendly URLs in PHP

### How do I create an SEO-friendly URL in PHP?

Convert the title to a slug with a function like `slugify()` above, save it in a unique `slug` column, and add an Apache or Nginx rewrite rule that sends `/blog/slug/` to a PHP script. That script looks the slug up with a prepared statement.

### Should I use hyphens or underscores in URLs?

Use hyphens. Google's URL structure guide recommends hyphens over underscores, and its October 2026 wording says hyphens clearly signal a word boundary.

### Do I need a library to generate slugs in PHP?

No. `transliterator_transliterate()` or `iconv()` plus `preg_replace()` is enough for most sites. A library like cocur/slugify helps if you need language specific rules, and Laravel already has `Str::slug()`.

### How do I handle two posts with the same title?

Check the database before saving and add `-2`, `-3` and so on until the slug is free. Also put a UNIQUE index on the column and retry on error `23000`, so two requests at once can't both save it.

### What happens if I change a slug after the page is indexed?

The old URL breaks unless you redirect it. Send a permanent 301 from the old slug to the new one. Google uses a permanent redirect as a signal that the new URL should be canonical.

### How long should a URL slug be?

Google doesn't set a limit, but asks for simple, descriptive URLs. Keep the main keywords and cut the rest. Our function caps slugs at 60 characters and always cuts at a hyphen.

### Can a URL slug contain non-English characters?

Yes. Google suggests using your audience's language and percent encoding non-ASCII characters in links, so `gemüse` becomes `gem%C3%BCse`. Use `slugifyUnicode()` and `rawurlencode()` for that, or transliterate to ASCII if you prefer plain Latin URLs.
