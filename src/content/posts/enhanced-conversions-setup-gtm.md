---
title: "Enhanced Conversions Setup in GTM: Step by Step for 2026"
slug: "enhanced-conversions-setup-gtm"
date: "2026-09-01T04:41:06"
updated: "2026-12-30T12:53:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "development"
description: "Enhanced conversions setup in Google Tag Manager, step by step: the April 2026 combined setting, three GTM methods, working code and a fix table."
focusKeyword: "enhanced conversions setup"
takeaways:
  - "Since April 2026, enhanced conversions for web and for leads share one setting in Google Ads, turned on under Goals > Conversions > Settings."
  - "Allow user-provided data in the Google tag settings, then supply data by automatic detection, CSS selectors or a Custom JavaScript variable."
  - "Send at least an email, a phone number in E.164, or a full name with postal code and country, and hash only once."
  - "Enhanced conversions depend on the ad_user_data consent signal, and user data must be set before the conversion event fires."
  - "Verify in DevTools that the conversion request carries em=tv.1~em plus a hash; diagnostics appear after about 48 hours."
image: "/wp-content/uploads/2026/09/enhanced-conversions-setup.webp"
imageAlt: "enhanced conversions setup"
words: 2065
views: 48
kind: "guide"
format: "md"
---

Enhanced conversions setup in Google Tag Manager takes four jobs: allow user-provided data in your Google tag settings, turn the feature on in Google Ads with Tag Manager as the method, give the tag the customer's email, phone or address on the conversion page, and check that the hashed data actually leaves the browser. This guide does each job in order, with the exact menu paths, a working Custom JavaScript variable and a troubleshooting table.

If you want the background first (what the feature is and why it recovers conversions), read our [enhanced conversions explainer](/enhanced-conversions-explained-setup-benefits/). This page stays on the hands-on GTM work.

One change to know before you start: as of April 2026, Google combined enhanced conversions for web and enhanced conversions for leads into one setting, according to [Google's GTM setup guide](https://support.google.com/google-ads/answer/13262500). Older tutorials that set the two up separately are out of date on that point.

## How the data flows

On the conversion page, the visitor has already given you first party data such as an email address. The Google tag normalizes and hashes it and sends the hash with the normal conversion event, so Google Ads can match it against its own hashed data even when no cookie survived from the click. [Google's enhanced conversions reference](https://support.google.com/google-ads/answer/9888656) describes the same idea.

In GTM there is no separate "Enhanced Conversions" tag to search for in the gallery. It runs through the Google tag you already use, as [Google's own walkthrough](https://business.google.com/en-all/accelerate/resources/articles/set-up-enhanced-conversions-for-web-using-google-tag-manager/) shows. That is the detail that trips most people up first. If you are new to containers and workspaces, start with our [beginner's guide to Google Tag Manager](/google-tag-manager-explained-for-beginners/).

Do not confuse this with GA4 Enhanced Measurement. That is a free, automatic Google Analytics feature for page interactions. Enhanced conversions is a Google Ads feature you turn on yourself, and it sends hashed first party data to improve conversion matching.

## Check these before you begin

Google lists a few things to have ready before any enhanced conversions setup:

- The URL of your conversion page and the trigger that fires the conversion.
- First party customer data (email, phone or address) available on that page.
- Compliance with Google's customer data policies.
- Accepted customer data terms. User-provided data is not collected until those terms are accepted in Google Ads or Google Analytics.

You also need enough data per conversion. [Google's field reference](https://support.google.com/google-ads/answer/13258081) and setup guide accept at least one of these: an email address, a phone number, or a full name and address. For the address, first name, last name, postal code and country are required together, and street, city and region are optional. A partial address object is treated as invalid, not as partly useful.

You can send up to three email or phone values, or two address objects, as arrays in the same event. That raises the odds of a match without choosing one field per visitor.

## Pick your method first

The Google tag can collect user-provided data in three ways. Pick one before you touch Google Ads, because the choice decides what you build in GTM.

| Method | How the tag gets the data | Use it when | Watch out for |
|---|---|---|---|
| Automatic detection | Scans the page for email and phone fields | The customer's details are on the conversion page, or you can capture them with a form submission tag | If the data sits on an earlier page, you need the User-Provided Data Event tag |
| Manual (CSS selectors or JavaScript variables) | A User-Provided Data variable points at specific fields through DOM Element variables | Fields have stable IDs or classes | Selectors break when the form markup changes; Google recommends ID selectors |
| Code (Custom JavaScript variable) | A variable returns an object with email, phone_number and address keys | You want full control, or data comes from the data layer | Must return the exact key names; code snippet data takes priority over the other methods |

### Example: a lead form with a thank you page

Here is how the choice plays out on a common setup. This is an example with a fictional site. A B2B software company has a demo request form on `/demo/` with email, phone, first name, last name and a country dropdown. After the form is sent, the visitor lands on `/thank-you/`, where the Google Ads conversion fires on page view.

The data the tag needs was typed on `/demo/`, but the conversion fires on `/thank-you/`, where those fields no longer exist. So a manual setup that reads `#email` on the conversion page would find nothing, and the payload would go out empty.

The team has two workable options. The first is automatic detection plus a Google Ads User-Provided Data Event tag on a Form Submission trigger, which captures the data on `/demo/` when the form is sent. The second is to move the conversion trigger onto the form submission itself and use the code method below, which reads the fields while they are still on the page.

Both send raw values and leave the hashing to the Google tag. The form has no postal code field, so the address cannot be complete; the team relies on email and phone instead and makes the phone field ask for a country code. If they later add a postal code field, the address can go in too.

## Part 1: allow user-provided data in the Google tag

Open your Google tag settings and turn on **Allow user-provided data capabilities**. There, choose how the tag should find the data: automatic detection, CSS selectors or JavaScript, or a code snippet. Match it to the method you picked above.

## Part 2: turn it on in Google Ads

In Google Ads, go to **Goals > Conversions > Settings** and expand **Enhanced conversions for web**. Turn it on and agree to the terms. Choose **Google Tag Manager** as the setup method, enter your website domain and click **Check URL**.

Because of the April 2026 change, this one setting now covers enhanced conversions for leads too.

## Part 3: build it in GTM

What you build depends on the method.

### Automatic detection

With automatic detection, the Google tag looks for email and phone fields on the page by itself. If the visitor types their details on one page and the conversion fires on a later one, such as a thank you page, add a **Google Ads User-Provided Data Event** tag with a **Form Submission** trigger on all forms. It captures the data when the form is sent. Google's [developer documentation on this tag](https://developers.google.com/tag-platform/tag-manager/server-side/ads-user-data) covers how the data is captured early and forwarded.

### Manual setup with CSS selectors

Add an event parameter named `user_data` to the Google tag that sends the conversion. Its value is a **User-Provided Data** variable set to **Manual**. For each field, select a DOM Element variable that reads the field by CSS selector. ID selectors such as `#email` are the recommended choice because they change less often than class names.

### Code: a Custom JavaScript variable

For the code method, create a Custom JavaScript variable that returns an object with Google's key names, then select it in a User-Provided Data variable set to **Code** and attach that as `user_data`. This version reads the form fields, so it suits a conversion that fires on form submission while the fields are still on the page. Change the selectors to match your form.

```javascript
function() {
  function val(sel) {
    var el = document.querySelector(sel);
    return el && el.value ? el.value.trim() : '';
  }
  var data = {};
  var email = val('#email').toLowerCase();
  var phone = val('#phone').replace(/[^\d+]/g, '');
  if (email) { data.email = email; }
  // Phone must be in E.164 format, for example +919812345678
  if (phone.charAt(0) === '+') { data.phone_number = phone; }
  var address = {
    first_name: val('#first_name').toLowerCase(),
    last_name: val('#last_name').toLowerCase(),
    street: val('#street').toLowerCase(),
    city: val('#city').toLowerCase(),
    region: val('#region').toLowerCase(),
    postal_code: val('#postal_code'),
    country: val('#country') // ISO 3166-1 alpha-2 code, for example IN
  };
  // Send the address only when all four required parts are present
  if (address.first_name && address.last_name &&
      address.postal_code && address.country) {
    data.address = address;
  }
  return Object.keys(data).length ? data : undefined;
}
```

Three details in that code matter. It sends raw values and lets the Google tag hash them, so it never hashes twice. It drops a phone number that is not already in E.164 form instead of guessing a country code. And it skips the address unless first name, last name, postal code and country are all present.

If you hash the values yourself instead, use the pre-hashed keys: `sha256_email_address`, `sha256_phone_number`, `address.sha256_first_name` and `address.sha256_last_name`.

## Normalize and hash correctly

Google's normalization rules are specific. Trim leading and trailing spaces, lowercase the text, format phone numbers in E.164, and remove periods before the domain only in gmail.com and googlemail.com addresses. Hash with SHA256 and send the result as hex. Country goes in as an ISO 3166-1 alpha-2 code.

The Gmail rule in code looks like this:

```javascript
normalizeEmail(' John.Doe@Gmail.com ')
// -> 'johndoe@gmail.com' (periods removed, Gmail only)
normalizeEmail(' John.Doe@Yahoo.com ')
// -> 'john.doe@yahoo.com' (periods kept, other domains)
```

A single space or capital letter changes every character of a SHA256 hash. To Google's matching, an unnormalized hash is not a near miss; it is simply a different value that never matches.

The most common hashing bug is doing it twice. [One independent auditor](https://lucflynn.com/tracking/enhanced-conversions-google-ads-setup) reports finding data hashed twice in roughly 30% of the implementations they reviewed: someone hashed the value in advance and also left the tag's automatic hashing on. A hash of a hash never matches. Pick one path. Send raw, normalized values and let the Google tag hash them (Google's recommended default), or hash them yourself with a real SHA256 function such as the browser's [SubtleCrypto.digest()](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest) and use the `sha256_` keys. Never both.

![Raw values path compared with the pre-hashed path for enhanced conversions in GTM](/images/infographics/ig-enhanced-conversions-setup-gtm-1.webp)

## Order and consent: two silent failures

**Command order.** If you work with gtag() directly, a `gtag('set', 'user_data', {...})` call only attaches data to conversion events processed after it runs, never to ones that already fired. In GTM this usually shows up as a tag sequencing mistake: the user data has to be set before, or as part of, the same trigger that fires the conversion, not on a later tag. If a conversion reports zero enhanced conversions despite a setup that looks right, check firing order first.

**Consent.** Enhanced conversions depend on the `ad_user_data` consent signal, not `ad_storage`. A [consent management vendor's explainer](https://secureprivacy.ai/blog/ad-user-data-consent-mode) describes `ad_user_data` as the signal that controls whether personal data can be sent to Google's advertising services at all. When a visitor denies it, the hashed data is dropped and never reaches Google, as [this walkthrough](https://veloconsent.com/blog/what-happens-to-a-google-ads-conversion-when-ad-user-data-is-denied) explains. What happens to the base conversion depends on your Consent Mode setup: a cookieless modeling ping under Advanced Consent Mode, or nothing under Basic. A site that checks only `ad_storage` is checking the wrong signal and can send hashed data after a visitor declined. Our guide to [Consent Mode v2](/consent-mode-v2-explained-website-owners/) covers the signals in more detail.

## Verify the setup

Publish the container, then test a real conversion:

1. Open the conversion page with Chrome DevTools open and go to the Network tab.
2. Filter requests by "google".
3. Complete the conversion and find the request to `googleadservices.com/pagead/conversion/`.
4. Look in its payload for the `em` parameter. A working setup shows `tv.1~em` followed by a long hash.
5. If `em` is empty, the tag had no user data at the moment the conversion fired.

Use [GTM Preview mode](/gtm-preview-mode-debugging/) alongside this to see which tags fired and in what order. Then give it time. Google's [enhanced conversions diagnostics report](https://support.google.com/google-ads/answer/11956168) shows results after about 48 hours and flags issues such as missing fields or a low match rate. The effect on reported conversions takes about 30 days to show.

![Seven steps to verify enhanced conversions after publishing the GTM container](/images/infographics/ig-enhanced-conversions-setup-gtm-2.webp)

## Troubleshooting enhanced conversions setup

| Symptom | Likely cause | Fix |
|---|---|---|
| `em` is empty in the conversion request | No user data at conversion time | Check the selectors or variable on the conversion page; if data was typed on an earlier page, add the User-Provided Data Event tag with a Form Submission trigger |
| Data is sent but nothing matches | Data hashed twice, or not normalized before hashing | Use one hashing path; normalize first, including the Gmail period rule |
| User data never reaches the conversion | `user_data` set after the conversion event fired | Set user data before, or with, the conversion trigger |
| Address is ignored | Address object is incomplete | Send first name, last name, postal code and country together |
| Phone number dropped or not matching | Phone not in E.164 format | Store and send the number with a + and country code |
| Data missing for some visitors | `ad_user_data` consent denied | Expected behavior; gate on `ad_user_data`, not `ad_storage` |
| Diagnostics report is blank | Too soon after launch | Wait about 48 hours |
| Method choice seems ignored | Code snippet data takes priority | Remove the method you no longer use |

For tag sequencing problems that affect any conversion setup, see [common GTM mistakes that break tracking](/common-gtm-mistakes-tracking/) and our [GTM data layer guide](/gtm-data-layer-explained/), which helps when the Custom JavaScript variable should read values from the data layer instead of the form. [Analytics Mania's walkthrough](https://www.analyticsmania.com/other-posts/google-ads-enhanced-conversions-setup/) is also worth reading for a second explanation of the same setup.
