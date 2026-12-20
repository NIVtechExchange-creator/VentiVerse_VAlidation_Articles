# Lobar Pneumonia in a Child: Oxygen First, Then Nasal Bilevel Support

### 7-year-old, 24 kg child

## The patient

A 7-year-old weighing 24 kg has a lobar pneumonia. He is hypoxemic, breathing at over 40 breaths a minute with nasal flaring and recession, and his bicarbonate of 21 mEq/L shows he has been hyperventilating. The consolidated lobe is a shunt, and the fast shallow pattern is his way of holding the CO₂ down while avoiding the pain and stiffness of a deep breath.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Community-acquired pneumonia is infection of the lung parenchyma acquired outside hospital, and the commonest reason for a child to be admitted with acute hypoxemia. Hypoxemia is the main physiological threat and is associated with higher mortality; WHO recommends oxygen when SpO₂ is below 90%.

Consolidated lobes are filled with inflammatory exudate. Blood flowing past flooded alveoli is not oxygenated, so the hypoxemia is mainly shunt, and raising FiO₂ has a limited effect. Next to the consolidation, airless but unflooded alveoli collapse; these units can be reopened by positive pressure. The child breathes fast and shallow, keeping PaCO₂ normal or low until fatigue sets in.

*From Chapter 50 (Community-Acquired Pneumonia in Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Room air

PaO₂ 51 mmHg and saturation 86.4%, with the whole run below 90%. PaCO₂ is low, 33.8 mmHg, because he is breathing 45 times a minute, and the tidal volume of 139 mL is only 5.8 mL/kg, so 54% of each breath is wasted. He spends 24% of his capacity on every breath, and the number of breaths is what makes the pattern expensive.

### FiO₂ 0.50

Saturation 92.4% and PaO₂ 65 mmHg: out of danger, and still a long way from normal on half-strength oxygen, which is the signature of shunt. Nothing else changes. The rate stays at 44/min, the tidal volume at 140 mL, the effort at 23% of capacity. The child still looks ill because he is still working, and work is what exhausts a child with pneumonia.

### Nasal BiPAP 14 over 6 with a backup of 20

Two things happen at once. The EPAP of 6 cmH₂O recruits part of the consolidated and collapsed lung, so the same 50% oxygen now gives a PaO₂ of 126 mmHg and a saturation of 99.0%. The 8 cmH₂O of support changes the breathing pattern: the tidal volume rises from 140 to 207 mL, 8.6 mL/kg, the rate falls from 44 to 21/min, and the dead-space fraction falls from 55% to 35%. Because fewer, larger breaths waste less, minute ventilation falls from 6.1 to 4.6 L/min while PaCO₂ also falls, to 31.5 mmHg. His effort falls from 23% to 4% of capacity.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on nasal BiPAP: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** An effort of 4% of capacity with 76% machine breaths means the device is doing almost all of the work. That is the intended rescue in an exhausted child, but it is not a setting to leave unchanged: as the pneumonia resolves the support should be reduced, both to let the child's own muscles work and to avoid the gastric distension and mask injury that accompany high nasal pressures in children.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Machine breaths are breaths the child did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 86.4 | 51 | 33.8 | 7.39 | 45 | 139 | 24 | 0 |
| A: FiO₂ 0.50 | 92.4 | 65 | 34.9 | 7.37 | 44 | 140 | 23 | 0 |
| Final: nasal BiPAP 14/6, backup 20, FiO₂ 0.50 | 99.0 | 126 | 31.5 | 7.43 | 21 | 207 | 4 | 76 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Fortenberry and colleagues treated children with hypoxemic respiratory failure, mostly pneumonia, with nasal bilevel ventilation and reported a rise in the PaO₂/FiO₂ ratio from 150 to 280 ± 146 with a fall in respiratory rate, which is the same pattern of response seen in this run [1]. Randomized data in children with pneumonia show that bilevel support reduces the respiratory rate and the need for intubation compared with oxygen alone [2]. The physiological reason is the one the table makes explicit: oxygen raises the inspired concentration, and only pressure recruits lung and unloads the muscles, which in a child who is tiring is the determinant of whether intubation follows.

## Ventilation strategy: key takeaways

- **A blunted response to 50% oxygen means shunt.** PaO₂ was 65 mmHg on FiO₂ 0.50 before pressure was added.
- **EPAP, not FiO₂, recruited the lung.** The same oxygen gave 126 mmHg once 6 cmH₂O was applied.
- **Fewer, larger breaths waste less.** Dead-space fraction fell from 55% to 35% and PaCO₂ fell despite lower minute ventilation.
- **Watch the effort to predict intubation.** It fell from 24% to 4% of capacity.
- **Wean the support as the pneumonia resolves.** 76% machine breaths is rescue, not a maintenance setting.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. The consolidation is modeled as a shunt fraction with a recruitable part rather than as a lobe, so there is no position dependence and no change with antibiotic treatment. Nasal mask leak, gastric distension and the agitation that limits noninvasive ventilation in children are not represented.

## References

1. Fortenberry JD, Del Toro J, Jefferson LS, Evey L, Haase D. Management of pediatric acute hypoxemic respiratory insufficiency with bilevel positive pressure (BiPAP) nasal mask ventilation. *Chest*. 1995;108(4):1059–1064. doi:10.1378/chest.108.4.1059
2. Yañez LJ, Yunge M, Emilfork M, et al. A prospective, randomized, controlled trial of noninvasive ventilation in pediatric acute respiratory failure. *Pediatr Crit Care Med*. 2008;9(5):484–489. doi:10.1097/PCC.0b013e318184989f
