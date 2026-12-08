#!/usr/bin/env python3
"""Download official images listed in src/data/source-images.json into public/images/source/.

Runs in the deploy workflow (the Claude workspace cannot reach these sites). Each key is the site path used
in the article, e.g. "/images/source/<slug>-1.webp"; the value is {"url": <direct image URL on the
company's own site>, "credit": "LinkedIn", "page": <page where the image is published>}.
Images that fail to download or are smaller than 400 px wide are skipped, and the article build then
drops that figure (see withImageSizes in src/lib/site.ts), so a bad URL never shows a broken image.
"""
import io
import json
import os
import sys
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "src/data/source-images.json")))
UA = "Mozilla/5.0 (compatible; BrandellaJournal/1.0; +https://brandella.in/)"
got = 0
for path, meta in data.items():
    out = os.path.join(ROOT, "public", path.lstrip("/"))
    if os.path.exists(out):
        continue
    try:
        req = urllib.request.Request(meta["url"], headers={"User-Agent": UA, "Referer": meta.get("page", "")})
        raw = urllib.request.urlopen(req, timeout=40).read()
        im = Image.open(io.BytesIO(raw))
        im.load()
        if im.width < 400:
            print("skip, too small (%dpx): %s" % (im.width, meta["url"]))
            continue
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA")
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        im.save(out, "WEBP", quality=85, method=6)
        got += 1
        print("saved", path)
    except Exception as e:  # noqa: BLE001
        print("skip %s: %s" % (meta.get("url"), e), file=sys.stderr)
print("downloaded", got)
