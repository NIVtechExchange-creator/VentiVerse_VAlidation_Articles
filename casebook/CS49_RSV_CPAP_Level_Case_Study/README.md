# Case 49. Baby M.: setting the CPAP level in RSV bronchiolitis

*A VentiVerse skill-practice case study. Companion to Chapter 46 (RSV Bronchiolitis) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

M. is 6 weeks old, weighs 4.3 kg and has RSV bronchiolitis. He was started on nasal CPAP 4 with 30% oxygen. He still breathes at about 53/min with retractions, and his PaCO₂ is 67 mmHg. The team wants a CPAP level that brings his awake PaCO₂ below 60 mmHg with an SaO₂ above 92%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 46 models RSV bronchiolitis as narrowed small airways that limit expiratory flow. Gas is trapped at the end of each breath, leaving an intrinsic PEEP of about 6 cmH₂O. Before each breath can start, the infant's muscles must first overcome that pressure.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 3 hours awake in VentiVerse. Pressures are in cmH₂O.*

## What happened

On CPAP 4 the simulated infant had a PaCO₂ of 66.3 mmHg over the second and third hours, with breaths of 28 mL at 53/min. His intrinsic PEEP was 6.4 cmH₂O, more than 2 cmH₂O above the CPAP.

### Attempt A: one small step

The first instinct with a small baby was to go up by a single cmH₂O. CPAP 5 lowered his intrinsic PEEP to 5.3 and his PaCO₂ to 63.8 mmHg. It helped, but not enough.

### Attempt B: more oxygen for the retractions

His retractions were read as a sign of hypoxia, so the oxygen was raised to 50% on CPAP 4. His PaO₂ nearly doubled to 233 mmHg and his SaO₂ reached 99.5%. His PaCO₂ was 66.3 mmHg and his effort unchanged. His saturation had never been the problem.

### Attempt C: high CPAP to open everything up

CPAP 10 was tried to splint the airways open. His intrinsic PEEP fell to 2.0 cmH₂O and his PaCO₂ to 57.2 mmHg, meeting the goal. But the gain over CPAP 7 was only 1.6 mmHg, at 3 cmH₂O more pressure on a lung that was already overinflated.

### Final: CPAP 7

CPAP 7, the level Essouri found best, lowered his intrinsic PEEP to 3.0 cmH₂O and his PaCO₂ to 58.8 mmHg, meeting the goal. His rate stayed at 53/min, and his effort fell by about 15% compared with CPAP 4. A check at CPAP 8 gave 57.7, barely different.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback on CPAP 4 and on CPAP 7. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means over the second and third hours.

| Setting | PaCO₂ (mmHg) | SaO₂ (%) | Intrinsic PEEP (cmH₂O) | VT (mL) | Rate (/min) | Effort (% of capacity) |
|---|---|---|---|---|---|---|
| Found: CPAP 4 | 66.3 | 96.7 | 6.4 | 28 | 53 | 45 |
| A: CPAP 5 | 63.8 | 97.0 | 5.3 | 28 | 54 | 43 |
| B: CPAP 4, FiO₂ 0.50 | 66.3 | 99.5 | 6.3 | 28 | 53 | 45 |
| C: CPAP 10 | 57.2 | 97.8 | 2.0 | 29 | 52 | 36 |
| Final: CPAP 7 | 58.8 | 97.7 | 3.0 | 29 | 53 | 38 |
| Check: CPAP 8 | 57.7 | 97.8 | 2.3 | 29 | 53 | 37 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory effort through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Essouri and colleagues measured esophageal and diaphragmatic pressures in infants with severe RSV bronchiolitis breathing spontaneously and on nasal CPAP at several levels [1]. Unsupported, their median intrinsic PEEP was 6 cmH₂O and their median rate 78/min, with a transcutaneous CO₂ of 61.5 mmHg. In every infant, CPAP 7 gave the greatest fall in effort, about 46–56% depending on the measure. Their rate fell to 56/min and their transcutaneous CO₂ to 49 mmHg.

The model reproduces the mechanism and the best level: CPAP close to the intrinsic PEEP removed most of it, and CPAP 7 was where the gains flattened. It does not reproduce the size of the effect. The simulated PaCO₂ fell by 7.5 mmHg from CPAP 4, against 12.5 in Essouri's infants from no support, and the fall in effort was about 15% against about 50%. Chapter 46 discusses this gap.

## Teaching points

- In bronchiolitis the threshold load from intrinsic PEEP is a large part of the work.
- CPAP close to the intrinsic PEEP removes that load; above it, the gains are small.
- Oxygen does not treat retractions caused by a mechanical load.
- One-step changes are safe but may not be enough; know the target level.

## Limitations

The results are VentiVerse simulation output from one deterministic infant. The model has no secretions, atelectasis, nasal obstruction or leak around the prongs, and no feeding or crying. Its fall in effort on CPAP is smaller than published.


## References

1. Essouri S, Durand P, Chevret L, Balu L, Devictor D, Fauroux B. Optimal level of nasal continuous positive airway pressure in severe viral bronchiolitis. *Intensive Care Medicine*. 2011;37(12):2002–2007. doi:10.1007/s00134-011-2372-4
