---
cursor:
  subagentId: "bc-4056a0e9-51ee-5e91-b5ac-eeaff525990a"
---

# Data audit

Audit only. Method and the parameter list belong in chapter 3; numbers belong in the analysis chapter. No new simulation and no new listening test. Checked 30 Nov 2026 against the files in `C:\Users\User\Documents\hassan-rir-analysis`, the methodology proposal sections 3.2 and 3.3, and `docs/mushra-test.yaml`.

The RIR zip was read in place (names and WAV headers, plus peak levels). It was not extracted and not modified.

## What is in the folder

| File | Role |
| --- | --- |
| `21CD3826-4B9C-4C97-91B1-0DD99750B88BRIRs for subjective analysis.zip` | 210 mono RIRs and 3 scene pngs |
| `00E93179-B3AB-4729-AF3D-2F2A54EEB709plausibility_test_results.zip` | 20 WebMUSHRA CSVs |
| `AFE00231-418D-4765-8D83-7EB3E1E0FAA8Methodology Proposal.docx` | Metric list. Stops during the forced-choice test |
| `212E7D77-A112-412E-8F4A-2F091B73A16FChapters_1-2_3.docx` | Unproofread draft, chapters 1–3 |

`docs/mushra-test.yaml` is in the project store. It is the WebMUSHRA config for `testId: Plausibility_Test`.

No rendered listening-test wav is in the project folder. The yaml points at `measurements_original/HL_*_LS0N_az0_el0.wav`, `measurements_lowpass/…_lp4000Hz.wav`, `simulation_original/SIM_HL_*_LS0N_az0_el0.wav`, and `simulation_lowpass/…_lp4000Hz.wav`. Those paths are not on disk here.

## 1. Pairing

Every measured wav has one simulated match. 105 pairs, none left over.

Match key: listener coordinates, source index 1–5, receiver index 1–7. The three listener coordinates are −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. They are not metres.

| Listener coordinates | Measured folder | Simulated folder |
| --- | --- | --- |
| −1.0 x, 1.0 y | `HL_-1.0X_1.0Y` | `Receiver_1 -1.0X_1.0Y` |
| −2.0 x, −2.75 y | `HL_-2.0X_-2.75Y` | `Receiver_2 -2.0X_-2.75Y` |
| 3.0 x, 1.75 y | `HL_3.0X_1.75Y` | `Receiver_3 3.0X_1.75Y` |

Measured names are `M001`–`M005` by `R01`–`R07`. Simulated names are `S001`–`S005` by `R001`–`R007`, suffix `hybrid_IR`. Pairing treats index 1 as the same source in both sets, and index 1 as the same receiver. Hassan confirmed on 30 Nov 2026 that M/S 1–5 are LS01–LS05 in that order, and that `hybrid_IR` is the full-band simulation (SIM_ORIG), not the 4 kHz low-pass. The floor plan (`media/floor-plan-sources.jpg`) names SiL, FC, FR, SiR, and BC, and does not print LS numbers on those loudspeakers, so the results table does not assign those names to LS01–LS05.

Formats, same for every file in each set:

| Set | Format | Rate | Length |
| --- | --- | --- | --- |
| Measured | PCM, 1 channel, 16-bit | 48 kHz | 96,000 samples, 2.000 s |
| Simulated | IEEE float, 1 channel, 32-bit | 32 kHz | 61,773 samples, 1.930 s |

The simulated files in this zip are the earlier 32 kHz export. The mono comparison does not use them. It uses the later 48 kHz PCM export, 105 files, 16-bit, 92,660 samples, 1.930 s. Both sides of that comparison stay at 48 kHz. Measured files are not resampled. Spectra stop at 24 kHz, the Nyquist frequency. Onset alignment uses the direct-sound peak, then the shared length.

Levels are not on one scale. Measured peaks run from 513 to full scale; three files have a single clipped sample (`HL_-1.0X_1.0Y_M004_R07.wav`, `HL_-2.0X_-2.75Y_M005_R07.wav`, `HL_3.0X_1.75Y_M001_R07.wav`). Simulated peaks sit between 0.33 and 0.50. Scale-free ratios survive that. Absolute strength does not.

## 2. Metrics

Mono pressure RIRs. No second ear, no figure-8 channel.

| Metric | Now | Reason |
| --- | --- | --- |
| RT60 | Computable | T30 on the decay curve, extrapolated to 60 dB (ISO 3382-1). The files are about 2 s, which covers a dry listening room. |
| T30 | Computable | Schroeder decay from −5 dB to −35 dB, native rate. |
| EDT | Computable | Schroeder decay from 0 dB to −10 dB, native rate. |
| C50 | Computable | Early/late energy at 50 ms. Scale cancels. |
| C80 | Computable | Early/late energy at 80 ms. Scale cancels. |
| D50 | Computable | Early energy over total energy, 50 ms. Scale cancels. |
| G | Not computable | Acoustic strength needs a free-field reference. These two exports do not share a calibrated gain. |
| G50 | Not computable | Early strength uses the same missing reference. |
| Bass ratio | Computable | Beranek’s reverberation ratio, (RT125 + RT250) / (RT500 + RT1000). It does not need a level calibration. A bass/mid *level* ratio would. |
| LSD | Computable | At 48 kHz, one broadband gain removed, from 20 Hz to 24 kHz. |
| Onset error | Computable | Direct-sound time difference, in seconds. |
| Waveform/phase error | Computable | After onset alignment and gain match, on the shared length. |
| DRR | Computable | Direct-path energy over the rest, from the mono IR. The direct-path window is a chapter 3 choice. |
| Early ETC (first 80 ms) | Computable | Energy-time curve of the mono IR. |
| IACC | Not computable | Needs left and right ears. Every wav is one channel. |
| ITD | Not computable | Same. A mono onset has no interaural delay. |
| ILD | Not computable | Same. A mono level has no interaural difference. |
| LEF | Not computable | Needs a lateral or figure-8 channel. None is in the zip. |

IACC, ITD, and ILD need the BRIRs the thesis describes after SDM and HRTF convolution. LEF needs a lateral channel from that array. The zip is the mono Treble grid, not those BRIRs.

## 3. Listening data

`docs/mushra-test.yaml` is `Plausibility_Test`. Three rounds, three positions (`HL_-1.0X_1.0Y`, `HL_-2.0X_-2.75Y`, `HL_3.0X_1.75Y`), five sources `LS01`–`LS05`. That is 45 pages. Each page rates plausibility against a reference. `createAnchor35` and `createAnchor70` are false, so there is no 3.5 kHz or 7 kHz anchor.

| Column value | What the config plays |
| --- | --- |
| reference | `measurements_original`: full-band measured, `HL_*_LS0N_az0_el0.wav`. This is the reference, and WebMUSHRA also scores it as the hidden reference. |
| MEAS_LP | `measurements_lowpass`, same file with `lp4000Hz` |
| SIM_ORIG | `simulation_original`, `SIM_HL_*_LS0N_az0_el0.wav` |
| SIM_LP | `simulation_lowpass`, the same name with `lp4000Hz` |

The CSVs support those four scores on each trial: SIM_LP and SIM_ORIG against the full-band measured reference, and against MEAS_LP. They do not support a forced-choice “which one is the measurement” result. The proposal’s Test 1 stops at that design; this file is the rating test.

20 CSVs, 180 data rows each, 45 trials, four scores per trial. `session_test_id` is `Plausibility_Test`. `reference_filename` uses the same `HL_*_LS0N_az0_el0` stems as the yaml. The questionnaire fields in the yaml match the CSV columns (`email`, age, gender, hearing, cold, spatial expertise, prior tests, professional background, comments). The 20 listeners are identified by CSV file name. Gender is female for 6 and male for 14. None chose other. The female files are `mushra_participant-2.csv`, `mushra_participant-5.csv`, `mushra_participant-13.csv`, `mushra_participant-15.csv`, `mushra_participant-18.csv`, and `mushra_participant-20.csv`. None of the 20 reported being an expert listener in spatial audio. Six had already taken part in a listening test about spatial attributes: `mushra_participant-3.csv`, `mushra_participant-6.csv`, `mushra_participant-12.csv`, `mushra_participant-13.csv`, `mushra_participant-16.csv`, and `mushra_participant-22.csv`. Two reported a professional-audio background: `mushra_participant-4.csv` and `mushra_participant-13.csv`. None reported a hearing problem. One, `mushra_participant-14.csv`, reported ear congestion or a cold. These counts are the questionnaire answers. They do not change the rating means or the tests.

Data problems:

- No file numbered 1 or 8. The 20 files are 2–6, 7 (`mushra_participant7.csv`, no hyphen), and 9–22.
- `mushra_participant-5.csv` labels that listener “Participant 6”.
- The rendered wavs named in the yaml are not in the project folder, so the scores cannot be checked against the audio that was played.
- The objective zip is 7 mono receivers per position. The test is one rendered file per position and loudspeaker (`az0_el0`), not those 7 capsules.

## 4. Hassan’s answers (30 Nov 2026)

1. The zip’s `hybrid_IR` files are the full-band simulation (SIM_ORIG), not the 4 kHz low-pass.
2. Participants 1 and 8 were removed because the data were bad. Do not impute them.
3. Sources M/S 1–5 are LS01–LS05 in that order. Floor plan: `media/floor-plan-sources.jpg`. Room about 8.43 × 7.54 m. Drawing coordinates (x, y, channel), not printed as LS numbers: SiL +1.30, +2.97, ch 11; FC +2.28, 0.00, ch 3; FR +3.40, −2.87, ch 2; SiR +0.02, −2.91, ch 12; BC −1.71, −1.81, ch 9.
4. BRIRs will be sent later. They are not here. Mono metrics do not wait for them.
5. G and G50 still have no calibration, so they are not computed.

Still open: `mushra_participant-5.csv` is labeled “Participant 6”. That flag stays. The rendered listening wavs named in the yaml are still not in the project folder.
