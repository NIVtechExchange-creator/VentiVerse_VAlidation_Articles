# Nocturnal Bilevel for Severe Bronchiolitis Obliterans

### 10-year-old, 28 kg male


## The patient

The 10-year-old with severe post-infectious BO from Cases 55 and 56 (28 kg, FEV₁ 25%) has morning headaches and is missing school. Overnight on room air his PaCO₂ reaches 64 mmHg with a mean SaO₂ of 86%. The team must choose night support that keeps his sleeping PaCO₂ below 60 mmHg and his mean SaO₂ above 90%.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 48 models severe post-infectious BO as fixed obstruction of the small airways, with airway resistance about 3.2 times predicted at an FEV₁ of 25%. Each breath empties slowly, and the obliterated bronchioles are not held open by expiratory pressure the way a collapsible airway is. In sleep his drive falls while the resistance stays the same, so his breaths shrink and his CO₂ rises, most in N3 and REM.

## The disease

Bronchiolitis obliterans (BO), also called constrictive bronchiolitis, is a chronic obstruction of the small airways. In children it follows severe lower respiratory infection, most often adenovirus. The proposed sequence runs from epithelial injury and inflammation through fibroproliferative remodeling to constrictive bronchiolitis, with narrowing and eventual obliteration of the airway lumen.

Because the obliteration is patchy, some airways are closed, some are narrowed and some are nearly normal. This patchiness is the basis of the air trapping, mosaic attenuation and ventilation heterogeneity. A few children progress to chronic hypercapnia, worst in sleep.

*From Chapter 48 (Bronchiolitis Obliterans).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 1 hour awake followed by 5 hours of sleep in VentiVerse. Pressures are in cmH₂O.*

## What happened

On room air the simulated child's PaCO₂ was 53.3 mmHg awake and averaged 64.0 asleep, reaching 66.8 in N3 and 68.7 in REM. His mean sleep SaO₂ was 86.4%, and 89% of his sleep was below 90%.

### Attempt A: oxygen for the low saturation

Oxygen at FiO₂ 0.28 raised his mean sleep SaO₂ to 96.0%, and no part of the night was below 90%. His sleep PaCO₂ rose to 66.7 mmHg, and to 71.7 in N3. The oximeter looked normal while his ventilation got worse.

### Attempt B: CPAP 5

Nasal CPAP 5 on room air gave a sleep PaCO₂ of 65.6 mmHg and a mean SaO₂ of 84.5%, no better than room air.

### Attempt C: his daytime setting

S/T 14/5 with backup 18, the setting that met his daytime goals in Case 56, lowered his sleep PaCO₂ to 60.6 mmHg. His mean SaO₂ was 88.5%, with 50% of his sleep below 90% and a REM PaCO₂ of 66.6. It missed both night goals.

### Attempt D: a faster backup for REM

The backup was raised to 28 to cover REM. Only 3% of his sleeping breaths became timed breaths, and his sleep PaCO₂ was 60.4 mmHg with a mean SaO₂ of 88.8%, the same as with backup 18.

### Final: S/T 18/5, backup 18

Raising the IPAP to 18 increased his NREM breaths from 141 to 153 mL. His sleep PaCO₂ fell to 55.7 mmHg, with 63.7 in REM, and his mean SaO₂ rose to 91.6% on room air. Time below 90% fell from 89% to 16%. REM remained the hardest part of the night.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: S/T 18/5, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the 5 hours of sleep in each run.

| Setting | Sleep PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | Mean sleep SaO₂ (%) | Sleep < 90% (%) | NREM VT (mL) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|
| Found: room air | 64.0 | 66.8 | 68.7 | 86.4 | 89 | 124 | 0 |
| A: FiO₂ 0.28 | 66.7 | 71.7 | 68.7 | 96.0 | 0 | 130 | 0 |
| B: CPAP 5 | 65.6 | 68.7 | 68.1 | 84.5 | 92 | 126 | 0 |
| C: S/T 14/5, backup 18 | 60.6 | 61.1 | 66.6 | 88.5 | 50 | 141 | 0 |
| D: S/T 14/5, backup 28 | 60.4 | 61.8 | 67.4 | 88.8 | 51 | 138 | 3 |
| Final: S/T 18/5, backup 18 | 55.7 | 57.3 | 63.7 | 91.6 | 16 | 153 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.28; B = CPAP 5; C = S/T 14/5, backup 18; D = S/T 14/5, backup 28; Final = S/T 18/5, backup 18. VentiVerse simulation output.*

## How this compares with real patients

Uyan and colleagues studied sleep in 21 children with BO [1]. A mean sleep SpO₂ below 93% was found in 19% of them. The simulated child, with an FEV₁ of 25%, sits at the severe end of that range: his mean SaO₂ on room air was 86.4%. The model desaturates more in sleep than most published children with BO.

In the child reported by Giovannini-Chami and colleagues, noninvasive ventilation lowered the PaCO₂ from about 70 to 55 mmHg [2]. In the model, a setting that was enough by day was not enough asleep; the night needed 4 cmH₂O more pressure support.

## Ventilation strategy: key takeaways

- Oxygen in sleep can hide rising CO₂ in severe BO.
- CPAP does not ventilate fixed obstruction asleep any more than awake.
- A daytime setting may not be enough at night; titrate in sleep.
- A faster backup did not replace pressure support.

## Limitations

The results are VentiVerse simulation output from one deterministic child over one simulated night. The model has no arousals, no upper-airway obstruction, no mask leak and no change in mucus load overnight. It desaturates in sleep more than most published children with BO.


## References

1. Uyan ZS, Turan I, Ay P, Cakir E, Ozturk E, Gedik AH, et al. Sleep disordered breathing and sleep quality in children with bronchiolitis obliterans. *Pediatr Pulmonol*. 2016;51(3):308–315. doi:10.1002/ppul.23246
2. Giovannini-Chami L, Khirani S, Thouvenin G, Ramirez A, Fauroux B. Work of breathing to optimize noninvasive ventilation in bronchiolitis obliterans. *Intensive Care Med*. 2012;38(4):722–724. doi:10.1007/s00134-012-2469-4
