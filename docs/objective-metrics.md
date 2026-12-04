---
cursor:
  subagentId: "bc-4056a0e9-51ee-5e91-b5ac-eeaff525990a"
---

# Objective metrics

Mono pairs only. G, G50, IACC, ITD, ILD, and LEF are not in this table. BRIRs are not here, and there is no level calibration.

105 pairs. Both sides are compared at 48 kHz. Measured files are the original 48 kHz recordings and are not resampled. Simulated files are the later 48 kHz PCM export. Spectra stop at 24 kHz, the Nyquist frequency.

Script: `C:\Users\User\Documents\hassan-rir-analysis\analysis\compute_metrics.py`  
Table: `C:\Users\User\Documents\hassan-rir-analysis\analysis\results_pairs.csv`  
Early ETC curves, 1 ms steps for 80 ms, both signals in dB re their own peak: `C:\Users\User\Documents\hassan-rir-analysis\analysis\early_etc_1ms.npz`

## Definitions

Time origin is the −20 dB point on the rise to the absolute peak, at most 5 ms before that peak. Schroeder integration stops where a 10 ms energy average falls to 10 dB above the tail median. RT60 is the ISO 3382-1 T30 fit (−5 to −35 dB), extrapolated to −60 dB, so the RT60 columns match the T30 columns. EDT is the same kind of fit from 0 to −10 dB. C50, C80, and D50 use 50 ms and 80 ms from the time origin. DRR uses a 2.5 ms direct-path window. Bass ratio is (T125 + T250) / (T500 + T1000) with octave-band T30. LSD, waveform error, and the early-ETC RMSE are after lining up those time origins and scaling the simulation to the measured RMS. Onset error is where those origins sit inside each file. It includes export padding, so it is not a path-length error by itself.

## What the 105 pairs show

Medians. A difference is simulated minus measured.

| Metric | Measured | Simulated | Difference |
| --- | ---: | ---: | ---: |
| T30 / RT60 | 0.24 s | 3.77 s | +3.50 s |
| EDT | 0.22 s | 2.11 s | +1.88 s |
| C50 | 14.8 dB | 2.8 dB | −12.4 dB |
| C80 | 22.2 dB | 4.6 dB | −17.4 dB |
| D50 | 0.97 | 0.66 | −0.31 |
| DRR | −2.8 dB | −6.4 dB | −3.4 dB |
| LSD |  |  | 14.2 dB |
| Onset error |  |  | −9.1 ms |
| Waveform NRMSE |  |  | 1.39 |
| Early ETC RMSE |  |  | 7.0 dB |

The simulation is much less clear and has a much longer broadband decay. At 250 Hz the simulation is a little longer (0.35 s against 0.24 s). At 500 Hz and 1 kHz the simulation is shorter (0.16 s against 0.29 s, and 0.14 s against 0.25 s), on every pair. Those bands do not carry the 3.77 s broadband T30.

Broadband measured T30 is straight on most files (median r² 0.99). The listener positions are coordinates, not metres. Nine files at listener coordinates 3.0 x, 1.75 y — LS01 receivers 1 and 5, LS02 receivers 2 through 7, and LS04 receiver 7 — have a double slope: T30 from 2.1 s to 7.3 s and r² about 0.4–0.5. One further measured file, LS01 receiver 1 at −2.0 x, −2.75 y, has T30 8.2 s and r² 0.74. The median above leaves those ten in the table and is not pulled by them. EDT is missing on two measured files, LS05 receivers 3 and 7 at −2.0 x, −2.75 y; the 0 to −10 dB window was not usable. T30 is missing on four simulated files, LS05 receivers 1, 2, 3, and 5 at the same position; the −5 to −35 dB window was not usable. The simulated T30 median and the difference are the centre of the other 101 pairs. The measured median is the centre of all 105.

Octave-band T30 at 125 Hz is not a single slope. The measured median there is 5.1 s and the simulated median is 1.4 s, so the bass-ratio medians (measured 6.8, simulated 6.0) are not a clean Beranek ratio. The band columns are in the CSV. Treat bass ratio as provisional until that 125 Hz tail is understood.
