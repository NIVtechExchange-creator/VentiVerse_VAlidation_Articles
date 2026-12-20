# Still Hypoxemic on FiO₂ 0.50 in Childhood Pneumonia

### 7-year-old, 24 kg male


## The patient

The 7-year-old with right lower lobe pneumonia from Case 61 is on FiO₂ 0.50 by face mask. His SaO₂ is 93%, his PaO₂ 69 mmHg and his rate 46/min. The PICU team wants to avoid intubation. They must choose noninvasive support that raises his SaO₂ above 97% without raising FiO₂ above 0.50.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 50 models lobar pneumonia as shunt: blood passing consolidated and collapsed lung is not oxygenated. Part of the collapsed lung reopens when airway pressure rises above its opening pressure, and that part is what positive pressure can recover. Added oxygen does little for blood that never meets ventilated alveoli.

## The disease

Community-acquired pneumonia is infection of the lung parenchyma acquired outside hospital, and the commonest reason for a child to be admitted with acute hypoxemia. Hypoxemia is the main physiological threat and is associated with higher mortality; WHO recommends oxygen when SpO₂ is below 90%.

Consolidated lobes are filled with inflammatory exudate. Blood flowing past flooded alveoli is not oxygenated, so the hypoxemia is mainly shunt, and raising FiO₂ has a limited effect. Next to the consolidation, airless but unflooded alveoli collapse; these units can be reopened by positive pressure. The child breathes fast and shallow, keeping PaCO₂ normal or low until fatigue sets in.

*From Chapter 50 (Community-Acquired Pneumonia in Children).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 3 hours in VentiVerse. Pressures are in cmH₂O.*

## What happened

On FiO₂ 0.50 the simulated child's SaO₂ was 92.7%, his PaO₂/FiO₂ 137 and his rate 46/min, with an effort of 29% of his maximum.

### Attempt A: more oxygen

FiO₂ 0.60 raised his SaO₂ by only 1 point, to 93.7%, and broke the FiO₂ limit.

### Attempt B: nasal CPAP 6

CPAP 6 at FiO₂ 0.50 gave 92.9%. His rate fell to 43/min, but little lung reopened.

### Attempt C: CPAP 8

CPAP 8 raised his SaO₂ to 95.5%. His cardiac output fell from 2.65 to 2.19 L/min, and his rate stayed at 42/min.

### Attempt D: bilevel with modest support

S/T 10/6 with backup 20 raised his SaO₂ to 97.6%, just over the goal. His breaths grew from 132 to 192 mL and his rate fell to 24/min.

### Final: S/T 14/6, backup 20

S/T 14/6, the setting Chapter 50 assumes for Fortenberry's children, gave an SaO₂ of 99.0% and a PaO₂/FiO₂ of 252. His rate fell to 21/min. One caution: his own rate fell below the backup, so 75% of his breaths were backup breaths and his effort fell to 4% of maximum. At this level the machine was doing nearly all his breathing.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.50 and at Final: S/T 14/6, backup 20: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | SaO₂ (%) | PaO₂ (mmHg) | P/F | PaCO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Cardiac output (L/min) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.50 | 92.7 | 68 | 137 | 37.3 | 46 | 132 | 29 | 2.65 | 0 |
| A: FiO₂ 0.60 | 93.7 | 73 | 121 | 37.4 | 46 | 133 | 29 | 2.62 | 0 |
| B: CPAP 6 | 92.9 | 66 | 133 | 34.2 | 43 | 143 | 21 | 2.35 | 0 |
| C: CPAP 8 | 95.5 | 78 | 157 | 34.7 | 42 | 141 | 21 | 2.19 | 0 |
| D: S/T 10/6, backup 20 | 97.6 | 94 | 188 | 32.6 | 24 | 192 | 13 | 2.19 | 13 |
| Final: S/T 14/6, backup 20 | 99.0 | 126 | 252 | 31.7 | 21 | 209 | 4 | 2.11 | 75 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.50; A = FiO₂ 0.60; B = CPAP 6; C = CPAP 8; D = S/T 10/6, backup 20; Final = S/T 14/6, backup 20. VentiVerse simulation output.*

## How this compares with real patients

Fortenberry and colleagues treated children with acute hypoxemic respiratory insufficiency, most with pneumonia, with nasal bilevel ventilation in a PICU (median age 8 years) [1]. Before support their PaO₂/FiO₂ was 141 ± 54, their PaO₂ 71 ± 13 mmHg and their rate 45 ± 18/min. On bilevel the PaO₂/FiO₂ rose to 280 ± 146 and the rate fell to 33 ± 11/min. The paper does not give the pressures for each child; Chapter 50 assumes 14/6. On S/T 14/6 the simulated PaO₂/FiO₂ was 252, within the published spread. The simulated rate fell to 21/min, further than the published 33.

## Ventilation strategy: key takeaways

- Raising FiO₂ above 0.50 barely helps a large shunt.
- Positive pressure reopened lung and raised the saturation; inspiratory support also lowered the rate.
- Watch for the backup taking over when the child's own rate falls.

## Limitations

The results are VentiVerse simulation output from one deterministic child. The model treats the consolidated lobe as a fixed shunt plus a recruitable part with set opening pressures. It has no fever-driven change in metabolism over time, no secretions, no pleural effusion and no mask leak.


## References

1. Fortenberry JD, Del Toro J, Jefferson LS, Evey L, Haase D. Management of pediatric acute hypoxemic respiratory insufficiency with bilevel positive pressure (BiPAP) nasal mask ventilation. *Chest*. 1995;108(4):1059–1064. doi:10.1378/chest.108.4.1059
