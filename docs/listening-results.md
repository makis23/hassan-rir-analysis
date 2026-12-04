---
cursor:
  subagentId: "bc-4056a0e9-51ee-5e91-b5ac-eeaff525990a"
---

# Listening results

Plausibility ratings only. No chapter. Participants 1 and 8 are absent and were not imputed. All three rounds stay in the means.

Scores are tied to the CSV file name. `mushra_participant-5.csv` is labeled “Participant 6” in the email field. That label is not used as the listener id.

The 20 listeners are identified by CSV file name. Gender is female for 6 and male for 14. None chose other. The female files are `mushra_participant-2.csv`, `mushra_participant-5.csv`, `mushra_participant-13.csv`, `mushra_participant-15.csv`, `mushra_participant-18.csv`, and `mushra_participant-20.csv`. None of the 20 reported being an expert listener in spatial audio. Six had already taken part in a listening test about spatial attributes: `mushra_participant-3.csv`, `mushra_participant-6.csv`, `mushra_participant-12.csv`, `mushra_participant-13.csv`, `mushra_participant-16.csv`, and `mushra_participant-22.csv`. Two reported a professional-audio background: `mushra_participant-4.csv` and `mushra_participant-13.csv`. None reported a hearing problem. One, `mushra_participant-14.csv`, reported ear congestion or a cold. These counts are the questionnaire answers. They do not change the rating means or the tests.

Script: `C:\Users\User\Documents\hassan-rir-analysis\analysis\listening_stats.py`  
Listener means: `C:\Users\User\Documents\hassan-rir-analysis\analysis\listening_participant_means.csv`  
Tests: `C:\Users\User\Documents\hassan-rir-analysis\analysis\listening_tests.csv`

## Means

Each number is the mean of 20 listeners. A listener’s score is the mean of 45 trials (3 rounds × 3 positions × 5 sources). The interval is a 95% t interval on those 20 means.

| Condition | What it is | Mean | SD | 95% CI |
| --- | --- | ---: | ---: | --- |
| reference | Full-band measured, hidden reference | 99.3 | 0.9 | 98.9–99.7 |
| SIM_ORIG | Full-band simulation | 74.2 | 6.8 | 71.0–77.4 |
| MEAS_LP | Measured, 4 kHz low-pass | 50.8 | 14.2 | 44.1–57.5 |
| SIM_LP | Simulation, 4 kHz low-pass | 42.0 | 10.6 | 37.0–46.9 |

Round means stay in that same order (reference about 99, SIM_ORIG about 74, MEAS_LP about 50, SIM_LP about 42). Keeping round 1 does not change the result.

## Plausibility

The comparison is paired on the 20 listener means. Differences are skewed (Shapiro-Wilk p < 0.01 on every contrast), so the test is a two-sided Wilcoxon signed-rank test. A Friedman test on the four conditions is the omnibus: χ²(3) = 56.94, p = 2.6×10⁻¹². The four plausibility contrasts are Holm-adjusted together. The interval on each difference is a 10,000-draw bootstrap of the mean of the 20 paired differences.

| Contrast | Mean difference | 95% CI | Listeners | Wilcoxon p | Holm p |
| --- | ---: | --- | --- | ---: | ---: |
| SIM_ORIG − reference | −25.1 | −28.1 to −22.6 | 20 of 20 lower | 8.8×10⁻⁵ | 1.8×10⁻⁴ |
| SIM_LP − reference | −57.3 | −61.6 to −52.2 | 20 of 20 lower | 1.9×10⁻⁶ | 7.6×10⁻⁶ |
| SIM_ORIG − MEAS_LP | +23.4 | +15.4 to +30.7 | 17 of 20 higher | 1.0×10⁻⁴ | 1.8×10⁻⁴ |
| SIM_LP − MEAS_LP | −8.8 | −12.2 to −5.9 | 20 of 20 lower | 1.9×10⁻⁶ | 7.6×10⁻⁶ |

Neither simulation is rated as plausible as the full-band reference. SIM_ORIG sits about 25 points below it, and SIM_LP about 57 points below it.

Against the 4 kHz measurement, the two simulations go opposite ways. SIM_ORIG is rated higher than MEAS_LP, by about 23 points. SIM_LP is rated lower than MEAS_LP, by about 9 points. MEAS_LP itself is about 48 points below the full-band reference (Wilcoxon p = 1.9×10⁻⁶, not in the Holm family). The low-pass measurement is a lower bar than the reference, and only the full-band simulation clears that lower bar.
