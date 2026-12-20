# Oxygen for a CO₂ Retainer with Emphysema

### 65-year-old, 70 kg male


## The patient

The patient is 65 and weighs 70 kg. He has severe emphysema on CT, an FEV₁ of about 30% of predicted and a flattened, hyperinflated diaphragm with a maximal inspiratory pressure of about 45 cmH₂O. He is stable, not in an exacerbation, and comes to clinic for an oxygen assessment. On room air his SaO₂ is 82%, PaCO₂ 63 mmHg, bicarbonate 31 and pH 7.31.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

He does not need ventilatory support today. The task is a nasal oxygen prescription: SaO₂ 88–92% without raising his PaCO₂ by more than about 6 mmHg. Oxygen raises PaCO₂ in CO₂ retainers mainly by releasing hypoxic pulmonary vasoconstriction and worsening ventilation–perfusion matching, with a smaller contribution from reduced ventilation [1,2]. In exacerbations, titrated oxygen to 88–92% lowered mortality against high-flow oxygen in a randomized trial [3].

## The disease

COPD is defined by persistent airflow limitation, a post-bronchodilator FEV₁/FVC below 0.70. In emphysema, the walls of alveoli and respiratory bronchioles are destroyed, so many small alveoli merge into fewer, larger airspaces.

Destruction of capillary beds leaves alveoli that are ventilated but poorly perfused: high-V/Q units, which waste ventilation and raise the physiological dead space. Low-V/Q units, which lower PaO₂, are more typical of airway disease. Some patients with severe COPD live with a chronically raised PaCO₂, and oxygen given to them can raise it further.

*From Chapter 40 (COPD with Emphysema).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every oxygen prescription tried in this case. Each was run as an 8-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: a normal saturation

A new clinic nurse titrates to the saturation she would want for most patients, 96%. It takes 4 L/min. Awake, SaO₂ was 96.7% and PaCO₂ 65.3 mmHg. Asleep, PaCO₂ averaged 76.6 mmHg and peaked at 91.5 mmHg, 28 mmHg above his clinic value, while the oximeter read a reassuring 95.9%.

### Attempt B: no oxygen at all

The respiratory therapist, worried by attempt A, takes the opposite view: he retains CO₂, so no oxygen. Awake, SaO₂ stayed at 82.4%. Asleep, it averaged 73.1% with a nadir of 69% and was below 90% for the whole night. PaCO₂ still rose in sleep, to a mean of 70.2 mmHg. Withholding oxygen did not protect him from sleep hypoventilation; it only added severe hypoxemia to it.

### Attempt C: the lowest flow that reaches the target

At 1 L/min, awake SaO₂ was 90.2% and PaCO₂ 64.1 mmHg, an increase of about 1 mmHg over the room-air run. This meets the case's awake target. The night told a different story: sleep SaO₂ averaged 84% and was below 90% for 96% of sleep.

### Attempt D: one step up for sleep

At 2 L/min, awake SaO₂ was 93.8%, just above the 92% ceiling. In sleep it averaged 91.2%, time below 90% fell to 24% and the nadir rose to 84%. Sleep PaCO₂ was 75.7 mmHg, close to the 74.9 mmHg on 1 L/min.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: O₂ 4 L/min and at Attempt D: O₂ 2 L/min: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 8-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 7 hours.

| Run | Nasal oxygen | Awake SaO₂ (%) | Awake PaCO₂ (mmHg) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep PaCO₂ mean / peak (mmHg) | Sleep effort (% max) |
|---|---|---|---|---|---|---|---|
| A | 4 L/min | 96.7 | 65.3 | 95.9 / 92.1 | 0 | 76.6 / 91.5 | 70 |
| B | None | 82.4 | 62.7 | 73.1 / 69.2 | 100 | 70.2 / 72.9 | 76 |
| C | 1 L/min | 90.2 | 64.1 | 84.0 / 68.6 | 96 | 74.9 / 89.9 | 74 |
| D | 2 L/min | 93.8 | 64.7 | 91.2 / 84.2 | 24 | 75.7 / 90.4 | 71 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = O₂ 4 L/min; B = room air; C = O₂ 1 L/min; D = O₂ 2 L/min. VentiVerse simulation output.*

## How this compares with real patients

Robinson et al. gave 100% oxygen to patients with COPD exacerbations; in those who retained CO₂, PaCO₂ rose by 8.3 ± 5.6 mmHg, and most of the rise came from worsened ventilation–perfusion matching [1]. The case notes that the simulator gives +7.6 mmHg on FiO₂ 1.0, inside that range. On low-flow oxygen awake, the simulated rise was small, about 1–3 mmHg from 1 to 4 L/min, which fits the clinical rule that a titrated 88–92% target is safe awake [3].

The night is where the oxygen and the CO₂ separate. Every run, including room air, had a sleep PaCO₂ near 70–77 mmHg. The oxygen flow changed the saturation, not the hypoventilation. Chapter 40 discusses sleep hypoventilation in hypercapnic COPD and the case for home NIV.

## Ventilation strategy: key takeaways

- In a CO₂ retainer, titrate to 88–92%, not to a normal saturation.
- Withholding oxygen is not a safe answer to CO₂ retention; it adds hypoxemia without preventing hypoventilation.
- An awake titration does not cover sleep. Check the night with oximetry and a CO₂ measurement.
- A sleep PaCO₂ far above the awake value on any flow points to nocturnal hypoventilation, which oxygen will not fix. Consider NIV.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. The nasal-oxygen model converts flow to an inspired fraction that does not change with breathing pattern or mouth breathing. Robinson et al. studied exacerbations on 100% oxygen, not stable patients on low flows, so the comparison is with the model's mechanism, not with this prescription.

## References

1. Robinson TD, Freiberg DB, Regnis JA, Young IH. The role of hypoventilation and ventilation-perfusion redistribution in oxygen-induced hypercapnia during acute exacerbations of chronic obstructive pulmonary disease. *American Journal of Respiratory and Critical Care Medicine*. 2000;161(5):1524–1529.
2. Aubier M, Murciano D, Milic-Emili J, et al. Effects of the administration of O₂ on ventilation and blood gases in patients with chronic obstructive pulmonary disease during acute respiratory failure. *American Review of Respiratory Disease*. 1980;122(5):747–754. doi:10.1164/arrd.1980.122.5.747
3. Austin MA, Wills KE, Blizzard L, Walters EH, Wood-Baker R. Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting: randomised controlled trial. *BMJ*. 2010;341:c5462. doi:10.1136/bmj.c5462
