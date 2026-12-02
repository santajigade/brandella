#!/usr/bin/env python3
"""Make 1080x1350 infographic images (public/ig/<slug>.jpg) for Instagram, Facebook and LinkedIn.

Each article gets one of 3 layouts (numbered cards, timeline, checklist panel) in one of
3 background tones (brand green accent and logo always), picked from the article's position in date order, so 9 posts in a row
never look the same. Text: category, title, up to 3 takeaways (or the description).
"Full article: link in bio" and brandella.in sit bottom right, clear of Instagram's
grid view counter (bottom left).

Usage: python3 scripts/make_ig.py src/content/posts/a.md [...]
       python3 scripts/make_ig.py --sample <post.md>   (all 9 variants into /tmp/ig-samples)
"""
import glob, json, os, re, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_pins import font, wrap, clean, ROOT  # noqa: E402
from post_facebook import front  # noqa: E402

W, H = 1080, 1350
OUT = os.path.join(ROOT, "public/ig")
WHITE, INK, MUTED = (255, 255, 255), (24, 30, 22), (95, 105, 90)
# accent, light accent, dark background, panel background (layout C), cream (layout B)
# Brand green accent and logo on every design; only the background tones change
# (dark green, deep navy, charcoal) so 9 posts in a row still differ.
G, GL = (108, 200, 42), (166, 239, 57)
PALETTES = [
    {"acc": G, "lite": GL, "dark": (20, 38, 10), "navy": (14, 22, 34), "cream": (250, 248, 240), "grid": (28, 50, 16), "head": G},
    {"acc": G, "lite": GL, "dark": (12, 24, 40), "navy": (20, 36, 18), "cream": (244, 248, 240), "grid": (22, 38, 58), "head": (12, 24, 40)},
    {"acc": G, "lite": GL, "dark": (26, 28, 30), "navy": (34, 34, 38), "cream": (247, 247, 244), "grid": (38, 40, 42), "head": (26, 28, 30)},
]
CATS = {c["slug"]: c["name"] for c in json.load(open(os.path.join(ROOT, "src/data/categories.json"), encoding="utf-8"))}


def post_index(slug):
    """Position of the post in date order (oldest first)."""
    rows = []
    for f in glob.glob(os.path.join(ROOT, "src/content/posts/*.md")):
        head = open(f, encoding="utf-8").read(3000)
        d = re.search(r'^date:\s*"?([^"\r\n]+)', head, re.M)
        s = re.search(r'^slug:\s*"?([^"\r\n]+)', head, re.M)
        rows.append(((d.group(1) if d else ""), (s.group(1).strip() if s else os.path.basename(f)[:-3])))
    rows.sort()
    for i, (_, s) in enumerate(rows):
        if s == slug:
            return i
    return len(rows)


def fit(d, text, maxw, sizes, weight, maxh, lh=1.22):
    f, ls = None, []
    for s in sizes:
        f = font(weight, s)
        ls = wrap(d, text, f, maxw)
        if len(ls) * s * lh <= maxh:
            break
    return f, ls


def logo(d, x, y, P, on_dark=True, box=None, letter=WHITE):
    d.rounded_rectangle([x, y, x + 46, y + 46], 10, fill=box or P["acc"])
    d.text((x + 13, y + 3), "B", font=font(800, 32), fill=letter)
    d.text((x + 60, y + 6), "Brandella Journal", font=font(800, 28), fill=WHITE if on_dark else INK)


def footer(d, P, on_dark=True, y=H - 100):
    t = "Full article: link in bio"
    f = font(600, 28)
    d.text((W - 70 - d.textlength(t, font=f), y), t, font=f, fill=(230, 236, 228) if on_dark else MUTED)
    f2 = font(800, 30)
    d.text((W - 70 - d.textlength("brandella.in", font=f2), y + 40), "brandella.in", font=f2, fill=P["lite"] if on_dark else P["acc"])


def text_block(d, lines, f, x, y, fill, lh=1.3):
    for l in lines:
        d.text((x, y), l, font=f, fill=fill)
        y += f.size * lh
    return y


def layout_cards(cat, title, pts, P):
    im = Image.new("RGB", (W, H), P["dark"])
    d = ImageDraw.Draw(im)
    for i in range(0, W, 60):
        d.line([(i, 0), (i, H)], fill=P["grid"])
    for j in range(0, H, 60):
        d.line([(0, j), (W, j)], fill=P["grid"])
    logo(d, 70, 60, P)
    ft = font(800, 24)
    tw = d.textlength(cat, font=ft)
    d.rounded_rectangle([70, 140, 70 + tw + 36, 184], 22, fill=P["lite"])
    d.text((88, 147), cat, font=ft, fill=P["dark"])
    f, ls = fit(d, title, W - 140, range(64, 40, -2), 800, 230)
    y = text_block(d, ls, f, 70, 210, WHITE, 1.22) + 30
    gap = 24
    ch = (H - 150 - y - gap * (len(pts) - 1)) // max(len(pts), 1)
    ch = min(ch, 320)
    for i, t in enumerate(pts):
        d.rounded_rectangle([70, y, W - 70, y + ch], 24, fill=WHITE)
        d.rounded_rectangle([70, y, 200, y + ch], 24, fill=P["acc"])
        d.rectangle([170, y, 200, y + ch], fill=P["acc"])
        n = "%02d" % (i + 1)
        fn = font(800, 54)
        d.text((135 - d.textlength(n, font=fn) / 2, y + ch / 2 - 38), n, font=fn, fill=WHITE)
        f2, l2 = fit(d, t, W - 70 - 230 - 30, range(34, 22, -1), 600, ch - 40, 1.3)
        text_block(d, l2, f2, 230, y + (ch - len(l2) * f2.size * 1.3) / 2, INK)
        y += ch + gap
    footer(d, P)
    return im


def layout_timeline(cat, title, pts, P):
    im = Image.new("RGB", (W, H), P["cream"])
    d = ImageDraw.Draw(im)
    green_head = P["head"] == P["acc"]
    d.rectangle([0, 0, W, 420], fill=P["head"])
    if not green_head:
        d.polygon([(0, 420), (W, 420), (W, 352), (0, 412)], fill=P["acc"])
    d.polygon([(0, 420), (W, 420), (W, 360)], fill=P["cream"])
    if green_head:
        logo(d, 70, 60, P, box=WHITE, letter=P["acc"])
    else:
        logo(d, 70, 60, P)
    d.text((70, 140), cat.upper() + "  |  WHAT CHANGED", font=font(800, 26), fill=P["dark"] if green_head else P["lite"])
    f, ls = fit(d, title, W - 140, range(64, 38, -2), 800, 190)
    text_block(d, ls, f, 70, 190, WHITE, 1.22)
    y = 470
    d.text((70, y), "KEY POINTS", font=font(800, 28), fill=P["acc"])
    y += 70
    seg = (H - 160 - y) // max(len(pts), 1)
    if len(pts) > 1:
        d.line([(105, y + 20), (105, y + seg * (len(pts) - 1) + 20)], fill=(205, 212, 205), width=6)
    for i, t in enumerate(pts):
        cy = y + 20
        d.ellipse([75, cy - 30, 135, cy + 30], fill=P["acc"], outline=P["cream"], width=6)
        n = str(i + 1)
        fn = font(800, 32)
        d.text((105 - d.textlength(n, font=fn) / 2, cy - 24), n, font=fn, fill=WHITE)
        f2, l2 = fit(d, t, W - 70 - 170, range(34, 22, -1), 600, seg - 30, 1.3)
        text_block(d, l2, f2, 170, y, INK)
        y += seg
    d.line([(70, H - 125), (W - 70, H - 125)], fill=(210, 216, 208), width=2)
    footer(d, P, on_dark=False)
    return im


def layout_checklist(cat, title, pts, P):
    im = Image.new("RGB", (W, H), P["navy"])
    d = ImageDraw.Draw(im)
    d.ellipse([W - 420, -260, W + 260, 420], fill=tuple(int(a * 0.25 + b * 0.75) for a, b in zip(P["acc"], P["navy"])))
    logo(d, 70, 60, P)
    d.text((70, 150), cat.upper(), font=font(800, 26), fill=P["lite"])
    d.rectangle([70, 192, 170, 198], fill=P["lite"])
    f, ls = fit(d, title, W - 140, range(70, 40, -2), 800, 260)
    y = text_block(d, ls, f, 70, 225, WHITE, 1.2)
    py = max(int(y) + 40, 540)
    d.rounded_rectangle([50, py, W - 50, H - 140], 36, fill=WHITE)
    d.text((100, py + 40), "IN 30 SECONDS", font=font(800, 28), fill=P["acc"])
    y = py + 110
    seg = (H - 140 - 40 - y) // max(len(pts), 1)
    for i, t in enumerate(pts):
        d.rounded_rectangle([100, y + 4, 150, y + 54], 12, fill=P["lite"])
        d.line([(112, y + 30), (122, y + 42), (140, y + 18)], fill=P["dark"], width=7)
        f2, l2 = fit(d, t, W - 100 - 190, range(34, 22, -1), 600, seg - 36, 1.3)
        text_block(d, l2, f2, 180, y, INK)
        y += seg
        if i < len(pts) - 1:
            d.line([(180, y - 20), (W - 100, y - 20)], fill=(230, 232, 228), width=2)
    footer(d, P)
    return im


LAYOUTS = [layout_cards, layout_timeline, layout_checklist]


def render(path, variant=None):
    p = front(path)
    cat = CATS.get(p["cat"], "Brandella Journal")
    title = clean(p["title"])
    pts = [clean(t) for t in p["takeaways"][:3]] or [clean(p["description"])]
    i = post_index(p["slug"]) if variant is None else variant
    return p["slug"], LAYOUTS[i % 3](cat, title, pts, PALETTES[(i // 3) % 3])


def make(path):
    slug, im = render(path)
    if not slug:
        return None
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, slug + ".jpg")
    im.save(out, "JPEG", quality=90)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--sample":
        os.makedirs("/tmp/ig-samples", exist_ok=True)
        for v in range(9):
            render(a[1], v)[1].save("/tmp/ig-samples/variant-%d.jpg" % (v + 1), "JPEG", quality=90)
        print("/tmp/ig-samples")
    else:
        for f in a:
            if f.endswith(".md") and os.path.exists(f):
                print("Instagram image:", make(f))
