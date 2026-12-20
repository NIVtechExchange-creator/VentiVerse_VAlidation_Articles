# Chest-Wall Restriction in Kyphoscoliosis: Rising CO₂ as Vital Capacity Falls

### 45-year-old, 65 kg male (170 cm)

## The patient

A 45-year-old man with idiopathic thoracic kyphoscoliosis, with a Cobb angle between 80 and 100 degrees, has a vital capacity that has fallen over two decades. His lungs are not diseased; his chest wall will not expand, and the lungs inside it have become less distensible for the same reason. This example steps through four degrees of restriction and then puts the worst of them to sleep.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Kyphoscoliosis combines lateral curvature and rotation of the spine with excessive posterior curvature. Respiratory failure becomes likely when the thoracic Cobb angle exceeds about 100° or the vital capacity falls below about 1–1.5 L.

The deformed rib cage is stiff and the inspiratory muscles work at a mechanical disadvantage. Respiratory-system and chest-wall compliance fall as the angle increases, and late in the disease the lung is stiff too: compressed, atelectatic and growth-limited. Inspiratory muscle strength is reduced, and hypoventilation appears first in sleep before daytime hypercapnia develops.

*From Chapter 34 (Kyphoscoliosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The four degrees of restriction and the night, in the order they were used. The awake runs lasted 2 hours; the sleep run lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Vital capacity 61%, 40% and 30% of predicted

The pattern tightens as the chest wall stiffens. The rate rises from 16 to 18/min and the tidal volume falls from 355 to 321 mL, while minute ventilation stays near 5.6 L/min. PaCO₂ drifts up slowly: 48.8, 49.5 and 51.2 mmHg. Effort rises from 16% to 24% of capacity, and the dead-space fraction from 43% to 48%. Nothing dramatic happens at any single step, which is why these patients are followed for years with a slowly rising CO₂.

### Vital capacity 19% of predicted, awake

PaCO₂ is now 54.6 mmHg with a pH of 7.28, a rate of 21/min and a tidal volume of 290 mL. Saturation is 93.0%, and 53% of each breath ventilates dead space. He is awake and compensating, at 28% of his inspiratory capacity on every breath.

### The same mechanics asleep

PaCO₂ rises to 59.1 mmHg and the pH falls to 7.25. Mean saturation is 90.6% and 22% of the night is spent below 90%, with the tidal volume down to 249 mL and the dead-space fraction up to 62%. This is the point at which nocturnal noninvasive ventilation is started, and the night is where the first evidence of failure appears.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at a vital capacity of 61% of predicted, awake, and 19%, asleep: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake rows are means of the last 10 minutes; the sleep row is the mean of the sleeping part of the night. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| FVC 61% | 95.2 | 85 | 48.8 | 7.32 | 16 | 355 | 16 | 0 |
| FVC 40% | 95.0 | 84 | 49.5 | 7.32 | 16 | 344 | 22 | 0 |
| FVC 30% | 94.4 | 83 | 51.2 | 7.30 | 18 | 321 | 24 | 0 |
| FVC 19%, awake | 93.0 | 79 | 54.6 | 7.28 | 21 | 290 | 28 | 0 |
| FVC 19%, asleep | 90.6 | 74 | 59.1 | 7.25 | 23 | 249 | 28 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Bergofsky's studies of kyphoscoliosis established the two mechanical facts this case rests on: chest-wall compliance is reduced in proportion to the curve, and lung compliance falls secondarily because the lungs are never fully inflated [1]. Hypercapnia becomes common when vital capacity falls below about 50% of predicted and the curve exceeds 100 degrees, and nocturnal hypoventilation precedes the daytime rise [2]. Long-term nocturnal noninvasive ventilation in this group gives some of the best survival of any indication, better than in COPD or ALS, because the lungs themselves are healthy [3]. The model's PaCO₂ at a vital capacity of 61%, 48.8 mmHg, is at the upper end of what published series report at that severity.

## Ventilation strategy: key takeaways

- **Follow the vital capacity, and act before the CO₂ moves.** PaCO₂ rose by only 5.8 mmHg across a fall from 61% to 19% of predicted.
- **The rate and the tidal volume change first.** A rising rate with a falling volume is the mechanical signature of restriction.
- **Check the night at every visit.** Awake PaCO₂ 55 became 59 mmHg asleep, with 22% of the night below 90%.
- **Set pressures to produce a volume, not a comfort level.** The chest wall needs a pressure difference large enough to inflate it; EPAP alone achieves nothing here, since there is no intrinsic PEEP.
- **Expect a good long-term result.** The lungs are normal, so nocturnal support in this group has the best published survival of any home-ventilation indication.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Progression is applied as step changes in lung and chest-wall compliance with inspiratory pressure fixed, so it cannot represent the respiratory muscle disadvantage that a distorted rib cage imposes on top of the compliance loss. The sleep run covers 3 hours rather than a full night.

## References

1. Bergofsky EH, Turino GM, Fishman AP. Cardiorespiratory failure in kyphoscoliosis. *Medicine (Baltimore)*. 1959;38:263–317. doi:10.1097/00005792-195909000-00004
2. Mezon BL, West P, Israels J, Kryger M. Sleep breathing abnormalities in kyphoscoliosis. *Am Rev Respir Dis*. 1980;122(4):617–621. doi:10.1164/arrd.1980.122.4.617
3. Simonds AK, Elliott MW. Outcome of domiciliary nasal intermittent positive pressure ventilation in restrictive and obstructive disorders. *Thorax*. 1995;50(6):604–609. doi:10.1136/thx.50.6.604
