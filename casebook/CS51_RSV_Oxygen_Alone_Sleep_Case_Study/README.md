# Case 51. Baby L.: oxygen alone during sleep in RSV bronchiolitis

*A VentiVerse skill-practice case study. Companion to Chapter 46 (RSV Bronchiolitis) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

L. is 6 weeks old, weighs 4.3 kg and has RSV bronchiolitis. He saturates 95% on 30% oxygen by mask, so oxygen was felt to be enough. The case starts with him asleep, and his CO₂ is climbing: his gas shows pH 7.08 and PaCO₂ 76 mmHg. The team must add support to bring his NREM PaCO₂ below 66 mmHg while keeping his SaO₂ above 92%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 46 models RSV bronchiolitis as expiratory flow limitation with gas trapping. In sleep his drive falls, his breaths shrink, and the load of the trapped gas stays.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On 30% oxygen the simulated night showed what the oximeter was hiding. His PaCO₂ was 74 mmHg awake, averaged 82.5 in NREM sleep and reached 94.1 in REM. His SaO₂ was 95% awake but averaged 91% asleep, below 90% for 37% of his sleep. His breaths fell from 27 mL awake to 18 mL in REM.

### Attempt A: more oxygen when the saturation dips

His saturation dipped toward 91% in REM, so the oxygen was raised to 40%. His SaO₂ rose to 97–98%, and his PaCO₂ was unchanged (NREM 82.3, REM 93.2). The alarms stopped while he stayed just as acidotic.

### Attempt B: high flow

High flow at 13 L/min, the ward's standard escalation, lowered his NREM PaCO₂ to 79.0 mmHg, with REM at 90.1. It helped a little but left him far above the goal.

### Attempt C: CPAP 4

Low CPAP was tried as a gentle start. His NREM PaCO₂ fell to 73.5 mmHg, and his intrinsic PEEP to 5.9 cmH₂O.

### Attempt D: CPAP 7

CPAP 7, the level that worked best in Essouri's infants, lowered his intrinsic PEEP to 3.1 cmH₂O and his NREM PaCO₂ to 66.6 mmHg, just missing the goal. His PaCO₂ was 69.6 in N2 and 73.3 in N3 sleep, with REM at 77.1.

### Attempt E: bilevel S/T 14/6

Inspiratory support was added: S/T 14/6 with a backup of 30. His NREM PaCO₂ fell to 62.7 mmHg and his REM to 71.1. He triggered nearly every breath himself.

### Attempt F: a faster backup to cover apneas

Because infants with RSV can have apneas, the backup was raised to 40. In sleep his own rate sometimes fell below 40/min, so 8% of his breaths became machine breaths. Those breaths were short, and his REM breaths fell to 12 mL. His NREM PaCO₂ was 62.5 mmHg and his REM 70.8, no better than backup 30.

### Final: S/T 16/6, backup 30

Pressure support was raised by 2 cmH₂O to 10. His NREM PaCO₂ fell to 61.5 mmHg and his REM to 69.2, with an SaO₂ of 97% and a peak pressure of 16 cmH₂O. This met the goal with a margin. REM remained the hardest part of the night on every setting.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback, asleep on oxygen alone and on S/T 16/6. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means by sleep stage, from the second hour to the end of the night.

| Setting | NREM PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | REM SaO₂ (%) | REM VT (mL) | Intrinsic PEEP (cmH₂O) |
|---|---|---|---|---|---|---|
| Found: FiO₂ 0.30 | 82.5 | — | 94.1 | 88.0 | 18 | 7.7 |
| A: FiO₂ 0.40 | 82.3 | 88.6 | 93.2 | 97.0 | 17 | 7.4 |
| B: high flow 13 L/min | 79.0 | 89.1 | 90.1 | 89.8 | 18 | 7.1 |
| C: CPAP 4 | 73.5 | 80.4 | 85.6 | 91.9 | 19 | 5.9 |
| D: CPAP 7 | 66.6 | 73.3 | 77.1 | 94.5 | 19 | 3.1 |
| E: S/T 14/6, backup 30 | 62.7 | 68.8 | 71.1 | 95.8 | 19 | 4.9 |
| F: S/T 14/6, backup 40 | 62.5 | 69.8 | 70.8 | 95.8 | 12 | 4.7 |
| Final: S/T 16/6, backup 30 | 61.5 | 68.8 | 69.2 | 96.2 | 19 | 5.1 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory effort through four of the nights, as 15-breath moving averages. The shaded area is sleep. VentiVerse simulation output.*

## How this compares with real patients

Ralston and Hill reviewed the incidence of apnea in 5,575 infants hospitalized with RSV [1]. It ranged from 1.2% to 23.8% across studies and was higher in infants born preterm. Recent studies found an incidence below 1% in previously healthy term infants. Essouri and colleagues found that CPAP 7 gave the greatest fall in effort in severe RSV bronchiolitis, with transcutaneous CO₂ falling from 61.5 to 49 mmHg [2].

The model has no central apnea in this preset; its sleep hypoventilation comes from smaller breaths against a trapped-gas load. No published series reports sleep-stage PaCO₂ on oxygen against CPAP or bilevel in RSV. The size of the REM rise in this case is a model prediction, set out in Chapter 46.

## Teaching points

- A good saturation on oxygen can hide severe hypoventilation in sleep.
- More oxygen silences the alarm and leaves the CO₂ where it was.
- CPAP close to the intrinsic PEEP helps; inspiratory support adds margin in sleep.
- A backup faster than the infant's sleeping rate fires short breaths that do not help.

## Limitations

The results are VentiVerse simulation output from one deterministic infant. The model has no central apnea, secretions, feeding or crying, and its fall in effort on CPAP is smaller than published. The case's starting gas is more severe than most infants on oxygen alone would reach before escalation.


## References

1. Ralston S, Hill V. Incidence of apnea in infants hospitalized with respiratory syncytial virus bronchiolitis: a systematic review. *The Journal of Pediatrics*. 2009;155(5):728–733. doi:10.1016/j.jpeds.2009.04.063
2. Essouri S, Durand P, Chevret L, Balu L, Devictor D, Fauroux B, et al. Optimal level of nasal continuous positive airway pressure in severe viral bronchiolitis. *Intensive Care Medicine*. 2011;37(12):2002–2007. doi:10.1007/s00134-011-2372-4
