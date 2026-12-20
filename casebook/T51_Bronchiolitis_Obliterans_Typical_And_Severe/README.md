# Post-infectious Bronchiolitis Obliterans: Typical and Severe, Awake and Asleep

### 10-year-old, 28 kg child

## The patient

A 10-year-old weighing 28 kg has post-infectious bronchiolitis obliterans after an adenovirus pneumonia in infancy. The small airways are permanently scarred and narrowed, which gives a fixed obstruction that no bronchodilator reverses. This example compares the severity most children have with the severity that leads to ventilatory support, awake and asleep.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Bronchiolitis obliterans (BO), also called constrictive bronchiolitis, is a chronic obstruction of the small airways. In children it follows severe lower respiratory infection, most often adenovirus. The proposed sequence runs from epithelial injury and inflammation through fibroproliferative remodeling to constrictive bronchiolitis, with narrowing and eventual obliteration of the airway lumen.

Because the obliteration is patchy, some airways are closed, some are narrowed and some are nearly normal. This patchiness is the basis of the air trapping, mosaic attenuation and ventilation heterogeneity. A few children progress to chronic hypercapnia, worst in sleep.

*From Chapter 48 (Bronchiolitis Obliterans).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. The awake runs lasted 2 hours; the sleep runs lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Typical disease, FEV₁ 45%, awake

PaCO₂ 44.4 mmHg, saturation 96.0%, a rate of 25/min on 162 mL, which is 5.8 mL/kg, with intrinsic PEEP of 0.8 cmH₂O and 28% of capacity spent on each breath. The gas is normal and the cost of keeping it normal is not: a healthy child uses a small fraction of its capacity to breathe.

### Typical disease, asleep

Sleep removes the wakefulness drive and the postural advantage. The tidal volume falls from 162 to 126 mL, the rate rises to 30/min, intrinsic PEEP rises from 0.8 to 2.3 cmH₂O and the dead-space fraction from 43% to 56%. PaCO₂ rises to 52.4 mmHg and 12% of the night is spent below 90%. A child with normal daytime gases can have a measurably abnormal night, which is the argument for overnight oximetry in this diagnosis rather than clinic spirometry alone.

### Severe disease, FEV₁ 25%, awake

Now the daytime gas is abnormal too: PaCO₂ 53.2 mmHg at a rate of 31/min, with intrinsic PEEP 2.1 cmH₂O and 33% of capacity spent on every breath. Saturation is 93.2%.

### Severe disease, asleep

The two burdens add: PaCO₂ 65.0 mmHg, saturation 85.0% with 90% of the night below 90%, intrinsic PEEP 4.2 cmH₂O, dead-space fraction 72% and effort 43% of capacity. This is the state nocturnal noninvasive ventilation exists to treat, and the next example in this series titrates it.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at FEV₁ 45% awake and at 25% asleep: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The respiratory rates here, 25 to 35/min, are faster than the 20/min reported in the published cohort this preset was fitted to. The model's drive responds to the raised intrinsic PEEP and dead space by increasing the rate, whereas children with chronic fixed obstruction learn to breathe more slowly and accept a higher CO₂. Read the trapping, dead space and effort columns as the signal here; the rate is the part of the pattern the model exaggerates.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. Awake rows are means of the last 10 minutes; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Typical disease (FEV₁ 45%), awake | 96.0 | 87 | 44.4 | 7.34 | 25 | 162 | 28 | 0 |
| Typical disease, asleep | 93.2 | 80 | 52.4 | 7.28 | 30 | 126 | 33 | 0 |
| Severe disease (FEV₁ 25%), awake | 93.2 | 76 | 53.2 | 7.33 | 31 | 149 | 33 | 0 |
| Severe disease, asleep | 85.0 | 64 | 65.0 | 7.25 | 35 | 116 | 43 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Published cohorts of post-infectious bronchiolitis obliterans describe exactly this distribution: most children have severe fixed obstruction with an FEV₁ around 40–50% of predicted, air trapping on CT and normal or near-normal resting blood gases, with hypoxemia and hypercapnia appearing in the smaller group with the worst lung function [1,2]. Nocturnal desaturation precedes daytime abnormality, and overnight oximetry or capnography detects it before clinic measurements do [3]. The obstruction is fixed, so the management is supportive rather than bronchodilator-based: supplemental oxygen for nocturnal desaturation, nutrition and, in the severe group, nocturnal noninvasive ventilation.

## Ventilation strategy: key takeaways

- **Normal daytime gases do not mean a normal night.** At FEV₁ 45%, PaCO₂ rose from 44 to 52 mmHg asleep.
- **The cost of a normal gas is the effort.** 28% of capacity per breath at the typical severity, 43% in severe disease asleep.
- **Trapping, not stiffness, is the mechanism.** Intrinsic PEEP rose from 0.8 to 4.2 cmH₂O across these states.
- **Measure overnight, by severity.** Nocturnal desaturation appears before the daytime gas changes.
- **Do not expect bronchodilator reversibility.** The obstruction is scar, and support is the treatment.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The sleep runs cover 3 hours of N2 sleep without REM, in which desaturation is usually worse. The model's respiratory rate in fixed obstruction is faster than published measurements, and the regional heterogeneity of the disease, which is prominent on CT, is represented only as a single compartment with raised resistance.

## References

1. Zhang L, Irion K, Kozakewich H, et al. Clinical course of postinfectious bronchiolitis obliterans. *Pediatr Pulmonol*. 2000;29(5):341–350. doi:10.1002/(sici)1099-0496(200005)29:5<341::aid-ppul2>3.0.co;2-4
2. Colom AJ, Teper AM, Vollmer WM, Diette GB. Risk factors for the development of bronchiolitis obliterans in children with bronchiolitis. *Thorax*. 2006;61(6):503–506. doi:10.1136/thx.2005.044909
3. Uyan ZS, Turan I, Ay P, et al. Sleep disordered breathing and sleep quality in children with bronchiolitis obliterans. *Pediatr Pulmonol*. 2016;51(3):308–315. doi:10.1002/ppul.23246
