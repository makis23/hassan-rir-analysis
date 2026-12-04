# Hassan RIR analysis

Client: Hassan Mushtaq. Deadline: one week from 30 Nov 2026 (Europe/Athens).

Scope is analysis of data he already has. No new room simulation and no new listening test.

## Phase 1 — objective metrics

Inputs: measured and simulated RIR wavs. Grid stated by Hassan: 5 sources, 7 receiver points per listener position.

Compare both sets on the metrics in methodology sections 3.2 and 3.3:

- Decay: RT60, T30, EDT
- Clarity: C50, C80, D50
- Strength, only if levels are calibrated: G, G50. Bass ratio is the reverberation ratio and does not need that calibration.
- Signal: log-spectral difference, onset error, phase/waveform error
- Spatial, only if the files support them: IACC (early, ~80 ms), DRR, ITD/ILD and early-reflection timing, ETC over the first 80 ms
- LEF only if a lateral or figure-8 channel is present

## Phase 2 — perceptual plausibility

Inputs: WebMUSHRA CSVs, 20 participants. The test already ran.

Question: are the simulated RIRs perceptually plausible against the measured references (listeners cannot reliably tell them apart).

The written methodology also names similarity and realism tests. The uploaded proposal stops during Test 1 (forced-choice: which stimulus is the measurement). Hassan asked only for the plausibility analysis. Do not add the other tests unless he sends that data.

## Files

Copies, originals left in Downloads:

`C:\Users\User\Documents\hassan-rir-analysis\`

- RIR zip, 30,568,443 bytes, written 30 Nov 2026 14:07 Athens
- Methodology docx, 19,317 bytes, written 30 Nov 2026 14:06 Athens

Zip contents, checked 30 Nov 2026: 210 mono wavs and 3 pngs. Three listener positions, and at each one 5 sources and 7 receivers, measured and simulated.

- Measured IRs: HL_-1.0X_1.0Y, HL_-2.0X_-2.75Y, HL_3.0X_1.75Y. Files M001–M005 × R01–R07. PCM, 48 kHz, 16-bit.
- Simulated IRs: the same coordinates, folders Receiver_1, Receiver_2, Receiver_3. Files S001–S005 × R001–R007, suffix hybrid_IR. IEEE float, 32 kHz, 32-bit. This is the earlier export. The mono comparison uses the later 48 kHz PCM export of the same `hybrid_IR` names and does not resample.

All wavs in this zip are mono, so IACC, ITD, and ILD cannot be computed as binaural cues from it. Lateral fraction needs a side channel that is not in these files.

## Listening test

Copied from inside `C:\Users\User\Downloads\Upwork-Hassan-Mushtaq-11.30.2026.zip` into the project folder:

`00E93179-B3AB-4729-AF3D-2F2A54EEB709plausibility_test_results.zip` (35,214 bytes, 30 Nov 2026 14:31 Athens)

20 CSVs, `plausibility_test_results/mushra_participant-*.csv` (participant 7 has no hyphen). No files numbered 1 or 8. The file named participant 5 labels its participant as Participant 6. The 20 listeners are identified by CSV file name. Gender is female for 6 and male for 14. None chose other. The female files are `mushra_participant-2.csv`, `mushra_participant-5.csv`, `mushra_participant-13.csv`, `mushra_participant-15.csv`, `mushra_participant-18.csv`, and `mushra_participant-20.csv`. None of the 20 reported being an expert listener in spatial audio. Six had already taken part in a listening test about spatial attributes: `mushra_participant-3.csv`, `mushra_participant-6.csv`, `mushra_participant-12.csv`, `mushra_participant-13.csv`, `mushra_participant-16.csv`, and `mushra_participant-22.csv`. Two reported a professional-audio background: `mushra_participant-4.csv` and `mushra_participant-13.csv`. None reported a hearing problem. One, `mushra_participant-14.csv`, reported ear congestion or a cold. These counts are the questionnaire answers. They do not change the rating means or the tests.

Each file: 180 data rows, 17 columns. Session is always Plausibility_Test. 45 trials. Each trial scores reference, MEAS_LP, SIM_LP, and SIM_ORIG. 3,600 ratings. Scores are numeric.

The WebMUSHRA config is `docs/mushra-test.yaml`. Reference is the full-band measurement. SIM_ORIG is the full-band simulation. SIM_LP is the simulation low-passed at 4 kHz. MEAS_LP is the measurement low-passed at 4 kHz. Three rounds, three positions, five sources. No 3.5 kHz or 7 kHz anchors. The question is plausibility against the reference, not “which one is the measurement.” Hassan confirmed on 30 Nov 2026 that the zip’s hybrid_IR files are the full-band simulation (SIM_ORIG), not the 4 kHz low-pass. Participants 1 and 8 were removed because the data were bad. Do not impute them. Sources M/S 1–5 are LS01–LS05 in that order. Floor plan: `media/floor-plan-sources.jpg`. The three listener coordinates marked on that sheet are −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. They are coordinates, not metres. Sources stay where the sheet already places them. The sheet does not print LS numbers on the loudspeakers. Coordinates on the drawing (x, y, channel): SiL +1.30, +2.97, ch 11; FC +2.28, 0.00, ch 3; FR +3.40, −2.87, ch 2; SiR +0.02, −2.91, ch 12; BC −1.71, −1.81, ch 9. Room about 8.43 × 7.54 m. He will send BRIRs later. They are not here, so IACC, ITD, ILD, and LEF wait. G and G50 still have no calibration and are not computed. The file named participant 5 is still labeled Participant 6. The low-passed listening-stimulus wavs were not provided. Mono metric extraction proceeds from the 105 pairs.

Hassan asked for a full analysis chapter: what each metric is, why it is relevant, citations, detailed visuals, and the Python scripts. He will also treat these CSVs as the participant results.

## Draft chapters

`212E7D77-A112-412E-8F4A-2F091B73A16FChapters_1-2_3.docx` (709,873 bytes), copied from `Upwork-Hassan-Mushtaq-11.30.2026 (1).zip`. Unproofread. Hassan asked that the analysis chapter follow this context.

Scope in the draft: empty room HL00W only, Ilmenau, 8.4 × 7.6 × 2.8 m. Five loudspeakers, seven-capsule array. The wavs we have are the mono Treble RIRs, not the BRIRs the thesis describes after SDM and HRTF convolution. Binaural metrics in chapter 2 (IACC, ITD, ILD) need those BRIRs.

Listening test in the draft: WebMUSHRA, N=20, 0–100, hidden reference is the measured RIR. The CSVs match that shape (reference, MEAS_LP, SIM_LP, SIM_ORIG). The draft does not name those three condition labels or the three listener positions, and it leaves the trial count unmarked.

## Still missing

- BRIRs. Hassan will send them later. IACC, ITD, ILD, and LEF wait.
- A calibration for G and G50. Bass ratio does not wait on it.
- Which person `mushra_participant-5.csv` is. The label still says Participant 6.
- The rendered listening wavs named in `docs/mushra-test.yaml`.
