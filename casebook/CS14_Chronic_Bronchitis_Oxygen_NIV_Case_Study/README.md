# Oxygen with Nocturnal NIV in Chronic Bronchitis

### 63-year-old, 78 kg male


## The patient

The patient from Case 13 has been using home NIV at IPAP 16, EPAP 4 and backup 12 on room air. His daytime PaCO₂ is 58 mmHg and his SaO₂ 82%. The home oximetry download shows most of the night below 90%. The case opens with him asleep on his machine.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Sleep desaturation in COPD is common even without apnea. Catterall et al. showed that the transient desaturations are mostly due to hypoventilation in REM sleep, not to sleep apnea [1], and Tárrega et al. found that nocturnal hypoventilation was frequent in hypercapnic patients on long-term oxygen [2]. The case asks for an oxygen bleed-in that keeps asleep SaO₂ at or above 88% and PaCO₂ below 64 mmHg.

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as an 8-hour night in VentiVerse, with sleep beginning after the first hour.*

## What happened

### Attempt A: the NIV will take care of it

The ventilation team reasons that NIV is already lowering his CO₂ and that oxygenation will follow once he has adapted. They leave the room-air prescription and plan to recheck in a month.

The run showed why the oximetry was abnormal. Asleep, SaO₂ averaged 83.9%, its nadir was 69% and it was below 90% for 99% of sleep. Sleep PaCO₂ averaged 56.6 mmHg. The NIV was controlling his CO₂, but his oxygenation needed oxygen.

### Attempt B: fix the oximetry decisively

The next clinician adds oxygen to a fraction of 0.40, to be sure. Asleep, SaO₂ averaged 98.4% with a nadir of 96.8%. Sleep PaCO₂ averaged 61.6 mmHg and peaked at 77.4 mmHg. The CO₂ cost was the same as at the lower fraction in attempt C, but the high saturation means the oximeter can no longer warn of hypoventilation. At 98%, a further rise in PaCO₂ would not show on the overnight oximetry.

### Attempt C: modest oxygen with the NIV

At FiO₂ 0.28 with the same NIV, sleep SaO₂ averaged 94.3% with a nadir of 88.7% and only 3.9% of sleep below 90%. Sleep PaCO₂ averaged 61.5 mmHg, 5 mmHg above the room-air night and inside the case's limit of 64 mmHg.

### Attempt D: lower pressures once oxygen is added

To improve comfort, IPAP was lowered to 14 and the backup to 10, keeping FiO₂ 0.28. Saturation was similar (93.8%, 1.6% of sleep below 90%), but sleep PaCO₂ rose to 63.1 mmHg, close to the limit, and every breath was now triggered by the patient. The oxygen did not reduce the need for ventilatory support.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 16/4, backup 12 and at Attempt C: S/T 16/4, FiO₂ 0.28, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 8-hour nights.** Sleep values cover the 7 hours after sleep onset. "Triggered" is the percentage of breaths started by the patient during sleep.

| Run | IPAP/EPAP, backup, FiO₂ | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep PaCO₂ mean / peak (mmHg) | Awake PaCO₂ (mmHg) | Triggered (%) | Sleep effort (% max) |
|---|---|---|---|---|---|---|---|
| A | 16/4, 12, 0.21 | 83.9 / 69.2 | 99.1 | 56.6 / 69.2 | 52.1 | 88 | 17.7 |
| B | 16/4, 12, 0.40 | 98.4 / 96.8 | 0 | 61.6 / 77.4 | 51.8 | 85 | 18.1 |
| C | 16/4, 12, 0.28 | 94.3 / 88.7 | 3.9 | 61.5 / 77.3 | 51.9 | 84 | 17.8 |
| D | 14/4, 10, 0.28 | 93.8 / 88.7 | 1.6 | 63.1 / 77.4 | 53.5 | 100 | 24.1 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 16/4, backup 12; B = S/T 16/4, FiO₂ 0.40, backup 12; C = S/T 16/4, FiO₂ 0.28, backup 12; D = S/T 14/4, FiO₂ 0.28, backup 10. VentiVerse simulation output.*

## How this compares with real patients

Catterall et al. found that the sleep desaturations of COPD come mainly from hypoventilation in REM sleep [1]; in the simulation the deepest dips on room air also fell in sleep, with a nadir of 69%. Tárrega et al. found nocturnal hypoventilation in hypercapnic patients on long-term oxygen even when their daytime gases were stable [2]. The simulated sleep PaCO₂ rose by about 5 mmHg when oxygen was added, and its peaks reached 77 mmHg on every oxygen setting. Chapter 42 compares the chronic bronchitis preset with these studies.

## Ventilation strategy: key takeaways

- NIV treats the CO₂; it does not guarantee oxygenation in a patient with ventilation–perfusion mismatch. Check the night oximetry on NIV.
- Add the least oxygen that keeps the night above 88%. More oxygen hides hypoventilation from the oximeter without improving it.
- Expect sleep PaCO₂ to rise a few mmHg when oxygen is added, and measure it.
- Do not lower the pressure support because oxygen has been added; the two treat different problems.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Leak, arousals and changes over weeks of treatment were not modeled. The oxygen was given as a fraction at the mask, not as a flow entrained into a leaking circuit.

## References

1. Catterall JR, Douglas NJ, Calverley PMA, Shapiro CM, Brezinova V, Brash HM, Flenley DC. Transient hypoxemia during sleep in chronic obstructive pulmonary disease is not a sleep apnea syndrome. *American Review of Respiratory Disease*. 1983;128(1):24–29. doi:10.1164/arrd.1983.128.1.24
2. Tárrega J, Ant\'on A, G\"uell R, Mayos M, Samolski D, Mart\'i S, Farrero E, Sanchis J. Predicting nocturnal hypoventilation in hypercapnic chronic obstructive pulmonary disease patients undergoing long-term oxygen therapy. *Respiration*. 2011;82(1):4–9. doi:10.1159/000321372
