# Case 39. An infant with CCHS on tracheostomy ventilation

*A VentiVerse skill-practice case study. Companion to Chapter 24 (Congenital central hypoventilation syndrome) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

A 9-month-old weighing 8 kg has CCHS and has been ventilated during sleep through a tracheostomy since the neonatal period. The settings are PC 10 above PEEP 5, rate 25 and Ti 0.6 s. Awake on these settings the gases are acceptable: pH 7.35, PaCO₂ 44 mmHg. Overnight, SpO₂ dips into the 80s and the CO₂ is rising. The case asks for settings that bring the sleep PaCO₂ into 35–45 mmHg with SaO₂ of 95% or more.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 notes that infants with severe CCHS are ventilated through a tracheostomy. An infant doubles in weight over the first months, and a pressure chosen for a newborn no longer gives an adequate breath.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

On the old settings the simulated night gave breaths of 51 mL (6.4 mL/kg) and a sleep PaCO₂ of 67.0 mmHg, peaking at 76 mmHg. The mean sleep SaO₂ was 83%, below 90% for 98% of the night.

### Attempt A: oxygen for the dips

The home nurse's report was about desaturation, so oxygen at 30% was added. The mean sleep SaO₂ rose to 96.8% with no time below 90%. The sleep PaCO₂ rose slightly to 68.2 mmHg and its peak to 79 mmHg. The oximeter was now normal and the infant was not.

### Attempt B: pressure and rate together

PC was raised to 14 and, because infants breathe fast, the rate to 30. The sleep PaCO₂ fell only to 60.7 mmHg. The breaths were 52 mL, no larger than on PC 10. The extra pressure did not produce a bigger breath at the faster rate.

### Attempts C and D: pressure alone

With the rate back at 25, PC 14 gave breaths of 58 mL and a sleep PaCO₂ of 53.8 mmHg. PC 16 gave 64 mL and 47.2 mmHg, still above the target.

### Final: PC 17, rate 25

PC 17 gave breaths of 66 mL (8.3 mL/kg). The sleep PaCO₂ averaged 43.8 mmHg with a peak of 50 mmHg, and the mean sleep SaO₂ was 96.2%. A check that tried the rate instead of the last 1 cmH₂O, PC 16 at rate 28, gave 51.0 mmHg: worse than PC 16 at rate 25.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback on the old and the final settings. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate and pH are means from hour 1 to hour 6. VT per kg uses 8 kg.

| Setting | VT (mL) | VT (mL/kg) | Rate (/min) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|---|
| Found: PC 10, rate 25 | 51 | 6.4 | 31.0 | 67.0 / 76.0 | 7.19 | 82.9 | 98 |
| A: PC 10, rate 25, FiO₂ 0.30 | 53 | 6.6 | 28.7 | 68.2 / 79.3 | 7.18 | 96.8 | 0 |
| B: PC 14, rate 30 | 52 | 6.5 | 31.4 | 60.7 / 69.0 | 7.22 | 88.6 | 67 |
| C: PC 14, rate 25 | 58 | 7.3 | 28.1 | 53.8 / 61.3 | 7.27 | 92.8 | 6 |
| D: PC 16, rate 25 | 64 | 8.0 | 27.1 | 47.2 / 53.4 | 7.32 | 95.3 | 0 |
| Final: PC 17, rate 25 | 66 | 8.3 | 26.8 | 43.8 / 50.0 | 7.35 | 96.2 | 0 |
| Check: PC 16, rate 28 | 59 | 7.4 | 29.1 | 51.0 / 59.5 | 7.29 | 94.0 | 0 |

The infant triggered many breaths above the set rate in every run, so the measured rate is higher than the set rate on the lower pressures.

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, tidal volume and rate through the night for five of the runs, as 15-breath moving averages. The shaded area is the sleep period. VentiVerse simulation output.*

## How this compares with real patients

The guideline target is PCO₂ 35–45 mmHg and SpO₂ of 95% or more [1]. Children with CCHS on assisted ventilation in the study by Dudoignon et al. had a nighttime PCO₂ of 33.2 mmHg (interquartile range 28.9–42.1) at a median age of 7.9 years [2]. No infant-specific published gas values were found for comparison, so the simulation is checked against the target only.

## Teaching points

- Oxygen corrects the saturation of a hypoventilating infant and hides the CO₂.
- As an infant grows, the same pressure gives a smaller breath per kilogram; increase the pressure.
- A faster rate with a short Ti can add cycles without adding alveolar ventilation.
- Change one setting at a time and recheck the CO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic infant over single 6-hour nights. The preset keeps some drive during sleep, so the infant triggered breaths above the set rate. The tracheostomy has no cuff leak in the model, and secretions and growth over the night were not modeled.


## References

1. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
2. Dudoignon B, Bavurhe RF, Benterki F, Bokov P, Delclaux C. Respiratory events and sleep structure of children suffering from congenital central hypoventilation syndrome. *Sleep and Breathing*. 2025;29(4):232. doi:10.1007/s11325-025-03402-3
