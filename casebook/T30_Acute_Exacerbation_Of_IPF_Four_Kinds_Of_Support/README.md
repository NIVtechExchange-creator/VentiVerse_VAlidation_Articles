# Acute Exacerbation of Pulmonary Fibrosis: Four Kinds of Support

### 68-year-old, 65 kg male

## The patient

A 68-year-old man weighing 65 kg has idiopathic pulmonary fibrosis with a forced vital capacity around 41% of predicted. Over a week he has become more breathless, and new bilateral ground-glass opacity has appeared on computed tomography; infection, heart failure and pulmonary embolism have been excluded. This is an acute exacerbation. In the model his shunt fraction is 35%, his neural drive is set at 30 breaths a minute and there is no recruitable lung.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

IPF is a chronic, progressive fibrosing interstitial pneumonia of unknown cause, limited to the lungs, occurring mainly in adults over 60. Fibrosis replaces distensible lung with stiff tissue and obliterates alveoli. Static lung compliance is low, airway resistance is normal or low for lung volume, and the chest wall is normal. FVC and TLC fall, and the FEV₁/FVC ratio is normal or high.

The lung loses alveolar–capillary surface, and DLCO is reduced in almost every patient. Resting hypoxemia is mostly a V/Q problem that oxygen corrects, while exertional desaturation adds a diffusion limit. The small, stiff lung is ventilated with a rapid, shallow pattern, and the physiological dead-space fraction is raised.

*From Chapter 35 (Idiopathic Pulmonary Fibrosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Oxygen 60% alone

PaO₂ 77 mmHg and saturation 94.7% on 60% oxygen: a ratio of arterial oxygen to inspired fraction of about 128. PaCO₂ is 38.7 mmHg at a pH of 7.35, because he is breathing 33 times a minute with a tidal volume of 307 mL. The effort is 14% of his inspiratory capacity for every one of those breaths.

### CPAP 10

PaO₂ falls from 77 to 70 mmHg and the saturation from 94.7% to 93.2%. Pressure made the oxygenation slightly worse, not better. The shunt in an exacerbation of fibrosis is not collapsed alveoli waiting to be opened; it is lung that is inflamed, oedematous and fibrotic, and no pressure recruits it. What the pressure does achieve is to stretch the aerated lung further and to impede its blood flow, diverting perfusion toward the unventilated regions and widening the shunt.

### S/T 15 over 10

Five cmH₂O of pressure support changes the breathing pattern: the rate falls from 34 to 16 a minute and the tidal volume rises from 317 to 470 mL, so PaCO₂ falls from 38.3 to 33.5 mmHg and the effort from 14% to 10% of capacity. The oxygenation is the worst of the four: PaO₂ 66 mmHg, saturation 93.3%.

That dissociation is the lesson of this case. Support can make the patient more comfortable and his CO₂ lower while his oxygenation does not improve at all, because the deficit is a fixed shunt. Judging the response to noninvasive support by the breathing pattern alone will mislead; judging it by the oxygenation alone will miss the unloading that is genuinely occurring.

### High flow 50 L/min

The best oxygenation of the three supports, PaO₂ 76 mmHg and saturation 94.2%, with a rate of 29 a minute, PaCO₂ 39.7 mmHg and effort 15% of capacity: close to oxygen alone on every measure, with no mask. In a disease where none of the supports changes the shunt, comfort and the ability to speak, eat and discuss treatment are not a minor consideration. That is why high flow has become the usual choice in this situation, and why the discussion that accompanies it is usually about the ceiling of treatment.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on oxygen alone and on high flow 50 L/min: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** PaCO₂ is 38.7 to 39.7 mmHg across these runs, lower than a patient this ill would usually show, because the preset's neural drive holds the rate near 30 breaths a minute and the model's dead-space fraction in fibrosis is modest. The quantity to read here is the oxygenation and the effort, both of which behave as published; the absolute CO₂ should not be taken as a prediction.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: oxygen FiO₂ 0.60 | 94.7 | 77 | 38.7 | 7.35 | 33 | 307 | 14 | 0 |
| A: CPAP 10 | 93.2 | 70 | 38.3 | 7.35 | 34 | 317 | 14 | 0 |
| B: S/T 15/10, backup 10 | 93.3 | 66 | 33.5 | 7.41 | 16 | 470 | 10 | 1 |
| Final: high flow 50 L/min | 94.2 | 76 | 39.7 | 7.34 | 29 | 310 | 15 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Acute exacerbations of idiopathic pulmonary fibrosis carry a hospital mortality around 50% and are defined by new bilateral opacity without an alternative explanation [1]. Noninvasive ventilation in this setting improves neither oxygenation nor survival reliably, and mechanical ventilation in general has poor outcomes, which is why guidelines advise against routine invasive support and recommend that the goals of care be discussed [2,3]. High-flow nasal therapy is widely used because it is tolerated, with observational series reporting comfort and oxygenation at least as good as a mask, and it fits the palliative emphasis these patients usually need [4].

## Ventilation strategy: key takeaways

- **The deficit is a fixed shunt.** CPAP 10 lowered PaO₂ from 77 to 70 mmHg.
- **Pressure does not recruit fibrotic lung.** It stretches what is already open and diverts blood to what is not.
- **Support can unload without oxygenating.** Effort fell from 14% to 10% of capacity while PaO₂ fell.
- **High flow is usually the right compromise.** Equal oxygenation to a mask, far better tolerated.
- **Decide the ceiling of treatment early.** Nothing here reverses the disease; mortality is about 50%.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs, with the rate held at the preset neural drive, so the CO₂ values are lower than clinical experience. The exacerbation is represented as a fixed, non-recruitable shunt; the heterogeneity of real exacerbations, in which some patients have a recruitable component, is not modeled, nor is the effect of corticosteroids.

## References

1. Collard HR, Ryerson CJ, Corte TJ, et al. Acute exacerbation of idiopathic pulmonary fibrosis: an international working group report. *Am J Respir Crit Care Med*. 2016;194(3):265–275. doi:10.1164/rccm.201604-0801CI
2. Raghu G, Rochwerg B, Zhang Y, et al. An official ATS/ERS/JRS/ALAT clinical practice guideline: treatment of idiopathic pulmonary fibrosis. *Am J Respir Crit Care Med*. 2015;192(2):e3–e19. doi:10.1164/rccm.201506-1063ST
3. Mallick S. Outcome of patients with idiopathic pulmonary fibrosis (IPF) ventilated in intensive care unit. *Respir Med*. 2008;102(10):1355–1359. doi:10.1016/j.rmed.2008.06.003
4. Koyauchi T, Hasegawa H, Kanata K, et al. Efficacy and tolerability of high-flow nasal cannula oxygen therapy for hypoxemic respiratory failure in patients with interstitial lung disease with do-not-intubate orders. *Respiration*. 2018;96(4):323–329. doi:10.1159/000489890
