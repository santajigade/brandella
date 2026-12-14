---
title: "Multi-Source Event Deduplication Arrives in Google Analytics"
slug: "ga4-multi-source-event-deduplication"
date: "2026-12-14T08:05:00+05:30"
author: "santajigade"
categories: ["paid-media", "paid-media-analytics"]
primaryCategory: "paid-media-analytics"
tags: ["Google Analytics", "GA4", "data import", "offline conversions", "Data Manager API"]
description: "Multi-source event deduplication in Google Analytics matches imported and tagged purchases by transaction ID. Setup, time limits and the new unassigned row."
focusKeyword: "multi-source event deduplication"
takeaways:
  - "Google Analytics now uses transaction IDs to reconcile purchases sent by data import or server to server with purchases from the tag, so sales are not counted twice."
  - "Imported purchases without a live session are labelled (unassigned imported) in Acquisition reports, a classification Google added on December 7, 2026."
  - "The import route only processes purchases stamped in the previous 2 calendar days plus today, and the Data Manager API allows 72 hours."
  - "Deduplication is insert only: the first instance received wins and values can't be overwritten later."
image: "/images/covers/ga4-multi-source-event-deduplication.webp"
imageAlt: "Multi-source event deduplication in Google Analytics"
format: "md"
---

Multi-source event deduplication is now part of Google Analytics. The [What's new in Google Analytics](https://support.google.com/analytics/answer/9164320) page lists it on December 11, 2026: purchase events sent through data import or server to server are reconciled with the purchases your Google tag or SDK already collected, using the transaction ID, so the same sale is not counted twice.

It is the second half of a change that started four days earlier. On December 7, Google added a traffic classification called unassigned imported for imported events it cannot tie to an online session. Put together, the two entries tell ecommerce and lead generation teams how to send back-office sales into Analytics and where those sales will show up.

## What Google shipped in December

The setup lives in a beta help page, [About improving measurement for purchase events](https://support.google.com/analytics/answer/16391665). It describes purchase events that arrive from more than one source, each carrying a transaction ID, and says the feature "is currently in beta."

Before you start, the property needs at least one web stream and at least one key event. Every imported purchase needs a transaction ID and a timestamp, plus at least one identifier: client ID, GCLID, user ID, or user provided data (email, phone, or name with address, postal code and country code). Google recommends sending as many identifiers as you have.

The import route supports 13 sources: BigQuery, Google Cloud Storage, MySQL, PostgreSQL, Amazon Redshift, Amazon S3, Google Sheets, HTTPS, Oracle, Snowflake, HubSpot, Salesforce and Zoho. The list spans CRMs, databases and cloud warehouses, which is where most order records live.

## Where the imported sales land

A purchase that comes in through an import has no live browser session and no session ID. The beta page says Analytics therefore can't link it to an online traffic source and attributes it to "(unassigned imported)". The December 7 release note puts it this way: "We've introduced a new traffic channel classification called unassigned imported", which keeps standard online channels clean while letting you analyse imported data on its own.

Google's [default channel group page](https://support.google.com/analytics/answer/9756891) files this label under Unassigned, the bucket used when no other channel rule matches. It is not a new entry among the 19 default channels, which run from Affiliates and AI Assistant to Referral and SMS.

![Comparison of how Google Analytics handles tagged purchases and imported purchases after the December 2026 changes](/images/infographics/ig-ga4-multi-source-event-deduplication-1.webp)

So a rise in that row is not necessarily a tagging problem. The beta page says an increase confirms the system is recovering transactions that client side tags missed. If you already chase [unassigned traffic and referral junk in your reports](/referral-spam-explained-keep-analytics-clean/), segment this row out before you judge it.

## Setting it up in the Admin screens

The data import route starts at Admin, then Data collection and modification, then Data import.

1. Create a data source, choose Events, then Web.
2. Turn on "Improve measurement for purchase events" and select a key event. The event name has to match the key event name exactly, or rows are skipped.
3. Connect the source and map fields. Purchase event identification (conversion date and time, transaction ID) is required, plus at least one user identifier or a full set of contact details.
4. Set a schedule and finish.

Google says imports can take up to 30 minutes to complete and up to 24 hours to appear in reports. To validate, it points to the Purchase journey report, the Transactions report under Reports, then Monetization, the server to server metrics, and the Data import diagnostic alerts for missing transaction IDs or incomplete imports. BigQuery exports roll over the last 3 days, so new or duplicate data can take up to 3 days to show there.

If the difference between a key event and a conversion still trips your team up, our explainer on [GA4 events vs conversions](/ga4-events-vs-conversions-difference/) is worth a read before step 2.

### The time limits that catch people out

The hardest constraint is time. On the import route, the help page says "only events with a time stamp from the previous 2 calendar days, plus today will be collected and processed," measured in the property's reporting time zone. You can run imports any time, but older purchases are ignored.

Developers sending events through the [Data Manager API](https://developers.google.com/data-manager/api/devguides/events/analytics/online) get a little more room. Google's field reference says events for Analytics must have a timestamp "within the last 72 hours", and events meant to join with tag or SDK events should arrive within 48 hours of the original client side event. That API route is only open to properties on an allowlist, and for web streams there is a 14 day trial period before these events flow to conversion bidding.

The chart below puts those published limits side by side.

<figure class="src-visual"><img src="/images/charts/chart-ga4-multi-source-event-deduplication-1.webp" alt="Bar chart of Google Analytics time limits for imported purchase events in hours"><figcaption>Chart: Brandella Journal, data from <a href="https://support.google.com/analytics/answer/16391665" rel="nofollow noopener" target="_blank">Google Analytics Help</a> and <a href="https://developers.google.com/data-manager/api/devguides/events/analytics/online" rel="nofollow noopener" target="_blank">Data Manager API docs</a></figcaption></figure>

Deduplication is insert only. A transaction ID the tag never saw is added. When the same event name arrives twice with the same transaction ID, the earlier timestamp wins, and the API docs say Google uses "the information from the first instance of the same event that it received." You cannot fix a value or the items list later.

Refunds are handled separately. Standard events named exactly "refund" are excluded from deduplication, so partial refunds aren't dropped. A refund event with a custom name goes through normal deduplication and can be lost. Consent rules still apply: imported events must follow Google Analytics policy, and you must obtain or offer consent.

Our advice is to schedule the import at least daily and make sure your order system and the tag use the same transaction ID format. Teams already running [server-side tagging](/what-is-server-side-tagging-guide/) or [enhanced conversions](/enhanced-conversions-explained-setup-benefits/) will have most of the identifiers ready.

## FAQ about multi-source event deduplication

### Will my imported sales get credit for Google Ads or organic search?

Not in Acquisition reports. Without a session, Google attributes them to (unassigned imported). The help pages we read don't say how attribution reports or the Advertising section treat these events, so check them in your property before you change budgets.

### Does this change data I imported before December 7?

Neither the release note nor the beta page says older imports are reclassified. Treat the new row as starting from the change and annotate your reports.

### Is this the same as the AI search report Google added the same week?

No. The December 10 entry on the same release notes page is the [Generative AI report for AI Overviews and AI Mode](/google-analytics-generative-ai-report/), which needs a Search Console link. Deduplication is about purchases from your own systems.
