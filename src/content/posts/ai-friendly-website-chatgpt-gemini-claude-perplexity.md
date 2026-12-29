---
title: "AI Friendly Website Setup: Bots, robots.txt and Firewalls"
slug: "ai-friendly-website-chatgpt-gemini-claude-perplexity"
date: "2026-08-23T15:59:41"
updated: "2026-12-29T12:52:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
description: "AI friendly website setup: every ChatGPT, Claude, Perplexity and Google bot explained, a working robots.txt, firewall rules and tests to run."
focusKeyword: "AI Friendly Website"
takeaways:
  - "Search bots and training bots are separate. Blocking GPTBot or ClaudeBot stops training use, while OAI-SearchBot, Claude-SearchBot and PerplexityBot decide whether you can be shown."
  - "Google-Extended does not affect Google Search inclusion or ranking. AI Overviews and AI Mode follow your Googlebot rules and snippet controls."
  - "ChatGPT-User and Perplexity-User fetch pages for a person's request, and their companies say robots.txt may not apply to them."
  - "A firewall can block a bot that robots.txt allows. Perplexity documents Cloudflare and AWS WAF allow rules that match user agent plus IP ranges."
  - "Test with your server logs and each company's published IP lists, then allow up to 24 hours for OpenAI and Perplexity to pick up robots.txt changes."
image: "/wp-content/uploads/2026/08/AI-friendly-website.webp"
imageAlt: "AI friendly website"
words: 2355
views: 75
kind: "guide"
format: "md"
---

An AI friendly website is one that the search bots of ChatGPT, Claude, Perplexity and Google can reach, read and quote, while you keep control over which companies may train models on your pages. Most sites that are invisible in AI answers are not shut out on purpose. An old robots.txt rule, a firewall setting or a page that only fills in after JavaScript runs is usually the cause.

This guide is the setup part of the job. It lists every bot by name, gives you a robots.txt you can copy, covers firewall and CDN rules, and ends with tests you can run in an afternoon. If you want to know what decides whether an engine picks your page once it can read it, that is a separate question, covered in our guide to [AI search ranking factors](/ai-search-ranking-factors-what-matters/).

We first published this page in August 2026. In December 2026 we rebuilt it from the official crawler documentation of OpenAI, Anthropic, Perplexity and Google. The rebuild also fixes a mistake in our old robots.txt example, which listed ClaudeBot and Google-Extended as search bots.

## Three kinds of AI bots, three different decisions

Every big AI company now runs more than one bot, and each bot has one job. Once you sort them into three groups, the robots.txt decisions get simple.

**Search bots** crawl pages so the company can show and link them in AI search answers. Blocking one of these is what makes you disappear from that engine's answers.

**Training bots** (or training tokens) collect content that may be used to train future models. Blocking these is a rights decision. It does not remove you from AI search.

**User fetchers** visit a page because a person asked the assistant to, for example by pasting your URL into a chat. These are not automatic crawlers, and two of the four companies say robots.txt may not apply to them.

Google is the odd one out. It does not run a separate AI search crawler at all. AI Overviews and AI Mode are Search features, so they use Googlebot.

## Every AI bot that matters, one by one

The table below comes straight from each company's own documentation, checked in December 2026.

| Company | Bot or token | What it does | What blocking it means |
|---|---|---|---|
| OpenAI | OAI-SearchBot | Finds sites to show in ChatGPT search | Your pages will not be shown in ChatGPT search answers, though they can still appear as navigational links |
| OpenAI | GPTBot | Crawls content that may be used to train OpenAI foundation models | Signals your content should not be used for training |
| OpenAI | ChatGPT-User | Fetches a page when a ChatGPT or Custom GPT user asks | Robots.txt rules may not apply; not used to decide search inclusion |
| OpenAI | OAI-AdsBot | Visits only landing pages submitted as ChatGPT ads | Only matters if you run ChatGPT ads |
| Anthropic | Claude-SearchBot | Indexes content to improve Claude's search results | Stops your content being indexed for Claude's search |
| Anthropic | ClaudeBot | Collects training data | Future content is excluded from training datasets |
| Anthropic | Claude-User | Fetches pages when Claude users ask questions | May reduce your visibility in user directed web search |
| Perplexity | PerplexityBot | Surfaces and links sites in Perplexity search results; not used for foundation model training | You drop out of Perplexity search results |
| Perplexity | Perplexity-User | Fetches pages for user requests; not for crawling or training | Perplexity says it generally ignores robots.txt rules |
| Google | Googlebot | Crawls for Google Search, including all Search features such as AI Overviews and AI Mode | You drop out of Google Search entirely |
| Google | Google-Extended | A product token, not a separate crawler: controls use of crawled content for training future models and for grounding outside Search | No effect on Google Search inclusion or ranking |

Sources: [OpenAI's bots page](https://developers.openai.com/api/docs/bots), [Anthropic's crawler help article](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) (updated November 4, 2026), [Perplexity's crawler docs](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md) and [Google's Google-Extended page](https://developers.google.com/crawling/docs/google-extended).

OpenAI says each of its settings is independent, so blocking GPTBot does nothing to OAI-SearchBot. And Google is direct about its token: "Google-Extended doesn't impact a site's inclusion in Google Search nor is it used as a ranking signal in Google Search."

![AI friendly website bot map: which bots to allow for AI search and which ones only control training](/images/infographics/ig-ai-friendly-website-chatgpt-gemini-claude-perplexity-1.webp)

### A note on the old "Google-Extended controls AI Overviews" idea

Many guides, including our old version of this page, put Google-Extended next to the search bots. That mixes up two things. Your [Googlebot rules](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) cover Google Search and every Search feature, so AI Overviews and AI Mode follow them. Google-Extended only covers training and grounding outside Search.

So if you want to keep pages out of AI Overviews without leaving Google Search, robots.txt is the wrong tool. You use snippet controls instead, covered further down.

## A working robots.txt for an AI friendly website

Here is a robots.txt that keeps you visible in AI search and opts out of model training. If you are happy for your content to be used in training, delete the second group. Everything else stays the same.

```
#1. AI search bots and user fetchers: allowed, so pages can be shown and cited
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
Allow: /
Disallow: /wp-admin/
Disallow: /cart/
Disallow: /checkout/
Disallow: /account/

#2. Training only: opt out (delete this group to allow training)
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

#3. Everyone else, including Googlebot (AI Overviews and AI Mode)
User-agent: *
Disallow: /wp-admin/
Disallow: /cart/
Disallow: /checkout/
Disallow: /account/

Sitemap: https://www.example.com/sitemap.xml
```

### Why the private paths appear twice

A crawler follows only the most specific group that names it. Once OAI-SearchBot finds its own group, it ignores the `User-agent: *` group completely. If group 1 said only `Allow: /`, your admin and checkout paths would be open to those bots. So repeat any private path in every named group.

### What changed from our old example

The old version put ClaudeBot and Google-Extended in the "allow for search" group. Anthropic says ClaudeBot is its training crawler, and Claude-SearchBot handles search. Google-Extended is the training and grounding token, as covered above. Both now sit in the training group, where they belong.

The old file also listed CCBot as a training crawler to block. We have left it out here because this guide only covers bots whose owners we could check in official documentation. If you already block it, there is no reason to remove the line.

### Optional extras

- **Crawl delay for Anthropic.** Anthropic's bots honor the non standard `Crawl-delay` directive. For example, a group with `User-agent: ClaudeBot` and `Crawl-delay: 1` slows ClaudeBot down without blocking it. Google and most others ignore this directive.
- **Every subdomain.** Anthropic notes that you need to block on every subdomain you want covered. Each subdomain reads its own robots.txt, so `blog.example.com` needs its own file.
- **A wider "no AI training" signal.** From October 30, 2026, Anthropic says it honors a "no AI training" signal based on an IETF aipref draft, and rules that name ClaudeBot directly take priority. Google says it intends to support `user-agent: __usage_ai-training` in early 2027. Until both are settled, naming each training bot, as in group 2, is the dependable option.

For the general syntax of the file, wildcards and testing, our [robots.txt guide with examples](/robots-txt-complete-guide/) covers it line by line.

## Controlling what Google's AI features can quote

Because AI Overviews and AI Mode run on Googlebot, you control them at the page level with the same tools that control normal snippets. Google's [robots meta tag documentation](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) spells this out.

| Control | Where it goes | Effect on Google's AI features |
|---|---|---|
| `nosnippet` | Robots meta tag or X-Robots-Tag header | Also stops the content being used as a direct input for AI Overviews and AI Mode |
| `max-snippet:[number]` | Robots meta tag | Also limits how much text can be used as a direct input |
| `max-snippet:0` | Robots meta tag | Same as `nosnippet` |
| `data-nosnippet` | Attribute on a `span`, `div` or `section` | Keeps that part of the page out of snippets |

When rules conflict, Google applies the most restrictive one. That is worth checking on an AI friendly website, because many SEO plugins add `max-snippet` values by default, and a low number quietly limits what Google's AI features can quote from you.

## When robots.txt says yes but the firewall says no

Robots.txt is a polite request that bots read. A web application firewall (WAF) or CDN bot shield sits in front of your server and can refuse the request before the bot ever sees robots.txt. If your logs show AI bots getting 403 errors or challenge pages, robots.txt is not the problem.

Perplexity's [crawler documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md) is the most detailed of the four on this. It recommends allowing PerplexityBot and permitting its IP ranges, and it describes two setups.

**Cloudflare:** create a WAF custom rule that matches the bot's user agent and its published IP ranges, set the action to Skip, and place it above your blocking rules. Perplexity also warns that Bot Fight Mode cannot be skipped with WAF custom rules, so if that mode is on, a custom rule alone will not let the bot through.

**AWS WAF:** create an IP set for each bot, combine it with a user agent match, set the action to Allow, and give the rule a higher priority than your block rules.

Match both, because anyone can type "PerplexityBot" into a fake request. The IP list is what proves the request really came from the company. Here are the official lists:

| Bot | Official IP list |
|---|---|
| OAI-SearchBot | `https://openai.com/searchbot.json` |
| GPTBot | `https://openai.com/gptbot.json` |
| ChatGPT-User | `https://openai.com/chatgpt-user.json` |
| OAI-AdsBot | `https://openai.com/adsbot.json` |
| Anthropic bots | `https://claude.com/crawling/bots.json` |
| PerplexityBot | `https://www.perplexity.ai/perplexitybot.json` |
| Perplexity-User | `https://www.perplexity.ai/perplexity-user.json` |

These lists change, and Perplexity tells site owners to refresh them regularly. A rule built on last year's IP list will start blocking the real bot as soon as its addresses move.

The reverse is true for blocking. Anthropic warns that blocking its IP addresses "may not work correctly or persistently guarantee an opt-out". If you want Anthropic out, use robots.txt.

## Make sure bots can read the page, not just reach it

A bot that gets past robots.txt and the firewall still has to find your words in the HTML your server sends back.

None of the four companies publishes a clear statement of how much JavaScript its AI bots run. So the safe approach is to put the main content, headings, prices and dates in the first HTML your server sends. If the answer to a reader's question only appears after a client side framework loads, you are betting that every bot renders the page. Our walkthrough on [structuring HTML for AI crawlability](/structuring-html-for-ai-crawlability/) shows how to check what a bot actually receives.

Google's [guide to AI features in Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) points the same way. Its best practices are the normal ones: crawlable pages, a good page experience, fewer duplicate pages and content that meets Google's technical requirements. A page has to be indexed and eligible to show with a snippet before it can be a supporting link in AI Overviews or AI Mode.

## Things you do not need to add

A lot of "AI optimization" advice asks you to build new files and markup. Google's AI features guide says you do not need special machine readable files, special schema or AI specific chunking or phrasing to appear in its AI features. It also warns against scaled content and so called "AEO/GEO hacks", and says AEO and GEO are still SEO.

That includes llms.txt. Our old version of this page recommended it. It costs little to add, but no company in this guide lists it as a requirement, and Google says you do not need new machine readable files. Our [llms.txt explainer](/llms-txt-explained/) covers who might still find it useful.

## Test your AI friendly website setup in an afternoon

These checks use only your own server, the published IP lists and free webmaster tools.

1. **Read your live robots.txt.** Open `https://yourdomain.com/robots.txt` and look for any group that names the search bots or a blanket `User-agent: *` with `Disallow: /`. Do the same on every subdomain.
2. **Request a page with a bot user agent.** Use `curl -A "PerplexityBot" https://yourdomain.com/` (or any bot name). A block or challenge page means a user agent rule is in the way. A clean answer does not prove the real bot gets through, because many rules also check IP addresses.
3. **Search your access logs for each bot name.** Filter by OAI-SearchBot, Claude-SearchBot and PerplexityBot. Check the status codes. A run of 403 or 503 answers points to a firewall or rate limit rule.
4. **Verify the IP addresses.** Compare the IPs on those log lines against the official JSON lists above. A bot name from an IP outside the list is someone pretending.
5. **Check the WAF event log.** In Cloudflare or AWS, look for blocked or challenged requests with those user agents. Fix the rule order so your allow rule runs first.
6. **View the raw HTML.** Use your browser's "view source" (not the inspector) on a key page and confirm the main answer is there before any script runs.
7. **Scan for snippet limits.** Look for `nosnippet` or low `max-snippet` values in the page head and in X-Robots-Tag headers.
8. **Wait, then look again.** OpenAI says robots.txt changes for search take about 24 hours, and Perplexity says up to 24 hours. After that, check your logs for successful 200 responses.

![Eight step test for an AI friendly website, from robots.txt to server logs](/images/infographics/ig-ai-friendly-website-chatgpt-gemini-claude-perplexity-2.webp)

Once bots are getting through, measure the result. Google Search Console has a generative AI performance report, and Bing Webmaster Tools has an [AI Performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview) that shows citations across Microsoft Copilot and AI summaries in Bing. Bing has also added separate grounding preferences for AI use, covered in our piece on [Bing AI grounding preferences](/bing-ai-grounding-preferences/).

## FAQ about AI friendly website setup

### Will blocking GPTBot remove my site from ChatGPT search?

No. OpenAI treats each bot setting as independent. GPTBot covers training only. ChatGPT search uses OAI-SearchBot, so as long as that one is allowed, your pages can still be shown.

### Does blocking Google-Extended keep me out of AI Overviews?

No. Google-Extended does not affect Google Search, and AI Overviews and AI Mode are part of Search, so they follow your Googlebot rules. To limit what Google's AI features quote, use `nosnippet`, `max-snippet` or `data-nosnippet`.

### Why do I still see ChatGPT-User or Perplexity-User after blocking them?

Both are fetchers that act on a person's request. OpenAI says robots.txt rules may not apply to ChatGPT-User, and Perplexity says Perplexity-User generally ignores robots.txt. Blocking them is mostly a firewall decision, and doing so also stops people from sharing your page in those assistants.

### How long until my robots.txt changes work?

OpenAI says about 24 hours for search and Perplexity says up to 24 hours. Anthropic does not give a time, so check your logs after a day or two.
