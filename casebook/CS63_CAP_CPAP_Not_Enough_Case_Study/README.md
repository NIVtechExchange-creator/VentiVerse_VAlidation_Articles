# CPAP 6 Did Not Help in Childhood Pneumonia

### 7-year-old, 24 kg male


## The patient

The 7-year-old with pneumonia from Cases 61 and 62 was started on nasal CPAP 6 at FiO₂ 0.50. After an hour his SaO₂ is still 93% and his rate 43/min. The team must change his support so that his SaO₂ is above 97% at an FiO₂ no higher than 0.50.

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

On CPAP 6 the simulated child's SaO₂ was 92.9% and his rate 43/min, with an effort of 21% of his maximum.

### Attempt A: CPAP 10

CPAP 10 reopened lung: his SaO₂ rose to 98.5%, which met the goal. But his rate stayed at 41/min and his effort at 20%, and his cardiac output fell from 2.35 to 2.05 L/min. The oxygenation goal was met; the work of breathing was not treated.

### Attempt B: bilevel with modest support

S/T 10/6 with backup 20 gave 97.5%, with his rate down to 24/min.

### Attempt C: a low backup

S/T 13/5 with backup 12 gave 98.4%. His rate fell to 16/min, but his breaths grew to 262 mL, about 11 mL/kg, larger than lung-protective practice allows.

### Attempt D: S/T 14/6, backup 20

S/T 14/6 at FiO₂ 0.50 gave 99.0%, with breaths of 209 mL (about 9 mL/kg) at 22/min.

### Final: S/T 14/6, FiO₂ 0.40

With the lung reopened, the oxygen was weaned to 0.40. His SaO₂ was 98.2%, still above the goal, with a PaO₂ of 103 mmHg. As in Case 62, 75% of his breaths were backup breaths.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: CPAP 6 and at Final: S/T 14/6, FiO₂ 0.40: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | SaO₂ (%) | PaO₂ (mmHg) | P/F | PaCO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Cardiac output (L/min) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|---|
| Found: CPAP 6 | 92.9 | 66 | 133 | 34.2 | 43 | 143 | 21 | 2.35 | 0 |
| A: CPAP 10 | 98.5 | 114 | 228 | 35.3 | 41 | 137 | 20 | 2.05 | 0 |
| B: S/T 10/6, backup 20 | 97.5 | 94 | 188 | 32.6 | 24 | 194 | 13 | 2.19 | 13 |
| C: S/T 13/5, backup 12 | 98.4 | 109 | 217 | 31.9 | 16 | 262 | 10 | 2.20 | 29 |
| D: S/T 14/6, backup 20 | 99.0 | 126 | 252 | 31.6 | 22 | 209 | 4 | 2.12 | 75 |
| Final: S/T 14/6, FiO₂ 0.40 | 98.2 | 103 | 256 | 31.7 | 21 | 209 | 4 | 2.13 | 75 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 6; A = CPAP 10; B = S/T 10/6, backup 20; C = S/T 13/5, backup 12; D = S/T 14/6, backup 20; Final = S/T 14/6, FiO₂ 0.40. VentiVerse simulation output.*

## How this compares with real patients

Fortenberry and colleagues treated children with acute hypoxemic respiratory insufficiency, most with pneumonia, with nasal bilevel ventilation in a PICU (median age 8 years) [1]. Before support their PaO₂/FiO₂ was 141 ± 54, their PaO₂ 71 ± 13 mmHg and their rate 45 ± 18/min. On bilevel the PaO₂/FiO₂ rose to 280 ± 146 and the rate fell to 33 ± 11/min. The paper does not give the pressures for each child; Chapter 50 assumes 14/6. In the model, CPAP 10 reached the saturation goal too; bilevel did so while also lowering the rate and the effort, as in Fortenberry's children.

## Ventilation strategy: key takeaways

- CPAP 6 was below the opening pressure of most of the collapsed lung.
- CPAP 10 fixed the saturation but not the rate, and lowered cardiac output.
- Once lung is reopened, wean the oxygen.
- Check the tidal volume: a low backup let the breaths grow to 11 mL/kg.

## Limitations

The results are VentiVerse simulation output from one deterministic child. The model treats the consolidated lobe as a fixed shunt plus a recruitable part with set opening pressures. It has no fever-driven change in metabolism over time, no secretions, no pleural effusion and no mask leak.


## References

1. Fortenberry JD, Del Toro J, Jefferson LS, Evey L, Haase D. Management of pediatric acute hypoxemic respiratory insufficiency with bilevel positive pressure (BiPAP) nasal mask ventilation. *Chest*. 1995;108(4):1059–1064. doi:10.1378/chest.108.4.1059
