# Oxygen for Sleep Desaturation in Advanced IPF

### 68-year-old, 65 kg male


## The patient

The patient is 68, weighs 65 kg and has advanced idiopathic pulmonary fibrosis with an FVC of about 23% predicted. At rest in clinic his SaO₂ is 95% on room air, his rate is 25/min and his blood gas shows PaCO₂ 45 mmHg. His wife reports restless nights. The case asks for an oxygen prescription, with no pressure device, that keeps his sleep T90 (the share of sleep with SaO₂ below 90%) under 5% without letting sleep PaCO₂ rise above 58 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Kolilekas et al. followed 31 newly diagnosed IPF patients and found that oxygen desaturation during sleep was deeper than during maximal exercise, and that the size of the drop from wake to sleep was related to survival [1]. A normal daytime saturation does not rule it out. Chapter 35 describes the advanced IPF model: small stiff lungs, a fast shallow breathing pattern, and low-V/Q units that desaturate when ventilation falls in sleep.

## The disease

IPF is a chronic, progressive fibrosing interstitial pneumonia of unknown cause, limited to the lungs, occurring mainly in adults over 60. Fibrosis replaces distensible lung with stiff tissue and obliterates alveoli. Static lung compliance is low, airway resistance is normal or low for lung volume, and the chest wall is normal. FVC and TLC fall, and the FEV₁/FVC ratio is normal or high.

The lung loses alveolar–capillary surface, and DLCO is reduced in almost every patient. Resting hypoxemia is mostly a V/Q problem that oxygen corrects, while exertional desaturation adds a diffusion limit. The small, stiff lung is ventilated with a rapid, shallow pattern, and the physiological dead-space fraction is raised.

*From Chapter 35 (Idiopathic Pulmonary Fibrosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for one 8-hour night in VentiVerse: 2 hours awake, then 6 hours asleep.*

## What happened

On room air the simulated patient was comfortable awake: SaO₂ 94.7%, PaCO₂ 45.0 mmHg. Asleep, his sleep PaCO₂ rose to 52.1 mmHg, his SaO₂ averaged 92.1% with a lowest value of 86.6%, and 9% of the night was spent below 90%. That is the restless night his wife describes.

### Attempt A: plenty of oxygen

The first order is generous: FiO₂ 0.50, "so the night alarm never sounds". It worked for the oximeter: sleep SaO₂ 99.5% and never below 99.1%. The morning gas told the rest: sleep PaCO₂ averaged 55.8 mmHg, nearly 4 mmHg above room air, and the awake value had risen from 45.0 to 46.9. With the hypoxic drive removed, his sleeping rate fell. His mean sleep PaCO₂ was still inside the case's limit of 58, but it peaked at 67.3 mmHg late in the night, and the oxygen was doing more than it needed to.

### Attempt B: FiO₂ 0.28

After the morning gas the oxygen is turned down to FiO₂ 0.28. Sleep SaO₂ was 96.9% (lowest 95.1%) and sleep PaCO₂ 55.0 mmHg, still most of the way to the 0.50 result.

### Final: FiO₂ 0.24

The goal is a sleep SaO₂ above 90%, not 97%. FiO₂ 0.24 removed all time below 90% (lowest 91.5%) and kept sleep PaCO₂ at 54.3 mmHg, the lowest of the oxygen runs. Every oxygen run met both goals on the mean values in the model, although sleep PaCO₂ peaked above 58 on every run, room air included (61.0). The lesson is the size of the CO₂ cost for oxygen he did not need.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: FiO₂ 0.24: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** One 8-hour night per run: 2 hours awake, 6 hours asleep, no pressure device. Awake values are means over the first 2 hours; sleep values over the 6 hours of sleep.

| Setting | Awake SaO₂ (%) | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep pH | Sleep SaO₂ mean (%) | Sleep SaO₂ min (%) | T90 (% of sleep) | Sleep rate (/min) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|---|
| Found: room air | 94.7 | 45.0 | 52.1 / 61.0 | 7.25 | 92.1 | 86.6 | 9 | 27.6 | 20 |
| A: FiO₂ 0.50 | 99.7 | 46.9 | 55.8 / 67.3 | 7.22 | 99.5 | 99.1 | 0 | 20.3 | 20 |
| B: FiO₂ 0.28 | 97.7 | 46.9 | 55.0 / 65.3 | 7.23 | 96.9 | 95.1 | 0 | 20.5 | 20 |
| Final: FiO₂ 0.24 | 96.4 | 46.4 | 54.3 / 63.9 | 7.24 | 94.8 | 91.5 | 0 | 23.5 | 20 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.50; B = FiO₂ 0.28; Final = FiO₂ 0.24. VentiVerse simulation output.*

## How this compares with real patients

The simulated night reproduces the pattern Kolilekas et al. described, a desaturation in sleep that is not visible at rest awake [1]; their measurements were oximetry and polysomnography, not blood gases, so the model's sleep PaCO₂ values have no published comparison. Lancaster et al. found obstructive sleep apnea in 88% of 50 stable IPF patients with a mean BMI of 32.3 [2]. The advanced IPF preset has no upper-airway collapse, so all of its desaturation comes from hypoventilation and low-V/Q units. In a patient with apneas, oxygen alone would not be the whole answer, and the planned sleep study matters.

## Ventilation strategy: key takeaways

- A daytime SaO₂ of 95% at rest does not exclude sleep desaturation in advanced IPF.
- Titrate oxygen to a sleep SaO₂ goal, not to 99%.
- More oxygen than needed raises sleep PaCO₂ by slowing breathing.
- Look for sleep apnea before assuming oxygen is all he needs.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, one night per setting. The preset has no upper-airway collapse, no REM-specific atonia of accessory muscles beyond the sleep model, and no pulmonary hypertension.

## References

1. Kolilekas L, Manali E, Vlami KA, Lyberopoulos P, Triantafillidou C, Kagouridis K, et al. Sleep oxygen desaturation predicts survival in idiopathic pulmonary fibrosis. *Journal of Clinical Sleep Medicine*. 2013;9(6):593–601. doi:10.5664/jcsm.2758
2. Lancaster LH, Mason WR, Parnell JA, Rice TW, Loyd JE, Milstone AP, et al. Obstructive sleep apnea is common in idiopathic pulmonary fibrosis. *Chest*. 2009;136(3):772–778. doi:10.1378/chest.08-2776
