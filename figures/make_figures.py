#!/usr/bin/env python
"""make_figures.py -- draw the three figures from files this repository ships (no number is typed into a plot).

  ising_window.svg     the certified window for the Ising capacity, with the values printed by others
                       (figures/literature_values.json) on the same line
  ising_orders.svg     certified Ising ceilings at orders 1..13 (checker logs), the order-3 = order-4 plateau,
                       and the certified floor
  dec_closed_form.svg  the order-1 closed form for the dicode erasure channel (curve computed here from the formula)
                       with the five exactly certified points (result files)

usage (from anywhere):  python figures/make_figures.py        writes the SVG files next to this script
Requires matplotlib and mpmath. Paths are resolved relative to this file.
"""
import json
import logging
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)   # a missing fallback font is not an error
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BG, BORDER, GRID, TICK, TEXT, ACC = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2", "#39ff14"
C1, C2, C3, C4 = "#3987e5", "#d95926", "#199e70", "#c98500"
plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "exact-channel-ceilings","font.family": ["Segoe UI", "Helvetica", "Arial", "sans-serif"],
                     "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "axes.edgecolor": BORDER,
                     "axes.labelcolor": TEXT, "text.color": TEXT, "xtick.color": TICK, "ytick.color": TICK,
                     "grid.color": GRID, "grid.linewidth": 0.8, "axes.titlecolor": TEXT, "font.size": 11})


def rd(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


def ising_data():
    floor = float(re.search(r"CERTIFIED LOWER ENDPOINT: (\d\.\d+)", rd("transcripts/ising-floor/P1_N24.log")).group(1))
    ceil = {}
    for log in ("transcripts/ising-ceiling/verify_orders_1-3-9-11.log", "transcripts/ising-ceiling/verify_orders_2-12.log",
                "transcripts/ising-ceiling/verify_k13.log"):
        txt = rd(log)
        assert "RESULT: PASS" in txt and "FAIL" not in txt, log
        k = None
        for line in txt.splitlines():                     # a "cert <file>" line, then its "CERTIFIED: C_Ising <= x" line
            m = re.match(r"cert \S*cert_ising_k(\d+)_D40\.json", line)
            if m:
                k = int(m.group(1))
            m = re.match(r"\s+CERTIFIED: C_Ising <= (\d\.\d+)", line)
            if m:
                ceil[k] = float(m.group(1)); k = None
    assert sorted(ceil) == list(range(1, 14)), sorted(ceil)
    return floor, ceil


def up(x, n):
    """a ceiling is printed rounded up"""
    return format(Decimal(repr(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_CEILING), "f")


def down(x, n):
    """a floor is printed rounded down"""
    return format(Decimal(repr(x)).quantize(Decimal(1).scaleb(-n), rounding=ROUND_FLOOR), "f")


def save(fig, name):
    fig.patch.set_edgecolor(BORDER); fig.patch.set_linewidth(2)
    fig.savefig(os.path.join(HERE, name), format="svg", metadata={"Date": None})
    plt.close(fig)
    print("wrote figures/" + name)


def fig_window():
    floor, ceil = ising_data()
    lit = {e["key"]: e for e in json.load(open(os.path.join(HERE, "literature_values.json"), encoding="utf-8"))["ising"]}
    hi = ceil[13]
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.set_xlim(0.5441, 0.5453); ax.set_ylim(0, 1); ax.set_yticks([])
    ax.axvspan(floor, hi, ymin=0.30, ymax=0.62, color=ACC, alpha=0.30, lw=0)
    for x in (floor, hi):
        ax.plot([x, x], [0.30, 0.62], color=ACC, lw=1)
    ax.text((floor + hi) / 2, 0.46, "certified window\nthe capacity is in here", ha="center", va="center", color=TEXT, fontsize=11)
    ax.text(floor, 0.24, "floor " + down(floor, 12), ha="center", va="top", color=ACC, fontsize=10)
    ax.text(hi, 0.24, "ceiling " + up(hi, 12), ha="center", va="top", color=ACC, fontsize=10)
    for key, col, y in (("axis_tick", C4, 0.78), ("quoted_floor", C2, 0.90)):
        v = float(lit[key]["value"])
        ax.plot([v, v], [0.30, y - 0.04], color=col, lw=2, ls=(0, (4, 3)))
        ax.text(v, y, lit[key]["label"], ha="center", va="center", color=col, fontsize=10)
    ax.set_xlabel("bits per channel use (linear scale)")
    ax.set_title("Ising channel: the certified ceiling is below the lower bound quoted in the literature", fontsize=12, pad=10)
    ax.grid(axis="x"); ax.set_axisbelow(True)
    ax.ticklabel_format(axis="x", useOffset=False)
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    fig.subplots_adjust(left=0.04, right=0.96, bottom=0.2, top=0.86)
    save(fig, "ising_window.svg")


def fig_orders():
    floor, ceil = ising_data()
    ks = sorted(ceil)
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.step([k for k in ks] + [14], [ceil[k] for k in ks] + [ceil[13]], where="post", color=C1, lw=2, label="certified ceiling at order k")
    ax.plot([k + 0.5 for k in ks], [ceil[k] for k in ks], "o", color=C1, ms=8)
    ax.plot([3.5, 4.5], [ceil[3], ceil[4]], "o", color=C2, ms=10, label="orders 3 and 4: the same number exactly")
    ax.axhline(floor, color=ACC, lw=2, label="certified floor")
    ax.annotate("plateau: order 4 adds nothing", xy=(4.5, ceil[4]), xytext=(6.2, ceil[4] + 0.004), color=C2, fontsize=10,
                arrowprops={"arrowstyle": "-", "color": C2, "lw": 1})
    ax.text(13.5, ceil[13] + 0.0012, up(ceil[13], 6), color=C1, ha="center", fontsize=10)
    ax.text(1.2, floor - 0.0030, "floor " + down(floor, 6), color=ACC, fontsize=10)
    ax.set_yscale("log"); ax.set_ylim(0.540, 0.590)
    yt = [0.54, 0.55, 0.56, 0.57, 0.58, 0.59]
    ax.set_yticks(yt); ax.set_yticklabels(["%.2f" % v for v in yt]); ax.minorticks_off()
    ax.set_xticks([k + 0.5 for k in ks]); ax.set_xticklabels([str(k) for k in ks]); ax.set_xlim(1, 14)
    ax.set_xlabel("order k of the output model"); ax.set_ylabel("bits per channel use (log scale)")
    ax.set_title("Ising channel: certified ceilings by order, with the order-3 = order-4 plateau", fontsize=12, pad=10)
    ax.grid(axis="y"); ax.set_axisbelow(True)
    leg = ax.legend(loc="upper right", frameon=True, facecolor=BG, edgecolor=BORDER, fontsize=10)
    for t in leg.get_texts():
        t.set_color(TEXT)
    fig.subplots_adjust(left=0.09, right=0.97, bottom=0.13, top=0.9)
    save(fig, "ising_orders.svg")


def dec_u1(e):
    """Order-1 closed form: U_1 = (1-e)[e log2(1+4r+2r^2) - (2e-1) log2(1+2r)], (1+2r)^(2e-1) = r (1+r)^(2e-1)."""
    e = mp.mpf(e)
    g = lambda r: (2 * e - 1) * (mp.log(1 + 2 * r) - mp.log(1 + r)) - mp.log(r)
    r = mp.findroot(g, (mp.mpf("0.05"), mp.mpf(50)), solver="anderson")
    assert abs(g(r)) < mp.mpf(10) ** -25 and r > 0
    return (1 - e) * (e * mp.log(1 + 4 * r + 2 * r ** 2, 2) - (2 * e - 1) * mp.log(1 + 2 * r, 2))


def fig_dec():
    mp.mp.dps = 40
    pts = []
    for cell, where in (("dec_1-10_k1", "results/x3/"), ("dec_2-9_k1", "results/x3/"), ("dec_3-7_k1", "results/x3/"),
                        ("dec_1-2_k1", "results/release-built/"), ("dec_5-8_k1", "results/x3/")):
        d = json.load(open(os.path.join(ROOT, where + cell + ".json"), encoding="utf-8"))
        assert d["status"] == "EXACT"
        num, den = d["spec"].split(":")[1].split("/")
        e = mp.mpf(int(num)) / int(den)
        assert abs(dec_u1(e) - mp.mpf(d["U"])) < mp.mpf(10) ** -25, cell      # the curve passes through every point
        pts.append((float(e), float(mp.mpf(d["U"])), "%s/%s" % (num, den)))
    xs = [i / 400 for i in range(0, 400)]
    ys = [float(dec_u1(x)) for x in xs] + [0.0]
    xs = xs + [1.0]
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.plot(xs, ys, color=C1, lw=2, label="closed form (order 1)")
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "o", color=C2, ms=9, label="exactly certified points")
    for x, y, lab in pts:
        ax.text(x + 0.015, y + 0.03, "eps = " + lab, color=C2, fontsize=10)
    ax.plot([0], [ys[0]], "s", color=ACC, ms=8, label="noiseless end: log2(1 + sqrt 2)")
    ax.text(0.03, ys[0] + 0.04, up(ys[0], 4), color=ACC, fontsize=10)
    ax.set_xlim(-0.02, 1.02); ax.set_ylim(0, 1.42)
    ax.set_xlabel("erasure probability eps"); ax.set_ylabel("order-1 ceiling (bits per channel use)")
    ax.set_title("Dicode erasure channel: one formula for the whole order-1 ceiling curve", fontsize=12, pad=10)
    ax.grid(True); ax.set_axisbelow(True)
    leg = ax.legend(loc="upper right", frameon=True, facecolor=BG, edgecolor=BORDER, fontsize=10)
    for t in leg.get_texts():
        t.set_color(TEXT)
    fig.subplots_adjust(left=0.08, right=0.97, bottom=0.13, top=0.9)
    save(fig, "dec_closed_form.svg")


if __name__ == "__main__":
    fig_window(); fig_orders(); fig_dec()
