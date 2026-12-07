# Evergreen upgrade: rebuild one older guide to rank on page 1

Used by the daily evergreen upgrade task (pages listed in UPGRADE_QUEUE.md). Set by Santaji on 2026-12-07: pages that already get Google impressions but rank on page 3 or lower are rebuilt into the best answer for their searches.

Read CLAUDE.md, SEO_CHECKLIST.md and src/content/posts/brand24-review.md (the model for a Markdown guide) first. Owner: Santaji. Goal: this page already gets many Google impressions but ranks on page 4 to 8. Rebuild it so it is clearly the best, most complete answer for its searches and can reach the top 10.

## Your page
Edit ONLY `src/content/posts/<slug>.md` and your own infographic files `public/images/infographics/ig-<slug>-*.webp`. Keep temp files outside the repo, in /tmp/upg/<slug>/.

If Santaji gave a Search Console query list for the page, use it; otherwise collect the search variants from Google autocomplete and People Also Ask while researching. Cover every distinct intent naturally (definitions, "example", "html code", "meaning", "options", "tool", etc.).

## Steps
1. Read the current post fully (it is `format: "html"`, a BX FORMAT page with its own style). Keep every useful fact, example and image from it.
2. Research: WebSearch the main query and 2 or 3 variants, open the top 5 ranking pages and the official sources (Google Search Central, LinkedIn Marketing docs, schema.org, Google Analytics help, etc.). List what the top pages cover, then plan an outline that covers all of it plus what they miss (worked examples, tables, decision checklists, common mistakes, 2026 changes). Every fact must come from a page you opened in this run; link official sources inside the sentence.
3. Rewrite the post as a Markdown guide:
   - Front matter: keep `title` style rules (focus keyword near the start, 45 to 60 characters), `slug` UNCHANGED, `date` UNCHANGED, set `updated` to the current IST date and time, keep author, categories, primaryCategory, image, imageAlt, views. Keep the `focusKeyword` unless the query list clearly shows a better head term for this page (it must not be used as focusKeyword by any other post: check with `python3 scripts/list_posts.py find <words>`). Description 120 to 160 characters with the focus keyword. `takeaways` 3 to 5 bullets written from the new article. Set `format: "md"` and `kind: "guide"`. Update `words` to the new body word count.
   - Body 2,500 to 3,400 words. Answer the main question in the first 2 or 3 sentences (focus keyword in the first paragraph). Clear `##` and `###` headings, focus keyword in at least one H2. Short paragraphs (2 or 3 sentences). At least 2 tables. Code blocks where relevant (HTML, JSON-LD). A practical checklist or step section. A "Common mistakes" section. An `## FAQ about <topic>` section with 5 to 7 `###` questions ending in "?", taken from the real search variants and People Also Ask.
   - 4 to 6 internal links to existing Brandella posts that genuinely relate (find them with `python3 scripts/list_posts.py find <words>`; link as `/<slug>/`). 3 to 6 external links to official or authoritative sources.
   - 2 infographics: write JSON specs in /tmp/upg/<slug>/ and run `python3 scripts/make_infographic.py <spec.json>` (types stats, compare, steps; name them `<slug>-1` and `<slug>-2`; read the script header). Insert as `![descriptive alt text](/images/infographics/ig-<slug>-1.webp)` between sections. Look at each image with the Read tool and fix any layout problem.
   - No em dash or en dash characters anywhere. No "Conclusion" or "Summary" heading. No Related Articles box. No H1 in the body.
4. Humanize: load the skill "humanize-writing:humanize-writing" with the Skill tool and apply it to the body, title, description and takeaways (keep every fact, link, table, heading, FAQ and code block; add nothing new).
5. Check: `python3 scripts/check_post.py --evergreen <slug>` must show no FAIL (it allows 1,200 to 3,500 words). Also run `LC_ALL=C.UTF-8 grep -nP "[\x{2013}\x{2014}]" src/content/posts/<slug>.md` (must print nothing).

## After the rewrite
Mark the line in UPGRADE_QUEUE.md as `done <YYYY-MM-DD>`, run `npm run build`, commit the post, its infographics and UPGRADE_QUEUE.md (message `upgrade: <slug>`), pull with rebase, push to main and confirm the deploy succeeded. Never push a failing build; if a page cannot pass, revert it and mark it `skip <date> <reason>`.
