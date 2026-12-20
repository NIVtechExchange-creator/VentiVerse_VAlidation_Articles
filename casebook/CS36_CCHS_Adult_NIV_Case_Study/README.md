# Nocturnal NIV in Adult CCHS

### 28-year-old, 70 kg female


## The patient

The patient is 28 and weighs 70 kg. She was slow to resume breathing after an anesthetic, and genetic testing found a PHOX2B 20/27 expansion: late-onset congenital central hypoventilation syndrome. Awake, her gases are normal: pH 7.38, PaCO₂ 41 mmHg, PaO₂ 92 mmHg. Asleep and unsupported, her transcutaneous CO₂ reaches about 60 mmHg with SpO₂ in the 80s, and she does not wake. The case asks for nocturnal NIV that keeps her PaCO₂ between 35 and 45 mmHg and her SaO₂ at 95% or more.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 explains the defect: the central CO₂ sensor fails, so sleep removes the drive that wakefulness supplies. Her lungs, airway and muscles are normal. She needs ventilation during sleep, not an open airway and not oxygen.

## The disease

Congenital central hypoventilation syndrome (CCHS) is a disorder of the autonomic nervous system in which automatic (metabolic) control of breathing fails. Patients hypoventilate during sleep, and in the more severe forms also when awake, without primary lung, chest-wall, muscle or cardiac disease. More than 90% carry a polyalanine repeat expansion in PHOX2B; milder genotypes can present late, even in adulthood.

PHOX2B is required for the development of the retrotrapezoid nucleus, the main central CO₂ sensor. Rhythm generation is preserved, and so are the lungs, airways and respiratory muscles. What is missing is the response to CO₂: the ventilator must supply the breaths that the brainstem does not ask for.

*From Chapter 24 (Congenital Central Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

She came to the clinic on CPAP 8, started by a sleep laboratory for "sleep-disordered breathing". In the simulation the night on CPAP 8 looked like an untreated night. Her sleep PaCO₂ averaged 57.9 mmHg and peaked at 74 mmHg, the mean sleep SaO₂ was 90.9% and the nadir 75%. CPAP gave her an open airway, which she already had.

### Attempt A: oxygen alone

The overnight oximetry was the most visible abnormality, so oxygen at 28% was tried. The mean sleep SaO₂ rose to 97.5% and the nadir to 94.5%. The sleep PaCO₂ did not move: it averaged 58.0 mmHg and peaked at 74 mmHg, as on CPAP 8. The oximeter now looked normal while her ventilation was as poor as before.

### Attempt B: pressure support without a backup rate

The next step was bilevel, but in spontaneous mode, PSV 10/5, on the reasoning that her awake breathing is normal. In this preset her drive during sleep is reduced, not absent, so she still triggered 82% of breaths. The sleep PaCO₂ averaged 42.2 mmHg, inside the target, but peaked at 50 mmHg. The result depended entirely on her own drive, which is the thing CCHS takes away.

### Attempt C: plenty of pressure

To be sure, the team set S/T 15/5 with a backup of 14. Every breath was a backup breath, 659 mL. The sleep PaCO₂ fell to 22.6 mmHg, pH 7.66. Over-ventilation is not a safe margin in CCHS: it removes any CO₂ stimulus and leaves her alkalemic.

### Final: S/T 11/5, backup 14

A pressure support of 6 with a backup rate of 14 gave breaths of 422 mL. She triggered 2% of breaths and the backup supplied the rest. The sleep PaCO₂ averaged 39.6 mmHg with a peak of 46 mmHg, the mean sleep SaO₂ was 96.6% and the nadir 95.9%. A check one step lower, S/T 10/5, gave 45.2 mmHg: above the target. The window between under- and over-ventilation was about 2 cmH₂O of pressure support.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: CPAP 8 and at Final: S/T 11/5, backup 14: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate, pH and the percentage of triggered breaths are means from hour 1 to hour 6.

| Setting | VT (mL) | Rate (/min) | Triggered (%) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | SaO₂ nadir (%) |
|---|---|---|---|---|---|---|---|
| Found: CPAP 8 | 312 | 16.8 | 100 | 57.9 / 73.6 | 7.24 | 90.9 | 74.7 |
| A: oxygen, FiO₂ 0.28 | 314 | 14.4 | 100 | 58.0 / 73.8 | 7.22 | 97.5 | 94.5 |
| B: PSV 10/5, no backup | 435 | 12.7 | 82 | 42.2 / 50.0 | 7.36 | 96.5 | 94.7 |
| C: S/T 15/5, backup 14 | 659 | 14.0 | 0 | 22.6 / 24.2 | 7.66 | 99.2 | 99.0 |
| Final: S/T 11/5, backup 14 | 422 | 14.0 | 2 | 39.6 / 45.8 | 7.40 | 96.6 | 95.9 |
| Check: S/T 10/5, backup 14 | 377 | 14.5 | 39 | 45.2 / 53.3 | 7.34 | 96.0 | 93.3 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 8; A = oxygen, FiO₂ 0.28; B = PSV 10/5, no backup; C = S/T 15/5, backup 14; Final = S/T 11/5, backup 14; Check = S/T 10/5, backup 14. VentiVerse simulation output.*

## How this compares with real patients

The 2020 European guidelines describe CCHS management as lifelong ventilatory support with close follow-up [1], and the case's targets of PCO₂ 35–45 mmHg and SpO₂ of 95% or more come from them. The ATS clinical policy statement sets out the genetic basis, diagnosis and management of CCHS [2]. In the simulation, a modest pressure support with a backup rate met these targets, and both CPAP and oxygen failed, which is the pattern the guidelines' emphasis on ventilation implies.

## Ventilation strategy: key takeaways

- CCHS is a failure of drive. Treat it with ventilation during sleep, not with CPAP or oxygen.
- Oxygen raises the saturation and leaves the CO₂ untreated in a patient who cannot respond to it.
- Do not rely on her own triggering at night; set a backup rate.
- Over-ventilation is not a safety margin: aim for 35–45 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over single 6-hour nights. The preset keeps some drive during sleep, so the spontaneous mode worked better than it would in a patient with no drive at all. Mask leak, arousals from the ventilator and autonomic features of CCHS were not modeled.

## References

1. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
2. Weese-Mayer DE, Berry-Kravis EM, Ceccherini I, Keens TG, Loghmanee DA, Trang H. An official ATS clinical policy statement: congenital central hypoventilation syndrome: genetic basis, diagnosis, and management. *American Journal of Respiratory and Critical Care Medicine*. 2010;181(6):626–644. doi:10.1164/rccm.200807-1069ST
