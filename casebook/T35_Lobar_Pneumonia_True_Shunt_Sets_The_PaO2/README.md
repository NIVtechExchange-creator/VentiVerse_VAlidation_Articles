# Lobar Pneumonia: True Shunt Sets the PaO₂, and Oxygen Only Partly Fixes It

### 60-year-old, 72 kg male

## The patient

A 60-year-old man has a left lower lobe consolidation with fever. The alveoli in that lobe are filled with exudate: blood flows past them and leaves unoxygenated, which is a true shunt and not a ventilation–perfusion mismatch. This example increases the size of the shunt step by step, then gives oxygen, to show which part of the hypoxemia oxygen can reach.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Lobar pneumonia is a bacterial infection, classically pneumococcal, that spreads through the alveoli of one lobe until it reaches the fissure. Alveoli fill with edema, red cells and fibrin, then neutrophils, before macrophages clear the exudate. Unlike lobar atelectasis, the lobe keeps its volume.

Blood keeps flowing to the infected lobe because hypoxic pulmonary vasoconstriction is weak, so the hypoxemia is mainly true shunt and low-V/Q flow. Raising FiO₂ has a limited effect on shunt, and PEEP cannot recruit a lobe filled with exudate.

*From Chapter 37 (Lobar Pneumonia).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. Each was run for 2 hours awake.*

## What happened

### Shunt 7%, 15%, 22% and 28%

The oxygenation falls in a straight line with the shunt: PaO₂ 84, 71, 63 and 57 mmHg, with saturations of 95.9%, 93.7%, 91.4% and 89.2%. At 28% shunt almost the whole run is spent below 90%.

The CO₂ moves the other way, from 38.5 to 34.6 mmHg, because hypoxemia stimulates breathing: the rate rises from 24 to 26/min and minute ventilation from 9.1 to 10.1 L/min. CO₂ is about twenty times more diffusible than oxygen and its dissociation curve is nearly linear, so the extra ventilation in the healthy lung compensates fully for the consolidated lobe. Oxygen cannot be compensated in the same way: the healthy lung's blood is already nearly fully saturated, so it cannot carry extra oxygen to make up for the shunted blood. A patient with a dense pneumonia is therefore typically hypoxemic with a low or normal PaCO₂, and a rising PaCO₂ in that situation is a sign of exhaustion, not of a bigger shunt.

### Oxygen at FiO₂ 0.40 and 1.0

At 40% the PaO₂ rises from 57 to 71 mmHg and the saturation to 93.6%, enough to get out of danger but not to normality. At 100% the PaO₂ reaches 138 mmHg, where a healthy lung would exceed 500. The gain comes entirely from the lung that is still ventilated; the shunted 28% arrives at the left atrium as mixed venous blood whatever is in the mask. That blunted response is itself the diagnostic test: hypoxemia that corrects easily with a little oxygen is low V/Q, while hypoxemia that barely moves on high-flow oxygen is shunt, and shunt needs the alveoli reopened or the consolidation resolved.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at 7% shunt and at 28% shunt on 100% oxygen: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Shunt 7% | 95.9 | 84 | 38.5 | 7.35 | 24 | 384 | 13 | 0 |
| Shunt 15% | 93.7 | 71 | 37.0 | 7.36 | 25 | 380 | 13 | 0 |
| Shunt 22% (this patient) | 91.4 | 63 | 35.8 | 7.37 | 26 | 380 | 13 | 0 |
| Shunt 28% | 89.2 | 57 | 34.6 | 7.38 | 26 | 389 | 13 | 0 |
| Shunt 28%, FiO₂ 0.40 | 93.6 | 71 | 36.5 | 7.36 | 25 | 382 | 13 | 0 |
| Shunt 28%, FiO₂ 1.0 | 99.0 | 138 | 37.8 | 7.34 | 23 | 393 | 13 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The measurements in lobar pneumonia support both halves of this case. Light and colleagues found shunt fractions of 20–30% in pneumonia with a poor response to added oxygen, and Gea and colleagues showed that the shunt arises in the consolidated lobe, with hypoxic vasoconstriction only partly limiting it [1,2]. The small rise in PaCO₂ with increasing oxygen, 3.2 mmHg between room air and 100% here, is the expected result of relieving the hypoxic drive and releasing hypoxic vasoconstriction in the affected lobe. Clinically the oxygen response is used exactly as it is used here: a shunt fraction above about 20% predicts that oxygen alone will not be enough, and that positive pressure or recruitment will be needed.

## Ventilation strategy: key takeaways

- **Oxygen treats what is ventilated.** From 21% to 100%, PaO₂ rose by 81 mmHg against the 400 mmHg a healthy lung would gain.
- **A poor response to oxygen is the diagnosis.** Easy correction means low V/Q; a blunted response means true shunt.
- **The PaCO₂ falls as the shunt grows.** Hypoxemia drives ventilation, and CO₂ is easy to clear through healthy lung; a rising CO₂ means exhaustion.
- **Saturation follows the dissociation curve, not the PaO₂.** At 28% shunt a PaO₂ of 57 gave 89.2% saturation, and small further falls would be steep.
- **Above about 20% shunt, plan beyond oxygen.** Positive pressure to reopen alveoli, and treatment of the pneumonia itself, are what change the shunt.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The shunt is applied as a fraction with a fixed recruitable proportion rather than as a modeled lobe, so there is no regional mechanics, no position dependence of blood flow and no change in the consolidation over time. Fever increases metabolic rate in this preset but no antibiotic effect is represented.

## References

1. Light RB, Mink SN, Wood LD. Pathophysiology of gas exchange and pulmonary perfusion in pneumococcal lobar pneumonia in dogs. *J Appl Physiol*. 1981;50(3):524–530. doi:10.1152/jappl.1981.50.3.524
2. Gea J, Roca J, Torres A, Agustí AG, Wagner PD, Rodriguez-Roisin R. Mechanisms of abnormal gas exchange in patients with pneumonia. *Anesthesiology*. 1991;75(5):782–789. doi:10.1097/00000542-199111000-00009
