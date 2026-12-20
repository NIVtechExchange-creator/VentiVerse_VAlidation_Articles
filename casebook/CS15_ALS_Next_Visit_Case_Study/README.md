# Planning for the Next Visit in ALS

### 59-year-old, 75 kg male


## The patient

The patient is 59 and has limb-onset ALS, 23 months from his first symptoms. He has orthopnea and morning headaches. On room air his blood gas is pH 7.35, PaCO₂ 49 mmHg, bicarbonate 27. His model FVC is about 40% predicted. He will not be seen again for six months.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The question is not which setting works tonight but which setting will still work at month 29. In VentiVerse, the months-since-onset control moves the limb-onset patient along a published average decline: vital capacity falls by about 2.7% predicted per month in large ALS trial cohorts [1], and the model lowers inspiratory and expiratory strength and lung and chest-wall compliance with it. Between month 23 and month 29 the model's maximal inspiratory muscle pressure falls from 21 to 13 cmH₂O. The case asks for a sleep PaCO₂ below 55 mmHg and less than 5% of sleep below 90% saturation at month 29.

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night at month 29 in VentiVerse: 1 hour awake, then 5 hours asleep.*

## What happened

### Attempt A: it works today

S/T 9/5 with backup 12 is a comfortable starting prescription, and the plan is to review it in six months. Run six months forward, it failed. Awake at month 29 he was still at 49.9 mmHg, but he was breathing at 23/min with an inspiratory effort of 65% of his maximum. Asleep, tidal volume fell to 299 mL at 26/min, sleep PaCO₂ was 58.7 mmHg (66.0 in REM), and 30% of sleep was below 90% saturation. A prescription chosen on a good day in clinic is a prescription for the patient he is today.

### Attempt B: allow for the decline with a fixed pressure

S/T 11/5 adds 2 cmH₂O to allow for weakening. At month 29 it met both goals: sleep PaCO₂ 52.7 mmHg (REM 56.0) with no time below 90%. The margin was thin. He triggered 98% of breaths asleep at an effort of 50% of maximum, and REM was already above the 55 mmHg goal.

### Attempt C: plenty in reserve

The opposite instinct is to give him so much that decline cannot catch up: S/T 15/5 with a backup of 14. At month 29 the ventilator delivered every breath at 14/min with tidal volumes near 600 mL, his effort fell to zero, and sleep PaCO₂ fell to 30.9 mmHg with pH 7.60. This is the late respiratory alkalosis of Case 9, prescribed in advance.

### Attempt D: a volume target

VAPS with a 450 mL target, pressure support allowed between 4 and 15 cmH₂O, EPAP 5 and backup 12, met both goals: sleep PaCO₂ 51.5 mmHg (REM 52.1), no time below 90%. The device delivered 4 to 9 cmH₂O as his breathing changed through the night, he triggered 70% of breaths awake, and his sleeping effort was 18% of maximum instead of 50% on fixed PS 6. Because the pressure is set by the target rather than by the clinician, it will keep rising as he weakens further.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 9/5, backup 12 and at Attempt D: AVAPS 450 mL, EPAP 5, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Six-hour nights at month 29. Awake values are the last 30 minutes of the awake hour; sleep values are the mean of all sleep.

| Run | Setting | Awake PaCO₂ | Awake triggered (%) | Sleep VT (mL) | Sleep RR | Sleep effort (% max) | Sleep PaCO₂ | REM PaCO₂ | T90 (%) | pH asleep |
|---|---|---|---|---|---|---|---|---|---|---|
| A | S/T 9/5, backup 12 | 49.9 | 100 | 299 | 25.8 | 78 | 58.7 | 66.0 | 29.6 | 7.33 |
| B | S/T 11/5, backup 12 | 48.9 | 71 | 384 | 16.3 | 50 | 52.7 | 56.0 | 0.0 | 7.37 |
| C | S/T 15/5, backup 14 | 29.6 | 0 | 589 | 14.0 | 0 | 30.9 | 32.5 | 0.0 | 7.60 |
| D | VAPS 450 mL, PS 4–15 | 48.4 | 70 | 451 | 12.4 | 18 | 51.5 | 52.1 | 0.0 | 7.38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 9/5, backup 12; B = S/T 11/5, backup 12; C = S/T 15/5, backup 14; D = AVAPS 450 mL, EPAP 5, backup 12. VentiVerse simulation output.*

## How this compares with real patients

The decline built into the month control is a population average [1], and individual patients vary widely around it; this case tests a prescription against the average patient six months later, not against he Chapter 28 describes the progression model and the 8-hour nights along the months-since-onset curve.

## Ventilation strategy: key takeaways

- In a progressive disease, test the prescription against the patient at the next visit.
- A fixed pressure that is right today under-ventilates REM six months later.
- Too much reserve converts a weakening patient into a captured, alkalotic one.
- A volume target follows the decline; check its pressure range and backup rate.

## Limitations

The results are VentiVerse simulation output from one deterministic patient on a population-average decline, over a 6-hour night per setting. Bulbar weakness, mask leak and secretions were not modeled.

## References

1. Andrews JA, Meng L, Kulke SF, Rudnicki SA, Wolff AA, Bozik ME, Malik FI, Shefner JM. Association between decline in slow vital capacity and respiratory insufficiency, use of assisted ventilation, tracheostomy, or death in patients with amyotrophic lateral sclerosis. *JAMA Neurology*. 2018;75(1):58–64. doi:10.1001/jamaneurol.2017.3339
