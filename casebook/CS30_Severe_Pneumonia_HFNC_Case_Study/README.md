# Case 30. Mrs L.: oxygen or high flow in severe lobar pneumonia

*A VentiVerse skill-practice case study. Companion to Chapter 37 (Lobar pneumonia) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology. *Case 29 treats a milder lobar pneumonia on the ward.*

## The patient

Mrs L. is 60 and has pneumococcal pneumonia of the left lower lobe. On a Venturi mask at FiO₂ 0.40 her SpO₂ is 93% and her rate 25/min. Her blood gas shows pH 7.43, PaCO₂ 36 mmHg and PaO₂ 71 mmHg, a PaO₂/FiO₂ of 178. The team wants her SaO₂ above 94% and her breathing rate lower, and high flow is available.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 37 models severe lobar pneumonia as a 28% shunt through a consolidated lobe with no recruitable lung. Blood that passes through the shunt never meets the inspired gas, so raising FiO₂ helps only through the blood that does.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

On the Venturi mask at FiO₂ 0.40 the simulated patient's SaO₂ was 93.6% (PaO₂ 71 mmHg), rate 25/min and PaCO₂ 36.5 mmHg.

### Attempt A: high flow at the same FiO₂

The night resident switches her to high-flow nasal cannula at 40 L/min, keeping FiO₂ 0.40, expecting high flow to raise her saturation by itself. Her rate fell to 22.6/min, but SaO₂ was 93.1%, no higher than on the mask. In the model the flow washes CO₂ out of the upper-airway dead space during expiration, following Möller et al.'s measurements, which slows her breathing; the FiO₂ at the alveolus is the same 0.40.

### Attempt B: CPAP to open the lobe

The next idea is positive pressure: CPAP 10 by mask at FiO₂ 0.40, "to open up the consolidation". SaO₂ fell to 91.6% (PaO₂ 63 mmHg) and cardiac output from 5.2 to 4.2 L/min, so oxygen delivery dropped from 931 to 732 mL/min. Her rate rose to 26/min. A lobe full of exudate is not collapsed; pressure cannot open it, and it lowered her cardiac output.

### Attempt C: more oxygen by mask

Back on the Venturi mask, FiO₂ 0.60 gave SaO₂ 95.6% (PaO₂ 82 mmHg). The oxygen goal was met, but her rate was still 24/min.

### Final: high flow at 60 L/min and FiO₂ 0.60

High flow at 60 L/min with FiO₂ 0.60 gave SaO₂ 94.8% (PaO₂ 79 mmHg) with her rate down to 21.8/min. It met both of the team's goals, but in the model its oxygenation was slightly below the mask at the same FiO₂, and her effort was slightly higher, 14.6% of maximum against 12.8%. The flow also raises the pharyngeal pressure during expiration, and in the model that lowered cardiac output from 5.12 to 4.67 L/min and oxygen delivery from 931 to 842 mL/min.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback on CPAP 10 and on high flow at 60 L/min. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run. DO₂ is systemic oxygen delivery.

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | Rate (/min) | VT (mL) | Effort (% max) | CO (L/min) | DO₂ (mL/min) |
|---|---|---|---|---|---|---|---|---|---|
| Found: Venturi FiO₂ 0.40 | 93.6 | 71 | 36.5 | 7.36 | 25.1 | 382 | 12.9 | 5.24 | 931 |
| A: HFNC 40 L/min, FiO₂ 0.40 | 93.1 | 69 | 37.0 | 7.35 | 22.6 | 382 | 13.7 | 4.93 | 872 |
| B: CPAP 10, FiO₂ 0.40 | 91.6 | 63 | 35.5 | 7.37 | 26.1 | 388 | 13.1 | 4.21 | 732 |
| C: Venturi FiO₂ 0.60 | 95.6 | 82 | 37.3 | 7.35 | 24.0 | 386 | 12.8 | 5.12 | 931 |
| Final: HFNC 60 L/min, FiO₂ 0.60 | 94.8 | 79 | 38.8 | 7.33 | 21.8 | 374 | 14.6 | 4.67 | 842 |

![Trends](fig_trend.png)

*Figure 4. SaO₂, PaO₂, rate and cardiac output over four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Ferrer et al. measured a shunt of 28 ± 17% of cardiac output in patients with severe pneumonia [1], the value the model uses. Mauri et al. studied 15 patients with acute hypoxemic respiratory failure, PaO₂/FiO₂ 130 ± 35, and found that compared with a face mask, high flow improved oxygenation and lowered the breathing rate, the esophageal pressure swing and the pressure–time product, with tidal volume unchanged and a larger end-expiratory lung volume [2]. The model reproduces the lower rate and the unchanged tidal volume, but not the better oxygenation or the lower effort: it has no recruitable lung for the flow's small expiratory pressure to open, and its effort index rises slightly. In FLORALI, intubation rates were 38% with high flow, 47% with standard oxygen and 50% with noninvasive ventilation (P = 0.18), and 90-day mortality was lower with high flow [3].

## Teaching points

- High flow does not raise the FiO₂; set the FiO₂ for the oxygen goal.
- CPAP cannot open a consolidated lobe and can lower oxygen delivery.
- High flow lowers the breathing rate by washing out dead space.
- Check oxygen delivery, not only SaO₂, when adding any positive pressure.
- In a 28% shunt, FiO₂ 0.40 to 0.60 moves SaO₂ by only 2 points.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The model does not reproduce the oxygenation gain and lower effort measured on high flow by Mauri et al., so the comparison of high flow with the mask understates high flow.

## References

1. Ferrer M, Torres A, Baer R, Hernández C, Roca J, Rodriguez-Roisin R. Effect of acetylsalicylic acid on pulmonary gas exchange in patients with severe pneumonia: a pilot study. *Chest*. 1997;111(4):1094–1100. doi:10.1378/chest.111.4.1094
2. Mauri T, Turrini C, Eronia N, Grasselli G, Volta CA, Bellani G, et al. Physiologic effects of high-flow nasal cannula in acute hypoxemic respiratory failure. *American Journal of Respiratory and Critical Care Medicine*. 2017;195(9):1207–1215. doi:10.1164/rccm.201605-0916OC
3. Frat J, Thille AW, Mercat A, Girault C, Ragot S, Perbet S, et al. High-flow oxygen through nasal cannula in acute hypoxemic respiratory failure. *New England Journal of Medicine*. 2015;372(23):2185–2196. doi:10.1056/NEJMoa1503326
