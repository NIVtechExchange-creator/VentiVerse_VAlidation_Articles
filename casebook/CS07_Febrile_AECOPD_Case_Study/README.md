# Case 7. Mr E.: a fever on top of an exacerbation of COPD

*A VentiVerse skill-practice case study. Companion to Chapter 14 (Noninvasive ventilation) and Chapter 41 (Acute exacerbation of COPD) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology. *The mode comparison behind this case is in the companion article* Predictive Examples in the VentiVerse.

## The patient

Mr E. is 65, weighs 72 kg and has severe COPD, FEV₁ 32% predicted. He was admitted yesterday with an infective exacerbation and started on S/T 19/6, FiO₂ 0.28 and a backup rate of 10, which did well overnight. This morning his temperature is 39.2 °C. He looks distressed, his SpO₂ is slipping, and the blood gas on the same settings shows pH 7.30 and PaCO₂ 56 mmHg.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Fever raises carbon dioxide production by about 30%, and the extra ventilation has to come from somewhere. His airways resistance is 20 cmH₂O/L/s and his respiratory-system compliance about 112 mL/cmH₂O, so his expiratory time constant is about 2.2 s, and he is already breathing 25 times a minute. The case asks for a PaCO₂ below 50 mmHg and a pH above 7.30, without over-ventilating him below 38 mmHg.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse at the febrile metabolic rate, with EPAP 6 and backup 10.*

## What happened

On his overnight settings, S/T 19/6, the simulated patient settled at a PaCO₂ of 53.7 mmHg and pH 7.32. He breathed 24/min with tidal volumes of 391 mL, intrinsic PEEP was 7.9 cmH₂O, and his inspiratory effort was 36% of his maximum.

### Attempt A: turn up the oxygen

The nurse reports the falling SpO₂ first, and the first response is to raise FiO₂ to 0.40. SaO₂ rose from 96.7% to 99.0%. Nothing else improved: PaCO₂ rose to 54.7 mmHg and effort to 38% of maximum. The saturation was never his problem; ventilation was, and the oximeter can no longer show it. Chapter 41 discusses oxygen targets in hypercapnic exacerbations.

### Attempt B: more pressure

Back on FiO₂ 0.28, the registrar raises IPAP from 19 to 26, PS 20, to "give him the extra ventilation the fever needs". PaCO₂ did not move (53.8 mmHg) and neither did the tidal volume (405 mL). Intrinsic PEEP rose from 7.9 to 12.5 cmH₂O.

The waveforms show why. Each spontaneous breath cycles off when inspiratory flow has fallen far enough, and with a time constant of 2.2 s more pressure keeps flow up for longer. In a waveform recording at the same settings, inspiration lengthened from 0.74 to 1.24 s while his own rate stayed near 25/min, so expiration was cut from 1.69 to 1.22 s. About 360 mL of extra gas stayed in the chest at end-expiration. This is the delayed cycling that Tassaux et al. measured in COPD patients on pressure support, where the late cycle-off added to the inspiratory work and was relieved by an earlier expiratory trigger [1]. The extra pressure became trapped gas, not tidal volume.

### Attempt C: AVAPS, with a cautious ceiling

The respiratory therapist suggests AVAPS so that the device finds the pressure for a target of 600 mL, about 8 mL/kg. Wary of the trapping just seen, she limits pressure support to 8–18 cmH₂O. AVAPS climbed straight to its ceiling and stayed there: PS 18, tidal volume 410 mL, PaCO₂ 52.6 mmHg and pH 7.33, with intrinsic PEEP 10.5 cmH₂O. With a ceiling this low, AVAPS behaved like a fixed PS of 18.

### Final: AVAPS 600 mL, pressure support 8–25

The ceiling is raised to 25. The result was different in kind. Pressure support settled near 17.5 cmH₂O, below the old ceiling, but the breathing pattern changed. One effort in three no longer triggered the ventilator: those efforts started while he was still exhaling a large breath against high intrinsic PEEP. The delivered rate fell from 24 to about 15/min, each expiration grew longer, and the delivered breaths grew to 576 mL. PaCO₂ fell to 44.5 mmHg with pH 7.40, and his effort dropped to 18% of maximum. Every goal in the case was met.

The price is the asynchrony. An ineffective-effort rate of 33% is far above the 10% asynchrony index that Thille et al. associated with longer mechanical ventilation [2], and in their later study lowering pressure support reduced ineffective efforts without increasing the patient's inspiratory effort [3]. In the model, the missed efforts are what slowed the delivered rate and let him empty. In a patient they would also be the sign of over-assistance to watch on the monitor and to reassess as the fever settles.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and blind-run playback, first and final attempt. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Mean of the last 30 minutes of each 2-hour run at the febrile metabolic rate, EPAP 6, backup 10. PS is the mean delivered pressure support; VT is the mean of delivered breaths.

| Run | Setting | PS (cmH₂O) | VT (mL) | Delivered rate (/min) | Ineffective efforts (%) | Intrinsic PEEP (cmH₂O) | Effort (% max) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|---|---|
| Overnight | S/T 19/6, FiO₂ 0.28 | 13.0 | 391 | 24.4 | 0 | 7.9 | 36 | 53.7 | 7.32 | 96.7 |
| A | S/T 19/6, FiO₂ 0.40 | 13.0 | 398 | 24.4 | 0 | 7.9 | 38 | 54.7 | 7.31 | 99.0 |
| B | S/T 26/6, FiO₂ 0.28 | 20.0 | 405 | 24.7 | 0 | 12.5 | 36 | 53.8 | 7.32 | 96.6 |
| C | AVAPS 600, PS 8–18 | 18.0 | 410 | 23.7 | 0 | 10.5 | 34 | 52.6 | 7.33 | 96.8 |
| Final | AVAPS 600, PS 8–25 | 17.5 | 576 | 14.7 | 33 | 7.9 | 18 | 44.5 | 7.40 | 97.8 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, tidal volume, intrinsic PEEP and inspiratory effort over four of the runs, as 15-breath moving averages. In the final run the moving average of tidal volume includes the ineffective efforts as breaths of 0 mL. VentiVerse simulation output.*

## How this compares with real patients

Tassaux et al. found that in COPD patients on pressure support the ventilator's cycle-off often came late, and that raising the expiratory trigger shortened inspiration and lowered the inspiratory work [1]; the simulated patient's lengthening inspiration and rising intrinsic PEEP at higher pressure are the same mechanism. Thille et al. found an asynchrony index above 10% in about a quarter of their patients, mostly from ineffective efforts, which were associated with higher pressure support and larger tidal volumes; these patients spent longer on the ventilator [2]. The model reproduces that link: the run with the highest delivered tidal volume was the one with ineffective efforts. Where the model goes further than the literature is in the benefit: the missed efforts lowered the delivered rate enough to improve CO₂ clearance. That is a prediction of the model, not a published observation. The Predictive Examples article compares S/T, AVAPS and iVAPS over a longer fever course.

## Teaching points

- In severe COPD at a fast rate, more fixed pressure can buy trapped gas instead of tidal volume.
- Look at inspiratory time and intrinsic PEEP, not only IPAP − EPAP.
- A low pressure ceiling turns AVAPS into fixed pressure support.
- With a higher ceiling, the gas can normalize through missed efforts. Count them; 33% is high asynchrony.
- Oxygen restores the saturation and hides the hypoventilation.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The fever was applied from the start of each run at a fixed 1.30 times the resting metabolic rate. Expiratory trigger settings and the patient's response to asynchrony over days were not modeled.

## References

1. Tassaux D, Gainnier M, Battisti A, Jolliet P. Impact of expiratory trigger setting on delayed cycling and inspiratory muscle workload. *American Journal of Respiratory and Critical Care Medicine*. 2005;172(10):1283–1289. doi:10.1164/rccm.200407-880OC
2. Thille AW, Rodriguez P, Cabello B, Lellouche F, Brochard L. Patient-ventilator asynchrony during assisted mechanical ventilation. *Intensive Care Medicine*. 2006;32(10):1515–1522. doi:10.1007/s00134-006-0301-8
3. Thille AW, Cabello B, Galia F, Lyazidi A, Brochard L. Reduction of patient-ventilator asynchrony by reducing tidal volume during pressure-support ventilation. *Intensive Care Medicine*. 2008;34(8):1477–1486. doi:10.1007/s00134-008-1121-9
