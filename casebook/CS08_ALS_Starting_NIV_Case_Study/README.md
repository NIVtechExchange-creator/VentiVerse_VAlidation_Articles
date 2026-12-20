# Starting NIV in Early Limb-Onset ALS

### 62-year-old, 77 kg male


## The patient

The patient is 62, 175 cm and 77 kg, with spinal-onset ALS. He sleeps badly and wakes with headaches. He has mild emphysema without COPD. Sitting up on room air his blood gas is near normal, pH 7.36 and PaCO₂ 49 mmHg with a bicarbonate of 27, but he desaturates and breathes paradoxically when he lies flat.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Sanna and colleagues started this patient on S/T IPAP 8, EPAP 4, backup 15, with an oro-nasal mask, and reported a tidal volume of 500 mL at 14/min with SpO₂ 96% [1]. His strength was not reported; the simulation assumes a maximal inspiratory pressure of 50% and an expiratory pressure of 60% of predicted. The case asks for a sleep PaCO₂ between 38 and 56 mmHg, less than 5% of sleep below 90% saturation, and a patient who still triggers more than 20% of breaths.

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse: 1 hour awake, then 5 hours asleep, supine.*

## What happened

### Attempt A: rest the muscles completely

The first clinician wants to "rest" the failing muscles and starts S/T 14/4 with a backup of 16. His lungs are nearly normal, so 10 cmH₂O of pressure support produced tidal volumes of 852 mL awake and 687 mL asleep. The ventilator delivered every breath at 16/min, his effort fell to zero, and PaCO₂ fell to 19.7 mmHg awake (pH 7.74) and 21.9 mmHg asleep. This is the late alkalosis of Case 9, produced on the first night.

### Attempt B: minimal pressure and oxygen for the desaturation

The next clinician treats the supine desaturation as the problem: S/T 6/4 with backup 12 and oxygen at FiO₂ 0.30. Saturation was excellent all night, 98% asleep. Pressure support of 2 cmH₂O did not ventilate him: sleep PaCO₂ was 59.2 mmHg, 64.8 in REM. The oxygen hid the hypoventilation rather than treating it.

### Attempt C: the published starting setting

S/T 8/4 with backup 15 met the criteria. Awake, he triggered 26% of breaths with PaCO₂ 47.6 mmHg and tidal volume 435 mL. Asleep, PaCO₂ was 53.1 mmHg (REM 56.6), mean SaO₂ 93.8%, and only 0.2% of sleep below 90%. The REM value sat at the edge of the target.

### Attempt D: two more cmH₂O and a lower backup

To bring REM down, PS was raised to 6 and the backup lowered to 12 so he would keep triggering. He triggered 74% of breaths awake and 51% asleep, with sleep PaCO₂ 48.8 mmHg (REM 51.2) and no time below 90%.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 14/4, backup 16 and at Attempt C: S/T 8/4, backup 15: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Six-hour nights, supine. Awake values are the last 30 minutes of the awake hour; sleep values are the mean of all sleep.

| Run | Setting | Awake PaCO₂ | Awake triggered (%) | Sleep VT (mL) | Sleep PaCO₂ | REM PaCO₂ | Sleep SaO₂ (%) | Sleep triggered (%) |
|---|---|---|---|---|---|---|---|---|
| A | S/T 14/4, backup 16 | 19.7 | 0 | 687 | 21.9 | 24.4 | 99.1 | 0 |
| B | S/T 6/4, backup 12, FiO₂ 0.30 | 55.1 | 90 | 387 | 59.2 | 64.8 | 98.1 | 74 |
| C | S/T 8/4, backup 15 | 47.6 | 26 | 390 | 53.1 | 56.6 | 93.8 | 55 |
| D | S/T 10/4, backup 12 | 43.5 | 74 | 464 | 48.8 | 51.2 | 95.3 | 51 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 14/4, backup 16; B = S/T 6/4, FiO₂ 0.30, backup 12; C = S/T 8/4, backup 15; D = S/T 10/4, backup 12. VentiVerse simulation output.*

## How this compares with real patients

At the published setting the simulated awake tidal volume was 435 mL, below the 500 mL reported by Sanna and colleagues [1], and the simulated awake rate (15.2/min) was close to their 14/min. In ALS the lungs are nearly normal, so each cmH₂O of pressure support adds roughly the respiratory-system compliance in tidal volume; attempt A shows how quickly a generous pressure support captures a patient who is still strong enough to breathe. Chapter 28 describes the ALS presets and the assumed strength.

## Ventilation strategy: key takeaways

- In early ALS the lungs are compliant: small pressure supports give large breaths.
- Start low and set the backup rate below his sleeping rate so he keeps triggering.
- Oxygen fixes the oximeter, not the CO₂.
- Check REM, where the PaCO₂ is highest, before calling a setting adequate.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a 6-hour night per setting. His strength is assumed. Mask leak, upper-airway obstruction and bulbar weakness were not modeled.

## References

1. Sanna C, Sanna M, Borghero G, Redolfi S. Noninvasive ventilation in patients with amyotrophic lateral sclerosis: is home sleep apnea testing a useful tool for initiating noninvasive ventilation?. *Multidisciplinary Respiratory Medicine*. 2026;21:1088. doi:10.5826/mrm.2026.1088
