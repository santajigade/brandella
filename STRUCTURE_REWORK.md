# Structure rework of templated news posts (Santaji, 2026-12-09)

Why: 94 of the 171 news posts from Nov 1 to Dec 7, 2026 share one skeleton (table near the top, infographic plus numbered checklist, FAQ at the end), and 89% have a table near the top plus a numbered checklist. Google can read that as templated content. Santaji asked for 20 posts a day to be reworked so each one has its own shape and is genuinely better. This is an improvement pass, not a rewrite for its own sake.

Queue: `REWORK_QUEUE.md` (worst first). Take the first 20 `todo` lines per run.

## Never change
- Slug, `date`, focus keyword, author, categories, cover image.
- Facts, figures, quotes and links that are correct. Never invent anything; any new fact must come from a source opened in this run.
- No em dash or en dash characters anywhere.

## For each post
1. Read the post and its official source link. If the story has a real, confirmed follow up (rollout finished, date changed, feature expanded), add it in one short paragraph with the official link. If not, add nothing new.
2. Pick a shape that fits the story and differs from the other posts in this batch: short explainer, deeper analysis, Q and A, timeline, comparison, data led, or story ending on what to do.
3. Change the structure, not just the headings:
   - Move the table out of the first section unless it really belongs there, or turn a small table into prose.
   - Drop the FAQ unless readers have real follow up questions the body does not answer. Fold a useful answer into the body. Aim for at most 1 in 3 reworked posts keeping an FAQ.
   - Rotate the ending: prose advice, a decision table, a short outlook, an FAQ or a checklist. Not a numbered checklist by default.
   - Vary the number of H2 sections (2 to 6) and the heading style. Remove stock headings like "What changed", "What this means", "What marketers should do".
   - Keep at least one practical piece of advice in whatever form fits.
   - Remove an infographic only if it no longer matches the text (leave the image file in place).
4. Apply the humanize-writing skill to changed text (cut filler, restated intros, summary lines). Keep every fact.
5. Keep 800 to 1,400 words. Set `updated` to now in IST (`"YYYY-MM-DDTHH:MM:00+05:30"`) only when the content really changed.
6. `python3 scripts/check_post.py <slug>` must not get new FAILs (pre-existing front matter issues are not yours to fix unless trivial), and the dash grep must print nothing.

## Batch checks
- `python3 scripts/check_structure.py <all 20 slugs>` must print OK for every post (they are compared with each other and the 6 newest posts).
- `npm run build` passes. Commit the posts and REWORK_QUEUE.md in one commit, `rework: <N> posts <YYYY-MM-DD>`, pull with rebase, push, confirm the Deploy to Hostinger run.
- Mark each line `done <date> <slug>` or `skip <date> <slug> <reason>` (skip when a post cannot be improved without guessing).
