# COPD–OSA Overlap, CPAP and Oxygen for the Night

### 60-year-old, 100 kg male


## The patient

The patient is 60 and weighs 100 kg. He has moderate COPD, with an awake PaO₂ of 73 mmHg and PaCO₂ of 45 mmHg on room air, and his wife reports loud snoring and pauses in his breathing. His home oximetry shows long runs of desaturation.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The overlap of COPD and obstructive sleep apnea carries a higher mortality than COPD alone, and CPAP treatment was associated with survival similar to COPD without apnea [1]. Patients with the overlap also have a different control of breathing from those with apnea alone [2], and long-term CPAP improved their lung function and gas exchange [3]. The case asks for a night prescription that keeps the AHI below 10/h and the time below 90% under 5% of sleep.

## The disease

The overlap syndrome is the combination of COPD and obstructive sleep apnea. COPD is a disease of the lungs: small-airway narrowing, mucus and emphysema raise airway resistance and create poorly ventilated lung units, so the patient is hypoxemic and, in more severe disease, hypercapnic while awake. OSA is a disease of the pharynx: during sleep the muscles that hold the pharynx open lose tone, and the airway narrows or closes until an arousal reopens it.

In COPD, ventilation falls during sleep, most in REM. Because the patient starts on the steep part of the oxyhemoglobin dissociation curve, the same fall in ventilation produces a much larger fall in SaO₂; these REM desaturations are hypoventilation, not apneas. Patients with both conditions have more sleep disruption and more desaturation than patients with either alone.

*From Chapter 27 (COPD–Obstructive Sleep Apnea Overlap).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: oxygen for the desaturations

His family doctor sees the oximetry and orders nasal oxygen at 2 L/min. The mean saturation in sleep looked acceptable, 94.4%, but the night was full of events: the AHI was 11.4/h, 18.5/h in REM sleep, with dips to 74%. Sleep PaCO₂ averaged 55.0 mmHg and peaked at 72 mmHg. Oxygen raised the baseline between apneas but did nothing for the collapsing airway.

### Attempt B: standard CPAP

The sleep clinic starts CPAP at 5 cmH₂O, a common starting pressure. The airway responded: the AHI fell to 0.8/h, 4.1/h in REM. The saturation did not: it averaged 89.9% in sleep and spent 37% of the night below 90%.

### Attempt C: the published effective pressure

The technician raises CPAP to 7 cmH₂O, the mean effective pressure reported for overlap patients [3]. The AHI stayed low (1.3/h), and time below 90% stayed at 39%. In this simulated patient, 5 cmH₂O already held the airway open, so the extra pressure changed nothing. The desaturation that remained came from the lungs, not the airway.

### Attempt D: CPAP for the airway, oxygen for the lung

With FiO₂ 0.28 added to CPAP 7, there were no apneas or hypopneas, sleep saturation averaged 96.6% with a nadir of 94.1%, and no time was spent below 90%. Sleep PaCO₂ was 54.2 mmHg, about 2 mmHg higher than on CPAP alone. Both goals of the case were met.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: O₂ 2 L/min and at Attempt D: CPAP 7, FiO₂ 0.28: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 6-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 5 hours.

| Run | Therapy | AHI (/h) | REM AHI (/h) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep PaCO₂ mean / peak (mmHg) | Awake SaO₂ (%) |
|---|---|---|---|---|---|---|---|
| A | Nasal O₂ 2 L/min | 11.4 | 18.5 | 94.4 / 73.8 | 2.7 | 55.0 / 72.2 | 96.8 |
| B | CPAP 5 | 0.8 | 4.1 | 89.9 / 75.4 | 37.2 | 52.1 / 62.7 | 93.6 |
| C | CPAP 7 | 1.3 | 4.6 | 89.6 / 76.5 | 39.1 | 52.2 / 63.3 | 93.5 |
| D | CPAP 7, FiO₂ 0.28 | 0 | 0 | 96.6 / 94.1 | 0 | 54.2 / 66.3 | 97.7 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = O₂ 2 L/min; B = CPAP 5; C = CPAP 7; D = CPAP 7, FiO₂ 0.28. VentiVerse simulation output.*

## How this compares with real patients

The simulated patient needed CPAP for the airway and oxygen for the lung, which is the combination used in practice for overlap patients who remain hypoxemic on CPAP. The effective pressure in the simulation, 5 to 7 cmH₂O, is close to the mean of 7.3 cmH₂O reported by de Miguel et al. [3]. The case's own notes describe an earlier version of the model in which CPAP 5 still left a REM AHI of 29/h; in the current code, 5 cmH₂O was enough. Chapter 27 discusses the upper-airway model of the overlap presets, and the Predictive Examples article compares CPAP, KPAP and bilevel in two overlap patients.

## Ventilation strategy: key takeaways

- In overlap syndrome, the apneas and the low baseline saturation have different causes. Treat the airway with CPAP and the lung with oxygen.
- Oxygen alone can raise the mean saturation while apneas continue.
- A low AHI on CPAP does not mean the oximetry will be normal. Recheck the night.
- When CPAP is effective, raising it further does not correct hypoxemia that comes from the lung.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Leak, arousal-driven sleep fragmentation, positional apnea and long-term changes in lung function were not modeled.

## References

1. Marin JM, Soriano JB, Carrizo SJ, Boldova A, Celli BR. Outcomes in patients with chronic obstructive pulmonary disease and obstructive sleep apnea: the overlap syndrome. *American Journal of Respiratory and Critical Care Medicine*. 2010;182(3):325–331. doi:10.1164/rccm.200912-1869OC
2. Radwan L, Maszczyk Z, Koziorowski A, Koziej M, Cieslicki J, Sliwinski P, Zielinski J. Control of breathing in obstructive sleep apnoea and in patients with the overlap syndrome. *European Respiratory Journal*. 1995;8(4):542–545.
3. de Miguel J, Cabello J, Sánchez-Alarcos JMF, \'Alvarez-Sala R, Espin\'os D, \'Alvarez-Sala JL. Long-term effects of treatment with nasal continuous positive airway pressure on lung function in patients with overlap syndrome. *Sleep and Breathing*. 2002;6(1):3–10. doi:10.1007/s11325-002-0003-6
