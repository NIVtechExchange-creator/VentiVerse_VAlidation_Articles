# Oxygen Hides the Hypoventilation; Bilevel Support Treats It

### 10-year-old, 28 kg child with severe bronchiolitis obliterans

## The patient

The same 10-year-old, now with severe disease: FEV₁ 25% of predicted and a bicarbonate of 28 mEq/L, which records months of retained CO₂. The saturation on room air is 93%, which does not look like a reason to intervene. Three therapies are tried in turn, and only one of them changes the ventilation.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Bronchiolitis obliterans (BO), also called constrictive bronchiolitis, is a chronic obstruction of the small airways. In children it follows severe lower respiratory infection, most often adenovirus. The proposed sequence runs from epithelial injury and inflammation through fibroproliferative remodeling to constrictive bronchiolitis, with narrowing and eventual obliteration of the airway lumen.

Because the obliteration is patchy, some airways are closed, some are narrowed and some are nearly normal. This patchiness is the basis of the air trapping, mosaic attenuation and ventilation heterogeneity. A few children progress to chronic hypercapnia, worst in sleep.

*From Chapter 48 (Bronchiolitis Obliterans).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake. Pressures are in cmH₂O.*

## What happened

### Room air

PaCO₂ 53.3 mmHg with a pH of 7.33, held near normal by the raised bicarbonate. Saturation 93.2%, rate 31/min on 149 mL, intrinsic PEEP 2.1 cmH₂O, dead-space fraction 57% and 33% of capacity spent on every breath.

### FiO₂ 0.28

The saturation rises to 97.7% and the PaO₂ to 113 mmHg. The CO₂ rises slightly, to 54.5 mmHg, as the rate falls from 31 to 27/min; the effort is unchanged at 34% of capacity. Oxygen has removed the one visible sign of the problem and left the problem in place. A child treated this way looks better on the ward round and is no better ventilated, and the bicarbonate goes on rising.

### Nasal CPAP 5 on room air

Nothing changes: PaCO₂ 53.2 mmHg, tidal volume 150 mL, effort 33% of capacity, intrinsic PEEP 2.2 cmH₂O. Five cmH₂O is a little less than the trapped pressure it is meant to offset, and in any case a constant pressure cannot enlarge a breath. CPAP is the treatment for an airway that closes, not for a child who cannot move enough air.

### S/T 14 over 5 with a backup of 18

Nine cmH₂O of difference, over an EPAP that offsets most of the trapping, raises the tidal volume from 150 to 177 mL, 6.3 mL/kg, and lowers the dead-space fraction from 58% to 50%. PaCO₂ falls from 53.3 to 48.4 mmHg, the rate falls to 24/min and the effort from 33% to 23% of capacity, all on room air. Minute ventilation is almost unchanged, 4.3 against 4.6 L/min: the same total air, distributed into fewer and larger breaths, ventilates the alveoli better and costs the child a third less work.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on S/T: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The saturation on room air, 93.2%, is the point of the case rather than a mild finding. A child with a PaCO₂ of 53 mmHg and a bicarbonate of 28 can sit within the normal saturation range, so oximetry alone will not identify the hypoventilation. It takes a blood gas, a transcutaneous CO₂ measurement or the bicarbonate on a routine electrolyte panel.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 93.2 | 76 | 53.3 | 7.33 | 31 | 149 | 33 | 0 |
| A: FiO₂ 0.28 | 97.7 | 113 | 54.5 | 7.32 | 27 | 157 | 34 | 0 |
| B: nasal CPAP 5, room air | 93.2 | 76 | 53.2 | 7.33 | 31 | 150 | 33 | 0 |
| Final: S/T 14/5, backup 18 | 94.8 | 80 | 48.4 | 7.37 | 24 | 177 | 23 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The hypercapnic minority of children with post-infectious bronchiolitis obliterans are the ones in whom nocturnal noninvasive ventilation has been reported to improve gas exchange and symptoms, and the obstruction's fixed nature is why support rather than bronchodilation is the treatment [1,2]. The distinction this case turns on, between a saturation that oxygen can correct and a CO₂ that only ventilation can correct, is the same distinction established in adult chronic obstructive disease, where long-term oxygen improves survival in hypoxemic patients but does not treat hypoventilation, and where a pressure difference is required to reduce PaCO₂ [3]. In a child the additional consequence of untreated hypoventilation is on growth and on sleep quality.

## Ventilation strategy: key takeaways

- **A normal saturation does not exclude hypoventilation.** 93.2% on room air with a PaCO₂ of 53 mmHg.
- **The bicarbonate is the clue on a routine panel.** 28 mEq/L records months of retention.
- **CPAP alone does not ventilate.** It changed PaCO₂ by 0.0 mmHg and the effort not at all.
- **The pressure difference is the active ingredient.** Nine cmH₂O raised the breath by 27 mL and cut the work by a third.
- **Set EPAP against the trapping.** Here intrinsic PEEP was 2.1 cmH₂O, so an EPAP of 5 was about right before adding support.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake, over 2-hour runs; no run is long enough for the bicarbonate to change. Mask leak, sleep stages and the regional heterogeneity of the disease are not represented, and the model's respiratory rate in fixed obstruction is faster than published measurements in this population.

## References

1. Zhang L, Irion K, Kozakewich H, et al. Clinical course of postinfectious bronchiolitis obliterans. *Pediatr Pulmonol*. 2000;29(5):341–350. doi:10.1002/(sici)1099-0496(200005)29:5<341::aid-ppul2>3.0.co;2-4
2. Uyan ZS, Turan I, Ay P, et al. Sleep disordered breathing and sleep quality in children with bronchiolitis obliterans. *Pediatr Pulmonol*. 2016;51(3):308–315. doi:10.1002/ppul.23246
3. Köhnlein T, Windisch W, Köhler D, et al. Non-invasive positive pressure ventilation for the treatment of severe stable chronic obstructive pulmonary disease: a prospective, multicentre, randomised, controlled clinical trial. *Lancet Respir Med*. 2014;2(9):698–705. doi:10.1016/S2213-2600(14)70153-5
