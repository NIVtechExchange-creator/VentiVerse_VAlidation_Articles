# Oxygen Hides REM Hypoventilation in Diaphragm Paralysis

### 8-year-old, 26 kg male


## The patient

The 8-year-old with left hemidiaphragm paralysis from Case 58 was sent home on night oxygen at FiO₂ 0.28 because his oximetry dipped in sleep. His SpO₂ now stays at 98%. His sleeping PaCO₂ is 46 mmHg, rising to 50 in REM. The team must change his night prescription so that his sleeping PaCO₂ is below 44 mmHg with a mean SaO₂ above 95%, on no more than FiO₂ 0.25.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 49 models unilateral paralysis by lowering the child's maximal inspiratory pressure to 60% of normal, as measured in patients. Awake, the remaining muscles keep his CO₂ normal at a higher effort. In sleep, and most in REM, the accessory muscles relax and his breaths shrink.

## The disease

The diaphragm is the main inspiratory muscle, and each hemidiaphragm is supplied by its own phrenic nerve. The nerve can be injured by stretch at birth, at cardiac surgery, by central lines and chest drains, and by tumors; in children cardiac surgery is the commonest cause.

A paralyzed hemidiaphragm is passive. During inspiration the falling pleural pressure pulls it up into the chest instead of pushing it down. The working hemidiaphragm, the intercostal and the accessory muscles must then produce the whole tidal volume, and part of their effort is wasted moving the paralyzed dome. Older children usually keep normal daytime gas exchange; the deficit appears in sleep, most in REM.

*From Chapter 49 (Diaphragm Paralysis in Children).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 1 hour awake followed by 5 hours of sleep in VentiVerse. Pressures are in cmH₂O.*

## What happened

On FiO₂ 0.28 the simulated child's mean sleep SaO₂ was 97.9%. His sleep PaCO₂ averaged 45.8 mmHg and reached 50.1 in REM.

### Attempt A: stopping the oxygen

The oxygen was blamed for the CO₂, so it was stopped. His sleep PaCO₂ fell only to 45.3 mmHg, with 48.7 in REM, and his mean SaO₂ fell to 94.9%, below 95% for 41% of his sleep. The oxygen had added little CO₂; the hypoventilation was his own.

### Attempt B: CPAP added to the oxygen

Nasal CPAP 5 was added to FiO₂ 0.28. His sleep PaCO₂ was 46.8 mmHg and his REM PaCO₂ 50.6, the highest of the case. CPAP added no tidal volume.

### Attempt C: bilevel with the oxygen still on

S/T 12/4 with backup 18 was started without stopping the oxygen. His sleep PaCO₂ fell to 42.0 mmHg and his REM PaCO₂ to 44.0, with a mean SaO₂ of 98.0%. The CO₂ goal was met, but on more oxygen than the prescription allowed.

### Final: S/T 12/4, backup 18, room air

On the same setting without oxygen his sleep PaCO₂ was 42.0 mmHg and his REM PaCO₂ 43.4, with a mean SaO₂ of 95.5%. Once he was ventilated, he no longer needed the oxygen. His effort fell from 30% to 10% of maximum.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.28 and at Final: S/T 12/4, room air: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the 5 hours of sleep in each run.

| Setting | Sleep PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | Mean sleep SaO₂ (%) | Sleep < 95% (%) | NREM VT (mL) | Machine breaths (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.28 | 45.8 | 46.7 | 50.1 | 97.9 | 0 | 153 | 0 | 30 |
| A: room air | 45.3 | 45.9 | 48.7 | 94.9 | 41 | 152 | 0 | 30 |
| B: CPAP 5, FiO₂ 0.28 | 46.8 | 47.2 | 50.6 | 97.7 | 0 | 156 | 0 | 30 |
| C: S/T 12/4, FiO₂ 0.28 | 42.0 | 42.5 | 44.0 | 98.0 | 0 | 171 | 55 | 10 |
| Final: S/T 12/4, room air | 42.0 | 42.4 | 43.4 | 95.5 | 19 | 171 | 52 | 10 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.28; A = room air; B = CPAP 5, FiO₂ 0.28; C = S/T 12/4, FiO₂ 0.28; Final = S/T 12/4, room air. VentiVerse simulation output.*

## How this compares with real patients

Steier and colleagues studied sleep in patients with unilateral diaphragm paralysis or severe weakness [1]. Their diaphragm activity was 1.72 times that of controls in NREM sleep and 3.23 times in REM, and sleep-disordered breathing was concentrated in REM. The simulated child's CO₂ also rose most in REM, but his effort did not rise further in REM as it did in patients.

In the series of Khan and colleagues, CPAP was sufficient in 37.9% of patients with diaphragmatic dysfunction and sleep-disordered breathing; the rest needed bilevel ventilation [2]. In the model, CPAP did nothing, because the simulated child has no upper-airway obstruction; his problem is a weak pump.

## Ventilation strategy: key takeaways

- A normal SpO₂ on oxygen says nothing about CO₂.
- Stopping the oxygen does not treat the hypoventilation.
- Once ventilation is supported, the oxygen may no longer be needed.

## Limitations

The results are VentiVerse simulation output from one deterministic child over one simulated night. The model has no discrete apneas or hypopneas, so it cannot reproduce the REM respiratory disturbance index Steier measured. In patients, diaphragm effort rises further in REM; in the model it does not. The model also has no basal atelectasis and no mask leak.


## References

1. Steier J, Jolley CJ, Seymour J, Kaul S, Luo YM, et al. Sleep-disordered breathing in unilateral diaphragm paralysis or severe weakness. *Eur Respir J*. 2008;32(6):1479–1487. doi:10.1183/09031936.00018808
2. Khan A, Morgenthaler TI, Ramar K. Sleep disordered breathing in isolated unilateral and bilateral diaphragmatic dysfunction. *J Clin Sleep Med*. 2014;10(5):509–515. doi:10.5664/jcsm.3698
