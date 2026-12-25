# Brandella Journal (brandella.in) static site

Astro static site that replaced the WordPress install in November 2026. Owner: Santaji (non technical, wants short answers).

## Hard rules
- Never use em dash or en dash characters in any text written for the site.
- Every old WordPress URL must keep working: posts at `/<slug>/`, categories at `/category/<parent>/<child>/` (note `html_css` and `html_js` use underscores).
- `/tools/` belongs to the separate repo santajigade/brandella-tools. This site must never output anything under `/tools/`; rsync excludes it and never uses `--delete`.
- Never redirect an old post URL to the home page. Redirects for old slugs live in the generated block in `public/.htaccess`.

## Content
- Every article (news or evergreen, new or updated) must follow `SEO_CHECKLIST.md`.
- Posts: `src/content/posts/<slug>.md`. Front matter keys: title, slug, date, updated, author, categories, primaryCategory, tags, description, focusKeyword, image, imageAlt, words, views, format.
- `format: html` means the body is raw HTML (migrated BX FORMAT posts with their own `<style>` and `<script>`), passed through untouched. New posts can use `format: md`.
- Categories and descriptions: `src/data/categories.json` (descriptions from `scripts/category_descriptions.py`).
- Re-running `python3 scripts/migrate_wxr.py export.xml` regenerates posts, pages, categories, `scripts/wp_images.txt` and the htaccess redirect block from a WordPress export.

## Build and deploy
- `npm run build` outputs `dist/`. Push to `main` runs `.github/workflows/deploy.yml` (rsync over SSH to Hostinger). Deploy is skipped until `HOST_FINGERPRINT` in the workflow and the `SSH_KEY` secret are set.
- `fetch-images.yml` (manual, one time) downloads images from the live WordPress site into `public/wp-content/uploads/`, makes card thumbnails in `public/thumbs/`, commits and redeploys.
- Logo and icons: `scripts/make_logo.py` then `scripts/make_icons.py`.
- Article pages auto load up to 6 next articles, each in a same origin iframe (`html.embed` mode hides site chrome), so BX scripts never clash.

## Daily news
- Scheduled runs publish news posts by following `DAILY_NEWS.md` (Markdown posts, `format: md`, covers from `scripts/make_cover.py`, checks with `scripts/check_post.py`, structure rotation with `scripts/check_structure.py`, duplicate checks with `scripts/list_posts.py`). News posts need 1,000 to 1,300 words (Santaji, 2026-12-09).

## Index rescue (from 2026-12-25)
- After the December 2026 core update about 100 posts went to "Crawled, currently not indexed". RESCUE_QUEUE.md lists them; a daily scheduled task handles 10 a day following INDEX_RESCUE.md (merge thin news into stronger posts with 301s in the manual redirects block, or rebuild into real guides). News is cut to 2 posts a day (1 per run) so thin pages stop piling up.
- Category pages show a "Start here" list of the 5 most read guides; old `/tag/` URLs return 410.

## Real visuals in articles
- Every news article has at least 1 real visual (DAILY_NEWS.md 5c): charts redrawn from source numbers with `scripts/make_chart.py` (`public/images/charts/chart-<slug>-N.webp`), official company images listed in `src/data/source-images.json` and downloaded by the deploy workflow (`scripts/fetch_source_images.py`, commits them back with [skip ci]; a figure whose image failed is dropped at build), or embedded official X or LinkedIn posts. Always in a `<figure class="src-visual">` with a credit figcaption.

## Push alerts (same tool as topabcnews.com)
- Max 1 notification per day. `.github/workflows/push.yml` runs at 11:45 IST and sends the best post from the last 24 hours (`scripts/send_push.mjs`, category priority inside). Manual run: Actions > Daily push notification (mode `init` only sets up keys).
- Browser side: `public/push.js` (click only prompt: margin bell on wide screens plus footer "Daily alerts" link, nothing auto opens, close remembered in localStorage `brj_push_off`; never in embed iframes), `public/sw.js`, `public/api/subscribe.php` (the only PHP allowed by `.htaccess`).
- Subscribers and VAPID keys live on the server outside the web root: `domains/brandella.in/push-data/`. Never commit them.

## Newsletter signup
- `src/components/Newsletter.astro` (banner on every article, hidden in embed iframes) posts to `public/api/newsletter.php`.
- Emails are saved to `domains/brandella.in/newsletter-data/subscribers.csv` on the server, outside the web root (columns: email, subscribed_at_ist, page). Santaji downloads it from Hostinger File Manager and opens it in Excel. Never commit it.
- Only `subscribe.php` and `newsletter.php` may run PHP (`public/.htaccess` and `public/api/.htaccess`).

## Free SEO and AEO assets library
- `/resources/` and `/resources/seo-aeo-assets/` (hub of 36 assets). `src/data/seo-assets/index.json` lists all 36; an asset goes live when `src/data/seo-assets/<slug>.yaml` exists, otherwise its card shows "Coming soon". Never link to an asset page that is not live.
- Pages: `src/pages/resources/`; loader `src/lib/assets.ts`; styles `src/styles/assets.css` (`ra-` prefix).
- Every asset is a FULL KIT (Santaji, 2026-11-17: simple templates are "no use"). Quality bar = `keyword-research.yaml` + `scripts/assets/kit_keyword_research.py`:
  - `time` (shown as "Time to use") must be plain: "About 2 hours to set up, then about 1 hour a month to update" or "About 10 minutes for each page" (Santaji, 2026-11-24).
  - YAML with `kit: true`, `tabs` (workbook tab count shown on the download card, default 8), `kitContents`, long AI era guide in `sections` (reference tables, worked example, column guide, 30 day plan, mistakes), 7 steps, 20+ prompts incl. a chained workflow, 12 to 16 checklist items, 6 FAQs, real sources (official Google docs first, every fact from a source you opened). No em or en dashes.
  - `scripts/assets/kit_<slug_with_underscores>.py` with `build(path, asset, url)`, `PREVIEW` and `check(wb)`: a multi tab Excel workbook (Start Here, main sheet with 500 formula rows and dropdowns, Dashboard, a planning tab, Settings, AI Prompts, Checklist, Sources) with a worked demo for a fictional company. Use `scripts/assets/kitlib.py`. Only Excel 2007 era functions plus `_xlfn.MAXIFS/MINIFS/IFS/SWITCH/TEXTJOIN`.
  - Build: `RECALC=<xlsx skill>/scripts/recalc.py python3 scripts/assets/build_kits.py` (needs LibreOffice, openpyxl, pyyaml, Playwright). It writes the workbook, PDF guide, PDF checklist, prompts .md, the kit ZIP and the all kits ZIP into `public/resources/seo-aeo-assets/kits/` and a preview JSON into `src/data/seo-assets/previews/`. Zero formula errors required. Commit the generated files.
- Release pace (Santaji, 2026-11-17): only 2 new kits per day, so the library does not look like scaled content. A scheduled task does this Monday to Friday at 14:13 IST (Santaji, 2026-11-25).
- Release queue (Santaji, 2026-12-04): kits 30 to 36 are already written and fact checked in `src/data/seo-assets/queue/<slug>.yaml` (not live: the loader and build_kits.py only read the top level folder) with their `scripts/assets/kit_*.py`. Planned release: 30 and 31 on 7 Dec, 32 and 33 on 8 Dec, 34 and 35 on 9 Dec, 36 on 10 Dec. To release, `git mv` the 2 lowest numbered queue files to `src/data/seo-assets/`, set `published` and `updated` to the release date, run build_kits.py and the usual checks, commit and push. Kit files are generated only on release day, so nothing is downloadable early.

## Pinterest
- New posts reach Pinterest automatically from `/rss.xml` (each item carries its cover image).
- Older posts: `python3 scripts/make_pins.py --start YYYY-MM-DD` makes 1000x1500 pins in `public/pins/<slug>.jpg` and bulk upload CSVs in `pinterest/` (4 pins a day, 56 rows per file because Pinterest only accepts publish dates within 14 days). Boards: SEO Tips and Strategies, Google Ads and PPC, AI in Marketing, Digital Marketing and Content, Web Development Tips. The 50 newest posts (already in the feed) are skipped.

## Fast indexing
- `/news-sitemap.xml` (Google News sitemap, news posts from the last 48 hours) is listed in `robots.txt`.
- News posts (`format: md` without `kind: "guide"`) get `NewsArticle` schema; evergreen Markdown guides and reviews set `kind: "guide"` and keep `BlogPosting`.
- IndexNow: key in `INDEXNOW_KEY`, key file `public/<key>.txt`. The deploy workflow pings api.indexnow.org with every new or changed post after each upload (Bing, Yandex and others; Bing feeds ChatGPT search).

## Facebook auto posting
- After each deploy, `scripts/post_facebook.py` posts every newly added article (max 5 per deploy) to the Brandella Journal Facebook Page with title, description, up to 3 takeaways, link and hashtags. Needs GitHub secrets `FB_PAGE_ID` and `FB_PAGE_TOKEN` (long lived Page token with pages_manage_posts); skipped while they are missing. Test with `--dry-run`.
- Instagram: `scripts/make_ig.py` makes 1080x1350 infographic images in `public/ig/<slug>.jpg` before the build (3 layouts x 3 background tones, always brand green accent and logo, rotated by the post's date order so 9 posts in a row differ; preview all with `--sample <post.md>`; footer text bottom right, clear of Instagram's grid view counter), then `scripts/post_instagram.py` posts them to the Instagram account linked to the Page (same secrets; token needs instagram_basic and instagram_content_publish). Manual run: Actions > Post articles to Facebook and Instagram (manual).
- LinkedIn: Make.com free plan (scenario "Integration RSS, HTTP, LinkedIn", every 3 hours, max 3 items per run) reads `/rss.xml?src=make` and posts to the Brandella Journal company page. Post text comes from each item's `media:description` (Little Text Format, built in `src/pages/rss.xml.ts`) and the image from `media:thumbnail` (`public/ig/<slug>.jpg`, the same 1080x1350 image used for Instagram and Facebook photo posts). Keep these tags.

