# Case 3. Mr C.: moderate ARDS and the cost of a normal blood gas

*A VentiVerse skill-practice case study. Companion to Chapter 36 (Acute respiratory distress syndrome) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

Mr C. is 52 and 185 cm tall, which gives a predicted body weight of 79.7 kg. He came in four days ago with community-acquired pneumonia and now has moderate ARDS: bilateral infiltrates, no cardiac failure, sedated and paralyzed. The ventilator is set to pressure control, PEEP 8, inspiratory pressure 14 cmH₂O above PEEP, rate 22/min, inspiratory time 1.0 s, FiO₂ 0.70. He makes no effort of his own. The measured tidal volume is 386 mL, 4.8 mL/kg of predicted weight, and the respiratory-system compliance is about 33 mL/cmH₂O.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

The blood gas is not good: pH 7.24, PaCO₂ 46 mmHg, bicarbonate 20 and a P/F ratio of 141. Part of the acidosis is metabolic, left over from his sepsis. The temptation is to fix the pH with the ventilator. The ARDS Network trial showed why not: 6 mL/kg with a plateau pressure of 30 cmH₂O or less lowered mortality from 39.8% to 31.0% against 12 mL/kg, even though the smaller breaths meant a higher PaCO₂ and a lower pH [1]. The strategy accepts the gas to protect the lung. The skill practice asks for mode, PEEP, inspiratory pressure, rate and FiO₂.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. In pressure control, "PC" is the inspiratory pressure above PEEP.*

## What happened

### Attempt A: normalize the gas

The night registrar sees pH 7.24 and raises the inspiratory pressure from 14 to 22 cmH₂O above PEEP. The pH is corrected and then some: PaCO₂ 18.5 mmHg, pH 7.62.

It is bought with a tidal volume of 659 mL, 8.3 mL/kg of predicted weight, and a driving pressure that rises from 14 to 22 cmH₂O. Driving pressure is the variable most strongly associated with survival in ARDS [2], and this is the change the ARDS Network trial was designed to prevent [1]. The run shows a cost even before any injury is modeled: the alkalosis shifts the oxygen dissociation curve to the left, so the PaO₂ falls from 100 to 83 mmHg and the mixed venous PO₂ from 46 to 30 mmHg. The tissues get their oxygen at a lower pressure.

A normal PaCO₂ is not the goal. A pH above 7.15 is [1], and a metabolic acidosis is not a reason to over-ventilate the lung.

### Attempt B: more PEEP for the oxygen

In the morning the consultant returns the inspiratory pressure to 14 and raises PEEP from 8 to 14 cmH₂O to recruit lung and improve oxygenation.

It did little in this patient. The P/F ratio rose only from 143 to 147 and the PaO₂ from 100 to 103 mmHg, while cardiac output fell from 4.4 to 4.2 L/min. In the model, as in patients, the benefit of PEEP depends on how much lung can be recruited: Gattinoni et al. found that the recruitable fraction varied widely between patients and that non-recruitable patients gain little [3], and the ALVEOLI trial found no survival difference between higher and lower PEEP at 6 mL/kg [4].

### Attempts C and D: treat the acidosis with rate

The right lever for the pH at a fixed tidal volume is the respiratory rate. At PEEP 10 and rate 30, PaCO₂ was 44.7 mmHg and pH 7.25. At PEEP 12, FiO₂ 0.60 and rate 30, taken as a pair from the ARDS Network table, PaCO₂ was 43.1 mmHg and pH 7.27, with the tidal volume held at 4.6 mL/kg and a P/F ratio of 152.

The gain is small: about 4 to 6 mmHg of PaCO₂ for a rate increase of 8/min. The dead-space fraction in this patient is high, 67–68% of each breath at rate 30, so much of the extra ventilation goes nowhere, and the rest of the acidosis is metabolic. Both runs met the case's target of a pH above 7.15 at a protective tidal volume, which is what the strategy asks for.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and blind-run playback. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output, mean of the last 30 minutes of each 2-hour blind run.** VT/PBW uses a predicted body weight of 79.7 kg. Driving pressure is the peak inspiratory pressure minus PEEP in this passive patient.

| Run | PEEP / PC, FiO₂, rate | VT (mL) | VT/PBW (mL/kg) | Driving pressure (cmH₂O) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | P/F | Dead space (% of VT) | Cardiac output (L/min) |
|---|---|---|---|---|---|---|---|---|---|---|
| As found | 8/14, 0.70, 22 | 386 | 4.8 | 14 | 48.9 | 7.22 | 100 | 143 | 64 | 4.41 |
| A | 8/22, 0.70, 22 | 659 | 8.3 | 22 | 18.5 | 7.62 | 83 | 119 | 37 | 4.28 |
| B | 14/14, 0.70, 22 | 403 | 5.1 | 14 | 45.1 | 7.25 | 103 | 147 | 61 | 4.18 |
| C | 10/14, 0.70, 30 | 362 | 4.5 | 14 | 44.7 | 7.25 | 99 | 141 | 68 | 4.29 |
| D | 12/14, 0.60, 30 | 367 | 4.6 | 14 | 43.1 | 7.27 | 91 | 152 | 67 | 4.27 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, pH, tidal volume and PaO₂ through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

The case's success criteria are SaO₂ above 88%, pH above 7.15 and PaCO₂ below 75 mmHg. Every run passed, including attempt A. The criteria cannot see a tidal volume of 8.3 mL/kg or a driving pressure of 22 cmH₂O, which is why the trainee must read the delivered volume, not only the gas.

## How this compares with real patients

The simulated patient behaves like the low-tidal-volume arm of the ARDS Network trial: on 4.5–5.1 mL/kg the PaCO₂ sits in the 40s and the pH between 7.22 and 7.27, within what the trial accepted [1]. The response to PEEP is the part that differs between patients. This preset is a poorly recruitable lung: raising PEEP by 6 cmH₂O changed the P/F ratio by 4 and lowered cardiac output slightly, which is the pattern Gattinoni et al. described in patients with little recruitable lung [3] and consistent with the neutral result of ALVEOLI [4]. Chapter 36 gives the full comparison of the preset with these trials.

One caution: VentiVerse does not model ventilator-induced lung injury. Attempt A looks acceptable on the monitor and would do harm over days in a patient. The reason to reject it comes from the published trials, not from this run.

## Teaching points

- Set the tidal volume from predicted body weight, not from the blood gas: 6 mL/kg or less with a plateau at or below 30 cmH₂O [1].
- A pH above 7.15 is the target. Permissive hypercapnia is the strategy working, not a complication.
- Keep the driving pressure low; it is the pressure variable most strongly linked with survival [2].
- Treat the acidosis with rate rather than volume, and expect little when the dead-space fraction is high.
- PEEP helps when there is lung to recruit. Judge it on oxygenation and hemodynamics together, not on a rule [3,4].
- The alkalosis of attempt A lowered the PaO₂ and the mixed venous PO₂. Over-ventilation is not free.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over two hours per run, with no ventilator-induced lung injury, no recruitment over time and no change in the pneumonia. Plateau pressure was not recorded in the breath file; the driving pressure above is the peak minus PEEP, which is the same thing only in this fully passive patient. Cardiac output values come from the model's circulatory block, in which only the fraction of airway pressure transmitted to the pleural space lowers venous return.

## References

1. ARDS Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. N Engl J Med. 2000;342(18):1301–1308.
2. Amato MBP, Meade MO, Slutsky AS, et al. Driving pressure and survival in the acute respiratory distress syndrome. N Engl J Med. 2015;372(8):747–755.
3. Gattinoni L, Caironi P, Cressoni M, Chiumello D, et al. Lung recruitment in patients with the acute respiratory distress syndrome. *New England Journal of Medicine*. 2006;354(17):1775–1786. doi:10.1056/NEJMoa052052
4. National Heart, Lung, and Blood Institute ARDS Clinical Trials Network. Higher versus lower positive end-expiratory pressures in patients with the acute respiratory distress syndrome. *New England Journal of Medicine*. 2004;351(4):327–336. doi:10.1056/NEJMoa032193
