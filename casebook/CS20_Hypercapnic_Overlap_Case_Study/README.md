# Hypercapnic Overlap and CPAP Failure

### 60-year-old, 100 kg male


## The patient

The patient is 60. He has COPD and obstructive sleep apnea, the overlap syndrome, and has used CPAP at 8 cmH₂O for a year. He comes back with morning headaches. Awake on room air his PaCO₂ is 54 mmHg, PaO₂ 60 mmHg and bicarbonate 30.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Overlap patients have higher mortality than either disease alone, and CPAP reduces it [1]. CPAP alone does not suit everyone. Mansfield and Naughton found that CPAP lowered PaCO₂ in overlap patients only over months [2], and Kuklisova et al. found that CPAP failed in about a quarter of overlap patients, most often in those with more nocturnal hypoxemia and daytime hypercapnia [3]. He fits that profile. The case asks for a change in home therapy that keeps sleep PaCO₂ below 60 mmHg and time below 90% under 10% of sleep.

## The disease

The overlap syndrome is the combination of COPD and obstructive sleep apnea. COPD is a disease of the lungs: small-airway narrowing, mucus and emphysema raise airway resistance and create poorly ventilated lung units, so the patient is hypoxemic and, in more severe disease, hypercapnic while awake. OSA is a disease of the pharynx: during sleep the muscles that hold the pharynx open lose tone, and the airway narrows or closes until an arousal reopens it.

In COPD, ventilation falls during sleep, most in REM. Because the patient starts on the steep part of the oxyhemoglobin dissociation curve, the same fall in ventilation produces a much larger fall in SaO₂; these REM desaturations are hypoventilation, not apneas. Patients with both conditions have more sleep disruption and more desaturation than patients with either alone.

*From Chapter 27 (COPD–Obstructive Sleep Apnea Overlap).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: more CPAP

The sleep technician reasons that the CPAP is failing because the pressure is too low and raises it to 12 cmH₂O. The airway was already open: the AHI was 3.4/h. The night was still bad. Sleep PaCO₂ averaged 61.4 mmHg and saturation averaged 80.3%, below 90% for 99% of sleep, with a nadir of 69%. CPAP holds the pharynx open but adds no ventilation.

### Attempt B: CPAP 8 with oxygen

The next step is to return to CPAP 8 and bleed in oxygen at FiO₂ 0.32. The saturation was corrected (mean 96.0%, no time below 90%), but sleep PaCO₂ rose to 66.2 mmHg with peaks of 81.2 mmHg, the worst of the four nights. In a hypercapnic patient, oxygen without ventilatory support makes the CO₂ worse.

### Attempt C: bilevel on room air

The physician switches to S/T bilevel at IPAP 18, EPAP 8 and backup 14, on room air. EPAP 8 keeps the airway open as the CPAP did, and the 10 cmH₂O of pressure support adds volume to each breath. Sleep PaCO₂ fell to 55.6 mmHg and effort halved. The saturation did not: 92% of sleep was below 90%, with a nadir of 69%. As in Case 16, ventilation did not correct the low-V/Q hypoxemia of his lungs.

### Attempt D: bilevel with oxygen

With FiO₂ 0.28 added to the same bilevel settings, sleep PaCO₂ averaged 57.8 mmHg, saturation 95.6%, and no time was spent below 90%. Both goals of the case were met. Adding oxygen raised sleep PaCO₂ by about 2 mmHg compared with room air on bilevel, far less than the 5 mmHg rise from CPAP 8 with oxygen.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: CPAP 12 and at Attempt D: S/T 18/8, FiO₂ 0.28, backup 14: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 6-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 5 hours.

| Run | Therapy | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | AHI (/h) | Sleep effort (% max) |
|---|---|---|---|---|---|---|---|
| A | CPAP 12 | 52.8 | 61.4 / 70.8 | 80.3 / 68.9 | 99.3 | 3.4 | 33.0 |
| B | CPAP 8, FiO₂ 0.32 | 55.5 | 66.2 / 81.2 | 96.0 / 92.9 | 0 | 0 | 33.2 |
| C | S/T 18/8, backup 14, room air | 48.9 | 55.6 / 70.6 | 85.5 / 69.3 | 92.3 | 1.7 | 15.2 |
| D | S/T 18/8, backup 14, FiO₂ 0.28 | 49.2 | 57.8 / 74.6 | 95.6 / 90.9 | 0 | 1.1 | 13.4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = CPAP 12; B = CPAP 8, FiO₂ 0.32; C = S/T 18/8, backup 14; D = S/T 18/8, FiO₂ 0.28, backup 14. VentiVerse simulation output.*

## How this compares with real patients

The simulated patient has the features Kuklisova et al. associated with CPAP failure, daytime hypercapnia and nocturnal hypoxemia [3], and in the simulation CPAP at either pressure left the sleep PaCO₂ above 60 mmHg. Mansfield and Naughton reported that CPAP lowered PaCO₂ in overlap patients over months of use [2]; a single simulated night cannot show that slow change, which comes from a reset of the respiratory controller and of the bicarbonate. Chapter 27 compares the overlap presets with these studies and with the CPAP, KPAP and bilevel nights of the Predictive Examples article.

## Ventilation strategy: key takeaways

- A low AHI on CPAP does not mean the night is controlled. Measure CO₂ and saturation.
- Raising CPAP does not add ventilation once the airway is open.
- Oxygen on CPAP in a hypercapnic patient corrects the oximeter and worsens the CO₂.
- Bilevel adds ventilation; EPAP keeps the airway open. Most hypercapnic overlap patients also need oxygen for the lung.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Leak, arousals and the long-term changes in bicarbonate and chemosensitivity were not modeled.

## References

1. Marin JM, Soriano JB, Carrizo SJ, Boldova A, Celli BR. Outcomes in patients with chronic obstructive pulmonary disease and obstructive sleep apnea: the overlap syndrome. *American Journal of Respiratory and Critical Care Medicine*. 2010;182(3):325–331. doi:10.1164/rccm.200912-1869OC
2. Mansfield D, Naughton MT. Effects of continuous positive airway pressure on lung function in patients with chronic obstructive pulmonary disease and sleep disordered breathing. *Respirology*. 1999;4(4):365–370. doi:10.1046/j.1440-1843.1999.00206.x
3. Kuklisova Z, Tkacova R, Joppa P, Wouters E, Sastry M. Severity of nocturnal hypoxia and daytime hypercapnia predicts CPAP failure in patients with COPD and obstructive sleep apnea overlap syndrome. *Sleep Medicine*. 2017;30:139–145. doi:10.1016/j.sleep.2016.02.012
