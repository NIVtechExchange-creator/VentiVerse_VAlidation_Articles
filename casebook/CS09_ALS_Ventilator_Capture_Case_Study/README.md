# The Ventilator Takes Over in ALS

### 42-year-old, 60 kg female


## The patient

The patient is 42, 162 cm and 60 kg, with limb-onset ALS. She has used home NIV for seven months: S/T IPAP 9, EPAP 4, backup rate 16/min, Ti 1.0 s, full-face mask, 24 hours a day. She feels well. Her only complaint is paraesthesiae in her hands and around her mouth.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The problem is in the device download, not in the patient's story. Her spontaneous cycles have fallen from 63% at month 4 to 22% at month 7, her median rate is 16/min, exactly the backup rate, and her minute ventilation has risen to 6.9 L/min. García and colleagues reported this patient: the ventilator had taken over her breathing, and her blood gas on NIV showed pH 7.58 with a PaCO₂ of 19.8 mmHg [1].

The case asks that the patient triggers more than 60% of breaths again, with a pH below 7.48.

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

On the settings as found, backup 16 with a pressure support of 5, the simulated patient triggered 16% of breaths at a rate of 16/min, almost exactly the device's 22% spontaneous cycles, with an inspiratory effort of 6% of maximum. The ventilator was doing the breathing.

### Attempt A: she is over-ventilated, so lower the pressure

The first reflex on seeing a low CO₂ is to take pressure away: PS down from 5 to 3, backup left at 16. Triggering did improve, to 59%, because the smaller breaths left a little more CO₂ behind, but the rate stayed at 16.5/min and PaCO₂ only moved to 45.4 mmHg. Lowering the pressure support treats the size of each machine breath, not the fact that the machine is choosing when they happen.

### Attempt B: lower the backup rate by two

The cautious step is backup 16 to 14. Triggering rose only to 40%: still a minority of breaths. A backup rate of 14 is still at or above her own rate, so the machine keeps arriving first.

### Attempt C: the published change, backup 10

García and colleagues lowered the backup rate from 16 to 10, and the patient's PaCO₂ returned to 35 mmHg [1]. In the simulation, backup 10 restored triggering to 100%: she set a rate of 12.3/min, her tidal volume rose to 470 mL because she was now adding her own effort (26% of maximum) to the pressure support, and PaCO₂ settled at 40.9 mmHg with pH 7.38. The ventilator had gone back to assisting her.

### Attempt D: backup 10 with less pressure as well

Lowering the pressure support to 4 at the same time changed almost nothing: 100% triggered, PaCO₂ 41.8 mmHg. Once she is setting her own rate, 1 cmH₂O of pressure support is not the variable that matters.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at As found: S/T 9/4, backup 16 and at Attempt C: S/T 9/4, backup 10: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Run | Setting | Triggered (%) | RR (/min) | VT (mL) | Effort (% max) | PaCO₂ (mmHg) | pH |
|---|---|---|---|---|---|---|---|
| As found | S/T 9/4, backup 16 | 16 | 16.1 | 340 | 6 | 44.3 | 7.35 |
| A | S/T 7/4, backup 16 | 59 | 16.5 | 362 | 24 | 45.4 | 7.34 |
| B | S/T 9/4, backup 14 | 40 | 14.2 | 393 | 14 | 43.1 | 7.36 |
| C | S/T 9/4, backup 10 | 100 | 12.3 | 470 | 26 | 40.9 | 7.38 |
| D | S/T 8/4, backup 10 | 100 | 12.6 | 454 | 29 | 41.8 | 7.37 |


### Overnight

A six-hour night on the settings as found showed the same pattern through sleep: 21% of breaths triggered in N1, 28% in N2, 46% in N3 and 72% in REM, with PaCO₂ rising from 45.8 to 51.8 mmHg across the stages. On backup 10 she triggered 98–100% of breaths in every stage at a rate of 12 to 15/min, with sleep PaCO₂ between 43 and 49 mmHg.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. As found = S/T 9/4, backup 16; A = S/T 7/4, backup 16; B = S/T 9/4, backup 14; C = S/T 9/4, backup 10; D = S/T 8/4, backup 10. VentiVerse simulation output.*

## How this compares with real patients

The simulation reproduces the central event of the published case: at the same settings the device, not the patient, sets the rate, and lowering the backup rate below her own rate gives her breathing back. The simulated spontaneous fraction on backup 16 (16%) is close to the device-reported 22%, and after the change both the published patient and the model trigger essentially every breath, with PaCO₂ of 35 mmHg published and 40.9 simulated.

The model does not reproduce her alkalosis. Her published gas was pH 7.58 with a PaCO₂ of 19.8 mmHg; the simulated patient on the same settings sat at 44.3 mmHg. In the model, capture by the backup rate alone does not over-ventilate her. García and colleagues attribute the hypocapnia to a change in her own breathing pattern combined with cycling settings that prolonged the controlled breaths [1], and the model does not represent that change. Her strength was not reported, and the simulation assumes a maximal inspiratory pressure of 35% predicted, the value at which the model's own rate falls below the backup rate; at the weaker value assumed in Chapter 28 the simulated patient breathes faster than the backup and is never captured. Both the strength and the starting bicarbonate (24 mmol/L, before renal compensation) are assumptions of the simulation and not published data.

## Ventilation strategy: key takeaways

- Read the download. A well patient can be fully ventilator-dependent on paper.
- Falling spontaneous cycles with a median rate equal to the backup rate means capture.
- The fix is the backup rate, not the pressure. Lowering PS at an unchanged backup rate left her still mostly captured.
- Lower the backup rate below the patient's own rate; 2 breaths is often not enough.
- Check triggering again in every stage of sleep, where drive is lowest.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run, with a 6-hour night. Her strength, body size and starting bicarbonate are assumptions. The model does not reproduce the severe hypocapnia of the published report, and its inspiratory timing is not the device's Ti min/Ti max window.

## References

1. García MM, Díaz JM, Antón A. Late respiratory alkalosis during home mechanical ventilation in amyotrophic lateral sclerosis. *Respiratory Medicine Case Reports*. 2023;42:101828.
