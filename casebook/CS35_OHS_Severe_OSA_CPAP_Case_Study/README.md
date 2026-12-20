# Obesity Hypoventilation with Severe Sleep Apnea

### 52-year-old, 127 kg male


## The patient

The patient is 52, 170 cm tall and 127 kg (BMI 44). He is sleepy all day and snores loudly. Polysomnography shows an apnea–hypopnea index of about 60/h with repeated obstructive desaturations. Awake, his PaCO₂ is 55 mmHg with pH 7.30 and bicarbonate 27 mmol/L. He is stable and has no other lung disease. The case asks for his first home treatment, titrated overnight.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 26 describes two patterns of obesity hypoventilation. In one, the problem is mostly hypoventilation. In the other, repeated upper-airway obstruction during sleep is a large part of it. He has the second.

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, asleep from the first hour. CPAP is in cmH₂O.*

## What happened

The untreated night in the simulation reproduced his study. The AHI was 64/h, the SaO₂ nadir 59% and the mean sleep SaO₂ 76%. The obstructions kept waking him, so he slept only 3.0 of the 5 hours in bed. His awake PaCO₂ was 54.5 mmHg.

### Attempt A: oxygen alone

The desaturations looked like the problem, and home oxygen is quicker to arrange than a titration night. On 28% oxygen, the mean sleep SaO₂ rose to 85%, but the AHI stayed at 63/h and the nadir at 61%. His awake PaCO₂ rose to 64.0 mmHg, and the late-night peak reached 80 mmHg. Oxygen treated the number on the oximeter, not the airway.

### Attempt B: a low CPAP for comfort

CPAP 6 was chosen so that the first night would be easy. It abolished the obstruction (AHI 0.2/h), raised the nadir to 66% and gave him 4.9 hours of sleep. Awake PaCO₂ fell slightly, to 53.7 mmHg. But his mean sleep SaO₂ was only 82%.

### Final: CPAP 10

The pressure was raised to 10 cmH₂O, a level more typical for a 127 kg man. The AHI stayed at 0.2/h, the nadir rose to 72% and his awake PaCO₂ was 52.9 mmHg, meeting the case's goal. A check at CPAP 14 added nothing: the nadir was 70% and the awake PaCO₂ 52.2 mmHg.

On every CPAP level, the mean sleep PaCO₂ was 63–64 mmHg, higher than on the untreated night. That is not because CPAP made his breathing worse. Untreated, he spent much of the night awake or in light sleep; on CPAP, he slept, and sleep exposed his hypoventilation. The model has no slow recovery of CO₂ sensitivity after weeks of treatment, so a single simulated night cannot show the later fall in daytime PaCO₂ that the trials report.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Untreated: room air and at Final: CPAP 10: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 6-hour nights, asleep from the first hour. Awake values are from the first hour; sleep values are over the sleep time.

| Setting | AHI (/h) | Sleep time (h) | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean (%) | SaO₂ nadir (%) |
|---|---|---|---|---|---|---|
| Untreated | 64.2 | 3.0 | 54.5 | 55.5 / 73.1 | 76.1 | 58.8 |
| A: oxygen alone, FiO₂ 0.28 | 62.5 | 3.0 | 64.0 | 66.0 / 80.2 | 85.2 | 60.7 |
| B: CPAP 6 | 0.2 | 4.9 | 53.7 | 63.5 / 74.9 | 81.8 | 66.1 |
| Final: CPAP 10 | 0.2 | 4.6 | 52.9 | 62.6 / 71.2 | 81.8 | 72.4 |
| Check: CPAP 14 | 0.0 | 4.9 | 52.2 | 63.6 / 72.7 | 79.5 | 70.4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Untreated = room air; A = oxygen alone, FiO₂ 0.28; B = CPAP 6; Final = CPAP 10; Check = CPAP 14. VentiVerse simulation output.*

## How this compares with real patients

In the Pickwick study, CPAP and noninvasive ventilation both improved symptoms and polysomnographic measures more than lifestyle advice in OHS with severe OSA; noninvasive ventilation gave the largest improvement in PaCO₂, but the difference from CPAP was not significant [1]. In the long-term follow-up of the same patients, CPAP and noninvasive ventilation had similar hospitalization rates over a median of 5.4 years [2]. The ATS guideline suggests CPAP rather than noninvasive ventilation as first-line treatment for stable ambulatory patients with OHS and severe OSA [3].

The simulation agrees on the airway: CPAP 6–14 abolished the obstruction and restored sleep. It does not reproduce the daytime improvement, which in the trials develops over weeks to months. The persistent low sleep SaO₂ on CPAP in the model is the pattern for which bilevel is usually considered.

## Ventilation strategy: key takeaways

- In OHS with severe OSA, start with CPAP titrated to abolish the obstruction.
- Oxygen alone raises the saturation and the CO₂, and leaves the obstruction.
- A low "comfort" CPAP may still leave the nadir low; titrate to the patient.
- Recheck the awake gas after 2–3 months; persistent hypercapnia or low sleep SaO₂ on CPAP is a reason to change to bilevel.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over single 6-hour nights. The model has no slow recovery of CO₂ sensitivity, no mask leak and no position-dependent obstruction, and arousals follow the model's own rules rather than a scored study.

## References

1. Masa JF, Corral J, Alonso ML, Ordax E, Troncoso MF, Gonzalez M, et al. Efficacy of different treatment alternatives for obesity hypoventilation syndrome. Pickwick study. *American Journal of Respiratory and Critical Care Medicine*. 2015;192(1):86–95. doi:10.1164/rccm.201410-1900OC
2. Masa JF, Mokhlesi B, Ben\'itez I, Gomez de Terreros FJ, Sánchez-Quiroga M, Romero A, et al. Long-term clinical effectiveness of continuous positive airway pressure therapy versus non-invasive ventilation therapy in patients with obesity hypoventilation syndrome: a multicentre, open-label, randomised controlled trial. *The Lancet*. 2019;393(10182):1721–1732. doi:10.1016/S0140-6736(18)32978-7
3. Mokhlesi B, Masa JF, Brozek JL, Gurubhagavatula I, Murphy PB, Piper AJ, et al. Evaluation and management of obesity hypoventilation syndrome. An official American Thoracic Society clinical practice guideline. *American Journal of Respiratory and Critical Care Medicine*. 2019;200(3):e6–e24. doi:10.1164/rccm.201905-1071ST
