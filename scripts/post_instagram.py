#!/usr/bin/env python3
"""Post new Brandella articles to the Instagram account linked to the Brandella Journal Page.

Uses the same secrets as Facebook (FB_PAGE_ID, FB_PAGE_TOKEN). The Page token needs
instagram_basic and instagram_content_publish. The image must already be live at
https://brandella.in/ig/<slug>.jpg (made by scripts/make_ig.py before the build).

Usage: python3 scripts/post_instagram.py src/content/posts/a.md [...] [--dry-run]
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from post_facebook import front, TAGS, SITE, MAX_POSTS  # noqa: E402

G = "https://graph.facebook.com/v27.0/"
EXTRA = "#DigitalMarketing #MarketingTips #MarketingNews #BrandellaJournal"


def api(path, params, post=False):
    data = urllib.parse.urlencode(params).encode()
    url = G + path if post else G + path + "?" + data.decode()
    req = urllib.request.Request(url, data=data if post else None)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def caption(p):
    clean = lambda s: s.replace("—", ", ").replace("–", " to ")
    lines = [clean(p["title"]), "", clean(p["description"])]
    tk = p["takeaways"][:3]
    if tk:
        lines += [""] + ["✅ " + clean(t) for t in tk]
    lines += ["", "\U0001F517 Read the full article: link in bio, or visit " + SITE.replace("https://", "") + "/" + p["slug"] + "/",
              "", " ".join(dict.fromkeys((TAGS.get(p["cat"], "") + " " + EXTRA).split()))]
    return "\n".join(lines)[:2200]


def main(args):
    dry = "--dry-run" in args
    files = [a for a in args if a.endswith(".md")]
    page, token = os.environ.get("FB_PAGE_ID", ""), os.environ.get("FB_PAGE_TOKEN", "")
    if dry:
        for f in files[:MAX_POSTS]:
            print("---- would post to Instagram:\n" + caption(front(f)) + "\n")
        return
    if not (page and token):
        print("Instagram posting skipped: FB_PAGE_ID or FB_PAGE_TOKEN secret not set.")
        return
    try:
        ig = api(page, {"fields": "instagram_business_account", "access_token": token}).get("instagram_business_account", {}).get("id")
    except urllib.error.HTTPError as e:
        print("Instagram skipped:", e.code, e.read().decode()[:300])
        return
    if not ig:
        print("Instagram skipped: no Instagram account linked to the Page (or token lacks instagram_basic).")
        return
    done = 0
    for f in files:
        if done >= MAX_POSTS or not os.path.exists(f):
            continue
        p = front(f)
        if p["draft"] or not p["slug"]:
            continue
        img = SITE + "/ig/" + p["slug"] + ".jpg"
        try:
            urllib.request.urlopen(urllib.request.Request(img, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (compatible; BrandellaBot/1.0)"}), timeout=30)
        except Exception as e:
            print("Instagram skipped for", p["slug"], "image not live:", e)
            continue
        try:
            cid = api(ig + "/media", {"image_url": img, "caption": caption(p), "access_token": token}, post=True)["id"]
            for _ in range(20):
                st = api(cid, {"fields": "status_code", "access_token": token}).get("status_code")
                if st in ("FINISHED", "ERROR", "EXPIRED"):
                    break
                time.sleep(5)
            if st != "FINISHED":
                print("Instagram media not ready for", p["slug"], st)
                continue
            mid = api(ig + "/media_publish", {"creation_id": cid, "access_token": token}, post=True).get("id")
            print("Posted to Instagram:", p["slug"], mid)
        except urllib.error.HTTPError as e:
            print("Instagram error for", p["slug"], e.code, e.read().decode()[:300])
        done += 1
        time.sleep(20)


if __name__ == "__main__":
    main(sys.argv[1:])
