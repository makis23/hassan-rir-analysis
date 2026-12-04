# Parameters for the measured and simulated comparison

This section defines the parameters used to compare the measured and simulated room responses, and the statistics used for the plausibility ratings. For each parameter it states what the parameter is, why it is used in this Auditory Augmented Reality comparison, and how it is obtained. Values, figures, and interpretation are reported in the analysis chapter.

The objective comparison has two parts. The mono part is 105 pairs from the empty-room HL00W set: three listener positions, five sources (LS01–LS05), and seven receivers. The three listener positions are coordinates, not metres: −2.0 x, −2.75 y; −1.0 x, 1.0 y; and 3.0 x, 1.75 y. Measured and simulated mono files are both compared at 48 kHz. The simulated files are the 48 kHz PCM export. Measured files are not resampled. Spectral comparisons stop at 24 kHz, the Nyquist frequency. The binaural part is 15 stereo pairs at the same three positions and the same five sources, kept at 48 kHz. In each stereo file, channel 1 is the left ear and channel 2 is the right ear. These stereo files are not the seven-receiver mono grid. A difference, where one is formed, is simulated minus measured. The mean is removed from each mono file, and from each ear of a stereo file, before the parameters are calculated.

## Time origin

For a mono response, the time origin is the −20 dB point on the rise to the absolute peak, searched at most 5 ms before that peak. Decay times, clarity, definition, the direct-sound window, onset error, and the alignment used for the spectral, waveform, and early-energy comparisons all start at this origin.

For a stereo response, each ear has its own origin, found in the same way. The shared origin is the earlier of the two, so the direct sound of both ears falls inside the analysis window.

## T30 and RT60

Reverberation time, RT60, is the time for the sound energy to fall by 60 dB. A measured impulse response rarely shows a clean 60 dB of decay, so ISO 3382-1 estimates the reverberation time from a shorter stretch of the energy decay curve (ISO 3382-1, 2009). T30 is that estimate. The decay curve is the Schröder backward integral of the squared impulse response, expressed in decibels relative to its value at the time origin. Integration stops where a 10 ms energy average falls to 10 dB above the median energy of the last 100 ms. T30 is a straight-line fit from −5 dB to −35 dB on that curve, extrapolated to −60 dB (ISO 3382-1, 2009). In this comparison RT60 is that T30 value.

Decay time is used because it describes the global reverberant character of the room. Preserving that character is treated as a prerequisite for basic plausibility (ISO 3382-1, 2009; Kuttruff, 2016). A decay that does not belong to the listener’s room is one of the cues that can keep a virtual source from being accepted as part of that room (Neidhardt et al., 2022).

## Early decay time

Early decay time, EDT, is the same kind of straight-line fit on the first 10 dB of the decay curve, from 0 dB to −10 dB, again extrapolated to a 60 dB decay (ISO 3382-1, 2009). EDT follows the start of the decay, which is the part listeners hear as reverberance (ISO 3382-1, 2009; Kuttruff, 2016). It is obtained alongside T30 so that the early slope is not inferred from the later slope. A late decay can match while the reverberance, which tracks the first 10 dB, does not.

## Clarity and definition

C50 compares early energy with late energy at a boundary 50 ms after the time origin and is the clarity index used for speech. C80 uses an 80 ms boundary and is the index used for music. D50, definition, is the early energy as a fraction of the total energy (ISO 3382-1, 2009). The early window is the stretch in which reflections still contribute to timbre, apparent source width, distance, and spatial impression, under the precedence effect, rather than being heard as separate echoes (Begault, 2000; ISO 3382-1, 2009). Clarity and definition are used because a simulation can match a reverberation time and still misplace the balance of early and late energy.

## Direct-to-reverberant ratio

The direct-to-reverberant ratio, DRR, is the energy in the direct sound divided by the energy in the rest of the response. In this comparison the direct sound is the first 2.5 ms from the time origin. DRR is a principal cue for distance. A ratio that does not belong to the real room can leave a virtual source sounding too near, too far, or disconnected from that room (ISO 3382-1, 2009; Zahorik, 2002). The ratio is formed inside each file. It is a within-file energy ratio, not a calibrated strength.

## Bass ratio

Bass ratio is (T125 + T250) / (T500 + T1000). Each term is an octave-band T30. The band is isolated with a sixth-order Butterworth filter, applied forward and back, between fc/√2 and fc√2, at centre frequencies of 125, 250, 500, and 1000 Hz. The ratio asks whether the low-frequency decay is longer than the mid-frequency decay, which is part of the global character of the room named in the methodology. The band decay times follow the T30 fit of ISO 3382-1 (2009). The ratio is provisional when the 125 Hz octave-band decay is not a single slope.

## Strength

Acoustic strength, G, is the level of the sound received from the source (ISO 3382-1, 2009). G50 is that strength taken on the early energy. G is omitted because the files were not calibrated. G50 is omitted because the files were not calibrated.

## Log-spectral difference

Log-spectral difference compares the shape of the two magnitude spectra after the time origins are aligned and the simulation is scaled to the measured root-mean-square level. It is the root-mean-square of the decibel difference from 20 Hz to 24 kHz, with a floor 80 dB below each spectrum’s own peak. The methodology uses it to catch spectral error that a single decay or clarity figure can miss. A shift of that kind can come from absorption, source directivity, or the receiver model, and a change in the spectrum can change timbre. How much of the difference a listener hears depends on the signal, the frequency range, the level, and the task (Begault, 2000; Vorländer, 2020).

## Onset error

Onset error is the difference between the measured and simulated time origins as those origins sit inside each file. The methodology uses it as a check on the arrival of the direct sound. In these files the value includes export padding, so it records where the direct sound sits in the file. It is not, by itself, a geometric path delay between loudspeaker and receiver.

## Waveform error

Waveform error is the sample-by-sample difference once the onsets are aligned and the simulation is scaled to the measured root-mean-square level. It is reported as a normalised root-mean-square error. The methodology includes it so that differences at sample level are visible even when a global room parameter looks acceptable. A large waveform error is a signal difference. Whether that difference is audible is a separate question, answered by the listening test rather than by the error itself.

## Early energy-time curve

The early energy-time curve is the response in 1 ms frames for the first 80 ms, with each curve in decibels relative to its own peak. The parameter is the root-mean-square difference between the measured curve and the simulated curve. The first 80 ms carries the direct sound and the early reflections. Those arrivals shape timbre, distance, and spatial impression, and the precedence effect binds them to the first wavefront rather than letting them be heard as separate echoes (Begault, 2000; ISO 3382-1, 2009). The energy-time curve is the display of that structure (Blauert, 1997; ISO 3382-1, 2009).

## Early interaural cross-correlation

Interaural cross-correlation, IACC, is the similarity of the signals at the two ears. It is tied to spaciousness and apparent source width (Blauert, 1997; ISO 3382-1, 2009). Early IACC is taken on the first 80 ms from the shared stereo origin. It is the maximum absolute value of the normalised cross-correlation for lags from −1 ms to +1 ms (ISO 3382-1, 2009). The energy in the denominator stays inside that 80 ms window. Samples that the lag would read outside the file contribute nothing. Early IACC is computed only on the 15 stereo pairs.

## Direct-sound interaural time difference

Interaural time difference, ITD, is the arrival-time difference between the ears and is a cue for azimuth (Blauert, 1997). It is obtained from the direct sound, the first 2.5 ms from the shared origin. ITD is the lag of the maximum of the normalised cross-correlation on that window, searched from −1 ms to +1 ms and refined by a parabola about the peak sample. A positive value means the right channel is later. The methodology uses this direct-sound timing because, under the precedence effect, the first arrival sets the perceived direction (Blauert, 1997).

## Direct-sound interaural level difference

Interaural level difference, ILD, is the level difference between the ears and is the other azimuth cue used here (Blauert, 1997). It is ten times the base-10 logarithm of right-ear energy over left-ear energy, on the same 2.5 ms direct window. A positive value means the right channel is louder. ILD is limited to the direct sound so that later reflections do not enter the azimuth cue carried by the first arrival.

## Lateral energy fraction

Lateral energy fraction is the fraction of early energy that arrives from the side. It is tied to spatial impression and listener envelopment (Blauert, 1997; ISO 3382-1, 2009). Lateral energy fraction is omitted because there is no lateral channel.

## Plausibility ratings

Plausibility, as used in this thesis, means that a listener accepts the rendered sound as part of the real acoustic environment even when the sound field is not a physical copy of a measured response (Neidhardt et al., 2022). The listening test is a MUSHRA-style rating of that judgment. Listeners score several stimuli against a known reference on a continuous scale from 0 to 100 (ITU-R BS.1534-3, 2015; Zieliński, 2015). The reference is the full-band measured response, and the same full-band measurement is the hidden reference. The other three conditions are the full-band simulation, the measured response low-passed at 4 kHz, and the simulation low-passed at 4 kHz. The 3.5 kHz and 7 kHz anchors described for the MUSHRA scale were not part of this test (Zieliński, 2015).

The rated files are the rendered plausibility stimuli, one file for each listener position and source. They are not the seven mono receivers. Each listener’s score is the mean of 45 trials, covering three rounds, three positions, and five sources. All three rounds are kept. Participants 1 and 8 were removed before the analysis and were not imputed. Scores are identified by the results file name. The file named participant 5 carries the label Participant 6, and the file name is the listener identity used in the analysis. The 20 listeners are identified by CSV file name. Gender is female for 6 and male for 14. None chose other. The female files are `mushra_participant-2.csv`, `mushra_participant-5.csv`, `mushra_participant-13.csv`, `mushra_participant-15.csv`, `mushra_participant-18.csv`, and `mushra_participant-20.csv`. None of the 20 reported being an expert listener in spatial audio. Six had already taken part in a listening test about spatial attributes: `mushra_participant-3.csv`, `mushra_participant-6.csv`, `mushra_participant-12.csv`, `mushra_participant-13.csv`, `mushra_participant-16.csv`, and `mushra_participant-22.csv`. Two reported a professional-audio background: `mushra_participant-4.csv` and `mushra_participant-13.csv`. None reported a hearing problem. One, `mushra_participant-14.csv`, reported ear congestion or a cold. These counts are the questionnaire answers. They do not change the rating means or the tests.

The four condition means are compared with a Friedman test. Paired differences of the listener means are examined with a Shapiro–Wilk test and then compared with a two-sided Wilcoxon signed-rank test. The four plausibility contrasts are adjusted together with the Holm procedure. A 95% t interval is placed on the listener means. The interval on each paired difference is a bootstrap of the mean of those paired differences. The outcomes of these procedures are reported with the ratings in the analysis chapter.
