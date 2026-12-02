#!/usr/bin/env python3
"""Post new Brandella articles to the Brandella Journal Facebook Page.

Run by the deploy workflow after upload, with the list of post files added in that push.
Needs repo secrets FB_PAGE_ID and FB_PAGE_TOKEN (a long lived Page access token with
pages_manage_posts). Does nothing if they are missing.

Usage: python3 scripts/post_facebook.py src/content/posts/a.md [src/content/posts/b.md ...] [--dry-run]
"""
import json, os, re, sys, time, urllib.parse, urllib.request

SITE = "https://brandella.in"
MAX_POSTS = 5  # per deploy, so a bulk edit never floods the Page
TAGS = {
    "seo": "#SEO #GoogleSearch", "technical-seo": "#TechnicalSEO #SEO", "seo-basics": "#SEO #GoogleSearch",
    "google-ads": "#GoogleAds #PPC", "paid-media": "#PaidMedia #PPC", "meta-ads": "#MetaAds #FacebookAds",
    "linkedin-ads": "#LinkedInAds #B2BMarketing", "display-advertising": "#DisplayAds #PPC",
    "artificial-intelligence": "#AI #AISearch", "social": "#SocialMedia #MarketingNews",
    "digital-marketing": "#DigitalMarketing #MarketingNews", "content": "#ContentMarketing",
    "development": "#WebDevelopment", "javascript": "#JavaScript #WebDev", "php": "#PHP #WebDev",
}


def front(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\r?\n(.*?)\r?\n---", raw, re.S)
    fm = m.group(1) if m else ""

    def get(k):
        mm = re.search(r'^%s:\s*(.*)$' % k, fm, re.M)
        if not mm:
            return ""
        v = mm.group(1).strip()
        try:
            return json.loads(v) if v.startswith(('"', "[")) else v
        except Exception:
            return v.strip('"')

    take = re.findall(r'^\s+-\s+(".*")\s*$', fm.split("takeaways:", 1)[1], re.M) if "takeaways:" in fm else []
    take_list = []
    for t in take:
        try:
            take_list.append(json.loads(t))
        except Exception:
            pass
    return {"slug": get("slug"), "title": get("title"), "description": get("description"),
            "cat": get("primaryCategory"), "draft": str(get("draft")).lower() == "true", "takeaways": take_list}


def caption(p):
    clean = lambda s: s.replace("\u2014", ", ").replace("\u2013", " to ")
    lines = [clean(p["title"]), "", clean(p["description"])]
    tk = p["takeaways"][:3]
    if tk:
        lines += [""] + ["\u2705 " + clean(t) for t in tk]
    lines += ["", "Read the full article: " + SITE + "/" + p["slug"] + "/", "", TAGS.get(p["cat"], "#DigitalMarketing") + " #BrandellaJournal"]
    return "\n".join(lines)


def main(args):
    dry = "--dry-run" in args
    files = [a for a in args if a.endswith(".md")]
    page, token = os.environ.get("FB_PAGE_ID", ""), os.environ.get("FB_PAGE_TOKEN", "")
    if not dry and not (page and token):
        print("Facebook posting skipped: FB_PAGE_ID or FB_PAGE_TOKEN secret not set.")
        return
    done = 0
    for f in files:
        if done >= MAX_POSTS or not os.path.exists(f):
            continue
        p = front(f)
        if p["draft"] or not p["slug"]:
            continue
        msg, link = caption(p), SITE + "/" + p["slug"] + "/"
        if dry:
            print("---- would post to Facebook:\n" + msg + "\n")
            done += 1
            continue
        # Photo post with the same 1080x1350 image as Instagram (public/ig/<slug>.jpg); the link
        # stays clickable in the caption. Falls back to a plain link post if the image is missing.
        img = SITE + "/ig/" + p["slug"] + ".jpg"
        # Photo post with the same 1080x1350 image as Instagram; the link stays clickable in the
        # caption. If Meta cannot fetch the image, fall back to a plain link post.
        tries = [("photos", {"url": img, "caption": msg, "access_token": token}),
                 ("feed", {"message": msg, "link": link, "access_token": token})]
        for endpoint, params in tries:
            data = urllib.parse.urlencode(params).encode()
            try:
                with urllib.request.urlopen("https://graph.facebook.com/%s/%s" % (page, endpoint), data=data, timeout=90) as r:
                    print("Posted to Facebook (%s):" % endpoint, p["slug"], json.loads(r.read()).get("id"))
                break
            except urllib.error.HTTPError as e:
                print("Facebook %s error for" % endpoint, p["slug"], e.code, e.read().decode()[:300])
        done += 1
        time.sleep(20)


if __name__ == "__main__":
    main(sys.argv[1:])
