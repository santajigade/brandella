---
title: "Book Appointment Goal Not Allowed for Healthcare Campaigns"
slug: "book-appointment-goal-healthcare"
date: "2026-11-30T17:50:00+05:30"
updated: "2026-12-13T22:54:00+05:30"
author: "santajigade"
categories: ["paid-media", "google-ads"]
primaryCategory: "google-ads"
tags: ["Google Ads", "Book Appointment goal", "conversion goals", "healthcare advertising", "Smart Bidding"]
description: "Google says the Book Appointment goal is not allowed for healthcare campaigns, even if it shows in the account. What clinics and their agencies should check."
focusKeyword: "book appointment goal"
takeaways:
  - "Google's help page says Google Ads doesn't allow appointment booking links or goals for healthcare campaigns."
  - "Healthcare advertisers may still see the Book Appointment goal in their account, but Google says they shouldn't select or use it."
  - "The goal tracks bookings from partner platforms, website tags and calls from ads, and can train Maximize Conversions, Target ROAS or Target CPA."
  - "Google gives no date for the restriction and does not define which campaigns count as healthcare."
image: "/images/covers/book-appointment-goal-healthcare.webp"
imageAlt: "Google Ads Book Appointment goal and healthcare campaigns"
format: "md"
---

Google Ads does not allow healthcare campaigns to use the Book Appointment goal. The rule sits at the bottom of Google's help page [About the Book Appointment conversion goal](https://support.google.com/google-ads/answer/17199940?hl=en): "Google Ads doesn't allow appointment booking links or goals for healthcare campaigns. While healthcare advertisers might find the appointment booking goal option in their account, they shouldn't select or use it."

[PPC Land reported the restriction](https://ppc.land/google-ads-bans-healthcare-campaigns-from-its-appointment-booking-goal/) on November 29, 2026. Google's page carries no date, so we can't say when the wording was added or whether accounts are being checked against it. When we read the page again on December 13, the wording was the same, still with no date and no definition of a healthcare campaign. Google is also clarifying its wider [Google Ads healthcare policy in January 2027](/google-ads-healthcare-policy-january-2027/).

![Book Appointment goal at a glance: 3 ways to track bookings, Book, Schedule and Reserve buttons, 60 second call example, not allowed for healthcare campaigns](/images/infographics/ig-book-appointment-goal-healthcare-1.webp)

## How a clinic ends up with a Book Appointment goal it shouldn't use

Picture a dental practice whose agency sets up a new Google Ads account. The Book Appointment goal is right there in the Goals menu, looking like any other goal. Nothing in the interface stops anyone from choosing it, and on paper it is exactly what a clinic wants.

Google describes the goal as a way to "measure and optimize campaigns to drive scheduled appointments, reservations, and service bookings." It groups appointment conversions under one Book Appointment goal on the Summary page, so bookings show in one place instead of across several actions. You can train Maximize Conversions, Target ROAS or Target CPA on it, and with an eligible booking partner your ads can show a "Book", "Schedule" or "Reserve" button.

The goal isn't added to a campaign automatically unless it is an account-default goal. But Google's [conversion goals help page](https://support.google.com/google-ads/answer/10995103?hl=en) explains that new campaigns pick up every account-default goal by default. That is how a clinic's campaigns can end up bidding towards a goal nobody consciously picked, and that Google says they shouldn't use.

## Where the bookings come from

The goal counts bookings from three places. Bookings made through a partner platform are sent to Google only after the appointment is actually booked, with no manual opt in or tag needed. Website bookings need a Google tag event snippet on the confirmation page, set up by hand with "Book appointment" as the category. Calls from ads are counted through a Google forwarding number when they last longer than a minimum you set, such as 60 seconds.

The partner route is where healthcare gets confusing. Google's [Google Ads booking partners page](https://support.google.com/localservices/answer/15400753?hl=en) includes health names such as Zocdoc, CVS MinuteClinic and HotDoc, and doesn't explain how they fit with the restriction. A partner connection should not be read as permission to use the goal in a healthcare campaign.

## What Google's wording leaves open

The rule covers two things: appointment booking links and the goal itself. Beyond that, the page is silent on several points a clinic or agency will ask about:

- Which campaigns count as healthcare. A hospital is clearly in scope; a gym, spa or pharmacy selling retail products is less clear. Google lists no business types, so a dental clinic should treat itself as healthcare unless Google says otherwise.
- What happens to a healthcare campaign that already uses the goal.
- Which countries the rule covers. It names none, so read it as applying everywhere until Google says otherwise.
- What to optimise for instead. Google doesn't name an alternative.

Two other booking products raise the same question. The appointment bookings that come through [AI Mode and Maps for local businesses](/ask-maps-appointment-booking-calls/) are a separate feature. Google's [pay-per-lead goals page for Performance Max](https://support.google.com/google-ads/answer/17325249?hl=en) lists Bookings as an optional lead type "available starting in October 2026", next to required phone calls, for businesses located and operating in the United States with at least one verified Google Business Profile. That page doesn't mention healthcare either. We covered its terms in our post on [Google Ads pay-per-lead goals](/google-ads-pay-per-lead-goals-terms/).

## What to do if you run healthcare accounts

![Steps for healthcare advertisers: check Goals Summary, remove account-default goal, take it out of campaigns, move Smart Bidding, check booking buttons, log changes](/images/infographics/ig-book-appointment-goal-healthcare-2.webp)

This is our advice based on Google's help pages, not official Google steps.

Start with the account, not the campaigns. In Goals, then Summary, set the Conversions dropdown to "All conversions" and see whether a Book Appointment goal is active. If it is an account-default goal, remove it from the defaults, because every new campaign will otherwise pick it up again. Then open each healthcare campaign's goal settings and take Book Appointment out where it is selected.

Smart Bidding needs somewhere else to point. Calls from ads and lead form submissions are common choices, but pick the action that best matches a real patient enquiry in your account, and give the strategy time to settle before you judge results. Our guide to [value based bidding in Google Ads](/value-based-bidding-google-ads-explained/) explains how goal choice feeds bidding. If you track conversions through tags, our posts on [enhanced conversions](/enhanced-conversions-explained-setup-benefits/) and [GA4 events vs conversions](/ga4-events-vs-conversions-difference/) explain what each setup sends to Google, which matters for health advertisers already working under strict privacy rules.

Check the ads too. The rule names appointment booking links, so look for Book, Schedule or Reserve buttons from a booking partner and remove them from healthcare campaigns. If you still want to count bookings for reporting, ask your Google rep whether a secondary action is acceptable rather than guessing, and get the same confirmation before turning on Bookings in pay-per-lead goals.

Last, write the date of each change in your change log. If performance shifts in the following weeks, you will know why.
