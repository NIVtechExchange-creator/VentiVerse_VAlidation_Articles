# A Fever on Top of an Exacerbation of COPD

### 65-year-old, 72 kg male


## The patient

The patient is 65, weighs 72 kg and has severe COPD, FEV₁ 32% predicted. He was admitted yesterday with an infective exacerbation. The night team started S/T 16/3, FiO₂ 0.28 and a backup rate of 10, keeping EPAP low because his chest is hyperinflated, and this held him overnight. This morning his temperature is 39.2 °C. He looks distressed, his SpO₂ is slipping, and the blood gas on the same settings shows pH 7.32 and PaCO₂ 54 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Fever raises carbon dioxide production by about 30%, and the extra ventilation has to come from somewhere. His airway resistance is 20 cmH₂O/L/s and his respiratory-system compliance about 112 mL/cmH₂O, so his expiratory time constant is about 2.2 s, and he is already breathing 24 times a minute. The case asks for a PaCO₂ below 50 mmHg and a pH above 7.30, without over-ventilating him below 38 mmHg.

## The disease

A COPD exacerbation is an acute worsening of dyspnea, cough and sputum, most often triggered by viral or bacterial infection. The physiological core is a sudden rise in airway resistance and expiratory flow limitation in a patient who already has little ventilatory reserve. The breathing pattern becomes rapid and shallow, expiration is cut short before the lung empties, and air is trapped. Trapped air raises end-expiratory lung volume, creates intrinsic PEEP and flattens the diaphragm, so each breath costs more effort while delivering less alveolar ventilation.

When the load exceeds the capacity of the respiratory muscles, PaCO₂ rises faster than the kidneys can buffer it and acute respiratory acidosis develops. Many patients with severe COPD live with a chronically raised PaCO₂ and a compensating bicarbonate. The clinical question is therefore whether the acute component is producing acidemia, and whether it is improving with treatment.

*From Chapter 41 (Acute Exacerbation of COPD).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse at the febrile metabolic rate, with backup 10. Pressures are in cmH₂O.*

## What happened

On his overnight settings, S/T 16/3, the simulated patient settled at a PaCO₂ of 53.6 mmHg and pH 7.32. He breathed 24/min with tidal volumes of 453 mL, intrinsic PEEP was 6.2 cmH₂O, and his inspiratory effort was 36% of his maximum. Each effort has to overcome that 6.2 cmH₂O before the ventilator can trigger.

### Attempt A: turn up the oxygen

The nurse reports the falling SpO₂ first, and the first response is to raise FiO₂ to 0.40. SaO₂ rose from 96.7% to 99.0%. Nothing else improved: PaCO₂ rose to 54.6 mmHg and effort to 37% of maximum. The saturation was never his problem; ventilation was, and the oximeter can no longer show it. Chapter 41 discusses oxygen targets in hypercapnic exacerbations.

### Attempt B: more pressure

Back on FiO₂ 0.28, the registrar raises IPAP from 16 to 23, PS 20, still on EPAP 3, to "give him the extra ventilation the fever needs". He got worse. The tidal volume rose to 511 mL, but intrinsic PEEP climbed from 6.2 to 10.8 cmH₂O, his rate rose from 24 to 29/min and his effort from 36% to 46% of maximum. PaCO₂ rose to 60.2 mmHg and the pH fell to 7.27.

**A note on the numbers.** A larger breath in a lung with a 2.2 s time constant needs more time to empty, and at 29/min each breath lasts about 2 s. The extra volume stays in the chest as trapped gas, so intrinsic PEEP rises to 10.8 cmH₂O while the external EPAP stays at 3. Each effort now has to overcome 10.8 cmH₂O of intrinsic PEEP before the ventilator triggers, the muscles tire faster, and the drive answers with a faster rate that shortens expiration again. The extra pressure became trapped gas and a larger threshold load, not alveolar ventilation.

### Attempt C: AVAPS, with EPAP raised to 6

The respiratory therapist suggests AVAPS, so that the device finds the pressure for a target of 600 mL, about 8 mL/kg, with pressure support from 8 to 25 cmH₂O. The consultant agrees and asks for EPAP 6. PaCO₂ fell to 43.7 mmHg with pH 7.40, and his effort fell to 16% of maximum. But pressure support settled near 17 cmH₂O, delivered breaths were 586 mL, and one effort in three (33%) no longer triggered the ventilator: those efforts started while he was still exhaling a large breath. The delivered rate fell to about 15/min while his own rate stayed near 22/min.

That is over-assistance. An ineffective-effort rate of 33% is far above the 10% asynchrony index that Thille et al. associated with longer mechanical ventilation [3], and in their later study lowering the assistance reduced ineffective efforts without increasing the patient's inspiratory effort [4].

### Final: back to S/T, with EPAP 6

The consultant returns to the overnight pressure support of 13 cmH₂O but keeps the EPAP of 6: S/T 19/6. PaCO₂ fell to 48.7 mmHg with pH 7.36, intrinsic PEEP fell to 5.3 cmH₂O, effort fell to 26% of maximum, and every effort triggered. Every goal in the case was met with the overnight pressure support. EPAP did the work. An external PEEP close to his intrinsic PEEP offsets the threshold load without adding hyperinflation; this is the pattern Ranieri et al. measured in flow-limited COPD [1], and Appendini et al. showed that adding PEEP at 80–90% of intrinsic PEEP to pressure support lowers the diaphragm's work [2].


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Overnight: S/T 16/3, FiO₂ 0.28, backup 10 and at Final: S/T 19/6, FiO₂ 0.28, backup 10: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the last 30 minutes of each 2-hour run at the febrile metabolic rate, backup 10. PS is the mean delivered pressure support; VT is the mean of delivered breaths.

| Run | Setting | PS (cmH₂O) | VT (mL) | Delivered rate (/min) | Ineffective efforts (%) | Intrinsic PEEP (cmH₂O) | Effort (% max) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| Overnight | S/T 16/3, FiO₂ 0.28 | 13.0 | 453 | 24.4 | 0 | 6.2 | 36 | 53.6 | 7.32 | 96.7 |
| A | S/T 16/3, FiO₂ 0.40 | 13.0 | 463 | 24.4 | 0 | 6.2 | 37 | 54.6 | 7.31 | 99.0 |
| B | S/T 23/3, FiO₂ 0.28 | 20.0 | 511 | 29.4 | 0 | 10.8 | 46 | 60.2 | 7.27 | 95.4 |
| C | AVAPS 600, PS 8–25, EPAP 6 | 17.3 | 586 | 14.8 | 33 | 7.4 | 16 | 43.7 | 7.40 | 97.9 |
| Final | S/T 19/6, FiO₂ 0.28 | 13.0 | 432 | 22.4 | 0 | 5.3 | 26 | 48.7 | 7.36 | 97.4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Overnight = S/T 16/3, FiO₂ 0.28; A = S/T 16/3, FiO₂ 0.40; B = S/T 23/3, FiO₂ 0.28; C = AVAPS 600 mL, PS 8–25, EPAP 6; Final = S/T 19/6, FiO₂ 0.28. VentiVerse simulation output.*

## How this compares with real patients

Ranieri et al. found that in ventilated COPD patients with flow limitation, PEEP below about 85% of intrinsic PEEP did not add hyperinflation, while higher PEEP did [1]. Appendini et al. set PEEP at 80–90% of each patient's dynamic intrinsic PEEP during mask pressure support and found that intrinsic PEEP fell from 5.4 to 3.1 cmH₂O and the diaphragm pressure–time product by 37% [2]. In the final run an EPAP of 6, close to his intrinsic PEEP of 6.2 on EPAP 3, lowered intrinsic PEEP to 5.3 cmH₂O and effort by 26% at the same pressure support. Thille et al. found an asynchrony index above 10% in about a quarter of their patients, mostly from ineffective efforts, which were associated with higher pressure support and larger tidal volumes [3]. The model reproduces that link: the AVAPS run, with the largest delivered breaths, was the one with ineffective efforts.

## Ventilation strategy: key takeaways

- Oxygen restores the saturation and hides the hypoventilation.
- In severe COPD at a fast rate, more pressure on a low EPAP buys trapped gas and a higher threshold load, not ventilation.
- Look at intrinsic PEEP before IPAP − EPAP. Set EPAP against it, a little below the measured value.
- A volume target with a high ceiling can normalize the gas through over-assistance. Count the missed efforts; 33% is high asynchrony.
- The simplest fix that meets the goals is the right one: here, EPAP 6 at the overnight pressure support.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The fever was applied from the start of each run at a fixed 1.30 times the resting metabolic rate. The model's flow-limitation choke point is fixed at 4 cmH₂O, so the benefit of EPAP is the same in every run. Expiratory trigger settings and the patient's response to asynchrony over days were not modeled.

## References

1. Ranieri VM, Giuliani R, Cinnella G, et al. Physiologic effects of positive end-expiratory pressure in patients with chronic obstructive pulmonary disease during acute ventilatory failure and controlled mechanical ventilation. *American Review of Respiratory Disease*. 1993;147(1):5–13. PMID 8420430
2. Appendini L, Patessio A, Zanaboni S, et al. Physiologic effects of positive end-expiratory pressure and mask pressure support during exacerbations of chronic obstructive pulmonary disease. *American Journal of Respiratory and Critical Care Medicine*. 1994;149(5):1069–1076. PMID 8173743
3. Thille AW, Rodriguez P, Cabello B, Lellouche F, Brochard L. Patient-ventilator asynchrony during assisted mechanical ventilation. *Intensive Care Medicine*. 2006;32(10):1515–1522. doi:10.1007/s00134-006-0301-8
4. Thille AW, Cabello B, Galia F, Lyazidi A, Brochard L. Reduction of patient-ventilator asynchrony by reducing tidal volume during pressure-support ventilation. *Intensive Care Medicine*. 2008;34(8):1477–1486. doi:10.1007/s00134-008-1121-9
