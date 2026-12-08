#!/usr/bin/env python3
"""Make a clean data chart (1200 px wide WebP) for an article, redrawn from a source's published numbers.

Usage: python3 scripts/make_chart.py <spec.json>
Writes public/images/charts/chart-<name>.webp and prints its site path.

Spec keys:
  name      "<slug>-1" (saved as chart-<slug>-1; the chart- prefix keeps the featured image visible)
  type      "bar" | "hbar" | "line"
  title     chart title, e.g. "Share of feed posts flagged as AI, by platform"
  subtitle  optional one line under the title (what was measured, period)
  labels    category or x axis labels, e.g. ["LinkedIn", "Facebook", "X"]
  series    [{"name": "AI posts", "values": [42, 25, 13]}]  (1 to 3 series; bar and line take several)
  unit      optional suffix for value labels, e.g. "%" or "M"
  prefix    optional prefix for value labels, e.g. "$"
  source    REQUIRED, e.g. "Data: GPTZero AI Vision report, Dec 2026"

Use only numbers the source publishes (opened in this run). Never estimate or read values off a picture.
"""
import json
import os
import sys

import logging
import matplotlib
matplotlib.use("Agg")
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "scripts/fonts")
for f in os.listdir(FONTS):
    if f.endswith(".ttf"):
        font_manager.fontManager.addfont(os.path.join(FONTS, f))
plt.rcParams["font.family"] = "Open Sans"

GREEN, DARK, NAVY, GREY, INK, MUTED, GRID = "#6CC82A", "#2E7D1E", "#1F3A5F", "#BDBDBD", "#111111", "#666666", "#E6E6E6"
COLORS = [GREEN, NAVY, "#E39B2B"]
DASHES = (chr(0x2013), chr(0x2014))


def fmt(v, spec):
    s = ("%g" % v) if isinstance(v, (int, float)) else str(v)
    return spec.get("prefix", "") + s + spec.get("unit", "")


def main(path):
    spec = json.load(open(path))
    for k in ("name", "type", "title", "labels", "series", "source"):
        if not spec.get(k):
            sys.exit("missing key: " + k)
    text = json.dumps(spec, ensure_ascii=False)
    if any(d in text for d in DASHES):
        sys.exit("spec contains an em or en dash")
    labels, series, kind = spec["labels"], spec["series"], spec["type"]
    for s in series:
        if len(s["values"]) != len(labels):
            sys.exit("series %r has %d values for %d labels" % (s.get("name"), len(s["values"]), len(labels)))

    h = 6.75 if kind != "hbar" else max(4.2, 1.6 + 0.62 * len(labels) * max(1, len(series)) ** 0.5)
    fig, ax = plt.subplots(figsize=(12, h), dpi=100)
    fig.patch.set_facecolor("white")
    multi = len(series) > 1
    if kind == "line":
        for i, s in enumerate(series):
            ax.plot(labels, s["values"], color=COLORS[i % 3], lw=3, marker="o", ms=6, label=s.get("name"))
            ax.annotate(fmt(s["values"][-1], spec), (len(labels) - 1, s["values"][-1]), xytext=(8, 0),
                        textcoords="offset points", va="center", fontsize=13, fontweight="bold", color=COLORS[i % 3])
        ax.grid(axis="y", color=GRID)
    elif kind == "bar":
        n = len(series); wdt = 0.8 / n
        for i, s in enumerate(series):
            xs = [j + (i - (n - 1) / 2) * wdt for j in range(len(labels))]
            bars = ax.bar(xs, s["values"], wdt * 0.92, color=COLORS[i % 3], label=s.get("name"))
            for b, v in zip(bars, s["values"]):
                ax.text(b.get_x() + b.get_width() / 2, b.get_height(), fmt(v, spec), ha="center", va="bottom",
                        fontsize=12 if n > 1 else 14, fontweight="bold", color=INK)
        ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels)
        ax.grid(axis="y", color=GRID)
    elif kind == "hbar":
        n = len(series); wdt = 0.8 / n
        for i, s in enumerate(series):
            ys = [j + (i - (n - 1) / 2) * wdt for j in range(len(labels))]
            bars = ax.barh(ys, s["values"], wdt * 0.9, color=COLORS[i % 3], label=s.get("name"))
            for b, v in zip(bars, s["values"]):
                ax.text(b.get_width(), b.get_y() + b.get_height() / 2, "  " + fmt(v, spec), va="center",
                        fontsize=13, fontweight="bold", color=INK)
        ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels); ax.invert_yaxis()
        ax.grid(axis="x", color=GRID)
        ax.set_xlim(0, max(max(s["values"]) for s in series) * 1.15)
    else:
        sys.exit("type must be bar, hbar or line")

    from matplotlib.ticker import FuncFormatter
    tick = FuncFormatter(lambda v, _: spec.get("prefix", "") + ("%g" % v) + spec.get("unit", ""))
    if kind == "hbar":
        ax.xaxis.set_major_formatter(tick)
    else:
        ax.yaxis.set_major_formatter(tick)
        if min(min(s["values"]) for s in series) >= 0:
            ax.set_ylim(bottom=0, top=max(max(s["values"]) for s in series) * 1.12)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GREY)
    ax.tick_params(colors=MUTED, labelsize=12, length=0)
    if multi:
        ax.legend(frameon=False, fontsize=12, loc="upper left", bbox_to_anchor=(0, 1.02), ncol=len(series))
    top = 0.80 if spec.get("subtitle") else 0.85
    fig.text(0.03, 0.95, spec["title"], fontsize=19, fontweight="bold", color=INK, va="top")
    if spec.get("subtitle"):
        fig.text(0.03, 0.885, spec["subtitle"], fontsize=13, color=MUTED, va="top")
    fig.text(0.03, 0.025, spec["source"], fontsize=11.5, color=MUTED)
    fig.text(0.97, 0.025, "brandella.in", fontsize=12, color=DARK, fontweight="bold", ha="right")
    fig.subplots_adjust(left=0.16 if kind == "hbar" else 0.07, right=0.95, top=top - (0.06 if multi else 0), bottom=0.13)

    out_dir = os.path.join(ROOT, "public/images/charts")
    os.makedirs(out_dir, exist_ok=True)
    png = "/tmp/chart-%s.png" % spec["name"]
    fig.savefig(png, facecolor="white")
    out = os.path.join(out_dir, "chart-%s.webp" % spec["name"])
    Image.open(png).convert("RGB").save(out, "WEBP", quality=88, method=6)
    print("/images/charts/chart-%s.webp" % spec["name"])


if __name__ == "__main__":
    main(sys.argv[1])
