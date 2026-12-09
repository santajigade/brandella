#!/usr/bin/env python3
"""Check that new posts do not repeat the same article structure (Santaji, 2026-12-09).

Usage: python3 scripts/check_structure.py <slug> [<slug> ...]

Each Markdown post is reduced to a shape: its H2 sections in order, each with the
blocks inside it (T table, C chart, I official image, G infographic, OL numbered list,
UL bullet list, H3 sub headings, F FAQ section). Every slug given is compared with the
others given and with the 6 newest other posts.

FAIL  when two shapes are identical, or 85% or more alike.
WARN  when 70% or more alike, or when the post repeats a habit most of the last 6 posts
      share (table in the first section, numbered checklist as the last section,
      same number of H2 sections).
Exit code 1 if any FAIL.
"""
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(ROOT, "src/content/posts")


def front(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def shape(slug):
    fm, body = front(open(os.path.join(POSTS, slug + ".md"), encoding="utf-8").read())
    sections, cur = [], None
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("## "):
            head = s[3:]
            kind = "F" if re.match(r"(faq|frequently asked)", head, re.I) else ("Q" if head.endswith("?") else "S")
            cur = [kind]
            sections.append(cur)
            continue
        if cur is None:
            continue
        tok = None
        if s.startswith("### ") and cur[0] != "F":
            tok = "H3"
        elif re.match(r"^\|[-: |]+\|$", s):
            tok = "T"
        elif s.startswith("<figure") and "/images/charts/" in s:
            tok = "C"
        elif s.startswith("<figure"):
            tok = "I"
        elif s.startswith("!["):
            tok = "G"
        elif re.match(r"^1\.\s", s):
            tok = "OL"
        elif re.match(r"^[-*]\s", s):
            tok = "UL"
        if tok and (len(cur) == 1 or cur[-1] != tok):
            cur.append(tok)
    return ["%s[%s]" % (sec[0], ",".join(sec[1:])) for sec in sections]


def newest(n, exclude):
    rows = []
    for f in os.listdir(POSTS):
        if not f.endswith(".md"):
            continue
        fm, _ = front(open(os.path.join(POSTS, f), encoding="utf-8").read())
        if not re.search(r'^format:\s*"?md', fm, re.M):
            continue
        d = re.search(r'^date:\s*"?([^"\n]+)', fm, re.M)
        if d and f[:-3] not in exclude:
            rows.append((d.group(1), f[:-3]))
    return [s for _, s in sorted(rows, reverse=True)[:n]]


def sim(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def main(slugs):
    recent = newest(6, set(slugs))
    shapes = {s: shape(s) for s in slugs + recent}
    bad = False
    for s in recent:
        print("recent %-50s %s" % (s, " > ".join(shapes[s])))
    print()
    first_table = sum(1 for r in recent if shapes[r] and "T" in shapes[r][0])
    last_ol = sum(1 for r in recent if shapes[r] and shapes[r][-1].endswith("[OL]"))
    counts = [len(shapes[r]) for r in recent]
    for s in slugs:
        me, fails, warns = shapes[s], [], []
        others = [o for o in slugs if o != s] + recent
        for o in others:
            r = sim(me, shapes[o])
            if me == shapes[o] or r >= 0.85:
                fails.append("shape %d%% like %s" % (round(r * 100), o))
            elif r >= 0.7:
                warns.append("shape %d%% like %s" % (round(r * 100), o))
        if me and "T" in me[0] and first_table >= 3:
            warns.append("table in the first section again (%d of the last 6 do this)" % first_table)
        if me and me[-1].endswith("[OL]") and last_ol >= 3:
            warns.append("numbered checklist as the last section again (%d of the last 6 do this)" % last_ol)
        if counts and counts.count(len(me)) >= 4:
            warns.append("%d H2 sections, same as %d of the last 6" % (len(me), counts.count(len(me))))
        print("%s %s" % ("FAIL" if fails else "OK", s))
        print("   shape:", " > ".join(me))
        for f in fails:
            print("   FAIL", f)
        for w in warns:
            print("   warn", w)
        bad = bad or bool(fails)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
