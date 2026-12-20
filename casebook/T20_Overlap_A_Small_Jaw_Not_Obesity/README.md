# A Small Jaw, Not Obesity: Fitting Pharyngeal Collapsibility to a Case

### 52-year-old, 70 kg male with retrognathia

## The patient

A 52-year-old man weighing 70 kg, published by Matsuura and colleagues in 2008, has severe REM-predominant obstructive sleep apnoea and a small, set-back mandible. He is not obese. Three nights are recorded: his own demographics with the model’s default pharyngeal collapsibility, then with a collapsibility fitted to his anatomy, then on CPAP 8 cmH₂O.

![Case vignette](fig_case_bw.png)

*Figure 1. The three recorded nights.*

## The disease

The overlap syndrome is the combination of COPD and obstructive sleep apnea. COPD is a disease of the lungs: small-airway narrowing, mucus and emphysema raise airway resistance and create poorly ventilated lung units, so the patient is hypoxemic and, in more severe disease, hypercapnic while awake. OSA is a disease of the pharynx: during sleep the muscles that hold the pharynx open lose tone, and the airway narrows or closes until an arousal reopens it.

In COPD, ventilation falls during sleep, most in REM. Because the patient starts on the steep part of the oxyhemoglobin dissociation curve, the same fall in ventilation produces a much larger fall in SaO₂; these REM desaturations are hypoventilation, not apneas. Patients with both conditions have more sleep disruption and more desaturation than patients with either alone.

*From Chapter 27 (COPD–Obstructive Sleep Apnea Overlap).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The three nights, in the order they are read.*

## What happened

### His demographics with an average airway

With the model's default pharyngeal critical pressure of −5 cmH₂O, the night gives an index of 30.2 per hour, far below the published 70. The mean sleep saturation is 86.9% with 74% of the night below 90%. Age, sex and weight alone do not produce this patient's disease, which is the point: his weight is normal, and a model driven by weight would call him mildly affected.

### The airway his anatomy implies

Setting the critical pressure to −3 cmH₂O, a more collapsible pharynx, reproduces him: an index of 75.7 per hour against the published 70, REM-predominant at 122 per hour in REM against 69 in NREM. Awake PaCO₂ is 46.9 mmHg and awake PaO₂ 73, against published values of 47 and 62. The mean sleep saturation falls to 82.9% with a nadir of 42%.

Two cmH₂O of critical pressure is the whole difference between a mild case and a severe one. In this patient it represents a mandible that sits back far enough to shorten the pharynx; in another patient the same number would come from fat deposition around the airway, from enlarged tonsils, or from reduced dilator muscle tone. The critical pressure is a single mechanical summary of all of them, and that is both its strength as a model input and its limitation as an explanation.

### CPAP 8 cmH₂O

The events are abolished: an index of 0.0 per hour, no events in either stage, nadir 75%. The mean sleep saturation is 89.9% and the time below 90% 35%, the residue of normal sleep hypoventilation rather than of obstruction. A severely collapsible airway is still a pneumatic problem with a pneumatic solution; anatomy decides how much pressure, not whether pressure works.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The fitted night shows the REM-predominant pattern of the published case; the CPAP night is flat. VentiVerse simulation output.*

**A note on the numbers.** The time below 90% on CPAP, 35%, is not residual obstruction: the index is 0.0. It is the normal fall in ventilation that accompanies sleep in a patient whose awake PaO₂ is already 73 mmHg, and it is the reason oximetry on treatment is interpreted together with the event count rather than instead of it.

<div style="page-break-before:always"></div>

## Results

**Table 1. The three nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Default airway (Pcrit −5) | Case-fitted airway (Pcrit −3) | CPAP 8 |
|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 47 | 47 | 47 |
| **Awake PaO₂ (mmHg)** | 73 | 73 | 73 |
| **AHI (/h)** | 30.2 | 75.7 | 0.0 |
| **REM AHI (/h)** | 81 | 122 | 0 |
| **NREM AHI (/h)** | 23 | 69 | 0 |
| **Sleep SaO₂ mean (%)** | 86.9 | 82.9 | 89.9 |
| **T90 (% of sleep)** | 74 | 96 | 35 |
| **Lowest SaO₂ (%)** | 61 | 42 | 75 |
| **Sleep PaCO₂ mean (mmHg)** | 51.7 | 48.5 | 53.9 |
| **Sleep PaCO₂ max (mmHg)** | 74 | 65 | 72 |


**Table 2. The fitted night against the published case.**

| | Case-fitted airway (Pcrit −3) | Published |
|---|---|---|
| **AHI (/h)** | 75.7 | 70 (Matsuura 2008) |
| **Awake PaCO₂ (mmHg)** | 46.9 | 47 (Matsuura 2008) |
| **Awake PaO₂ (mmHg)** | 73.1 | 62 (Matsuura 2008) |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The published case is a non-obese man with retrognathia, an apnoea index of 70 per hour and awake values of PaCO₂ 47 and PaO₂ 62 mmHg, reported by Matsuura and colleagues [1]. That pharyngeal collapsibility can be measured as a critical closing pressure, and that it separates patients with apnoea from snorers and normal subjects more reliably than body weight does, was established by Schwartz, Gleadhill and colleagues [2,3]. Craniofacial restriction producing severe disease at a normal body mass index is well described, particularly in East Asian populations, where a smaller maxillomandibular enclosure gives the same disease at a lower weight [4].

## Ventilation strategy: key takeaways

- **Normal weight does not exclude severe apnoea.** This patient scored 75.7 per hour at a body mass index of 24.
- **Collapsibility, not weight, sets the severity.** Two cmH₂O of critical pressure separated 30.2 from 75.7 events per hour.
- **Expect REM predominance in anatomical disease.** 122 per hour in REM against 69 in NREM.
- **Pressure still works.** CPAP 8 abolished the events.
- **Look at the face.** A set-back mandible changes the pressure you will need and makes mandibular advancement or surgery worth considering.

## Limitations

The results are VentiVerse simulation output. The critical pressure here was fitted to reproduce a published index rather than measured in this patient, so it is a calibration and not an independent prediction. The model represents the pharynx as a single collapsible segment with one closing pressure; the site of collapse, muscle responsiveness, arousal threshold and loop gain, which decide which patient responds to which non-pressure therapy, are not represented.

## References

1. Matsuura M, et al. A case of overlap syndrome with retrognathia. *Nihon Kokyuki Gakkai Zasshi*. 2008;46(3):214–219.
2. Schwartz AR, Smith PL, Wise RA, Gold AR, Permutt S. Induction of upper airway occlusion in sleeping individuals with subatmospheric nasal pressure. *J Appl Physiol*. 1988;64(2):535–542. doi:10.1152/jappl.1988.64.2.535
3. Gleadhill IC, Schwartz AR, Schubert N, Wise RA, Permutt S, Smith PL. Upper airway collapsibility in snorers and in patients with obstructive hypopnea and apnea. *Am Rev Respir Dis*. 1991;143(6):1300–1303. doi:10.1164/ajrccm/143.6.1300
4. Lee RWW, Vasudavan S, Hui DS, et al. Differences in craniofacial structures and obesity in Caucasian and Chinese patients with obstructive sleep apnea. *Sleep*. 2010;33(8):1075–1080. doi:10.1093/sleep/33.8.1075
