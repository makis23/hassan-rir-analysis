"""Redraw the three mono figures from results_pairs.csv and early_etc_1ms.npz.

Early IACC bars are the published binaural medians. This script does not
recompute them.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLUE = "#3D5A80"
BROWN = "#C47B4A"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[0]
STORE_MEDIA = Path(
    r"C:\Users\User\AppData\Local\Cursor\AgentStores\cursor_agent_stores"
    r"\bc-281b38a6-6810-434d-b17d-fdea8e178320\files\media"
)

POSITIONS = [(-2.0, -2.75), (-1.0, 1.0), (3.0, 1.75)]
SOURCES = ["LS01", "LS02", "LS03", "LS04", "LS05"]
# Published 15-pair binaural medians. Not recomputed from the mono files.
IACC_POS = [-0.166, -0.148, -0.065]
IACC_SRC = [-0.071, -0.166, -0.065, -0.138, -0.146]


def load_rows():
    with (HERE / "results_pairs.csv").open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def median_diff(rows, column, digits):
    vals = [float(row[column]) for row in rows if row[column]]
    return round(float(np.median(vals)), digits)


def save(fig, name: str) -> None:
    targets = [
        HERE / name,
        ROOT / "figures" / name,
        ROOT / "media" / name,
        STORE_MEDIA / name,
    ]
    for path in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, dpi=120, facecolor="white")
    plt.close(fig)


def grouped(rows):
    by_pos = []
    for x_m, y_m in POSITIONS:
        by_pos.append([
            row for row in rows
            if float(row["x_m"]) == x_m and float(row["y_m"]) == y_m
        ])
    by_src = [[row for row in rows if row["source"] == src] for src in SOURCES]
    return by_pos, by_src


def decay_clarity() -> None:
    rows = load_rows()
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 5.6))
    fig.suptitle("Median difference across 105 pairs", fontsize=13)

    ax = axes[0]
    labels = ["T30 / RT60", "EDT"]
    vals = [median_diff(rows, "t30_diff_s", 2), median_diff(rows, "edt_diff_s", 2)]
    ax.bar(labels, vals, color=BLUE, width=0.72)
    ax.set_title("Decay")
    ax.set_ylabel("Simulated − measured (s)")
    ax.set_ylim(0, 4.6)
    ax.axhline(0, color="black", linewidth=0.8)
    for x, v in enumerate(vals):
        ax.text(x, v + 0.08, f"{v:+.2f}", ha="center", va="bottom", fontsize=11)

    ax = axes[1]
    labels = ["C50", "C80"]
    vals = [median_diff(rows, "c50_diff_db", 1), median_diff(rows, "c80_diff_db", 1)]
    ax.bar(labels, vals, color=BLUE, width=0.72)
    ax.set_title("Clarity")
    ax.set_ylabel("Simulated − measured (dB)")
    ax.set_ylim(-22, 2)
    ax.axhline(0, color="black", linewidth=0.8)
    for x, v in enumerate(vals):
        ax.text(x, v / 2, f"{v:+.1f}", ha="center", va="center", color="white", fontsize=11)

    for axis in axes:
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "decay-clarity-differences.png")


def early_etc() -> None:
    etc = np.load(HERE / "early_etc_1ms.npz")
    meas = np.median(etc["meas_db"], axis=0)
    sim = np.median(etc["sim_db"], axis=0)
    t = np.arange(1, len(meas) + 1)
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    ax.plot(t, meas, color=BLUE, linewidth=1.6, label="Measured")
    ax.plot(t, sim, color=BROWN, linewidth=1.6, label="Simulated")
    ax.set_title("Median early energy curve, 105 pairs")
    ax.set_xlabel("Time after the direct-sound origin (ms)")
    ax.set_ylabel("Level (dB re own peak)")
    ax.set_xlim(0, 80)
    ax.legend(frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    save(fig, "early-etc-median.png")


def position_source() -> None:
    rows = load_rows()
    by_pos, by_src = grouped(rows)
    panels = []
    for title, column, digits in (
        ("T30 (s)", "t30_diff_s", 2),
        ("EDT (s)", "edt_diff_s", 2),
        ("C50 (dB)", "c50_diff_db", 1),
        ("C80 (dB)", "c80_diff_db", 1),
        ("DRR (dB)", "drr_diff_db", 1),
    ):
        panels.append((
            title,
            [median_diff(group, column, digits) for group in by_pos],
            [median_diff(group, column, digits) for group in by_src],
            digits,
        ))
    panels.append(("Early IACC", IACC_POS, IACC_SRC, 3))
    labels = [
        "\u22122.0 x, \u22122.75 y",
        "\u22121.0 x, 1.0 y",
        "3.0 x, 1.75 y",
    ] + SOURCES
    colors = [BLUE] * len(POSITIONS) + [BROWN] * len(SOURCES)
    y = np.arange(len(labels))
    fig, axes = plt.subplots(3, 2, figsize=(8.6, 11.1))
    fig.suptitle("Median difference, simulated minus measured", fontsize=13)
    for ax, (title, pos, src, digits) in zip(axes.ravel(), panels):
        vals = pos + src
        ax.barh(y, vals, color=colors, height=0.72)
        ax.set_yticks(y)
        ax.set_yticklabels(labels, fontsize=7)
        ax.invert_yaxis()
        ax.set_title(title, fontsize=11)
        ax.axvline(0, color="black", linewidth=0.8)
        span = max(abs(v) for v in vals)
        pad = span * 0.03
        if min(vals) >= 0:
            lo, hi = 0, max(vals) + span * 0.28
        else:
            lo, hi = min(vals) - span * 0.38, 0
        ax.set_xlim(lo, hi)
        for yi, v in zip(y, vals):
            text = f"{v:+.{digits}f}"
            if v >= 0:
                ax.text(v + pad, yi, text, va="center", ha="left", fontsize=8)
            else:
                ax.text(v - pad, yi, text, va="center", ha="right", fontsize=8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    handles = [
        plt.Rectangle((0, 0), 1, 1, color=BLUE, label="Listener position"),
        plt.Rectangle((0, 0), 1, 1, color=BROWN, label="Source"),
    ]
    fig.legend(handles=handles, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.96))
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    save(fig, "position-source-differences.png")


if __name__ == "__main__":
    decay_clarity()
    early_etc()
    position_source()
    print("wrote mono figures")
