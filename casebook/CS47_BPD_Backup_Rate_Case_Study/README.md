# Choosing the Backup Rate in BPD

### 9-month-old, 7 kg male


## The patient

The patient is a 9-month-old former preterm boy who weighs 7 kg and has BPD. He sleeps on nasal S/T 18/8 with a backup rate of 40, chosen to match his awake breathing rate of 43/min. His overnight CO₂ stays in the mid-60s. The team is asked to adjust his settings to bring his NREM PaCO₂ below 60 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 45 models his lung as small and stiff with a high airway resistance, so each breath needs time both to fill and to empty. In sleep his drive falls, and in REM his breaths shrink further.

## The disease

Bronchopulmonary dysplasia (BPD) is the chronic lung disease of preterm birth, defined by the need for respiratory support at 36 weeks postmenstrual age. Ventilation, oxygen, infection and inflammation interrupt alveolar and vascular development, so the "new" BPD is mainly a disease of arrested development: fewer and larger alveoli, fewer small vessels and variable small-airway disease.

Infants with BPD have low compliance, high resistance and a small FRC. Specific compliance and tidal volume per kilogram are normal, so the BPD lung is small rather than stiff. The unsupported infant is hypercapnic awake and worse in NREM and REM sleep.

*From Chapter 45 (Bronchopulmonary Dysplasia).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On his home setting the simulated night matched the referral. His PaCO₂ was 54.4 mmHg awake, 61.1 in N2 sleep, 65.0 in N3 and 71.9 in REM. His SaO₂ was below 90% for 72% of his sleep, worst in REM. His own rate stayed above 40 almost all night, so the backup delivered only 1% of his breaths.

### Attempt A: a faster backup to blow off the CO₂

The first idea was that more breaths would clear more CO₂, so the backup was raised to 50. Over a third of his breaths became machine breaths. With a Ti of 0.5 s at 50/min he had only 0.7 s to breathe out through his narrow airways, and his breaths in N3 and REM fell to 16–19 mL. His PaCO₂ rose to 64.8 mmHg in N2 and 70.2 in N3, and he spent 86% of his sleep below 90%. This was the worst night of the case.

### Attempt B: a step down to 30

The backup was lowered to 30. His own rate stayed above 30 all night, so the backup never fired. His N2 PaCO₂ was 60.8 mmHg, just above the goal, and his REM PaCO₂ 70.8.

### Attempt C: backup 15

Lowering the backup to 15, as slow-rate strategies propose, gave almost the same night: N2 PaCO₂ 60.6 mmHg, REM 71.0, and 53% of his sleep below 90%. The backup again never fired. The gain over the home setting came from stopping the few machine breaths, not from the slow rate itself.

### Attempt D: a longer Ti with the slow rate

A longer Ti of 0.8 s was tried, since slow-rate strategies pair a slow rate with longer breaths. He triggered every breath himself. His N2 PaCO₂ was 59.9 mmHg, right at the limit, and his NREM sleep as a whole still averaged 60.3, with REM at 70.0.

### Attempt E: 2 cmH₂O more pressure support

The rate was not the problem, so the pressure support was raised from 10 to 12 (S/T 20/8, backup 15). His N2 PaCO₂ fell to 59.4 mmHg, but his NREM average was 60.9 and his REM 69.4. It was a step in the right direction, but too small.

### Final: S/T 22/8, backup 15

A pressure support of 14 lowered his N2 PaCO₂ to 57.1 mmHg, his N3 to 60.9 and his REM to 67.1. His NREM average was 57.5, meeting the goal, and his time below 90% fell from 53% to 29%. REM remained the hardest part of the night.

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: S/T 18/8, backup 40 and at Final: S/T 22/8, backup 15: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means by sleep stage, from the second hour to the end of the night.

| Setting | N2 PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | REM VT (mL) | Time < 90% (%) | Machine breaths (%) |
|---|---|---|---|---|---|---|
| Found: S/T 18/8, backup 40 | 61.1 | 65.0 | 71.9 | 46 | 72 | 1 |
| A: backup 50 | 64.8 | 70.2 | 68.3 | 16 | 86 | 38 |
| B: backup 30 | 60.8 | 64.7 | 70.8 | 44 | 55 | 0 |
| C: backup 15 | 60.6 | 64.9 | 71.0 | 45 | 53 | 0 |
| D: backup 15, Ti 0.8 | 59.9 | 64.5 | 70.0 | 47 | 41 | 0 |
| E: S/T 20/8, backup 15 | 59.4 | 63.6 | 69.4 | 44 | 54 | 0 |
| Final: S/T 22/8, backup 15 | 57.1 | 60.9 | 67.1 | 40 | 29 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = S/T 18/8, backup 40; A = backup 50; B = backup 30; C = backup 15; D = backup 15, Ti 0.8; E = S/T 20/8, backup 15; Final = S/T 22/8, backup 15. VentiVerse simulation output.*

## How this compares with real patients

The interdisciplinary guideline for severe BPD by Abman and colleagues [1] recommends that ventilation in established severe BPD use slower rates (10–20 breaths/min), larger tidal volumes and inspiratory times of 0.6 s or longer, so that a lung with high resistance has time to empty. It notes that no clinical trial has tested this low-rate, large-volume strategy. Joffe and Lemke reviewed the evidence behind this chronic-phase strategy in 2026 [2]. They concluded that it rests largely on narrative reviews by the same experts, on physiology with little supporting evidence, and on outcome studies that did not test the strategy itself.

The model gives a narrower answer for a spontaneously breathing infant on bilevel. A backup above his own rate was harmful, because the short machine breaths could not empty his lungs. Below his own rate the backup made no difference, and his sleep hypoventilation needed more pressure support, not a different rate.

## Ventilation strategy: key takeaways

- In a lung that empties slowly, fast machine breaths shrink and trap gas.
- A backup rate below the infant's own rate does nothing until his drive falls below it.
- Matching the backup to the awake rate lets the machine take over in deep sleep with short breaths.
- Sleep hypoventilation is a problem of support, not of rate: 4 cmH₂O more pressure support met the goal where no backup rate did.

## Limitations

The results are VentiVerse simulation output from one deterministic infant on noninvasive bilevel. The chronic-phase strategy in the literature is for intubated or tracheostomized infants on controlled ventilation, which this case does not test. The model has a single-compartment lung, so it cannot show the uneven emptying of a mixed obstructive and restrictive BPD lung.


## References

1. Abman SH, Collaco JM, Shepherd EG, Keszler M, Cuevas-Guaman M, Welty SE, et al. Interdisciplinary care of children with severe bronchopulmonary dysplasia. *The Journal of Pediatrics*. 2017;181:12–28.e1. doi:10.1016/j.jpeds.2016.10.082
2. Joffe AR, Lemke RP. Chronic phase ventilation strategy in established severe bronchopulmonary dysplasia: a critical evaluation of the evidence. *SAGE Open Medicine*. 2026;14:20503121261431454. doi:10.1177/20503121261431454
