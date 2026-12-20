# Duchenne Muscular Dystrophy: Choosing the Backup Rate

### 25-year-old, 45 kg male

## The patient

A 25-year-old man weighing 45 kg has Duchenne muscular dystrophy. He uses a wheelchair, his vital capacity is low and his daytime PaCO₂ is already raised. Three nights are recorded: unsupported, on bilevel ventilation at 10 over 4 with a backup rate of 10, and at 12 over 4 with a backup rate of 14.

![Case vignette](fig_case_bw.png)

*Figure 1. The three recorded nights.*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The three nights, in the order they are read.*

## What happened

### Unsupported

Awake PaCO₂ is 55.8 mmHg, already above normal. Asleep, the mean saturation falls to 91.0% with 19% of the night below 90% and a nadir of 80%, while PaCO₂ averages 61.9 mmHg and peaks at 75. The event index is 0.0 per hour: these are REM hypopneas from a weak diaphragm, not obstructions, and in this patient the scoring rule does not even register them because every breath is shallow and none stands out against its own baseline.

### S/T 10 over 4 with a backup of 10

Six cmH₂O of pressure support and a minimum rate correct the night. Sleep PaCO₂ falls from 61.9 to 54.6 mmHg, with the peak down from 75 to 63. The mean saturation rises to 94.4%, the time below 90% falls from 19% to 0% and the nadir to 91%. Awake PaCO₂ improves as well, from 55.8 to 51.7 mmHg: treating the night lowers the daytime CO₂, because it restores the sensitivity of the central chemoreceptors that chronic nocturnal hypercapnia had reset.

### S/T 12 over 4 with a backup of 14

Two more cmH₂O and four more breaths a minute over-ventilate him: sleep PaCO₂ falls to 30.1 mmHg and awake PaCO₂ to 28.3. The oximetry looks excellent, a mean of 98.9% with no time below 90%, and that is exactly why this setting gets left in place.

Driving the CO₂ to 30 mmHg in a patient whose chronic value is in the 50s is not a better result. It produces an alkalosis that the kidney answers by excreting bicarbonate, so the buffer that protects him during the day and during an infection is thrown away; it suppresses his own respiratory drive, so his unassisted hours are worse; and in a patient who may spend part of the day off the machine, the fall in drive is the dangerous part. The target is a normal sleeping PaCO₂, which the second night achieved.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The unsupported night falls in REM blocks; the second night is flat at a normal CO₂; the third night is flat at a low one. VentiVerse simulation output.*

**A note on the numbers.** The difference between the two ventilated nights is a tidal volume of 283 mL against 348 mL and a sleeping rate of 11 against 14 per minute. On the third night 100% of breaths are machine-delivered against 49% on the second: a backup rate above the patient's own rate takes over his breathing entirely, which is how the over-ventilation happens.

<div style="page-break-before:always"></div>

## Results

**Table 1. The three nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Unsupported | S/T 10/4, backup 10 | S/T 12/4, backup 14 |
|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 56 | 52 | 28 |
| **Awake PaO₂ (mmHg)** | 78 | 82 | 105 |
| **AHI (/h)** | 0.0 | 0.0 | 0.0 |
| **REM AHI (/h)** | 0 | 0 | 0 |
| **NREM AHI (/h)** | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 91.0 | 94.4 | 98.9 |
| **T90 (% of sleep)** | 19 | 0 | 0 |
| **Lowest SaO₂ (%)** | 80 | 91 | 99 |
| **Sleep PaCO₂ mean (mmHg)** | 61.9 | 54.6 | 30.1 |
| **Sleep PaCO₂ max (mmHg)** | 75 | 63 | 34 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Nocturnal hypoxemia in Duchenne muscular dystrophy was described by Smith and colleagues as a REM phenomenon preceding daytime failure, and Ward and colleagues showed in a randomized trial that nocturnal ventilation started for nocturnal hypercapnia improves survival, with patients randomized to no ventilation deteriorating [1,2]. The guidance that follows, in the DMD care considerations, is to titrate against nocturnal gas exchange and to avoid both under- and over-ventilation; the consequences of driving PaCO₂ low, loss of renal buffer and of respiratory drive, are the standard argument for aiming at normocapnia rather than hypocapnia in chronic ventilation [3].

## Ventilation strategy: key takeaways

- **Treat the night, and the day improves.** Awake PaCO₂ fell from 55.8 to 51.7 mmHg on the second night.
- **Modest support is enough.** Ten over four with a backup of 10 gave sleep PaCO₂ 54.6 mmHg and no time below 90%.
- **More is not better.** Twelve over four with a backup of 14 drove sleep PaCO₂ to 30.1 mmHg.
- **Watch the machine-breath fraction.** A backup above the patient's own rate takes over completely: 100% against 49%.
- **An apnoea index of zero means nothing here.** The unsupported night scored 0.0 with 19% of the night below 90%.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over three 8-hour recordings. Cardiomyopathy, scoliosis and the cough weakness that governs survival in this disease are not modeled, and the renal response to a sustained alkalosis is represented as a slow shift in bicarbonate rather than over the days it takes in a patient.

## References

1. Smith PEM, Calverley PMA, Edwards RHT. Hypoxemia during sleep in Duchenne muscular dystrophy. *Am Rev Respir Dis*. 1988;137(4):884–888. doi:10.1164/ajrccm/137.4.884
2. Ward S, Chatwin M, Heather S, Simonds AK. Randomised controlled trial of non-invasive ventilation (NIV) for nocturnal hypoventilation in neuromuscular and chest wall disease patients with daytime normocapnia. *Thorax*. 2005;60(12):1019–1024. doi:10.1136/thx.2004.037424
3. Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management. *Lancet Neurol*. 2018;17(4):347–361. doi:10.1016/S1474-4422(18)30025-5
