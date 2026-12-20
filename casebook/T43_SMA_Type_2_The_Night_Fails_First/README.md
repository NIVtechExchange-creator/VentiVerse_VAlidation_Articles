# Spinal Muscular Atrophy Type 2: The Night Fails First

### 18-month-old, 10 kg toddler

## The patient

An 18-month-old weighing 10 kg has spinal muscular atrophy type 2: she sits but has never walked. Her intercostal and accessory muscles are weak while the diaphragm is relatively spared, which gives the bell-shaped chest and paradoxical breathing of this disease, and her chest wall is more compliant than an adult's. Her awake blood gas is nearly normal.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Spinal muscular atrophy (SMA) is an autosomal recessive loss of the anterior horn cells of the spinal cord and the motor nuclei of the lower brainstem, caused almost always by loss of SMN1. The number of SMN2 copies is the main modifier of severity. Sensation, cognition and the lungs themselves are spared. The respiratory problem is weakness.

The weakness has a pattern. Intercostal and accessory muscles are weaker than the diaphragm, which is relatively spared. In an infant the chest wall is compliant, and with weak intercostals it is pulled inward as the diaphragm descends. Every type is worse asleep than awake and worst in REM sleep.

*From Chapter 30 (Spinal Muscular Atrophy Types 0–4).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. The awake run lasted 2 hours; the nights lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Awake, unsupported

PaCO₂ 47.8 mmHg, saturation 95.3%, PaO₂ 85 mmHg. She breathes 40 times a minute with a tidal volume of 65 mL, which is 6.5 mL/kg, using 38% of her inspiratory capacity per breath and with 57% of each breath wasted as dead space. A child who looks well in clinic.

### Asleep, unsupported

PaCO₂ rises to 56.9 mmHg, the saturation falls to 91.4% and 15% of the night is below 90%. The tidal volume falls from 65 to 54 mL and she compensates by breathing faster, 45 times a minute, which raises the dead-space fraction to 68% and achieves nothing: minute ventilation is 2.5 L/min against 2.6 awake, and her effort has risen from 38% to 49% of capacity.

Sleep takes away the intercostal and accessory contribution, which in this disease is most of what she has that the diaphragm is not providing. The pattern is the signature of type 2 disease: a child whose day is compensated and whose night is not.

### Asleep on S/T 14 over 4 with a backup of 24

Ten cmH₂O of pressure support returns the night to normal: PaCO₂ 45.1 mmHg, saturation 96.0%, no part of the night below 90%. The tidal volume is restored to 65 mL, her rate falls from 45 to 29 a minute, the dead-space fraction to 59% and the effort from 49% to 17% of capacity.

The backup rate of 24 is set close to her own sleeping rate rather than to an adult number, and it delivers 14% of her breaths. In a small child a backup of 12 or 15 would never engage.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake unsupported and asleep on bilevel support: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** Minute ventilation falls when the treatment works, from 2.5 to 1.9 L/min, while PaCO₂ falls by 11.8 mmHg. Less total air clears more CO₂ because the air is better used: a larger breath at a slower rate wastes a smaller fraction on the anatomical dead space, 59% against 68%. In small children, where dead space is a large fraction of a small breath, this is the dominant effect of support.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the night rows are means of the sleeping part of the night. Machine breaths are breaths the child did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake, unsupported | 95.3 | 85 | 47.8 | 7.33 | 40 | 65 | 38 | 0 |
| A: asleep, unsupported | 91.4 | 76 | 56.9 | 7.26 | 45 | 54 | 49 | 0 |
| Final: asleep on S/T 14/4, backup 24 | 96.0 | 87 | 45.1 | 7.36 | 29 | 65 | 17 | 14 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Children with spinal muscular atrophy type 2 hypoventilate during sleep while daytime gases remain acceptable, and nocturnal noninvasive ventilation is recommended once nocturnal hypoventilation is documented rather than waiting for daytime hypercapnia [1,2]. The chest-wall compliance used here follows Papastamelos and colleagues' developmental measurements, which explain why a weak intercostal group costs a toddler more than it would an adult [3]. Mellies and colleagues showed that nocturnal ventilation in these children normalizes sleep gas exchange and symptoms, with the effect seen first in REM [4].

## Ventilation strategy: key takeaways

- **The day does not predict the night.** PaCO₂ 47.8 awake against 56.9 mmHg asleep.
- **A faster rate is not more ventilation.** Dead space rose to 68% of each breath.
- **Set the backup rate to the child, not to an adult.** A backup of 24 delivered 14% of her breaths.
- **Treat for documented nocturnal hypoventilation.** Do not wait for a daytime gas to change.
- **Judge the setting by the delivered volume per kilogram.** Here 6.5 mL/kg restored normal gas exchange.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The nights cover 3 hours of N2 sleep without REM, in which hypoventilation is worse. Scoliosis, swallowing and cough weakness, feeding and the disease-modifying therapies that now alter this disease's course are not modeled.

## References

1. Finkel RS, Mercuri E, Meyer OH, et al. Diagnosis and management of spinal muscular atrophy: part 2: pulmonary and acute care. *Neuromuscul Disord*. 2018;28(3):197–207. doi:10.1016/j.nmd.2017.11.004
2. Hull J, Aniapravan R, Chan E, et al. British Thoracic Society guideline for respiratory management of children with neuromuscular weakness. *Thorax*. 2012;67(Suppl 1):i1–i40. doi:10.1136/thoraxjnl-2012-201964
3. Papastamelos C, Panitch HB, England SE, Allen JL. Developmental changes in chest wall compliance in infancy and early childhood. *J Appl Physiol*. 1995;78(1):179–184. doi:10.1152/jappl.1995.78.1.179
4. Mellies U, Ragette R, Dohna Schwake C, Boehm H, Voit T, Teschler H. Long-term noninvasive ventilation in children and adolescents with neuromuscular disorders. *Eur Respir J*. 2003;22(4):631–636. doi:10.1183/09031936.03.00044303a
