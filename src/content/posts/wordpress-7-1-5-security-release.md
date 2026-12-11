---
title: "WordPress 7.1.5 Security Release: 20 Fixes to Install Now"
slug: "wordpress-7-1-5-security-release"
date: "2026-11-20T17:50:00+05:30"
updated: "2026-12-11T12:45:00+05:30"
author: "santajigade"
categories: ["development", "php"]
primaryCategory: "php"
tags: ["WordPress", "Website security", "WordPress updates"]
description: "The WordPress 7.1.5 security release fixes 20 issues, including an unauthenticated path to remote code execution. What changed and how to update safely."
focusKeyword: "wordpress 7.1.5 security release"
takeaways:
  - "WordPress 7.1.5 came out on November 18, 2026 with 20 security fixes, and WordPress recommends updating immediately."
  - "Patchstack counts 18 of the fixes as vulnerabilities and 2 as hardening changes."
  - "The most serious bug is an unauthenticated privilege escalation through Template Part block attributes that could lead to remote code execution."
  - "Patched releases exist for every branch back to 4.7, but versions 4.6 and older get no security updates."
  - "Patchstack also suggests checking who holds Contributor or higher roles on your sites."
image: "/images/covers/wordpress-7-1-5-security-release.webp"
imageAlt: "WordPress 7.1.5 security release update"
format: "md"
---

The WordPress 7.1.5 security release came out on November 18, 2026 with 20 security fixes. The [official version 7.1.5 page](https://wordpress.org/documentation/wordpress-version/version-7-1-5/) says "it is recommended that you update your sites immediately," and it is not a feature release: the page describes it as featuring "several security fixes" and nothing else.

Every site on WordPress 7.1.4 or older is affected. Several of the bugs need no login, and one could be chained into remote code execution, where an attacker runs their own code on your server.

It is also the second security release in about three weeks. [Patchstack's write up](https://patchstack.com/articles/wordpress-7-1-5-security-release/) says 7.1.4 fixed seventeen issues, including an unauthenticated core update race condition.

<figure class="src-visual"><img src="/images/charts/chart-wordpress-7-1-5-security-release-1.webp" alt="Bar chart: WordPress 7.1.4 fixed 17 issues and WordPress 7.1.5 fixed 20"><figcaption>Chart: Brandella Journal, data from <a href="https://patchstack.com/articles/wordpress-7-1-5-security-release/" rel="nofollow noopener" target="_blank">Patchstack</a></figcaption></figure>

![WordPress 7.1.5 security release in numbers](/images/infographics/ig-wordpress-7-1-5-security-release-1.webp)

## The bugs in the WordPress 7.1.5 security release that need attention first

The fixes touch the REST API, XML-RPC, the Customizer, the block editor and comments. Patchstack, a WordPress security company, counts "eighteen of which we have added to the Patchstack database as vulnerabilities; the remaining two are hardening changes with no exploitable path." No CVE identifiers had been assigned when it published on November 18.

<figure class="src-visual"><img src="/images/charts/chart-wordpress-7-1-5-security-release-2.webp" alt="Chart: 18 of the 20 WordPress 7.1.5 fixes are vulnerabilities and 2 are hardening changes"><figcaption>Chart: Brandella Journal, data from <a href="https://patchstack.com/articles/wordpress-7-1-5-security-release/" rel="nofollow noopener" target="_blank">Patchstack</a></figcaption></figure>

The worst one is a privilege escalation through Template Part block attributes. Patchstack says it "counts as unauthenticated because the attacker only has to get the block markup in front of someone who can open it." In its table the condition is that an editor user opens the content, and the code execution step then goes through "the administrator's own plugin-installation endpoints."

The second one Patchstack flags is a stored XSS in the Comment Date block through its date format. A Contributor can trigger it, and it "needs no interaction: the markup renders on the front end for every visitor on page load."

Here are the issues to look at first, in the wording of the official list:

| Issue | Who can trigger it |
| --- | --- |
| Privilege escalation via Template Part block attributes, could lead to remote code execution | Unauthenticated |
| SQL injection in WP_Meta_Query via nested relation values | No login, per Patchstack |
| Stored XSS via shortcode attributes in comments | Unauthenticated |
| Denial of service via batched XML-RPC pingbacks | Unauthenticated |
| Disclosure of private taxonomy terms via the REST API search endpoint | Unauthenticated |
| Multisite takeover of a Super Admin account via Customizer menu previews | Site Administrator |
| Stored XSS in the Comment Date block via its date format | Contributor and above |

The rest of the list has several cross site scripting (XSS) bugs in the block editor, email address disclosure through the REST API comments endpoint, and an authorization bypass when editing comments. One of the two hardening changes removes the block editor's Imgur embed variation, whose server side provider no longer exists.

Two of the bugs are credited to Anthropic. The others came from independent researchers, security companies and members of the WordPress Security Team.

Patchstack also spotted a gap in the paperwork. Five of the fixes come from a Gutenberg package update, and while the official page lists eighteen revised files and no revised packages, the shipped release also changes the Comment Date block file and three bundled JavaScript packages.

## Sites on older branches

WordPress released fixed versions for older branches "as a courtesy," and Patchstack says every branch back to 4.7 has one. Older branches got fewer of the 20 fixes because some of the bugs do not exist in their code.

| Branch | Fixed version | Fixes included |
| --- | --- | --- |
| 7.0 | 7.0.9 | 20 of 20 |
| 6.9 | 6.9.12 | 20 of 20 |
| 6.5 | 6.5.15 | 20 of 20 |
| 6.4 | 6.4.15 | 19 of 20 |
| 6.0 | 6.0.19 | 18 of 20 |
| 4.7 | 4.7.40 | 11 of 20 |

So a site on 6.4 that moves to 6.4.15 still misses one fix. Versions 4.6 and older "no longer receive security updates," and the 7.1.5 page says only the most recent version is actively supported.

That most recent version has since changed. WordPress 7.2 came out on December 8, 2026, according to the [WordPress releases page](https://wordpress.org/download/releases/), which describes only the latest release as safe to use and actively maintained. A patched older branch buys you time, but the upgrade path now ends at 7.2.

## A short checklist before you close the ticket

![Steps to install the WordPress 7.1.5 security release](/images/infographics/ig-wordpress-7-1-5-security-release-2.webp)

You can update from Dashboard, then Updates, in your admin area, or download the release from the same releases page. Patchstack says sites with automatic background updates pick it up on their own, but some hosts and setups turn those off, so confirm the version anyway. Our list for busy marketing and content teams:

- Check the version on every site you manage, including staging sites, landing page sites and microsites.
- Take a fresh backup of files and database first.
- Update, or move to the fixed version for your branch if a full upgrade needs testing.
- Confirm the version number in the admin footer or on the Updates screen afterwards.
- Audit "who holds Contributor or higher on your sites," as Patchstack advises, and the Administrator list on multisite.
- Remove accounts for former staff, agencies and freelancers.
- If you do not use XML-RPC, ask your developer or host whether it can be disabled at the server level.
- Update plugins in the same session. They carry risk too, as the recent [Rank Math vulnerabilities](/rank-math-vulnerabilities-2026/) show.
- Check Search Console for security issues and unexpected new URLs.

That last point matters because a hacked site hurts search as well. Attackers often inject spam pages or redirects, as in the [Gootloader SEO poisoning](/gootloader-seo-poisoning-fbi-wordpress/) campaign. If you write custom code for WordPress, our guide to [PHP file upload security](/php-file-upload-security/) covers related hardening basics, and for the wider encryption question, see what the [OpenAI Anthropic cryptography statement](/openai-anthropic-cryptography-weaknesses/) means for site owners.
