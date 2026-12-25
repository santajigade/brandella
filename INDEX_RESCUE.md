# Index rescue: make "Crawled, currently not indexed" posts worth indexing

Set by Santaji on 2026-12-25. After the December 2026 core update, Google dropped about 100 posts into "Crawled, currently not indexed" (Search Console, Dec 19). The list is RESCUE_QUEUE.md. Each run handles the first 10 `todo` lines, never more. Quality beats count: a post Google ignores must become clearly more useful than before, or be merged into a stronger page.

Read CLAUDE.md, SEO_CHECKLIST.md, EVERGREEN_UPGRADE.md and STRUCTURE_REWORK.md first.

## Decide for each post (write the decision down before editing)

1. Find overlapping posts: `python3 scripts/list_posts.py find <2 or 3 topic words>`.
2. **MERGE** when the post is a short news item (or a near duplicate) and another live post covers the same topic better, or several thin posts cover one story. Usual for `news` lines.
   - Pick the strongest live post on the topic as the target (most complete, best views; prefer an evergreen guide).
   - Move every unique, still useful fact from the source into the target, in its own words, with its source link, where it fits (a dated "Update" paragraph, a timeline row, a FAQ answer). Never paste whole sections. Set the target's `updated` to now (IST) and update its `words`.
   - Delete the source post file (and its cover only if nothing else uses it).
   - Add a 301 from the old URL to the target inside the `# BEGIN manual redirects` block of public/.htaccess, under a comment `# 2026-12 index rescue merges`, in the same style as the existing lines (escape `-` as `\-`, `/?$`). Never redirect to the home page or a category.
   - Replace every internal link to the old slug in other posts with the target URL (`grep -rl "/<old-slug>/" src/content`).
   - If the source is in src/data/source-images.json or has charts, keep only what the target now uses.
3. **UPGRADE** when the post has its own useful topic (usual for `html` lines and unique news):
   - `html` (old BX FORMAT) posts: rebuild exactly as EVERGREEN_UPGRADE.md says (Markdown guide, `kind: "guide"`, 2,000 to 3,400 words, tables, FAQ only when useful, 2 infographics or a real visual, official sources opened in this run), but vary the structure as STRUCTURE_REWORK.md says so the guides do not share one skeleton.
   - `news` posts kept as news: expand to 1,000 to 1,300 words with real follow up from official sources (what changed since, how to act, a chart or official image under DAILY_NEWS.md 5c). Do not just pad.
   - Keep slug, date, author, categories and cover. Set `updated` only when content really changed.
4. **WAIT** for `guide` lines that were rebuilt on or after 2026-12-07: Google has not settled on them yet. Mark `skip <date> <slug> rebuilt recently, recheck in January` without editing.

Information gain is the test: after the change, the page must offer something the top 5 Google results for its main query do not (original example, worked numbers, a decision table, a real screenshot or chart, a checklist from official docs). Never invent facts; every new fact from a source opened in this run. No em or en dashes. Apply the humanize-writing skill (Skill tool, humanize-writing:humanize-writing) to all rewritten text.

## Checks and publish
- `python3 scripts/check_post.py <slug>` (add `--evergreen` for guides) on every changed post: no new FAIL.
- `LC_ALL=C.UTF-8 grep -rnP "[\x{2013}\x{2014}]"` on changed files prints nothing.
- For merges: the old slug appears in no post (`grep -rl "/<old-slug>/" src/content` is empty) and the redirect line exists.
- `npm run build` passes.
- Mark each line `merged <YYYY-MM-DD> <slug> -> <target>`, `upgraded <YYYY-MM-DD> <slug>` or `skip <YYYY-MM-DD> <slug> <reason>`.
- One commit `rescue: <N> posts <YYYY-MM-DD>` (posts, images, .htaccess, RESCUE_QUEUE.md), `git pull --rebase`, push to main, confirm "Deploy to Hostinger" succeeded.
