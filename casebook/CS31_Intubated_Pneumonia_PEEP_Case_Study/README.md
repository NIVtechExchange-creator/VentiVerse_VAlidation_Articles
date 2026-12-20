# The PEEP Trap in Unilateral Pneumonia

### 60-year-old, 72 kg male


## The patient

The patient is 60, with a predicted body weight of 66 kg. He was intubated for severe pneumonia confined to one lung; the consolidated lobe is full of fluid and unlikely to recruit. In the emergency department he was put on pressure control 5 cmH₂O above a PEEP of 12, FiO₂ 0.50, rate 20. His SaO₂ is 92%, his PaCO₂ 35 mmHg and his cardiac output has fallen. The case asks for lung-protective ventilation, 6–8 mL/kg PBW, with a PEEP that does not lower oxygen delivery.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 37 models severe lobar pneumonia as a 28% shunt with no recruitable lung. PEEP cannot open a lobe filled with exudate. It can only distend the healthy lung, push blood toward the shunt and lower venous return.

## The disease

Lobar pneumonia is a bacterial infection, classically pneumococcal, that spreads through the alveoli of one lobe until it reaches the fissure. Alveoli fill with edema, red cells and fibrin, then neutrophils, before macrophages clear the exudate. Unlike lobar atelectasis, the lobe keeps its volume.

Blood keeps flowing to the infected lobe because hypoxic pulmonary vasoconstriction is weak, so the hypoxemia is mainly true shunt and low-V/Q flow. Raising FiO₂ has a limited effect on shunt, and PEEP cannot recruit a lobe filled with exudate.

*From Chapter 37 (Lobar Pneumonia).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. PEEP and peak pressure are in cmH₂O.*

## What happened

On the emergency-department settings the simulated patient breathed 435 mL (6.6 mL/kg) at 22/min, triggering three quarters of his breaths. SaO₂ was 91.7% (PaO₂ 62 mmHg), PaCO₂ 34.6 mmHg, cardiac output 3.77 L/min and oxygen delivery 655 mL/min.

### Attempt A: more PEEP

The ICU team, used to ARDS, read a low saturation on PEEP 12 as a sign that more lung needed opening, and raised PEEP to 16. SaO₂ fell to 90.3% and PaO₂ to 58 mmHg. Cardiac output fell to 3.37 L/min, and oxygen delivery dropped by 12%, to 576 mL/min. In ARDS, the oxygen gained from recruitment can outweigh the fall in cardiac output. Here there was nothing to recruit.

### Attempt B: lower PEEP, more pressure

The next step is PEEP 8, with the pressure control doubled to 10 to "make up" for the pressure taken away. Oxygen delivery rose to 702 mL/min. But each breath was now 504 mL (7.6 mL/kg), every breath was a ventilator breath, and PaCO₂ fell to 28.6 mmHg with pH 7.48. The case's floor of 30 mmHg was missed: the lost PEEP never needed replacing.

### Final: PC 6 over PEEP 8

PC 6 over PEEP 8 kept his own pattern, 434 mL (6.6 mL/kg) at 21/min, with PaCO₂ 34.6 mmHg. SaO₂ was 92.7% (PaO₂ 65 mmHg), cardiac output 4.14 L/min and oxygen delivery 729 mL/min, 11% more than on PEEP 12 and 27% more than on PEEP 16. Raising FiO₂ to 0.60 on the same settings gave 93.8% (PaO₂ 69 mmHg); a large shunt answers FiO₂ only slowly.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: PC 5 / PEEP 12 and at Final: PC 6 / PEEP 8: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run, FiO₂ 0.50 unless stated. VT per kg uses PBW 66 kg. DO₂ is systemic oxygen delivery.

| Setting | VT (mL) | VT (mL/kg PBW) | Rate (/min) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | SaO₂ (%) | CO (L/min) | DO₂ (mL/min) |
|---|---|---|---|---|---|---|---|---|---|
| Found: PC 5 / PEEP 12 | 435 | 6.6 | 21.8 | 34.5 | 7.39 | 62 | 91.7 | 3.77 | 655 |
| A: PC 5 / PEEP 16 | 444 | 6.7 | 21.7 | 34.3 | 7.40 | 58 | 90.3 | 3.37 | 576 |
| B: PC 10 / PEEP 8 | 504 | 7.6 | 20.0 | 28.6 | 7.48 | 60 | 92.8 | 3.99 | 702 |
| Final: PC 6 / PEEP 8 | 434 | 6.6 | 21.3 | 34.6 | 7.40 | 65 | 92.7 | 4.14 | 729 |
| Check: PC 6 / PEEP 8, FiO₂ 0.60 | 435 | 6.6 | 21.2 | 34.6 | 7.40 | 69 | 93.8 | 4.09 | 728 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = PC 5 / PEEP 12; A = PC 5 / PEEP 16; B = PC 10 / PEEP 8; Final = PC 6 / PEEP 8; Check = PC 6 / PEEP 8, FiO₂ 0.60. VentiVerse simulation output.*

## How this compares with real patients

Ferrer et al. measured ventilation–perfusion distributions in mechanically ventilated patients with severe pneumonia: shunt was 28 ± 17% of cardiac output, with 8 ± 7% of blood flow to low-V/Q units [1]. The model's 28% shunt was set from that value. Kanarek and Shannon reported an adverse effect of PEEP on pulmonary perfusion and arterial oxygenation [2], the effect this case reproduces. The ARDS guideline's conditional recommendation for higher PEEP applies to moderate or severe ARDS, where there is lung to recruit [3]. If his pneumonia spreads to both lungs, PEEP should be reassessed.

## Ventilation strategy: key takeaways

- PEEP opens collapsed lung; it does not open consolidated lung.
- Judge PEEP by oxygen delivery, not by SaO₂ alone.
- When PEEP comes down, do not add driving pressure to make up for it.
- A large shunt responds only slowly to more FiO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The model has one shunt compartment and does not separate the two lungs, so the redistribution of blood flow by PEEP is represented through its effect on cardiac output and shunt, not as two lungs. Body position, including lying with the good lung down, was not modeled.

## References

1. Ferrer M, Torres A, Baer R, Hernández C, Roca J, Rodriguez-Roisin R. Effect of acetylsalicylic acid on pulmonary gas exchange in patients with severe pneumonia: a pilot study. *Chest*. 1997;111(4):1094–1100. doi:10.1378/chest.111.4.1094
2. Kanarek DJ, Shannon DC. Adverse effect of positive end-expiratory pressure on pulmonary perfusion and arterial oxygenation. *American Review of Respiratory Disease*. 1975;112(3):457–459. doi:10.1164/arrd.1975.112.3.457
3. Fan E, Del Sorbo L, Goligher EC, Hodgson CL, Munshi L, Walkey AJ, et al. An official American Thoracic Society/European Society of Intensive Care Medicine/Society of Critical Care Medicine clinical practice guideline: mechanical ventilation in adult patients with acute respiratory distress syndrome. *American Journal of Respiratory and Critical Care Medicine*. 2017;195(9):1253–1263. doi:10.1164/rccm.201703-0548ST
