# Mask BPAP for a School-Age Child with CCHS

### 8-year-old, 26 kg male


## The patient

The child is 8 years old and weighs 26 kg. He has CCHS and uses bilevel NIV at night through a full-face mask. Awake, his gases are normal. His settings, IPAP 8, EPAP 4 and a backup of 10, were chosen when he was 5. Home capnography now shows CO₂ in the mid-50s for much of the night. The case asks for new settings that bring his sleep PaCO₂ into 35–45 mmHg with SaO₂ of 95% or more.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 24 notes that older children and adults whose hypoventilation is confined to sleep may use mask bilevel ventilation with a backup rate. The pressure has to keep pace with growth.

## The disease

Congenital central hypoventilation syndrome (CCHS) is a disorder of the autonomic nervous system in which automatic (metabolic) control of breathing fails. Patients hypoventilate during sleep, and in the more severe forms also when awake, without primary lung, chest-wall, muscle or cardiac disease. More than 90% carry a polyalanine repeat expansion in PHOX2B; milder genotypes can present late, even in adulthood.

PHOX2B is required for the development of the retrotrapezoid nucleus, the main central CO₂ sensor. Rhythm generation is preserved, and so are the lungs, airways and respiratory muscles. What is missing is the response to CO₂: the ventilator must supply the breaths that the brainstem does not ask for.

*From Chapter 24 (Congenital Central Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. Pressures are in cmH₂O.*

## What happened

On his old settings the simulated night gave a sleep PaCO₂ of 53.8 mmHg, peaking at 60 mmHg, with a mean sleep SaO₂ of 92.9%. His breaths were 168 mL (6.5 mL/kg) at 16/min, and he was triggering nearly all of them himself.

### Attempt A: raise the backup rate

CCHS is a disorder of drive, so the first thought was the rate: the backup went from 10 to 18, the usual rate for his age. The night got worse. The sleep PaCO₂ rose to 62.9 mmHg and the mean sleep SaO₂ fell to 87%, below 90% for 78% of the night. Half the breaths were now backup breaths, and each carried only the 4 cmH₂O of pressure support with no effort of his own behind it. His tidal volume fell from 168 to 137 mL. With a fixed dead space, smaller breaths ventilate the alveoli less, and the extra rate did not make up for it.

### Attempt B: raise both pressures

The next change added 2 cmH₂O to both IPAP and EPAP, to 10/6. The pressure support stayed at 4, and so did the result: sleep PaCO₂ 62.1 mmHg. Raising EPAP with IPAP adds no tidal volume.

### Attempt C: a big step

Pressure support was then raised to 10 (14/4). Every breath was a backup breath of 200 mL, and the sleep PaCO₂ fell to 35.5 mmHg, pH 7.44, at the bottom of the target.

### Attempt D: halfway back

Pressure support 8 (S/T 12/4) with the backup of 18 gave breaths of 167 mL, all but 9% of them backup breaths. The sleep PaCO₂ averaged 45.6 mmHg with a peak of 51 mmHg, just above the target, and the mean sleep SaO₂ was 95.8%.

### Final: S/T 13/4, backup 18

One more cmH₂O of pressure support (S/T 13/4) gave breaths of 183 mL (7.0 mL/kg), nearly all of them backup breaths. The sleep PaCO₂ averaged 40.5 mmHg with a peak of 44.5 mmHg, and the mean sleep SaO₂ was 97.0%. Both goals were met.

### An aside: oxygen at the alarm

One night before the clinic visit, a covering clinician answered his oximeter alarm by adding oxygen at 30% to the old settings. The mean sleep SaO₂ rose to 98.1%, and the sleep PaCO₂ was 57.3 mmHg, peaking at 65 mmHg. The alarm was silenced and the hypoventilation was not.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: S/T 8/4, backup 10 and at Final: S/T 13/4, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Sleep values are over the sleep time; VT, rate, pH and the percentage of triggered breaths are means from hour 1 to hour 6.

| Setting | VT (mL) | Rate (/min) | Triggered (%) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ mean (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|---|
| Found: S/T 8/4, backup 10 | 168 | 16.1 | 99 | 53.8 / 60.1 | 7.27 | 92.9 | 3 |
| A: S/T 8/4, backup 18 | 137 | 19.0 | 51 | 62.9 / 71.1 | 7.21 | 86.9 | 78 |
| B: S/T 10/6, backup 18 | 138 | 19.0 | 51 | 62.1 / 70.2 | 7.21 | 87.5 | 73 |
| C: S/T 14/4, backup 18 | 200 | 18.0 | 0 | 35.5 / 39.3 | 7.44 | 97.8 | 0 |
| D: S/T 12/4, backup 18 | 167 | 18.1 | 9 | 45.6 / 51.2 | 7.34 | 95.8 | 0 |
| Final: S/T 13/4, backup 18 | 183 | 18.0 | 1 | 40.5 / 44.5 | 7.39 | 97.0 | 0 |
| Aside: S/T 8/4, backup 10, FiO₂ 0.30 | 165 | 14.9 | 99 | 57.3 / 65.0 | 7.25 | 98.1 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = S/T 8/4, backup 10; A = S/T 8/4, backup 18; B = S/T 10/6, backup 18; C = S/T 14/4, backup 18; D = S/T 12/4, backup 18; Final = S/T 13/4, backup 18; Aside = S/T 8/4, backup 10, FiO₂ 0.30. VentiVerse simulation output.*

## How this compares with real patients

Dudoignon et al. studied 38 children with CCHS, median age 7.9 years, on pressure-controlled ventilation by mask or tracheostomy [1]. Their nighttime PCO₂ was 33.2 mmHg (interquartile range 28.9–42.1), mild hypocapnia, and their observed rate was lower than the backup rate because of central apneas with upper-airway closure under mask ventilation. The simulation's final setting sits in the middle of the guideline target of 35–45 mmHg [2], while many of these children were kept lower. The model does not close the upper airway during backup breaths, so it cannot show the gap between the set and the delivered rate.

## Ventilation strategy: key takeaways

- Children outgrow their settings; recheck CO₂ as they grow.
- A higher backup rate with too little pressure support delivers small breaths and can raise the CO₂.
- Raising IPAP and EPAP together leaves the pressure support unchanged.
- Titrate in small steps: 1 cmH₂O of pressure support moved him from 45.6 to 40.5 mmHg.
- Oxygen silences the oximeter without treating hypoventilation.

## Limitations

The results are VentiVerse simulation output from one deterministic child over single 6-hour nights. The model has no mask leak and no upper-airway closure during backup breaths, and growth is represented only by the preset's size.


## References

1. Dudoignon B, Bavurhe RF, Benterki F, Bokov P, Delclaux C. Respiratory events and sleep structure of children suffering from congenital central hypoventilation syndrome. *Sleep and Breathing*. 2025;29(4):232. doi:10.1007/s11325-025-03402-3
2. Trang H, Samuels M, Ceccherini I, Frerick M, Garcia-Teresa MA, Peters J, et al. Guidelines for diagnosis and management of congenital central hypoventilation syndrome. *Orphanet Journal of Rare Diseases*. 2020;15(1):252. doi:10.1186/s13023-020-01460-2
