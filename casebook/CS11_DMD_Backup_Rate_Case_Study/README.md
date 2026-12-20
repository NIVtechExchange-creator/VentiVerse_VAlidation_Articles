# Duchenne Muscular Dystrophy and the Backup Rate

### 25-year-old, 45 kg male


## The patient

The patient is 25, 160 cm tall and 45 kg, and has Duchenne muscular dystrophy. His maximal inspiratory pressure is about 20% of predicted and his expiratory pressure about 10%. For several months he has woken with headaches. In clinic his awake PaCO₂ is 55 mmHg with a bicarbonate of 32, and his sleep study shows deep desaturations in REM sleep, the pattern Smith et al. described in Duchenne patients as weakness progresses [1].

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

He is to start nocturnal bilevel S/T NIV. The skill is the backup rate. Set it too low and the machine adds nothing when his drive falls in REM sleep; set it above his own rate and the machine breathes for him, which over-ventilates him and takes away the breaths he still controls. The case asks for a lower PaCO₂ with at least 20% of breaths still triggered by the patient.

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as an 8-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: guarantee every breath

The resident reasons that a man with 20% of normal muscle strength should not have to trigger anything. He sets IPAP 12, EPAP 4 and a backup rate of 14/min, above his own rate.

The machine took over. Awake, only 1% of breaths were triggered by the patient, and in sleep none were. PaCO₂ fell from 55 to 44 mmHg awake and to 36.7 mmHg asleep, an over-correction in a man whose kidneys hold a bicarbonate of 32. Fanfulla et al. found that in neuromuscular patients the ventilator settings strongly change sleep quality and patient effort, and that settings titrated to measured inspiratory effort improved sleep compared with settings chosen clinically [2].

### Attempt B: start low and use oxygen for the dips

The next clinician goes the other way: IPAP 6 for comfort, a backup of 10, and oxygen at FiO₂ 0.28 to stop the REM desaturations on the sleep study.

The oximeter looked good all night: mean SaO₂ 97.6% in sleep, nadir 95.1%, no time below 90%. The PaCO₂ did not. With 2 cmH₂O of pressure support, it averaged 62 mmHg in sleep and peaked at 76 mmHg, well above his awake clinic value of 56. Effort was 53% of his maximum. The oxygen hid the hypoventilation that the desaturations had been showing.

### Attempt C: moderate support, backup below his own rate

The published approach in the case uses IPAP 10, EPAP 4 and a backup of 8/min. Awake, PaCO₂ was 52.1 mmHg with 87% of breaths triggered by the patient. In sleep, PaCO₂ averaged 54.7 mmHg and peaked at 60.4, SaO₂ averaged 94.3% with a nadir of 91.6%, and there was no time below 90%. That met both goals of the case.

### Attempt D: backup 10

Raising the backup rate to 10 made little difference to the gases (awake 52.2, sleep 55.4 mmHg) but cut the triggered breaths awake from 87% to 54%. The backup rate is the setting that decides how much of the breathing he keeps, and in this patient there is a narrow margin between 8 and the rate that takes over every breath.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 12/4, backup 14 and at Attempt C: S/T 10/4, backup 8: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 8-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 7 hours. "Triggered" is the percentage of breaths started by the patient.

| Run | IPAP/EPAP, backup, FiO₂ | Awake PaCO₂ (mmHg) | Awake triggered (%) | Sleep PaCO₂ mean / peak (mmHg) | Sleep triggered (%) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep effort (% max) |
|---|---|---|---|---|---|---|---|---|
| A | 12/4, 14, 0.21 | 44.3 | 1 | 36.7 / 41.1 | 0 | 98.3 / 97.7 | 0 | 0 |
| B | 6/4, 10, 0.28 | 54.8 | 100 | 62.0 / 76.2 | 100 | 97.6 / 95.1 | 0 | 53 |
| C | 10/4, 8, 0.21 | 52.1 | 87 | 54.7 / 60.4 | 96 | 94.3 / 91.6 | 0 | 36 |
| D | 10/4, 10, 0.21 | 52.2 | 54 | 55.4 / 60.9 | 86 | 94.0 / 91.4 | 0 | 30 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 12/4, backup 14; B = S/T 6/4, FiO₂ 0.28, backup 10; C = S/T 10/4, backup 8; D = S/T 10/4, backup 10. VentiVerse simulation output.*

## How this compares with real patients

In untreated Duchenne patients, Smith et al. found that the deepest desaturations occur in REM sleep and track the loss of respiratory muscle strength [1]. The simulated patient without support shows the same: the case opens with REM desaturation. The simulated response to NIV, a fall in sleep PaCO₂ and no time below 90% at IPAP 10/EPAP 4, is the response the case and Chapter 29 calibrate against. Fanfulla et al. showed that changing ventilator settings in neuromuscular patients changes both sleep and inspiratory effort [2]; in the simulation, the backup rate alone moved the triggered fraction from 87% to 1% with small changes in PaCO₂.

## Ventilation strategy: key takeaways

- In neuromuscular hypoventilation the backup rate decides who breathes. Set it below the patient's own rate unless the plan is full control.
- A backup above the patient's rate can over-ventilate a patient whose bicarbonate is adapted to hypercapnia.
- Oxygen corrects the oximeter, not the ventilation. Treat REM desaturation with pressure support first, and measure CO₂ when oxygen is added.
- Judge the night on CO₂ as well as saturation: a sleep peak PaCO₂ tells more than the mean SpO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Mask leak, arousals, sleep fragmentation and the long-term reset of the respiratory controller as bicarbonate falls were not modeled. The case cites Fanfulla 1998 and Beck 2006 as further sources; this article cites only the references verified for it.

## References

1. Smith PEM, Calverley PMA, Edwards RHT. Hypoxemia during sleep in Duchenne muscular dystrophy. *American Review of Respiratory Disease*. 1988;137(4):884–888.
2. Fanfulla F, Delmastro M, Berardinelli A, Lupo ND, Nava S. Effects of different ventilator settings on sleep and inspiratory effort in patients with neuromuscular disease. *American Journal of Respiratory and Critical Care Medicine*. 2005;172(5):619–624. doi:10.1164/rccm.200406-694OC
