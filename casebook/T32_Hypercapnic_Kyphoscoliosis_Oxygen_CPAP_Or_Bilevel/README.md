# Hypercapnic Kyphoscoliosis: Oxygen, CPAP or Bilevel?

### 58-year-old, 65 kg male

## The patient

A 58-year-old man with severe thoracic kyphoscoliosis is in chronic hypercapnic respiratory failure with a bicarbonate in the low 30s. His lungs are healthy; his chest wall is not. Four kinds of support are available in the ward, and three of them are wrong. This example runs all four.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Kyphoscoliosis combines lateral curvature and rotation of the spine with excessive posterior curvature. Respiratory failure becomes likely when the thoracic Cobb angle exceeds about 100° or the vital capacity falls below about 1–1.5 L.

The deformed rib cage is stiff and the inspiratory muscles work at a mechanical disadvantage. Respiratory-system and chest-wall compliance fall as the angle increases, and late in the disease the lung is stiff too: compressed, atelectatic and growth-limited. Inspiratory muscle strength is reduced, and hypoventilation appears first in sleep before daytime hypercapnia develops.

*From Chapter 34 (Kyphoscoliosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake. Pressures are in cmH₂O.*

## What happened

### Room air, unsupported

PaCO₂ 50.8 mmHg with a pH of 7.31, a rate of 18/min and a tidal volume of 313 mL, at an effort of 23% of capacity. Saturation 94.6%: the oxygen is not the problem.

### Oxygen, FiO₂ 0.28

The saturation goes to 98.1% and the PaO₂ to 123 mmHg, which looks like a success on the pulse oximeter. Meanwhile the rate falls from 18 to 14/min, minute ventilation falls from 5.5 to 4.8 L/min, and PaCO₂ rises from 50.8 to 54.2 mmHg. Oxygen has treated the number that was not abnormal and worsened the one that was.

### CPAP 8 on room air

Nothing changes: PaCO₂ 50.9 mmHg, tidal volume 323 mL, effort 24% of capacity, within noise of the unsupported run. CPAP offsets intrinsic PEEP and splints a collapsible airway. This patient has neither: his problem is that a stiff chest wall makes each breath small, and a pressure that is the same in inspiration and expiration cannot enlarge a breath.

### S/T 18 over 12, backup 14

Now there is a pressure difference, but only 6 cmH₂O of it, because the EPAP has been set high. PaCO₂ falls from 50.8 to 46.7 mmHg, the tidal volume rises to 375 mL and effort falls to 13%. It works, partly: the peak pressure of 18 cmH₂O is being spent mostly on holding the lung open rather than on inflating it.

### S/T 14 over 4, backup 14

The same peak pressure, redistributed: 10 cmH₂O of support instead of 6. The tidal volume is 386 mL, PaCO₂ falls to 44.3 mmHg with a pH of 7.36, the backup supplies 88% of the breaths and his own effort falls to 2% of capacity. Saturation is 96.4% on room air, without any oxygen. In restrictive disease the EPAP exists only to keep the mask circuit flushed; everything else should be support.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor unsupported and on the final settings: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** On the final settings his own effort falls to 2% of capacity and 88% of the breaths come from the backup rate. That is nearly complete capture, acceptable at night but more support than an awake patient needs. In practice the backup is set a few breaths below the patient's spontaneous rate, so that the machine supports rather than replaces him.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air, unsupported | 94.6 | 83 | 50.8 | 7.31 | 18 | 313 | 23 | 0 |
| A: FiO₂ 0.28 | 98.1 | 123 | 54.2 | 7.28 | 14 | 336 | 25 | 0 |
| B: CPAP 8 | 94.4 | 82 | 50.9 | 7.31 | 18 | 323 | 24 | 0 |
| C: S/T 18/12, backup 14 | 95.6 | 86 | 46.7 | 7.34 | 15 | 375 | 13 | 27 |
| Final: S/T 14/4, backup 14 | 96.4 | 89 | 44.3 | 7.36 | 14 | 386 | 2 | 88 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Oxygen without ventilation in chronic hypercapnic restriction is the error this case is built around, and it is documented in exacerbations of chest-wall disease and COPD alike: raising the inspired oxygen raises PaCO₂ through reduced drive, worsened ventilation–perfusion matching and the Haldane effect [1]. The effective treatment is nocturnal pressure-support ventilation, which in restrictive chest-wall disease gives better long-term survival than in any other home-ventilation indication, because the lungs are healthy [2,3]. The principle of setting EPAP low and support high in restriction follows directly from the mechanics: there is no intrinsic PEEP to offset, so every cmH₂O of EPAP is a cmH₂O not available for inflation.

## Ventilation strategy: key takeaways

- **Fix the ventilation, not the oximeter.** Oxygen raised the saturation to 98.1% and the PaCO₂ by 3.4 mmHg.
- **CPAP does nothing in pure restriction.** With no intrinsic PEEP and no collapsible airway, PaCO₂ moved 0.1 mmHg.
- **It is the difference between IPAP and EPAP that ventilates.** At the same peak pressure, 10 cmH₂O of support beat 6 by 2.4 mmHg of CO₂.
- **Keep EPAP low in restriction.** Use the minimum that clears the circuit, usually 4 cmH₂O; reserve high EPAP for trapping or obstructive apnea.
- **Correcting the ventilation corrects the oxygen.** The final setting gave 96.4% saturation on room air.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake, in 2-hour runs with no mask leak. No run is long enough for renal compensation, so the pH improvements here are the acute effect of changed ventilation only.

## References

1. Robinson TD, Freiberg DB, Regnis JA, Young IH. The role of hypoventilation and ventilation–perfusion redistribution in oxygen-induced hypercapnia during acute exacerbations of chronic obstructive pulmonary disease. *Am J Respir Crit Care Med*. 2000;161(5):1524–1529. doi:10.1164/ajrccm.161.5.9904119
2. Simonds AK, Elliott MW. Outcome of domiciliary nasal intermittent positive pressure ventilation in restrictive and obstructive disorders. *Thorax*. 1995;50(6):604–609. doi:10.1136/thx.50.6.604
3. Buyse B, Meersseman W, Demedts M. Treatment of chronic respiratory failure in kyphoscoliosis: oxygen or ventilation? *Eur Respir J*. 2003;22(3):525–528. doi:10.1183/09031936.03.00076103
