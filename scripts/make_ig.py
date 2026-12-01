#!/usr/bin/env python3
"""Make 1080x1350 Instagram images (public/ig/<slug>.jpg) and 1200x627 LinkedIn thumbnails (<slug>-li.jpg).

Instagram needs a public JPEG for every post. Each image shows the article cover on top
and the title below on the Brandella green. Run before the build so the images are uploaded.

Usage: python3 scripts/make_ig.py src/content/posts/a.md [...]
"""
import os, sys
from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_pins import font, wrap, clean, DARK, LIME, WHITE, SOFT, ROOT  # noqa: E402
from post_facebook import front  # noqa: E402

W, H = 1080, 1350
OUT = os.path.join(ROOT, "public/ig")


def image_path(path):
    import re
    raw = open(path, encoding="utf-8").read()
    m = re.search(r'^image:\s*"?([^"\r\n]+)"?', raw, re.M)
    if not m:
        return None
    p = os.path.join(ROOT, "public", m.group(1).lstrip("/"))
    return p if os.path.exists(p) else None


def make(path):
    p = front(path)
    if not p["slug"]:
        return None
    out = os.path.join(OUT, p["slug"] + ".jpg")
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img)
    src = image_path(path)
    top = 0
    if src:
        cov = ImageOps.fit(Image.open(src).convert("RGB"), (W, 608), Image.LANCZOS)
        img.paste(cov, (0, 0))
        top = 608
    d.rectangle([0, top, W, top + 10], fill=LIME)
    y = top + 56
    # Generated covers already carry the title, so show the key points instead.
    has_title = bool(src) and "/images/covers/" in src.replace(os.sep, "/")
    items = [clean(t) for t in p["takeaways"][:3]] or [clean(p["description"])]
    blocks = [] if has_title else [("title", clean(p["title"]))]
    blocks += [("point", t) for t in items]
    d.text((70, y), "KEY POINTS" if has_title else "BRANDELLA JOURNAL", font=font(800, 30), fill=LIME)
    y += 62
    room = H - y - 150
    size = 40
    while size > 24:
        tf, pf = font(800, int(size * 1.4)), font(600, size)
        lay = []
        for kind, txt in blocks:
            f = tf if kind == "title" else pf
            ind = 0 if kind == "title" else 44
            lay.append((kind, f, ind, wrap(d, txt, f, W - 140 - ind)))
        need = sum(len(ls) * f.size * 1.3 + 22 for _, f, _, ls in lay)
        if need <= room:
            break
        size -= 2
    for kind, f, ind, ls in lay:
        if kind == "point":
            d.ellipse([70, y + f.size * 0.35, 70 + f.size * 0.5, y + f.size * 0.85], fill=LIME)
        for ln in ls:
            d.text((70 + ind, y), ln, font=f, fill=WHITE)
            y += int(f.size * 1.3)
        y += 22
    d.text((70, H - 110), "Read the full article: link in bio", font=font(600, 32), fill=SOFT)
    d.text((70, H - 66), "brandella.in", font=font(800, 30), fill=LIME)
    os.makedirs(OUT, exist_ok=True)
    img.save(out, "JPEG", quality=88)
    # LinkedIn link card thumbnail (1200x627 JPEG; LinkedIn does not take WebP).
    wide = Image.open(src).convert("RGB") if src else img
    ImageOps.fit(wide, (1200, 627), Image.LANCZOS).save(os.path.join(OUT, p["slug"] + "-li.jpg"), "JPEG", quality=88)
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        if a.endswith(".md") and os.path.exists(a):
            print("Instagram image:", make(a))
