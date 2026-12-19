# Case 23. Mrs K.: an acute exacerbation of IPF

*A VentiVerse skill-practice case study. Companion to Chapter 35 (Idiopathic pulmonary fibrosis) and Chapter 14 (Noninvasive ventilation) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

Mrs K. is 68, weighs 65 kg and has idiopathic pulmonary fibrosis with an FVC of 41% predicted. Over a week she has developed new bilateral ground-glass opacity, and no infection, heart failure or embolism has been found: an acute exacerbation. On a Venturi mask at FiO₂ 0.40 her SaO₂ is 93%, PaCO₂ 38 mmHg and rate 33/min. She is distressed but alert. The case asks for support that keeps her SaO₂ above 91% without driving PaCO₂ below 35 mmHg with large tidal volumes.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Her hypoxemia comes from shunt through lung that has filled with new injury on top of fibrosis. Chapter 35 models the exacerbation as a shunt fraction of 0.35 and a high neural breathing rate; the fibrotic lung around it cannot be recruited.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

### The resident's start: S/T 18/8

The resident starts bilevel S/T 18/8 with backup 12 and FiO₂ 0.40 "to rest her". The simulated patient stopped fighting: her rate fell to 12/min and her effort to 2% of maximum. Each breath was 556 mL, 8.6 mL/kg, and PaCO₂ fell to 32.8 mmHg with pH 7.42. SaO₂ was 91.6%, no better than on the Venturi mask. The pressure support was ventilating her, not oxygenating her, and the large breaths were going into the few compliant units left.

### Attempt A: less support, more PEEP

The night registrar sees the large tidal volumes and cuts pressure support to 5, but raises PEEP to 10 "to recruit the ground glass": S/T 15/10. Tidal volume fell to 480 mL, still 7.4 mL/kg, and PaCO₂ stayed at 33.6 mmHg. SaO₂ was 91.3%. The extra PEEP recruited nothing.

### Attempt B: CPAP 10

Pressure support is stopped and CPAP 10 kept for oxygenation. Her own pattern returned: 34.5 breaths a minute of 315 mL, PaCO₂ 37.5 mmHg, SaO₂ 91.1%. On paper this met both goals, by 0.1 percentage point of saturation. PEEP 10 was not helping the oxygen: in the model it opened no lung and lowered cardiac output to 4.56 L/min, against 4.82 on CPAP 5, and Tonelli et al. found that in AE-IPF higher PEEP went with a lower PaO₂/FiO₂ and lower dynamic compliance [1].

### Attempt C: take the mask off, give oxygen

The next idea is that if PEEP does nothing, the mask can come off: FiO₂ 0.60 by Venturi mask with no pressure. SaO₂ rose to 93.9%. But her rate rose to 36/min, her effort to 19% of maximum, and PaCO₂ to 43.9 mmHg with pH 7.30. Without any pressure, the whole load of a stiff, injured lung was on her muscles.

### Final: CPAP 5, FiO₂ 0.60

The answer combined the two lessons: FiO₂ for oxygen and a low CPAP to unload her breathing. CPAP 5 at FiO₂ 0.60 gave SaO₂ 94.0%, PaCO₂ 38.6 mmHg, pH 7.35, and an effort of 14% of maximum, with her own breaths of 312 mL at 33/min.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and blind-run playback, the resident's start and the final setting. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run. VT in mL/kg uses her actual weight of 65 kg.

| Setting | Peak (cmH₂O) | VT (mL) | VT (mL/kg) | RR (/min) | PaCO₂ (mmHg) | pH | SaO₂ (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|
| Found: S/T 18/8, FiO₂ 0.40 | 18 | 556 | 8.6 | 12 | 32.8 | 7.42 | 91.6 | 2 |
| A: S/T 15/10, FiO₂ 0.40 | 15 | 480 | 7.4 | 16 | 33.6 | 7.41 | 91.3 | 11 |
| B: CPAP 10, FiO₂ 0.40 | 10 | 315 | 4.8 | 34 | 37.5 | 7.37 | 91.1 | 14 |
| C: FiO₂ 0.60, no pressure | 3 | 399 | 6.1 | 36 | 43.9 | 7.30 | 93.9 | 19 |
| Final: CPAP 5, FiO₂ 0.60 | 5 | 312 | 4.8 | 33 | 38.6 | 7.35 | 94.0 | 14 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, tidal volume and inspiratory effort over four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Tonelli et al. measured esophageal pressure in AE-IPF patients before and after 2 hours of NIV. The esophageal pressure swing fell from 27 to 16 cmH₂O, rate from 34 to 27/min and minute ventilation from 21 to 18 L/min, with no significant change in tidal volume or dynamic compliance [1]. The simulated patient's unsupported rate of 33–36/min matches their baseline. The model departs from them on the bilevel runs: at PS 10 the simulated patient handed her breathing to the ventilator and took breaths of 8.6 mL/kg, while their patients kept their tidal volume.

Yokoyama et al. reported 11 AE-IPF patients treated with NIV, 6 on CPAP (mean 10.1 cmH₂O) and 5 on S/T (mean 15.0/10.2). Five avoided intubation and survived more than 3 months; the six who failed NIV died within 3 months [2]. No mode has been shown to change that outcome.

## Teaching points

- In AE-IPF, hypoxemia is shunt through lung that does not recruit. FiO₂ is the tool for oxygen.
- PEEP adds airway pressure without opening lung.
- High pressure support buys large tidal volumes and hypocapnia, not oxygen.
- Oxygen alone leaves the whole load on her muscles; a low CPAP shares it.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The exacerbation was modeled as a fixed shunt; its progression, steroid treatment and the poor prognosis that dominates this disease were not modeled.

## References

1. Tonelli R, Castaniere I, Cortegiani A, Tabb\`i L, Fantini R, Andrisani D, et al. Inspiratory effort and respiratory mechanics in patients with acute exacerbation of idiopathic pulmonary fibrosis: a preliminary matched control study. *Pulmonology*. 2023;29(6):469–477. doi:10.1016/j.pulmoe.2022.08.004
2. Yokoyama T, Kondoh Y, Taniguchi H, Kataoka K, Kato K, Nishiyama O, et al. Noninvasive ventilation in acute exacerbation of idiopathic pulmonary fibrosis. *Internal Medicine*. 2010;49(15):1509–1514. doi:10.2169/internalmedicine.49.3222
