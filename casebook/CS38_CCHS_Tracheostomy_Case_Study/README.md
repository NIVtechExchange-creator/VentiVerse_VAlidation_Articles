# Case 38. K.: home ventilation by tracheostomy in CCHS

*A VentiVerse skill-practice case study. Companion to Chapter 24 (Congenital central hypoventilation syndrome) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

K. is 8 years old and weighs 26 kg. She has CCHS and a tracheostomy, and she is ventilated during sleep in pressure control. Her settings, PC 10 above PEEP 5, rate 20 and Ti 0.9 s, were last changed two years ago. Her overnight end-tidal CO₂ is now around 50 mmHg. The case asks for settings that bring her sleep PaCO₂ into 35–45 mmHg with SaO₂ of 95% or more.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 notes that infants with severe CCHS are ventilated through a tracheostomy, and many continue on it through childhood. In pressure control, the tidal volume is set by the pressure and the patient's mechanics, so it falls behind as she grows.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

On her old settings the simulated night gave breaths of 137 mL (5.3 mL/kg) and a sleep PaCO₂ of 56.7 mmHg, peaking at 63 mmHg. The mean sleep SaO₂ was 91.4%, below 90% for 23% of the night.

### Attempt A: a faster rate

The simplest way to blow off more CO₂ seemed to be more breaths, so the rate went from 20 to 26 with the same Ti. Each breath got smaller, 114 mL against 137, and the sleep PaCO₂ rose to 64.2 mmHg. The mean sleep SaO₂ fell to 85.5%, below 90% for 82% of the night. With a fixed dead space, smaller breaths ventilate the alveoli less, and the extra breaths did not make up for it.

### Attempt B: more PEEP for the saturation

The borderline saturation was read as atelectasis, and PEEP was raised from 5 to 8 with the same PC. The sleep PaCO₂ was 56.9 mmHg and the SaO₂ 91.1%, almost unchanged. Her lungs are normal; the low saturation came from hypoventilation, which PEEP does not treat.

### Attempt C: a big step

PC was raised to 14. Breaths of 182 mL brought the sleep PaCO₂ to 35.7 mmHg, pH 7.44, at the bottom of the target.

### Final: PC 12, rate 20

PC 12 gave breaths of 157 mL (6.0 mL/kg). The sleep PaCO₂ averaged 44.7 mmHg with a peak of 50 mmHg, and the mean sleep SaO₂ was 96.1%. Both goals were met with a 2 cmH₂O change.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback on the old and the final settings. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate and pH are means from hour 1 to hour 6. VT per kg uses 26 kg.

| Setting | VT (mL) | VT (mL/kg) | Rate (/min) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|---|
| Found: PC 10 / PEEP 5, rate 20 | 137 | 5.3 | 20.2 | 56.7 / 62.7 | 7.25 | 91.4 | 23 |
| A: PC 10 / PEEP 5, rate 26 | 114 | 4.4 | 26.0 | 64.2 / 73.8 | 7.20 | 85.5 | 82 |
| B: PC 10 / PEEP 8, rate 20 | 137 | 5.3 | 20.1 | 56.9 / 63.9 | 7.25 | 91.1 | 30 |
| C: PC 14 / PEEP 5, rate 20 | 182 | 7.0 | 20.0 | 35.7 / 40.5 | 7.44 | 97.8 | 0 |
| Final: PC 12 / PEEP 5, rate 20 | 157 | 6.0 | 20.0 | 44.7 / 50.0 | 7.34 | 96.1 | 0 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, tidal volume and rate through the night for four of the runs, as 15-breath moving averages. The shaded area is the sleep period. VentiVerse simulation output.*

## How this compares with real patients

In the cross-sectional study by Dudoignon et al., 38 children with CCHS on pressure-controlled ventilation, 7 of them by tracheostomy, had a nighttime PCO₂ of 33.2 mmHg (interquartile range 28.9–42.1) [1]. That is lower than the simulation's final 44.7 mmHg and closer to its PC 14 run (35.7 mmHg). The guideline target is 35–45 mmHg [2], so both are defensible; many clinicians keep CCHS patients at the low end of the range.

## Teaching points

- In pressure control, the tidal volume falls behind as the child grows; recheck the CO₂.
- A faster rate with the same Ti can shrink the breaths and raise the CO₂.
- PEEP does not treat a low saturation caused by hypoventilation.
- Small pressure steps are enough: 2 cmH₂O moved her from 56.7 to 44.7 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic child over single 6-hour nights. The tracheostomy has no cuff leak in the model, and the preset is the same school-age CCHS model used for mask BPAP in Case 37.


## References

1. Dudoignon B, Bavurhe RF, Benterki F, Bokov P, Delclaux C. Respiratory events and sleep structure of children suffering from congenital central hypoventilation syndrome. *Sleep and Breathing*. 2025;29(4):232. doi:10.1007/s11325-025-03402-3
2. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
