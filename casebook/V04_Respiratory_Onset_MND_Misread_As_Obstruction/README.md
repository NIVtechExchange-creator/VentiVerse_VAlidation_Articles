# Respiratory-Onset MND Misread as Obstructive Disease

### Woman, 78 years (Kordi, 2026)

## The published patient

For two years a 78-year-old lifelong non-smoker was treated for breathlessness as small-airways disease. Her spirometry was obstructive, her chest radiograph showed large lungs, and her low vital capacity was put down to air trapping. She lost 30 kg. When she was admitted, a venous gas showed compensated hypercapnia, pCO₂ 56.0 mmHg with a bicarbonate of 39.4 mmol/L, and that too was attributed to obstruction. During the admission she hypoventilated, her FVC was found to be about 0.73 L, and fasciculations and brisk reflexes led to a diagnosis of motor neuron disease. After an acute deterioration (pCO₂ 123.8 mmHg, pH 7.154) she was started on NIV, and at follow-up on nocturnal NIV her daytime gas was normal: pCO₂ 40.6 mmHg, pH 7.42, bicarbonate 26.3 mmol/L [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1]. pCO₂ values were converted from kPa (× 7.50).*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The paper gives her age, weight, FVC and three blood gases, but no MIP, MEP or ventilator settings. She was modelled as a 160 cm, 45 kg woman with an anatomical dead space of 2.2 mL/kg and an MEP of 40% of predicted. Two strengths bracket the unknown MIP: 15% of predicted (9 cmH₂O) and 30% (18 cmH₂O). In runs A–F the app fitted lung compliance so that the upright vital capacity equals her 0.73 L (MIP 9 cmH₂O, compliance 76 mL/cmH₂O; MIP 18 cmH₂O, compliance 59 mL/cmH₂O). Runs G and H keep normal lungs at MIP 30% (MIP 18 cmH₂O, compliance 122 mL/cmH₂O). Admission runs use her bicarbonate of 39.4 mmol/L, and follow-up runs her 26.3. Her NIV settings were not reported, so run C uses S/T 14/5 with a backup rate of 12, a common starting point in ALS.

![Settings](fig_settings.png)

*Figure 2. The patients and settings simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep, lying supine.*

## What happened

### Admission: is the CO₂ from her lungs or her muscles?

With MIP 15% (run A) the model cannot sustain her. In the first 10 minutes PaCO₂ is 66.2 mmHg; in hour 2 it is 92.1 mmHg with a saturation of 44.0%, a rate of 39/min and a tidal volume of 113 mL. PaCO₂ passes 100 mmHg at 1.5 hours and reaches the model's ceiling of 120 mmHg at 1.7 hours. On 28% oxygen (run B) the saturation stays at 96.3% while PaCO₂ is 73.9 mmHg in hour 2 and 84.3 mmHg asleep; it passes 100 mmHg at 4.6 hours.

With MIP 30% (run E) she holds a steady PaCO₂ of 65.5 mmHg awake and 68.9 mmHg asleep, at pH 7.39. Normal lungs at the same strength (run G) give almost the same, 64.6 mmHg.

### NIV and follow-up

On S/T 14/5 with her follow-up bicarbonate (run C), PaCO₂ is 36.7 mmHg awake and 34.6 mmHg asleep, at a tidal volume of 397 mL. Off NIV at follow-up, MIP 15% fails again (run D: PaCO₂ passes 100 mmHg at 1.9 hours), while MIP 30% gives an awake PaCO₂ of 48.9 mmHg with stiff lungs (run F) and 46.3 mmHg with normal lungs (run H).

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs A, E, C and F about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on run A.** At MIP 15% each breath is about 170 mL in the first minutes. With dead space fixed at about 100 mL, the rate has to rise to hold alveolar ventilation, and a 9 cmH₂O muscle tires at that rate. Tidal volume then falls further, alveolar ventilation falls and PaCO₂ climbs to the model's ceiling. That is the model's version of her deterioration; 120 mmHg is the model's limit, not a prediction of a value she would reach.

## Published versus VentiVerse

![Published versus VentiVerse, admission](fig_compare.png)

*Figure 4. Admission. Runs E and G in hour 2 against her venous gas and SpO₂ (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![Published versus VentiVerse, deterioration](fig_compare2.png)

*Figure 5. Acute deterioration. Runs A and B in hours 6–8 against her deterioration ABG (dashed line). VentiVerse simulation output.*

![Published versus VentiVerse, follow-up](fig_compare3.png)

*Figure 6. Follow-up. Runs C, F and H in hour 2 against her follow-up ABG (dashed line). VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. Runs A and D are not shown asleep because they reach the model's ceiling. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|
| A, awake | 92.1 | 33 | 7.25 | 44.0 | 39 | 113 | 100 |
| B, awake | 73.9 | 103 | 7.34 | 96.3 | 27 | 166 | 0 |
| B, asleep | 84.3 | 92 | 7.28 | 93.4 | 31 | 136 | 0 |
| E, awake | 65.5 | 66 | 7.39 | 89.8 | 19 | 204 | 56 |
| E, asleep | 68.9 | 62 | 7.37 | 86.9 | 23 | 175 | 99 |
| G, awake | 64.6 | 67 | 7.40 | 90.4 | 13 | 256 | 31 |
| C, awake | 36.7 | 97 | 7.47 | 98.0 | 12 | 397 | 0 |
| C, asleep | 34.6 | 99 | 7.49 | 98.2 | 12 | 377 | 0 |
| D, awake | 71.2 | 59 | 7.19 | 72.8 | 40 | 130 | 72 |
| F, awake | 48.9 | 85 | 7.34 | 95.5 | 22 | 220 | 0 |
| F, asleep | 54.8 | 79 | 7.30 | 93.3 | 26 | 184 | 5 |
| H, awake | 46.3 | 88 | 7.37 | 96.2 | 17 | 258 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 7. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **Her hypercapnia comes from her muscles, not her lungs.** With MIP 30%, stiff lungs fitted to her FVC (E) and normal lungs (G) give almost the same PaCO₂. Strength decides whether she is stable or failing.
- **The model reproduces the deterioration.** At MIP 15% unsupported breathing fails on room air and on 28% oxygen, as she did. Oxygen keeps the saturation up while PaCO₂ rises, which hides the failure from the oximeter.
- **NIV corrects it.** On S/T 14/5 the model's PaCO₂ is close to, and a little below, her follow-up 40.6 mmHg.
- **Admission does not match exactly.** The stable model (E) has a higher PaCO₂ and a lower saturation than her venous gas and SpO₂ of 97%. Her pH of 7.46 also means her bicarbonate was higher than her CO₂ alone explains, which the authors remark on; the model holds the bicarbonate fixed and lets pH follow the CO₂.
- **Off NIV at follow-up, the model is more hypercapnic than she was.** Her daytime PaCO₂ of 40.6 mmHg is lower than any unsupported run. This is consistent with NIV having improved her daytime ventilation in ways the model does not represent, such as resetting the CO₂ set point.

## Limitations

Strength, height, expiratory strength, dead space and NIV settings were assumed. The admission gas was venous, while the model reports arterial values. Her spirometric obstruction was not added to the model. The values are VentiVerse simulation output from one deterministic patient.

## References

1. Kordi Y, Ismail M, Estabrook E. When hypercapnia misleads: a case of respiratory-onset motor neuron disease. *Cureus*. 2026;18(10):e117375. doi:10.7759/cureus.117375
