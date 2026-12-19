# Case 54. Baby R.: pressure control after intubation for respiratory distress syndrome

*A VentiVerse skill-practice case study. Companion to Chapter 47 (Neonatal Respiratory Distress Syndrome) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

R., born at 28 weeks and weighing 1.0 kg, has RDS. After recurrent apneas on CPAP he was intubated and put on pressure control 8 above PEEP 5, backup 20, Ti 0.3 s and 40% oxygen. On those settings his gas shows pH 7.17, PaCO₂ 50 mmHg and SaO₂ 94%. The team must set pressure control to deliver about 4–6 mL/kg, with PaCO₂ between 35 and 50 mmHg and SaO₂ at least 92%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 47 models RDS as surfactant-deficient saccules that collapse at end-expiration. Once intubated, every breath he takes triggers a pressure-controlled breath. The backup rate only matters if it is faster than his own rate.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 3 hours in VentiVerse. Pressures are in cmH₂O; PC is the inspiratory pressure above PEEP.*

## What happened

On the settings chosen at intubation, the simulated infant triggered every breath himself at 61/min. His breaths were 5.7 mL, his PaCO₂ settled at 50.2 mmHg and his SaO₂ at 93.6%. His PaCO₂ was just above the goal.

### Attempt A: copying the published peak pressure

Reiss and colleagues reported a mean peak pressure of 20.6 cmH₂O in ventilated preterm infants, so the registrar set pressure control 20 above PEEP 6 with backup 40. The breaths grew to 6.9 mL/kg, above the 4–6 mL/kg target, and the peak reached 21.6 cmH₂O. His PaCO₂ fell to 36.5 mmHg, close to the hypocarbia limit of 35. The published peak was a mean across infants, not a starting setting for this one.

### Attempt B: taking over the rate

To rest him after the apneas, the pressure went back to 12 above PEEP 6 and the backup was raised to 60. Machine breaths took over 61% of his breathing. With a Ti of 0.3 s at 60/min, each breath had only 0.7 s to empty, and his breaths fell to 4.6 mL. His PaCO₂ rose to 54.1 mmHg (pH 7.14). The faster rate ventilated him less.

### Attempt C: the lowest pressure

Back at backup 40, pressure control 10 above PEEP 6 gave 5.9 mL breaths and a PaCO₂ of 46.8 mmHg, with a peak of 13.8 cmH₂O. That met all three goals.

### Attempt D: a backup of 20

To check whether the backup rate mattered, it was lowered to 20 on pressure control 12 above PEEP 6. His own rate was 55/min, so the backup never fired. His PaCO₂ was 44.8 mmHg, the same as with backup 40.

### Final: PC 12 above PEEP 6, backup 40, Ti 0.3 s

These are usual neonatal starting settings. He triggered every breath at 55/min, with 6.1 mL breaths, a peak of 15.3 cmH₂O, PaCO₂ 44.8 mmHg, pH 7.22 and SaO₂ 95.7%. His effort fell from 28% to 22% of maximum. The backup of 40 stays below his own rate as a safety net for apnea.

![Monitor](fig_screens.png)

*Figure 3. VentiVerse monitor on the settings found, on PC 20 above PEEP 6, on backup 60 and on the final settings. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | VT (mL/kg) | Peak (cmH₂O) | RR (/min) | Machine breaths (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|
| Found: PC 8/5, backup 20 | 50.2 | 7.17 | 93.6 | 5.7 | 11.2 | 61 | 0 | 28 |
| A: PC 20/6, backup 40 | 36.5 | 7.30 | 98.0 | 6.9 | 21.6 | 49 | 0 | 12 |
| B: PC 12/6, backup 60 | 54.1 | 7.14 | 94.7 | 4.6 | 15.3 | 61 | 61 | 12 |
| C: PC 10/6, backup 40 | 46.8 | 7.20 | 94.8 | 5.9 | 13.8 | 58 | 0 | 24 |
| D: PC 12/6, backup 20 | 44.8 | 7.22 | 95.7 | 6.0 | 15.3 | 55 | 0 | 22 |
| Final: PC 12/6, backup 40 | 44.8 | 7.22 | 95.7 | 6.1 | 15.3 | 55 | 0 | 22 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory effort through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Reiss and colleagues measured good lung compliance in preterm infants during conventional ventilation, with a PEEP of 7.5 ± 1.2 cmH₂O and a peak pressure of 20.6 ± 2.7 cmH₂O [1]. The final settings here use a lower PEEP and peak. In the model they meet the case goals, but the published values show what clinicians often need.

A Cochrane review found that volume-targeted ventilation, compared with pressure-limited ventilation, reduced death or BPD, pneumothorax and hypocarbia in neonates [2]. Attempt A shows how a fixed pressure can overshoot the volume target and push the PaCO₂ toward hypocarbia.

## Teaching points

- A published mean peak pressure is not a starting setting for one infant.
- Backup breaths faster than the infant can empty shrink the breaths and raise the PaCO₂.
- A backup below the infant's own rate never fires; it is a safety net for apnea.
- Pressure control 10–12 above PEEP 6 met the volume and gas goals in this model.

## Limitations

The results are VentiVerse simulation output from one deterministic preterm infant. The model has no endotracheal tube leak, no surfactant therapy and no apnea of prematurity. Its circulation is scaled to a 1 kg infant.


## References

1. Reiss A, Lauth W, Wald M. Premature infants show consistently good lung compliance during conventional mechanical ventilation. *Pediatric Pulmonology*. 2025;60(1):e27419. doi:10.1002/ppul.27419
2. Klingenberg C, Wheeler KI, McCallion N, Morley CJ, Davis PG. Volume-targeted versus pressure-limited ventilation in neonates. *Cochrane Database of Systematic Reviews*. 2017;10:CD003666. doi:10.1002/14651858.CD003666.pub4
