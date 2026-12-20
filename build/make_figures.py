#!/usr/bin/env python3
"""Generate the computed figures under figures/.

fig_tl.pdf: two panels on a 4.6 in canvas (the measure of the book).
  left:  T_L against L for the nine curves, with a dotted line at r_an;
  right: L (T_L - r_an) against L, with the predicted limit 2 C dashed,
         C = log(2 pi / sqrt(N)) + gamma.
Data: data/table_tl.tsv (written by build/make_data.py).
A text audit is run before saving: no label may leave the canvas or overlap another.
"""
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.text import Text
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIGS = ROOT / "figures"
FONTS = ROOT / "fonts"

INK = "#1B1613"
OXBLOOD = "#6E1F26"
SLATE = "#2E3B42"
HAIR = "#C9B99B"

COLOURS = ["#6E1F26", "#2E3B42", "#5B6B3A", "#8A6A1F", "#3F4E7A",
           "#7A4B2A", "#2F6B66", "#6A3A5E", "#6B5F52"]


def load():
    lines = (ROOT / "data" / "table_tl.tsv").read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    rows = []
    for line in lines[1:]:
        if not line.strip():
            continue
        parts = line.split("\t")
        row = {"curve": parts[0], "N": int(parts[1]), "r": int(parts[2]),
               "C": float(parts[3]),
               "T": [float(x) for x in parts[4:]]}
        rows.append(row)
    Ls = [int(h[2:]) for h in head[4:]]
    return rows, Ls


def audit(fig, axs):
    """Every text inside the canvas and no two texts overlapping."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    figbox = fig.bbox
    boxes = []
    for ax in axs:
        for t in ax.texts + [ax.title, ax.xaxis.label, ax.yaxis.label]:
            if not isinstance(t, Text):
                continue
            txt = t.get_text()
            if not txt.strip():
                continue
            bb = t.get_window_extent(renderer=renderer)
            if (bb.x0 < figbox.x0 - 0.5 or bb.x1 > figbox.x1 + 0.5
                    or bb.y0 < figbox.y0 - 0.5 or bb.y1 > figbox.y1 + 0.5):
                raise SystemExit("figure audit: text %r leaves the canvas" % txt)
            boxes.append((txt, bb))
    leg = axs[0].get_legend()
    if leg is not None:
        for t in leg.get_texts():
            bb = t.get_window_extent(renderer=renderer)
            if (bb.x0 < figbox.x0 - 0.5 or bb.x1 > figbox.x1 + 0.5):
                raise SystemExit("figure audit: legend text %r leaves the canvas" % t.get_text())
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            ox = min(a.x1, b.x1) - max(a.x0, b.x0)
            oy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 1.0 and oy > 1.0:
                raise SystemExit("figure audit: texts %r and %r overlap"
                                 % (boxes[i][0], boxes[j][0]))


def fig_tl():
    rows, Ls = load()
    fp = font_manager.FontProperties(fname=str(FONTS / "Alegreya-Regular.otf"))
    fp_b = font_manager.FontProperties(fname=str(FONTS / "Alegreya-Bold.otf"))
    plt.rcParams.update({
        "font.family": fp.get_name(),
        "font.size": 7.4,
        "axes.edgecolor": INK,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "axes.linewidth": 0.6,
        "mathtext.fontset": "stix",
    })
    font_manager.fontManager.addfont(str(FONTS / "Alegreya-Regular.otf"))
    font_manager.fontManager.addfont(str(FONTS / "Alegreya-Bold.otf"))
    plt.rcParams["font.family"] = "Alegreya"

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(4.6, 2.55), constrained_layout=True)
    for k, row in enumerate(rows):
        c = COLOURS[k % len(COLOURS)]
        a1.plot(Ls, row["T"], color=c, lw=0.9, marker="o", ms=1.8, label=row["curve"])
        a2.plot(Ls, [L * (t - row["r"]) / (2 * row["C"]) for L, t in zip(Ls, row["T"])],
                color=c, lw=0.9, marker="o", ms=1.8)
    a2.axhline(1, color=HAIR, lw=0.6, ls=(0, (4, 2)))
    for r in sorted({row["r"] for row in rows}):
        a1.axhline(r, color=HAIR, lw=0.5, ls=":")
    a1.set_xlabel("L", color=INK)
    a1.set_ylabel("$T_L$", color=INK)
    a1.set_xticks(Ls)
    a1.set_title("(a) the weighted prime sum", fontsize=7.8, color=INK, loc="left")
    a2.set_xlabel("L", color=INK)
    a2.set_ylabel("$L\\,(T_L - r_{\\mathrm{an}})\\,/\\,2C$", color=INK)
    a2.set_xticks(Ls)
    a2.set_title("(b) the second-order term", fontsize=7.8, color=INK, loc="left")
    for ax in (a1, a2):
        ax.tick_params(labelsize=6.6, width=0.5, length=2.4)
        for s in ax.spines.values():
            s.set_linewidth(0.5)
        ax.grid(True, color="#E6DCC6", lw=0.4)
        ax.set_axisbelow(True)
    leg = fig.legend(*a1.get_legend_handles_labels(), loc="outside lower center",
                     ncol=5, fontsize=6.2, frameon=False, handlelength=1.4,
                     columnspacing=1.0, handletextpad=0.5, borderaxespad=0.2)
    audit(fig, [a1, a2])
    FIGS.mkdir(exist_ok=True)
    fig.savefig(FIGS / "fig_tl.pdf", format="pdf")
    fig.savefig(FIGS / "fig_tl.png", dpi=220)
    print("wrote figures/fig_tl.pdf and .png")


if __name__ == "__main__":
    fig_tl()
