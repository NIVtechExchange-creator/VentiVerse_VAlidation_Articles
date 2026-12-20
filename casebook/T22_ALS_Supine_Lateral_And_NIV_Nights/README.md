# Amyotrophic Lateral Sclerosis: Supine, Lateral and Ventilated Nights

### 62-year-old, 77 kg male

## The patient

A 62-year-old man weighing 77 kg has limb-onset amyotrophic lateral sclerosis with diaphragm weakness. Three nights are recorded: unsupported and supine, unsupported in the lateral position, and on noninvasive ventilation at 8 over 4 cmH₂O with a backup rate of 15.

![Case vignette](fig_case_bw.png)

*Figure 1. The three recorded nights.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The three nights, in the order they are read.*

## What happened

### Unsupported, supine

Awake PaCO₂ is 49.7 mmHg and awake PaO₂ 83: mildly abnormal, the kind of result that gets reported as acceptable. Asleep, PaCO₂ rises to a mean of 56.9 mmHg with a peak of 74, the mean saturation falls to 92.2% and 15% of the night lies below 90%, with a nadir of 79%.

The event index is 0.0 per hour: there is nothing obstructive here. The damage is done by sleep itself, worst in REM, when the intercostal and accessory muscles are atonic and the diaphragm is the only pump left; in this patient the diaphragm is the muscle that is failing.

### Unsupported, lateral

Turning him onto his side changes almost nothing: sleep PaCO₂ 57.5 mmHg against 56.9 supine, time below 90% 17% against 15%, nadir 78% against 79%. Position shifts abdominal contents off the diaphragm and helps patients whose weakness is mild or whose problem is airway collapse. It does not create inspiratory muscle where there is none, and in this patient REM hypoventilation is unchanged.

### Noninvasive ventilation, 8 over 4 with a backup of 15

Modest pressures mainly fix the oxygenation. Sleep PaCO₂ falls to 54.0 mmHg with a peak of 66, the mean saturation rises to 93.5%, the time below 90% falls from 15% to 2% and the nadir rises to 87%. The CO₂ improves less: sleep PaCO₂ is still 5 mmHg above his awake value of 48.6. Four cmH₂O of pressure support is a starting point; the next visit raises it toward the awake CO₂.

The backup rate is what protects REM. Set at 15, above the patient's own sleeping rate, it delivers a breath whenever his effort fails rather than waiting for a trigger he cannot generate. Four cmH₂O of pressure support would be pointless without it; with it, 39% of his sleeping breaths come from the machine.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The supine and lateral nights are almost identical; the ventilated night holds a higher saturation. VentiVerse simulation output.*

**A note on the numbers.** The awake blood gas, PaCO₂ 49.7 mmHg, understates the problem by about 7 mmHg. A daytime gas cannot exclude nocturnal hypoventilation in neuromuscular disease, which is why guidelines use vital capacity, inspiratory pressures and overnight oximetry or capnography rather than an arterial sample in clinic.

<div style="page-break-before:always"></div>

## Results

**Table 1. The three nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Unsupported, supine | Unsupported, lateral | S/T 8/4, backup 15 |
|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 50 | 50 | 49 |
| **Awake PaO₂ (mmHg)** | 83 | 83 | 84 |
| **AHI (/h)** | 0.0 | 0.0 | 4.1 |
| **REM AHI (/h)** | 0 | 0 | 0 |
| **NREM AHI (/h)** | 0 | 0 | 5 |
| **Sleep SaO₂ mean (%)** | 92.2 | 91.9 | 93.5 |
| **T90 (% of sleep)** | 15 | 17 | 2 |
| **Lowest SaO₂ (%)** | 79 | 78 | 87 |
| **Sleep PaCO₂ mean (mmHg)** | 56.9 | 57.5 | 54.0 |
| **Sleep PaCO₂ max (mmHg)** | 74 | 73 | 66 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Sleep in amyotrophic lateral sclerosis was characterized by Sanna and colleagues and by Arnulf and colleagues: hypoventilation that begins in REM, correlates with diaphragm rather than general muscle weakness, and precedes daytime hypercapnia [1,2]. Bourke and colleagues then showed in a randomized trial that nocturnal noninvasive ventilation improves survival and quality of life in patients without severe bulbar involvement, which is why these nights are recorded at all [3]. Pressures used in practice are low, in the range applied here, and the variable that matters is the backup rate: a patient who cannot trigger in REM must be given breaths rather than assisted ones.

## Ventilation strategy: key takeaways

- **REM is where neuromuscular weakness shows first.** Sleep PaCO₂ was 7 mmHg above the awake value.
- **A normal daytime gas does not reassure.** Awake PaCO₂ 49.7 with 15% of the night below 90%.
- **Position is not treatment.** Lateral gave 57.5 mmHg against 56.9 supine.
- **Low pressures help when the backup rate is right.** Eight over four with a backup of 15 cut the time below 90% to 2%.
- **Then titrate toward the awake CO₂.** Sleep PaCO₂ 54.0 against an awake 48.6 mmHg leaves room for more support.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over three 8-hour recordings. Bulbar function, secretion clearance and mask tolerance, which decide whether noninvasive ventilation succeeds in this disease, are not modeled, and the lateral night represents the postural change as a mechanical unloading only.

## References

1. Sanna A, Veriter C, Stănescu D. Upper abdominal paradox and nocturnal hypoventilation in motor neurone disease. *Eur Respir J*. 1993;6(10):1510–1515. doi:10.1183/09031936.93.06101510
2. Arnulf I, Similowski T, Salachas F, et al. Sleep disorders and diaphragmatic function in patients with amyotrophic lateral sclerosis. *Am J Respir Crit Care Med*. 2000;161(3 Pt 1):849–856. doi:10.1164/ajrccm.161.3.9805008
3. Bourke SC, Tomlinson M, Williams TL, Bullock RE, Shaw PJ, Gibson GJ. Effects of non-invasive ventilation on survival and quality of life in patients with amyotrophic lateral sclerosis: a randomised controlled trial. *Lancet Neurol*. 2006;5(2):140–147. doi:10.1016/S1474-4422(05)70326-4
