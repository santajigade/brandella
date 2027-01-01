---
title: "Global Privacy Control: AdSense Adds Louisiana and Vermont"
slug: "global-privacy-control-adsense-louisiana-vermont"
date: "2026-11-17T07:35:00+05:30"
author: "ankush-guleria"
categories: ["digital-marketing"]
primaryCategory: "digital-marketing"
tags: ["Global Privacy Control", "AdSense", "US privacy laws", "restricted data processing"]
description: "AdSense and AdMob honour Global Privacy Control for Louisiana and Vermont from November 17. How GPC, GPP and RDP fit, state dates and what publishers do."
focusKeyword: "global privacy control"
takeaways:
  - "From on or after November 17, 2026, Google receives Global Privacy Control signals directly for Louisiana and Vermont users and switches those ad requests to RDP."
  - "AdSense, AdMob and Google Ads use the same rule; GPP strings are optional and only six sections are accepted."
  - "Oklahoma and Alabama join Google's state list too, but law firm summaries say their laws have no opt out signal rule."
  - "Restricted data processing means non personalized, contextual ads with city level location, so expect lower value on opted out traffic."
  - "Third party ad tracking or ad serving still runs under RDP unless the publisher turns it off."
image: "/images/covers/global-privacy-control-adsense-louisiana-vermont.webp"
imageAlt: "Global Privacy Control signals in Google AdSense for Louisiana and Vermont"
updated: "2026-12-26T13:30:00+05:30"
format: "md"
---

Google AdSense is adding Louisiana and Vermont to the US states where it honours Global Privacy Control signals. On or after November 17, 2026, when a visitor from either state has GPC switched on in their browser, Google automatically limits how it uses data for that ad request. You don't need to change any code for this.

[PPC Land](https://ppc.land/google-to-honor-browser-opt-out-signals-in-louisiana-and-vermont-from-nov-17/) reported the change on November 16, 2026, based on a new AdSense Help Center page titled "Upcoming US states with universal opt-out mechanism." On the same day Google posted a matching notice in [AdMob Announcements](https://support.google.com/admob/answer/15269273?hl=en), so app publishers get the same treatment. Opted out visitors from these states now see non personalized ads, which usually changes what those impressions are worth.

A day later, PPC Land [reported](https://ppc.land/google-adds-oklahoma-and-alabama-to-its-ad-privacy-tools-now-24-states/) that Google had added Oklahoma and Alabama as well, which brings its list to 24 states. Here is how the pieces fit, which states need what, and what to check on your own site.

![Infographic with key dates for Global Privacy Control in AdSense for Louisiana and Vermont](/images/infographics/ig-global-privacy-control-adsense-louisiana-vermont-1.webp)

## GPC, GPP and RDP: three different things

Most of the confusion comes from three similar abbreviations. They do different jobs:

- **GPC (Global Privacy Control)** is a browser setting that tells every site the person does not want their data sold or shared. The [Global Privacy Control project](https://globalprivacycontrol.org/) maintains the standard, and several US state laws require businesses to treat it as a valid opt out.
- **GPP (Global Privacy Platform)** is the IAB's format that consent platforms use to pass a user's privacy choices to ad tech in a string.
- **RDP (restricted data processing)** is Google's mode for limited ads. GPC and GPP are two ways to switch it on.

Google first described its GPC approach in an AdSense notice on [universal opt-out provisions](https://support.google.com/adsense/answer/16371792?hl=en) dated June 30, 2025, which covered states such as Colorado, Connecticut, Montana, Texas, Minnesota, New Jersey and Maryland. The Google Ads page on [US state privacy laws](https://support.google.com/google-ads/answer/9614122) uses the same wording: "For users in applicable states, Google will receive GPC signals directly and trigger RDP mode for those ad requests."

Google's [RDP overview](https://business.safety.google/rdp/) adds that Google Ads, AdSense, AdMob and Ad Manager need action from you to enable RDP in other cases. For example, you can enable it after a user clicks a "Do Not Sell My Personal Information" link.

## Which GPP sections Google accepts

GPP is optional. Google's page on [supporting the Global Privacy Platform](https://support.google.com/adsense/answer/14126816?hl=en) says GPP "is not required by Google" and is one of several methods. Google started supporting GPP National v2 in September 2025 and still accepts v1. If your consent platform does send a GPP string, only some sections count:

| GPP section | Accepted by Google | Opt out that triggers RDP |
|---|---|---|
| US National | Yes | Sale, sharing or targeted advertising |
| California | Yes | Sale or sharing |
| Colorado, Connecticut, Virginia, Florida | Yes | Sale or targeted advertising |
| US State Utah | No | None |
| US Privacy String | No | None |
| IAB Europe TCF, IAB Canada TCF | No | None |

According to PPC Land, publishers "can also choose to send RDP via GPP National v2, which supports these new states." This matters for states that have no section of their own in the table.

## Four new states, four sets of rules

Google's AdMob notice says "On or after January 1, 2027, Oklahoma, Louisiana, Alabama and Vermont will have privacy law provisions coming into effect." The laws are not identical, though. This table follows PPC Land's article, which cites the law firms Venable and Davis+Gilbert:

| State | Law | Takes effect | Opt out signal rule |
|---|---|---|---|
| Oklahoma | SB 546 | January 1, 2027 | None |
| Louisiana | SB 386 | January 1, 2027 | Disputed |
| Alabama | HB 351 | May 1, 2027 | None |
| Vermont | S.71 | January 1, 2028 | Must honour signals |

Google's universal opt out notice names only Louisiana and Vermont, and that matches the table. Louisiana signed its Data Privacy Act on May 29, 2026, and its cure period runs until July 31, 2027. Vermont signed its Data Privacy and Online Surveillance Act on June 16, 2026, and its cure period runs until June 30, 2029, according to PPC Land's earlier report. For how the [state privacy laws 2027 brought into force in Oklahoma and Louisiana](/state-privacy-laws-2027-oklahoma-louisiana/) compare, see our follow up.

Note the mismatch in dates. Google says "on or after January 1, 2027" for all four states, while the law firm summaries put Alabama in May 2027 and Vermont in 2028. Either way, Google switched GPC handling on early, from November 17, 2026.

Browsers are changing too. PPC Land notes that California's Opt Me Out Act (AB 566) requires browsers to offer opt out preference signals starting January 2027, so expect the share of visitors who send GPC to grow.

## What restricted data processing does to ad revenue

Google's help page on [restricted data processing settings](https://support.google.com/adsense/answer/14182916?hl=en) explains what RDP does. Ads become non personalized, which Google describes as ads that "are not based on a user's past behavior."

These ads are targeted using context such as the content of the current page and coarse location, with geo targeting limited to city level. Interest based audiences, including demographic and user list targeting, are not allowed. Opted out visitors from Louisiana and Vermont therefore become contextual ad traffic, and you should expect some revenue impact on that slice.

One detail is easy to miss. The Google Ads page says that even with RDP, ads with third party ad tracking or third party ad serving still serve unless the publisher disables them.

## Global Privacy Control decision table for publishers

This is Brandella's view, not legal advice. In its notice on [upcoming state privacy laws](https://support.google.com/adsense/answer/16739728?hl=en), Google says publishers should work with their legal teams to decide whether RDP fits their compliance needs.

| Your setup | What Google does | What to check |
|---|---|---|
| AdSense or AdMob, no consent platform | Reads GPC directly in covered states | Nothing to install. Compare page RPM for Louisiana and Vermont before and after November 17 |
| Consent platform sending GPP | Reads only the six accepted sections | Confirm it sends US National v2, and not just the Utah or US Privacy String sections |
| "Do Not Sell" link on your site | Lets you enable RDP for that user | Make sure a click actually switches the user's ad requests to RDP |
| Third party tracking or ad serving in ads | Keeps serving under RDP | Ask your legal team whether to disable it for opted out users |
| Traffic from Oklahoma or Alabama | No GPC rule in those laws, per the law firm summaries | Put the 2027 dates on your legal calendar; GPP National v2 can carry RDP |

![Checklist of five steps for publishers after the AdSense Global Privacy Control update](/images/infographics/ig-global-privacy-control-adsense-louisiana-vermont-2.webp)

Our guide to [Consent Mode v2](/consent-mode-v2-explained-website-owners/) shows how consent signals flow to Google tags. Because these visitors now get contextual ads, clear headings, focused topics and good page structure help the ads match your content, and they help SEO as well.

The laws cover more than ads, so strong [first party data and privacy practices](/data-privacy-and-first-party-data/) are safer than relying on third party tracking. Publishers outside the US face similar shifts, such as India's new [consent manager registration under DPDP](/consent-manager-registration-dpdp-india/).

## FAQ about Global Privacy Control in AdSense

### Do I need to change my AdSense code?

Based on Google's notices, no. Google receives the GPC signal directly and triggers RDP for that ad request.

### Does Global Privacy Control block all ads?

No. Ads still show, but they are non personalized and based on context.

### Do I need a GPP string for Louisiana and Vermont?

No. Google reads GPC directly for those states. GPP is optional, and if you use it, Google accepts the US National section.
