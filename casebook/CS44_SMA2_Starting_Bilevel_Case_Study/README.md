# Starting Nocturnal Bilevel in SMA Type 2

### 7-year-old, 20 kg male


## The patient

The child is 7, weighs 20 kg and has SMA type 2. He sits but has never walked. His FVC has fallen to about half predicted, and he wakes with headaches. Awake his PaCO₂ is 44 mmHg; an overnight study shows it rising to about 50, worst in REM. The case asks for nasal bilevel S/T that keeps his sleep PaCO₂ between 35 and 45 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 30 models SMA type 2 as weak intercostal and accessory muscles with a relatively preserved diaphragm. Awake, his accessory drive keeps his gases nearly normal. In sleep, and most of all in REM, that support is lost and the diaphragm works alone.

## The disease

Spinal muscular atrophy (SMA) is an autosomal recessive loss of the anterior horn cells of the spinal cord and the motor nuclei of the lower brainstem, caused almost always by loss of SMN1. The number of SMN2 copies is the main modifier of severity. Sensation, cognition and the lungs themselves are spared. The respiratory problem is weakness.

The weakness has a pattern. Intercostal and accessory muscles are weaker than the diaphragm, which is relatively spared. In an infant the chest wall is compliant, and with weak intercostals it is pulled inward as the diaphragm descends. Every type is worse asleep than awake and worst in REM sleep.

*From Chapter 30 (Spinal Muscular Atrophy Types 0–4).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

Untreated, the simulated night matched the study. Awake his PaCO₂ was 44.4 mmHg. Asleep it averaged 49.8, with peaks of 59.6, and his SaO₂ averaged 95.0%. He breathed 105 mL at 24/min.

### Attempt A: oxygen for the REM dips

The study's oximetry showed REM dips, so 28% oxygen was tried first, as the gentlest step for a 7-year-old. His sleep SaO₂ rose to 98.5%. His sleep PaCO₂ was unchanged at 49.5, and its peaks rose to 61.7. His headaches are from CO₂, and oxygen did not touch it.

### Attempt B: CPAP to start

CPAP 6 was chosen as an easier mask to start than bilevel. His sleep PaCO₂ was 48.4 mmHg, barely changed from untreated. CPAP does not give his weak muscles any help with each breath.

### Attempt C: low bilevel, adult backup

Bilevel S/T 10/5 with a backup of 10 was the cautious start. His breaths grew to 129 mL and his sleep PaCO₂ fell to 45.5 mmHg, just above the goal, with REM peaks of 56.5. A backup rate of 10 is an adult number; it never came into play for a child breathing at 19–24/min.

### Attempt D: high bilevel

To be certain of the CO₂, the next night was S/T 20/5 with a backup of 20. The ventilator took every breath: 185 mL at 20/min. His sleep PaCO₂ fell to 23.7 mmHg and his pH rose to 7.65. He was over-ventilated all night.

### Final: S/T 15/5, backup 18, Ti 0.9

A pressure support of 10 with a backup near his sleeping rate met the goal. His sleep PaCO₂ averaged 44.2 mmHg, and the REM peaks were cut to 49.2 from 59.6 untreated. His SaO₂ was 96.5%, and awake he was at 41.5. The backup took most of his sleeping breaths: he triggered 18% himself.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: untreated and at Final: S/T 15/5, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the sleep period of each night. Rate, VT and pH are means from the second hour to the end.

| Setting | Sleep PaCO₂ (mmHg) | Peak PaCO₂ | Sleep SaO₂ (%) | Awake PaCO₂ | VT (mL) | Rate (/min) | pH |
|---|---|---|---|---|---|---|---|
| Found: untreated | 49.8 | 59.6 | 95.0 | 44.4 | 105 | 24.4 | 7.33 |
| A: FiO₂ 0.28 | 49.5 | 61.7 | 98.5 | 44.5 | 109 | 22.6 | 7.34 |
| B: CPAP 6 | 48.4 | 59.1 | 95.4 | 44.5 | 109 | 23.4 | 7.34 |
| C: S/T 10/5, backup 10 | 45.5 | 56.5 | 96.2 | 42.6 | 129 | 18.7 | 7.37 |
| D: S/T 20/5, backup 20 | 23.7 | 27.3 | 99.1 | 27.9 | 185 | 20.0 | 7.65 |
| Final: S/T 15/5, backup 18 | 44.2 | 49.2 | 96.5 | 41.5 | 131 | 18.3 | 7.38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = untreated; A = FiO₂ 0.28; B = CPAP 6; C = S/T 10/5, backup 10; D = S/T 20/5, backup 20; Final = S/T 15/5, backup 18. VentiVerse simulation output.*

## How this compares with real patients

Mellies et al. studied 12 children with SMA type 1 or 2, mean age 7.8 years [1]. Seven had sleep-disordered breathing and were started on nocturnal NIV. Restudied after 6 to 12 months, NIV had eliminated the disordered breathing, normalized sleep architecture and improved their symptoms. His age, his headaches and his REM-predominant hypoventilation fit that group.

In the iSMAC cohort of 348 children with SMA type 2, FVC fell by 4.2% predicted per year between ages 5 and 13 [2]. In the Dutch national cohort, lung function in early-onset SMA declined through childhood and then stabilized in adult life [3]. A 7-year-old at half predicted FVC is on the steep part of that decline, so his settings will need review as he grows.

## Ventilation strategy: key takeaways

- In SMA type 2 the awake gas can look normal while the nights fail; test sleep.
- Oxygen fixes the oximetry, not the CO₂ that causes the headaches.
- CPAP does not ventilate weak muscles.
- Children need a backup rate near their sleeping rate, not an adult backup of 10.
- Check the awake gas and pH as well as the sleep gas; full support over-ventilates.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The model's sleep stages follow a fixed pattern each night. Scoliosis, which progresses in most children with SMA type 2, was not modeled; nor were secretions, airway clearance or growth.


## References

1. Mellies U, Dohna-Schwake C, Stehling F, Voit T. Sleep disordered breathing in spinal muscular atrophy. *Neuromuscular Disorders*. 2004;14(12):797–803. doi:10.1016/j.nmd.2004.09.004
2. Trucco F, Ridout D, Scoto M, Coratti G, Main ML, Muni Lofra R, et al. Respiratory trajectories in type 2 and 3 spinal muscular atrophy in the iSMAC cohort study. *Neurology*. 2021;96(4):e587–e599. doi:10.1212/WNL.0000000000011051
3. Wijngaarde CA, Veldhoen ES, van Eijk RPA, Stam M, Otto LAM, Asselman FL, et al. Natural history of lung function in spinal muscular atrophy. *Orphanet Journal of Rare Diseases*. 2020;15(1):88. doi:10.1186/s13023-020-01367-y
