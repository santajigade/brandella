---
title: "PHP Contact Form With Spam Protection: Complete 2026 Guide"
slug: "php-contact-form-spam-protection"
date: "2026-08-25T12:20:30"
updated: "2026-12-07T08:47:16+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
tags: ["PHP", "contact forms", "spam protection", "reCAPTCHA", "honeypot"]
description: "Build a PHP contact form with spam protection: CSRF token, honeypot, time trap, rate limit, validation, reCAPTCHA v3 or Turnstile and PHPMailer."
focusKeyword: "PHP Contact Form"
takeaways:
  - "Seven server side layers stop most bots: CSRF token, honeypot, time trap, IP rate limit, validation, invisible CAPTCHA and PHPMailer."
  - "Hide the honeypot off screen with a realistic name, not with type hidden or display none, which smart bots skip."
  - "Reject posts sent under 2 seconds or after 2 hours, and allow at most 5 messages per IP address per hour."
  - "Verify reCAPTCHA v3 or Turnstile tokens by POST and check action and hostname, not only success."
  - "Send with PHPMailer from your own address and put the visitor's email in Reply-To."
image: "/wp-content/uploads/2026/08/PHP-Contact-Form.webp"
imageAlt: "PHP Contact Form"
words: 3349
views: 56
kind: "guide"
format: "md"
---

A PHP contact form with spam protection checks every submission on the server before any email goes out. The setup that works for most small sites uses seven layers: a CSRF token, a honeypot field, a time trap, a rate limit per IP address, strict server side validation, an invisible CAPTCHA and PHPMailer for sending.

No single check stops every bot. Each layer catches a different kind of automated traffic, so together they keep junk out of your inbox without making real visitors solve puzzles.

This guide gives you working code for every layer, the complete `submit.php` at the end, and the mistakes that let spam through even on forms that look protected. Every PHP example here passes `php -l` on PHP 8.3, and the helper functions were run against test input before publishing.

## Why a plain PHP contact form gets spam

A bare HTML form with a PHP handler works the moment you upload it. It also has no idea whether the request came from a person or a script.

Bots look for exactly this pattern: a form whose `action` points at a PHP file with no checks in front of it. Most of them never load your page in a browser. They read the HTML, fill every field they find and send a POST request straight to the handler, sometimes hundreds of times an hour.

That is why client side checks such as `required` attributes or JavaScript validation do not protect you. They help real visitors fix typos, but a script that posts directly to `submit.php` skips them completely. If you want those browser checks anyway, our guide to [vanilla JavaScript form validation](/vanilla-javascript-form-validation/) covers them, but every rule must be repeated in PHP.

There is a second risk beyond annoying messages. A handler that passes visitor input into mail headers can be abused to send spam to other people through your server, which can get your domain blocklisted. The validation layer below closes that hole.

## The 7 layers at a glance

Here is what each layer stops and what it costs a real visitor. The cheap, invisible layers go first, so most bots are rejected before you ever call an outside service.

| Layer | What it stops | Friction for real visitors | Needs an outside service |
|---|---|---|---|
| CSRF token | Forged posts from other sites, scripts that never load the form | None | No |
| Honeypot field | Simple bots that fill every input | None | No |
| Time trap | Scripts that submit within a second of loading | None, unless someone submits in under 2 seconds | No |
| Rate limit per IP | Flooding from one address | None for normal use | No |
| Server side validation | Fake data, header injection, link spam | Clear error if a field is wrong | No |
| Invisible CAPTCHA | Smarter bots that pass the checks above | Very low, runs in the background | Yes (Google or Cloudflare) |
| PHPMailer over SMTP | Delivery problems, spoofed From addresses | None | Your mail server |

![Seven layers of a PHP contact form with spam protection, from CSRF token to PHPMailer](/images/infographics/ig-php-contact-form-spam-protection-1.webp)

## Step 1: Build the HTML form

Every protection lives in PHP, so the form itself stays simple. Save it as `form.php` rather than `.html`, because it needs a session to create the CSRF token and record when the page was loaded. The same session and CSRF pattern protects the login form in a full [PHP authentication system](/php-authentication-system/).

```php
<?php
session_start();
if (empty($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
}
$_SESSION['form_started'] = time();
?>
<form id="contact-form" action="submit.php" method="post">
  <input type="hidden" name="csrf_token" value="<?= htmlspecialchars($_SESSION['csrf_token']) ?>">

  <label for="name">Name</label>
  <input type="text" id="name" name="name" maxlength="100" required>

  <label for="email">Email</label>
  <input type="email" id="email" name="email" maxlength="254" required>

  <label for="message">Message</label>
  <textarea id="message" name="message" maxlength="5000" required></textarea>

  <div class="hp-field" aria-hidden="true">
    <label for="company_url">Company website</label>
    <input type="text" id="company_url" name="company_url" tabindex="-1" autocomplete="new-password">
  </div>

  <input type="hidden" name="captcha_token" id="captcha_token">
  <button type="submit">Send message</button>
</form>
```

Three extra pieces sit in this markup. The hidden `csrf_token` proves the post came from your page. The `company_url` field is the honeypot. The empty `captcha_token` field will hold the reCAPTCHA or Turnstile token.

Keep visible labels on every real field. A label tied to its input with `for` and `id` helps screen reader users and costs nothing; our guide to [accessible HTML forms](/accessible-html-forms-practical-guide/) explains the rest of that checklist.

## Step 2: Add a CSRF token

A cross site request forgery (CSRF) token is a random secret stored in the visitor's session and printed into the form. When the form comes back, PHP checks that the two values match. A bot posting directly to `submit.php` has no session and no token, so it fails at the first line.

The [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) describes this as the synchronizer token pattern. It says tokens should be unique per user session, secret and unpredictable, generated by a secure method. It also says the token should not be sent in a cookie for this pattern and must not appear in URLs or logs. `random_bytes(32)` gives you 64 hex characters from PHP's cryptographically secure generator, which covers the "unpredictable" part.

Check the token like this:

```php
<?php
$token = $_POST['csrf_token'] ?? '';
if (!is_string($token) || !hash_equals($_SESSION['csrf_token'] ?? '', $token)) {
    http_response_code(403);
    exit('This form has expired. Please reload the page and try again.');
}
```

Use `hash_equals()` instead of `===` or `!==`. The [PHP manual for hash_equals()](https://www.php.net/manual/en/function.hash-equals.php) explains that a normal comparison can leak the secret through timing, because its speed depends on where the first difference is. It also warns that the known secret must be the first argument and the user supplied string the second, which is the order used above.

OWASP treats SameSite cookies as defense in depth, not a replacement for a token. If your session cookie already uses `SameSite=Lax`, keep the token anyway.

## Step 3: Add a honeypot field

A honeypot is an input that real visitors never see, so they leave it empty. Many bots fill in every field they find in the HTML, and a filled honeypot gives them away.

```php
<?php
if (!empty($_POST['company_url'])) {
    fail_quietly();
}
```

How you hide the field matters. The [phpcaptcha.org honeypot tutorial](https://www.phpcaptcha.org/php-honeypot-tutorial) advises moving it off screen with absolute positioning instead of `display: none` or `visibility: hidden`, because modern bots check for those and skip such fields. Do not use `type="hidden"` for the same reason.

```css
.hp-field {
  position: absolute;
  left: -9999px;
}
```

The same tutorial suggests a name that looks like a real input, such as `company_url`, `phone_number`, `address2` or `fax`, and avoiding names like "honeypot" or "trap" that bots can pattern match. The attributes on the field each do a job:

| Attribute | Why it is there |
|---|---|
| `aria-hidden="true"` on the wrapper | Screen readers skip the field, so blind visitors never fill it by mistake |
| `tabindex="-1"` | Keyboard users cannot tab into it |
| `autocomplete="new-password"` | Stops browsers and password managers from autofilling it, which would cause false positives |
| A realistic `name` | Bots see an ordinary field worth filling |

When the honeypot is filled, do not show an error. The `fail_quietly()` function in the full code redirects to the normal thank you page, so the bot thinks it succeeded and learns nothing about which check caught it.

A honeypot alone is not enough. The [Akismet guide to stopping spam without CAPTCHA](https://akismet.com/blog/prevent-form-spam-without-captcha/) points out that advanced bots can detect and skip hidden fields, which is why the layers below exist.

## Step 4: Add a time trap

People need time to type a name, an email and a message. Scripts post within a fraction of a second of loading the form. A time trap rejects anything that arrives too fast, and anything that arrives hours later from a page left open or a copied form.

The phpcaptcha.org tutorial uses a 2 second minimum, noting that bots submit in under a second while humans take roughly 3 to 5 seconds even for short forms, and the 2 second floor leaves room for browser autofill. It rejects tokens older than 2 hours. This function uses the same limits:

```php
<?php
function is_too_fast(int $min_seconds = 2, int $max_seconds = 7200): bool
{
    $started = (int) ($_SESSION['form_started'] ?? 0);
    $elapsed = time() - $started;
    return $started === 0 || $elapsed < $min_seconds || $elapsed > $max_seconds;
}
```

The start time lives in the session, set by `form.php`, not in a hidden form field. A bot can edit a hidden field, but it cannot change your session data. A missing start time also counts as a failure, which catches scripts that never loaded the form.

## Step 5: Rate limit submissions by IP address

The checks so far stop simple bots. A determined script can still load the form properly and post again and again from one address. Limiting each IP address to 5 messages per hour stops that flood, and no real visitor sends a contact form that often.

This version needs no database. It keeps one small JSON file per IP address in the system temp folder:

```php
<?php
function is_rate_limited(string $ip, int $max = 5, int $window = 3600): bool
{
    $file = sys_get_temp_dir() . '/contact_rate_' . hash('sha256', $ip) . '.json';
    $fp = fopen($file, 'c+');
    if ($fp === false) {
        return false; // fail open so real visitors are never locked out by a disk error
    }
    flock($fp, LOCK_EX);
    $now  = time();
    $hits = json_decode(stream_get_contents($fp) ?: '[]', true) ?: [];
    $hits = array_values(array_filter($hits, fn($t) => $now - $t < $window));
    $limited = count($hits) >= $max;
    if (!$limited) {
        $hits[] = $now;
    }
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, json_encode($hits));
    flock($fp, LOCK_UN);
    fclose($fp);
    return $limited;
}
```

The original version of this guide read and wrote the file without a lock. Two requests arriving at the same moment could both read the old list and both get through. `flock()` makes each request wait its turn, so a burst of parallel posts is counted correctly. In our test, the sixth and seventh calls from the same address within the hour returned `true`.

Rate limiting has a known gap. Akismet notes that it fails against spam spread across many IP addresses, which is exactly what the CAPTCHA layer handles. If you need limits on more than a contact form, our guide to [PHP rate limiting](/php-rate-limiting/) covers sliding windows and Redis. To clear out old rate limit files, schedule a cleanup script with [PHP cron jobs](/php-cron-jobs/).

Behind Cloudflare or another proxy, `$_SERVER['REMOTE_ADDR']` is the proxy's address, not the visitor's. Read the real IP from the header your proxy documents, and only trust that header when the request really came through the proxy.

## Step 6: Validate and sanitize every field on the server

Validation decides whether a value is acceptable. Cleaning makes sure it cannot break anything later. Both must happen in PHP, because bots skip the browser.

```php
<?php
function clean_line(string $key, int $max): string
{
    $raw   = $_POST[$key] ?? '';
    $value = is_string($raw) ? trim($raw) : '';
    $value = str_replace(["\r", "\n"], ' ', $value); // no line breaks, so no header injection
    return mb_substr($value, 0, $max);
}

function clean_text(string $key, int $max): string
{
    $raw = $_POST[$key] ?? '';
    return is_string($raw) ? mb_substr(trim($raw), 0, $max) : '';
}

$name    = clean_line('name', 100);
$email   = filter_var(clean_line('email', 254), FILTER_VALIDATE_EMAIL);
$message = clean_text('message', 5000);
if ($name === '' || $email === false || mb_strlen($message) < 10) {
    http_response_code(422);
    exit('Please fill in your name, a valid email and a message of at least 10 characters.');
}
```

A few details here matter more than they look. The `is_string()` check stops a bot from sending `name[]=x` to turn a field into an array and trigger warnings. Removing `\r` and `\n` from single line fields blocks email header injection, where an attacker hides an extra `Bcc:` line inside the name or email field. In testing, `"Bob\r\nBcc: x@y.z"` came out as one harmless line. The length caps match the `maxlength` values in the form.

Notice that the message is not HTML escaped at this point. The email goes out as plain text, so escaping now would turn quotes into `&quot;` in your inbox. Escape when you output data into HTML, not when you receive it. Our longer guide to [validating and sanitizing user input in PHP forms](/validating-and-sanitizing-user-input-in-php-forms/) explains that rule in detail. If your form also accepts attachments, follow our [PHP file upload security](/php-file-upload-security/) steps, because a file field needs its real content checked, not just its name.

### Add a simple content filter

Some spam is typed or pasted by people, so it passes every bot check. The [WebAIM article on spam free accessible forms](https://webaim.org/blog/spam_free_accessible_forms/) suggests flagging messages with spam like terms, many links or header injection attempts. A small link filter catches most of it:

```php
<?php
function looks_like_spam(string $name, string $message): bool
{
    $links = preg_match_all('~https?://|www\.~i', $message);
    return $links > 2
        || preg_match('~https?://~i', $name) === 1
        || preg_match('~\[url=|<a\s~i', $message) === 1;
}
```

It flags more than two links, any link in the name field and BBCode or HTML link markup, which real visitors almost never type. Tune the limit to your audience. A web agency that receives briefs with several reference sites might allow five links.

## Step 7: Add an invisible CAPTCHA

The final layer sends a token from the browser to a CAPTCHA provider and asks whether the visitor looks human. Two invisible options work well with PHP: Google reCAPTCHA v3 and Cloudflare Turnstile.

According to the [reCAPTCHA v3 documentation](https://developers.google.com/recaptcha/docs/v3), v3 returns a score from 0.0 to 1.0, where 1.0 is very likely a good interaction and 0.0 is very likely a bot, and you can use a threshold of 0.5 by default. Tokens expire after two minutes, so Google says to call `execute` when the user takes the action, not when the page loads. Google's classic reCAPTCHA developer pages now carry a notice pointing to its Google Cloud documentation, so check there before building a new integration.

![Comparison of reCAPTCHA v3 and Cloudflare Turnstile for a PHP contact form](/images/infographics/ig-php-contact-form-spam-protection-2.webp)

### The browser side for reCAPTCHA v3

Load the script with your site key and request a token only when the visitor submits:

```html
<script src="https://www.google.com/recaptcha/api.js?render=YOUR_SITE_KEY"></script>
<script>
document.getElementById('contact-form').addEventListener('submit', function (e) {
  e.preventDefault();
  var form = this;
  grecaptcha.ready(function () {
    grecaptcha.execute('YOUR_SITE_KEY', {action: 'contact'}).then(function (token) {
      document.getElementById('captcha_token').value = token;
      form.submit();
    });
  });
});
</script>
```

Calling `form.submit()` inside the handler does not fire the submit event again, so there is no loop. The action name `contact` matters: Google says to check that the action in the response matches the one you expect.

### Verify the token on the server with a POST request

The [Google verification guide](https://developers.google.com/recaptcha/docs/verify/) says to send a POST request to `https://www.google.com/recaptcha/api/siteverify` with your `secret`, the visitor's `response` token and optionally `remoteip`. Each token can be verified only once, to prevent replay attacks.

The first version of this article built a GET URL with `file_get_contents()`. That is the wrong method, and it can put your secret key into server logs. This version uses cURL with POST and works for both providers:

```php
<?php
function siteverify(string $url, string $secret, string $token): array
{
    if ($secret === '' || $token === '') {
        return [];
    }
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_POSTFIELDS     => http_build_query([
            'secret'   => $secret,
            'response' => $token,
            'remoteip' => $_SERVER['REMOTE_ADDR'] ?? '',
        ]),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 10,
    ]);
    $body = curl_exec($ch);
    $data = is_string($body) ? json_decode($body, true) : null;
    return is_array($data) ? $data : [];
}

function verify_recaptcha(string $token, string $secret, string $host): bool
{
    $r = siteverify('https://www.google.com/recaptcha/api/siteverify', $secret, $token);
    return ($r['success'] ?? false) === true
        && ($r['action'] ?? '') === 'contact'
        && ($r['hostname'] ?? '') === $host
        && (float) ($r['score'] ?? 0) >= 0.5;
}

function verify_turnstile(string $token, string $secret, string $host): bool
{
    $r = siteverify('https://challenges.cloudflare.com/turnstile/v0/siteverify', $secret, $token);
    return ($r['success'] ?? false) === true
        && ($r['hostname'] ?? '') === $host;
}
```

Checking `success` alone is a common mistake. Google's v3 docs say to check that the `action` matches the one you expect, and the `hostname` field tells you which site the token was solved on, so both checks belong next to the score.

### reCAPTCHA v3 or Cloudflare Turnstile?

The [Turnstile server side validation docs](https://developers.cloudflare.com/turnstile/get-started/server-side-validation/) describe a very similar API: a POST to `https://challenges.cloudflare.com/turnstile/v0/siteverify` with `secret`, `response` and optional `remoteip`. Turnstile tokens are valid for 300 seconds and are meant for one validation. Reuse returns the error `timeout-or-duplicate`.

| | reCAPTCHA v3 | Cloudflare Turnstile |
|---|---|---|
| Result | Score from 0.0 to 1.0 | `success` true or false |
| Token lifetime | 2 minutes | 300 seconds |
| Single use | Yes | Yes (reuse returns `timeout-or-duplicate`) |
| Fields to check | `success`, `score`, `action`, `hostname` | `success`, `hostname`, optional `action` |
| Tuning needed | Yes, adjust the score threshold to your traffic | No score to tune |

Pick one, not both. If your site already runs behind Cloudflare, Turnstile keeps everything in one dashboard. If you already use Google tools and want a score you can tune, reCAPTCHA v3 fits. With either one, store the secret key in an environment variable, never in the code or the repository.

## Step 8: Send the message with PHPMailer

Only a message that passed every check gets sent. Use [PHPMailer](https://github.com/PHPMailer/PHPMailer), installed with `composer require phpmailer/phpmailer`, rather than PHP's `mail()` function. PHPMailer's README recommends avoiding `mail()` where possible and sending through SMTP instead, and it lists protection against header injection attacks among its features.

```php
<?php
use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\Exception;

function send_contact_email(string $name, string $email, string $message): bool
{
    $mail = new PHPMailer(true);
    try {
        $mail->isSMTP();
        $mail->Host       = getenv('SMTP_HOST') ?: '';
        $mail->SMTPAuth   = true;
        $mail->Username   = getenv('SMTP_USER') ?: '';
        $mail->Password   = getenv('SMTP_PASS') ?: '';
        $mail->SMTPSecure = PHPMailer::ENCRYPTION_SMTPS;
        $mail->Port       = 465;
        $mail->CharSet    = 'UTF-8';
        $mail->setFrom('forms@example.com', 'Website contact form');
        $mail->addAddress('hello@example.com');
        $mail->addReplyTo($email, $name);
        $mail->Subject = 'New contact form message from ' . $name;
        $mail->Body    = "Name: $name\nEmail: $email\n\n$message";
        $mail->send();
        return true;
    } catch (Exception $e) {
        error_log('Contact form mail error: ' . $mail->ErrorInfo);
        return false;
    }
}
```

The From address is always your own domain, and the visitor's address goes into Reply-To. If you put the visitor's address in From, your server is claiming to send mail for Gmail or Yahoo, and SPF, DKIM and DMARC checks can push the message into spam or reject it. With Reply-To, you still answer the visitor with one click.

Port 465 goes with `ENCRYPTION_SMTPS`. The PHPMailer README notes that port 587 is the usual choice with STARTTLS. For more on SMTP settings, debugging and retries, see our guide to [send email code in PHP](/send-email-code-in-php/).

## Full PHP contact form code with spam protection

Put the functions from Steps 3 to 8 in one file called `spam_checks.php`, with the two `use` lines at the top. Then `submit.php` runs the layers in order, cheapest first:

```php
<?php
declare(strict_types=1);
session_start();
require __DIR__ . '/vendor/autoload.php';
require __DIR__ . '/spam_checks.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    exit;
}

// Layer 1: CSRF token must match the one in the session
$token = $_POST['csrf_token'] ?? '';
if (!is_string($token) || !hash_equals($_SESSION['csrf_token'] ?? '', $token)) {
    http_response_code(403);
    exit('This form has expired. Please reload the page and try again.');
}

// Layer 2: honeypot must be empty
if (!empty($_POST['company_url'])) {
    fail_quietly();
}

// Layer 3: time trap, at least 2 seconds and at most 2 hours on the page
if (is_too_fast()) {
    fail_quietly();
}

// Layer 4: max 5 messages per IP per hour
if (is_rate_limited($_SERVER['REMOTE_ADDR'] ?? 'unknown')) {
    http_response_code(429);
    exit('Too many messages from your connection. Please try again later.');
}

// Layer 5: validate and clean every field on the server
$name    = clean_line('name', 100);
$email   = filter_var(clean_line('email', 254), FILTER_VALIDATE_EMAIL);
$message = clean_text('message', 5000);
if ($name === '' || $email === false || mb_strlen($message) < 10) {
    http_response_code(422);
    exit('Please fill in your name, a valid email and a message of at least 10 characters.');
}
if (looks_like_spam($name, $message)) {
    fail_quietly();
}

// Layer 6: invisible CAPTCHA (swap in verify_turnstile() if you use Turnstile)
$captcha = $_POST['captcha_token'] ?? '';
if (!is_string($captcha) || !verify_recaptcha($captcha, getenv('RECAPTCHA_SECRET') ?: '', 'www.example.com')) {
    fail_quietly();
}

// Layer 7: send with PHPMailer, then clear the start time so a replay fails the time trap
unset($_SESSION['form_started']);
if (send_contact_email($name, $email, $message)) {
    header('Location: /thank-you/');
    exit;
}
http_response_code(500);
exit('Sorry, your message could not be sent. Please email us directly.');
```

And the quiet rejection helper:

```php
<?php
function fail_quietly(): void
{
    // Bots get a normal looking "thank you" page and learn nothing
    header('Location: /thank-you/');
    exit;
}
```

The order is deliberate. The CSRF, honeypot and time checks cost nothing, so they reject most bots before PHP touches the disk for the rate limit or calls Google or Cloudflare. Real visitors who make a mistake get a clear message, while bots get a fake success. Replace `www.example.com`, the two email addresses and the environment variable names with your own.

Traversy Media's PHP Front To Back series walks through a basic contact form handler, which is a good starting point to compare with the layered version above.

<iframe src="https://www.youtube.com/embed/tJ5eUgOxITE" title="PHP Front To Back, PHP Contact Form" width="560" height="315" style="max-width:100%;border:0" loading="lazy" allowfullscreen></iframe>

## Testing checklist before you go live

Run through these tests once on staging and again on the live site:

1. Submit the form normally. The message should arrive, and Reply-To should be the address you typed.
2. Fill the honeypot using the browser dev tools and submit. You should see the thank you page, but no email should arrive.
3. Submit within a second of loading, for example with a saved autofill and a fast click. It should be dropped quietly.
4. Post to `submit.php` with `curl` and no session. You should get a 403.
5. Send six messages within an hour from the same connection. The sixth should get the 429 message.
6. Put a line break and `Bcc:` into the name field with dev tools. The email should show it on one line, with no extra recipient.
7. Paste three links into the message. It should be dropped quietly.
8. Temporarily set the score threshold to 1.0 and confirm the CAPTCHA layer blocks the message, then set it back.
9. Stop the SMTP server or use a wrong password and confirm the visitor sees the error message and `error_log` records the reason.

Log rejected submissions for the first few weeks, with the layer that stopped them. That short log shows whether each check is catching anything, and whether a real visitor ever gets blocked by mistake. For production logging, our guide to [PHP error logging and monitoring](/php-error-logging-and-monitoring/) covers where those logs should go.

## Common mistakes that let spam through

These are the errors we see most often in PHP contact form code, including one in the first version of this article:

- A broken CSRF check. The original code read `$_POST['csrf_token' ?? '']`, which puts the null coalescing operator in the wrong place, so a missing token raised a warning instead of a clean rejection. The correct form is `$_POST['csrf_token'] ?? ''`, compared with `hash_equals()`.
- Comparing secrets with `===`. It works, but it leaks timing information. Use `hash_equals()` with the secret first.
- Verifying reCAPTCHA with a GET request, or checking only `success`. Use POST, then check score, action and hostname.
- Hiding the honeypot with `type="hidden"` or `display: none`. Smart bots skip those. Move it off screen instead.
- Naming the honeypot "honeypot". Bots pattern match obvious names.
- Putting the visitor's email in the From header. It fails SPF and DMARC and lands in spam. Use Reply-To.
- Telling bots which check failed. A detailed error teaches a script how to adjust. Keep bot rejections silent and errors for real visitors general.
- Escaping input with `htmlspecialchars()` before sending a plain text email. Your inbox fills with `&amp;` and `&#039;`. Escape on output to HTML only.
- Trusting `REMOTE_ADDR` behind a proxy. Every visitor shares the proxy's IP, so one bot can lock everyone out of the form.
- Hard coding the CAPTCHA secret or SMTP password in PHP files that end up in a public repository. Use environment variables.
- Never revisiting the reCAPTCHA threshold. 0.5 is Google's default, not a fixed rule. Check your logs and adjust.

## FAQ about PHP contact form spam protection

### How do I stop spam on my PHP contact form without CAPTCHA?

Combine a CSRF token, a honeypot field, a time trap, a rate limit per IP and server side validation with a link filter. WebAIM reports that techniques like these cut bot submissions by about 99% on generic forms, though it warns they mainly stop bots, not determined humans. Add an invisible CAPTCHA only if spam still gets through.

### Is a honeypot field enough on its own?

No. It stops simple bots that fill every field, but advanced bots can detect hidden fields and skip them. Pair it with a time trap and rate limiting, which catch different kinds of automated traffic.

### Does a PHP contact form with spam protection need a database?

No. The rate limit in this guide uses one small file per IP address in the system temp folder, and the CSRF token and time trap use the PHP session. That is enough for small and medium sites. If you later save each message in MySQL, insert it with [PHP PDO prepared statements](/php-pdo-prepared-statements/) so form input is never run as SQL.

### Will reCAPTCHA v3 show a checkbox to visitors?

No. Version 3 runs in the background and returns a score between 0.0 and 1.0. Your PHP code decides what to do with that score, so visitors never click a checkbox or pick images.

### What is a good reCAPTCHA v3 score threshold?

Google's documentation says you can use 0.5 by default. Start there, log the scores of real messages for a few weeks, and raise or lower the threshold based on what you see.

### Is a CSRF token really needed for a simple contact form?

Yes. Without it, another site can make a visitor's browser post to your form, and scripts can post to your handler without ever loading the page. The token blocks both, and it costs nothing for real visitors.

### Why do I still get spam after adding reCAPTCHA?

Usually because the server side check is incomplete. Make sure you verify every token by POST, check `action` and `hostname` as well as `success`, and that a missing token counts as a failure. Some spam is typed by real people, which a link filter catches better than a CAPTCHA.
