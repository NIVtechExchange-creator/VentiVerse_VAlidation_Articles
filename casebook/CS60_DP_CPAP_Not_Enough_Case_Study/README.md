# CPAP Was Not Enough in Diaphragm Paralysis

### 8-year-old, 26 kg male


## The patient

The 8-year-old with left hemidiaphragm paralysis from Cases 58 and 59 spent a night on nasal CPAP 5. His REM PaCO₂ stayed at 49 mmHg, the same as on room air. The team must change his support so that his sleeping PaCO₂ is below 44 mmHg with a mean SaO₂ above 95%.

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

On CPAP 5 the simulated child's sleep PaCO₂ averaged 45.6 mmHg and reached 48.7 in REM. His mean sleep SaO₂ was 94.6%, below 95% for 66% of his sleep.

### Attempt A: more CPAP

CPAP 8 gave a sleep PaCO₂ of 45.9 mmHg and a REM PaCO₂ of 48.8. His SaO₂ was below 95% for 85% of his sleep, more than on CPAP 5.

### Attempt B: oxygen into the CPAP

Oxygen at FiO₂ 0.28 was added to CPAP 5 for the dips. His mean SaO₂ rose to 97.7%, and his REM PaCO₂ rose to 50.5 mmHg.

### Attempt C: bilevel at the CPAP level

S/T 10/5 kept the EPAP at his CPAP level and added 5 cmH₂O of support. His sleep PaCO₂ fell to 43.0 mmHg with a mean SaO₂ of 95.2%, meeting both goals by less than 1 unit. His REM PaCO₂ was still 45.3.

### Final: S/T 12/4, backup 18

A pressure support of 8 lowered his sleep PaCO₂ to 42.3 mmHg and his REM PaCO₂ to 43.5, with a mean SaO₂ of 95.4%. His NREM breaths grew from 153 to 171 mL. A check at S/T 14/4 lowered his REM PaCO₂ only to 42.2, while the backup delivered 91% of his breaths and his effort fell to 1% of maximum: the machine had taken over his breathing.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: CPAP 5 and at Final: S/T 12/4, backup 18: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the 5 hours of sleep in each run.

| Setting | Sleep PaCO₂ (mmHg) | N3 PaCO₂ | REM PaCO₂ | Mean sleep SaO₂ (%) | Sleep < 95% (%) | NREM VT (mL) | Machine breaths (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|---|
| Found: CPAP 5 | 45.6 | 45.7 | 48.7 | 94.6 | 66 | 153 | 0 | 30 |
| A: CPAP 8 | 45.9 | 45.9 | 48.8 | 94.3 | 85 | 154 | 0 | 30 |
| B: CPAP 5, FiO₂ 0.28 | 46.0 | 47.0 | 50.5 | 97.7 | 0 | 156 | 0 | 31 |
| C: S/T 10/5, backup 18 | 43.0 | 43.3 | 45.3 | 95.2 | 21 | 171 | 14 | 20 |
| Final: S/T 12/4, backup 18 | 42.3 | 42.3 | 43.5 | 95.4 | 20 | 171 | 47 | 11 |
| Check: S/T 14/4, backup 18 | 41.4 | 41.8 | 42.2 | 95.6 | 1 | 176 | 91 | 1 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 5; A = CPAP 8; B = CPAP 5, FiO₂ 0.28; C = S/T 10/5, backup 18; Final = S/T 12/4, backup 18; Check = S/T 14/4, backup 18. VentiVerse simulation output.*

## How this compares with real patients

In the series of Khan and colleagues, CPAP was sufficient in 37.9% of patients with diaphragmatic dysfunction and sleep-disordered breathing; the rest needed bilevel ventilation [1]. In the model, CPAP did nothing, because the simulated child has no upper-airway obstruction; his problem is a weak pump.

Steier and colleagues studied sleep in patients with unilateral diaphragm paralysis or severe weakness [2]. Their diaphragm activity was 1.72 times that of controls in NREM sleep and 3.23 times in REM, and sleep-disordered breathing was concentrated in REM. The simulated child's CO₂ also rose most in REM, but his effort did not rise further in REM as it did in patients.

## Ventilation strategy: key takeaways

- CPAP treats upper-airway obstruction; it does not strengthen a weak pump.
- Oxygen added to CPAP hides the CO₂.
- Pressure support lowers REM CO₂; more than needed takes over the child's breathing.

## Limitations

The results are VentiVerse simulation output from one deterministic child over one simulated night. The model has no discrete apneas or hypopneas, so it cannot reproduce the REM respiratory disturbance index Steier measured. In patients, diaphragm effort rises further in REM; in the model it does not. The model also has no basal atelectasis and no mask leak.


## References

1. Khan A, Morgenthaler TI, Ramar K. Sleep disordered breathing in isolated unilateral and bilateral diaphragmatic dysfunction. *J Clin Sleep Med*. 2014;10(5):509–515. doi:10.5664/jcsm.3698
2. Steier J, Jolley CJ, Seymour J, Kaul S, Luo YM, et al. Sleep-disordered breathing in unilateral diaphragm paralysis or severe weakness. *Eur Respir J*. 2008;32(6):1479–1487. doi:10.1183/09031936.00018808
