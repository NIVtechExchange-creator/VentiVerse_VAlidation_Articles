# Diaphragm Dysfunction in a Child: Pressure Support After NAVA Failed

### A single published patient (Langer et al., 2019)

## The published patient

Langer and colleagues described a 10-year-old, 45-kg girl left with flaccid quadriplegia after surgery for a craniopharyngioma. She had a tracheostomy and had been on volume control for two months. When spontaneous efforts returned, her maximal inspiratory force was −20 cmH₂O, but the diaphragm electrical signal (EAdi) was only 1–2 μV. Her accessory muscles were doing the work. Two 15-minute trials compared pressure support 8 cmH₂O with NAVA, both at PEEP 4 and room air. On pressure support she was settled: VT 150–180 mL, rate 16–18, EtCO₂ 47–48 mmHg. On NAVA her VT fell to 80–110 mL, the rate rose to 24 and EtCO₂ climbed from 49 to 55 mmHg.

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

The diaphragm is the main inspiratory muscle, and each hemidiaphragm is supplied by its own phrenic nerve. The nerve can be injured by stretch at birth, at cardiac surgery, by central lines and chest drains, and by tumors; in children cardiac surgery is the commonest cause.

A paralyzed hemidiaphragm is passive. During inspiration the falling pleural pressure pulls it up into the chest instead of pushing it down. The working hemidiaphragm, the intercostal and the accessory muscles must then produce the whole tidal volume, and part of their effort is wasted moving the paralyzed dome. Older children usually keep normal daytime gas exchange; the deficit appears in sleep, most in REM.

*From Chapter 49 (Diaphragm Paralysis in Children).*

<div style="page-break-before:always"></div>

## From the paper to the model

VentiVerse has no NAVA mode, so only the pressure-support trial can be tested directly. She was entered on the high cervical cord injury preset (no diaphragm), with her age, sex and weight; height 140 cm was assumed. Her MIP was set to the published 20 cmH₂O. Her respiratory-system compliance of 0.8 mL/cmH₂O/kg (36 mL/cmH₂O) was entered as lung 60 and chest wall 90 mL/cmH₂O, which combine to 36. Airway type was set to invasive. Bicarbonate 26 mEq/L was assumed. Run A is the published pressure-support trial. Run B removes all assist (CPAP 4). It is not a NAVA model; it shows what happens when the machine adds nothing, which is the lower bound of a NAVA that cannot read a 1-μV signal.

![Settings](fig_settings.png)

*Figure 2. The trials simulated. Each lasted 1 hour awake; values are means of minutes 15–60.*

## What happened

On pressure support 8 (run A), the model breathes 369 mL (8.2 mL/kg) at 8.8 per minute. Minute ventilation is 3.24 L/min, EtCO₂ 38.8 and PaCO₂ 41.4 mmHg.

With no assist (run B), the tidal volume falls to 178 mL and the rate rises to 20.2. Dead space rises from 21% to 43% of each breath, so EtCO₂ rises to 42.4 and PaCO₂ to 46.2 mmHg. This is the direction of the published NAVA trial: smaller, faster breaths and a rising CO₂. The size is smaller: her EtCO₂ rose 6 mmHg in 15 minutes, while the model's rises 3.6 mmHg. In the model her own rate rise is unhindered; on NAVA, distress and asynchrony also cost her ventilation.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor during each trial: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**Why the tidal volume is so large on PSV.** With a compliance of 36 mL/cmH₂O, 8 cmH₂O of support plus her own 4.7 cmH₂O inspiratory pressure fills 369 mL. Her CO₂ is then met at a low rate, so the model breathes slowly. Her published 165 mL at the same support implies an effective compliance of about 20 mL/cmH₂O. Either her compliance during the trial was lower than the value measured earlier, or a leak around an uncuffed paediatric tracheostomy tube reduced the measured volume. The paper does not say which.

## Published versus VentiVerse

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Tidal volume, rate and EtCO₂ in each run; the dashed line is the published mean of the pressure-support trial. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## Results

**Table 1. Run values, means of minutes 15–60. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | VE (L/min) | EtCO₂ (mmHg) | PaCO₂ (mmHg) | pH | SaO₂ (%) | Effort (%) | VD/VT (%) |
|---|---|---|---|---|---|---|---|---|---|
| A, PSV 8 | 369 | 8.8 | 3.24 | 38.8 | 41.4 | 7.41 | 96.9 | 31 | 21 |
| B, no assist | 178 | 20.2 | 3.59 | 42.4 | 46.2 | 7.36 | 95.9 | 44 | 43 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath of runs A and B. VentiVerse simulation output.*

## What the validation shows

- **Minute ventilation agrees; its pattern does not.** On PSV 8 the model's minute ventilation (3.24 L/min) is about 20% above the published 2.7 L/min, and it is made of breaths twice as large at half the rate.
- **The model's CO₂ is lower.** EtCO₂ is 38.8 against the published 47–48 mmHg, because the large breaths waste less of each breath on dead space.
- **Taking the assist away reproduces the NAVA failure.** Without effective support the child breathes small, fast breaths, the dead-space fraction rises and CO₂ climbs, as published, though by less than in her trial.
- **The lesson holds.** A neurally triggered mode needs a diaphragm signal. When the breathing is done by the accessory muscles, a pneumatic trigger with pressure support is the better choice.

## Limitations

Height, bicarbonate and the split of compliance between lung and chest wall were assumed. VentiVerse has no NAVA mode; run B is a no-assist bound, not a NAVA simulation. The model has no tracheostomy leak. The values are VentiVerse simulation output from deterministic patients.

## References

1. Langer T, Baio S, Chidini G, et al. Severe diaphragmatic dysfunction with preserved activity of accessory respiratory muscles in a critically ill child: a case report of failure of neurally adjusted ventilatory assist (NAVA) and successful support with pressure support ventilation (PSV). *BMC Pediatr*. 2019;19(1):155. PMID 31101098
