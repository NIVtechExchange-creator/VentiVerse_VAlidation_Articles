# Lobar Pneumonia: Four Kinds of Support Compared

### 60-year-old, 72 kg male

## The patient

A 60-year-old man weighing 72 kg has severe community-acquired pneumonia filling one lower lobe. On a 40% Venturi mask his ratio of arterial oxygen to inspired fraction is about 200. The consolidated lobe is perfused and not ventilated: in the model, a true shunt of 22%. Four kinds of support are compared at the same inspired oxygen.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Lobar pneumonia is a bacterial infection, classically pneumococcal, that spreads through the alveoli of one lobe until it reaches the fissure. Alveoli fill with edema, red cells and fibrin, then neutrophils, before macrophages clear the exudate. Unlike lobar atelectasis, the lobe keeps its volume.

Blood keeps flowing to the infected lobe because hypoxic pulmonary vasoconstriction is weak, so the hypoxemia is mainly true shunt and low-V/Q flow. Raising FiO₂ has a limited effect on shunt, and PEEP cannot recruit a lobe filled with exudate.

*From Chapter 37 (Lobar Pneumonia).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours at FiO₂ 0.40. Pressures are in cmH₂O.*

## What happened

### Oxygen 40% alone

PaO₂ 82 mmHg, saturation 95.6%, PaCO₂ 37.6 mmHg at a rate of 24/min and a tidal volume of 387 mL, with an effort of 13% of capacity.

### High flow 40 L/min

PaO₂ 81 mmHg and saturation 95.2%: the same oxygenation. Little else changes: the rate falls from 24 to 21/min, PaCO₂ is 38.6 mmHg and the effort is 14% of capacity against 13%. This patient is not hypercapnic and not working hard, so the dead-space washout that high flow provides has little to act on; its benefit here is comfort and humidification at the same oxygenation.

### CPAP 10

PaO₂ falls to 74 mmHg and the saturation to 94.1%. Ten cmH₂O of continuous pressure cannot inflate a lobe filled with inflammatory exudate; what it can do is overdistend the healthy lung, raising its vascular resistance and pushing blood toward the consolidated lobe, which widens the shunt. The same pressure applied to the collapsed, recruitable lung of early acute respiratory distress syndrome raises PaO₂; applied to consolidation it does not. The difference is whether the airspace is empty or full.

### S/T 20 over 10, backup 10

Ten cmH₂O of pressure support on top of the same PEEP gives the largest change in ventilation and the worst oxygenation: tidal volume 721 mL at a rate of 11/min, PaCO₂ 31.3 mmHg, effort 2% of capacity, PaO₂ 68 mmHg and saturation 94.2%.

A 721 mL breath in a 72 kg man is about 10 mL per kilogram of body weight, delivered by a patient with a strong drive and a stiff, inflamed lung. That is the combination described as patient self-inflicted lung injury: the transpulmonary pressure swings concentrate in the aerated lung and injure it. In a patient with one consolidated lobe, a strong drive and no hypercapnia, pressure support is treating a problem he does not have.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on oxygen alone and on S/T 20 over 10: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** PaCO₂ is 31.3 mmHg on the final setting, a respiratory alkalosis produced by a 721 mL breath at 11 a minute. The oxygenation differences across the four supports are small in absolute terms, 14 mmHg of PaO₂ between best and worst, because at a 22% shunt on 40% oxygen the patient sits on the flat part of the dissociation curve; the direction of each change matters more than its size.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: oxygen FiO₂ 0.40 | 95.6 | 82 | 37.6 | 7.35 | 24 | 387 | 13 | 0 |
| A: high flow 40 L/min | 95.2 | 81 | 38.6 | 7.34 | 21 | 381 | 14 | 0 |
| B: CPAP 10 | 94.1 | 74 | 37.3 | 7.35 | 25 | 396 | 13 | 0 |
| Final: S/T 20/10, backup 10 | 94.2 | 68 | 31.3 | 7.42 | 11 | 721 | 2 | 74 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

In de novo hypoxemic respiratory failure, most of which is pneumonia, the FLORALI trial found no difference in intubation rate overall but lower mortality with high-flow nasal therapy than with a mask or noninvasive ventilation, with the worst outcomes in the noninvasive ventilation arm, where delivered tidal volumes were large [1]. Carteaux and colleagues then showed that an expired tidal volume above about 9.5 mL/kg of predicted body weight on noninvasive ventilation predicts failure, which is the mechanism this case reproduces [2]. The HENIVOT trial reached a similar conclusion in COVID-19 pneumonia [3]. That consolidation is not recruitable, while collapse is, is the distinction Gattinoni's recruitability work makes [4].

## Ventilation strategy: key takeaways

- **Consolidation is not recruitable.** CPAP 10 lowered PaO₂ from 82 to 74 mmHg.
- **High flow changes little in a patient who is not working hard.** PaO₂ 81 against 82 mmHg on oxygen alone.
- **Watch the delivered volume on pressure support.** 721 mL is about 10 mL/kg of body weight, above the failure threshold.
- **Do not add pressure support to a patient who is not hypercapnic.** PaCO₂ was 37.6 mmHg before any support.
- **Reassess within an hour or two.** Failure of noninvasive support in this population carries a mortality penalty.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. The consolidated lobe is modeled as a fixed non-recruitable shunt with no resolution over time and no antibiotic effect. Lung injury from large spontaneous breaths is described in the text because the model does not simulate its development, and mask leak and intolerance are not represented.

## References

1. Frat JP, Thille AW, Mercat A, et al. High-flow oxygen through nasal cannula in acute hypoxemic respiratory failure. *N Engl J Med*. 2015;372(23):2185–2196. doi:10.1056/NEJMoa1503326
2. Carteaux G, Millán-Guilarte T, De Prost N, et al. Failure of noninvasive ventilation for de novo acute hypoxemic respiratory failure: role of tidal volume. *Crit Care Med*. 2016;44(2):282–290. doi:10.1097/CCM.0000000000001379
3. Grieco DL, Menga LS, Cesarano M, et al. Effect of helmet noninvasive ventilation vs high-flow nasal oxygen on days free of respiratory support in patients with COVID-19 and moderate to severe hypoxemic respiratory failure: the HENIVOT randomized clinical trial. *JAMA*. 2021;325(17):1731–1743. doi:10.1001/jama.2021.4682
4. Gattinoni L, Caironi P, Cressoni M, et al. Lung recruitment in patients with the acute respiratory distress syndrome. *N Engl J Med*. 2006;354(17):1775–1786. doi:10.1056/NEJMoa052052
