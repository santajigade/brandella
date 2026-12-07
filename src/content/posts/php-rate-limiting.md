---
title: "PHP Rate Limiting: Redis, APCu and Login Code Examples"
slug: "php-rate-limiting"
date: "2026-08-26T09:36:08"
updated: "2026-12-07T08:55:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
tags: ["PHP", "rate limiting", "Redis", "API security"]
description: "PHP rate limiting with tested code: APCu, Redis fixed window, token bucket and sliding window, 429 headers, login limits, Laravel, Symfony and Nginx."
focusKeyword: "php rate limiting"
takeaways:
  - "Keep counters in Redis and run the check and update in one Lua script, so every PHP server shares the same count and no race slips through."
  - "On a single server without Redis, APCu's apcu_inc() gives an atomic counter, but each extra server counts on its own."
  - "Token buckets allow short bursts then a steady rate; fixed windows suit logins and forms but allow up to 2x bursts at window edges."
  - "Refused requests should get status 429 with a Retry-After header, and RFC 6585 says 429 responses must not be cached."
  - "Limit by API key or user ID first, protect logins per account and per IP, and add an Nginx limit in front of PHP for floods."
image: "/wp-content/uploads/2026/08/php-rate-limiting.webp"
imageAlt: "php rate limiting"
words: 3394
views: 61
kind: "guide"
format: "md"
---

PHP rate limiting caps how many requests one client can make in a set time, for example 60 requests a minute per API key, and answers anything above that with HTTP status 429. The reliable way to do it in 2026 is to keep the counters in Redis and run the check and the update in one atomic Lua script, so every PHP server sees the same numbers and no two requests can sneak past the limit together.

Below you'll find working code for APCu, a Redis fixed window, a token bucket and a sliding window, plus headers, login protection and the Laravel and Symfony options. We checked every PHP example with `php -l` and ran it against a real Redis server on PHP 8.3.

## What is PHP rate limiting?

Rate limiting means counting requests per caller and refusing the extra ones until time has passed. The caller can be an IP address, a logged in user, an API key or a whole endpoint. The [RFC 6585](https://datatracker.ietf.org/doc/html/rfc6585) standard defines status 429 as the reply when "the user has sent too many requests in a given amount of time".

The same RFC says the specification "does not define how the origin server identifies the user, nor how it counts requests". That part is your job, and it is what the rest of this guide covers.

People also call it throttling. In practice the two words mean the same thing in PHP projects: a limit, a time window and a response when the limit is hit.

## Why PHP rate limiting matters for every public endpoint

One script running in a loop can send more requests in a minute than a hundred real visitors send in a day. Without a limit, that one caller can use up database connections and memory, or simply push everyone else to the back of the queue.

The OWASP API Security Top 10 for 2023 lists Unrestricted Resource Consumption as API4, and [Akamai's summary of that edition](https://akamai.com/blog/security/owasp-top-10-api-security-risks-2023-edition) calls rate limiting controls "a step in the right direction" against it. Rate limits also slow down password guessing on login forms and spam on contact forms.

Cost matters too. If your API sits in front of paid services such as an email sender, an SMS gateway or an AI model, every extra request costs money. A limit turns an unexpected bill into a polite 429.

## Rate limiting algorithms compared

The [Redis rate limiting tutorial](https://redis.io/tutorials/howtos/ratelimiting.md) compares the five common algorithms in detail:

| Algorithm | Redis data type | Memory per client | Bursts | Good for |
|---|---|---|---|---|
| Fixed window | String counter | 1 key | Up to 2x at window edges | Simple API limits, login throttling |
| Sliding window log | Sorted set | One entry per request | None | Payments, auth, audit trails |
| Sliding window counter | 2 string counters | 2 keys | Smoothed | General purpose API limits |
| Token bucket | Hash (2 fields) | 1 key | Controlled bursts | APIs with bursty but fair traffic |
| Leaky bucket | Hash | 1 key | None (steady drain) | Protecting fragile downstream services |

The fixed window problem is easy to see with numbers. With a limit of 10 requests per 10 seconds, a client can send 10 requests at second 9 and 10 more at second 11. That is 20 requests in 2 seconds while staying inside the rule, which is the boundary burst the Redis tutorial warns about.

The Redis tutorial suggests the sliding window counter as the safest default for most APIs, the token bucket when short bursts are fine, and the leaky bucket when bursts must never happen. For a typical PHP API, the token bucket is the easiest to explain to users: "you can send 10 quickly, then 1 every 2 seconds".

![PHP rate limiting algorithms compared: fixed window, sliding window log, sliding window counter, token bucket and leaky bucket](/images/infographics/ig-php-rate-limiting-1.webp)

## Where to store the counters

Every request has to reach the counter, so where you store it depends on how many servers you run.

| Storage | Shared across servers | Atomic updates | When to use it |
|---|---|---|---|
| APCu | No, one server only | Yes, with `apcu_inc` | Small site on a single server, no Redis |
| Files | Only on shared disks | No, race conditions | Avoid for real traffic |
| SQL database | Yes | Only with careful locking | Low traffic, when you already have nothing else |
| Redis | Yes | Yes, with Lua scripts | Any API, any number of servers |
| Framework cache (Laravel, Symfony) | Depends on the cache driver | Handled by the framework | Projects already built on that framework |

Files look tempting because they need nothing extra, but two requests can read the same number and both write back, so the limit leaks under load. The phpcaptcha.org guide to PHP rate limiting lists file based race conditions as a common mistake for exactly this reason.

For most projects that means Redis. It keeps data in memory, it can expire keys on its own, and every PHP server talks to the same instance. If you already use it for caching, see our guide to [caching database queries in PHP with Redis](/caching-database-queries-in-php-with-redis/) for the connection basics.

## Simple PHP rate limit without Redis (APCu)

If you run one server and cannot install Redis, APCu is the next best thing. It keeps values in shared memory, so every PHP worker on that machine sees the same counter.

The key function is `apcu_inc`. According to the [PHP manual](https://php.net/manual/en/function.apcu-inc), its signature is `apcu_inc(string $key, int $step = 1, bool &$success = ?, int $ttl = 0)`, and the TTL is used "if the operation inserts a new value". So one call both creates the counter and counts up.

```php
<?php
// Fixed window limiter for one server, using APCu shared memory
function apcu_allow(string $key, int $limit, int $windowSeconds): bool
{
    $window = intdiv(time(), $windowSeconds);
    $cacheKey = "rl:$key:$window";

    // Creates the key at 1 if missing, then counts up atomically
    $count = apcu_inc($cacheKey, 1, $success, $windowSeconds);

    return $count !== false && $count <= $limit;
}

if (!apcu_allow($_SERVER['REMOTE_ADDR'], 60, 60)) {
    http_response_code(429);
    header('Retry-After: 60');
    exit('Too many requests');
}
```

This is a fixed window: the window number is part of the key, so a new minute starts a fresh count. The catch, as the phpcaptcha.org guide points out, is that APCu does not share state across servers. The moment you add a second web server, each one allows its own 60 requests.

## Fixed window rate limiting in PHP with Redis

A fixed window in Redis is the classic `INCR` plus `EXPIRE` pattern. The trap is running them as two separate commands. The Redis tutorial explains that if the process dies between them, the key can be left with no expiry and the client stays blocked forever.

The fix is a tiny Lua script. Redis runs Lua scripts atomically, so nothing can slip in between the increment and the expiry. In the phpredis extension, `eval()` takes the script, an array of arguments and the number of those arguments that are key names.

```php
<?php
final class RedisLimiter
{
    private const FIXED_WINDOW = <<<'LUA'
local count = redis.call('INCR', KEYS[1])
if count == 1 then
  redis.call('EXPIRE', KEYS[1], ARGV[1])
end
return {count, redis.call('TTL', KEYS[1])}
LUA;

    public function __construct(private Redis $redis) {}

    /** @return array{allowed: bool, remaining: int, retryAfter: int} */
    public function fixedWindow(string $key, int $limit, int $windowSeconds): array
    {
        [$count, $ttl] = $this->redis->eval(
            self::FIXED_WINDOW,
            ["rl:fw:$key", $windowSeconds],
            1 // number of KEYS in the args array
        );

        return [
            'allowed'    => $count <= $limit,
            'remaining'  => max(0, $limit - $count),
            'retryAfter' => $count <= $limit ? 0 : max(1, $ttl),
        ];
    }
}
```

The script returns both the count and the time left in the window, so the caller can send an exact `Retry-After` value. The Redis EVAL reference explains that key names go in `KEYS` and everything else in `ARGV`, which is why the `1` at the end of the call matters.

It suits login forms, contact forms and simple "100 per hour" API rules, where a short burst at the window edge does no real harm.

## Token bucket rate limiter in PHP (Redis and Lua)

A token bucket gives each caller a bucket of tokens. Each request spends one token, and tokens drip back in at a steady rate up to the bucket size. A bucket of 10 with a refill of 0.5 per second lets a client send 10 requests at once, then one every 2 seconds.

The official [Redis token bucket guide for PHP](https://redis.io/docs/latest/develop/use-cases/rate-limiter/php/) also uses a Lua script, and says plainly why: "Lua scripts execute atomically, preventing race conditions." Without that, two requests can read the same token count and both spend the last token.

```php
<?php
final class TokenBucket
{
    private const SCRIPT = <<<'LUA'
local capacity = tonumber(ARGV[1])
local rate     = tonumber(ARGV[2])          -- tokens per second
local t        = redis.call('TIME')         -- Redis clock, same for every PHP server
local now      = tonumber(t[1]) + tonumber(t[2]) / 1000000

local state  = redis.call('HMGET', KEYS[1], 'tokens', 'ts')
local tokens = tonumber(state[1]) or capacity
local ts     = tonumber(state[2]) or now

tokens = math.min(capacity, tokens + (now - ts) * rate)

local allowed = 0
if tokens >= 1 then
  tokens = tokens - 1
  allowed = 1
end

redis.call('HSET', KEYS[1], 'tokens', tostring(tokens), 'ts', tostring(now))
redis.call('EXPIRE', KEYS[1], math.ceil(capacity / rate) + 1)

local wait = 0
if allowed == 0 then
  wait = math.ceil((1 - tokens) / rate)
end
return {allowed, math.floor(tokens), wait}
LUA;

    public function __construct(
        private Redis $redis,
        private int $capacity = 10,
        private float $refillPerSecond = 0.5,
    ) {}

    /** @return array{allowed: bool, remaining: int, retryAfter: int} */
    public function consume(string $key): array
    {
        [$allowed, $remaining, $wait] = $this->redis->eval(
            self::SCRIPT,
            ["rl:tb:$key", $this->capacity, $this->refillPerSecond],
            1
        );

        return [
            'allowed'    => $allowed === 1,
            'remaining'  => (int) $remaining,
            'retryAfter' => (int) $wait,
        ];
    }

    public function capacity(): int
    {
        return $this->capacity;
    }
}
```

Four details make this version safer than most copy and paste examples:

- **It uses the Redis clock.** `redis.call('TIME')` gives every PHP server the same time, so a server with a drifting clock cannot refill tokens early. The Redis PHP guide notes that its other algorithms use `TIME` to avoid clock drift.
- **Keys expire on their own.** The TTL is the time a bucket needs to refill fully, plus one second. The Redis tutorial uses the same formula, so idle buckets do not pile up in memory.
- **It returns a real wait time.** When a request is refused, the script works out how long until one token is back, which goes straight into `Retry-After`.
- **State is one hash.** Tokens and timestamp live together in a single key, read and written inside the same script.

The older version of this article read the bucket with `GET` and wrote it back with `SETEX` from PHP. That works in a quiet test but can let extra requests through under real concurrency, which is why the logic now lives inside Lua.

## Sliding window rate limiting with a sorted set

A sliding window log stores one entry per request in a Redis sorted set, scored by its timestamp. Each new request first removes entries older than the window, then counts what is left. There is no fixed boundary, so there is no edge burst.

```php
<?php
const SLIDING_LOG = <<<'LUA'
local window = tonumber(ARGV[1]) * 1000      -- window in milliseconds
local limit  = tonumber(ARGV[2])
local t      = redis.call('TIME')
local now    = tonumber(t[1]) * 1000 + math.floor(tonumber(t[2]) / 1000)

redis.call('ZREMRANGEBYSCORE', KEYS[1], 0, now - window)
if redis.call('ZCARD', KEYS[1]) >= limit then
  local oldest = redis.call('ZRANGE', KEYS[1], 0, 0, 'WITHSCORES')
  return {0, math.ceil((oldest[2] + window - now) / 1000)}
end
redis.call('ZADD', KEYS[1], now, ARGV[3])
redis.call('PEXPIRE', KEYS[1], window)
return {1, 0}
LUA;

function allow_sliding(Redis $redis, string $key, int $limit, int $windowSeconds): array
{
    [$allowed, $retryAfter] = $redis->eval(
        SLIDING_LOG,
        ["rl:sw:$key", $windowSeconds, $limit, bin2hex(random_bytes(8))],
        1
    );

    return ['allowed' => $allowed === 1, 'retryAfter' => (int) $retryAfter];
}
```

The member value is random so two requests in the same millisecond do not overwrite each other, a point the Redis tutorial also makes. When a request is refused, the script reads the oldest entry and works out exactly when it will leave the window.

The cost is memory. The Redis tutorial notes that a limit of 10,000 requests per hour means up to 10,000 entries per client. Use the sliding log for low volume, high value routes such as payments or password resets, and the token bucket or a sliding counter everywhere else.

## Return 429 Too Many Requests with the right headers

A refused request should tell the client what happened and when to come back. RFC 6585 says a 429 response "MAY include a Retry-After header" and that responses with this status "MUST NOT be stored by a cache".

```php
<?php
require __DIR__ . '/TokenBucket.php';

$redis = new Redis();
$redis->connect('127.0.0.1', 6379, 0.5); // short timeout: a slow limiter slows every request

$apiKey = $_SERVER['HTTP_X_API_KEY'] ?? 'anon:' . $_SERVER['REMOTE_ADDR'];
$bucket = new TokenBucket($redis, capacity: 10, refillPerSecond: 0.5);
$result = $bucket->consume($apiKey);

header('X-RateLimit-Limit: ' . $bucket->capacity());
header('X-RateLimit-Remaining: ' . $result['remaining']);

if (!$result['allowed']) {
    http_response_code(429);
    header('Retry-After: ' . $result['retryAfter']);
    header('Content-Type: application/json');
    echo json_encode([
        'error'       => 'Too many requests',
        'retry_after' => $result['retryAfter'],
    ]);
    exit;
}

// ...normal API work continues here
```

| Header | Meaning | Standard? |
|---|---|---|
| `Retry-After` | Seconds to wait before trying again | Yes, mentioned in RFC 6585 |
| `X-RateLimit-Limit` | Maximum requests (or bucket size) | Common convention |
| `X-RateLimit-Remaining` | Requests left right now | Common convention |
| `X-RateLimit-Reset` | When the limit resets | Common convention |

The Redis tutorial is honest about the `X-RateLimit` headers: "There is no single standard." They are still worth sending because many client libraries read them. Symfony's limiter can add `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset` for you, as its documentation shows.

Notice the short connection timeout in the example. The limiter runs on every request, so a slow Redis slows down your whole API. The Redis PHP guide also reminds you to decide whether to fail open (allow traffic) or fail closed (block it) if Redis is down. A sensible choice for most public APIs is to fail open and log the error, while login routes fail closed.

If you are building the API itself from scratch, our guide to a [REST API in PHP without a framework](/rest-api-in-php-without-a-framework/) shows where this check fits in the request flow.

## Choose the right key: user, API key or IP

The key decides who shares a limit. Get it wrong and you either block innocent people or let attackers walk around the rule.

- **API key or user ID first.** This is the most precise key. A shared office or mobile network cannot use up one customer's limit on behalf of another.
- **IP address as a fallback.** Use it for anonymous traffic only. Everyone behind one router, school or carrier shares a single address.
- **Endpoint plus user for costly routes.** A key such as `export:user:42` lets one slow route have its own budget, a pattern the Redis PHP guide shows as `api:{endpoint}:{userId}`.

IP addresses need care when your site sits behind a load balancer or CDN. The phpcaptcha.org guide lists trusting a spoofable `X-Forwarded-For` header as a common mistake, and recommends grouping IPv6 addresses by their /64 network because an attacker can rotate through a whole /64.

```php
<?php
// Only trust X-Forwarded-For when the request really came from your own proxy
const TRUSTED_PROXIES = ['10.0.0.5', '10.0.0.6'];

function client_ip(): string
{
    $ip = $_SERVER['REMOTE_ADDR'];

    if (in_array($ip, TRUSTED_PROXIES, true) && !empty($_SERVER['HTTP_X_FORWARDED_FOR'])) {
        $hops = array_map('trim', explode(',', $_SERVER['HTTP_X_FORWARDED_FOR']));
        $ip = end($hops); // the address your proxy saw, not one the client typed
    }

    // Group IPv6 users by their /64 network, since one device can rotate through it
    if (filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV6)) {
        $packed = inet_pton($ip);
        return inet_ntop(substr($packed, 0, 8) . str_repeat("\0", 8)) . '/64';
    }

    return $ip;
}
```

The function reads `X-Forwarded-For` only when the request came from one of your own proxies, and then takes the last address, which is the one your proxy added. Anything earlier in that header was written by the client and can be faked.

## Set different limits per endpoint and user tier

Not every route deserves the same limit. A search endpoint can take heavy use, while a password reset endpoint should stay tight no matter who calls it.

```php
<?php
require __DIR__ . '/TokenBucket.php';

$limits = [
    'free' => new TokenBucket($redis, capacity: 10, refillPerSecond: 0.2),
    'pro'  => new TokenBucket($redis, capacity: 100, refillPerSecond: 2.0),
];

$bucket = $limits[$user['tier']] ?? $limits['free'];
$result = $bucket->consume('user:' . $user['id']);
```

Here are sensible starting points drawn from the sources used in this guide. Tune them with your own logs.

| Route type | Starting limit | Algorithm | Source of the idea |
|---|---|---|---|
| Login | 5 attempts per 15 minutes per account | Fixed window | phpcaptcha.org guide |
| Password attempts | 5 tries, then 1 every 15 minutes | Token bucket | Symfony RateLimiter docs |
| Contact form | 10 per 5 minutes per IP | Fixed window | phpcaptcha.org guide |
| Anonymous API | 100 per 60 minutes | Fixed or sliding window | Symfony config example |
| Authenticated API | 5,000 bucket, 500 refilled every 15 minutes | Token bucket | Symfony config example |
| Search on an Nginx edge | 1 per second, burst of 5 | Leaky bucket | Nginx docs example |

## Rate limit login attempts in PHP

Login forms need two limits at once. A per account limit stops a botnet from trying one password per IP across thousands of addresses. A per IP limit stops one machine from trying many accounts.

```php
<?php
require __DIR__ . '/RedisLimiter.php';
require __DIR__ . '/client_ip.php';

$limiter = new RedisLimiter($redis);
$email   = strtolower(trim($_POST['email'] ?? ''));

// Two limits: one per account (stops slow attacks from many IPs)
// and one per IP (stops one machine trying many accounts)
$perAccount = $limiter->fixedWindow('login:acct:' . hash('sha256', $email), 5, 900);
$perIp      = $limiter->fixedWindow('login:ip:' . client_ip(), 20, 900);

if (!$perAccount['allowed'] || !$perIp['allowed']) {
    http_response_code(429);
    header('Retry-After: ' . max($perAccount['retryAfter'], $perIp['retryAfter']));
    exit('Too many login attempts. Please try again later.');
}

// ...check the password with password_verify() here
```

The email is hashed before it goes into the key, so Redis never stores plain addresses. Use the same message for "wrong password" and "too many attempts" where you can, so attackers learn as little as possible.

For the rest of a safe login flow, including `password_hash()` and session handling, read our [PHP authentication system](/php-authentication-system/) guide. For forms, pair the limit with the checks in our [PHP contact form spam protection](/php-contact-form-spam-protection/) guide.

## Rate limiting in Laravel and Symfony

If your project already runs on Laravel or Symfony, use the framework's limiter instead of writing your own. Both handle storage and race conditions for you.

**Laravel.** The [Laravel rate limiting docs](https://laravel.com/docs/12.x/rate-limiting) show the `RateLimiter` facade. `RateLimiter::attempt()` runs a callback only if the key still has attempts left and returns `false` otherwise.

```php
use Illuminate\Support\Facades\RateLimiter;

$executed = RateLimiter::attempt(
    'send-message:' . $user->id,
    $perMinute = 5,
    function () {
        // Send message...
    }
);

if (! $executed) {
    return 'Too many messages sent!';
}
```

Laravel also offers `tooManyAttempts()`, `availableIn()` to get the seconds left, `remaining()`, `increment()` and `clear()`. It uses your default cache unless you set a `limiter` key in the cache config, for example `'limiter' => 'redis'`.

**Symfony.** Install it with `composer require symfony/rate-limiter`. The [Symfony RateLimiter docs](https://symfony.com/doc/current/rate_limiter.html) describe fixed window, sliding window and token bucket policies, plus a compound limiter that combines several.

```php
$limiter = $anonymousApiLimiter->create($request->getClientIp());
$limit = $limiter->consume(1);

if (false === $limit->isAccepted()) {
    throw new TooManyRequestsHttpException(
        $limit->getRetryAfter()->getTimestamp() - time()
    );
}
```

Two notes from the Symfony docs are worth knowing. By default limiters use the `cache.rate_limiter` pool, so clearing the cache resets every limit. And when several servers hit the same limiter at once, Symfony's "rate limiters use locks to protect their operations against these race conditions".

## Rate limiting at the web server: Nginx limit_req

PHP level limits are precise, but they only run once PHP has started. Symfony's own docs warn that its limiters are "not useful to protect against DoS attacks" for that reason. A web server limit in front of PHP stops floods before they cost you a PHP worker.

```nginx
limit_req_zone $binary_remote_addr zone=one:10m rate=1r/s;

server {
    location /search/ {
        limit_req zone=one burst=5;
    }
}
```

According to the [Nginx limit_req documentation](https://nginx.org/r/limit_req), this allows "not more than 1 request per second at an average, with bursts not exceeding 5 requests", using the leaky bucket method. One megabyte of zone holds about 16 thousand states, and the default reply is 503, so set `limit_req_status 429;` if you want clients to see the correct code.

The best setup uses both layers. Nginx or your CDN blocks obvious floods by IP, and PHP applies fair limits per user, per API key and per endpoint.

## Test your rate limiter under load

The quickest test fires 20 rapid requests and counts how many get each status code.

```bash
for i in {1..20}; do
  curl -s -o /dev/null -w "%{http_code}\n" -H "X-API-Key: test" https://api.example.com/search
done | sort | uniq -c
```

With the token bucket above (capacity 10), you should see about 10 responses with 200 and the rest with 429. When we ran the `respond.php` example against a local Redis with 12 rapid requests, we got exactly 10 successes and 2 refusals, with `Retry-After: 2` on the refused ones.

Also test the edges. Send parallel requests, not only a loop, to prove the Lua script holds under concurrency. Stop Redis during a test to check your fail open or fail closed choice. Then wait for the window or refill time and confirm the client gets through again.

Log every 429 response with the key, route and time. A sudden spike is often the first sign of abuse, and our guide to [PHP error logging and monitoring](/php-error-logging-and-monitoring/) shows how to collect those logs in production.

## PHP rate limiting checklist

1. Pick the key: API key or user ID first, client IP only for anonymous traffic.
2. Choose the algorithm: token bucket for APIs, fixed window for logins and forms, sliding log for a few high value routes.
3. Store counters in Redis, or APCu if you truly have one server.
4. Put the read, decision and write inside one Lua script.
5. Give every key a TTL so idle clients disappear from memory.
6. Return 429 with `Retry-After`, plus `X-RateLimit-Limit` and `X-RateLimit-Remaining`.
7. Set stricter limits on login, password reset, sign up and export routes.
8. Decide what happens when Redis is down, and set a short connection timeout.
9. Add an Nginx or CDN limit in front of PHP for floods.
10. Load test it, and log and watch every 429.

![Seven steps to add rate limiting to a PHP API, from picking the key to load testing](/images/infographics/ig-php-rate-limiting-2.webp)

## Common mistakes

- **Separate GET and SET calls.** Reading the counter in PHP and writing it back later lets concurrent requests pass together. Keep the logic in one Lua script.
- **`INCR` without a guaranteed expiry.** If the expiry is set in a second command that never runs, the client is blocked forever.
- **Limiting only by IP.** Offices, schools and mobile carriers share addresses, and attackers rotate theirs. Prefer user or API key.
- **Trusting `X-Forwarded-For` blindly.** Any client can send that header. Read it only from your own proxies.
- **File based counters on a busy site.** Two requests can read the same value at once, so the limit leaks.
- **APCu on more than one server.** Each server counts on its own, so the real limit multiplies by the number of servers.
- **No Retry-After.** Clients then retry at once, which makes the overload worse.
- **Caching 429 responses.** RFC 6585 says they must not be stored by a cache, so check your CDN rules.
- **One limit for every route.** A cheap read route and a costly export route need different budgets.

## FAQ about PHP rate limiting

### How do I implement rate limiting in PHP?

Count requests per key (user, API key or IP) in shared storage, refuse requests above the limit with status 429, and send a `Retry-After` header. On more than one server, keep the counters in Redis and do the check and update in one Lua script, as in the token bucket example above.

### Can I do PHP rate limiting without Redis?

Yes. On a single server, APCu's `apcu_inc()` gives you an atomic counter in shared memory. A SQL table also works at low traffic with proper locking. Avoid plain files, because two requests can read and write the same counter at once.

### Which rate limiting algorithm is best for a PHP API?

There is no single best one. The Redis tutorial suggests the sliding window counter as a safe default, the token bucket when short bursts are fine, and the leaky bucket when bursts must never happen. Fixed windows are fine for logins and forms.

### What HTTP status code should a rate limited request return?

Return 429 Too Many Requests, defined in RFC 6585. Add a `Retry-After` header with the seconds to wait. Nginx returns 503 by default, so set `limit_req_status 429;` if you limit there.

### How do I limit login attempts in PHP?

Use two limits together: one per account (for example 5 attempts per 15 minutes) and one per IP. Store both in Redis with an expiry, hash the email in the key, and return 429 with `Retry-After` when either limit is hit.

### Should rate limiting happen in PHP or on the web server?

Both. A web server or CDN limit such as Nginx `limit_req` stops floods before PHP starts. PHP level limits give fine control per user, per API key and per endpoint, which the web server cannot see.

### Does rate limiting stop every kind of API abuse?

No. It controls volume. You still need authentication, authorization checks and input validation, such as the steps in our guide to [validating and sanitizing user input in PHP](/validating-and-sanitizing-user-input-in-php-forms/).
