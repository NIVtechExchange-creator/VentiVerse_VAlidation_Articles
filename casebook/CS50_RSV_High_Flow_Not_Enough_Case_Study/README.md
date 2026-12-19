# Case 50. Baby J.: when high flow is not enough in RSV bronchiolitis

*A VentiVerse skill-practice case study. Companion to Chapter 46 (RSV Bronchiolitis) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

J. is 6 weeks old, weighs 4.3 kg and has RSV bronchiolitis. He is on high-flow nasal cannula at 13 L/min, about 3 L/kg/min, with 30% oxygen. After 2 hours his PaCO₂ is 70 mmHg and he is still working hard. The team must escalate his support to bring his PaCO₂ below 56 mmHg with an SaO₂ above 92%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 46 models RSV bronchiolitis as expiratory flow limitation with gas trapping. In this model, high flow gives only a low and variable pharyngeal pressure, so most of his intrinsic PEEP is left in place.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 3 hours awake in VentiVerse. Pressures are in cmH₂O.*

## What happened

On high flow at 13 L/min the simulated infant had a PaCO₂ of 70.2 mmHg over the second and third hours, with breaths of 27 mL at 52/min. His intrinsic PEEP was 8.2 cmH₂O.

### Attempt A: more flow

The first step was to turn the flow up to 17 L/min, about 4 L/kg/min. His PaCO₂ was 69.4 mmHg and his intrinsic PEEP 7.8. The extra flow made almost no difference.

### Attempt B: more oxygen

He looked distressed, so the oxygen was raised to 50% at 13 L/min. His SaO₂ rose to 99.5% and his PaCO₂ stayed at 70.2 mmHg. His distress was from the load of breathing, not from low oxygen.

### Attempt C: a gentle step to CPAP 5

Nasal CPAP 5 lowered his intrinsic PEEP to 5.3 cmH₂O and his PaCO₂ to 63.9 mmHg. It was clearly better than high flow but not enough.

### Attempt D: CPAP 7

CPAP 7 lowered his intrinsic PEEP to 3.0 cmH₂O and his PaCO₂ to 58.8 mmHg. That was still above the goal, in an infant who was tiring.

### Final: bilevel S/T 14/6

Bilevel S/T 14/6 with a backup of 30 and a Ti of 0.5 s added inspiratory support to the expiratory pressure. His breaths grew to 31 mL, his rate fell to 48/min, and his PaCO₂ came down to 53.2 mmHg. His effort fell from 48% of capacity on high flow to 31%. He triggered every breath himself.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback on high flow at 13 L/min and on S/T 14/6. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means over the second and third hours.

| Setting | PaCO₂ (mmHg) | SaO₂ (%) | Intrinsic PEEP (cmH₂O) | VT (mL) | Rate (/min) | Effort (% of capacity) |
|---|---|---|---|---|---|---|
| Found: high flow 13 L/min | 70.2 | 96.0 | 8.2 | 27 | 52 | 48 |
| A: high flow 17 L/min | 69.4 | 96.2 | 7.8 | 27 | 51 | 48 |
| B: high flow 13 L/min, FiO₂ 0.50 | 70.2 | 99.5 | 8.0 | 27 | 51 | 48 |
| C: CPAP 5 | 63.9 | 97.0 | 5.3 | 28 | 54 | 43 |
| D: CPAP 7 | 58.8 | 97.7 | 3.0 | 29 | 53 | 38 |
| Final: S/T 14/6, backup 30 | 53.2 | 98.2 | 3.8 | 31 | 48 | 31 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory effort through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

In the TRAMONTANE trial, 142 infants with moderate to severe acute viral bronchiolitis were randomized to high flow or nasal CPAP as first-line support in the PICU [1]. High flow did not meet the noninferiority goal for failure, and the relative risk of success was 1.63 times higher with nasal CPAP. In TRAMONTANE 2, 286 infants were randomized to high flow at 2 or 3 L/kg/min [2]. Failure was the same (38.7% and 38.9%), and the higher flow caused more discomfort.

The model agrees in direction with both trials: CPAP lowered the PaCO₂ more than high flow, and more flow added almost nothing. Chapter 46 notes that the model's high flow does less than the infant studies measured, because its washout of nasopharyngeal dead space is small at infant volumes. The size of the gap between high flow and CPAP here is therefore probably larger than in real infants.

## Teaching points

- Turning high flow up does not fix a load from gas trapping.
- Oxygen does not treat distress caused by a mechanical load.
- CPAP close to the intrinsic PEEP unloads the infant more than high flow.
- When CPAP only just meets the goal, inspiratory support adds margin.

## Limitations

The results are VentiVerse simulation output from one deterministic infant. The model's high flow was built for adults and children, and its dead-space washout and inspiratory assistance are small at infant volumes. Leak around the prongs, mouth opening and nasal obstruction were not modeled.


## References

1. Milési C, Essouri S, Pouyau R, Liet JM, Afanetti M, Portefaix A, et al. High flow nasal cannula (HFNC) versus nasal continuous positive airway pressure (nCPAP) for the initial respiratory management of acute viral bronchiolitis in young infants: a multicenter randomized controlled trial (TRAMONTANE study). *Intensive Care Medicine*. 2017;43(2):209–216. doi:10.1007/s00134-016-4617-8
2. Milési C, Pierre AF, Deho A, Pouyau R, Liet JM, Guillot C, et al. A multicenter randomized controlled trial of a 3-L/kg/min versus 2-L/kg/min high-flow nasal cannula flow rate in young infants with severe viral bronchiolitis (TRAMONTANE 2). *Intensive Care Medicine*. 2018;44(11):1870–1878. doi:10.1007/s00134-018-5343-1
