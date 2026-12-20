# CPAP Is Not Enough in Severe Bronchiolitis Obliterans

### 10-year-old, 28 kg male


## The patient

The 10-year-old with severe post-infectious BO from Case 55 (28 kg, FEV₁ 25%) was trialed on nasal CPAP 5 on room air. He is still breathless and his PaCO₂ is 54 mmHg. The team must change his support so that his PaCO₂ falls below 50 mmHg with an SaO₂ of at least 94% on room air.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 48 models severe post-infectious BO as fixed obstruction of the small airways, with airway resistance about 3.2 times predicted at an FEV₁ of 25%. Each breath empties slowly, and the obliterated bronchioles are not held open by expiratory pressure the way a collapsible airway is.

## The disease

Bronchiolitis obliterans (BO), also called constrictive bronchiolitis, is a chronic obstruction of the small airways. In children it follows severe lower respiratory infection, most often adenovirus. The proposed sequence runs from epithelial injury and inflammation through fibroproliferative remodeling to constrictive bronchiolitis, with narrowing and eventual obliteration of the airway lumen.

Because the obliteration is patchy, some airways are closed, some are narrowed and some are nearly normal. This patchiness is the basis of the air trapping, mosaic attenuation and ventilation heterogeneity. A few children progress to chronic hypercapnia, worst in sleep.

*From Chapter 48 (Bronchiolitis Obliterans).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 3 hours in VentiVerse. Pressures are in cmH₂O.*

## What happened

On CPAP 5 the simulated child breathed 31/min with 150 mL breaths. His PaCO₂ was 53.5 mmHg, his SaO₂ 93.0% and his effort 34% of his maximum.

### Attempt A: more CPAP

The first step was the one that works in collapsible airways: CPAP went up to 8. His PaCO₂ was 53.6 mmHg, his SaO₂ 92.8% and his effort 34%, unchanged. His intrinsic PEEP was only 2.2 cmH₂O, so there was little trapped pressure for CPAP to offset.

### Attempt B: bilevel with a high EPAP

The team moved to S/T but kept a high EPAP of 10 to counter gas trapping, with an IPAP of 14. That left a pressure support of only 4. His breaths grew to 163 mL and his PaCO₂ fell to 50.9 mmHg, with an SaO₂ of 93.8%. Both goals were still missed.

### Final: S/T 14/5, backup 18

Lowering the EPAP to 5 with the same IPAP raised the pressure support from 4 to 9. His breaths grew to 179 mL, his rate fell to 24/min, and his PaCO₂ fell to 48.1 mmHg (pH 7.38) with an SaO₂ of 94.9%. His effort fell from 34% to 22% of maximum. Two checks followed: a longer Ti of 1.5 s changed nothing (48.0 mmHg), and S/T 18/5 lowered his PaCO₂ to 46.2 mmHg.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: CPAP 5 and at Final: S/T 14/5, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | PaO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Intrinsic PEEP (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found: CPAP 5 | 53.5 | 7.33 | 93.0 | 75 | 31 | 150 | 34 | 2.2 | 0 |
| A: CPAP 8 | 53.6 | 7.33 | 92.8 | 75 | 32 | 151 | 34 | 2.3 | 0 |
| B: S/T 14/10, backup 18 | 50.9 | 7.35 | 93.8 | 76 | 28 | 163 | 29 | 2.0 | 0 |
| Final: S/T 14/5, backup 18 | 48.1 | 7.38 | 94.9 | 80 | 24 | 179 | 22 | 1.7 | 0 |
| Check: S/T 14/5, Ti 1.5 s | 48.0 | 7.38 | 95.0 | 80 | 24 | 179 | 22 | 1.7 | 0 |
| Check: S/T 18/5, backup 18 | 46.2 | 7.39 | 95.4 | 81 | 21 | 197 | 17 | 1.6 | 7 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 5; A = CPAP 8; B = S/T 14/10, backup 18; Final = S/T 14/5, backup 18; Check = S/T 14/5, Ti 1.5 s; Check 2 = S/T 18/5, backup 18. VentiVerse simulation output.*

## How this compares with real patients

Giovannini-Chami and colleagues titrated noninvasive ventilation in a 28-month-old with severe BO by measuring work of breathing [1]. The child's PaCO₂ was about 70 mmHg breathing spontaneously and 55 mmHg on noninvasive ventilation. In the model, the drop in CO₂ and effort came from the pressure support, the difference between IPAP and EPAP, and not from the expiratory pressure.

Huang and colleagues reported a PaCO₂ of 48 mmHg in a 6-year-old with an FEV₁ of 25% [2]. The simulated child starts about 5 mmHg higher at the same FEV₁.

## Ventilation strategy: key takeaways

- More CPAP does not help fixed obstruction with little intrinsic PEEP.
- In bilevel, ventilation follows the pressure support, not the IPAP alone.
- A high EPAP with the same IPAP leaves little support.

## Limitations

The results are VentiVerse simulation output from one deterministic child. The model represents BO as uniform fixed obstruction, without bronchiectasis, mucus plugging, bronchodilator response or mask leak, and its PaCO₂ at an FEV₁ of 25% is higher than the one published case at that FEV₁.


## References

1. Giovannini-Chami L, Khirani S, Thouvenin G, Ramirez A, Fauroux B. Work of breathing to optimize noninvasive ventilation in bronchiolitis obliterans. *Intensive Care Med*. 2012;38(4):722–724. doi:10.1007/s00134-012-2469-4
2. Huang Z, Jiang B, Zhao H, Feng Y. Respiratory management of pediatric patient with bronchiolitis obliterans syndrome during general anesthesia surgery: a case report. *Transl Pediatr*. 2025;14(5):1033–1038. doi:10.21037/tp-2024-607
