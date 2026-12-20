# Titrating Oxygen in Lobar Pneumonia

### 60-year-old, 72 kg male


## The patient

The patient is 60, weighs 72 kg and has fever, cough and a dense right lower lobe consolidation with air bronchograms. On room air his rate is 25/min and his SpO₂ 94%. He is alert and talking in full sentences. His blood gas shows pH 7.36, PaCO₂ 38 mmHg and PaO₂ 71 mmHg. The case asks for an oxygen prescription that keeps his SaO₂ in a 94–98% target range without excess oxygen.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The consolidated lobe is perfused but not ventilated. Chapter 37 models it as a 15% shunt with a small amount of low-V/Q lung around it, and no recruitable lung: the alveoli are full of exudate, not collapsed.

## The disease

Lobar pneumonia is a bacterial infection, classically pneumococcal, that spreads through the alveoli of one lobe until it reaches the fissure. Alveoli fill with edema, red cells and fibrin, then neutrophils, before macrophages clear the exudate. Unlike lobar atelectasis, the lobe keeps its volume.

Blood keeps flowing to the infected lobe because hypoxic pulmonary vasoconstriction is weak, so the hypoxemia is mainly true shunt and low-V/Q flow. Raising FiO₂ has a limited effect on shunt, and PEEP cannot recruit a lobe filled with exudate.

*From Chapter 37 (Lobar Pneumonia).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse with no pressure device.*

## What happened

On room air the simulated patient's SaO₂ was 93.5% with PaO₂ 71 mmHg and PaCO₂ 38.4 mmHg, just below the target range.

### Attempt A: plenty of oxygen

The admitting order is a Venturi mask at FiO₂ 0.40, on the reasoning that pneumonia is an oxygen problem. SaO₂ rose to 97.6% and PaO₂ to 103 mmHg, and his rate fell from 25 to 22.7/min. PaCO₂ was 40.1 mmHg, about 2 mmHg higher than on room air, with no change in effort. The result is inside the 94–98% range, but only just, and the oximeter now has almost nowhere to go. If the pneumonia spreads, his saturation on 0.40 will stay high for hours while the shunt grows.

### Attempt B: FiO₂ 0.28

The next nurse sees 98% on the oximeter and turns the mask down to FiO₂ 0.28. SaO₂ was 96.0%, PaO₂ 85 mmHg, PaCO₂ 39.6 mmHg.

### Final: FiO₂ 0.24

FiO₂ 0.24 gave SaO₂ 95.0% and PaO₂ 78 mmHg, the lowest oxygen that held him in range. A 3-percentage-point rise in inspired oxygen moved him from 93.5% to 95.0%, because his PaO₂ of 71 mmHg sits on the steep part of the oxyhemoglobin curve. A 15% shunt still responds to oxygen; at 30% or more it responds much less.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: FiO₂ 0.24: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | Rate (/min) | VT (mL) | Effort (% max) |
|---|---|---|---|---|---|---|---|
| Found: room air | 93.5 | 71 | 38.4 | 7.36 | 25.0 | 374 | 12 |
| A: FiO₂ 0.40 | 97.6 | 103 | 40.1 | 7.34 | 22.7 | 382 | 12 |
| B: FiO₂ 0.28 | 96.0 | 85 | 39.6 | 7.35 | 23.6 | 378 | 12 |
| Final: FiO₂ 0.24 | 95.0 | 78 | 39.1 | 7.36 | 24.2 | 375 | 12 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.40; B = FiO₂ 0.28; Final = FiO₂ 0.24. VentiVerse simulation output.*

## How this compares with real patients

Gea et al. measured ventilation–perfusion distributions in 23 patients with pneumonia. In the 13 breathing spontaneously, shunt was 7 ± 2% of cardiac output, with 4 ± 1% of blood flow to low-V/Q units; in the 10 on mechanical ventilation, shunt was 22 ± 5%. On 100% oxygen the shunt did not change, but the dispersion of blood flow widened, consistent with release of hypoxic pulmonary vasoconstriction [1]. The model's 15% shunt sits between their two groups. In 453 patients admitted with community-acquired pneumonia, Laserna et al. found that both a low PaCO₂ (below 35 mmHg) and a high one (above 45) predicted ICU admission and 30-day mortality [2]. His PaCO₂ of 38 mmHg is in the normal band on every run.

## Ventilation strategy: key takeaways

- Give the lowest FiO₂ that reaches the target range.
- Excess oxygen hides a worsening shunt on the oximeter.
- In a modest shunt on the steep part of the curve, small FiO₂ changes move SaO₂ a lot.
- Antibiotics resolve the shunt; oxygen only treats its effect on SaO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The shunt was fixed; the course of the infection and any spread to other lobes were not modeled.

## References

1. Gea J, Roca J, Torres A, Agust\'i AGN, Wagner PD, Rodriguez-Roisin R. Mechanisms of abnormal gas exchange in patients with pneumonia. *Anesthesiology*. 1991;75(5):782–789. doi:10.1097/00000542-199111000-00009
2. Laserna E, Sibila O, Aguilar PR, Mortensen EM, Anzueto A, Blanquer JM, et al. Hypocapnia and hypercapnia are predictors for ICU admission and mortality in hospitalized patients with community-acquired pneumonia. *Chest*. 2012;142(5):1193–1199. doi:10.1378/chest.12-0576
