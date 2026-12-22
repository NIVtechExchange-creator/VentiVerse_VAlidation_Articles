# ALS with Positional Desaturation in Sleep

### 62-year-old male (Sanna et al., 2026)

## The published patient

A 62-year-old man with spinal-onset ALS had orthopnea, preferred to sleep on his right side and was very sleepy by day. His sitting blood gas was normal apart from mild hypoxemia. A home sleep study showed no apneas, but when he turned onto his back his saturation fell progressively and his chest and abdomen moved fully out of phase, a sign of diaphragm weakness. Turning back onto his side corrected both. He was started on bilevel ventilation [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1]. Strength and vital capacity were not reported.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

No strength or vital capacity was reported, so the model used the VentiVerse ALS limb-onset defaults: inspiratory pressure 50% and expiratory pressure 60% of predicted (47 and 74 cmH₂O), and lung compliance 95% of normal. Height was assumed to be 175 cm, and his BMI of 25 then gives 77 kg. Bicarbonate was set to his measured 27 mmol/L. The emphysema was not represented. The same patient was run upright, on his right side and supine, and supine on the NIV settings he was started on.

![Settings](fig_settings.png)

*Figure 2. The positions and settings simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep, in the stated position throughout.*

## What happened

### A: awake, upright

The model's PaCO₂ was 48.3 mmHg against his 45, and its PaO₂ 84 mmHg against his 79. Its saturation was 95.5% (his 97%) and pH 7.36 (his 7.41).

### B and C: asleep on the right side and supine

The model hypoventilated in sleep in both positions, and almost equally. On the right side sleep PaCO₂ was 55.7 mmHg and saturation was below 90% for 6.3% of the night; supine the values were 55.2 mmHg and 5.4%. In both, the low saturations came in REM sleep. He desaturated only on his back.

### D: S/T 8/4, supine

Awake on his NIV settings the model breathed 423 mL at 15.1/min with a saturation of 95.4%; at his adaptation session he breathed 500 mL at 14/min with an SpO₂ of 96%. Asleep, the time below 90% fell to 0.1% and 52% of breaths were triggered.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs A, C and D about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on runs B and C.** VentiVerse changes lung and chest-wall compliance with posture, and its vital capacity falls from 79% of predicted upright to 70% supine. It does not move the abdominal contents against a weak diaphragm, which is what makes the supine position worse in diaphragm weakness and causes the paradoxical breathing he showed. That is why the model cannot tell his two positions apart.

## Published versus VentiVerse

![Published versus VentiVerse, awake](fig_compare.png)

*Figure 4. Run A, awake and upright (hour 2), against his sitting room-air blood gas (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![Published versus VentiVerse, NIV](fig_compare2.png)

*Figure 5. Run D, awake on S/T 8/4 (hour 2), against his adaptation session (dashed line). VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | Lowest SaO₂ (%) | RR (/min) | VT (mL) | Triggered (%) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|---|
| A, awake upright | 48.3 | 84 | 7.36 | 95.5 | 95 | 13.9 | 466 | 100 | 0.0 |
| B, asleep | 55.7 | 77 | 7.30 | 92.7 | 86 | 18.2 | 355 | 100 | 6.3 |
| B, REM | 59.6 | 73 | 7.27 | 90.6 | 86 | 22.3 | 278 | 100 | 21.1 |
| C, asleep | 55.2 | 77 | 7.31 | 92.9 | 86 | 17.7 | 359 | 100 | 5.4 |
| C, REM | 59.3 | 73 | 7.28 | 90.8 | 86 | 21.9 | 272 | 100 | 20.9 |
| D, awake | 48.2 | 84 | 7.36 | 95.4 | 93 | 15.1 | 423 | 19 | 0.0 |
| D, asleep | 53.2 | 79 | 7.32 | 93.8 | 90 | 16.1 | 388 | 52 | 0.1 |
| D, REM | 56.1 | 76 | 7.30 | 92.5 | 90 | 18.7 | 370 | 94 | 0.4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs B, C and D. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **Awake, the model is close but slightly hypercapnic.** PaCO₂ is about 3 mmHg above his, with strength set from defaults because his was not measured.
- **On his NIV settings the breathing pattern matches.** Rate and saturation agree; the model's tidal volume is about 15% smaller.
- **The model misses his positional desaturation.** It predicts REM hypoventilation in any position, while he desaturated only on his back. Representing the supine load on a weak diaphragm is a model change still to be made.

## Limitations

The values are VentiVerse simulation output from one deterministic patient. Strength, height and lung compliance were assumed; emphysema was not represented. His sleep study recorded saturation and breathing movements, not blood gases, so the model's sleep PaCO₂ has no published comparison.

## References

1. Sanna C, Sanna M, Borghero G, Redolfi S. Noninvasive ventilation in patients with amyotrophic lateral sclerosis: is home sleep apnea testing a useful tool for initiating noninvasive ventilation? *Multidiscip Respir Med*. 2026;21:1088. doi:10.5826/mrm.2026.1088
