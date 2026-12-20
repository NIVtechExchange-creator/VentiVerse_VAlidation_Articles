# Home Ventilation by Tracheostomy in CCHS

### 8-year-old, 26 kg female


## The patient

The child is 8 years old and weighs 26 kg. She has CCHS and a tracheostomy, and she is ventilated during sleep in pressure control. Her settings, PC 10 above PEEP 5, rate 20 and Ti 0.9 s, were last changed two years ago. Her overnight CO₂ is now in the high 50s. The case asks for settings that bring her sleep PaCO₂ into 35–45 mmHg with SaO₂ of 95% or more.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 notes that infants with severe CCHS are ventilated through a tracheostomy, and many continue on it through childhood. In pressure control, the tidal volume is set by the pressure and the patient's mechanics, so it falls behind as she grows.

## The disease

Congenital central hypoventilation syndrome (CCHS) is a disorder of the autonomic nervous system in which automatic (metabolic) control of breathing fails. Patients hypoventilate during sleep, and in the more severe forms also when awake, without primary lung, chest-wall, muscle or cardiac disease. More than 90% carry a polyalanine repeat expansion in PHOX2B; milder genotypes can present late, even in adulthood.

PHOX2B is required for the development of the retrotrapezoid nucleus, the main central CO₂ sensor. Rhythm generation is preserved, and so are the lungs, airways and respiratory muscles. What is missing is the response to CO₂: the ventilator must supply the breaths that the brainstem does not ask for.

*From Chapter 24 (Congenital Central Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

On her old settings the simulated night gave breaths of 136 mL (5.2 mL/kg) and a sleep PaCO₂ of 57.2 mmHg, peaking at 64 mmHg. The mean sleep SaO₂ was 91.0%, below 90% for 29% of the night.

### Attempt A: a faster rate

The simplest way to blow off more CO₂ seemed to be more breaths, so the rate went from 20 to 26 with the same Ti. Each breath got smaller, 111 mL against 136, and the sleep PaCO₂ rose to 66.1 mmHg. The mean sleep SaO₂ fell to 84.1%, below 90% for 85% of the night. With a fixed dead space, smaller breaths ventilate the alveoli less, and the extra breaths did not make up for it.

### Attempt B: more PEEP for the saturation

The borderline saturation was read as atelectasis, and PEEP was raised from 5 to 8 with the same PC. The sleep PaCO₂ was 56.7 mmHg and the SaO₂ 91.4%, almost unchanged. Her lungs are normal; the low saturation came from hypoventilation, which PEEP does not treat.

### Attempt C: a big step

PC was raised to 14. Breaths of 176 mL brought the sleep PaCO₂ to 37.1 mmHg, pH 7.38, near the bottom of the target.

### Final: PC 12, rate 20

PC 12 gave breaths of 158 mL (6.1 mL/kg). The sleep PaCO₂ averaged 44.8 mmHg with a peak of 50 mmHg, and the mean sleep SaO₂ was 96.1%. Both goals were met with a 2 cmH₂O change.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: PC 10 / PEEP 5, rate 20 and at Final: PC 12 / PEEP 5, rate 20: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate and pH are means from hour 1 to hour 6. VT per kg uses 26 kg.

| Setting | VT (mL) | VT (mL/kg) | Rate (/min) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|---|
| Found: PC 10 / PEEP 5, rate 20 | 136 | 5.2 | 20.3 | 57.2 / 64.1 | 7.25 | 91.0 | 29 |
| A: PC 10 / PEEP 5, rate 26 | 111 | 4.3 | 26.0 | 66.1 / 74.6 | 7.19 | 84.1 | 84 |
| B: PC 10 / PEEP 8, rate 20 | 138 | 5.3 | 20.1 | 56.7 / 63.5 | 7.25 | 91.4 | 32 |
| C: PC 14 / PEEP 5, rate 20 | 176 | 6.8 | 20.0 | 37.1 / 41.6 | 7.38 | 97.0 | 0 |
| Final: PC 12 / PEEP 5, rate 20 | 158 | 6.0 | 20.0 | 44.8 / 49.6 | 7.37 | 96.1 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = PC 10 / PEEP 5, rate 20; A = PC 10 / PEEP 5, rate 26; B = PC 10 / PEEP 8, rate 20; C = PC 14 / PEEP 5, rate 20; Final = PC 12 / PEEP 5, rate 20. VentiVerse simulation output.*

## How this compares with real patients

In the cross-sectional study by Dudoignon et al., 38 children with CCHS on pressure-controlled ventilation, 7 of them by tracheostomy, had a nighttime PCO₂ of 33.2 mmHg (interquartile range 28.9–42.1) [1]. That is lower than the simulation's final 44.8 mmHg and closer to its PC 14 run (37.1 mmHg). The guideline target is 35–45 mmHg [2], so both are defensible; many clinicians keep CCHS patients at the low end of the range.

## Ventilation strategy: key takeaways

- In pressure control, the tidal volume falls behind as the child grows; recheck the CO₂.
- A faster rate with the same Ti can shrink the breaths and raise the CO₂.
- PEEP does not treat a low saturation caused by hypoventilation.
- Small pressure steps are enough: 2 cmH₂O moved her from 57.2 to 44.8 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic child over single 6-hour nights. The tracheostomy has no cuff leak in the model, and the preset is the same school-age CCHS model used for mask BPAP in Case 37.


## References

1. Dudoignon B, Bavurhe RF, Benterki F, Bokov P, Delclaux C. Respiratory events and sleep structure of children suffering from congenital central hypoventilation syndrome. *Sleep and Breathing*. 2025;29(4):232. doi:10.1007/s11325-025-03402-3
2. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
