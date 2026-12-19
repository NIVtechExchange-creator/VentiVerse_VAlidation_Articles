# Case 36. Ms C.: nocturnal NIV in adult CCHS

*A VentiVerse skill-practice case study. Companion to Chapter 24 (Congenital central hypoventilation syndrome) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

Ms C. is 28 and weighs 70 kg. She was slow to resume breathing after an anesthetic, and genetic testing found a PHOX2B 20/27 expansion: late-onset congenital central hypoventilation syndrome. Awake, her gases are normal: pH 7.38, PaCO₂ 42 mmHg, PaO₂ 90 mmHg. Asleep and unsupported, her transcutaneous CO₂ reaches about 60 mmHg with SpO₂ in the 80s, and she does not wake. The case asks for nocturnal NIV that keeps her PaCO₂ between 35 and 45 mmHg and her SaO₂ at 95% or more.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 explains the defect: the central CO₂ sensor fails, so sleep removes the drive that wakefulness supplies. Her lungs, airway and muscles are normal. She needs ventilation during sleep, not an open airway and not oxygen.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

She came to the clinic on CPAP 8, started by a sleep laboratory for "sleep-disordered breathing". In the simulation the night on CPAP 8 looked like an untreated night. Her sleep PaCO₂ averaged 59.6 mmHg and peaked at 75 mmHg, the mean sleep SaO₂ was 89.5% and the nadir 72%. CPAP gave her an open airway, which she already had.

### Attempt A: oxygen alone

The overnight oximetry was the most visible abnormality, so oxygen at 28% was tried. The mean sleep SaO₂ rose to 94% and the nadir to 89%. The sleep PaCO₂ rose to 74.8 mmHg and peaked at 87 mmHg, and by the next morning her awake PaCO₂ was 53.5 mmHg. The oximeter improved while her ventilation got worse.

### Attempt B: pressure support without a backup rate

The next step was bilevel, but in spontaneous mode, PSV 10/5, on the reasoning that her awake breathing is normal. In this preset her drive during sleep is reduced, not absent, so she still triggered 90% of breaths. The sleep PaCO₂ averaged 45.2 mmHg, just above the target, and peaked at 51 mmHg. The result depended entirely on her own drive, which is the thing CCHS takes away.

### Attempt C: plenty of pressure

To be sure, the team set S/T 15/5 with a backup of 14. Every breath was a backup breath, 669 mL. The sleep PaCO₂ fell to 22.9 mmHg, pH 7.63. Over-ventilation is not a safe margin in CCHS: it removes any CO₂ stimulus and leaves her alkalemic.

### Final: S/T 11/5, backup 14

A pressure support of 6 with a backup rate of 14 gave breaths of 422 mL. She triggered about a fifth of breaths and the backup supplied the rest. The sleep PaCO₂ averaged 42.8 mmHg with a peak of 49 mmHg, the mean sleep SaO₂ was 96.5% and the nadir 94.7%. A check one step lower, S/T 10/5, gave 47.4 mmHg: above the target. The window between under- and over-ventilation was about 2 cmH₂O of pressure support.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback on CPAP 8 and on the final setting. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate, pH and the percentage of triggered breaths are means from hour 1 to hour 6.

| Setting | VT (mL) | Rate (/min) | Triggered (%) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | SaO₂ nadir (%) |
|---|---|---|---|---|---|---|---|
| Found: CPAP 8 | 317 | 16.6 | 100 | 59.6 / 75.1 | 7.23 | 89.5 | 71.8 |
| A: oxygen, FiO₂ 0.28 | 457 | 15.2 | 100 | 74.8 / 86.9 | 7.14 | 94.0 | 89.1 |
| B: PSV 10/5, no backup | 447 | 13.1 | 90 | 45.2 / 51.4 | 7.34 | 95.9 | 94.1 |
| C: S/T 15/5, backup 14 | 669 | 14.0 | 0 | 22.9 / 26.2 | 7.63 | 99.1 | 98.8 |
| Final: S/T 11/5, backup 14 | 422 | 14.3 | 21 | 42.8 / 49.4 | 7.36 | 96.5 | 94.7 |
| Check: S/T 10/5, backup 14 | 396 | 14.6 | 43 | 47.4 / 55.6 | 7.32 | 95.3 | 92.2 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, tidal volume and rate through the night for five of the runs, as 15-breath moving averages. The shaded area is the sleep period. VentiVerse simulation output.*

## How this compares with real patients

The 2020 European guidelines describe CCHS management as lifelong ventilatory support with close follow-up [1], and the case's targets of PCO₂ 35–45 mmHg and SpO₂ of 95% or more come from them. The ATS clinical policy statement sets out the genetic basis, diagnosis and management of CCHS [2]. In the simulation, a modest pressure support with a backup rate met these targets, and both CPAP and oxygen failed, which is the pattern the guidelines' emphasis on ventilation implies.

## Teaching points

- CCHS is a failure of drive. Treat it with ventilation during sleep, not with CPAP or oxygen.
- Oxygen raises the saturation and the CO₂ in a patient who cannot respond to it.
- Do not rely on her own triggering at night; set a backup rate.
- Over-ventilation is not a safety margin: aim for 35–45 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over single 6-hour nights. The preset keeps some drive during sleep, so the spontaneous mode worked better than it would in a patient with no drive at all. Mask leak, arousals from the ventilator and autonomic features of CCHS were not modeled.

## References

1. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
2. Weese-Mayer DE, Berry-Kravis EM, Ceccherini I, Keens TG, Loghmanee DA, Trang H. An official ATS clinical policy statement: congenital central hypoventilation syndrome: genetic basis, diagnosis, and management. *American Journal of Respiratory and Critical Care Medicine*. 2010;181(6):626–644. doi:10.1164/rccm.200807-1069ST
