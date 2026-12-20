# Starting Home NIV in Obesity Hypoventilation

### 52-year-old, 127 kg male


## The patient

The patient is 52, 170 cm tall and 127 kg (BMI 44). He has morning headaches, daytime sleepiness and swollen ankles. His awake room-air gas shows pH 7.33, PaCO₂ 57 mmHg, PaO₂ 63 mmHg and bicarbonate 30 mmol/L. Overnight oximetry shows SpO₂ below 90% for most of the night. The case asks for home bilevel NIV that brings his PaCO₂ under 50 mmHg without over-ventilating him.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 26 models obesity hypoventilation as a low resting lung volume, a heavy chest wall and a blunted response to CO₂. He needs pressure support for ventilation, EPAP for the small lung volume and the upper airway, and a backup rate for the hours when his own drive falls.

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as an 8-hour night in VentiVerse, asleep from the second hour. EPAP and IPAP are in cmH₂O.*

## What happened

The machine arrived from the supplier at the clinic default, S/T 10/5 with a backup of 10. On that setting the simulated patient's awake PaCO₂ was 52.0 mmHg; asleep it averaged 59.2 and peaked at 67.4 mmHg, with a mean sleep SaO₂ of 86%. Five centimeters of pressure support barely changed his own pattern.

### Attempt A: CPAP first

His referral read "obese, snores, likely OSA", so the first prescription was CPAP 10. His oximetry did not suggest obstruction, and the simulated night showed none (AHI 0.3/h). Without pressure support his breaths were 318 mL at 28/min. Awake PaCO₂ was 56.3 mmHg; asleep it averaged 65.8 and peaked at 73.5 mmHg, and the mean sleep SaO₂ was 80%. CPAP kept an open airway open. It did nothing for his ventilation.

### Attempt B: cautious bilevel

The next night he was switched to bilevel, but at 14/8 with a backup of 10 to keep the first night comfortable. That is a pressure support of 6 cmH₂O. The awake PaCO₂ was 50.8 mmHg and the sleep mean 57.4, with a mean sleep SaO₂ of 87%. He was still breathing for himself at 20/min, against his chest wall.

### Attempt C: fix it all at once

Frustrated, the team raised everything: 26/10 with a backup of 18. Pressure support of 16 cmH₂O gave breaths of 680 mL, every one of them a backup breath. His awake PaCO₂ fell to 25.4 mmHg and his sleep PaCO₂ to 28.1, with pH 7.62. The goal was under 50, not as low as possible. A bicarbonate of 30 mmol/L set for chronic hypercapnia leaves him alkalemic when the CO₂ falls this far.

### Final: the trial pressures

The team went back to pressures near the means used in the Pickwick trial: S/T 18/7, backup 15. Tidal volume was 492 mL at 15/min, and most breaths were backup breaths. Awake PaCO₂ was 44.7 mmHg, inside the 38–50 window; asleep it averaged 51.7. A check at 18/8 with a backup of 14 was close but not enough (awake 49.5, asleep 53.9), and he triggered more of his own breaths.

Ventilation was now fixed, but his mean sleep SaO₂ was only 89%, below 90% for 79% of the sleep time. Adding 28% oxygen to the same settings raised the sleep SaO₂ to 95% with none of the night below 90%. Because the backup rate was now doing the breathing, the oxygen raised the CO₂ only a little: awake 44.9 mmHg and sleep 53.8, against 44.7 and 51.7 without it.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Clinic default: S/T 10/5, backup 10 and at Final: S/T 18/7, backup 15: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 8-hour nights, asleep from the second hour, room air unless stated. Awake values are from the first hour; sleep values are over the sleep time. VT, rate and pH are means from hour 2 to hour 8.

| Setting | VT (mL) | Rate (/min) | Triggered (%) | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | pH | Sleep SaO₂ (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|---|---|
| Clinic default: S/T 10/5, backup 10 | 373 | 22.0 | 100 | 52.0 | 59.2 / 67.4 | 7.32 | 86.2 | 100 |
| A: CPAP 10 | 318 | 28.1 | 100 | 56.3 | 65.8 / 73.5 | 7.28 | 79.8 | 100 |
| B: S/T 14/8, backup 10 | 407 | 20.0 | 100 | 50.8 | 57.4 / 64.4 | 7.33 | 86.5 | 100 |
| C: S/T 26/10, backup 18 | 680 | 18.0 | 0 | 25.4 | 28.1 / 33.1 | 7.62 | 92.3 | 0 |
| Final: S/T 18/7, backup 15 | 492 | 15.1 | 13 | 44.7 | 51.7 / 56.8 | 7.37 | 89.0 | 79 |
| Check: S/T 18/8, backup 14 | 482 | 15.8 | 68 | 49.5 | 53.9 / 57.7 | 7.35 | 88.0 | 99 |
| Final + FiO₂ 0.28 | 481 | 15.0 | 1 | 44.9 | 53.8 / 62.2 | 7.35 | 95.1 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Clinic default = S/T 10/5, backup 10; A = CPAP 10; B = S/T 14/8, backup 10; C = S/T 26/10, backup 18; Final = S/T 18/7, backup 15; Check = S/T 18/8, backup 14; Final + FiO₂ 0.28 = S/T 18/7, FiO₂ 0.28, backup 15. VentiVerse simulation output.*

## How this compares with real patients

In the Pickwick trial of OHS patients without severe OSA, Masa et al. titrated bilevel NIV and compared it with lifestyle advice for 2 months. NIV lowered PaCO₂ by 6 mmHg (95% CI 4.2 to 7.7) and bicarbonate by 3.4 mmol/L, against 2.8 mmHg and 1.0 mmol/L with lifestyle advice [1]. The model's fall on the final setting, from 57 to 44.7 mmHg awake, is larger and immediate. The model has no mask leak, perfect adherence and an instant response, so it shows what the settings can do, not what the trial's patients achieved over 2 months.

Storre et al. found that adding AVAPS to bilevel S/T in OHS lowered transcutaneous PCO₂ during sleep further than bilevel S/T alone [2]. Either mode is acceptable in this case; the point is enough pressure support and a backup rate.

## Ventilation strategy: key takeaways

- OHS without obstruction is hypoventilation; CPAP does not treat it.
- A comfortable first night with little pressure support treats nothing.
- The goal is a PaCO₂ under 50, not as low as possible; a high bicarbonate leaves the patient alkalemic if the CO₂ falls too far.
- Fix ventilation first, then add oxygen for a low sleep SaO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over single 8-hour nights. The model has no mask leak, no change of body position and no slow recovery of CO₂ sensitivity, so the change seen in one night is not the change a patient shows over weeks.

## References

1. Masa JF, Corral J, Caballero C, Barrot E, Terán-Santos J, Alonso-\'Alvarez ML, et al. Non-invasive ventilation in obesity hypoventilation syndrome without severe obstructive sleep apnoea. *Thorax*. 2016;71(10):899–906. doi:10.1136/thoraxjnl-2016-208501
2. Storre JH, Seuthe B, Fiechter R, Milioglou S, Dreher M, Sorichter S, et al. Average volume-assured pressure support in obesity hypoventilation: a randomized crossover trial. *Chest*. 2006;130(3):815–821. doi:10.1378/chest.130.3.815
