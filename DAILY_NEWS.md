# Daily news playbook (Brandella Journal)

Every article must also pass `SEO_CHECKLIST.md` (Santaji's standing rule: always take care of SEO while writing).

The scheduled task runs twice a day and publishes 5 news articles a day: 3 in the morning run, 2 in the evening run. Follow every step. Quality beats count: publish fewer rather than publish something thin, wrong or duplicated.

## 1. Setup
- `npm ci` and `pip install --break-system-packages pyyaml pillow` if missing.
- `git pull --rebase` first. Today's date and time: use IST (Asia/Kolkata).

## 2. Find stories (last 48 hours, prefer last 24)
Scan what competitors are covering, then go to the primary source:
- Competitor news desks (topic ideas only): searchengineland.com, searchenginejournal.com, seroundtable.com, marketingland style trade press.
- Primary sources (always read and link the official one): Google Search Central blog (developers.google.com/search/blog), Google Search Status Dashboard, blog.google, Google Ads announcements (support.google.com/google-ads/announcements and blog.google/products/ads-commerce), Microsoft Advertising blog, Bing Webmaster blog, Meta newsroom and Meta for Business, LinkedIn Marketing blog, YouTube official blog, TikTok newsroom, OpenAI, Anthropic, Google DeepMind and Perplexity announcements.

Pick the stories (3 or 2, see above) that matter to marketers, spread across different sections (SEO, Paid Media, Content, Social, Digital Marketing, Artificial Intelligence, Development). At most 2 per section per run.

Duplicate check before writing each story:
- `python3 scripts/list_posts.py recent 40` and `python3 scripts/list_posts.py find <key words>`.
- Skip a story already covered unless there is genuinely new information; then write a clearly different follow up angle and link the earlier post.

## 3. Rules for using competitor sites
- Use them only to discover what is newsworthy. Never copy, closely paraphrase or follow the structure of their article.
- Every fact must come from a source you opened in this run, preferably the official announcement. If a detail only exists in one trade outlet's original reporting, link and credit that outlet in the sentence.
- No invented numbers, quotes, dates or rollout details. If something is unconfirmed, say so plainly.

## Google quality rules (apply to every post)
These follow Google Search Central guidance: helpful people-first content, E-E-A-T, the spam policies (scaled content abuse, site reputation abuse) and Google News best practices.
- People first: write for marketers who need to act, not for keywords. Ask: would a reader bookmark or share this? If not, do not publish it.
- Add original value every time: practical steps, a checklist, a comparison table, or a clear explanation of what changed vs before. Never just restate the announcement.
- One story, one article. No near-duplicate pages on the same news, no keyword variants of the same post, no doorway pages.
- Accuracy and trust: facts only from sources you opened, official source linked in the first part of the post, dates and numbers exactly as published, say clearly when something is unconfirmed or a test.
- Honest titles: the title must match the content. No clickbait, no fake urgency, no ALL CAPS, no exaggerated claims.
- Keywords used naturally. No keyword stuffing, no hidden text, no lists of keywords.
- Links: only relevant links. No paid, swapped or irrelevant links; external links only to trustworthy sites.
- Expertise signals: the real author from the rules above (never invent an author), publish date in front matter, and a short note in the text when advice is our recommendation rather than an official statement.
- YMYL caution: no financial, legal or health advice beyond the marketing topic.
- Slow down rather than lower quality: if fewer good stories exist today, publish fewer.

## Self review before publishing
Read each finished post once as an editor and fix it if any answer is no:
1. Does the intro say clearly what happened, when, and who it affects?
2. Is every fact traceable to a linked or opened source?
3. Does the post tell readers what they can do today (in its own section or woven into the story)?
4. Is it clearly different from the competitor article that inspired the topic and from our own older posts?
5. Does the title promise exactly what the post delivers?

## 4. Write the article

### Vary the structure (Santaji, 2026-12-07)
Google can spot a repeating template across a site. Never push every story through the same sections. Let each story pick its own shape and drop or merge sections that do not fit naturally:
- Mix shapes across a run: a short explainer with 2 or 3 sections, a deeper analysis, a Q and A style post, a timeline, a comparison, or a story that ends on what to do.
- Within one run, no two posts may share the same section sequence (for example intro, graphic, table, what changed, what to do, FAQ).
- Before writing, look at the last 6 posts (`python3 scripts/list_posts.py recent 6`, open them) and choose a different shape.
- After writing, run `python3 scripts/check_structure.py <slug1> <slug2> ...` (Santaji, 2026-12-09: "keep structure rotating"). It prints each post's shape and compares it with the other new posts and the last 6. Every post must print OK; also fix its warnings (table in the first section, numbered checklist as the last section, same H2 count) unless the story really needs that block there. Habits to rotate: where the table sits, how the post ends (checklist, prose advice, decision table, FAQ, a short outlook), and whether sections use H3 sub headings.
- Vary intro length, heading style (statements, questions, names of the thing), whether there is a table, FAQ or graphic, and where the practical advice sits.
- Never add a section only to fill a pattern. A missing FAQ or table is fine.
File: `src/content/posts/<slug>.md`, Markdown, front matter exactly like this:

```yaml
---
title: "Google March Core Update Starts Rolling Out: What to Check"
slug: "google-march-core-update-rolling-out"
date: "2026-11-07T09:30:00+05:30"
author: "santajigade"
categories: ["seo", "technical-seo"]
primaryCategory: "technical-seo"
tags: ["Google core update"]
description: "120 to 160 characters, includes the focus keyword, says what happened and why it matters."
focusKeyword: "google march core update"
takeaways:
  - "3 to 5 short bullets summarising the real main points of the article."
  - "Max about 25 words each, facts only from the article."
image: "/images/covers/google-march-core-update-rolling-out.webp"
imageAlt: "Google March core update rollout"
format: "md"
---
```

- `categories`: the top section slug plus at most one subcategory slug from `src/data/categories.json` (for example `["paid-media", "google-ads"]`). `primaryCategory` is the most specific one.
- `author`: `ankush-guleria` when `digital-marketing` is in categories, otherwise `santajigade`.
- `date`: now in IST with `+05:30`.
- Title: focus keyword first, 45 to 60 characters, factual, no clickbait.
- Slug: short, lowercase, contains the focus keyword, max 60 characters.

Body (1,000 to 1,300 words, plain clear English; Santaji raised the minimum from 800 on 2026-12-09 because posts kept landing just over 800. Fill the length with sourced facts, never padding):
- Intro of 2 or 3 short paragraphs: what happened, who it affects, why it matters. Focus keyword in the first paragraph.
- 2 to 6 story specific `##` headings, as many as the story needs (never Conclusion, Summary, Final Thoughts, Overview). The focus keyword in at least one heading.
- Practical advice is required (Brandella's own angle), but its form varies: a numbered checklist, a short "what to do" section, advice woven into the story sections, a worked example, or a decision table.
- FAQ only when readers have real follow up questions the body does not already answer (`## FAQ about <topic>` with 2 to 5 `###` questions ending in "?"). It becomes FAQ schema automatically. Most posts should not have one.
- A table where it genuinely helps (old vs new, dates, who is affected).
- Paragraphs of 2 or 3 sentences. No H1 in the body.
- Links inside sentences, no Sources or References section:
  - 3 to 6 external links, always including the official announcement.
  - 3 to 5 internal links to existing Brandella articles that genuinely relate (find them with `list_posts.py`). Use relative links like `/crawl-budget-explained/`.
- Absolutely no em dash or en dash characters anywhere. Hyphens inside words are fine.

## 5. Cover image
`python3 scripts/make_cover.py <slug> "<short headline, max about 70 chars>" "<primary category name>" "<top section name>"`
Then look at `public/images/covers/<slug>.webp` with the Read tool. Shorten the headline if it wraps badly.

## 5b. In-article infographics (0 to 2 per post)
Santaji asked for related infographics between the paragraphs of every article.
- Write a JSON spec in the scratchpad (not in the repo) and run `python3 scripts/make_infographic.py <spec.json>`. Types: `stats` (2 to 4 key numbers), `compare` (before vs now or feature table, 2 to 6 rows), `steps` (the "what to do now" checklist, 3 to 7 short steps). See the script header for the keys. Name them `<slug>-1`, `<slug>-2`; the script saves them as `ig-<slug>-1.webp` (keep the `ig-` prefix, otherwise the featured image is hidden on the article page).
- Place graphics where they help the reader, not in fixed slots. Vary the type and position between posts; a short post may need one graphic or none.
- Only facts that are already in the article and come from a source opened in this run. Put the source in the `source` line, or "Brandella recommendations" for our own advice. No dashes.
- Insert as Markdown with descriptive alt text (at least 10 characters): `![Alt text describing the graphic](/images/infographics/ig-<slug>-1.webp)`.
- The featured image (cover) must still show at the top of the article: after the build, `grep -c post-hero dist/<slug>/index.html` must print 1.
- Look at every graphic with the Read tool; fix text that wraps badly or overflows.
- Commit them with the post: also `git add public/images/infographics/ig-<slug>-*.webp`.
- Never use stock photos or photos of real people. The only images from other sites allowed are official company images under 5c, with a credit.

## 5c. Real visuals (at least 1 per post, Santaji 2026-12-08)
Every article needs at least one real visual from the story, in addition to the cover and infographics: a data chart, an official screenshot or image, or an embedded original post. Pick what the source actually offers; 1 to 3 per post.
- **Data chart** (when the source publishes numbers: a report, survey, earnings, a study). Write a spec in the scratchpad and run `python3 scripts/make_chart.py <spec.json>` (types `bar`, `hbar`, `line`; see the script header). Use only numbers printed in the source text you opened; never estimate values from a picture. The `source` line names the publisher, e.g. `Data: GPTZero AI Vision report, Dec 2026`. Look at the chart with Read.
- **Official image** (a screenshot or product image the company itself published in its own newsroom, blog, help center or developer docs about this news). Find the direct image URL in the page with WebFetch (ask it for the image URLs and their alt text). Never use images from news sites, competitors, social media users, stock libraries, or photos of people. Add it to `src/data/source-images.json` as `"/images/source/<slug>-1.webp": {"url": "<direct image URL>", "credit": "<Company>", "page": "<page URL>"}`. The deploy workflow downloads it (the workspace cannot); if the download fails the figure is dropped automatically, so the article never shows a broken image.
- **Embedded post** (when the news comes from an official company or executive post on X or LinkedIn). X: `<blockquote class="twitter-tweet" data-dnt="true"><a href="https://twitter.com/<user>/status/<id>"></a></blockquote><script async src="https://platform.twitter.com/widgets.js"></script>`. LinkedIn (only when the activity id is in the URL): `<iframe src="https://www.linkedin.com/embed/feed/update/urn:li:activity:<id>" height="560" width="100%" frameborder="0" allowfullscreen title="LinkedIn post by <name>" loading="lazy"></iframe>`. Wrap either in a figure with a caption.
- Charts and official images are inserted as HTML figures with a credit caption, never as plain Markdown:
  `<figure class="src-visual"><img src="/images/charts/chart-<slug>-1.webp" alt="<what it shows, 10+ characters>"><figcaption>Chart: Brandella Journal, data from <a href="<source URL>" rel="nofollow noopener" target="_blank">Publisher</a></figcaption></figure>`
  `<figure class="src-visual"><img src="/images/source/<slug>-1.webp" alt="<what it shows>"><figcaption>Image: <a href="<page URL>" rel="nofollow noopener" target="_blank">Google</a></figcaption></figure>`
- Put the visual right after the paragraph it supports. For charts you may mention it in the text ("The chart below shows ..."). For official images and embeds, do not write a separate lead-in sentence (the figure is dropped if the download fails, which would leave the sentence orphaned); put the context in the figcaption instead.
- Avoid plain promo banners, logos and title cards; prefer real product screenshots, diagrams or data.
- Commit `public/images/charts/chart-<slug>-*.webp` and `src/data/source-images.json` with the post.

## 6. Check, build, publish
- `python3 scripts/check_post.py <slug1> <slug2> ...` and `python3 scripts/check_structure.py <slug1> <slug2> ...` must print OK for every post. Fix every FAIL; read the warnings and fix them where sensible.
- `grep -P "[\x{2013}\x{2014}]" src/content/posts/<slug>.md` must print nothing.
- `npm run build` must pass, and `dist/<slug>/index.html` must exist for each post.
- Commit only the new posts, covers and infographics: `git add src/content/posts/<slugs>.md public/images/covers/<slugs>.webp public/images/infographics/ig-<slug>-*.webp public/images/charts/chart-<slug>-*.webp src/data/source-images.json`, message `news: <N> articles <YYYY-MM-DD HH:MM IST>`, then `git pull --rebase` and `git push`.
- Wait for the Deploy to Hostinger run (`gh run list -R santajigade/brandella -L 1`) and confirm it succeeded. If it fails, read the log and fix.

Linking from an older post: for each new article, add one contextual link to it from one older, genuinely related post (insert an anchor in an existing sentence or add one short sentence; change nothing else in that post) so the new article is not orphaned. Commit that file with the news posts.

Apart from that one link, never edit old posts, the theme, `.htaccess`, workflows or anything under `/tools/` in a news run. If a post cannot pass the checks, leave it out and publish the rest.
