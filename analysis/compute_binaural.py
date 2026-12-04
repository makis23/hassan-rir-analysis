"""Early IACC and direct-sound ITD/ILD for the 15 Hassan BRIR pairs.

Reads BRIRs_for_Analysis.zip in place. Does not modify it.
Does not compute LEF or G.

IACC is the early interaural cross-correlation (ISO 3382-1): the maximum
absolute value of the normalized cross-correlation over lags of -1 ms to
+1 ms, on the first 80 ms after the time origin.

ITD is the lag of that same normalized cross-correlation, restricted to the
direct sound (the first 2.5 ms). Positive ITD means the right channel is later.
ILD is 10 log10 of right-ear energy over left-ear energy on that same direct
window. Positive ILD means the right channel is louder.

Channel 1 of each wav is left, channel 2 is right.
"""

from __future__ import annotations

import csv
import re
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ZIP_NAME = "BRIRs_for_Analysis.zip"
FS = 48000
EARLY_S = 0.080
DIRECT_S = 0.0025
LAG_S = 0.001
NAME_RE = re.compile(
    r"(?P<kind>SIM_)?HL_(?P<pos>-?\d+\.?\d*X_-?\d+\.?\d*Y)_(?P<src>LS0[1-5])_az0_el0\.wav$"
)


def read_stereo(data: bytes) -> np.ndarray:
    """Return float64 shape (samples, 2). PCM 24-bit, scaled by 1/2^23."""
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        raise ValueError("not a wav")
    pos = 12
    audio_fmt = channels = rate = bits = None
    blob = None
    while pos + 8 <= len(data):
        cid = data[pos : pos + 4]
        size = int.from_bytes(data[pos + 4 : pos + 8], "little")
        start = pos + 8
        if cid == b"fmt ":
            audio_fmt = int.from_bytes(data[start : start + 2], "little")
            channels = int.from_bytes(data[start + 2 : start + 4], "little")
            rate = int.from_bytes(data[start + 4 : start + 8], "little")
            bits = int.from_bytes(data[start + 14 : start + 16], "little")
        elif cid == b"data":
            blob = data[start : start + size]
            break
        pos = start + size + (size % 2)
    if blob is None or audio_fmt != 1 or channels != 2 or rate != FS or bits != 24:
        raise ValueError(f"unexpected wav fmt={audio_fmt} ch={channels} rate={rate} bits={bits}")
    raw = np.frombuffer(blob, dtype=np.uint8).reshape(-1, 3)
    samples = (
        raw[:, 0].astype(np.int32)
        | (raw[:, 1].astype(np.int32) << 8)
        | (raw[:, 2].astype(np.int32) << 16)
    )
    samples = np.where(samples >= 2**23, samples - 2**24, samples)
    stereo = samples.astype(np.float64).reshape(-1, 2) / float(2**23)
    stereo -= stereo.mean(axis=0, keepdims=True)
    return stereo


def channel_onset(x: np.ndarray, fs: int = FS) -> int:
    """-20 dB point on the rise to this channel's absolute peak, at most 5 ms earlier."""
    peak = int(np.argmax(np.abs(x)))
    thr = 0.1 * abs(float(x[peak]))
    i = peak
    limit = max(0, peak - int(0.005 * fs))
    while i > limit and abs(x[i]) > thr:
        i -= 1
    return i


def time_origin(stereo: np.ndarray) -> int:
    """Earlier of the two ears' onsets, so the direct sound of both is inside the window."""
    return min(channel_onset(stereo[:, 0]), channel_onset(stereo[:, 1]))


def ncc(left: np.ndarray, right: np.ndarray, i0: int, i1: int, max_lag: int) -> tuple[np.ndarray, np.ndarray]:
    """Normalized cross-correlation. Denominator energy stays inside [i0, i1).

    Positive lag means the right channel is later. Samples outside the file
    contribute nothing, which is a zero pad.
    """
    seg_l = left[i0:i1]
    seg_r = right[i0:i1]
    denom = np.sqrt(np.dot(seg_l, seg_l) * np.dot(seg_r, seg_r))
    if denom <= 0:
        raise ValueError("zero energy in the analysis window")
    lags = np.arange(-max_lag, max_lag + 1)
    vals = np.empty(lags.size, dtype=np.float64)
    n = i1 - i0
    for k, tau in enumerate(lags):
        shifted = np.zeros(n, dtype=np.float64)
        src_a = i0 + int(tau)
        src_b = i1 + int(tau)
        take_a = max(0, src_a)
        take_b = min(len(right), src_b)
        if take_b > take_a:
            dst_a = take_a - src_a
            shifted[dst_a : dst_a + (take_b - take_a)] = right[take_a:take_b]
        vals[k] = np.dot(seg_l, shifted) / denom
    return lags, vals


def peak_lag_ms(lags: np.ndarray, vals: np.ndarray, fs: int) -> tuple[float, float, bool]:
    """Lag in ms at the maximum of the correlation, with a parabolic refinement.

    Returns the lag, the correlation at the discrete peak, and whether the
    peak sits on the edge of the lag range.
    """
    k = int(np.argmax(vals))
    peak = float(vals[k])
    edge = k == 0 or k == len(vals) - 1
    if edge or k < 1:
        lag = float(lags[k])
    else:
        y0, y1, y2 = float(vals[k - 1]), float(vals[k]), float(vals[k + 1])
        den = y0 - 2.0 * y1 + y2
        delta = 0.0 if den == 0 else 0.5 * (y0 - y2) / den
        delta = float(np.clip(delta, -1.0, 1.0))
        lag = float(lags[k]) + delta
    return lag / fs * 1000.0, peak, edge


def metrics(stereo: np.ndarray) -> dict:
    origin = time_origin(stereo)
    early_end = origin + int(round(EARLY_S * FS))
    direct_end = origin + int(round(DIRECT_S * FS))
    if early_end > len(stereo) or direct_end > len(stereo):
        raise ValueError("window runs past the end of the file")
    max_lag = int(round(LAG_S * FS))
    left = stereo[:, 0]
    right = stereo[:, 1]
    lags, vals = ncc(left, right, origin, early_end, max_lag)
    iacc = float(np.max(np.abs(vals)))
    d_lags, d_vals = ncc(left, right, origin, direct_end, max_lag)
    itd_ms, _, edge = peak_lag_ms(d_lags, d_vals, FS)
    e_l = float(np.dot(left[origin:direct_end], left[origin:direct_end]))
    e_r = float(np.dot(right[origin:direct_end], right[origin:direct_end]))
    ild_db = 10.0 * np.log10(e_r / e_l)
    return {
        "onset_ms": origin / FS * 1000.0,
        "iacc": iacc,
        "itd_ms": itd_ms,
        "ild_db": ild_db,
        "itd_at_lag_limit": int(edge),
    }


def pair_key(name: str) -> tuple[str, str, str]:
    match = NAME_RE.search(name.replace("\\", "/"))
    if not match:
        raise ValueError(f"unparsed name {name}")
    kind = "sim" if match.group("kind") else "meas"
    return kind, match.group("pos"), match.group("src")


def main() -> None:
    zip_path = ROOT / ZIP_NAME
    measured: dict[tuple[str, str], dict] = {}
    simulated: dict[tuple[str, str], dict] = {}
    with zipfile.ZipFile(zip_path) as archive:
        wavs = [n for n in archive.namelist() if n.endswith(".wav")]
        if len(wavs) != 30:
            raise SystemExit(f"expected 30 wavs, found {len(wavs)}")
        for name in wavs:
            kind, pos, src = pair_key(name)
            row = metrics(read_stereo(archive.read(name)))
            row["file"] = name
            bucket = measured if kind == "meas" else simulated
            key = (pos, src)
            if key in bucket:
                raise SystemExit(f"duplicate {kind} {key}")
            bucket[key] = row
    keys = sorted(set(measured) & set(simulated))
    if len(keys) != 15 or len(measured) != 15 or len(simulated) != 15:
        raise SystemExit(f"pairing failed: {len(measured)} measured, {len(simulated)} simulated, {len(keys)} pairs")

    out = Path(__file__).resolve().parent / "binaural_pairs.csv"
    fields = [
        "position", "source",
        "iacc_meas", "iacc_sim", "iacc_diff",
        "itd_meas_ms", "itd_sim_ms", "itd_diff_ms",
        "ild_meas_db", "ild_sim_db", "ild_diff_db",
        "onset_meas_ms", "onset_sim_ms",
        "itd_meas_at_lag_limit", "itd_sim_at_lag_limit",
    ]
    rows = []
    for pos, src in keys:
        m = measured[(pos, src)]
        s = simulated[(pos, src)]
        rows.append({
            "position": pos,
            "source": src,
            "iacc_meas": m["iacc"],
            "iacc_sim": s["iacc"],
            "iacc_diff": s["iacc"] - m["iacc"],
            "itd_meas_ms": m["itd_ms"],
            "itd_sim_ms": s["itd_ms"],
            "itd_diff_ms": s["itd_ms"] - m["itd_ms"],
            "ild_meas_db": m["ild_db"],
            "ild_sim_db": s["ild_db"],
            "ild_diff_db": s["ild_db"] - m["ild_db"],
            "onset_meas_ms": m["onset_ms"],
            "onset_sim_ms": s["onset_ms"],
            "itd_meas_at_lag_limit": m["itd_at_lag_limit"],
            "itd_sim_at_lag_limit": s["itd_at_lag_limit"],
        })
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    def med(col: str) -> float:
        return float(np.median([r[col] for r in rows]))

    print(f"pairs {len(rows)}")
    print(f"lag-limit hits meas {sum(r['itd_meas_at_lag_limit'] for r in rows)} sim {sum(r['itd_sim_at_lag_limit'] for r in rows)}")
    for col in (
        "iacc_meas", "iacc_sim", "iacc_diff",
        "itd_meas_ms", "itd_sim_ms", "itd_diff_ms",
        "ild_meas_db", "ild_sim_db", "ild_diff_db",
    ):
        vals = np.array([r[col] for r in rows], dtype=np.float64)
        print(f"{col:16} median {med(col): .6f}  min {vals.min(): .6f}  max {vals.max(): .6f}")
    print(out)


if __name__ == "__main__":
    main()
