"""Plausibility ratings from the WebMUSHRA CSVs.

Each listener's score for a condition is the mean of all 45 trials
(3 rounds x 3 positions x 5 sources). Round 1 is kept.
Participants 1 and 8 are absent and are not imputed.

The plausibility question is answered by paired comparisons of those
listener means: SIM_ORIG and SIM_LP against the full-band reference,
and against MEAS_LP. The test is a Wilcoxon signed-rank test.
A Friedman test is the four-condition omnibus. The four plausibility
contrasts are Holm-adjusted. Shapiro-Wilk on the paired differences
is recorded so the choice of a rank test is visible.

The file name is the listener id. The email field is kept as `label`
and is not used to rename anyone.
"""

from __future__ import annotations

import csv
import io
import re
import zipfile
from pathlib import Path

import numpy as np
from scipy import stats

ZIP_NAME = "00E93179-B3AB-4729-AF3D-2F2A54EEB709plausibility_test_results.zip"
CONDITIONS = ("reference", "MEAS_LP", "SIM_ORIG", "SIM_LP")
# Four contrasts that answer the plausibility question, then the
# low-pass measurement against the full-band reference as context.
CONTRASTS = (
    ("SIM_ORIG", "reference"),
    ("SIM_LP", "reference"),
    ("SIM_ORIG", "MEAS_LP"),
    ("SIM_LP", "MEAS_LP"),
    ("MEAS_LP", "reference"),
)
PRIMARY = 4
SEED = 20261130
N_BOOT = 10000


def file_number(name: str) -> int:
    match = re.search(r"participant-?(\d+)", name, re.IGNORECASE)
    if not match:
        raise ValueError(f"no participant number in {name}")
    return int(match.group(1))


def load(zip_path: Path) -> list[dict]:
    listeners = []
    with zipfile.ZipFile(zip_path) as zf:
        names = sorted(
            (n for n in zf.namelist() if n.lower().endswith(".csv")),
            key=lambda n: file_number(n.split("/")[-1]),
        )
        for name in names:
            filename = name.split("/")[-1]
            number = file_number(filename)
            if number in (1, 8):
                raise RuntimeError(f"{filename} is present; Hassan removed 1 and 8 and they must not be used")
            rows = list(csv.DictReader(io.StringIO(zf.read(name).decode("utf-8-sig"))))
            labels = {r["email"] for r in rows}
            if len(labels) != 1:
                raise RuntimeError(f"{filename} has more than one label: {labels}")
            by_cond: dict[str, list[float]] = {c: [] for c in CONDITIONS}
            by_round: dict[int, dict[str, list[float]]] = {
                rd: {c: [] for c in CONDITIONS} for rd in (1, 2, 3)
            }
            trials = set()
            for row in rows:
                cond = row["rating_stimulus"]
                if cond not in by_cond:
                    raise RuntimeError(f"unexpected stimulus {cond} in {filename}")
                score = float(row["rating_score"])
                trial = row["trial_id"]
                round_match = re.search(r"trial_(\d+)", trial)
                if not round_match:
                    raise RuntimeError(f"no round in {trial}")
                rd = int(round_match.group(1))
                if rd not in (1, 2, 3):
                    raise RuntimeError(f"unexpected round {rd} in {trial}")
                by_cond[cond].append(score)
                by_round[rd][cond].append(score)
                trials.add(trial)
            if len(trials) != 45 or any(len(v) != 45 for v in by_cond.values()):
                raise RuntimeError(f"{filename} is not 45 trials by 4 conditions")
            rec = {
                "file": filename,
                "number": number,
                "label": next(iter(labels)),
                "n_trials": 45,
            }
            for cond in CONDITIONS:
                rec[cond] = float(np.mean(by_cond[cond]))
                for rd in (1, 2, 3):
                    rec[f"{cond}_round{rd}"] = float(np.mean(by_round[rd][cond]))
            listeners.append(rec)
    numbers = {rec["number"] for rec in listeners}
    if numbers & {1, 8}:
        raise RuntimeError("participants 1 or 8 were included")
    if len(listeners) != 20:
        raise RuntimeError(f"expected 20 listeners, found {len(listeners)}")
    return listeners


def holm(p_values: np.ndarray) -> np.ndarray:
    """Holm step-down adjusted p values, in the original order."""
    m = len(p_values)
    order = np.argsort(p_values)
    adjusted = np.empty(m, dtype=float)
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * float(p_values[idx]))
        val = max(val, running)
        adjusted[idx] = val
        running = val
    return adjusted


def bootstrap_ci(diff: np.ndarray, rng: np.random.Generator) -> tuple[float, float]:
    draws = rng.choice(diff, size=(N_BOOT, diff.size), replace=True).mean(axis=1)
    low, high = np.quantile(draws, [0.025, 0.975])
    return float(low), float(high)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    listeners = load(root / ZIP_NAME)
    out_dir = Path(__file__).resolve().parent
    rng = np.random.default_rng(SEED)

    means_path = out_dir / "listening_participant_means.csv"
    fields = [
        "file", "number", "label", "n_trials",
        *CONDITIONS,
        *[f"{c}_round{rd}" for rd in (1, 2, 3) for c in CONDITIONS],
    ]
    with means_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for rec in listeners:
            writer.writerow({k: rec[k] for k in fields})

    matrix = {c: np.array([rec[c] for rec in listeners]) for c in CONDITIONS}
    print(f"listeners {len(listeners)}")
    for cond in CONDITIONS:
        a = matrix[cond]
        se = a.std(ddof=1) / np.sqrt(a.size)
        tcrit = stats.t.ppf(0.975, a.size - 1)
        print(
            f"{cond}: mean {a.mean():.4f} sd {a.std(ddof=1):.4f} "
            f"ci {a.mean() - tcrit * se:.4f} {a.mean() + tcrit * se:.4f}"
        )
    for rd in (1, 2, 3):
        parts = []
        for cond in CONDITIONS:
            val = np.mean([rec[f"{cond}_round{rd}"] for rec in listeners])
            parts.append(f"{cond} {val:.2f}")
        print(f"round {rd}: " + ", ".join(parts))

    friedman = stats.friedmanchisquare(*(matrix[c] for c in CONDITIONS))
    print(f"friedman chi2 {friedman.statistic:.4f} p {friedman.pvalue:.6g} k=4 n=20")

    rows = []
    p_raw = []
    for left, right in CONTRASTS:
        diff = matrix[left] - matrix[right]
        shapiro = stats.shapiro(diff)
        signed = stats.wilcoxon(diff, alternative="two-sided", method="auto", zero_method="wilcox")
        low, high = bootstrap_ci(diff, rng)
        p_raw.append(float(signed.pvalue))
        rows.append({
            "left": left,
            "right": right,
            "n": int(diff.size),
            "mean_diff": float(diff.mean()),
            "sd_diff": float(diff.std(ddof=1)),
            "ci95_low": low,
            "ci95_high": high,
            "n_left_lower": int(np.sum(diff < 0)),
            "n_left_higher": int(np.sum(diff > 0)),
            "shapiro_p": float(shapiro.pvalue),
            "wilcoxon_stat": float(signed.statistic),
            "p": float(signed.pvalue),
        })
    # Holm on the four plausibility contrasts only. The fifth contrast
    # is the low-pass measurement against the reference, reported raw.
    adjusted = holm(np.array(p_raw[:PRIMARY]))
    for i, row in enumerate(rows):
        row["p_holm"] = float(adjusted[i]) if i < PRIMARY else ""
        row["family"] = "plausibility" if i < PRIMARY else "context"

    tests_path = out_dir / "listening_tests.csv"
    with tests_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(
            f"{row['left']} - {row['right']}: mean {row['mean_diff']:.4f} "
            f"CI {row['ci95_low']:.4f} {row['ci95_high']:.4f} "
            f"W {row['wilcoxon_stat']:.4g} p {row['p']:.6g} holm {row['p_holm']} "
            f"lower {row['n_left_lower']} higher {row['n_left_higher']} "
            f"shapiro {row['shapiro_p']:.4g}"
        )
    mismatch = [rec for rec in listeners if rec["file"] == "mushra_participant-5.csv"]
    for rec in mismatch:
        print(f"LABEL {rec['file']} label={rec['label']}")
    print(f"WROTE {means_path}")
    print(f"WROTE {tests_path}")


if __name__ == "__main__":
    main()
