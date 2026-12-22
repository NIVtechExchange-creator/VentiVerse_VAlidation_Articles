# ALS on Volume-Targeted Noninvasive Ventilation

### 66-year-old female (Diaz-Abad and Brown, 2014)

## The published patient

A 66-year-old woman had mild bulbar symptoms, then a right foot drop, and was diagnosed with ALS 11 months after onset. Over the next months her vital capacity fell from 79% to 38% of predicted and her inspiratory pressure from −28 to −19 cmH₂O. Her PaCO₂ was 53 mmHg, and polysomnography showed hypoventilation in sleep. She went home on volume-targeted bilevel ventilation (AVAPS), and her ventilator data were downloaded every week for 15 weeks [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1]. Values are FVC (% predicted) and MIP (cmH₂O). Ventilator values are the means of the weekly downloads.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The paper gives sex, age, BMI, four pairs of vital capacity and inspiratory pressure, two blood gases and the ventilator settings. The model needs a height: 156 cm is the height at which 2.22 L is 79% of her predicted value, and her BMI of 23.4 then gives 57 kg. Expiratory pressure (70 cmH₂O) and bicarbonate (27.3 mmol/L, a chronic compensation) were assumed. At each visit the inspiratory pressure was set to the published value and lung compliance was fitted so that the upright vital capacity matched the published one. The runs are supine, as she was studied recumbent.

![Settings](fig_settings.png)

*Figure 2. The visits and settings simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

### A: visit 3, before NIV

Awake, the model's PaCO₂ was 51.1 mmHg, against the published 53. Asleep in NREM sleep it rose to 56.3 mmHg, with an end-tidal CO₂ averaging 52 mmHg and reaching 57; her study showed a baseline of 46 and a maximum of 57. In NREM sleep the model's saturation averaged 92.8%, against her 95%. The model also has REM sleep, which her study did not record: there PaCO₂ reached 62.0 mmHg and saturation was below 90% for 65% of the time.

### B: AVAPS, target 320 mL

In sleep the device in the model settled at an IPAP of 12.4 cmH₂O; her downloads averaged 12.4 (11.9–12.9). Minute ventilation was 4.6 L/min against her 4.4. The breaths were shaped differently: the model delivered 327 mL at 14.2/min and triggered 20% of them, while she breathed 265 mL at 19.5/min and triggered 78%. PaCO₂ fell to 48.7 mmHg in sleep.

### C: AVAPS, target 370 mL, backup 18

The model's IPAP in sleep was 13.9 cmH₂O, against her 14.2 (13.5–15.0). It delivered the 370 mL target on every breath, and every breath was a backup breath: 18.0/min, none triggered. Minute ventilation was 6.7 L/min, inside her range of 5.9–7.1, but PaCO₂ fell to 36.4 mmHg awake and 31.7 mmHg asleep, pH 7.54. She went on triggering 43–63% of breaths at 20–24/min with tidal volumes of 310–354 mL.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs A, B and C about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on run C.** With a backup rate of 18/min and the full 370 mL on every breath, the model's alveolar ventilation is more than she needs, so PaCO₂ falls below the level that drives her own breathing and she stops triggering. Her real downloads show a smaller volume, 337 mL on average, delivered through a total leak of 35–38 L/min. The model had no leak in these runs.

## Published versus VentiVerse

![Published versus VentiVerse, AVAPS 320](fig_compare.png)

*Figure 4. Run B (AVAPS, target 320 mL) in sleep against the mean of her weeks 1–6 downloads (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![Published versus VentiVerse, AVAPS 370](fig_compare2.png)

*Figure 5. Run C (AVAPS, target 370 mL) in sleep against the mean of her weeks 10–15 downloads (dashed line). VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | VE (L/min) | IPAP (cmH₂O) | Triggered (%) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|---|
| A, awake | 51.1 | 7.34 | 94.9 | 21.3 | 265 | 5.6 | — | 100 | 0 |
| A, asleep (NREM) | 56.3 | 7.30 | 92.8 | 25.9 | 226 | 5.8 | — | 100 | 0 |
| A, REM | 62.0 | 7.27 | 89.4 | 32.9 | 182 | 6.0 | — | 100 | 65 |
| B, awake | 45.8 | 7.39 | 96.3 | 14.2 | 355 | 5.1 | 12.0 | 35 | 0 |
| B, asleep | 48.7 | 7.36 | 95.6 | 14.2 | 327 | 4.6 | 12.4 | 20 | 0 |
| C, awake | 36.4 | 7.49 | 98.0 | 18.0 | 370 | 6.7 | 13.1 | 0 | 0 |
| C, asleep | 31.7 | 7.54 | 98.5 | 18.0 | 370 | 6.7 | 13.9 | 0 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs A, B and C. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **The untreated patient matches.** Awake PaCO₂ is within 2 mmHg of the published value, and NREM end-tidal CO₂ lies in her recorded range.
- **The device pressure matches.** On both of her AVAPS settings the model's IPAP is within 0.5 cmH₂O of her weekly means, and minute ventilation is within 5–10%.
- **The breathing pattern does not.** The model takes larger, slower and mostly machine-timed breaths; she took smaller, faster, mostly triggered breaths. The model holds the target volume exactly, with no leak; her device averaged 265 mL against a 320 mL target.
- **The later setting over-ventilates in the model.** With backup 18/min the model is captured and alkalotic, while she kept triggering. Leak and the volume she actually received are the most likely reasons, and they are not in these runs.

## Limitations

The values are VentiVerse simulation output from one deterministic patient. Height, expiratory pressure and bicarbonate were assumed. Her blood gases were measured on room air before NIV; none were reported on NIV. The model had no mask leak. Her sleep study had no REM sleep, while the model's night does.

## References

1. Diaz-Abad M, Brown JE. Use of volume-targeted non-invasive bilevel positive airway pressure ventilation in a patient with amyotrophic lateral sclerosis. *J Bras Pneumol*. 2014;40(4):443–447. doi:10.1590/S1806-37132014000400013
