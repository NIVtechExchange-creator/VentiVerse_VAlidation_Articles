# CPAP 6 or BiPAP 14/6 in a Child with Pneumonia?

### 7-year-old, 24 kg child

## The patient

The same 7-year-old with lobar pneumonia, now on 50% oxygen. This example isolates one variable. Both settings use the same expiratory pressure of 6 cmH₂O and the same oxygen; only the inspiratory support differs. It answers the question a ward faces when it has a CPAP driver but not a ventilator.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Community-acquired pneumonia is infection of the lung parenchyma acquired outside hospital, and the commonest reason for a child to be admitted with acute hypoxemia. Hypoxemia is the main physiological threat and is associated with higher mortality; WHO recommends oxygen when SpO₂ is below 90%.

Consolidated lobes are filled with inflammatory exudate. Blood flowing past flooded alveoli is not oxygenated, so the hypoxemia is mainly shunt, and raising FiO₂ has a limited effect. Next to the consolidation, airless but unflooded alveoli collapse; these units can be reopened by positive pressure. The child breathes fast and shallow, keeping PaCO₂ normal or low until fatigue sets in.

*From Chapter 50 (Community-Acquired Pneumonia in Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Both settings, in the order they were used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Nasal CPAP 6 with FiO₂ 0.50

PaO₂ 66 mmHg and saturation 92.9%: barely different from 50% oxygen with no device at all. The breathing pattern is unchanged, at 43/min and 143 mL, with a dead-space fraction of 54% and 22% of capacity spent on each breath. Six cmH₂O is enough to splint an airway and, in this patient's lung, not enough on its own to reopen a consolidated lobe against a child who is taking small breaths.

### Nasal BiPAP 14 over 6 with a backup of 20

With the same expiratory pressure and the same oxygen, adding 8 cmH₂O of inspiratory support changes everything that matters. The tidal volume rises from 143 to 210 mL, the rate falls from 43 to 22/min, the dead-space fraction from 54% to 35% and the effort from 22% to 4% of capacity. Oxygenation improves at the same time, from 66 to 126 mmHg, because the larger breath itself recruits lung that the expiratory pressure alone was not reopening. PaCO₂ falls from 34.2 to 31.8 mmHg on a lower minute ventilation, 4.7 against 6.1 L/min.

That last point is the lesson of the pair. Recruitment in a spontaneously breathing child depends on the size of the breath as well as on the pressure held between breaths, and only a pressure difference makes the breath larger.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on CPAP and on BiPAP: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Machine breaths are breaths the child did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: nasal CPAP 6, FiO₂ 0.50 | 92.9 | 66 | 34.2 | 7.38 | 43 | 143 | 22 | 0 |
| Final: nasal BiPAP 14/6, backup 20, FiO₂ 0.50 | 99.0 | 126 | 31.8 | 7.42 | 22 | 210 | 4 | 74 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Trials in children with pneumonia have compared both devices with oxygen alone. CPAP reduces treatment failure and mortality compared with low-flow oxygen in children with severe pneumonia in low-resource settings, which is why it is the recommended device where ventilators are scarce [1]. Where both are available, bilevel support produces a larger fall in respiratory rate and in PaCO₂ than CPAP, consistent with the difference measured here, and the published guidance is to use a pressure difference when the child is hypercapnic or visibly tiring and CPAP when the problem is oxygenation alone [2,3]. In this patient, whose breaths were small, even the oxygenation responded better to the pressure difference.

## Ventilation strategy: key takeaways

- **Same EPAP, same oxygen: the difference is the support.** Effort fell from 22% to 4% of capacity.
- **A larger breath recruits lung.** PaO₂ rose 59 mmHg without any change in FiO₂ or EPAP.
- **Less wasted ventilation means less work.** Dead-space fraction fell from 54% to 35%, so PaCO₂ fell on lower minute ventilation.
- **Use CPAP where that is what exists.** It is proven against oxygen alone in severe childhood pneumonia.
- **Escalate when the child is tiring.** A rate above 40/min with small breaths is the sign that support, not more oxygen, is needed.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. The consolidation is modeled as a shunt fraction with a recruitable part rather than as a lobe, so the balance between CPAP and bilevel recruitment depends on that assumption. Mask leak, gastric distension, agitation and sedation requirements are not represented.

## References

1. Chisti MJ, Salam MA, Smith JH, et al. Bubble continuous positive airway pressure for children with severe pneumonia and hypoxaemia in Bangladesh: an open, randomised controlled trial. *Lancet*. 2015;386(9998):1057–1065. doi:10.1016/S0140-6736(15)60249-5
2. Yañez LJ, Yunge M, Emilfork M, et al. A prospective, randomized, controlled trial of noninvasive ventilation in pediatric acute respiratory failure. *Pediatr Crit Care Med*. 2008;9(5):484–489. doi:10.1097/PCC.0b013e318184989f
3. Fortenberry JD, Del Toro J, Jefferson LS, Evey L, Haase D. Management of pediatric acute hypoxemic respiratory insufficiency with bilevel positive pressure (BiPAP) nasal mask ventilation. *Chest*. 1995;108(4):1059–1064. doi:10.1378/chest.108.4.1059
