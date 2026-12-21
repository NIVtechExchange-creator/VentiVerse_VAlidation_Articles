# Respiratory-Onset Motor Neuron Disease Mistaken for Obstructive Disease

### 78-year-old, 45 kg female

## The patient

A 78-year-old woman, 160 cm tall, has lost 30 kg over the preceding months and now weighs 45 kg. Her vital capacity has fallen from 2.56 to 0.73 L with a residual volume of 65% of total lung capacity, which was read as air trapping and treated as obstructive lung disease. On admission her saturation was 97% on room air and her venous gas showed pH 7.457, PCO₂ 56 and bicarbonate 39.4 mEq/L. An arterial gas later showed pH 7.154 and PaCO₂ 124 mmHg. After nocturnal noninvasive ventilation her gas was pH 7.42 and PaCO₂ 40.6. The diagnosis was respiratory-onset motor neuron disease.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Admission: a bicarbonate of 39.4

A bicarbonate of 39.4 mEq/L is the kidney's record of weeks of hypercapnia. It also moves the patient's CO₂ set point: at that bicarbonate a PaCO₂ in the 60s gives a near-normal pH, so the chemoreceptors stop defending a normal CO₂. In the model, starting from that bicarbonate on 28% oxygen, PaCO₂ climbs steadily through the run and is still rising slowly at 2 hours, at 75.0 mmHg, while the pH stays at 7.35. She breathes 26 times a minute with a tidal volume of 165 mL, 64% of it dead space, and her muscles are asked for 116% of what they can produce. The saturation is 96.2%: on oxygen, the oximeter shows nothing wrong.

### Room air

Without the oxygen she collapses. For the first hour she holds a PaCO₂ near 69 mmHg with a saturation of 86%, breathing 34 times a minute. Then fatigue passes the point where her muscles can meet the demand: by 80 minutes the saturation is 69% and by 90 minutes PaCO₂ is above 100 mmHg with a saturation of 16%. The run ends at the model's ceiling of 120.0 mmHg with a saturation of 0.4%, which is the model's limit rather than a prediction of how long she would survive. That is the alveolar gas equation at work: every mmHg of CO₂ in the alveolus displaces oxygen, so on room air the alveolar PO₂ is roughly 150 minus 1.25 times the PaCO₂.

Applied to the published gas, the equation gives a result that cannot exist. At a PaCO₂ of 124 mmHg on room air, the alveolar PO₂ would be about 150 − 155 = −5 mmHg. No one can be alive with that gas on room air. The arterial sample showing 124 must have been drawn on supplemental oxygen, and the room-air saturation of 97% at admission belongs to an earlier, less hypercapnic state. When a chart contains both a high PaCO₂ and a normal room-air saturation, the alveolar gas equation says which one is from a different time or a different FiO₂.

### S/T 14 over 5 on 28% oxygen

PaCO₂ falls to 38.4 mmHg and the pH rises to 7.41, with a tidal volume of 393 mL at 12 a minute. Every breath is delivered by the machine at the backup rate and her own effort falls to 2%. The published patient reached 40.6 mmHg on her assumed settings; the model, with no mask leak and no awake periods off the machine, over-ventilates her. The bicarbonate falls with it, to 24.0 mEq/L, which in the model happens over hours rather than the days the kidney would take.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on admission and on S/T 14 over 5: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** On admission the requested muscle pressure is 116% of what her muscles can produce; on room air it ends at over 1600%, which is the controller demanding a breath the muscles cannot come close to making rather than a measurable effort. A value above 100% means the controller is asking for more than the muscles can deliver, so the breath is smaller than intended: 165 mL at 26/min. That shortfall is why the PaCO₂ keeps rising through the admission run. Respiratory-onset motor neuron disease produces exactly this rapid shallow pattern, which, together with the raised residual volume, is why it is so often mistaken for obstructive disease.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: admission, CPAP 3, FiO₂ 0.28 | 96.2 | 102 | 75.0 | 7.35 | 26 | 165 | 116 | 0 |
| A: room air | 0.4 | 1 | 120.0 | 7.23 | 47 | 86 | 1644 | 0 |
| Final: S/T 14/5, FiO₂ 0.28 | 99.1 | 137 | 38.4 | 7.41 | 12 | 393 | 2 | 97 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Kordi and colleagues describe this patient: progressive breathlessness, weight loss and a restrictive vital capacity read as obstruction, a bicarbonate of 39.4, acute hypercapnia of 124 mmHg and recovery to a PaCO₂ of 40.6 on nocturnal noninvasive ventilation [1]. Respiratory-onset disease accounts for a small minority of motor neuron disease, presents to respiratory rather than neurological clinics and is frequently diagnosed late [2]. A raised residual volume in neuromuscular weakness reflects the inability to exhale fully from weak expiratory muscles, not airway obstruction, and is a recognized pitfall in interpreting lung volumes [3].

## Ventilation strategy: key takeaways

- **A high bicarbonate is a history of hypercapnia.** 39.4 mEq/L means weeks of a raised CO₂.
- **Oxygen hides hypoventilation from the oximeter.** Saturation 96.2% at a PaCO₂ of 75.
- **Check every gas against the alveolar gas equation.** A PaCO₂ of 124 cannot coexist with room air.
- **A raised residual volume with a low vital capacity can be weakness.** Measure inspiratory and expiratory pressures before calling it obstruction.
- **Expect noninvasive ventilation to take over a weak patient.** On S/T 14/5 the machine delivered every breath and PaCO₂ fell to 38.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. The settings of the published patient's ventilator were not reported, so 14 over 5 with a backup of 12 is an assumption. Mask leak and periods off the machine, which would keep the CO₂ higher, are not represented, and renal bicarbonate excretion is faster in the model than in a patient.

## References

1. Kordi Y, Ismail M, Estabrook E. When hypercapnia misleads: respiratory-onset motor neuron disease. *Cureus*. 2026. PMC13634495.
2. Shoesmith CL, Findlater K, Rowe A, Strong MJ. Prognosis of amyotrophic lateral sclerosis with respiratory onset. *J Neurol Neurosurg Psychiatry*. 2007;78(6):629–631. doi:10.1136/jnnp.2006.103564
3. Laveneziana P, Albuquerque A, Aliverti A, et al. ERS statement on respiratory muscle testing at rest and during exercise. *Eur Respir J*. 2019;53(6):1801214. doi:10.1183/13993003.01214-2018
