# Case 46. Baby A.: home AVAPS in severe BPD

*A VentiVerse skill-practice case study. Companion to Chapter 45 (Bronchopulmonary Dysplasia) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

A. was born at 24 weeks. At 9 months he weighs 7 kg, has severe BPD and is on 25% oxygen by nasal cannula. His awake PaCO₂ is 58 mmHg with a bicarbonate of 29. CPAP 7 in hospital has not lowered it. The team wants to send him home on noninvasive ventilation without a tracheostomy, with an awake PaCO₂ below 52 mmHg and an SaO₂ of 92% or higher.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 45 models severe BPD as a small, stiff lung with high airway resistance. His problem is that his breaths are small, not that his airways collapse, so CPAP has little to work on.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours awake in VentiVerse, and the final setting was also run overnight. Pressures are in cmH₂O; AVAPS shows the IPAP range.*

## What happened

On CPAP 7 the simulated infant had a PaCO₂ of 59.9 mmHg in the second hour, with breaths of 51 mL at 44/min. His SaO₂ was 96.0%. CPAP kept his saturation up but did not ventilate him.

### Attempt A: conventional bilevel first

Before trying a volume-assured mode, the team tried the conventional bilevel they knew: S/T 13/5 with a backup of 30 and a Ti of 0.5 s. His breaths grew to 56 mL and his rate fell to 37/min. His PaCO₂ came down to 54.6 mmHg, better than CPAP but still above the goal.

### Attempt B: AVAPS with a cautious volume

AVAPS was set with IPAP 12–20 over EPAP 5, but the target volume was set at 45 mL, about 6 mL/kg, out of concern for his fragile lungs. He already breathed more than 45 mL, so AVAPS never raised the pressure above its minimum of 7 cmH₂O. His PaCO₂ was 55.3 mmHg, no better than the bilevel.

### Final: AVAPS at the published volume

The target volume was raised to 60 mL, about 9 mL/kg, as in the published case. AVAPS raised the pressure support to a mean of 12 cmH₂O and his breaths to 59 mL. His rate fell to 34/min, and the backup delivered 8% of his breaths. His PaCO₂ was 51.5 mmHg and his SaO₂ 97.4%, meeting both goals. That is about 2 mmHg above the top of the published infant's 40–50 mmHg on the same prescription; the case goal allows for this model bias.

### Check: a larger volume

A target of 70 mL, about 10 mL/kg, lowered his PaCO₂ to 48.2 mmHg, but the pressure support sat at its ceiling and the backup delivered 61% of his breaths. It departs from the published prescription, so the case keeps 60 mL.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback, awake on CPAP 7 and on the final AVAPS setting. VentiVerse simulation output.*

### The first night at home

The final setting was then run overnight. Asleep the pressure support rose to its ceiling of 15 cmH₂O, and his breaths fell to 51 mL in N2 sleep and 34 mL in REM. His PaCO₂ rose to 58.7 mmHg in N2 and 64.2 in REM, and his SaO₂ was 96.3% in N2 and 94.9% in REM.

### Check: adult timing copied at handover

At the handover the timing was copied from an adult AVAPS order: backup 15 and Ti 1.0 s. In the model this made no difference awake (PaCO₂ 51.2 mmHg, with him triggering every breath) or in N2 sleep (58.4). In REM it was worse (67.5 mmHg, SaO₂ 93.9%), because without the backup of 30 nothing covered the pauses in his own breathing. He breathed faster than 15/min while awake, so the backup never fired.

## The blind runs

**Table 1. VentiVerse simulation output.** Awake values are means over the second hour. Sleep values are means by stage from the second hour to the end of the night.

| Setting | Awake PaCO₂ (mmHg) | SaO₂ (%) | VT (mL) | Rate (/min) | Mean PS (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|
| Found: CPAP 7 | 59.9 | 96.0 | 51 | 44 | 0 | 0 |
| A: S/T 13/5, backup 30 | 54.6 | 97.0 | 56 | 37 | 8.0 | 1 |
| B: AVAPS 45 mL | 55.3 | 96.9 | 55 | 38 | 7.0 | 0 |
| Final: AVAPS 60 mL | 51.5 | 97.4 | 59 | 34 | 12.0 | 8 |
| Check: AVAPS 70 mL | 48.2 | 97.9 | 61 | 31 | 14.9 | 61 |
| Check: AVAPS 60 mL, backup 15, Ti 1.0 | 51.2 | 97.5 | 60 | 33 | 12.0 | 0 |

**Table 2. VentiVerse simulation output.** The final setting overnight.

| Setting | N2 PaCO₂ | REM PaCO₂ | REM SaO₂ (%) | REM VT (mL) |
|---|---|---|---|---|
| Final: AVAPS 60 mL, backup 30, Ti 0.5 | 58.7 | 64.2 | 94.9 | 34 |
| Check: AVAPS 60 mL, backup 15, Ti 1.0 | 58.4 | 67.5 | 93.9 | 48 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory effort through the four awake runs, as 15-breath moving averages. VentiVerse simulation output.*

![Night trends](fig_trend_night.png)

*Figure 5. The two overnight runs, as 15-breath moving averages. The shaded area is sleep. VentiVerse simulation output.*

## How this compares with real patients

Saddi and colleagues described a boy born at 24 weeks with severe BPD whose capillary PCO₂ fluctuated between 70 and 126 mmHg on low-flow oxygen [1]. Conventional nasal bilevel lowered his transcutaneous CO₂ to 62–73 mmHg. On AVAPS it fell to 40–50 mmHg, and he went home without a tracheostomy. His final settings were IPAP 12–20, EPAP 5, Ti 0.5 s, backup 30 and a target volume of 60 mL, about 10 mL/kg. These are the case's final settings.

The model reproduces the order of the published steps: bilevel helped, AVAPS helped more. On the published prescription it runs about 2 mmHg above the published range awake (51.5 against 40–50 mmHg). Asleep the gap is larger: the simulated infant's PaCO₂ rose to 59–64 mmHg with the pressure at its ceiling. Either the model's loss of drive in sleep is larger than in this infant, or the infant never needed his maximum IPAP. Chapter 45 discusses this gap.

Adult timing made no difference awake. Only in REM did the published backup of 30 earn its place.

## Teaching points

- In severe BPD the problem is small breaths; CPAP does not make them larger.
- An AVAPS volume target below what the infant already breathes does nothing.
- Set the volume target from the published experience, about 9–10 mL/kg, and give the pressure room to rise.
- Check the night: a setting that works awake may sit at its ceiling in sleep.
- Use a backup near the infant's own rate; it covers REM pauses.

## Limitations

The results are VentiVerse simulation output from one deterministic infant. The model has no airway malacia, leak, feeding or crying, and no pulmonary hypertension response. The published infant's PCO₂ before treatment was much higher than the preset's, and on the published settings the model's awake PaCO₂ runs about 2 mmHg above his. The model's AVAPS adjusts pressure breath by breath, which is simpler than the device's algorithm.


## References

1. Saddi V, Thambipillay G, Teng A. Non-invasive home ventilation using the average volume assured pressure support feature in an infant with severe bronchopulmonary dysplasia and chronic respiratory failure. *Pediatric Investigation*. 2020;4(3):222–224. doi:10.1002/ped4.12221
