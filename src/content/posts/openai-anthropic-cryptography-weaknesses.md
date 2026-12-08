---
title: "OpenAI Anthropic Cryptography Statement: What It Means"
slug: "openai-anthropic-cryptography-weaknesses"
date: "2026-12-07T17:44:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["OpenAI", "Anthropic", "Cryptography", "Post-quantum cryptography", "Website security"]
description: "OpenAI Anthropic cryptography statement explained: what the December 5 joint statement says, what it leaves out, and what site owners should do."
focusKeyword: "openai anthropic cryptography"
takeaways:
  - "On December 5, 2026, OpenAI and Anthropic said their researchers separately found weaknesses in some cryptography that protects the internet."
  - "They say the findings are not an immediate threat and do not affect NIST's post-quantum standards."
  - "Both companies are moving their own systems to post-quantum cryptography in the first half of 2027."
  - "Site owners should ask their hosting, CDN and payment providers about post-quantum plans rather than panic."
image: "/images/covers/openai-anthropic-cryptography-weaknesses.webp"
imageAlt: "OpenAI and Anthropic joint statement on cryptography weaknesses"
format: "md"
---

On December 5, 2026, OpenAI and Anthropic published a [joint statement on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography). It says "researchers at OpenAI and Anthropic separately found weaknesses in some of the cryptography that protects the internet." TechCrunch also links to [Anthropic's copy of the statement](https://www.anthropic.com/news/joint-statement-cryptography). Here is the title card OpenAI published with the statement.

The OpenAI Anthropic cryptography news isn't a typical marketing story, but cryptography is what protects HTTPS, and that covers your website, logins, checkout and the tools your team signs into. The companies say this is not an immediate threat, and nothing they published calls for panic.

## What the statement actually says

The companies say the findings "do not affect NIST's post-quantum standards and they aren't an immediate threat to the public." They describe the weaknesses as being "in the underlying mathematics" and say they "have always existed."

The statement ends on a general point about security: "systems earn trust by surviving repeated attempts to break them."

They also say they "promptly reported these weaknesses to the US government" and that they "strongly support the government's call to speed up the move to post-quantum cryptography." Both companies are moving their own systems forward, from "several years out to the first half of 2027."

The statement doesn't say which algorithms are affected, and the companies say they "have restricted access to these findings" and are "not publishing our methods or exact discovery timelines." OpenAI links to [Anthropic's published papers on lattice cryptography](https://github.com/anthropics/formal-math/tree/main/lattices), but the statement itself gives no technical detail about the weaknesses.

## How the week unfolded

The December 5 statement came three days after another one. Here is the order of events from the sources we read.

- **December 2:** Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle signed a short [joint statement on the move to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/). It backs U.S. government guidance urging organizations to adopt the algorithms in the NIST post-quantum standards and to "accelerate the migration as soon as possible." The signatories say they are working to support organizations and governments in making that change across the internet.
- **Before December 5:** the NSA and other agencies said the "recent advancements" "do not present an immediate and widespread threat" to existing cryptography, [TechCrunch reports](https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat).
- **December 5:** OpenAI and Anthropic released their joint statement. TechCrunch also reports that Cloudflare CEO Matthew Prince posted that people should assume "anything that uses RSA or Elliptic Curve cryptography" could be affected, and that Bitcoin and other cryptocurrencies sold off.
- **First half of 2027:** the date by which OpenAI and Anthropic say they will move their own systems.

![Timeline of the OpenAI and Anthropic cryptography statements and post-quantum migration](/images/infographics/ig-openai-anthropic-cryptography-weaknesses-1.webp)

The messages don't quite line up. The companies say there is no immediate threat to the public, while Prince's post tells people to assume RSA and elliptic curve systems could be affected. The official statements do not name those algorithms, so treat that part as one executive's view until the companies or NIST say more.

## Why the post-quantum standards matter here

Both statements point to the same place: the NIST post-quantum standards. The December 5 statement says the new findings do not affect those standards, and the December 2 statement asks organizations to move to them as soon as possible. So the weaknesses are not in the standards everyone is being asked to move to.

For a business that relies on vendors, that makes the question practical. You don't need to understand lattice mathematics. You need to know whether the companies that host your site, process your payments and run your marketing tools are moving to the NIST post-quantum algorithms, and when.

## What site owners should do about the OpenAI Anthropic cryptography news

This is our advice, not guidance from OpenAI, Anthropic or any government agency. Most marketing teams don't manage encryption themselves. Hosting companies, CDNs, payment providers and SaaS vendors do, so most of the work is asking them the right questions.

1. Email your host, CDN and payment processor and ask what their post-quantum migration plan is and when it reaches your account. Don't try to rebuild anything yourself. Several of the December 2 signatories run cloud and CDN services, so some vendors may already have an answer.
2. Write down every place your site handles logins, forms, checkout and customer data, including plugins and marketing tools. If you ever moved a site to HTTPS, our [HTTP to HTTPS migration guide](/migrate-from-http-to-https/) shows the kind of inventory that helps.
3. Keep up with routine patches such as the [WordPress 7.1.5 security release](/wordpress-7-1-5-security-release/). These findings don't change the basics.
4. Watch for scams that use the news, such as phishing emails and fake "quantum security" offers. The [FBI's Gootloader warning](/gootloader-seo-poisoning-fbi-wordpress/) shows how attackers use search results as bait.
5. If your brand writes about this, stick to what the statements say. Claims that "encryption is broken" go further than the sources.

The AI angle is easy to miss. The weaknesses were found by researchers at two AI labs, and both labs are keeping the details restricted. Anthropic already sets its own limits on how its models are used, as its [usage policy on AI answer seeding](/anthropic-usage-policy-ai-answer-seeding/) shows, and here both companies decided what to publish and what to hold back.
