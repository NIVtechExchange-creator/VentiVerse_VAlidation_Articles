# Spinal Muscular Atrophy Type 0: The Breath Must Exceed the Dead Space

### Newborn, 3.5 kg, intubated at birth

## The patient

A newborn weighing 3.5 kg was born after reduced fetal movement with no effective breathing, and was intubated in the delivery room. This is spinal muscular atrophy type 0, the most severe form: profound hypotonia, contractures, and almost no inspiratory muscle. Published cases describe the presentation but report no blood gases or mechanics, so the inspiratory pressure of 10 cmH₂O used here is an assumption. He is ventilated in pressure control at a rate of 40 with an inspiratory time of 0.4 seconds, and the only variable changed is the pressure above PEEP.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Spinal muscular atrophy (SMA) is an autosomal recessive loss of the anterior horn cells of the spinal cord and the motor nuclei of the lower brainstem, caused almost always by loss of SMN1. The number of SMN2 copies is the main modifier of severity. Sensation, cognition and the lungs themselves are spared. The respiratory problem is weakness.

The weakness has a pattern. Intercostal and accessory muscles are weaker than the diaphragm, which is relatively spared. In an infant the chest wall is compliant, and with weak intercostals it is pulled inward as the diaphragm descends. Every type is worse asleep than awake and worst in REM sleep.

*From Chapter 30 (Spinal Muscular Atrophy Types 0–4).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### PC 8 above PEEP 5

The delivered tidal volume is 8.0 mL, which is 2.3 mL/kg, and the dead-space fraction is 100%. PaCO₂ is 120 mmHg at a pH of 6.93 and the saturation is 0.4%.

This is not a poorly ventilated infant; it is an unventilated one. The anatomical dead space of a 3.5 kg newborn is about 2 mL/kg, roughly 7 to 8 mL, and the endotracheal tube and connector add their own. A breath of 8.0 mL therefore moves gas into the airway and back out again without reaching an alveolus: alveolar ventilation is essentially zero, which is why the dead-space fraction reads 100% and why the model's PaCO₂ pins at its ceiling and the saturation falls to the floor. The settings are conventional for a newborn; what makes them fatal here is that the patient contributes nothing.

### PC 15

The volume rises to 13.5 mL, 3.8 mL/kg, and nothing improves: dead-space fraction 95%, PaCO₂ 120 mmHg, saturation 0.4%. A breath that is larger but still at the size of the dead space produces no alveolar ventilation.

### PC 20

The threshold is crossed. The volume is 17.1 mL, 4.9 mL/kg, the dead-space fraction falls to 78% and PaCO₂ falls from 120 to 86.3 mmHg, with the saturation rising from 0.4% to 48.5% and PaO₂ to 41 mmHg. The peak airway pressure is 22.3 cmH₂O. The patient is now being ventilated, inadequately: a PaCO₂ of 86 and a pH of 7.07 are not survivable settings, but they are on the right side of the threshold.

### PC 25

The volume does not rise further, 16.5 mL against 17.1 mL at PC 20, while the peak pressure reaches 26.7 cmH₂O and trapped pressure rises from 3.9 to 7.4 cmH₂O. PaCO₂ improves only to 81.5 mmHg.

The reason is the inspiratory time. At a rate of 64 a minute with Ti fixed at 0.4 seconds, expiration lasts well under a second, and through a narrow neonatal tube the lung cannot empty in that time. Each added cmH₂O of driving pressure is spent on gas that is still in the chest. Beyond this point the answer is not more pressure but a longer expiratory time: a lower rate, a shorter Ti, or a larger tube.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at PC 8 and at PC 25: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** At PC 8 and PC 15 the model reports a saturation near zero and a PaCO₂ held at 120 mmHg. Those are the limits of the gas-exchange solver, not predictions: a newborn with no alveolar ventilation arrests, and the model has no representation of arrest. The reported effort of several hundred per cent is also an artefact of the same situation, since the exported muscle pressure is the pressure the controller demands rather than the pressure these muscles can produce, which is about 10 cmH₂O. The meaningful quantities in those two runs are the tidal volume and the dead-space fraction.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: PC 8 above PEEP 5, rate 40 | 0.4 | 1 | 120.0 | 6.93 | 52 | 8 | 935 | 0 |
| A: PC 15 | 0.4 | 1 | 120.0 | 6.93 | 52 | 13 | 937 | 0 |
| B: PC 20 | 48.5 | 41 | 86.3 | 7.07 | 53 | 17 | 544 | 0 |
| Final: PC 25 | 58.1 | 47 | 81.5 | 7.10 | 64 | 17 | 485 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Type 0 disease presents exactly as described here, with absent respiratory effort at birth, intubation in the delivery room, contractures and aspiration, and without ventilation the course is measured in weeks [1,2]. No case series reports mechanics or blood gases, which is why this example is explicitly built on an assumed inspiratory pressure. The physiology it demonstrates is not specific to the disease: that alveolar ventilation is the tidal volume minus the dead space, so a breath at the size of the dead space ventilates nothing, is the oldest relationship in respiratory physiology, and the dead space of a newborn, about 2 mL/kg plus the apparatus, is well characterized [3]. The decision these settings force, how much ventilation to provide to an infant with this diagnosis, is a discussion with the family rather than a ventilator problem [4].

## Ventilation strategy: key takeaways

- **Alveolar ventilation begins above the dead space.** At 2.3 and 3.8 mL/kg there was none.
- **Count the apparatus.** Tube and connector add to the 2 mL/kg of anatomical dead space in a 3.5 kg infant.
- **Check the delivered volume, not the set pressure.** PC 8 and PC 15 both looked like ventilation on the screen.
- **Pressure stops working when expiration is too short.** PC 25 added 4.4 cmH₂O of peak pressure and no volume.
- **Lengthen expiration instead.** A lower rate or a shorter inspiratory time, not more driving pressure.

## Limitations

The results are VentiVerse simulation output from one deterministic patient with an assumed inspiratory muscle pressure, since none is published. The model floors the saturation and caps PaCO₂ rather than modelling circulatory arrest, so the first two runs describe a state the model cannot represent beyond its limits. Secretions, aspiration, atelectasis and the ethical decisions that dominate this presentation are not modeled.

## References

1. Al Dakhoul S. Very severe spinal muscular atrophy (type 0). *Avicenna J Med*. 2017;7(1):32–33. doi:10.4103/2231-0770.197512
2. Okamoto K, Shiba N, Nomura Y, et al. Congenital spinal muscular atrophy with fractures. *Brain Dev*. 2012;34(5):364–367. doi:10.1016/j.braindev.2011.08.002
3. Numa AH, Newth CJL. Anatomic dead space in infants and children. *J Appl Physiol*. 1996;80(5):1485–1489. doi:10.1152/jappl.1996.80.5.1485
4. Finkel RS, Mercuri E, Meyer OH, et al. Diagnosis and management of spinal muscular atrophy: part 2: pulmonary and acute care. *Neuromuscul Disord*. 2018;28(3):197–207. doi:10.1016/j.nmd.2017.11.004
