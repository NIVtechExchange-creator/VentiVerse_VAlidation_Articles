# Case 61. M.: room-air hypoxemia in childhood pneumonia

*A VentiVerse skill-practice case study. Companion to Chapter 50 (Community-Acquired Pneumonia in Children) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

M. is 7 years old and weighs 24 kg. He arrives with right lower lobe pneumonia, breathing 47/min with an SpO₂ of 88% on room air. The team must start treatment that brings his SaO₂ above 92%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 50 models lobar pneumonia as shunt: blood passing consolidated and collapsed lung is not oxygenated. Part of the collapsed lung reopens when airway pressure rises above its opening pressure, and that part is what positive pressure can recover. Added oxygen does little for blood that never meets ventilated alveoli.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 3 hours in VentiVerse. Pressures are in cmH₂O.*

## What happened

On room air the simulated child's SaO₂ was 86.5%, with a PaO₂ of 53 mmHg. He breathed 49/min and his PaCO₂ was 36.1 mmHg: he was hypoxemic, not hypoventilating.

### Attempt A: low-flow oxygen

Oxygen by nasal cannula at about FiO₂ 0.30 raised his SaO₂ to 90.3%, short of the goal.

### Attempt B: FiO₂ 0.40

A face mask at FiO₂ 0.40 gave 91.6%. Each step of oxygen bought less, because the shunted blood never met the added oxygen.

### Final: FiO₂ 0.50

At FiO₂ 0.50 his SaO₂ was 92.7% and his PaO₂ 68 mmHg, a PaO₂/FiO₂ of 137. That met the goal, but his rate was still 46/min. Two checks followed. Nasal CPAP 6 at the same FiO₂ gave 92.9%, almost no gain. S/T 14/6 gave 99.0% and lowered his rate to 22/min, the subject of Cases 62 and 63.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback on room air, on FiO₂ 0.30 and on FiO₂ 0.50. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | SaO₂ (%) | PaO₂ (mmHg) | P/F | PaCO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Cardiac output (L/min) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found: room air | 86.5 | 53 | 253 | 36.1 | 49 | 129 | 29 | 2.83 | 0 |
| A: FiO₂ 0.30 | 90.3 | 61 | 204 | 36.9 | 47 | 130 | 29 | 2.72 | 0 |
| B: FiO₂ 0.40 | 91.6 | 65 | 162 | 37.2 | 47 | 131 | 29 | 2.68 | 0 |
| Final: FiO₂ 0.50 | 92.7 | 68 | 137 | 37.3 | 46 | 132 | 29 | 2.65 | 0 |
| Check: CPAP 6, FiO₂ 0.50 | 92.9 | 66 | 133 | 34.2 | 43 | 142 | 21 | 2.35 | 0 |
| Check: S/T 14/6, FiO₂ 0.50 | 99.0 | 126 | 253 | 31.5 | 22 | 208 | 4 | 2.11 | 76 |

![Trends](fig_trend.png)

*Figure 4. SaO₂, rate, inspiratory effort and cardiac output through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Fortenberry and colleagues treated children with acute hypoxemic respiratory insufficiency, most with pneumonia, with nasal bilevel ventilation in a PICU (median age 8 years) [1]. Before support their PaO₂/FiO₂ was 141 ± 54, their PaO₂ 71 ± 13 mmHg and their rate 45 ± 18/min. On bilevel the PaO₂/FiO₂ rose to 280 ± 146 and the rate fell to 33 ± 11/min. The paper does not give the pressures for each child; Chapter 50 assumes 14/6. On FiO₂ 0.50 the simulated child matched the starting point of that cohort: PaO₂/FiO₂ 137, PaO₂ 68 mmHg and a rate of 46/min.

## Teaching points

- Pneumonia hypoxemia is mostly shunt; each step of oxygen buys less.
- A child who needs FiO₂ 0.50 to reach 92% has a large shunt and needs close watching.
- Low CPAP did not reopen the collapsed lung in this preset.

## Limitations

The results are VentiVerse simulation output from one deterministic child. The model treats the consolidated lobe as a fixed shunt plus a recruitable part with set opening pressures. It has no fever-driven change in metabolism over time, no secretions, no pleural effusion and no mask leak.


## References

1. Fortenberry JD, Del Toro J, Jefferson LS, Evey L, Haase D. Management of pediatric acute hypoxemic respiratory insufficiency with bilevel positive pressure (BiPAP) nasal mask ventilation. *Chest*. 1995;108(4):1059–1064. doi:10.1378/chest.108.4.1059
