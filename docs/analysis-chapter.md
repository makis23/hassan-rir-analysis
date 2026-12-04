---
cursor:
  subagentId: "bc-4056a0e9-51ee-5e91-b5ac-eeaff525990a"
---

# Results

The comparison is the empty-room HL00W set: 105 mono pairs, three listener positions, five sources (LS01–LS05), and seven receivers. Hassan confirmed that the simulated files named `hybrid_IR` are the full-band simulation (SIM_ORIG). Both sides are compared at 48 kHz. The measured files are the original 48 kHz recordings, and they are not resampled. The simulated files are the later 48 kHz PCM export of the same `hybrid_IR` set. Spectra used for the spectral comparison stop at 24 kHz, the Nyquist frequency. Every difference below is simulated minus measured, and every objective figure is a median across the pairs. The pair table is `results_pairs.csv`.

The three listener positions are coordinates, not metres: −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. Figure 1 marks them on the floor plan. The sources stay where that drawing already places them.

![The three listener coordinates on the floor plan. Sources are unchanged.](../media/floor-plan-sources.jpg)

*Figure 1. Navy marks are the listener coordinates −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. Green marks are the sources already on the sheet. These are coordinates, not metres.*


G50 is omitted because the responses were not calibrated. G is omitted for the same reason. LEF is omitted because these files have no lateral channel. Bass ratio stays provisional. IACC, ITD, and ILD, from the 15 stereo BRIR pairs, are in the binaural section below.

## Decay

Reverberation time, RT60, is the time for the sound energy to fall by 60 dB. A measured impulse response rarely shows a clean 60 dB of decay, so ISO 3382-1 estimates it from a shorter stretch of the energy decay curve. T30 is that estimate: a straight-line fit from −5 dB to −35 dB on the Schröder backward integral of the squared impulse response, extrapolated to −60 dB (ISO 3382-1, 2009). In this analysis RT60 is that T30 value, so the two columns are the same number. Early decay time, EDT, is the same kind of fit on the first 10 dB, from 0 dB to −10 dB, again extrapolated to 60 dB. EDT follows the start of the decay, which is the part listeners hear as reverberance (ISO 3382-1, 2009; Kuttruff, 2016). For an augmented source, a decay that is much longer or much shorter than the real room is one of the cues that can make the source sit outside the room the listener is actually in (Zahorik, 2002; Neidhardt et al., 2022).

The time origin is the −20 dB point on the rise to the absolute peak, searched at most 5 ms before the peak. Integration stops where a 10 ms energy average falls to 10 dB above the tail median.

| Metric | Measured | Simulated | Difference |
| --- | ---: | ---: | ---: |
| T30 / RT60 | 0.24 s | 3.77 s | +3.50 s |
| EDT | 0.22 s | 2.11 s | +1.88 s |

The measured room is dry. A median T30 of 0.24 s is a short decay for a listening room of this size. The simulation’s median T30 is 3.77 s, and the median difference is +3.50 s. That is a different room in the late field: the simulated tail keeps going after the measured tail has gone. EDT moves the same way, from 0.22 s to 2.11 s, a median difference of +1.88 s. The mismatch is already present in the first 10 dB, so it is not only a late tail sitting under an otherwise matched early decay. The draft treats EDT as the decay measure closer to perceived reverberance (ISO 3382-1, 2009). On that measure the simulation is nearly ten times the measured early decay.

The broadband gap is not the gap in the octave bands used for the bass ratio. At 250 Hz the simulation is a little longer (0.35 s against 0.24 s), on 99 of the 105 pairs. At 500 Hz the simulation is shorter (0.16 s against 0.29 s), and at 1 kHz it is shorter as well (0.14 s against 0.25 s). Both of those shorter results hold on every pair. Those three bands do not carry the 3.77 s broadband T30.

Most measured broadband fits are straight: the median r² of the T30 line is 0.99. Nine measured files at the listener position 3.0 x, 1.75 y have a double slope, with T30 from 2.1 s to 7.3 s and r² about 0.4–0.5. They are LS01 at receivers 1 and 5, LS02 at receivers 2 through 7, and LS04 at receiver 7. One further measured file, LS01 at receiver 1 at −2.0 x, −2.75 y, has T30 8.2 s and r² 0.74. All ten stay in the median. They do not pull it: the reported 0.24 s is the centre of the set with them included. EDT is missing on two measured files, LS05 at receivers 3 and 7 at −2.0 x, −2.75 y, because the 0 to −10 dB window was not usable. T30 is missing on four simulated files, LS05 at receivers 1, 2, 3, and 5 at the same position, because the −5 to −35 dB window was not usable. The simulated T30 median and the difference are the centre of the other 101 pairs. The measured median is the centre of all 105.

Figure 2 shows the two decay differences beside the clarity differences discussed next.

![Median decay and clarity differences, simulated minus measured, across 105 pairs.](../media/decay-clarity-differences.png)

*Figure 2. Median difference, simulated minus measured, for decay (seconds) and clarity (decibels). T30 and RT60 are the same fit. Values are the medians in the table above.*

## Clarity and definition

C50 compares early energy with late energy at a 50 ms boundary and is the clarity index used for speech. C80 uses an 80 ms boundary and is the index used for music. D50, definition, is the early energy as a fraction of the total energy (ISO 3382-1, 2009). The draft places the early window at about 50–80 ms after the direct sound: that is the stretch in which early reflections still contribute to timbre, apparent source width, distance, and spatial impression, under the precedence effect, rather than being heard as separate echoes (Begault, 2000; ISO 3382-1, 2009). A simulation can match a reverberation time and still sound wrong if this early-to-late balance is off (section 2.8 of the draft).

Here the boundaries are 50 ms and 80 ms from the same time origin as the decay fits.

| Metric | Measured | Simulated | Difference |
| --- | ---: | ---: | ---: |
| C50 | 14.8 dB | 2.8 dB | −12.4 dB |
| C80 | 22.2 dB | 4.6 dB | −17.4 dB |
| D50 | 0.97 | 0.66 | −0.31 |

The measured responses are very clear. A C50 of 14.8 dB and a D50 of 0.97 mean almost all of the energy arrives inside the first 50 ms. The simulation drops C50 by 12.4 dB, to 2.8 dB, and C80 by 17.4 dB, from 22.2 dB to 4.6 dB. D50 falls from 0.97 to 0.66. The simulated responses put a much larger share of their energy after 50–80 ms. That is the same physical fact as the long decay, read from the early/late split rather than from the slope of the decay curve. For speech clarity and for musical clarity, as ISO 3382-1 uses those two indices, the simulation is a less clear room than the one that was measured. Figure 2 shows the C50 and C80 differences. D50 is a fraction, so it is left off that decibel axis.

## Strength

Acoustic strength, G, is the level of the sound received from the source (ISO 3382-1, 2009). G50 is that strength taken on the early energy. G50 is omitted because the responses were not calibrated. G is omitted for the same reason. No strength difference is reported.

## Bass ratio

Bass ratio is (T125 + T250) / (T500 + T1000), using octave-band T30. It asks whether the low-frequency decay is longer than the mid-frequency decay. The medians are 6.8 measured and 6.0 simulated. They stay provisional. Octave-band T30 at 125 Hz is not a single slope: the measured median there is 5.1 s and the simulated median is 1.4 s. A ratio built on that band is not a clean bass ratio, and it should not be read as one until the 125 Hz tail is understood. The octave-band columns are in the pair table.

## Direct-to-reverberant ratio

DRR is the energy in the direct sound divided by the energy in the rest of the response. It is one of the cues listeners use for distance: a lower ratio can place a source farther away, and a ratio that does not belong to the real room can leave a virtual source sounding too near, too far, or disconnected from that room (ISO 3382-1, 2009; Zahorik, 2002). In this analysis the direct sound is the first 2.5 ms from the time origin.

The median DRR is −2.8 dB measured and −6.4 dB simulated, a difference of −3.4 dB. The simulation has less direct energy relative to everything that follows. Together with the clarity drop and the longer decay, the simulated source is the more reverberant of the two at the same nominal position. This is a level ratio inside each file. It is not a calibrated strength, and it is not a distance in metres.

## Spectrum, onset, waveform, and the early energy curve

Log-spectral difference compares the shape of the two magnitude spectra after the simulation has been scaled to the measured RMS. Band-by-band error of that kind is how a wrong absorption, a wrong source directivity, or a receiver mismatch shows up once overall gain has been removed. A change in the spectrum can change timbre; how much of it a listener hears still depends on the signal, the frequency range, the level, and the task (Begault, 2000; Vorländer, 2020). LSD here is the RMS of the decibel difference from 20 Hz to 24 kHz, with a floor 80 dB below each spectrum’s own peak. The median is 14.2 dB. After gain matching, the spectral shapes still disagree by that amount up to the Nyquist frequency.

Onset error is the difference between the two time origins as they sit inside each file, after those origins have been lined up for the other signal comparisons. The median is −9.1 ms: the simulated direct sound sits earlier in its file. The draft uses onset error as a check on the arrival time of the direct sound. In these files the number includes export padding, so it is not, by itself, a geometric path delay between loudspeaker and receiver.

Waveform error is the sample-by-sample difference once the onsets are aligned and the simulation is scaled to the measured RMS. The draft introduces it for differences that a single room parameter can miss (section 2.8). The median normalised RMS error is 1.39, larger than the measured waveform itself. As waveforms, the two impulse responses do not match. A large waveform error is not automatically an audible error — the draft makes that distinction — but here it agrees with the decay and clarity gaps rather than sitting under parameters that already match.

The early energy-time curve is the same response in 1 ms frames for the first 80 ms, each curve in decibels relative to its own peak. The metric is the RMS difference between those two curves. The median is 7.0 dB. The early-time structure, direct sound through the early reflections, does not line up even after the level of each curve has been removed. The draft treats that early stretch as the part of the response that carries reflection timing, and notes that a missing or misplaced early reflection can be audible when a global parameter still looks acceptable (Begault, 2000; ISO 3382-1, 2009). The 7.0 dB figure is a distance between two curves. It is not the delay of one named reflection.

![Median measured and simulated early energy curves over the first 80 ms.](../media/early-etc-median.png)

*Figure 3. Median of the 105 early energy curves. Each curve is already in decibels relative to its own peak, in 1 ms frames. At 80 ms the measured median is −29.8 dB and the simulated median is −19.3 dB. The 7.0 dB value above is the median of the pair-by-pair RMSE, not the distance between these two curves.*

## Binaural cues

IACC is how alike the signals at the two ears are. It is tied to spaciousness and apparent source width. ITD is the arrival-time difference between the ears, and ILD is the level difference. Listeners use ITD and ILD for azimuth (Blauert, 1997; ISO 3382-1, 2009). Here they ask whether the simulated source carries the same left-right cues as the measured one. A lower IACC means the early sound is less similar across the ears.

The values are medians over 15 stereo BRIR pairs: three listener positions and LS01–LS05, one measured file and one simulated file each. They are separate from the 105 mono pairs. IACC is the early interaural cross-correlation: on the first 80 ms, the maximum of the normalized cross-correlation for lags from −1 ms to +1 ms (ISO 3382-1, 2009). ITD and ILD use the direct sound, the first 2.5 ms. Positive ITD means the right channel is later. Positive ILD means the right channel is louder. A difference is simulated minus measured. The difference in the table is the median of the 15 pair differences.

| Metric | Measured | Simulated | Difference |
| --- | ---: | ---: | ---: |
| IACC, early | 0.294 | 0.160 | −0.138 |
| ITD, direct | −0.182 ms | −0.172 ms | +0.028 ms |
| ILD, direct | 8.09 dB | 6.52 dB | −0.95 dB |

Early IACC is lower in the simulation on 14 of the 15 pairs. The two ears stay less alike over the first 80 ms. The exception is LS01 at −1.0 x, 1.0 y, where the simulation is higher by 0.042.

The direct-sound ITD median barely moves (+0.028 ms). Two pairs at −1.0 x, 1.0 y change sign: LS01 differs by −1.17 ms and LS05 by +1.35 ms. The other 13 pairs stay within about 0.21 ms. Direct-sound ILD has a median difference of −0.95 dB, and the 15 pair differences run from −9.3 dB to +4.0 dB. The −9.3 dB pair is the same LS05 at −1.0 x, 1.0 y.

LEF is the fraction of early energy arriving from the side, and these stereo files have no figure-8 channel, so LEF is omitted (Blauert, 1997; ISO 3382-1, 2009). G50 is omitted because the responses were not calibrated. G is omitted for the same reason.

## The same gap at each position and each source

The medians above pool every pair. Splitting the same pair differences by listener position and by source leaves the sign unchanged. Mono metrics come from the 105-pair table: 35 pairs at each position and 21 at each source. EDT leaves out the two measured files already noted, so −2.0 x, −2.75 y has 33 EDT pairs and LS05 has 19. T30 leaves out the four simulated files already noted, so that position has 31 T30 pairs and LS05 has 17. Early IACC comes from the 15 BRIR pairs: 5 at each position and 3 at each source. These rows are medians of differences already in the pair tables. They do not replace the overall medians.

| Position | T30 (s) | EDT (s) | C50 (dB) | C80 (dB) | DRR (dB) | Early IACC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| −2.0 x, −2.75 y | +3.67 | +1.88 | −13.1 | −19.2 | −4.1 | −0.166 |
| −1.0 x, 1.0 y | +3.15 | +0.66 | −10.9 | −15.5 | −2.8 | −0.148 |
| 3.0 x, 1.75 y | +3.50 | +2.43 | −12.5 | −17.6 | −3.3 | −0.065 |

| Source | T30 (s) | EDT (s) | C50 (dB) | C80 (dB) | DRR (dB) | Early IACC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| LS01 | +3.57 | +0.89 | −11.4 | −15.0 | −3.6 | −0.071 |
| LS02 | +3.61 | +0.63 | −10.2 | −15.9 | −2.4 | −0.166 |
| LS03 | +3.36 | +2.84 | −13.6 | −19.6 | −3.7 | −0.065 |
| LS04 | +3.49 | +1.86 | −12.4 | −17.0 | −2.8 | −0.138 |
| LS05 | +3.85 | +1.07 | −11.9 | −17.2 | −3.4 | −0.146 |

![Median simulated-minus-measured differences by listener position and by source.](../media/position-source-differences.png)

*Figure 4. Median difference, simulated minus measured, for each listener position and each source. Blue bars are positions. Brown bars are sources LS01–LS05. The values are the table above.*

The decay is longer, and C50, C80, and DRR are lower, at every position and every source. The largest T30, C50, C80, and DRR gaps are at −2.0 x, −2.75 y. The EDT gap is largest at 3.0 x, 1.75 y, +2.43 s. Among the sources, LS05 has the longest T30 difference (+3.85 s), on the 17 pairs with a T30. LS03 has the longest EDT difference (+2.84 s) and the largest C80 drop (−19.6 dB). Early IACC is lower in every group. The smallest of those IACC gaps are at 3.0 x, 1.75 y and at LS03, both −0.065.

## Listening test

The perceptual question in the draft is whether a simulated response is plausible: whether a listener accepts it as part of the real room, even when the waveform is not a physical copy of a measured response (Neidhardt et al., 2022). The test that was run is a MUSHRA-style rating of that plausibility. Listeners scored several stimuli against a known reference on a continuous 0–100 scale (ITU-R BS.1534-3, 2015). The reference is the full-band measured response, and the same full-band measurement is also the hidden reference. The other three conditions are the full-band simulation (SIM_ORIG), the measured response low-passed at 4 kHz (MEAS_LP), and the simulation low-passed at 4 kHz (SIM_LP). This run did not include the 3.5 kHz and 7 kHz anchors the recommendation describes.

Twenty listeners remain. Participants 1 and 8 were removed by Hassan because the data were bad. They were not imputed. Scores are reported under the CSV file name. The file `mushra_participant-5.csv` is labeled “Participant 6” in the email field. That label is not used as the listener id. Each listener’s score is the mean of all 45 trials: three rounds, three positions, and five sources. All three rounds stay in the result. A listener mean from round 1 alone would not change the order of the four conditions.

The 20 listeners are identified by CSV file name. Gender is female for 6 and male for 14. None chose other. The female files are `mushra_participant-2.csv`, `mushra_participant-5.csv`, `mushra_participant-13.csv`, `mushra_participant-15.csv`, `mushra_participant-18.csv`, and `mushra_participant-20.csv`. None of the 20 reported being an expert listener in spatial audio. Six had already taken part in a listening test about spatial attributes: `mushra_participant-3.csv`, `mushra_participant-6.csv`, `mushra_participant-12.csv`, `mushra_participant-13.csv`, `mushra_participant-16.csv`, and `mushra_participant-22.csv`. Two reported a professional-audio background: `mushra_participant-4.csv` and `mushra_participant-13.csv`. None reported a hearing problem. One, `mushra_participant-14.csv`, reported ear congestion or a cold. These counts are the questionnaire answers. They do not change the rating means or the tests.

| Condition | What it is | Mean | SD | 95% CI |
| --- | --- | ---: | ---: | --- |
| reference | Full-band measured, hidden reference | 99.3 | 0.9 | 98.9–99.7 |
| SIM_ORIG | Full-band simulation | 74.2 | 6.8 | 71.0–77.4 |
| MEAS_LP | Measured, 4 kHz low-pass | 50.8 | 14.2 | 44.1–57.5 |
| SIM_LP | Simulation, 4 kHz low-pass | 42.0 | 10.6 | 37.0–46.9 |

The interval is a 95% t interval on the 20 listener means (19 degrees of freedom). Figure 5 shows those four means with the intervals.

![Four listening-test means with 95% confidence intervals.](../media/listening-means.png)

*Figure 5. Mean plausibility rating of 20 listeners. Each listener’s score averages 45 trials. The bars are the means; the intervals are the 95% t intervals from the listening-results note.*

The hidden reference sits at 99.3, with a confidence interval from 98.9 to 99.7. Listeners found the full-band measurement and used the top of the scale for it.

The four condition means differ: a Friedman test gives χ²(3) = 56.94, p = 2.6×10⁻¹². The paired differences are skewed (Shapiro-Wilk p < 0.01 on every contrast), so each contrast is a two-sided Wilcoxon signed-rank test. The four plausibility contrasts below were Holm-adjusted together. Each confidence interval on a difference is a 10,000-draw bootstrap of the mean of the 20 paired differences.

| Contrast | Mean difference | 95% CI | Listeners | Wilcoxon p | Holm p |
| --- | ---: | --- | --- | ---: | ---: |
| SIM_ORIG − reference | −25.1 | −28.1 to −22.6 | 20 of 20 lower | 8.8×10⁻⁵ | 1.8×10⁻⁴ |
| SIM_LP − reference | −57.3 | −61.6 to −52.2 | 20 of 20 lower | 1.9×10⁻⁶ | 7.6×10⁻⁶ |
| SIM_ORIG − MEAS_LP | +23.4 | +15.4 to +30.7 | 17 of 20 higher | 1.0×10⁻⁴ | 1.8×10⁻⁴ |
| SIM_LP − MEAS_LP | −8.8 | −12.2 to −5.9 | 20 of 20 lower | 1.9×10⁻⁶ | 7.6×10⁻⁶ |

Neither simulation is rated as plausible as the full-band reference. SIM_ORIG sits 25.1 points below it, and every listener rated it lower. SIM_LP sits 57.3 points below it, and every listener rated it lower. On the question the test was built to answer — is the simulation accepted at the level of the real room — both simulations fall short of the full-band measurement. The full-band simulation is the closer of the two, and it is still a clear step down the scale.

Against the 4 kHz measurement the two simulations go opposite ways. SIM_ORIG is 23.4 points higher than MEAS_LP (17 of 20 listeners). SIM_LP is 8.8 points lower than MEAS_LP (20 of 20 listeners). MEAS_LP itself is about 48 points below the full-band reference (Wilcoxon p = 1.9×10⁻⁶). That contrast is context. It was not part of the Holm family. The low-pass measurement is a lower bar than the reference. Only the full-band simulation clears that lower bar. Low-pass filtering the simulation does not close the gap to the real room; SIM_LP is the lowest of the four means.

## What the two results say together

The mono comparison and the ratings point the same way. The simulation has a longer decay (T30 +3.50 s, EDT +1.88 s), lower clarity (C50 −12.4 dB, C80 −17.4 dB, D50 −0.31), a lower direct-to-reverberant ratio (−3.4 dB), a spectral-shape difference of 14.2 dB, and an early-curve difference of 7.0 dB. Listeners then rated that full-band simulation 25 points below the full-band measurement, and the low-passed simulation 57 points below it. The draft’s reason for running both analyses is that a physical difference and a heard difference are separate questions (Neidhardt et al., 2022). Here the physical differences are large on the measures ISO 3382-1 ties to reverberance and clarity, and the ratings are lower as well.

These notes do not pair each impulse response with a trial, so this chapter does not report a correlation between a metric and a rating. At 500 Hz and at 1 kHz the simulated octave-band T30 is shorter than the measured one, on every pair, so “the simulation is longer” is a broadband statement. It is not the statement of those two octaves. At 250 Hz the simulation is only a little longer. Bass ratio stays out of this reading while the 125 Hz fits remain provisional. The binaural pairs are a separate set of 15. Early IACC is lower in the simulation (median difference −0.138), and two direct-sound ITDs at −1.0 x, 1.0 y change sign. G50 is omitted because the responses were not calibrated. G is omitted for the same reason. LEF is omitted because there is no lateral channel.

The listening means sit on the same side as those gaps. This chapter does not fit another model to them. Listeners rated the full-band simulation at 74.2 and the full-band reference at 99.3. The simulation in that comparison is the one with the longer decay, the lower clarity, the lower direct-to-reverberant ratio, the lower early IACC, the 14.2 dB spectral difference, the −9.1 ms onset offset, the waveform error of 1.39, and the early energy curve that is still near −19.3 dB when the measured curve is near −29.8 dB. The position and source medians keep that sign at every listener position and at each of LS01–LS05.

## Sources named in the draft

Begault, D. R. (2000). As cited for the early window, the precedence effect, and the perceptual weight of spectral differences.

Blauert, J. (1997). As cited for ITD, ILD, IACC, and lateral energy.

ISO 3382-1 (2009). As cited for EDT, T30, C50, C80, D50, strength, DRR, IACC, and the 50–80 ms early window. Schröder backward integration is the decay curve used in the draft’s Figure 1.2.

ITU-R BS.1534-3 (2015). As cited for the MUSHRA rating of several stimuli against a hidden reference on a 0–100 scale.

Kuttruff, H. (2016). As cited with the temporal-decay metrics.

Neidhardt, A., et al. (2022). As cited for plausibility: acceptance as part of the real room when the sound field is not a physical copy.

Vorländer, M. (2020). As cited for the perceptual weight of spectral differences.

Zahorik, P. (2002). As cited for DRR and distance.

Zieliński, S. (2015). As cited in the draft’s MUSHRA note for the 0–100 scale and the 3.5 kHz and 7 kHz anchors. Those anchors were not part of this run.
