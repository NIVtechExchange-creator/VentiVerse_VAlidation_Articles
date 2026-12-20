# Oxygen Alone in Sleep After Respiratory Distress Syndrome

### Preterm newborn at 28 weeks, 1.0 kg male


## The patient

The same infant, born at 28 weeks and weighing 1.0 kg, has RDS. To spare his nose, he was moved from CPAP to 30% oxygen by nasal cannula. Awake he looked comfortable. Asleep, his gas shows pH 7.02, PaCO₂ 76 mmHg and SaO₂ 86%. The team must choose support that brings his NREM PaCO₂ below 52 mmHg while keeping his SaO₂ above 90%.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 47 models RDS as surfactant-deficient saccules that collapse at end-expiration. Without distending pressure the lung loses volume, and in sleep his drive falls and his breaths shrink.

## The disease

RDS is the commonest cause of respiratory failure in preterm infants. Type II pneumocytes of the immature lung produce too little surfactant, so the surface tension of the saccular lining stays high. By the Laplace relation, a small saccule with high surface tension needs a high pressure to stay open, and at end-expiration many saccules collapse. Protein-rich fluid leaks into the airspaces and forms hyaline membranes.

Compliance falls to about 0.3–0.4 mL/cmH₂O/kg, and blood flowing past unventilated units produces shunt. Lung volume is the variable that moves most: FRC rises with PEEP and after surfactant. Oxygen raises the saturation but does not reopen the lung.

*From Chapter 47 (Neonatal Respiratory Distress Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 6 hours in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On 30% oxygen alone, the simulated night was bad from the start. His NREM PaCO₂ averaged 74.8 mmHg and his REM PaCO₂ 80.6, with pH near 7.0. His SaO₂ averaged 86% in NREM and 84% in REM, and he spent the whole sleeping night below 90%. His breaths were 5.0 mL in NREM and 4.4 mL in REM.

### Attempt A: more oxygen

The nurse's first response to the saturation alarms was more oxygen. At 40% his NREM SaO₂ rose to 89.8%, and he still spent 74% of the night below 90%. His PaCO₂ did not move: 71.5 in NREM and 78.9 in REM. The oxygen treated the number and left the collapsed lung and the CO₂ as they were.

### Attempt B: gentle CPAP

CPAP 4 cmH₂O with 30% oxygen changed the night. His NREM PaCO₂ fell by 15 mmHg to 56.2, his REM PaCO₂ to 60.1, and the time below 90% fell to 6%. It was still above the goal.

### Attempt C: CPAP 6

CPAP 6, a usual maintenance level, lowered his NREM PaCO₂ to 52.4 mmHg, just above the goal of 52. His SaO₂ stayed above 90% all night.

### Attempt D: CPAP 7

One more step gave an NREM PaCO₂ of 51.4 mmHg. That met the goal, by 0.6 mmHg, with N3 at 51.9.

### Final: CPAP 8, FiO₂ 0.30

CPAP 8 gave an NREM PaCO₂ of 49.9 mmHg and an SaO₂ of 92.0%, with N3 at 51.1. REM stayed the hardest part of the night on every setting: 55.1 mmHg on CPAP 8, with 4.8 mL breaths.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.30 and at Final: CPAP 8: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means by sleep stage, from the second hour to the end of the night.

| Setting | NREM PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | NREM SaO₂ (%) | Time below 90% (%) | NREM VT (mL) | REM VT (mL) |
|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.30 | 74.8 | 76.0 | 80.6 | 86.1 | 100 | 5.0 | 4.4 |
| A: FiO₂ 0.40 | 71.5 | 74.0 | 78.9 | 89.8 | 74 | 5.0 | 4.3 |
| B: CPAP 4 | 56.2 | 58.0 | 60.1 | 90.8 | 6 | 5.4 | 4.6 |
| C: CPAP 6 | 52.4 | 54.4 | 56.9 | 91.5 | 0 | 5.6 | 4.7 |
| D: CPAP 7 | 51.4 | 51.9 | 55.5 | 91.7 | 0 | 5.6 | 4.7 |
| Final: CPAP 8 | 49.9 | 51.1 | 55.1 | 92.0 | 0 | 5.7 | 4.8 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.30; A = FiO₂ 0.40; B = CPAP 4; C = CPAP 6; D = CPAP 7; Final = CPAP 8. VentiVerse simulation output.*

## How this compares with real patients

Dargaville and colleagues and Gulczyńska and colleagues found that an early FiO₂ of about 0.30 or more on CPAP predicts CPAP failure in preterm infants with RDS [1,2]. Taking an infant with that oxygen need off pressure removes the support that kept his lung open. In the COIN trial, CPAP at birth was started at 8 cmH₂O [3].

No published series reports sleep-stage PaCO₂ in preterm infants on oxygen alone against CPAP. The size of the sleep rise in this case is a model prediction, set out in Chapter 47.

## Ventilation strategy: key takeaways

- In RDS, distending pressure, not oxygen, holds the lung open.
- More oxygen in sleep raised the saturation by 3% and left the PaCO₂ near 71.
- CPAP lowered PaCO₂ at every step from 4 to 8 cmH₂O, and most at the first step.
- REM was the hardest part of the night on every setting.

## Limitations

The results are VentiVerse simulation output from one deterministic preterm infant. The model has no apnea of prematurity, no mouth leak and no surfactant therapy. Its sleep stages follow an infant pattern, but no published data were available to calibrate the size of the sleep effect in RDS. Its circulation is scaled to a 1 kg infant.


## References

1. Dargaville PA, Aiyappan A, De Paoli AG, Dalton RGB, Kuschel CA, Kamlin CO, et al. Continuous positive airway pressure failure in preterm infants: incidence, predictors and consequences. *Neonatology*. 2013;104(1):8–14. doi:10.1159/000346460
2. Gulczyńska E, Szczapa T, Hożejowski R, Borszewska-Kornacka MK, Rutkowska M. Fraction of inspired oxygen as a predictor of CPAP failure in preterm infants with respiratory distress syndrome: a prospective multicenter study. *Neonatology*. 2019;116(2):171–178. doi:10.1159/000499674
3. Morley CJ, Davis PG, Doyle LW, Brion LP, Hascoet JM, Carlin JB. Nasal CPAP or intubation at birth for very preterm infants. *New England Journal of Medicine*. 2008;358(7):700–708. doi:10.1056/NEJMoa072788
