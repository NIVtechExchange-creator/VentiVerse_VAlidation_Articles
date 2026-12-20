# CPAP, a Backup Rate and Volume-Targeted Support in Bronchopulmonary Dysplasia

### 9-month-old, 7 kg former preterm infant

## The patient

A 9-month-old weighing 7 kg was born very preterm and has bronchopulmonary dysplasia: alveoli that are fewer and larger than they should be, scarred and narrowed small airways, and a chest wall that is still soft. He is at home on no support. His bicarbonate of 29 mEq/L records months of retained CO₂.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Bronchopulmonary dysplasia (BPD) is the chronic lung disease of preterm birth, defined by the need for respiratory support at 36 weeks postmenstrual age. Ventilation, oxygen, infection and inflammation interrupt alveolar and vascular development, so the "new" BPD is mainly a disease of arrested development: fewer and larger alveoli, fewer small vessels and variable small-airway disease.

Infants with BPD have low compliance, high resistance and a small FRC. Specific compliance and tidal volume per kilogram are normal, so the BPD lung is small rather than stiff. The unsupported infant is hypercapnic awake and worse in NREM and REM sleep.

*From Chapter 45 (Bronchopulmonary Dysplasia).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. The awake run lasted 2 hours; the nights lasted 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Awake, unsupported

PaCO₂ 58.3 mmHg, saturation 91.7%, a rate of 49/min on 50 mL, which is 7.1 mL/kg, with a dead-space fraction of 70% and 26% of capacity used per breath. Compensated, with a chronically raised CO₂.

### Asleep, unsupported

PaCO₂ rises to 69.3 mmHg, the saturation falls to 82.5% and 99% of the night is spent below 90%. The tidal volume falls to 42 mL and the dead-space fraction rises to 80%, with trapping of 2.5 cmH₂O. This is the night that growth failure and pulmonary hypertension are built from, and it is invisible by day.

### CPAP 7 asleep

Almost nothing changes: PaCO₂ 68.4 mmHg, saturation 83.5%, 98% of the night below 90%, effort 34% of capacity. The infant's airway is not closing; his breath is too small. Constant pressure does not change the size of a breath.

### S/T 18 over 8, backup 15, asleep

Ten cmH₂O of support improves matters without fixing them: tidal volume 45 mL, PaCO₂ 64.1 mmHg, saturation 87.4%, and still 83% of the night below 90%. The infant breathes at 49/min, well above the backup of 15, so he triggers nearly every breath and the device never takes over. Fixed pressure support in a fast-breathing infant delivers a fixed pressure, not a reliable volume.

### Volume-targeted support with a target of 60 mL, asleep

Setting a target of 60 mL, 8.6 mL/kg, lets the device raise its pressure support to reach it. It does not reach it: the support rises to 14 cmH₂O, a peak pressure of 16.7 cmH₂O, and the delivered volume is 43 mL, which is 6.2 mL/kg and barely more than the 45 mL that fixed pressure gave. What does change is the rate, from 49 to 38/min, with the dead-space fraction at 73% and the effort down to 20% of capacity. With 25% oxygen added, the saturation reaches 95.6% and no part of the night is below 90%. PaCO₂ is 61.4 mmHg, better than every previous setting and still above normal; the saturation is corrected by the added oxygen rather than by the volume, which in a chronically hypercapnic infant with a bicarbonate of 29 is the right target rather than normocapnia.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake unsupported and asleep on volume-targeted support: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The respiratory rates here, 49 to 51/min, are normal for a 9-month-old with this disease, and they are the reason a backup rate of 15 never engaged. In infants the backup rate must be set near the child's own rate to have any effect, and the useful variable to titrate is the delivered tidal volume per kilogram, not the pressure.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the night rows are means of the sleeping part of the night. Machine breaths are breaths the infant did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake, unsupported | 91.7 | 73 | 58.3 | 7.31 | 49 | 50 | 26 | 0 |
| A: asleep, unsupported | 82.5 | 61 | 69.3 | 7.24 | 51 | 42 | 35 | 0 |
| B: asleep on CPAP 7 | 83.5 | 62 | 68.4 | 7.25 | 50 | 43 | 34 | 0 |
| C: asleep on S/T 18/8, backup 15 | 87.4 | 67 | 64.1 | 7.27 | 49 | 45 | 28 | 0 |
| Final: asleep on AVAPS, target 60 mL | 95.6 | 96 | 61.4 | 7.29 | 38 | 43 | 20 | 4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Infants with established bronchopulmonary dysplasia have raised airway resistance, reduced compliance and a dead-space fraction well above normal, and they hypoventilate during sleep before any daytime abnormality appears [1]. Saddi and colleagues reported home noninvasive ventilation in such infants, with volume-targeted support at an expiratory pressure of 5 cmH₂O achieving awake PaCO₂ values in the 40s and correcting nocturnal desaturation, which is the pattern reproduced here [2]. The reason for treating the night is not the gas itself: nocturnal hypoxemia in these infants is associated with pulmonary hypertension and poor growth, both of which improve when it is corrected [3].

## Ventilation strategy: key takeaways

- **The night is the problem.** PaCO₂ rose 10.9 mmHg asleep with 99% of the night below 90%.
- **CPAP does not ventilate a BPD lung.** It left PaCO₂ at 68 mmHg and the desaturation untouched.
- **A backup rate below the infant's own rate never engages.** At 49/min, a backup of 15 did nothing.
- **Check that a volume target is actually met.** The device reached 6.2 mL/kg against a target of 8.6, at 14 cmH₂O of support.
- **Accept a raised PaCO₂ in a chronically hypercapnic infant.** The target is the saturation and the growth, not a normal gas.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The nights cover 3 hours of N2 sleep without REM, in which hypoventilation is usually worse. Mask leak, feeding, airway malacia and the pulmonary hypertension that motivates treatment are not modeled.

## References

1. Allen J, Zwerdling R, Ehrenkranz R, et al. Statement on the care of the child with chronic lung disease of infancy and childhood. *Am J Respir Crit Care Med*. 2003;168(3):356–396. doi:10.1164/rccm.168.3.356
2. Saddi V, Teng A, Thambipillay G, Allen H, Pithers S, Sullivan C. Nasal mask average volume-assured pressure support in an infant with bronchopulmonary dysplasia. *Respirol Case Rep*. 2019;7(6):e00448. doi:10.1002/rcr2.448
3. Khemani E, McElhinney DB, Rhein L, et al. Pulmonary artery hypertension in formerly premature infants with bronchopulmonary dysplasia: clinical features and outcomes in the surfactant era. *Pediatrics*. 2007;120(6):1260–1269. doi:10.1542/peds.2007-0971
