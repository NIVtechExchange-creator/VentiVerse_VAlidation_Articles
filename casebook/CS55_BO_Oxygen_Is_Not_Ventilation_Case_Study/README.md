# Oxygen Is Not Ventilation in Severe Bronchiolitis Obliterans

### 10-year-old, 28 kg male


## The patient

The child is 10 years old and weighs 28 kg. He had adenovirus pneumonia at 14 months, needed 10 days of mechanical ventilation, and has had fixed airway obstruction since. His FEV₁ is now 25% of predicted. He was started on oxygen at FiO₂ 0.28 and his SpO₂ is 98%, but his PaCO₂ is 55 mmHg. The team must choose support that brings his PaCO₂ below 50 mmHg with an SaO₂ of at least 94%, on no more than FiO₂ 0.28.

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

On FiO₂ 0.28 alone the simulated child had an SaO₂ of 97.8% and a PaCO₂ of 54.6 mmHg, breathing 27/min with 156 mL breaths. His inspiratory effort was 34% of his maximum.

### Attempt A: more oxygen for the breathlessness

He still looked breathless, so the oxygen was raised to 40%. His SaO₂ rose to 99.4% and nothing else changed: his PaCO₂ was 54.5 mmHg, his rate 27/min and his effort 34%. His breathlessness came from the work of moving air through narrow airways, not from a lack of oxygen.

### Attempt B: CPAP to hold the airways open

CPAP helps infants with acute bronchiolitis, so nasal CPAP 5 was added to FiO₂ 0.28. His PaCO₂ was 54.9 mmHg and his effort 34%, the same as without it. In the model, obliterated bronchioles do not collapse in expiration, so there was nothing for CPAP to stent.

### Attempt C: a cautious pressure support

The team switched to S/T on room air with an IPAP of 10, a pressure support of 5. His breaths grew to 166 mL and his PaCO₂ fell to 50.3 mmHg, with an SaO₂ of 94.2%. Support was the right idea, but this was just short of the goal.

### Attempt D: more support and a faster backup

IPAP went to 14, and the backup was raised to 30 to clear more CO₂. His own rate was about 25, so the machine took over: 49% of his breaths became timed breaths. His expiratory time shortened, his intrinsic PEEP rose to 2.8 cmH₂O and his breaths fell to 151 mL. His PaCO₂ was 52.5 mmHg and his SaO₂ 93.3%.

### Final: S/T 14/5, backup 18, room air

With the backup back at 18, below his own rate, he triggered every breath. His breaths were 178 mL at 24/min, his PaCO₂ 48.0 mmHg (pH 7.38) and his SaO₂ 95.0% on room air. His effort fell from 34% to 22% of maximum. A check with FiO₂ 0.28 on the same setting raised his SaO₂ to 98.2% and his PaCO₂ by 0.7 mmHg.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.28 and at Final: S/T 14/5, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | PaO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Intrinsic PEEP (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.28 | 54.6 | 7.33 | 97.8 | 114 | 27 | 156 | 34 | 1.6 | 0 |
| A: FiO₂ 0.40 | 54.5 | 7.33 | 99.4 | 176 | 27 | 157 | 34 | 1.7 | 0 |
| B: CPAP 5, FiO₂ 0.28 | 54.9 | 7.32 | 97.7 | 112 | 27 | 158 | 34 | 1.7 | 0 |
| C: S/T 10/5, backup 18 | 50.3 | 7.36 | 94.2 | 78 | 27 | 166 | 27 | 1.8 | 0 |
| D: S/T 14/5, backup 30 | 52.5 | 7.34 | 93.3 | 76 | 31 | 151 | 16 | 2.8 | 49 |
| Final: S/T 14/5, backup 18 | 48.0 | 7.38 | 95.0 | 80 | 24 | 178 | 22 | 1.7 | 0 |
| Check: final, FiO₂ 0.28 | 48.7 | 7.37 | 98.2 | 115 | 23 | 180 | 22 | 1.6 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.28; A = FiO₂ 0.40; B = CPAP 5, FiO₂ 0.28; C = S/T 10/5, backup 18; D = S/T 14/5, backup 30; Final = S/T 14/5, backup 18; Check = final, FiO₂ 0.28. VentiVerse simulation output.*

## How this compares with real patients

Most children with post-infectious BO are not hypoxemic at rest. Salazar-Pérez and colleagues measured a resting SpO₂ of 97.8 ± 1.6% in 51 children and adolescents, none below 94% [1]. Hypercapnia belongs to the severe end of the disease. Huang and colleagues described a 6-year-old with an FEV₁ of 25% whose PaCO₂ was 48 mmHg, with an SpO₂ of 96% [2]. His simulated PaCO₂ of 54.6 mmHg at the same FEV₁ is higher than that child's.

Giovannini-Chami and colleagues reported a 28-month-old with severe BO after RSV whose PaCO₂ was about 70 mmHg breathing spontaneously and 55 mmHg on noninvasive ventilation, with the settings chosen by measuring work of breathing [3]. The direction in the model is the same: pressure support, not oxygen or CPAP, lowered his CO₂ and his effort.

## Ventilation strategy: key takeaways

- Oxygen corrects the saturation in severe BO; it does not move the CO₂.
- CPAP does not stent fixed, obliterated airways.
- Pressure support lowers PaCO₂ and effort.
- A backup rate above the child's own rate shortens expiration and traps gas in slowly emptying lungs.

## Limitations

The results are VentiVerse simulation output from one deterministic child. The model represents BO as uniform fixed obstruction; it has no bronchiectasis, no mucus plugging, no bronchodilator response and no air leak around the mask. Its simulated PaCO₂ at an FEV₁ of 25% is higher than the one published case at that FEV₁.


## References

1. Salazar-Pérez F, Sanz-Santiago V, de Mir-Messa I, Sard\'on Prado O, et al. Cardiorespiratory fitness in patients with post-infectious bronchiolitis obliterans: a cross-sectional study. *ERJ Open Res*. 2025;11(6). doi:10.1183/23120541.00181-2025
2. Huang Z, Jiang B, Zhao H, Feng Y. Respiratory management of pediatric patient with bronchiolitis obliterans syndrome during general anesthesia surgery: a case report. *Transl Pediatr*. 2025;14(5):1033–1038. doi:10.21037/tp-2024-607
3. Giovannini-Chami L, Khirani S, Thouvenin G, Ramirez A, Fauroux B. Work of breathing to optimize noninvasive ventilation in bronchiolitis obliterans. *Intensive Care Med*. 2012;38(4):722–724. doi:10.1007/s00134-012-2469-4
