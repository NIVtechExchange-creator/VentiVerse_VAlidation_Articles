# Case 58. J.: night support after diaphragm paralysis at cardiac surgery

*A VentiVerse skill-practice case study. Companion to Chapter 49 (Diaphragm Paralysis in Children) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

J. is 8 years old and weighs 26 kg. His left hemidiaphragm has been paralyzed since cardiac surgery. His awake gases are normal, but he sleeps poorly and is tired in the morning. Overnight on room air his PaCO₂ is 45 mmHg, rising to 49 in REM. The team must choose night support that keeps his sleeping PaCO₂ below 44 mmHg with a mean SaO₂ above 95%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 49 models unilateral paralysis by lowering the child's maximal inspiratory pressure to 60% of normal, as measured in patients. Awake, the remaining muscles keep his CO₂ normal at a higher effort. In sleep, and most in REM, the accessory muscles relax and his breaths shrink.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 1 hour awake followed by 5 hours of sleep in VentiVerse. Pressures are in cmH₂O.*

## What happened

On room air the simulated child's PaCO₂ was 40.9 mmHg awake. Asleep it averaged 45.6 and reached 49.0 in REM. His mean sleep SaO₂ was 94.8%, below 95% for 48% of his sleep. His effort asleep was 30% of his maximum.

### Attempt A: oxygen for the dips

His oximetry dipped in sleep, so he was given oxygen at FiO₂ 0.28. His mean sleep SaO₂ rose to 97.9% and no part of the night was below 95%. His sleep PaCO₂ rose to 46.1 mmHg and his REM PaCO₂ to 50.2.

### Attempt B: CPAP 5

Nasal CPAP 5 on room air gave a sleep PaCO₂ of 46.1 mmHg, with 49.2 in REM, no better than room air. His SaO₂ was below 95% for 67% of his sleep.

### Attempt C: a gentle pressure support

S/T 8/4 with backup 18 added 4 cmH₂O of support. His NREM breaths grew from 151 to 167 mL. His sleep PaCO₂ was 43.2 mmHg and his mean SaO₂ 95.2%, meeting both goals by less than 1 unit. His REM PaCO₂ was still 46.1.

### Final: S/T 12/4, backup 18

A pressure support of 8 lowered his sleep PaCO₂ to 42.1 mmHg and his REM PaCO₂ to 43.4, with a mean SaO₂ of 95.4%. His effort fell to 10% of maximum, and 49% of his sleeping breaths were backup breaths. A check with backup 28 made the machine deliver 98% of his breaths; his NREM breaths fell to 135 mL and his REM PaCO₂ rose to 44.8.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback on room air and on S/T 12/4. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means over the 5 hours of sleep in each run.

| Setting | Sleep PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | Mean sleep SaO₂ (%) | Sleep < 95% (%) | NREM VT (mL) | Machine breaths (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 45.6 | 45.8 | 49.0 | 94.8 | 48 | 151 | 0 | 30 |
| A: FiO₂ 0.28 | 46.1 | 46.8 | 50.2 | 97.9 | 0 | 154 | 0 | 30 |
| B: CPAP 5 | 46.1 | 46.0 | 49.2 | 94.4 | 67 | 155 | 0 | 30 |
| C: S/T 8/4, backup 18 | 43.2 | 43.5 | 46.1 | 95.2 | 20 | 167 | 9 | 22 |
| Final: S/T 12/4, backup 18 | 42.1 | 42.3 | 43.4 | 95.4 | 20 | 170 | 49 | 10 |
| Check: S/T 12/4, backup 28 | 42.8 | 44.5 | 44.8 | 95.2 | 30 | 135 | 98 | 0 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, rate and inspiratory muscle pressure through four of the runs, as 15-breath moving averages. Sleep is shaded. VentiVerse simulation output.*

## How this compares with real patients

Diaphragm paralysis is a recognized complication of pediatric cardiac surgery [1]. Older children usually keep normal daytime gas exchange, as the simulated child did.

Steier and colleagues studied sleep in patients with unilateral diaphragm paralysis or severe weakness [2]. Their diaphragm activity was 1.72 times that of controls in NREM sleep and 3.23 times in REM, and sleep-disordered breathing was concentrated in REM. The simulated child's CO₂ also rose most in REM, but his effort did not rise further in REM as it did in patients.

In the series of Khan and colleagues, CPAP was sufficient in 37.9% of patients with diaphragmatic dysfunction and sleep-disordered breathing; the rest needed bilevel ventilation [3]. In the model, CPAP did nothing, because the simulated child has no upper-airway obstruction; his problem is a weak pump.

## Teaching points

- Normal daytime gases do not exclude sleep hypoventilation after phrenic injury.
- Oxygen corrects the oximeter and lets REM CO₂ rise.
- Pressure support, not CPAP, lowers REM CO₂ when the pump is weak.
- Check REM, not just the night's averages.

## Limitations

The results are VentiVerse simulation output from one deterministic child over one simulated night. The model has no discrete apneas or hypopneas, so it cannot reproduce the REM respiratory disturbance index Steier measured. In patients, diaphragm effort rises further in REM; in the model it does not. The model also has no basal atelectasis and no mask leak.


## References

1. Fraser CD, Ravekes W, Thibault D, Scully B, Chiswell K, et al. Diaphragm paralysis after pediatric cardiac surgery: an STS Congenital Heart Surgery Database study. *Ann Thorac Surg*. 2021;112(1):139–146. doi:10.1016/j.athoracsur.2020.05.175
2. Steier J, Jolley CJ, Seymour J, Kaul S, Luo YM, et al. Sleep-disordered breathing in unilateral diaphragm paralysis or severe weakness. *Eur Respir J*. 2008;32(6):1479–1487. doi:10.1183/09031936.00018808
3. Khan A, Morgenthaler TI, Ramar K. Sleep disordered breathing in isolated unilateral and bilateral diaphragmatic dysfunction. *J Clin Sleep Med*. 2014;10(5):509–515. doi:10.5664/jcsm.3698
