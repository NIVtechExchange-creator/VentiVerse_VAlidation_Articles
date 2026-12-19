# Case 27. Mr T.: very severe kyphoscoliosis, volume target and EPAP

*A VentiVerse skill-practice case study. Companion to Chapter 34 (Kyphoscoliosis) and Chapter 14 (Noninvasive ventilation) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology. *Cases 25 and 26 follow a patient with a less severe chest wall.*

## The patient

Mr T. is 45, weighs 65 kg and is 170 cm tall, with an ideal body weight of about 66 kg. He has thoracic scoliosis with a Cobb angle above 100° and an FVC of 0.5 L, 19% predicted. He uses S/T 18/10 with backup 14 at night, chosen because "higher EPAP holds the lungs open", but his morning PaCO₂ is still about 57 mmHg with HCO₃⁻ 31. The case asks for a night prescription with sleep PaCO₂ between 38 and 54 mmHg and no time below 90% saturation.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Kinnear et al. described 53 adults with thoracic scoliosis established on home NIV in Nottingham. Their mean FVC was 0.5 L (18.5% predicted), their Cobb angle 101°, and their PaCO₂ before NIV 55 ± 23 mmHg; survival was 96% at 5 years and 88% at 10 [1]. Mr T. is built on that cohort. Chapter 34 describes the FVC 19% model.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for one 8-hour night in VentiVerse: 2 hours awake, then 6 hours asleep. In AVAPS, pressure support moves between 4 and 25 cmH₂O to reach the volume target.*

## What happened

On his own prescription, S/T 18/10, the simulated patient's sleep PaCO₂ averaged 57.4 mmHg and peaked at 62.7. Pressure support was only 8 cmH₂O, and he triggered 96% of his own breaths at 315 mL.

### Attempt A: drop the EPAP, and the IPAP with it

The first review spots the problem in the prescription, but fixes only half of it. EPAP goes down to 5, and IPAP comes down to 15 to keep the peak pressure modest. Pressure support rose by only 2 cmH₂O, and sleep PaCO₂ fell by less than 1 mmHg, to 56.7. With no intrinsic PEEP and no upper-airway collapse in this patient, the EPAP of 10 had been doing nothing except using up pressure that could have gone to IPAP − EPAP.

### Attempt B: AVAPS at his usual tidal volume

The next idea is a volume target, so that the device finds the pressure. The target is set at 300 mL, close to what he was already breathing. AVAPS did what it was told: the tidal volume was exactly 300 mL, pressure support settled near 6 cmH₂O, and sleep PaCO₂ was 58.8 mmHg, the worst of the night runs. A volume target only helps if the target is more than the patient already achieves.

### Attempt C: fixed pressure support 15

Back on fixed pressure, S/T 20/5 gave a tidal volume of 385 mL and a sleep PaCO₂ of 44.6 mmHg at a peak of 20 cmH₂O. This met the goals. He stopped triggering, and the backup rate of 14 carried every breath.

### Attempt D: AVAPS 400 mL

Wanting the flexibility of a volume target, and aiming for a normal CO₂, the team returns to AVAPS with a target of 400 mL, about 6 mL/kg of ideal body weight. Sleep PaCO₂ was 42.2 mmHg with pH 7.47 and a mean peak pressure of 20.6 cmH₂O. That too was inside the range, but at the alkalotic end for a man whose kidneys hold HCO₃⁻ at 31; the next morning's gas would start from there.

### Final: AVAPS 350 mL

The case's answer is a target of 350 mL, 5.3 mL/kg of ideal body weight. Sleep PaCO₂ averaged 52.0 mmHg with a peak of 54.5, pH 7.39, and sleep SaO₂ 95.0%, with a mean peak pressure of 18.6 cmH₂O, the lowest of the three runs that met the goals. It is a first step that lowers his sleep CO₂ by about 5 mmHg from his own prescription without overshooting.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback, his own prescription and the final setting. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** One 8-hour night per run: 2 hours awake, 6 hours asleep. Backup 14, Ti 1.2 s, room air. AVAPS ran with EPAP 5 and PS 4–25. No run spent any sleep time below 90% saturation.

| Setting | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep pH | Sleep SaO₂ (%) | VT (mL) | Triggered (%) | Effort (% max) | Mean peak pressure (cmH₂O) |
|---|---|---|---|---|---|---|---|---|
| Found: S/T 18/10 | 54.8 | 57.4 / 62.7 | 7.35 | 92.7 | 315 | 96 | 16 | 17.6 |
| A: S/T 15/5 | 54.0 | 56.7 / 61.6 | 7.35 | 93.1 | 323 | 70 | 11 | 14.7 |
| B: AVAPS 300 mL | 57.5 | 58.8 / 62.8 | 7.34 | 92.1 | 300 | 98 | 18 | 11.4 |
| C: S/T 20/5 | 50.2 | 44.6 / 48.8 | 7.45 | 96.9 | 385 | 0 | 0 | 20.0 |
| D: AVAPS 400 mL | 49.6 | 42.2 / 47.4 | 7.47 | 97.3 | 400 | 0 | 0 | 20.6 |
| Final: AVAPS 350 mL | 52.6 | 52.0 / 54.5 | 7.39 | 95.0 | 350 | 0 | 0 | 18.6 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, tidal volume, SaO₂ and inspiratory effort through the night for four of the runs, as 15-breath moving averages. Sleep begins at 2 hours. VentiVerse simulation output.*

## How this compares with real patients

Piesiak et al. treated 12 patients with advanced kyphoscoliosis, baseline PaCO₂ 9.51 kPa (71 mmHg), with volume-targeted NIV. Daytime PaCO₂ fell by 1.8 kPa (14 mmHg) after 5 days and by 2.7 kPa (20 mmHg) after a year, and mean sleep SaO₂ rose from 83.2% to 89.4% [2]. The simulated patient starts lower, at 57 mmHg, because the model does not reach their baseline unsupported; on the final setting his awake PaCO₂ was 52.6 and his sleep PaCO₂ 52.0 on the first night. Kinnear et al. did not report settings, so the model's titration has no direct published comparison [1].

## Teaching points

- In a stiff chest wall with normal airways, EPAP above what the airway needs takes pressure away from ventilation.
- A volume target at the patient's current tidal volume changes nothing.
- Several settings can meet the goal. Choose the one with the lowest pressure that does not overshoot.
- Mind the HCO₃⁻: a patient with chronic hypercapnia becomes alkalotic quickly if ventilation is normalized in one night.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, one night per setting. Sleep was modeled without upper-airway collapse, and HCO₃⁻ did not adapt over a single night.

## References

1. Kinnear W, Watson L, Smith P, Johnson L, Burrows S, Caulton K, et al. Long-term survival on noninvasive ventilation in adults with thoracic scoliosis. *Respiratory Care*. 2021;66(6):972–975. doi:10.4187/respcare.07848
2. Piesiak P, Brzecka A, Kosacka M, Jankowska R. Efficacy of noninvasive volume targeted ventilation in patients with chronic respiratory failure due to kyphoscoliosis. *Advances in Experimental Medicine and Biology*. 2015;838:53–58. doi:10.1007/5584_2014_68
