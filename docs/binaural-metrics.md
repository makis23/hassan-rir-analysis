---
cursor:
  subagentId: "bc-4056a0e9-51ee-5e91-b5ac-eeaff525990a"
---

# Binaural metrics

Stereo BRIRs only. 15 pairs, not the 7-receiver mono grid. LEF and G are not computed. These files have no figure-8 channel, and the `Norm_all` wavs are peak-normalized, so there is still no calibrated level.

Three listener positions, five sources LS01–LS05. The positions are coordinates, not metres: −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. Each pair is one measured file (`HL_...`) and one simulated file (`SIM_HL_...`), both under `Norm_all`. PCM, 2 channels, 48 kHz, 24-bit. Channel 1 is left and channel 2 is right. The zip was read in place and not modified.

Script: `C:\Users\User\Documents\hassan-rir-analysis\analysis\compute_binaural.py`  
Table: `C:\Users\User\Documents\hassan-rir-analysis\analysis\binaural_pairs.csv`

## Definitions

The time origin is the earlier of the two ears. On each ear it is the −20 dB point on the rise to that ear’s absolute peak, searched at most 5 ms before the peak. Windows start there, so a later peak inside the file is not treated as a path delay.

IACC is the early interaural cross-correlation. On the first 80 ms, take the normalized cross-correlation for lags from −1 ms to +1 ms. IACC is the maximum absolute value of that function. On these 30 files the maximum is the positive peak, so the absolute value does not change the number.

ITD and ILD use the direct sound, the first 2.5 ms from the same origin. ITD is the lag of the maximum of the normalized cross-correlation on that window, refined by a parabola around the peak sample. Positive ITD means the right channel is later. ILD is 10 log10 of right-ear energy over left-ear energy. Positive ILD means the right channel is louder. No ITD peak sat on the ±1 ms lag limit.

A difference is simulated minus measured.

## What the 15 pairs show

Medians.

| Metric | Measured | Simulated | Difference |
| --- | ---: | ---: | ---: |
| IACC, early | 0.294 | 0.160 | −0.138 |
| ITD, direct | −0.182 ms | −0.172 ms | +0.028 ms |
| ILD, direct | 8.09 dB | 6.52 dB | −0.95 dB |

The difference column is the median of the 15 pair differences, not the difference of the two medians.

Early IACC is lower in the simulation on 14 of the 15 pairs. The one exception is LS01 at −1.0 x, 1.0 y, where the simulation is higher by 0.042. A lower early IACC means the two ears stay less alike over the first 80 ms.

The direct-sound ITD median barely moves (+0.028 ms). That median is not the whole story. Two pairs at −1.0 x, 1.0 y change sign: LS01 differs by −1.17 ms and LS05 by +1.35 ms. The other 13 pairs stay within about 0.21 ms.

Direct-sound ILD also has a mild median (−0.95 dB) and a wide pair range, from −9.3 dB to +4.0 dB. The −9.3 dB pair is the same LS05 at −1.0 x, 1.0 y.
