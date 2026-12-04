"""Mono measured-vs-simulated RIR metrics for the 105 Hassan pairs.

Reads both zips in place. Does not modify them.

Both sides are PCM at 48 kHz. Nothing is resampled. Decay and energy ratios
are taken at 48 kHz and reported in seconds or dB. Spectra stop at 24 kHz,
the Nyquist frequency.

Measured files come from the original subjective-analysis zip. Simulated files
come from the later 48 kHz hybrid_IR export (105 mono files).

RT60 is the ISO 3382-1 T30 extrapolation (the -5 to -35 dB Schroeder fit,
extended to 60 dB). T30 in the table is that same number.

Bass ratio is Beranek's (T125 + T250) / (T500 + T1000), using octave-band T30.
G and G50 are not computed: there is no level calibration.
"""

from __future__ import annotations

import argparse
import csv
import re
import zipfile
from pathlib import Path

import numpy as np
from scipy import signal

MEASURED_ZIP = "21CD3826-4B9C-4C97-91B1-0DD99750B88BRIRs for subjective analysis.zip"
SIMULATED_ZIP = "0AC265B6-D037-4959-8C6D-F58AF8CB9615Simulation (1).zip"
FS = 48000
OCTAVES = (125, 250, 500, 1000)
DIRECT_S = 0.0025
ETC_MS = 80
ETC_FRAME_MS = 1


def read_wav_pcm(data: bytes) -> np.ndarray:
    """Return a float64 mono signal. PCM 16-bit is scaled by 1/32768."""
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
    if blob is None or audio_fmt is None:
        raise ValueError("wav missing fmt or data")
    if channels != 1:
        raise ValueError(f"expected mono, got {channels} channels")
    if audio_fmt == 1 and bits == 16:
        x = np.frombuffer(blob, dtype="<i2").astype(np.float64) / 32768.0
        src_rate = rate
    elif audio_fmt == 3 and bits == 32:
        x = np.frombuffer(blob, dtype="<f4").astype(np.float64)
        src_rate = rate
    else:
        raise ValueError(f"unsupported wav format {audio_fmt} bits {bits}")
    if src_rate != FS:
        raise ValueError(f"unexpected sample rate {src_rate}")
    x = x - np.mean(x)
    return x


def direct_start(x: np.ndarray, fs: int = FS) -> int:
    """Sample where the rising edge of the absolute peak crosses -20 dB.

    Search at most 5 ms before the peak. This is the time origin for energy
    ratios, decay, onset error, and alignment.
    """
    peak = int(np.argmax(np.abs(x)))
    thr = 0.1 * abs(x[peak])
    i = peak
    limit = max(0, peak - int(0.005 * fs))
    while i > limit and abs(x[i]) > thr:
        i -= 1
    return i


def noise_floor(x: np.ndarray, fs: int = FS) -> float:
    n = max(1, int(0.1 * fs))
    tail = x[-n:] ** 2
    return float(np.median(tail)) + 1e-30


def truncation(x: np.ndarray, onset: int, fs: int = FS) -> int:
    """Last sample whose 10 ms energy stays 10 dB above the tail median."""
    win = max(1, int(0.01 * fs))
    energy = x * x
    smooth = np.convolve(energy, np.ones(win) / win, mode="same")
    thresh = noise_floor(x, fs) * (10 ** (10 / 10))
    above = np.flatnonzero(smooth[onset:] > thresh)
    if above.size == 0:
        return len(x) - 1
    stop = onset + int(above[-1])
    return int(min(len(x) - 1, max(stop, onset + int(0.05 * fs))))


def schroeder_db(x: np.ndarray, onset: int, stop: int) -> np.ndarray:
    energy = x[onset : stop + 1] ** 2
    edc = np.cumsum(energy[::-1])[::-1]
    edc = np.maximum(edc, 1e-30)
    return 10.0 * np.log10(edc / edc[0])


def decay_time(db: np.ndarray, fs: int, upper_db: float, lower_db: float) -> tuple[float, float]:
    """Extrapolated time to -60 dB, and the r^2 of that straight fit.

    upper_db and lower_db are negative (0 and -10 for EDT, -5 and -35 for T30).
    """
    nan = float("nan")
    idx = np.flatnonzero(np.isfinite(db) & (db <= upper_db) & (db >= lower_db))
    if idx.size < max(8, int(0.005 * fs)):
        return nan, nan
    # Require the fit window to actually span most of the requested range.
    if db[idx].max() < upper_db - 1.0 or db[idx].min() > lower_db + 1.0:
        return nan, nan
    t = idx / fs
    y = db[idx]
    slope, intercept = np.polyfit(t, y, 1)
    if not np.isfinite(slope) or slope >= -1.0:
        return nan, nan
    pred = slope * t + intercept
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else nan
    return float(-60.0 / slope), float(r2)


def band_t30(x: np.ndarray, fs: int, fc: float) -> float:
    lo = fc / np.sqrt(2.0)
    hi = min(fc * np.sqrt(2.0), 0.45 * fs)
    sos = signal.butter(6, [lo, hi], btype="bandpass", fs=fs, output="sos")
    y = signal.sosfiltfilt(sos, x)
    onset = direct_start(y, fs)
    stop = truncation(y, onset, fs)
    db = schroeder_db(y, onset, stop)
    return decay_time(db, fs, -5.0, -35.0)[0]


def energy_metrics(x: np.ndarray, fs: int = FS) -> dict:
    onset = direct_start(x, fs)
    stop = truncation(x, onset, fs)
    seg = x[onset : stop + 1]
    energy = seg ** 2
    total = float(np.sum(energy))
    if total <= 0:
        nan = float("nan")
        return {
            "t30": nan, "t30_r2": nan, "edt": nan, "edt_r2": nan,
            "c50": nan, "c80": nan, "d50": nan, "drr": nan, "onset": onset,
        }

    def split(seconds: float) -> tuple[float, float]:
        n = min(len(energy), max(1, int(round(seconds * fs))))
        early = float(np.sum(energy[:n]))
        late = float(np.sum(energy[n:]))
        return early, late

    e50, l50 = split(0.050)
    e80, l80 = split(0.080)
    ed, ld = split(DIRECT_S)
    db = schroeder_db(x, onset, stop)
    t30, t30_r2 = decay_time(db, fs, -5.0, -35.0)
    edt, edt_r2 = decay_time(db, fs, 0.0, -10.0)
    return {
        "t30": t30,
        "t30_r2": t30_r2,
        "edt": edt,
        "edt_r2": edt_r2,
        "c50": 10.0 * np.log10(e50 / l50) if l50 > 0 else float("nan"),
        "c80": 10.0 * np.log10(e80 / l80) if l80 > 0 else float("nan"),
        "d50": e50 / total,
        "drr": 10.0 * np.log10(ed / ld) if ld > 0 else float("nan"),
        "onset": onset,
    }


def bass_ratio(x: np.ndarray, fs: int = FS) -> tuple[float, dict]:
    bands = {fc: band_t30(x, fs, fc) for fc in OCTAVES}
    vals = [bands[fc] for fc in OCTAVES]
    if not np.all(np.isfinite(vals)):
        return float("nan"), bands
    num = bands[125] + bands[250]
    den = bands[500] + bands[1000]
    if den <= 0:
        return float("nan"), bands
    return float(num / den), bands


def align(hm: np.ndarray, hs: np.ndarray, fs: int) -> tuple[np.ndarray, np.ndarray]:
    """Crop both so the direct-sound start is sample 0, then equal length."""
    om = direct_start(hm, fs)
    os_ = direct_start(hs, fs)
    a = hm[om:]
    b = hs[os_:]
    n = min(len(a), len(b))
    return a[:n].copy(), b[:n].copy()


def match_gain(hm: np.ndarray, hs: np.ndarray) -> np.ndarray:
    rm = np.sqrt(np.mean(hm ** 2))
    rs = np.sqrt(np.mean(hs ** 2))
    if rs <= 0:
        return hs
    return hs * (rm / rs)


def lsd_db(hm: np.ndarray, hs: np.ndarray, fs: int) -> float:
    n = len(hm)
    freqs = np.fft.rfftfreq(n, 1.0 / fs)
    mag_m = np.abs(np.fft.rfft(hm))
    mag_s = np.abs(np.fft.rfft(hs))
    mag_m = np.maximum(mag_m, np.max(mag_m) * 10 ** (-80 / 20))
    mag_s = np.maximum(mag_s, np.max(mag_s) * 10 ** (-80 / 20))
    sel = (freqs >= 20.0) & (freqs <= (fs / 2.0))
    diff = 20.0 * np.log10(mag_m[sel]) - 20.0 * np.log10(mag_s[sel])
    return float(np.sqrt(np.mean(diff ** 2)))


def etc_db(x: np.ndarray, fs: int) -> np.ndarray:
    frame = int(round(ETC_FRAME_MS / 1000 * fs))
    n = ETC_MS // ETC_FRAME_MS
    need = n * frame
    if len(x) < need:
        x = np.pad(x, (0, need - len(x)))
    energy = (x[:need] ** 2).reshape(n, frame).mean(axis=1)
    peak = float(np.max(energy))
    energy = np.maximum(energy, peak * 1e-8 if peak > 0 else 1e-30)
    return 10.0 * np.log10(energy / np.max(energy))


def pair_key_measured(name: str) -> tuple | None:
    m = re.search(r"HL_([0-9.+-]+)X_([0-9.+-]+)Y_M(\d+)_R(\d+)\.wav$", name.replace("\\", "/").split("/")[-1])
    if not m:
        return None
    return (float(m.group(1)), float(m.group(2)), int(m.group(3)), int(m.group(4)))


def pair_key_simulated(path: str) -> tuple | None:
    parts = path.replace("\\", "/").split("/")
    base = parts[-1]
    m = re.search(r"S(\d+)_R(\d+)_hybrid_IR\.wav$", base)
    if not m:
        return None
    c = None
    for folder in parts[:-1]:
        c = re.search(r"([0-9.+-]+)X_([0-9.+-]+)Y", folder)
        if c:
            break
    if not c:
        return None
    return (float(c.group(1)), float(c.group(2)), int(m.group(1)), int(m.group(2)))


def load_pairs(measured_zip: Path, simulated_zip: Path) -> list[tuple[tuple, np.ndarray, np.ndarray]]:
    measured = {}
    simulated = {}
    with zipfile.ZipFile(measured_zip) as zf:
        for info in zf.infolist():
            if not info.filename.lower().endswith(".wav"):
                continue
            if "/Measured IRs/" not in info.filename.replace("\\", "/"):
                continue
            key = pair_key_measured(info.filename)
            if key:
                measured[key] = read_wav_pcm(zf.read(info))
    with zipfile.ZipFile(simulated_zip) as zf:
        for info in zf.infolist():
            if not info.filename.lower().endswith(".wav"):
                continue
            key = pair_key_simulated(info.filename)
            if key:
                if key in simulated:
                    raise RuntimeError(f"duplicate simulated key {key}")
                simulated[key] = read_wav_pcm(zf.read(info))
    keys = sorted(set(measured) & set(simulated))
    missing_m = sorted(set(simulated) - set(measured))
    missing_s = sorted(set(measured) - set(simulated))
    if len(keys) != 105 or missing_m or missing_s:
        raise RuntimeError(
            f"expected 105 pairs, got {len(keys)}; "
            f"measured-only {missing_s} simulated-only {missing_m}"
        )
    return [(k, measured[k], simulated[k]) for k in keys]


def fmt(value: float) -> str:
    if value is None or not np.isfinite(value):
        return ""
    return f"{value:.6g}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="compute only the first N pairs")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    measured_zip = root / MEASURED_ZIP
    simulated_zip = root / SIMULATED_ZIP
    out_dir = Path(__file__).resolve().parent
    pairs = load_pairs(measured_zip, simulated_zip)
    if args.limit:
        pairs = pairs[: args.limit]
    rows = []
    etc_m = []
    etc_s = []
    for (x_m, y_m, src, rcv), hm, hs in pairs:
        mm = energy_metrics(hm)
        sm = energy_metrics(hs)
        bass_m, bands_m = bass_ratio(hm)
        bass_s, bands_s = bass_ratio(hs)
        am, asm = align(hm, hs, FS)
        asm = match_gain(am, asm)
        onset_ms = (sm["onset"] - mm["onset"]) / FS * 1000.0
        wave = float(np.linalg.norm(am - asm) / np.linalg.norm(am))
        lsd = lsd_db(am, asm, FS)
        em = etc_db(am, FS)
        es = etc_db(asm, FS)
        etc_rmse = float(np.sqrt(np.mean((em - es) ** 2)))
        etc_m.append(em)
        etc_s.append(es)

        def diff(a, b):
            if np.isfinite(a) and np.isfinite(b):
                return b - a
            return float("nan")

        row = {
            "x_m": x_m,
            "y_m": y_m,
            "source": f"LS{src:02d}",
            "receiver": rcv,
            "t30_meas_s": mm["t30"],
            "t30_sim_s": sm["t30"],
            "t30_diff_s": diff(mm["t30"], sm["t30"]),
            "t30_r2_meas": mm["t30_r2"],
            "t30_r2_sim": sm["t30_r2"],
            "rt60_meas_s": mm["t30"],
            "rt60_sim_s": sm["t30"],
            "rt60_diff_s": diff(mm["t30"], sm["t30"]),
            "edt_meas_s": mm["edt"],
            "edt_sim_s": sm["edt"],
            "edt_diff_s": diff(mm["edt"], sm["edt"]),
            "c50_meas_db": mm["c50"],
            "c50_sim_db": sm["c50"],
            "c50_diff_db": diff(mm["c50"], sm["c50"]),
            "c80_meas_db": mm["c80"],
            "c80_sim_db": sm["c80"],
            "c80_diff_db": diff(mm["c80"], sm["c80"]),
            "d50_meas": mm["d50"],
            "d50_sim": sm["d50"],
            "d50_diff": diff(mm["d50"], sm["d50"]),
            "bass_meas": bass_m,
            "bass_sim": bass_s,
            "bass_diff": diff(bass_m, bass_s),
            "drr_meas_db": mm["drr"],
            "drr_sim_db": sm["drr"],
            "drr_diff_db": diff(mm["drr"], sm["drr"]),
            "lsd_db": lsd,
            "onset_error_ms": onset_ms,
            "waveform_nrmse": wave,
            "early_etc_rmse_db": etc_rmse,
        }
        for fc in OCTAVES:
            row[f"t30_{fc}_meas_s"] = bands_m[fc]
            row[f"t30_{fc}_sim_s"] = bands_s[fc]
        rows.append(row)
        print(
            f"{row['source']} R{rcv:02d} @ ({x_m}, {y_m})  "
            f"T30 {mm['t30']:.3f}/{sm['t30']:.3f}s  "
            f"C50 {mm['c50']:.1f}/{sm['c50']:.1f}  LSD {lsd:.1f} dB",
            flush=True,
        )

    fieldnames = list(rows[0].keys())
    csv_path = out_dir / "results_pairs.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: fmt(v) if isinstance(v, float) else v for k, v in row.items()})
    np.savez_compressed(
        out_dir / "early_etc_1ms.npz",
        x_m=np.array([r["x_m"] for r in rows]),
        y_m=np.array([r["y_m"] for r in rows]),
        source=np.array([r["source"] for r in rows]),
        receiver=np.array([r["receiver"] for r in rows]),
        meas_db=np.vstack(etc_m),
        sim_db=np.vstack(etc_s),
        frame_ms=ETC_FRAME_MS,
    )
    print(f"WROTE {csv_path} rows={len(rows)}")


if __name__ == "__main__":
    main()
