---
title: "Vanilla JavaScript Form Validation: A Build Along Guide"
slug: "vanilla-javascript-form-validation"
date: "2026-08-30T01:33:07"
updated: "2027-01-02T12:56:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Vanilla JavaScript form validation built step by step: HTML rules, ValidityState messages, accessible errors, debounced checks and a safe submit."
focusKeyword: "vanilla javascript form validation"
takeaways:
  - "Write rules as HTML attributes first, then read each field's ValidityState in JavaScript to show your own plain language messages."
  - "The novalidate attribute hides the browser's error bubbles but keeps the constraint validation API and the :valid and :invalid pseudo classes working."
  - "Use setCustomValidity for rules HTML can't express, like matching passwords; an empty string clears the error."
  - "Debouncing the live check meant 12 typed keystrokes triggered just 1 email validation in our Chromium test."
  - "Client side checks only help the visitor. The server has to validate every field again, because a direct request skips your JavaScript."
image: "/wp-content/uploads/2026/08/vanilla-javascript-form-validation.webp"
imageAlt: "vanilla javascript form validation"
words: 2484
views: 44
kind: "guide"
format: "md"
---

Vanilla JavaScript form validation means checking a form's fields in the browser with no library: the rules live in HTML attributes, a small script reads the browser's own validity results, and your code decides when and how to show each error. This guide builds one signup form from start to finish, with a name, email, age, invite code, password and password confirmation.

We build it in seven steps. Each step adds one piece, and the full script is at the end of step 7. Every behaviour described below was checked in real Chromium through Playwright on 2 January 2027, and the earlier version of this guide tested its validator functions in Node and in a browser, so both sets of results are included.

## Why build form validation without a library

Most form plugins ship a fixed set of rules, a fixed error style and a chunk of JavaScript the page has to download before a single field can be checked. For four or five fields, that trade rarely makes sense.

Writing your own means every rule fits the exact fields on the page, the error markup matches your site's design, and there's no dependency to patch or replace when it stops being maintained. You also control when a field gets checked. A plugin that validates on every keystroke feels aggressive while someone is still halfway through typing a word, and a hand rolled version can wait for a natural pause.

None of it needs advanced JavaScript. The browser features used here, such as the `input` and `blur` events, have had reliable support in all major browsers for years, as [caniuse's data for the input event](https://caniuse.com/mdn-api_htmlinputelement_input_event) shows. A signup form, a checkout form and a newsletter form on the same site can share the same code, with only the field wiring changing between them.

## Step 1: Write the rules as HTML attributes

Start with the rules the browser already understands. MDN's [client side form validation guide](https://developer.mozilla.org/docs/Learn_web_development/Extensions/Forms/Form_validation) lists the built in attributes: `required`, `minlength` and `maxlength`, `min`, `max` and `step`, `type`, and `pattern`. Putting the rules here means they are written once, in the markup, and JavaScript only has to read the results.

```html
<form id="signup" novalidate>
  <label for="name">Name</label>
  <input id="name" name="name" required minlength="2" aria-describedby="name-error">
  <span id="name-error" class="error" aria-live="polite"></span>

  <label for="email">Email</label>
  <input id="email" name="email" type="email" required aria-describedby="email-error">
  <span id="email-error" class="error" aria-live="polite"></span>

  <label for="age">Age</label>
  <input id="age" name="age" type="number" min="18" max="120" step="1" aria-describedby="age-error">
  <span id="age-error" class="error" aria-live="polite"></span>

  <label for="code">Invite code</label>
  <input id="code" name="code" pattern="[A-Z]{3}-[0-9]{4}" maxlength="8" aria-describedby="code-error">
  <span id="code-error" class="error" aria-live="polite"></span>

  <label for="password">Password</label>
  <input id="password" name="password" type="password" required minlength="8" aria-describedby="password-error">
  <span id="password-error" class="error" aria-live="polite"></span>

  <label for="confirm">Confirm password</label>
  <input id="confirm" name="confirm" type="password" required aria-describedby="confirm-error">
  <span id="confirm-error" class="error" aria-live="polite"></span>

  <button type="submit">Create account</button>
</form>
```

Each field has a real `<label>`, and each error gets its own empty `<span>` that the field points to with `aria-describedby`. Step 4 explains why those two details matter. If you want a wider look at labels, fieldsets and hints, our [accessible HTML forms guide](/accessible-html-forms-practical-guide/) covers the markup side in depth.

## Step 2: Switch off the bubbles, keep the API

The `novalidate` attribute on the form is what lets you replace the browser's default error bubbles with your own messages. MDN is precise about what it does and doesn't do: it stops the browser's own error bubbles, but it doesn't disable the constraint validation API or the `:valid` and `:invalid` pseudo classes. Every field still knows whether it's valid. You just decide how to tell the visitor.

That also means CSS can still react. MDN notes that `:user-valid` and `:user-invalid` only match after the user has interacted with the control, which avoids painting an untouched form red on page load:

```css
input:user-invalid {
  border: 2px solid #b00020;
}
input[aria-invalid="true"] {
  border: 2px solid #b00020;
  outline-offset: 2px;
}
.error {
  color: #b00020;
  font-size: 0.9rem;
}
```

The second rule ties the red border to the `aria-invalid` state your script sets, so what sighted users see and what screen readers hear always match. Don't rely on color alone: the thicker border already helps, and an icon beside the message helps a visitor with a color vision deficiency too.

## Step 3: Map each ValidityState flag to a message

Every form control has a `validity` property, a ValidityState object with one true or false flag per kind of failure. The table below is what we saw in Chromium when we typed bad values into the form from step 1.

| Attribute | ValidityState flag | Our test input | Message our script showed |
|---|---|---|---|
| `required` | `valueMissing` | Empty name on submit | Name is required. |
| `type="email"` | `typeMismatch` | `jane@` | Enter a valid email address. |
| `minlength="2"` | `tooShort` | `J` | Name needs at least 2 characters (you typed 1). |
| `min="18"` | `rangeUnderflow` | `12` | Age must be 18 or more. |
| `max="120"` | `rangeOverflow` | `130` | Age must be 120 or less. |
| `step="1"` | `stepMismatch` | `20.5` | Age must be a whole number. |
| `pattern` | `patternMismatch` | `abc-1234` | Invite code must look like ABC-1234. |
| `setCustomValidity()` | `customError` | Passwords that differ | Passwords do not match. |

Two details from the test are worth knowing. The age `17.5` set both `rangeUnderflow` and `stepMismatch` at once, so the order of your checks decides which message wins. And `maxlength="8"` stopped us typing a ninth character at all, which is why `tooLong` almost never appears from real typing.

Here is the function that turns those flags into messages:

```js
function messageFor(field) {
  const v = field.validity;
  const label = field.labels[0].textContent;
  if (v.valueMissing) return `${label} is required.`;
  if (v.typeMismatch) return `Enter a valid ${field.type === 'email' ? 'email address' : field.type}.`;
  if (v.tooShort) return `${label} needs at least ${field.minLength} characters (you typed ${field.value.length}).`;
  if (v.tooLong) return `${label} can be at most ${field.maxLength} characters.`;
  if (v.rangeUnderflow) return `${label} must be ${field.min} or more.`;
  if (v.rangeOverflow) return `${label} must be ${field.max} or less.`;
  if (v.stepMismatch) return `${label} must be a whole number.`;
  if (v.patternMismatch) return `${label} must look like ABC-1234.`;
  if (v.customError) return field.validationMessage;
  return '';
}
```

The messages read the limits straight from the field (`field.min`, `field.minLength`), so if you change `min="18"` to `min="16"` in the HTML, the message updates on its own. A specific message beats a vague one: "needs at least 8 characters" tells someone what to fix, where "invalid password" doesn't.

![Which attribute sets which ValidityState flag: required sets valueMissing, type email sets typeMismatch, minlength and maxlength set tooShort and tooLong, min and max set rangeUnderflow and rangeOverflow, step sets stepMismatch and pattern sets patternMismatch](/images/infographics/ig-vanilla-javascript-form-validation-2.webp)

## Step 4: Show errors that screen readers announce

A red border alone tells a screen reader user nothing, and a sighted user can miss a small color change too. Every error has to be announced as well as shown.

```js
function showError(field, message) {
  const errorEl = document.getElementById(field.id + '-error');
  errorEl.textContent = message;
  if (message) {
    field.setAttribute('aria-invalid', 'true');
  } else {
    field.removeAttribute('aria-invalid');
  }
}

function validateField(field) {
  showError(field, messageFor(field));
  return field.validity.valid;
}
```

Three pieces work together here:

- `aria-invalid="true"` on the field marks it as failing.
- `aria-describedby` on the field points at its error span, so the message is read along with the field.
- `aria-live="polite"` on the span makes screen readers announce new text in it. MDN's form validation example uses exactly this, a `<span class="error" aria-live="polite">`.

The earlier version of this guide used `role="alert"` on the message. We now follow MDN's example with a polite live region. Either way, one rule stays the same: clear the message text once the field is valid, don't just hide it, so a screen reader doesn't keep reading an error that no longer applies. The `showError` function does that by setting the text to an empty string.

The [WAI ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) cover these attributes in more detail. Before you ship, open [Chrome DevTools' accessibility panel](https://developer.chrome.com/docs/devtools/accessibility/reference) and confirm each error message shows up in the accessibility tree, not just on screen.

## Step 5: Add the rules HTML can't express

Some checks need JavaScript: whether two passwords match, whether a username is taken, whether an end date comes after a start date. The earlier version of this guide wrote these as small pure functions, each answering one question about a value, with no DOM access. That makes them easy to test on their own and to reuse on a login, checkout or newsletter form.

```js
function isRequired(value) {
  return value.trim().length > 0;
}

function isValidEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim());
}

function minLength(value, n) {
  return value.trim().length >= n;
}

function passwordsMatch(password, confirm) {
  return password === confirm && password.length > 0;
}
```

Each function takes a plain string and returns a plain boolean. The earlier test ran all four against eight inputs, valid and invalid, and every result matched what it should be.

![Real Node output showing four validator functions run against 8 real inputs, all 8 checks correct](/images/infographics/ig-vanilla-javascript-form-validation-validators-output.webp)

A regex like the one in `isValidEmail` will never catch every technically invalid address, and that's fine. A reasonable pattern check in the browser, backed by real verification on the server such as a confirmation email, is the usual trade.

To plug a custom rule into the same system as the attributes, use `setCustomValidity`. MDN's [constraint validation guide](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation) explains the contract: an empty string means the constraint is satisfied, and any other string is the error message.

```js
function checkMatch() {
  const mismatch = confirmField.value !== '' && confirmField.value !== password.value;
  confirmField.setCustomValidity(mismatch ? 'Passwords do not match.' : '');
}

password.addEventListener('input', checkMatch);
confirmField.addEventListener('input', checkMatch);
```

Once the custom error is set, the field's `validity.customError` flag turns true and `validity.valid` turns false, so `messageFor` and the submit check in step 7 treat it like any other failure. Run `checkMatch` when either password field changes, not just the confirmation, or changing the first password leaves a stale result.

## Step 6: Check on blur, then recheck while typing after a pause

When should a field be checked? Validating on every keystroke runs the check, and possibly redraws a message, dozens of times while someone is still typing. It wastes work and makes errors flicker in and out.

The pattern here checks a field when the visitor leaves it (`blur`). After that, if the field is showing an error, it rechecks while they type, but only once they pause for 300 milliseconds. So the error clears as soon as the fix is in, without waiting for another blur.

The earlier version of this guide debounced only the email field:

```js
let emailDebounceTimer = null;

emailEl.addEventListener('input', () => {
  clearTimeout(emailDebounceTimer);
  emailDebounceTimer = setTimeout(validateEmail, 300);
});
```

The full version below uses a reusable `debounce` helper for every field. It's the same pattern our guide to [debounce vs throttle in JavaScript](/javascript-debounce-vs-throttle/) explains, and the one our [JavaScript live search filter](/javascript-live-search-filter-7-steps-to-build-one-from-scratch/) uses.

```js
function debounce(fn, delay) {
  let timer = null;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), delay);
  };
}

for (const field of fields) {
  field.addEventListener('blur', () => validateField(field));
  const live = debounce(() => {
    if (field.getAttribute('aria-invalid') === 'true') validateField(field);
  }, 300);
  field.addEventListener('input', live);
}
```

In our Chromium test we left the email field with an invalid value, came back and typed 12 more characters, 60 milliseconds apart. The email check had run zero times when typing stopped and exactly once after the pause, and the error cleared. The earlier test saw the same thing: 8 keystrokes, no validation while typing, one run after the debounce settled.

300 milliseconds covers a natural typing rhythm and still feels instant once someone stops. A field that triggers a network lookup, such as a username check, might use something closer to 500 or 600 milliseconds. Only debounce fields where typing is continuous. A checkbox or a select has no "still typing" state, so check those straight away on `change`.

## Step 7: Gate the submit on every field

Blur and live checks catch most problems early, but the final gate has to be the form's own `submit` event. A field the visitor never touched still needs checking before anything is sent.

The earlier version of this guide wired its hand written validators like this:

```js
form.addEventListener('submit', (e) => {
  e.preventDefault();
  const allValid = validateName() & validateEmail()
    & validatePassword() & validateConfirm();
  if (allValid) {
    submitFormForReal();
  }
});
```

The single `&` is deliberate. With `&&`, JavaScript stops at the first false result, so later fields would never show their errors. The bitwise `&` runs every validator, and the result is still 0 (falsy) if any of them failed.

The ValidityState version loops over the fields instead, and moves focus to the first invalid one so keyboard and screen reader users land on the problem:

```js
form.addEventListener('submit', (e) => {
  e.preventDefault();
  checkMatch();
  let firstInvalid = null;
  for (const field of fields) {
    if (!validateField(field) && !firstInvalid) firstInvalid = field;
  }
  if (firstInvalid) {
    firstInvalid.focus();
    return;
  }
  form.submit();
});
```

Calling `form.submit()` at the end is safe here because we've already validated. MDN notes that `submit()` on a form doesn't trigger constraint validation on its own, so never call it without running your checks first. If you only need a yes or no answer, `form.checkValidity()` returns a Boolean, and `reportValidity()` reports the failures to the user.

In our test, an empty submit put focus on the name field and showed four "is required" messages (age and invite code are optional). After we fixed every field, no error text was left, `checkValidity()` returned true and the form submitted. The earlier browser test confirmed the same gate: a submit with mismatched passwords was blocked, and the corrected one went through.

![Real Chromium output proving invalid email detection, debounced validation, a blocked submit on mismatched passwords, and a successful submit once fixed](/images/infographics/ig-vanilla-javascript-form-validation-browser-output.webp)

### The full script

Here is everything from steps 3 to 7 in one file, ready to drop under the form from step 1:

```js
function messageFor(field) {
  const v = field.validity;
  const label = field.labels[0].textContent;
  if (v.valueMissing) return `${label} is required.`;
  if (v.typeMismatch) return `Enter a valid ${field.type === 'email' ? 'email address' : field.type}.`;
  if (v.tooShort) return `${label} needs at least ${field.minLength} characters (you typed ${field.value.length}).`;
  if (v.tooLong) return `${label} can be at most ${field.maxLength} characters.`;
  if (v.rangeUnderflow) return `${label} must be ${field.min} or more.`;
  if (v.rangeOverflow) return `${label} must be ${field.max} or less.`;
  if (v.stepMismatch) return `${label} must be a whole number.`;
  if (v.patternMismatch) return `${label} must look like ABC-1234.`;
  if (v.customError) return field.validationMessage;
  return '';
}

function showError(field, message) {
  const errorEl = document.getElementById(field.id + '-error');
  errorEl.textContent = message;
  if (message) {
    field.setAttribute('aria-invalid', 'true');
  } else {
    field.removeAttribute('aria-invalid');
  }
}

function validateField(field) {
  showError(field, messageFor(field));
  return field.validity.valid;
}

const form = document.getElementById('signup');
const password = document.getElementById('password');
const confirmField = document.getElementById('confirm');
const fields = form.querySelectorAll('input, select, textarea');

function checkMatch() {
  const mismatch = confirmField.value !== '' && confirmField.value !== password.value;
  confirmField.setCustomValidity(mismatch ? 'Passwords do not match.' : '');
}

function debounce(fn, delay) {
  let timer = null;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), delay);
  };
}

for (const field of fields) {
  field.addEventListener('blur', () => validateField(field));
  const live = debounce(() => {
    if (field.getAttribute('aria-invalid') === 'true') validateField(field);
  }, 300);
  field.addEventListener('input', live);
}

password.addEventListener('input', checkMatch);
confirmField.addEventListener('input', checkMatch);

form.addEventListener('submit', (e) => {
  e.preventDefault();
  checkMatch();
  let firstInvalid = null;
  for (const field of fields) {
    if (!validateField(field) && !firstInvalid) firstInvalid = field;
  }
  if (firstInvalid) {
    firstInvalid.focus();
    return;
  }
  form.submit();
});
```

Notice that the script selects `input, select, textarea` rather than looping over `form.elements`. Our first draft used `form.elements`, which includes the submit button, and the button has no label, so `field.labels[0]` threw an error on submit. Selecting only the controls avoids that.

![Build order for a validated signup form in 7 steps, from HTML attributes and novalidate to ValidityState messages, blur and debounced checks, setCustomValidity, a submit gate and server side validation](/images/infographics/ig-vanilla-javascript-form-validation-1.webp)

## The server still has the final say

MDN puts it in one line: "Never trust data passed to your server from the client." Someone can send a request straight to your server and skip the page, and every JavaScript check with it. Browser validation makes the form nicer to use. It doesn't protect your data.

Validate every field again on the server with the same rules, and return clear errors the page can show in the same spans. Our guide to [validating and sanitizing user input in PHP forms](/validating-and-sanitizing-user-input-in-php-forms/) covers that half of the job.

One more browser detail backs this up. MDN's constraint validation guide says `minlength` and `maxlength` are only checked on user provided input. In our test, setting the name field to `J` from a script left `tooShort` false, even though typing `J` set it to true. Code that fills fields for the user can slip past those two rules, and the server is where you catch it.

## Which approach fits your form

| Approach | When feedback appears | Control over messages and style | Accessibility |
|---|---|---|---|
| No client validation | Only after a full round trip to the server | Whatever the server page shows | Depends on the server's error page |
| Native HTML validation only | On submit, in the browser's own bubbles | Little control over wording or style | Browser default behaviour |
| Vanilla JavaScript form validation (this guide) | On blur, after a typing pause and on submit | Full control, messages built from the attributes | You set aria-invalid, aria-describedby and the live region |
| A validation library | Depends on the library | Limited to what the library offers | Depends on the library |

For a form of a handful of fields, the plain version is usually enough. If you're curious how a mature project structures its checks, [validator.js](https://github.com/validatorjs/validator.js) is a useful comparison. Keep in mind that running heavy checks on every keystroke also affects how quickly the page responds to typing, which is what [Interaction to Next Paint](/interaction-to-next-paint-inp-explained/) measures.

## Common mistakes to avoid

- **Trusting client side validation alone.** A direct request to the server skips every JavaScript check, so the server must validate everything again.
- **Validating only on submit.** The visitor gets no feedback until the end and has to hunt back through every field at once.
- **Leaving a fixed error on screen.** A message that stays after the field becomes valid reads as a bug. Clear the text, don't just hide it.
- **Checking on every keystroke.** Without a debounce, messages flicker and the browser does work for nothing.
- **No visible focus or error state.** A keyboard user tabbing through the form needs a clear outline or border change to see which field the error belongs to.
- **Looping over `form.elements` without filtering.** The submit button is in that collection too, and code that expects a label will break on it.
- **Calling `form.submit()` and expecting validation.** It skips constraint validation, so run your own checks first.

## FAQ about vanilla JavaScript form validation

### Is native HTML validation enough on its own?

It handles basic cases such as a required field or an email format, but its error bubbles are hard to style consistently. That's why most production forms keep the HTML attributes and add JavaScript on top, as this guide does with `novalidate` and ValidityState.

### Should every field validate on blur?

For most fields, yes, since leaving a field is a natural moment to check it. Adding the debounced recheck while typing lets an error clear itself without waiting for another blur.

### Does client side validation replace server side validation?

No. It only improves the experience for someone using the page. A request can always be sent straight to the server, so validate every field again when it arrives.

### Does this pattern work with a framework like React?

The validator functions and the ValidityState mapping are plain JavaScript, so they carry over. Only the event wiring and the way errors are rendered would change to fit the framework.
