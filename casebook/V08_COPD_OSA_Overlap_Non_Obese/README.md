# COPD–OSA Overlap in a Non-Obese Man

### A single published patient (Matsuura et al., 2008)

## The published patient

Matsuura and colleagues described a 52-year-old man, a heavy smoker with a body-mass index of 25 kg/m², whose COPD (FEV₁% 59%, hyperlucent lungs) came with severe obstructive sleep apnoea: an apnoea–hypopnoea index of 70 per hour, worst in REM sleep. He was not obese; he had a small jaw and a narrow upper airway. Awake, his PaO₂ was 62 Torr and PaCO₂ 47 Torr, and his mean pulmonary artery pressure was 27 mmHg [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

The overlap syndrome is the combination of COPD and obstructive sleep apnea. COPD is a disease of the lungs: small-airway narrowing, mucus and emphysema raise airway resistance and create poorly ventilated lung units, so the patient is hypoxemic and, in more severe disease, hypercapnic while awake. OSA is a disease of the pharynx: during sleep the muscles that hold the pharynx open lose tone, and the airway narrows or closes until an arousal reopens it.

In COPD, ventilation falls during sleep, most in REM. Because the patient starts on the steep part of the oxyhemoglobin dissociation curve, the same fall in ventilation produces a much larger fall in SaO₂; these REM desaturations are hypoventilation, not apneas. Patients with both conditions have more sleep disruption and more desaturation than patients with either alone.

*From Chapter 27 (COPD–Obstructive Sleep Apnea Overlap).*

<div style="page-break-before:always"></div>

## From the paper to the model

He was entered on the COPD–OSA overlap preset as a 52-year-old man, 170 cm and 70 kg (BMI 24). His bicarbonate was not published and was set to 27 mEq/L. The model's pharynx has a critical closing pressure (Pcrit): the more positive it is, the more easily the airway collapses in sleep. The preset value is −5.1 cmH₂O. The paper gives no measurement of his airway, so nights B and C raise Pcrit to −4 and −3 cmH₂O to stand for his small jaw. Because Pcrit was chosen to bracket his AHI, the AHI is a calibration target here, not an independent test. Night D puts CPAP 8 on airway C; the pressure is an assumption, not his treatment.

![Settings](fig_settings.png)

*Figure 2. The nights simulated. Each lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

Awake, every night is the same: PaCO₂ 45.5 mmHg and PaO₂ 74 mmHg; he had 47 and 62 Torr.

With the preset airway (night A), the AHI is 30.3 per hour, 62.6 in REM. Narrowing the airway raises it to 58.1 at Pcrit −4 (night B) and 86.6 at −3 (night C). His 70 lies between B and C. In every night the REM index is the highest, as he was worst in REM.

On CPAP 8 (night D) the AHI falls to 0.3 per hour. The REM saturation stays at 89.2%, and 22% of sleep is spent below 90%: CPAP removes the obstruction but not the COPD.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at the start of each night: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on sleep PaCO₂ on CPAP.** Sleep PaCO₂ is higher on CPAP (51.3 mmHg) than without it (47.0 mmHg on night C). Untreated, the night is broken: 588 arousals, and 43% of the time after sleep onset is spent awake, breathing about 10 L/min. These awake breaths are left out of the sleep averages, but they wash out CO₂. On CPAP there are 4 arousals and 2% of the time is spent awake, so he sleeps, and the sleep hypoventilation of COPD appears, most in REM (54.6 mmHg).

## Published versus VentiVerse

![Published versus VentiVerse, awake](fig_compare.png)

*Figure 4. Awake values in hour 2 of nights A and C against his published values (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![AHI](fig_compare2.png)

*Figure 5. Apnoea–hypopnoea index for each night, whole night and REM, against his AHI of 70 per hour. VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | SaO₂ (%) | Lowest SaO₂ (%) | RR (/min) | VT (mL) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|
| A, awake | 45.5 | 74 | 94.1 | 93 | 17 | 362 | 0 |
| A, asleep | 50.6 | 61 | 87.8 | 65 | 20 | 272 | 64 |
| B, asleep | 48.2 | 55 | 85.1 | 51 | 19 | 250 | 86 |
| C, asleep | 47.0 | 51 | 82.9 | 54 | 19 | 214 | 94 |
| C, REM | 45.3 | 50 | 82.7 | 60 | 15 | 231 | 95 |
| D, asleep | 51.3 | 68 | 91.2 | 85 | 19 | 310 | 22 |
| D, REM | 54.6 | 65 | 89.2 | 85 | 21 | 266 | 82 |


**Table 2. Sleep-disordered breathing, scored from the breath log. VentiVerse simulation output.**

| Night | AHI (/h) | REM AHI | NREM AHI | ODI (/h) | Sleep time (h) |
|---|---|---|---|---|---|
| A | 30.3 | 62.6 | 23.0 | 28.3 | 4.6 |
| B | 58.1 | 119.1 | 43.6 | 41.2 | 3.9 |
| C | 86.6 | 125.8 | 82.8 | 38.4 | 3.4 |
| D | 0.3 | 1.4 | 0.0 | 0.2 | 5.9 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of nights A–D. VentiVerse simulation output.*

## What the validation shows

- **A narrow airway alone produces severe apnoea without obesity.** At his weight, raising Pcrit from −5.1 to between −4 and −3 cmH₂O brings the AHI to his 70 per hour, with REM worst, as published.
- **Awake, the model is less hypoxemic than he was.** PaO₂ is 74 against 62 Torr, with PaCO₂ close (45.5 against 47).
- **The model underestimates his pulmonary pressure.** Mean PAP is 15.4 mmHg against 27. The model reports an estimated mPAP but has no pulmonary vascular remodelling.
- **CPAP treats the apnoea, not the COPD.** The AHI falls to near zero, but REM desaturation and sleep hypercapnia remain.

## Limitations

Height, bicarbonate and the CPAP pressure were assumed. His airway collapsibility was not measured; Pcrit was varied to bracket his AHI, so the AHI match is a fit. The AHI is scored by the article script from the breath log, not by a sleep laboratory. The values are VentiVerse simulation output from deterministic patients.

## References

1. Matsuura Y, Ameku K, Numakura T, Shiomi T, Horie T, Ohta Y. [Overlap syndrome involving obstructive sleep apnea syndrome associated with chronic obstructive pulmonary disease]. *Nihon Kokyuki Gakkai Zasshi*. 2008;46(8):673–678. PMID 18788439
