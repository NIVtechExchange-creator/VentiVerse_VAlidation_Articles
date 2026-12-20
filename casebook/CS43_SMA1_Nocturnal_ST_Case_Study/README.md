# Titrating Nocturnal S/T in SMA Type 1

### 9-month-old, 7 kg male


## The patient

The infant is 9 months old, weighs 7 kg and has SMA type 1. He has never sat. His chest is bell-shaped and he breathes paradoxically, with the diaphragm doing almost all the work. He sleeps on nasal S/T with IPAP 10, EPAP 4, a backup rate of 30 and Ti 0.6 s. His parents report frequent waking and low saturations. The case asks for a pressure support that keeps his sleep PaCO₂ between 35 and 50 mmHg without over-ventilating his.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 30 models SMA type 1 as severe intercostal weakness with a relatively spared diaphragm, a compliant chest wall and very small breaths. His triggering uses SyncTrak, whose threshold scales with his recent delivered tidal volume.

## The disease

Spinal muscular atrophy (SMA) is an autosomal recessive loss of the anterior horn cells of the spinal cord and the motor nuclei of the lower brainstem, caused almost always by loss of SMN1. The number of SMN2 copies is the main modifier of severity. Sensation, cognition and the lungs themselves are spared. The respiratory problem is weakness.

The weakness has a pattern. Intercostal and accessory muscles are weaker than the diaphragm, which is relatively spared. In an infant the chest wall is compliant, and with weak intercostals it is pulled inward as the diaphragm descends. Every type is worse asleep than awake and worst in REM sleep.

*From Chapter 30 (Spinal Muscular Atrophy Types 0–4).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On his home settings the simulated night was failing. Asleep he averaged PaCO₂ 54.2 mmHg, above the goal, with peaks of 68.7 in REM. His SaO₂ averaged 93.0% but fell to 82.4%. He breathed 39 mL at 60/min.

### Attempt A: oxygen for the low saturations

His parents' complaint was the oximeter alarm, so 30% oxygen was bled into the circuit. His saturation alarms stopped: sleep SaO₂ was 98.4% with a lowest value of 96.9%. His sleep PaCO₂ rose from 54.2 to 55.1 mmHg, with peaks of 69.0. The alarm that had been warning about his breathing was silenced.

### Attempt B: CPAP because he snores

A night nurse noted noisy breathing and wondered about upper airway obstruction, so the next night was CPAP 6 alone. Without inspiratory support, his breaths shrank to 29 mL and his rate rose to 67/min. His sleep PaCO₂ averaged 67.8 mmHg and his pH fell to 7.02. He spent 96% of the night below 90% and slept less than 1 hour of 5; the rest was spent awake after arousals. His problem is weak muscles, not a closing airway.

### Attempt C: S/T 12/4, backup 30

Back on S/T, the pressure support was raised by 2 cmH₂O to 8. His rate fell to 55/min and his sleep PaCO₂ to 50.9 mmHg, still just above the goal, with REM peaks of 64.1. His SaO₂ was 94.4%.

### Final: S/T 13/4, backup 30

One more cmH₂O of pressure support, to 9, brought his rate down to 50/min and his sleep PaCO₂ to 47.3 mmHg, within the goal. His SaO₂ averaged 95.6% and did not fall below 90%. Awake he was at 41.9 mmHg, and he still triggered 99% of his breaths.

### Check: S/T 14/4

To see whether more support would help, the pressure support was raised to 10. His breaths grew to 44 mL, his rate fell to 35/min and his sleep PaCO₂ to 44.1 mmHg. Awake it was 40.9 mmHg, still not over-ventilated. The backup rate started to take over: it delivered about a quarter of his breaths. Both 13/4 and 14/4 meet the goal; 13/4 does it with less pressure and leaves his own triggering intact.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: S/T 10/4 and at Final: S/T 13/4: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the sleep period of each night. Rate, VT and pH are means from the second hour to the end.

| Setting | Sleep PaCO₂ (mmHg) | Peak PaCO₂ | Sleep SaO₂ (%) | Time < 90% (%) | VT (mL) | Rate (/min) | pH |
|---|---|---|---|---|---|---|---|
| Found: S/T 10/4 | 54.2 | 68.7 | 93.0 | 13 | 39 | 60 | 7.31 |
| A: S/T 10/4, FiO₂ 0.30 | 55.1 | 69.0 | 98.4 | 0 | 38 | 59 | 7.30 |
| B: CPAP 6 | 67.8 | 77.1 | 82.5 | 96 | 29 | 67 | 7.02 |
| C: S/T 12/4 | 50.9 | 64.1 | 94.4 | 1 | 38 | 55 | 7.32 |
| Final: S/T 13/4 | 47.3 | 59.7 | 95.6 | 0 | 36 | 50 | 7.36 |
| Check: S/T 14/4 | 44.1 | 48.4 | 96.5 | 0 | 44 | 35 | 7.38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = S/T 10/4; A = S/T 10/4, FiO₂ 0.30; B = CPAP 6; C = S/T 12/4; Final = S/T 13/4; Check = S/T 14/4. VentiVerse simulation output.*

## How this compares with real patients

Petrone et al. studied nine children with SMA types 1 and 2, median age 7 months [1]. At baseline their mean sleep tcPCO₂ was 46 mmHg (range 37–60). NIV significantly lowered sleep tcPCO₂ and the oxygen desaturation index, and improved thoracoabdominal coordination. In five of them the improvement in coordination needed a high-span bilevel. The model's untreated-to-treated change, from REM peaks in the 60s to a sleep mean in the 40s, falls within the range Petrone reported.

Chatwin et al. described 13 children with SMA type 1 managed with goal-directed NIV and mechanical insufflation–exsufflation [2]. NIV was started for nocturnal hypoventilation, CPAP dependency, extubation and decompensation, and was essential for discharge home in the 7 children who were ventilator dependent. Like this case, the indications were defined by ventilation, not by the saturation.

## Ventilation strategy: key takeaways

- In SMA type 1 the low saturation is a sign of hypoventilation; oxygen hides it.
- CPAP alone does not ventilate weak muscles and can make the night worse.
- Small changes in pressure support make large changes in a 7 kg infant.
- Use the least pressure that meets the CO₂ goal and leaves his own triggering intact.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. SyncTrak in VentiVerse is a simplified volume-scaled trigger, not the proprietary algorithm. Secretions, cough, airway clearance and feeding were not modeled; in SMA type 1 they decide most admissions. The model's sleep stages follow a fixed pattern each night.


## References

1. Petrone A, Pavone M, Testa MB, Petreschi F, Bertini E, Cutrera R. Noninvasive ventilation in children with spinal muscular atrophy types 1 and 2. *American Journal of Physical Medicine \& Rehabilitation*. 2007;86(3):216–221. doi:10.1097/PHM.0b013e31802ef774
2. Chatwin M, Bush A, Simonds AK. Outcome of goal-directed non-invasive ventilation and mechanical insufflation/exsufflation in spinal muscular atrophy type I. *Archives of Disease in Childhood*. 2011;96(5):426–432. doi:10.1136/adc.2009.177832
