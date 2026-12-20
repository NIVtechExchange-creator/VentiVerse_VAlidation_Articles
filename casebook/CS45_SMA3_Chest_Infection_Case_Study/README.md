# A Chest Infection in SMA Type 3

### 30-year-old, 60 kg male


## The patient

The patient is 30, weighs 60 kg and has SMA type 3. He stopped walking at 20. He is admitted with a fever of 38.5 °C and a productive cough. His sniff pressure is 55 cmH₂O. On room air his SpO₂ is 93%, his PaCO₂ 43 mmHg and his PaO₂ 73 mmHg. The ward wants to give his oxygen overnight. The case asks for a support that keeps his sleep SaO₂ above 94% without letting his PaCO₂ rise.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 30 models SMA type 3 as moderate respiratory muscle weakness in an adult whose lungs are otherwise normal. The infection adds a small shunt and a higher metabolic demand. He copes awake; sleep is where the margin is thin.

## The disease

Spinal muscular atrophy (SMA) is an autosomal recessive loss of the anterior horn cells of the spinal cord and the motor nuclei of the lower brainstem, caused almost always by loss of SMN1. The number of SMN2 copies is the main modifier of severity. Sensation, cognition and the lungs themselves are spared. The respiratory problem is weakness.

The weakness has a pattern. Intercostal and accessory muscles are weaker than the diaphragm, which is relatively spared. In an infant the chest wall is compliant, and with weak intercostals it is pulled inward as the diaphragm descends. Every type is worse asleep than awake and worst in REM sleep.

*From Chapter 30 (Spinal Muscular Atrophy Types 0–4).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On room air the simulated night showed why the ward was worried. Awake his PaCO₂ was 43.2 mmHg. Asleep it averaged 49.3, with peaks of 57.6, and his SaO₂ averaged 91.9%, falling to 87.9%.

### Attempt A: oxygen, as the ward asked

On 28% oxygen his sleep SaO₂ rose to 95.7%, meeting that part of the goal. His sleep PaCO₂ rose from 49.3 to 53.2 mmHg, with peaks of 64.7 and pH 7.27. His rate fell from 19 to 14/min. The order met the saturation target and broke the CO₂ one.

### Attempt B: CPAP for the secretions

CPAP 5 with the same oxygen was added in the hope that it would help him clear the infected lung. His sleep PaCO₂ was 53.7 mmHg, no better than oxygen alone, and his SaO₂ 95.3%. CPAP gave his weak muscles no help with each breath.

### Attempt C: full support because he is weak

Bilevel S/T 15/5 with a backup of 12 was chosen on the grounds that a weak patient needs as much help as possible. The ventilator took every breath, at 615 mL. His sleep PaCO₂ fell to 31.7 mmHg and his pH rose to 7.48. A patient who has normal daytime gases does not need them lowered at night.

### Attempt D: the smallest support that might work

Pressure support of 4 cmH₂O over EPAP 5, with the oxygen, brought his sleep SaO₂ to 95.8% and his sleep PaCO₂ to 48.5 mmHg. That is slightly below the room-air night but just misses the case's limit of 48.

### Final: S/T 10/5, backup 12, FiO₂ 0.28

One more cmH₂O of pressure support met both goals: sleep SaO₂ 95.9% and sleep PaCO₂ 47.0 mmHg, with peaks of 55.5 and awake 40.5. He triggered 73% of his breaths, so the backup covered only the deepest sleep.

### Check: support on room air

To see whether the oxygen was still needed, pressure support of 4 cmH₂O was run on room air. His sleep PaCO₂ fell further to 44.2 mmHg, but his SaO₂ was 92.8%, below the goal. While the infection lasts he needs both the support and the oxygen.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: S/T 10/5, backup 12, FiO₂ 0.28: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the sleep period of each night. Rate, VT and pH are means from the second hour to the end.

| Setting | Sleep PaCO₂ (mmHg) | Peak PaCO₂ | Sleep SaO₂ (%) | Time < 90% (%) | VT (mL) | Rate (/min) | pH |
|---|---|---|---|---|---|---|---|
| Found: room air | 49.3 | 57.6 | 91.9 | 6 | 334 | 18.9 | 7.30 |
| A: FiO₂ 0.28 | 53.2 | 64.7 | 95.7 | 0 | 372 | 14.3 | 7.27 |
| B: CPAP 5, FiO₂ 0.28 | 53.7 | 65.9 | 95.3 | 0 | 362 | 15.1 | 7.27 |
| C: S/T 15/5, backup 12 | 31.7 | 36.0 | 96.9 | 0 | 615 | 12.0 | 7.48 |
| D: S/T 9/5, backup 12, FiO₂ 0.28 | 48.5 | 57.7 | 95.8 | 0 | 420 | 13.4 | 7.31 |
| Final: S/T 10/5, backup 12, FiO₂ 0.28 | 47.0 | 55.5 | 95.9 | 0 | 434 | 13.0 | 7.32 |
| Check: S/T 9/5, room air | 44.2 | 50.7 | 92.8 | 0 | 425 | 14.6 | 7.34 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.28; B = CPAP 5, FiO₂ 0.28; C = S/T 15/5, backup 12; D = S/T 9/5, backup 12, FiO₂ 0.28; Final = S/T 10/5, backup 12, FiO₂ 0.28; Check = S/T 9/5, room air. VentiVerse simulation output.*

## How this compares with real patients

In the Dutch national cohort of 80 treatment-naive patients with SMA types 1c–3b, all measures of respiratory muscle strength were lower in the more severe types, and peak expiratory flow declined by 1–2% a year [1]. In the same cohort, lung function in early-onset SMA declined in childhood and stabilized in adulthood [2]. A non-ambulant adult with SMA type 3 can therefore have normal daytime gases and little margin for an acute illness.

No published case series reports blood gases for oxygen versus NIV during a chest infection in adult SMA type 3. The comparison in this case is a model prediction.

## Ventilation strategy: key takeaways

- A weak patient with a chest infection can be tipped into hypercapnia by oxygen alone.
- CPAP does not ventilate weak muscles.
- Match the support to the problem: modest pressure support, not full ventilation.
- A single cmH₂O can decide whether a target is met in a patient with little reserve.
- Test whether the oxygen is still needed once the ventilation is supported.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Secretion clearance, cough augmentation and mechanical insufflation–exsufflation are central to treating a chest infection in SMA and were not modeled. The fever and infection are represented only by a higher metabolic demand and a small shunt.


## References

1. Veldhoen ES, Wijngaarde CA, Hulzebos EHJ, Wösten-van Asperen RM, Wadman RI, van Eijk RPA, et al. Natural history of respiratory muscle strength in spinal muscular atrophy: a prospective national cohort study. *Orphanet Journal of Rare Diseases*. 2022;17(1):70. doi:10.1186/s13023-022-02227-7
2. Wijngaarde CA, Veldhoen ES, van Eijk RPA, Stam M, Otto LAM, Asselman FL, et al. Natural history of lung function in spinal muscular atrophy. *Orphanet Journal of Rare Diseases*. 2020;15(1):88. doi:10.1186/s13023-020-01367-y
