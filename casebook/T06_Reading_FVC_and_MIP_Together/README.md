# Reading Vital Capacity and Inspiratory Pressure Together in Respiratory-Onset ALS

### 72-year-old, 60 kg male

## The patient

A 72-year-old man with respiratory-onset ALS and bilateral phrenic nerve palsy has a vital capacity of 41% of predicted with an FEV₁ of 81%, and a room-air blood gas showing PaCO₂ 54.4 and PaO₂ 75.8 mmHg. His inspiratory pressure was never measured. That single missing measurement leaves two very different patients consistent with the same chart, and the model can be used to find out which one he is.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

Vital capacity is set by the balance between what the inspiratory muscles can generate and the recoil of the lungs and chest wall. The same low vital capacity can therefore come from severe weakness with normal lungs, or from moderate weakness with lungs that have become less distensible from years of shallow breathing without sighs.

## The two interpretations

![Settings](fig_settings.png)

*Figure 2. The two readings of the same vital capacity, each run for 2 hours on room air with no support.*

## What happened

### Interpretation A: moderate weakness with stiffer lungs

With inspiratory pressure at 30% of predicted and lung distensibility reduced until the model's vital capacity equals the measured 41%, the patient is stable: a rate of 15/min, a tidal volume of 362 mL, an effort of 40% of capacity, and a PaCO₂ holding at 44.3 mmHg for the whole run. He can stay like this between clinic visits, which is what the published patient did.

### Interpretation B: severe weakness with normal lungs

To reach the same vital capacity by weakness alone, inspiratory pressure has to fall to about 9% of predicted. The model then never settles. Tidal volume collapses toward the dead space at 222 mL, the rate climbs to 32/min, the requested muscle pressure reaches 183% of what the muscles can produce, fatigue accumulates, and PaCO₂ rises steadily: 44.6 mmHg in the first five minutes, 47.7 at 30 minutes, 51.7 at 90 minutes and 53.2 mmHg at 2 hours, still rising. This is a patient on the way to intubation, not a patient attending a clinic.

### Why the comparison matters

Interpretation B passes through the published PaCO₂ of 54.4 mmHg on its way up, so a single blood gas cannot separate the two. The breathing pattern can: the published patient was stable, which only interpretation A reproduces. Read the other way, a patient whose vital capacity is 41% of predicted and who is stable cannot have inspiratory muscles at 9% of predicted.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on both interpretations: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each is applied. VentiVerse simulation output.*

**A note on the numbers.** Interpretation A holds a PaCO₂ of 44.3 mmHg, about 11 mmHg below this patient's published 54.4. Part of the gap is his obstruction: his FEV₁ of 81% with air trapping means some of his low vital capacity is not weakness at all, so an inspiratory pressure fixed at 30% of predicted understates how much of the picture is mechanical. The model is therefore being used here to compare two readings of the same chart, not to reproduce the published gas to the mmHg.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Interpretation B has not reached a steady state; its PaCO₂ is still rising when the run ends. Effort is the pressure requested as a percentage of what the muscles can produce. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| A: weakness 30% + stiffer lungs | 96.3 | 90 | 44.3 | 7.35 | 15 | 362 | 40 | 0 |
| B: weakness alone (9%) | 93.4 | 80 | 53.2 | 7.27 | 32 | 222 | 183 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. The wide spread in interpretation B is the drift of a patient who is decompensating, not breath-to-breath variability. VentiVerse simulation output.*

## How this compares with real patients

That vital capacity in neuromuscular weakness is lower than muscle strength alone predicts is a measured finding: both lung and chest-wall compliance fall in these patients, so the pressure–volume curve is shifted as well as the pressure reduced [1,2]. The clinical consequence is the one this case demonstrates. Published series report inspiratory pressure falling before vital capacity in ALS [3], so a patient with a vital capacity of 41% and no inspiratory pressure measurement has an unknown, and often a worse, degree of weakness than the spirometry suggests. Measuring maximal inspiratory pressure, or sniff nasal pressure where the bulbar muscles are weak, resolves it in one visit.

## Ventilation strategy: key takeaways

- **Vital capacity alone cannot be interpreted.** The same 41% arose here from two combinations with completely different courses.
- **Measure inspiratory pressure, or sniff nasal pressure.** It is the measurement that separates them, and it is cheap.
- **Use the breathing pattern as the tie-breaker.** Stability at a rate of 15 fits moderate weakness; a rate above 30 with a tidal volume near the dead space fits severe weakness and predicts decompensation.
- **Obstruction can imitate weakness.** Air trapping lowers vital capacity without any loss of strength, so interpret spirometry with lung volumes.
- **Repeat the measurements, do not average them.** A single gas on the way up looks identical to a stable one.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Interpretation B does not reach a steady state within the 2-hour run, so its table row describes a trajectory. The model's interpretation A sits about 11 mmHg below the published PaCO₂, partly because the patient's coexisting obstruction is represented only through its effect on resistance and trapping.

## References

1. Gibson GJ, Pride NB, Newsom Davis J, Loh LC. Pulmonary mechanics in patients with respiratory muscle weakness. *Am Rev Respir Dis*. 1977;115(3):389–395. doi:10.1164/arrd.1977.115.3.389
2. De Troyer A, Borenstein S, Cordier R. Analysis of lung volume restriction in patients with respiratory muscle weakness. *Thorax*. 1980;35(8):603–610. doi:10.1136/thx.35.8.603
3. Lyall RA, Donaldson N, Polkey MI, Leigh PN, Moxham J. Respiratory muscle strength and ventilatory failure in amyotrophic lateral sclerosis. *Brain*. 2001;124(Pt 10):2000–2013. doi:10.1093/brain/124.10.2000
