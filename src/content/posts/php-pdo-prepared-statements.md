---
title: "PHP PDO Prepared Statements: Complete Guide With Examples"
slug: "php-pdo-prepared-statements"
date: "2026-08-26T11:10:34"
updated: "2026-12-07T08:55:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "development"
description: "PHP PDO prepared statements explained with tested code: SELECT, INSERT, IN, LIKE and LIMIT, bindParam vs bindValue, transactions and a live SQL injection test."
focusKeyword: "php pdo prepared statements"
takeaways:
  - "A prepared statement sends the SQL template first and the values later, so user input is treated as data and never runs as SQL."
  - "PDO_MYSQL emulates prepares by default. Set ATTR_EMULATE_PREPARES to false for native binding and put charset=utf8mb4 in the DSN."
  - "Placeholders replace whole values only. Table names, column names and ASC or DESC need an allow list in your own code."
  - "IN lists need one ? per item, LIKE wildcards go in the bound value, and LIMIT values should be bound as PDO::PARAM_INT."
  - "In our test, the payload x' OR '1'='1 returned 2 rows from a concatenated query and 0 rows from a prepared one."
image: "/wp-content/uploads/2026/08/php-pdo-prepared-statements.webp"
imageAlt: "php pdo prepared statements"
words: 2842
views: 60
kind: "guide"
format: "md"
---

PHP PDO prepared statements stop SQL injection by keeping the query and the data apart. You send the SQL template with placeholders through `prepare()`, then send the values through `execute()`, and the database treats those values as plain data whatever they contain.

This guide covers the whole job: a safe connection, both placeholder styles, `bindParam()` versus `bindValue()`, the awkward cases (IN lists, LIKE searches, LIMIT), fetch modes, transactions and error handling. Every PHP example was run on PHP 8.3 against an in memory SQLite database, and the outputs shown are the real ones.

## What PHP PDO prepared statements are

A prepared statement is a reusable SQL template. The [PHP manual on prepared statements](https://php.net/manual/pdo.prepared-statements.php) names two benefits: the database parses and plans the query once and can run it many times with different values, and parameters are quoted for you, so code that only uses prepared statements is protected from SQL injection.

The catch is in that last condition. Any SQL you still build from raw input stays vulnerable, prepared statement or not.

A raw query built by gluing a variable into a SQL string asks the database to read user input as part of the command. With a prepared statement the structure reaches the database first and is fixed. The values arrive afterwards, and nothing in them can change what the query does.

The [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) puts parameterized queries first among its defenses. Second is a strict allow list for structural parts such as table names, column names and sort direction. Manual escaping comes last, and OWASP calls it "STRONGLY DISCOURAGED".

SQL injection has its own weakness entry, [CWE-89](https://cwe.mitre.org/data/definitions/89.html), which MITRE lists in its 2025 CWE Top 25 Most Dangerous Software Weaknesses. In the OWASP Top 10 for 2025, Injection sits at A05, [down from #3 in 2021](https://about.gitlab.com/blog/2025-owasp-top-10-whats-changed-and-why-it-matters/).

![Six steps showing how a PHP PDO prepared statement runs, from connect and prepare to execute and fetch](/images/infographics/ig-php-pdo-prepared-statements-1.webp)

## Connect to MySQL with a safe DSN and options

The DSN tells PDO which driver to use, where the server is and which character set to talk in. Set the charset in the DSN itself; the [PHP Delusions PDO tutorial](https://phpdelusions.net/pdo) calls this the proper way to do it.

```php
<?php
$dsn = 'mysql:host=127.0.0.1;dbname=app;charset=utf8mb4';
$password = getenv('DB_PASSWORD') ?: '';

$pdo = new PDO($dsn, 'app_user', $password, [
    PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    PDO::ATTR_EMULATE_PREPARES   => false,
]);
```

What each option does:

| Option | What it does | Why set it |
|---|---|---|
| `ATTR_ERRMODE => ERRMODE_EXCEPTION` | Throws a `PDOException` when a query fails | It is the default since PHP 8.0, but setting it makes the code safe on any version and clear to readers |
| `ATTR_DEFAULT_FETCH_MODE => FETCH_ASSOC` | Rows come back as arrays keyed by column name | Saves passing a mode to every `fetch()` call |
| `ATTR_EMULATE_PREPARES => false` | Asks MySQL to prepare the statement natively | PDO_MYSQL emulates by default, which causes the LIMIT problem and loose types |
| `charset=utf8mb4` in the DSN | Sets the connection character set | Full Unicode, set at the point of connection |

According to the [PDO error handling page](https://www.php.net/manual/en/pdo.error-handling.php), `ERRMODE_EXCEPTION` became the default in PHP 8.0.0. Before that the default was `ERRMODE_SILENT`, where a failed query just returned false. The same page says the PDO constructor always throws a `PDOException` if the connection fails, whatever error mode is set.

### Emulated versus native prepares

The [PDO_MYSQL driver page](https://www.php.net/manual/en/ref.pdo-mysql.php) says it plainly: "PDO_MYSQL uses emulated prepares by default." With emulation on, PDO builds the final query string on the PHP side and sends that.

The [PDO::setAttribute() page](https://php.net/manual/en/pdo.setattribute.php) explains the switch. With `ATTR_EMULATE_PREPARES` set to false, PDO tries a native prepare and falls back to emulation only if the driver cannot prepare that query. The attribute is available for the OCI, Firebird and MySQL drivers.

Two practical effects push us to turn emulation off. PHP Delusions notes that under emulation, values passed to `execute()` become quoted strings, which breaks `LIMIT ?`. It also notes that before PHP 8.3, emulated mode returned every value as a string; since PHP 8.3, integers and floats come back with their proper types.

The [PDO::prepare() manual](https://www.php.net/manual/en/pdo.prepare.php) adds one more detail: emulated statements do not talk to the server at prepare time, so `prepare()` does not check the SQL. You only find the error on `execute()`.

### New in PHP 8.4: PDO::connect()

PHP 8.4 added [PDO::connect()](https://www.php.net/manual/en/pdo.connect.php). It returns a driver specific subclass, such as `Pdo\Mysql`, when one exists, or a generic PDO object otherwise. Prepared statements work exactly the same on it.

```php
<?php
$password = getenv('DB_PASSWORD') ?: '';
$pdo = PDO::connect('mysql:host=127.0.0.1;dbname=app;charset=utf8mb4', 'app_user', $password, [
    PDO::ATTR_EMULATE_PREPARES => false,
]);
echo get_class($pdo); // Pdo\Mysql
```

The old `PDO::MYSQL_ATTR_*` constants are now aliases of the `Pdo\Mysql::ATTR_*` constants, and the driver page marks them deprecated as of PHP 8.5.0. New code on PHP 8.4 or later can use the `Pdo\Mysql` names directly.

## Positional versus named placeholders

PDO has two placeholder styles: question marks (`?`) and names (`:name`). The manual is clear that you cannot use both in the same statement.

```php
<?php
// positional placeholders, values passed in order
$stmt = $pdo->prepare('SELECT * FROM orders WHERE status = ? AND total > ?');
$stmt->execute(['shipped', 100]);

// named placeholders, order does not matter
$stmt = $pdo->prepare('SELECT * FROM orders WHERE status = :status AND total > :total');
$stmt->execute(['status' => 'shipped', 'total' => 100]);
```

| | Positional `?` | Named `:name` |
|---|---|---|
| Best for | Short queries with one to three values | Longer queries where the key explains each value |
| Order of values | Must match the order of `?` marks | Any order |
| Array keys | None, a plain list | Name with or without the leading colon |
| Same marker twice | Each `?` is a separate value | Not allowed unless emulation is on |

Two rules from the PDO::prepare() page catch people out. You need a unique marker for each value, so `:id` cannot appear twice with native prepares. And a marker stands for a complete data literal only, never part of one, a keyword or an identifier.

Since PHP 7.4 a literal question mark can be written as `??`. Since PHP 8.4, PDO uses driver specific SQL parsers to find markers. A `?` or `:name` inside a string literal or comment is no longer mistaken for a placeholder.

Everything here works the same against MariaDB, because it uses the same PDO_MYSQL driver.

## bindParam vs bindValue vs execute(array)

There are three ways to give PDO its values. Most code only needs the third.

| Method | How it binds | Use it when |
|---|---|---|
| `execute([...])` | Passes all values at once | Almost always: short and clear |
| `bindValue(':x', $v, PDO::PARAM_INT)` | Copies the value now, and accepts literals | You need a type, such as an integer for LIMIT |
| `bindParam(':x', $var)` | Binds the variable by reference, read at `execute()` | You run the same statement in a loop and change the variable |

The [bindValue() manual](https://www.php.net/manual/en/pdostatement.bindvalue.php) sets the default type to `PDO::PARAM_STR`. The [bindParam() manual](https://www.php.net/manual/fr/pdostatement.bindparam.php) explains that the variable is bound by reference and only read when `execute()` runs. That is why `bindParam()` cannot take a literal or a function result.

Here is the by reference behaviour in a tested example:

```php
<?php
$stmt = $pdo->prepare('SELECT COUNT(*) FROM users WHERE status = :status');
$status = 'active';
$stmt->bindParam(':status', $status, PDO::PARAM_STR);
$stmt->execute();
echo 'active: ' . $stmt->fetchColumn() . "\n";   // active: 3

$status = 'pending';
$stmt->execute();                                // no new bind needed
echo 'pending: ' . $stmt->fetchColumn() . "\n";  // pending: 0
```

One warning from the manual's user notes: `PDO::PARAM_INT` does not validate input. The string `'1a'` binds and is treated as `1`. Validate before you bind.

## PHP PDO prepared statements examples: SELECT, INSERT, UPDATE, DELETE

Each example below was run exactly as written.

### SELECT one row

```php
<?php
$stmt = $pdo->prepare('SELECT id, username, email FROM users WHERE email = ?');
$stmt->execute(['asha@example.com']);
$user = $stmt->fetch();

if ($user === false) {
    echo "No user found\n";
} else {
    echo "Found: {$user['username']}\n";
}
```

`fetch()` returns false when there is no row, so check for that, not for an empty array.

### INSERT and get the new ID

```php
<?php
$stmt = $pdo->prepare('INSERT INTO users (username, email, status) VALUES (:username, :email, :status)');
$stmt->execute(['username' => 'asha', 'email' => 'asha@example.com', 'status' => 'active']);
$newId = $pdo->lastInsertId();
echo "New user id: $newId\n";  // New user id: 1
```

To insert many rows, prepare once and call `execute()` in a loop. This is the reuse the PHP manual describes.

```php
<?php
$stmt = $pdo->prepare('INSERT INTO users (username, email, status) VALUES (?, ?, ?)');
foreach ([['kiran', 'kiran@example.com', 'active'], ['neha', 'neha@example.com', 'pending']] as $row) {
    $stmt->execute($row);
}
```

### UPDATE and DELETE with rowCount()

```php
<?php
$stmt = $pdo->prepare('UPDATE users SET status = :status WHERE id = :id');
$stmt->execute(['status' => 'active', 'id' => 2]);
echo 'Rows updated: ' . $stmt->rowCount() . "\n";  // Rows updated: 1

$stmt = $pdo->prepare('DELETE FROM users WHERE id = ?');
$stmt->execute([999]);
echo 'Rows deleted: ' . $stmt->rowCount() . "\n";  // Rows deleted: 0
```

The [rowCount() manual](https://php.net/manual/en/pdostatement.rowcount.php) says it returns rows affected by the last DELETE, INSERT or UPDATE. For SELECT the behaviour is undefined and differs by driver, so do not rely on it to count results. Fetch the rows, or run `SELECT COUNT(*)`.

## The tricky cases: IN, LIKE and LIMIT

Each of these looks as if it should take one placeholder, and none of them does.

![Comparison of what a PDO placeholder can bind, such as values in WHERE, IN, LIKE and LIMIT, and what needs an allow list, such as table and column names](/images/infographics/ig-php-pdo-prepared-statements-2.webp)

### IN clause with an array

The manual says it directly: you cannot bind multiple values to a single parameter in an `IN()` clause. Build one `?` per item instead. Only question marks go into the SQL string; the values still go through `execute()`.

```php
<?php
$ids = [1, 3];
$in  = implode(',', array_fill(0, count($ids), '?'));
$stmt = $pdo->prepare("SELECT username FROM users WHERE id IN ($in)");
$stmt->execute($ids);
echo implode(',', $stmt->fetchAll(PDO::FETCH_COLUMN));  // asha,meera
```

Check that the array is not empty first, or the query ends up with nothing inside `IN ()`.

### LIKE with wildcards

A placeholder cannot sit inside quotes, so `LIKE '%:term%'` fails. Put the `%` in the value you bind:

```php
<?php
$search = 'ra';
$stmt = $pdo->prepare('SELECT username FROM users WHERE username LIKE ?');
$stmt->execute(['%' . $search . '%']);
echo implode(',', $stmt->fetchAll(PDO::FETCH_COLUMN));  // ravi,meera
```

Binding does not escape `%` or `_` inside the user's text, as a highly voted note on the bindValue() page points out. A search for `_` would match every row. If that matters, escape them and declare the escape character:

```php
<?php
$escaped = addcslashes($search, '%_\\');
$stmt = $pdo->prepare("SELECT username FROM users WHERE username LIKE ? ESCAPE '\\'");
$stmt->execute(['%' . $escaped . '%']);
```

### LIMIT and OFFSET

With emulation on in MySQL, `execute([10])` sends `LIMIT '10'` and the query fails. Turn emulation off, or bind the values as integers:

```php
<?php
$limit = 2;
$offset = 0;
$stmt = $pdo->prepare('SELECT username FROM users ORDER BY id LIMIT :limit OFFSET :offset');
$stmt->bindValue(':limit', $limit, PDO::PARAM_INT);
$stmt->bindValue(':offset', $offset, PDO::PARAM_INT);
$stmt->execute();
```

## Dynamic table names, columns and ORDER BY

Placeholders cannot hold identifiers. PHP Delusions says it directly: "PDO has no placeholder for identifiers (table and field names)." The top user note on the PDO::prepare() page explains why: the database plans the query at prepare time, so the structure must already be known.

OWASP's advice is to map the user's choice to a small set of values your application owns and reject anything else. For sort direction, map to the literal `ASC` or `DESC`.

```php
<?php
$allowedSort = ['username' => 'username', 'newest' => 'id DESC'];
$sortKey = $_GET['sort'] ?? 'newest';
$orderBy = $allowedSort[$sortKey] ?? $allowedSort['newest'];

$stmt = $pdo->prepare("SELECT username FROM users WHERE status = ? ORDER BY $orderBy");
$stmt->execute(['active']);
```

The user only picks a key. The SQL text always comes from the array in your code, so an unknown key falls back to the default.

## Proving prepared statements stop injection

To see the protection work, run a classic payload through both versions of the same query.

```php
<?php
function find_user_unsafe(PDO $pdo, string $username): array {
    // never do this: raw string concatenation, shown only to prove the point
    $sql = "SELECT * FROM users WHERE username = '$username'";
    return $pdo->query($sql)->fetchAll(PDO::FETCH_ASSOC);
}

function find_user_safe(PDO $pdo, string $username): array {
    $stmt = $pdo->prepare('SELECT * FROM users WHERE username = :username');
    $stmt->execute(['username' => $username]);
    return $stmt->fetchAll(PDO::FETCH_ASSOC);
}

$payload = "x' OR '1'='1";
```

Against the concatenated query, that payload turns a search for one username into a condition that matches every row. Here is the real output with a two user table:

![Terminal output of injection_test.php: the unsafe query returns 2 rows for the payload, the prepared statement returns 0](/images/infographics/ig-php-pdo-prepared-statements-3.webp)

```text
Malicious input:      x' OR '1'='1
Unsafe query result:  2 row(s) returned
Safe query result:    0 row(s) returned
```

The unsafe version leaks every row. The prepared version returns nothing, because the database reads the payload as the literal text of a username that does not exist. OWASP's cheat sheet uses the same kind of input, `tom' or '1'='1`, to show this.

## Choose a fetch mode that fits the next step

PDO can shape each row several ways. Picking the wrong one rarely causes a bug, just extra conversion code.

| Fetch mode | Shape returned | Good for |
|---|---|---|
| `FETCH_ASSOC` | Array keyed by column name | General use, the most common default |
| `FETCH_OBJ` | Plain `stdClass` object | Quick property access without a class |
| `FETCH_CLASS` | Instance of a named class | Mapping a row onto a domain object |
| `FETCH_COLUMN` | One value per row | A list of IDs or names |
| `FETCH_KEY_PAIR` | `[first column => second column]` | Dropdowns and lookup maps |

For a single value, such as a count, use `fetchColumn()`. A tested `FETCH_KEY_PAIR` call on our sample table returned `{"1":"asha","2":"ravi","3":"meera"}`.

Setting `PDO::ATTR_DEFAULT_FETCH_MODE` at connection time means `fetch()` and `fetchAll()` behave the same everywhere without repeating the mode.

## Wrap multi step writes in a transaction

Some writes only make sense together. Moving money between two accounts is the classic case: both balances change, or neither does.

```php
<?php
function transfer(PDO $pdo, string $from, string $to, int $amount): void {
    $pdo->beginTransaction();
    try {
        $pdo->prepare('UPDATE accounts SET balance = balance - :amt WHERE name = :name')
            ->execute(['amt' => $amount, 'name' => $from]);
        $pdo->prepare('UPDATE accounts SET balance = balance + :amt WHERE name = :name')
            ->execute(['amt' => $amount, 'name' => $to]);
        $pdo->commit();
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
```

We simulated a failure after the first update and before the second. The rollback put both balances back:

![Terminal output of transaction_test.php: a transfer fails partway, rolls back, and both balances stay at alice 500 and bob 100](/images/infographics/ig-php-pdo-prepared-statements-4.webp)

```text
Before transfer:  alice=500  bob=100
Transfer failed (payment gateway timeout), rolled back.
After rollback:   alice=500  bob=100
```

Without the transaction, Alice would have been debited and Bob never credited, with nothing to show that it happened.

The PDO_MYSQL page has two warnings. Some MySQL storage engines do not support transactions, and MySQL will still pretend the transaction started. Any DDL statement, such as `CREATE TABLE`, also commits a pending transaction implicitly. Use InnoDB tables, as PHP Delusions recommends.

## Handle errors without leaking database details

A `PDOException` message often names the table and columns involved. That belongs in your log, not in a response to the user.

```php
<?php
function find_order(PDO $pdo, int $id): ?array {
    try {
        $stmt = $pdo->prepare('SELECT id, total, status FROM orders WHERE id = ?');
        $stmt->execute([$id]);
        $row = $stmt->fetch(PDO::FETCH_ASSOC);
        return $row === false ? null : $row;
    } catch (PDOException $e) {
        error_log('Order lookup failed: ' . $e->getMessage());
        http_response_code(500);
        echo json_encode(['error' => 'Something went wrong. Please try again.']);
        exit;
    }
}
```

When we ran this against a database with no `orders` table, the user got the generic JSON message and the log got the real cause: `SQLSTATE[HY000]: General error: 1 no such table: orders`.

PHP Delusions goes further and advises against wrapping every query in try and catch just to report errors. Set `display_errors` off and `log_errors` on in production, and catch only where you can actually do something. Our guide to [PHP error logging and monitoring](/php-error-logging-and-monitoring/) covers that setup, and [building a REST API in PHP without a framework](/rest-api-in-php-without-a-framework/) shows a consistent JSON error shape that never exposes exception text.

## PDO vs mysqli for prepared statements

Both extensions support server side prepared statements. The PHP manual's [Choosing an API](https://www.php.net/manual/en/mysqlinfo.api.choosing.php) page lists both as active and recommended for new projects, and calls their performance "about the same".

| Feature | mysqli | PDO_MySQL |
|---|---|---|
| Server side prepared statements | Yes | Yes |
| Client side (emulated) prepared statements | No | Yes |
| Procedural interface | Yes | No |
| Async queries with mysqlnd | Yes | No |
| Works with other databases (SQLite, PostgreSQL) | No | Yes |
| Supports all MySQL 5.1+ features | Yes | Most |

PDO's named placeholders and its single API across drivers are why many teams choose it. mysqli makes sense if you need asynchronous queries or every MySQL specific feature.

## Test query code without a live MySQL server

PDO uses the same interface whatever driver sits behind it. Point the DSN at `sqlite::memory:` in tests and you get a real, disposable database for checking prepared statement code.

```php
<?php
$pdo = new PDO('sqlite::memory:', null, null, [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
$pdo->exec('CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT)');
```

Every output in this article was produced this way. Keep MySQL specific behaviour, such as emulation and the LIMIT quirk, in a separate test against a real server.

## Checklist for safe PDO queries

1. Put `charset=utf8mb4` in the DSN and create one connection per request.
2. Set `ERRMODE_EXCEPTION`, a default fetch mode and `ATTR_EMULATE_PREPARES => false`.
3. Pass every value through a placeholder. No variables inside SQL strings except allow listed identifiers.
4. Use one `?` per item for IN lists, and refuse empty arrays.
5. Add `%` to the bound value for LIKE, and escape `%` and `_` when a literal match matters.
6. Bind LIMIT and OFFSET as `PDO::PARAM_INT`.
7. Map table names, columns and sort direction through an array in your code.
8. Wrap related writes in a transaction on InnoDB tables.
9. Log exception details and show users a generic message.
10. Validate input before the query too. Our guide to [validating and sanitizing user input in PHP forms](/validating-and-sanitizing-user-input-in-php-forms/) covers that step.

A prepared statement stops injection, but it will still store a value that is simply wrong, which is why step 10 matters.

## Common mistakes with PDO prepared statements

- Preparing a concatenated string. `$pdo->prepare("... WHERE id = $id")` has no protection at all. The value must go through a placeholder.
- Quoting the placeholder. `WHERE email = ':email'` compares against the literal text `:email`. Write `:email` with no quotes.
- Reusing a named placeholder. With native prepares, `:term` used twice fails. Use `:term1` and `:term2`.
- Binding an array to one IN placeholder. It cannot work. Generate one `?` per item.
- Using rowCount() after SELECT. The result is driver dependent. Count the fetched rows or use `COUNT(*)`.
- Leaving emulation on and passing LIMIT through execute(). MySQL receives a quoted string and rejects it.
- Showing `$e->getMessage()` to users. It can reveal your schema.
- Trusting PDO::PARAM_INT to validate. It casts silently, so `'1a'` becomes `1`.
- Building the PDO object again for every query. Connect once and pass the object around.

Long running scripts benefit from the same setup. The [PHP cron jobs](/php-cron-jobs/) guide covers scheduled queries, and if a script reads the same reference data again and again, [caching database queries in PHP with Redis](/caching-database-queries-in-php-with-redis/) is the next step. For login code, the [PHP authentication system](/php-authentication-system/) guide uses these same prepared statement patterns.

## FAQ about PHP PDO prepared statements

### Are PHP PDO prepared statements enough to stop SQL injection?

Yes, for every value you bind as a parameter. The query structure, including table names, column names and sort direction, still has to come from your code or an allow list. OWASP also recommends least privilege database accounts as an extra layer.

### What is the difference between bindParam and bindValue in PDO?

`bindValue()` copies the value at the moment you call it and accepts literals. `bindParam()` binds a variable by reference and reads it only when `execute()` runs, so changing the variable changes the next execution.

### Should I use positional or named placeholders?

Either is equally safe. Positional `?` marks suit short queries, and named placeholders read better once a query has several values. You cannot mix the two styles in one statement.

### How do I use an array in an IN clause with PDO?

Build a string with one `?` per array item using `implode(',', array_fill(0, count($ids), '?'))`, put it inside `IN ()`, and pass the array to `execute()`. A single placeholder cannot hold a list.

### Why does LIMIT fail in a PDO prepared statement?

With emulated prepares on MySQL, values passed to `execute()` are sent as quoted strings, so you get `LIMIT '10'`. Set `ATTR_EMULATE_PREPARES` to false, or bind the value with `bindValue()` and `PDO::PARAM_INT`.

### Can I use a prepared statement for a table or column name?

No. Placeholders represent complete data values only, not identifiers or keywords. Check the name against a fixed list in your code and insert the approved version into the SQL.

### Is PDO or mysqli better for prepared statements?

Both support server side prepared statements and the PHP manual recommends both for new projects. PDO adds named placeholders and works with many databases. mysqli adds a procedural interface and asynchronous queries.
