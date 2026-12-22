# Over-Ventilating a COPD Exacerbation

### 67-year-old, 70 kg male

## The patient

A 67-year-old man with GOLD stage IV COPD arrives in an exacerbation. He is already on noninvasive ventilation at S/T 14/6 with FiO₂ 0.28, his bicarbonate is 31 mEq/L from months of chronic hypercapnia, and his presenting gas is a partly compensated respiratory acidosis. A registrar manages him over the next few hours. Two of the decisions are wrong, and the second one stops him breathing.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

A COPD exacerbation is an acute worsening of dyspnea, cough and sputum, most often triggered by viral or bacterial infection. The physiological core is a sudden rise in airway resistance and expiratory flow limitation in a patient who already has little ventilatory reserve. The breathing pattern becomes rapid and shallow, expiration is cut short before the lung empties, and air is trapped. Trapped air raises end-expiratory lung volume, creates intrinsic PEEP and flattens the diaphragm, so each breath costs more effort while delivering less alveolar ventilation.

When the load exceeds the capacity of the respiratory muscles, PaCO₂ rises faster than the kidneys can buffer it and acute respiratory acidosis develops. Many patients with severe COPD live with a chronically raised PaCO₂ and a compensating bicarbonate. The clinical question is therefore whether the acute component is producing acidemia, and whether it is improving with treatment.

*From Chapter 41 (Acute Exacerbation of COPD).*

Chronic hypercapnia also moves the chemoreflex. With a bicarbonate of 31 mEq/L, the CO₂ at which drive falls to zero sits near 50 mmHg rather than near 40, so a PaCO₂ that looks normal on the chart is below this patient's apneic threshold.

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2–3 hours. Pressures are in cmH₂O.*

## What happened

### Found: S/T 14/6, FiO₂ 0.28

The settings the simulation hands over are not enough for this exacerbation. The presenting PaCO₂ of 62 mmHg climbs to 73 mmHg (pH 7.25), the rate rises to 26/min on a tidal volume of only 283 mL, intrinsic PEEP reaches 4.0 cmH₂O and the muscles work at 21% of capacity. SaO₂ is 92.3%.

### Attempt A: FiO₂ raised to 0.40

Alarmed by the saturation, the registrar raises FiO₂ to 0.40. PaO₂ overshoots to 137 mmHg and SaO₂ to 98.0%, well above the 88–92% target for COPD. PaCO₂ does not improve (74.6 mmHg): oxygen treats the number, not the load.

### Attempt B: the drugs that were missing

Salbutamol, ipratropium and an intravenous corticosteroid are given. This is the step that treats the exacerbation. Airway resistance falls, so the same pressure support delivers 386 mL instead of 304 mL, the rate falls to 14/min, intrinsic PEEP falls to 1.1 cmH₂O, effort falls from 21% to 6% of capacity, and PaCO₂ falls to 70.1 mmHg.

### Attempt C: pressure support raised to 14

Still unhappy with the dyspnea, the registrar raises pressure support from 8 to 14 cmH₂O. The tidal volume rises to 605 mL and PaCO₂ falls to 40.7 mmHg with a pH of 7.49. That is the trap: the bicarbonate is still 31, so the pH is now alkalotic, the PaCO₂ is below the shifted apneic threshold, muscle pressure falls to zero and 100% of breaths are machine breaths. The patient has stopped breathing for himself, on a mask.

### Final: back to FiO₂ 0.28 and a pressure support of 8

With the support and the oxygen returned to where they started, PaCO₂ rises to 70.5 mmHg, the pH returns to 7.27, SaO₂ settles at 94.3% and drive comes back: machine breaths fall from 100% to 63% and the muscles again work at 5% of capacity. Recovery is not instant, because the bicarbonate cannot be excreted in minutes.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on the settings as found and after pressure support was raised to 14: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 and 60 seconds after each change. VentiVerse simulation output.*

**A note on the numbers in Figure 3.** The tidal volume of 283 mL looks small for a pressure support of 8 cmH₂O. It is the expected consequence of the mechanics shown beside it. Airway resistance is 20 cmH₂O/L/s against a compliance of 109 mL/cmH₂O, so the expiratory time constant is about 2.2 s, while the whole breath lasts 2.3 s at a rate of 26/min and expiration gets only part of that. The lung therefore never empties, intrinsic PEEP reaches 4.0 cmH₂O, and the muscles spend that pressure before any of the support moves gas. The dead-space fraction rises to 75% and alveolar ventilation falls to 1.9 L/min, which is why PaCO₂ climbs rather than falls on these settings. Published tidal volumes in this situation are larger, 350–500 mL at rates of 24–30/min; the model reaches the same alveolar hypoventilation through a faster, shallower pattern.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Effort is peak muscle pressure as a percentage of capacity; machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | V̇E (L/min) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found | 92.3 | 85 | 73.5 | 7.25 | 26 | 283 | 7.5 | 21 | 0 |
| A | 98.0 | 137 | 74.6 | 7.24 | 24 | 304 | 7.3 | 21 | 0 |
| B | 98.6 | 150 | 70.1 | 7.26 | 14 | 386 | 5.4 | 6 | 57 |
| C | 99.7 | 181 | 40.7 | 7.49 | 12 | 605 | 7.3 | 0 | 100 |
| Final | 94.3 | 92 | 70.5 | 7.27 | 13 | 387 | 5.2 | 5 | 63 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = S/T 14/6 with FiO₂ 0.28, A = FiO₂ 0.40, B = drugs added, C = pressure support 14, Final = pressure support 8 with FiO₂ 0.28. VentiVerse simulation output.*

## How this compares with real patients

The renal compensation in this patient follows the measured relationship: Schwartz and colleagues found bicarbonate rises about 0.35 mEq/L for each mmHg of chronic PaCO₂ elevation [1], which for a PaCO₂ of 62 predicts about 31.7 mEq/L, close to the 31 the case specifies. British Thoracic Society guidance sets the saturation target in hypercapnic COPD at 88–92% [2], and the simulated FiO₂ of 0.40 takes the patient to 98%, outside it. Austin and colleagues found that titrated oxygen in the ambulance halved mortality compared with high-flow oxygen [3]. Post-hypercapnic alkalosis with loss of drive is the mechanism behind a common weaning failure on noninvasive ventilation [4].

## Ventilation strategy: key takeaways

- **Treat the exacerbation, not the number.** The drugs lowered PaCO₂ by 5 mmHg and cut effort by two thirds; the oxygen changed nothing but the saturation.
- **Target the patient's own baseline.** In a chronic retainer, aim at a PaCO₂ near his usual value, not at 40 mmHg. Here a pressure support of 14 produced a pH of 7.49 and apnea.
- **Watch the triggering, not only the gas.** The first sign of over-ventilation is that the patient stops triggering: machine breaths rose to 100%.
- **Keep SpO₂ at 88–92%.** Oxygen that pushes PaO₂ to 137 mmHg offers no benefit and loses hypoxic pulmonary vasoconstriction.
- **Recovery takes hours.** Bicarbonate is excreted over 24–72 hours, so after an episode of over-ventilation the patient stays vulnerable to it.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. In the model the drugs reach full effect within minutes, whereas clinically bronchodilation takes 5–15 minutes. There is no mask leak, no secretion burden and no change in drug effect over the hours.

## References

1. Schwartz WB, Brackett NC, Cohen JJ. The response of extracellular hydrogen ion concentration to graded degrees of chronic hypercapnia. *J Clin Invest*. 1965;44(2):291–301. doi:10.1172/JCI105143
2. O'Driscoll BR, Howard LS, Earis J, Mak V. BTS guideline for oxygen use in adults in healthcare and emergency settings. *Thorax*. 2017;72(Suppl 1):ii1–ii90. doi:10.1136/thoraxjnl-2016-209729
3. Austin MA, Wills KE, Blizzard L, Walters EH, Wood-Baker R. Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting. *BMJ*. 2010;341:c5462. doi:10.1136/bmj.c5462
4. Jubran A, Grant BJB, Duffner LA, et al. Effect of pressure support vs unassisted breathing through a tracheostomy collar on weaning duration. *JAMA*. 2013;309(7):671–677. doi:10.1001/jama.2013.159
