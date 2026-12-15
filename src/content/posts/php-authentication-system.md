---
title: "PHP Authentication System: Secure Login in 8 Steps (2026)"
slug: "php-authentication-system"
date: "2026-08-26T11:12:01"
updated: "2026-12-07T08:53:37+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
tags: ["PHP", "authentication", "login system", "web security"]
description: "Build a PHP authentication system in 8 steps: password_hash, prepared statements, session regeneration, CSRF tokens, timeouts, remember me and logout."
focusKeyword: "php authentication system"
takeaways:
  - "Store passwords with password_hash() in a 255 character column and keep password_needs_rehash() in the login so old hashes upgrade, since PHP 8.4 raised the bcrypt cost to 12."
  - "Show one generic error for failed logins, check a dummy hash for unknown emails and throttle failures per account."
  - "Call session_regenerate_id(true) after login and set httponly, secure, SameSite and strict mode before session_start()."
  - "Every POST form, logout included, needs a CSRF token checked with hash_equals()."
  - "A safe remember me cookie uses a single use selector:validator token with only a SHA-256 hash of the validator stored."
image: "/wp-content/uploads/2026/08/php-authentication-system.webp"
imageAlt: "php authentication system"
words: 3232
views: 52
kind: "guide"
format: "md"
---

A PHP authentication system checks who a user is and keeps that person logged in safely. It has six parts: passwords stored with `password_hash()`, login checked with `password_verify()` through a prepared statement, a fresh session ID right after login, a CSRF token on every form, hardened session cookies, and a logout that really ends the session.

This guide builds each piece with code we ran on PHP 8.3, then adds the parts most tutorials skip: login throttling, a safe "remember me" cookie, breached password checks, timeouts and the PHP 8.4 to 8.6 changes that affect old code.

A password stored in plain text usually comes to light in a breach notification email. Build the flow correctly from day one and it never gets that far.

## What a PHP authentication system needs

A login form is only the visible part. What keeps an account safe happens out of sight: how the password is stored, how the session is issued, and how the forms are protected from requests that another site's page triggers in the user's browser.

Skip any one of these and the login page still works, right up until someone attacks it.

| Part | What it does | PHP tool |
|---|---|---|
| Password storage | Keeps passwords unreadable even if the database leaks | `password_hash()`, `password_needs_rehash()` |
| Credential check | Confirms the password without leaking which field was wrong | `password_verify()`, PDO prepared statement |
| Session start | Ties the logged in user to a new, unguessable session ID | `session_regenerate_id(true)` |
| Form protection | Blocks forged requests from other sites | CSRF token, `random_bytes()`, `hash_equals()` |
| Cookie hardening | Stops scripts and plain HTTP from reading the session cookie | `session_set_cookie_params()`, `session.use_strict_mode` |
| Abuse control | Slows down password guessing | Failed attempt counter per account |
| Logout and timeouts | Ends the session on the server, not only in the browser | `session_destroy()`, idle and absolute limits |

This guide covers session and cookie login, the classic flow behind most website login pages. A mobile app or an outside API client is better served by bearer tokens, which we cover in [building a REST API in PHP without a framework](/rest-api-in-php-without-a-framework/).

### Session login vs tokens vs HTTP Basic auth

People searching for "PHP authentication" often mean one of three methods.

| Method | Where state lives | Best fit | Watch out for |
|---|---|---|---|
| Session based login | Server side session store; the browser only holds the session ID cookie | Traditional websites with HTML forms | Every server must reach the same session storage |
| Bearer token (including JWT) | The client stores the token and sends it with each request | Mobile apps, single page apps, external API consumers | Keep tokens short lived and rotate them, because revoking one is harder |
| HTTP Basic auth | Nothing; the browser resends the username and password on every request | Internal tools behind HTTPS, quick admin areas | No real logout and the password travels with every request |
| Hybrid | Session cookie for the site plus separate API tokens | A site that also exposes an API | Two systems to secure instead of one |

The session vs token points follow Baeldung's comparison of tokens and sessions: with sessions the server keeps the state, while any service that can verify a token can accept it. For a normal PHP website, sessions are simpler and safer by default, so that is what we build.

## Step 1: Create the database tables

You need a users table, plus two helper tables for throttling and "remember me". The `password_hash` column is 255 characters wide on purpose.

```sql
CREATE TABLE users (
    id            INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    email         VARCHAR(254) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE login_attempts (
    id           BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    email        VARCHAR(254) NOT NULL,
    attempted_at DATETIME NOT NULL,
    INDEX (email, attempted_at)
);

CREATE TABLE auth_tokens (
    id               INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    selector         CHAR(18) NOT NULL UNIQUE,
    hashed_validator CHAR(64) NOT NULL,
    user_id          INT UNSIGNED NOT NULL,
    expires          DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

Why 255? The [PHP manual for password_hash()](https://www.php.net/manual/en/function.password-hash.php) says `PASSWORD_DEFAULT` is designed to change over time as stronger algorithms arrive, so the hash length can change too. It recommends a column that can grow beyond 60 bytes and calls 255 a good choice.

## Step 2: Configure the session before anything else

Cookie flags only take effect if you set them before `session_start()`. Put this in one bootstrap file and include it at the top of every page.

```php
<?php
declare(strict_types=1);

ini_set('session.use_strict_mode', '1');
ini_set('session.use_only_cookies', '1');

session_set_cookie_params([
    'lifetime' => 0,
    'path'     => '/',
    'secure'   => true,
    'httponly' => true,
    'samesite' => 'Lax',
]);
session_start();

$pdo = new PDO(
    'mysql:host=localhost;dbname=app;charset=utf8mb4',
    getenv('DB_USER'),
    getenv('DB_PASS'),
    [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES   => false,
    ]
);
```

Here is what each setting does, based on PHP's own [Securing Session INI Settings](https://www.php.net/manual/en/session.security.ini.php) page:

- `use_strict_mode` makes PHP reject session IDs it did not create. The manual calls it mandatory for secure sessions, and it is on by default from PHP 8.6.0.
- `httponly` keeps JavaScript from reading the cookie. The manual says almost all applications must use it.
- `secure` sends the cookie only over HTTPS. On a local HTTP test server the browser will not send it, so test over HTTPS or switch it off only on your machine.
- `samesite` set to `Lax` or `Strict` helps mitigate CSRF.
- `PDO::ATTR_EMULATE_PREPARES => false` makes MySQL run real prepared statements instead of PHP filling in the values.

The database password comes from environment variables, not from the file. That keeps it out of your code repository.

## Step 3: Hash passwords with password_hash()

A password should never be stored in a form that can be read back. Hashing is a one way transformation, so turning a hash back into the password is computationally impractical.

```php
<?php
function csrf_token(): string
{
    $_SESSION['csrf_token'] ??= bin2hex(random_bytes(32));
    return $_SESSION['csrf_token'];
}

function csrf_valid(?string $submitted): bool
{
    return is_string($submitted)
        && isset($_SESSION['csrf_token'])
        && hash_equals($_SESSION['csrf_token'], $submitted);
}
```

That small helper file generates the CSRF token used by every form below. Now the registration handler:

```php
<?php
require __DIR__ . '/bootstrap.php';
require __DIR__ . '/csrf.php';

$errors = [];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!csrf_valid($_POST['csrf_token'] ?? null)) {
        http_response_code(400);
        exit('Invalid form token.');
    }

    $email    = trim((string) ($_POST['email'] ?? ''));
    $password = (string) ($_POST['password'] ?? '');

    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
        $errors[] = 'Enter a valid email address.';
    }
    if (mb_strlen($password) < 15) {
        $errors[] = 'Use at least 15 characters.';
    }
    if (strlen($password) > 72) {
        $errors[] = 'Use 72 bytes or fewer.';
    }

    if (!$errors) {
        $hash = password_hash($password, PASSWORD_DEFAULT);
        $stmt = $pdo->prepare('INSERT INTO users (email, password_hash) VALUES (:email, :hash)');
        try {
            $stmt->execute(['email' => strtolower($email), 'hash' => $hash]);
            header('Location: /login.php?registered=1');
            exit;
        } catch (PDOException $e) {
            if ($e->getCode() !== '23000') {
                throw $e;
            }
            $errors[] = 'Registration failed. Try logging in or resetting your password.';
        }
    }
}
```

`PASSWORD_DEFAULT` currently means bcrypt, and PHP generates a random salt for every call. That is why the same password hashed twice gives two different strings. Since PHP 8.0 any salt you pass yourself is ignored, so never build your own.

We ran the same password through `password_hash()` twice, then verified a correct and a wrong password against the result:

![Terminal output showing the same password hashed twice with password_hash giving two different bcrypt strings, and password_verify returning true for the right password and false for a wrong one](/images/infographics/ig-php-authentication-system-hash-output.webp)

The `$2y$12$` prefix shows bcrypt with cost 12. Bcrypt was built to be slow on purpose, which makes brute forcing a stolen hash file expensive without slowing a single real login much.

### How long should passwords be?

The [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) treats passwords shorter than 15 characters as weak when there is no multi factor authentication, and shorter than 8 as weak when MFA is on. It also says to allow at least 64 characters and not to force upper case, numbers or symbols.

There is one PHP catch. The manual warns that with bcrypt the password is cut to a maximum of 72 bytes. That is why the code checks `strlen()` (bytes) for the upper limit and `mb_strlen()` (characters) for the lower one. Seventy two bytes still covers 64 plain English characters.

Clean the email before it gets near the database. Our guide on [validating and sanitizing user input in PHP forms](/validating-and-sanitizing-user-input-in-php-forms/) goes deeper, and [PHP PDO prepared statements](/php-pdo-prepared-statements/) explains why the insert must never be built with string joins.

![Weak vs secure PHP authentication patterns compared: password storage, error messages, session IDs, cookie settings, logout and remember me cookies](/images/infographics/ig-php-authentication-system-2.webp)

## Step 4: Verify the login without leaking anything

The login check should never reveal whether the email or the password was wrong. That difference alone tells an attacker which emails have accounts. OWASP's example of a correct message is a single "Invalid user ID or password" style reply.

```php
<?php
require __DIR__ . '/bootstrap.php';
require __DIR__ . '/csrf.php';
require __DIR__ . '/throttle.php';

// A real bcrypt hash, so unknown emails take as long to check as real ones
const DUMMY_HASH = '$2y$12$dsn20yUjkD9ZHoM9OaGfHO1e5QZowJwZJ6hU.572nzdjeRz4aU6ES';

$error = null;

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!csrf_valid($_POST['csrf_token'] ?? null)) {
        http_response_code(400);
        exit('Invalid form token.');
    }

    $email    = strtolower(trim((string) ($_POST['email'] ?? '')));
    $password = (string) ($_POST['password'] ?? '');

    if (too_many_failures($pdo, $email)) {
        http_response_code(429);
        exit('Too many attempts. Try again in 15 minutes.');
    }

    $stmt = $pdo->prepare('SELECT id, password_hash FROM users WHERE email = :email');
    $stmt->execute(['email' => $email]);
    $user = $stmt->fetch();

    $valid = password_verify($password, $user['password_hash'] ?? DUMMY_HASH);

    if (!$user || !$valid) {
        record_failure($pdo, $email);
        $error = 'Invalid email or password.';
    } else {
        if (password_needs_rehash($user['password_hash'], PASSWORD_DEFAULT)) {
            $update = $pdo->prepare('UPDATE users SET password_hash = :hash WHERE id = :id');
            $update->execute([
                'hash' => password_hash($password, PASSWORD_DEFAULT),
                'id'   => $user['id'],
            ]);
        }

        session_regenerate_id(true);
        $_SESSION['user_id']      = (int) $user['id'];
        $_SESSION['logged_in_at'] = time();
        $_SESSION['last_seen']    = time();
        $_SESSION['csrf_token']   = bin2hex(random_bytes(32));

        header('Location: /dashboard.php');
        exit;
    }
}
```

Four details in this file are easy to miss:

- One error message covers both a missing account and a wrong password.
- The dummy hash means an unknown email still runs a full bcrypt check, so the response time does not give the answer away. Generate your own with `password_hash()` on your server so it uses the same cost as real hashes.
- `password_needs_rehash()` upgrades old hashes quietly at the next login. When the default cost or algorithm changes, users get stronger hashes without a password reset.
- The CSRF token is replaced after login, so a token from the anonymous session is useless afterwards.

### PHP 8.4 raised the bcrypt cost from 10 to 12

The changelog in the PHP manual notes that PHP 8.4.0 raised the default bcrypt `cost` from 10 to 12. The manual calls 12 a good baseline but says to tune it to your hardware.

According to PHP.Watch's write up of the change, each step up in cost roughly doubles hashing time. Their benchmark went from about 61 ms to about 240 ms on an Apple M1 Pro. After an upgrade to 8.4, `password_needs_rehash()` returns true for old cost 10 hashes, so the code above rehashes each user once at their next login.

### Throttle failed logins

Without a limit, a bot can try thousands of passwords a minute. This helper counts recent failures per account:

```php
<?php
function too_many_failures(PDO $pdo, string $email): bool
{
    $stmt = $pdo->prepare(
        'SELECT COUNT(*) FROM login_attempts
         WHERE email = :email AND attempted_at > (NOW() - INTERVAL 15 MINUTE)'
    );
    $stmt->execute(['email' => $email]);
    return (int) $stmt->fetchColumn() >= 5;
}

function record_failure(PDO $pdo, string $email): void
{
    $stmt = $pdo->prepare('INSERT INTO login_attempts (email, attempted_at) VALUES (:email, NOW())');
    $stmt->execute(['email' => $email]);
}
```

OWASP recommends tracking failed logins per account rather than per IP address, and suggests an exponential delay as an option. It also says users must still be able to reset their password while locked out, so an attacker cannot lock someone out on purpose. For per IP limits on top, see our guide to [PHP rate limiting](/php-rate-limiting/).

## Step 5: Regenerate the session ID after login

A session ID that existed before login must not survive login. If an attacker planted a session ID in the victim's browser, reusing it after login would hand them a logged in session for free. This attack is called session fixation.

`session_regenerate_id(true)` in the login code issues a new ID and deletes the old session data. We checked it with a real call:

![Terminal output showing one session ID before login and a completely different session ID after session_regenerate_id, confirming session fixation is prevented](/images/infographics/ig-php-authentication-system-session-output.webp)

The [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) says the session ID must be renewed after any privilege change. That covers more than login: password changes, permission changes and switching to an admin role count too.

There is a caveat. The [PHP manual for session_regenerate_id()](https://www.php.net/manual/en/function.session-regenerate-id.php) warns that deleting old session data immediately can lose sessions on unstable mobile or WiFi connections, and can cause race conditions with parallel requests. Its own example keeps the old session briefly with a "destroyed" timestamp instead. For most sites, `true` at login is the safe and simple choice. If you see users randomly logged out on busy AJAX pages, the timestamp approach is the fix.

![Secure PHP login flow in seven steps: session cookie flags, CSRF check, prepared statement lookup with password_verify, generic error and throttling, rehash, session regeneration, and timeouts](/images/infographics/ig-php-authentication-system-1.webp)

## Step 6: Protect every form with a CSRF token

Without a CSRF token, a page on another site can make a logged in browser submit a request the user never meant to send. The browser attaches cookies automatically, whatever page started the request.

The `csrf_token()` and `csrf_valid()` helpers from Step 3 handle this. Print the token as a hidden field in every POST form:

```php
<form method="post" action="/login.php">
    <input type="hidden" name="csrf_token"
           value="<?= htmlspecialchars(csrf_token(), ENT_QUOTES, 'UTF-8') ?>">
    <label>Email <input type="email" name="email" required autocomplete="username"></label>
    <label>Password <input type="password" name="password" required autocomplete="current-password"></label>
    <button type="submit">Log in</button>
</form>
```

Use `hash_equals()`, never `===`, for the comparison. It runs in constant time, so an attacker cannot learn the token one character at a time by measuring responses. `random_bytes(32)` gives 32 random bytes, which is 256 bits.

SameSite cookies add a second layer, but the token is the main defence.

## Step 7: Protect pages and add timeouts

Every private page should call one function that checks the session. This version also enforces an idle timeout and an absolute timeout:

```php
<?php
const IDLE_LIMIT     = 30 * 60;      // 30 minutes without a request
const ABSOLUTE_LIMIT = 8 * 60 * 60;  // 8 hours after login

function require_login(): int
{
    $now = time();

    if (
        empty($_SESSION['user_id'])
        || $now - ($_SESSION['last_seen'] ?? 0) > IDLE_LIMIT
        || $now - ($_SESSION['logged_in_at'] ?? 0) > ABSOLUTE_LIMIT
    ) {
        $_SESSION = [];
        session_regenerate_id(true);
        header('Location: /login.php');
        exit;
    }

    $_SESSION['last_seen'] = $now;
    return (int) $_SESSION['user_id'];
}
```

Use it at the top of a page:

```php
<?php
require __DIR__ . '/bootstrap.php';
require __DIR__ . '/auth.php';

$userId = require_login();
```

OWASP lists common idle timeouts of 2 to 5 minutes for high value applications and 15 to 30 minutes for low risk ones. It says every session should also have an absolute timeout whatever the activity, for example 4 to 8 hours for someone who works in the app all day. Pick numbers that fit your users.

Do not rely on `session.gc_maxlifetime` for this. The PHP manual says relying on it is not recommended, because garbage collection runs on a schedule, not at an exact moment.

## Step 8: Log out completely

Unsetting `$_SESSION['user_id']` alone leaves the rest of the session and its cookie alive. A real logout clears the data, expires the cookie and destroys the session on the server.

```php
<?php
require __DIR__ . '/bootstrap.php';
require __DIR__ . '/csrf.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !csrf_valid($_POST['csrf_token'] ?? null)) {
    http_response_code(400);
    exit('Invalid request.');
}

$_SESSION = [];

if (ini_get('session.use_cookies')) {
    $p = session_get_cookie_params();
    setcookie(session_name(), '', [
        'expires'  => time() - 42000,
        'path'     => $p['path'],
        'domain'   => $p['domain'],
        'secure'   => $p['secure'],
        'httponly' => $p['httponly'],
        'samesite' => $p['samesite'],
    ]);
}

session_destroy();
header('Location: /login.php');
exit;
```

Notice that logout only accepts POST with a valid CSRF token. A plain GET link lets any other site log your users out with a hidden image tag. OWASP also says the logout control should be visible and easy to reach from every page.

If you add "remember me" (next section), delete the user's row in `auth_tokens` and expire the `remember` cookie here too.

## Add a secure "remember me" option

"Remember me" is easy to get wrong. Never store the user ID or the password hash in a cookie. Use a random token that the server can check.

The design below is the split token pattern that Paragon Initiative Enterprises described for long term logins. The cookie holds `selector:validator`. The database stores the selector and only a SHA-256 hash of the validator.

```php
<?php
function issue_remember_token(PDO $pdo, int $userId): void
{
    $selector  = bin2hex(random_bytes(9));   // 18 characters, used for lookup
    $validator = bin2hex(random_bytes(32));  // 64 characters, the secret
    $expires   = time() + 30 * 24 * 60 * 60;

    $stmt = $pdo->prepare(
        'INSERT INTO auth_tokens (selector, hashed_validator, user_id, expires)
         VALUES (:s, :v, :u, :e)'
    );
    $stmt->execute([
        's' => $selector,
        'v' => hash('sha256', $validator),
        'u' => $userId,
        'e' => date('Y-m-d H:i:s', $expires),
    ]);

    setcookie('remember', $selector . ':' . $validator, [
        'expires'  => $expires,
        'path'     => '/',
        'secure'   => true,
        'httponly' => true,
        'samesite' => 'Lax',
    ]);
}

function login_from_remember_cookie(PDO $pdo): ?int
{
    $parts = explode(':', $_COOKIE['remember'] ?? '', 2);
    if (count($parts) !== 2) {
        return null;
    }
    [$selector, $validator] = $parts;

    $stmt = $pdo->prepare(
        'SELECT id, hashed_validator, user_id FROM auth_tokens
         WHERE selector = :s AND expires > NOW()'
    );
    $stmt->execute(['s' => $selector]);
    $row = $stmt->fetch();

    if (!$row || !hash_equals($row['hashed_validator'], hash('sha256', $validator))) {
        return null;
    }

    // One use only: delete this token and issue a fresh one
    $pdo->prepare('DELETE FROM auth_tokens WHERE id = :id')->execute(['id' => $row['id']]);
    session_regenerate_id(true);
    $_SESSION['user_id']      = (int) $row['user_id'];
    $_SESSION['logged_in_at'] = time();
    $_SESSION['last_seen']    = time();
    issue_remember_token($pdo, (int) $row['user_id']);

    return (int) $row['user_id'];
}
```

Why it is built this way:

- The selector is only a lookup key, so the slow and timing sensitive part never touches the database query.
- The validator is the secret. Only its hash sits in the database, so a leaked table does not let anyone log in as your users.
- `hash_equals()` compares the hashes in constant time.
- Each token works once. It is deleted and replaced on use, so a stolen cookie that was already used stops working.

Delete all of a user's tokens whenever they change their password. We tested this code: a fresh token logs the user in, a reused old token returns `null`, and a malformed cookie returns `null`.

## Block passwords that already leaked

A password can be hashed perfectly and still be a terrible choice if it already sits in a public breach list that every attacker has.

The [Have I Been Pwned Pwned Passwords API](https://haveibeenpwned.com/API/v3) checks this without ever sending the password. You send only the first 5 characters of its SHA-1 hash, and the API returns matching suffixes with a breach count. It is free and needs no API key. The `Add-Padding: true` header pads each answer to 800 to 1,000 lines so the response size reveals nothing; padded lines have a count of 0.

```php
<?php
function password_is_pwned(string $password): bool
{
    $sha1   = strtoupper(sha1($password));
    $prefix = substr($sha1, 0, 5);
    $suffix = substr($sha1, 5);

    $context = stream_context_create(['http' => [
        'header'  => "User-Agent: my-app-auth\r\nAdd-Padding: true\r\n",
        'timeout' => 3,
    ]]);
    $body = @file_get_contents('https://api.pwnedpasswords.com/range/' . $prefix, false, $context);
    if ($body === false) {
        return false; // API unreachable: do not block sign ups, log it instead
    }

    foreach (explode("\n", $body) as $line) {
        [$hashSuffix, $count] = array_pad(explode(':', trim($line)), 2, '0');
        if ($hashSuffix === $suffix && (int) $count > 0) {
            return true;
        }
    }
    return false;
}
```

Call `password_is_pwned()` in the registration and password change handlers, and reject the password with a friendly message if it returns true. The function fails open: if the API is down, sign ups still work. Log those failures so you know.

## What changed in recent PHP versions

Old tutorials still rank for this topic, so check that your code matches current PHP.

| Version | Change | What to do |
|---|---|---|
| PHP 8.0 | `password_hash()` ignores any salt you pass in | Remove custom salt code and use the built in salt |
| PHP 8.4 | Default bcrypt cost raised from 10 to 12 | Keep `password_needs_rehash()` in your login so old hashes upgrade |
| PHP 8.4 | Enabling `session.use_trans_sid` is deprecated | Keep session IDs in cookies only, never in URLs |
| PHP 8.6 | `session.use_strict_mode` is on by default | Still set it yourself, because most servers run older versions |

All four points come from the PHP manual pages for `password_hash()` and session security linked above.

## PHP authentication system security checklist

Run through this before you launch:

1. Passwords are stored with `password_hash()` in a 255 character column, never with `md5()` or `sha1()`.
2. Every query that touches user data uses a prepared statement.
3. Login shows one generic error and runs a hash check even for unknown emails.
4. `password_needs_rehash()` runs after every successful login.
5. `session_regenerate_id(true)` runs after login and after any privilege change.
6. Cookies use `httponly`, `secure` and `SameSite`, and `use_strict_mode` is on.
7. Every POST form, including logout, checks a CSRF token with `hash_equals()`.
8. Failed logins are throttled per account, and password reset still works when an account is locked.
9. Private pages enforce idle and absolute timeouts.
10. The whole site runs on HTTPS. OWASP says the login page and all authenticated pages must use TLS only.
11. "Remember me" tokens are random, hashed in the database, single use and wiped on password change.
12. New passwords are at least 15 characters (or 8 with MFA) and checked against breach data.

Password reset emails need their own care: a random single use token with a short expiry, sent through a reliable mailer. Our guide to [sending email in PHP](/send-email-code-in-php/) covers the mail side.

## Common mistakes in PHP login systems

Watch for these in tutorials and older code:

- **Using `md5()` or `sha1()` for passwords.** They are fast general hashes, which is exactly wrong for passwords. Use `password_hash()`.
- **Building SQL with string joins.** `"WHERE email = '$email'"` is an SQL injection waiting to happen, however much you escape.
- **Different errors for "no such user" and "wrong password".** This gives away which emails are registered.
- **Forgetting to regenerate the session ID.** The login works fine in testing, so nobody notices the fixation hole.
- **Setting cookie flags after `session_start()`.** They are silently ignored.
- **Logout through a GET link** that only unsets one variable.
- **A `VARCHAR(60)` password column.** It works today with bcrypt, then breaks when the default algorithm changes.
- **Shipping a demo account** like "test/test" to production.
- **Storing the user ID in a "remember me" cookie.** Anyone can edit a cookie.
- **Database passwords hardcoded in PHP files** that end up in a public repository.

A hand rolled PHP authentication system is a great way to learn the mechanics. For a large production app, a well tested framework feature or library lowers the chance of missing an edge case. The patterns above still apply, because they are what those tools do inside.

## FAQ about PHP authentication systems

### How do I create a login system in PHP with MySQL?

Create a users table with a 255 character `password_hash` column, hash passwords with `password_hash()` at registration, and check them with `password_verify()` at login using a PDO prepared statement. After a successful login call `session_regenerate_id(true)` and store the user ID in `$_SESSION`. Add a CSRF token to every form and a full logout script.

### Why does the same password produce a different hash every time?

`password_hash()` generates a new random salt on every call and stores it inside the returned hash string. `password_verify()` reads the salt back from that string, so checking still works even though no two hashes look the same.

### Is password_hash() secure enough in 2026?

Yes. `PASSWORD_DEFAULT` uses bcrypt, and from PHP 8.4 the default cost is 12. Argon2id is also available through `PASSWORD_ARGON2ID` if PHP was compiled with Argon2 support. Keep `password_needs_rehash()` in your login code so stored hashes keep up with future defaults.

### Is session_regenerate_id() necessary after every login?

Yes. Without it, a session ID that an attacker set before login could stay valid after login, giving them a logged in session without ever knowing the password. OWASP says to renew the ID after any privilege change, not just login.

### Should I use sessions or JWT for PHP authentication?

For a normal website with HTML forms, use sessions: the server holds the state and logout is simple. Use bearer tokens such as JWT for mobile apps or APIs called by other services, and keep them short lived.

### How do I add "remember me" to a PHP login safely?

Store a random `selector:validator` token in an httponly, secure cookie, and save the selector plus a SHA-256 hash of the validator in the database. On return visits, look up the selector, compare hashes with `hash_equals()`, then replace the token. Never put the user ID or password hash in the cookie.

### Does a CSRF token replace secure cookie flags?

No, they stop different attacks. A CSRF token blocks forged requests from other sites. Cookie flags stop the session cookie from being read by scripts or sent over plain HTTP. You need both.
