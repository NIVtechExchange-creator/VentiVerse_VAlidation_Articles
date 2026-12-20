# Overlap Syndrome: Worse Than Either Disease Alone

### 60-year-old, 100 kg male

## The patient

A 60-year-old man weighing 100 kg has both chronic obstructive pulmonary disease and obstructive sleep apnoea. To separate what each disease contributes, the same patient is recorded on three nights: once with his lungs and a normal upper airway, once with a normal lung and his airway, and once with both.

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

### COPD alone

No obstructive events at all: an apnoea–hypopnoea index of 0.0 per hour. The saturation nevertheless falls, averaging 87.0% through sleep with 86% of the night below 90% and a lowest value of 71%. Sleep PaCO₂ averages 56.2 mmHg against an awake value of 47.2. This is sleep hypoventilation on a lung with poor ventilation–perfusion matching: a slow drift, worst in REM, with nothing repetitive about it.

### Obstructive sleep apnoea alone

The index is 57.9 per hour, 118 in REM. Each event produces a sawtooth dip to a nadir of 56% and a rapid recovery, so the mean sleep saturation stays at 89.1% even though the dips themselves put 47% of the night below 90%. Sleep PaCO₂ is 47.8 mmHg, barely above the awake 45.1: the lung itself is normal.

### Both together

The event rate is the same as with apnoea alone, 60.6 per hour, but the consequence is not. The mean sleep saturation falls to 82.0%, 98% of the night lies below 90% and the lowest value reaches 47%, against 56% with apnoea alone and 71% with COPD alone. The same number of obstructions now produces far deeper desaturation.

Two mechanisms explain it. Each apnoea begins from a lower saturation, on the steep part of the oxyhaemoglobin dissociation curve, where a given fall in alveolar oxygen costs far more saturation than it does at 95%. And the hyperinflated, poorly matched lung holds a smaller usable oxygen store, so the reserve that normally carries a patient through a 20-second apnoea is not there. Neither disease alone puts the patient on that part of the curve; together they do.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The COPD night drifts; the apnoea night oscillates around a high baseline; the overlap night oscillates around a low one. VentiVerse simulation output.*

**A note on the numbers.** The apnoea index is counted the same way on all three nights: a fall in tidal volume below 70% of the preceding two-minute median, lasting at least 10 seconds, with either an apnoea or a 3% desaturation. On the COPD night the breathing is uniformly shallow, so no breath stands out against its own baseline and the index is zero even though the saturation is low. An index near zero never excludes nocturnal hypoventilation; only oximetry and CO₂ do.

<div style="page-break-before:always"></div>

## Results

**Table 1. The three nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | COPD only | OSA only | Both: overlap |
|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 47 | 45 | 47 |
| **Awake PaO₂ (mmHg)** | 72 | 88 | 71 |
| **AHI (/h)** | 0.0 | 57.9 | 60.6 |
| **REM AHI (/h)** | 0 | 118 | 132 |
| **NREM AHI (/h)** | 0 | 43 | 46 |
| **Sleep SaO₂ mean (%)** | 87.0 | 89.1 | 82.0 |
| **T90 (% of sleep)** | 86 | 47 | 98 |
| **Lowest SaO₂ (%)** | 71 | 56 | 47 |
| **Sleep PaCO₂ mean (mmHg)** | 56.2 | 47.8 | 49.5 |
| **Sleep PaCO₂ max (mmHg)** | 73 | 65 | 71 |


**Table 2. The overlap night against published measurements.**

| | Both: overlap | Published |
|---|---|---|
| **AHI (/h)** | 60.6 | 54 (Radwan 1995) |
| **Sleep SaO₂ mean (%)** | 82.0 | 84 (Radwan 1995) |
| **Awake PaCO₂ (mmHg)** | 47.4 | 42 ± 6 (Chaouat 1995) |
| **Awake PaO₂ (mmHg)** | 71.4 | 66 ± 10 (Chaouat 1995) |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Radwan and colleagues measured an index of 54 per hour and a mean sleep saturation of 84% in patients with overlap, and Chaouat's series reported awake values of PaCO₂ 42 ± 6 and PaO₂ 66 ± 10 mmHg in the same population [1,2]. The clinical claim this example illustrates was established by the Sleep Heart Health Study: for any given severity of apnoea, patients with airflow obstruction spend more of the night below 90% saturation than patients with apnoea alone [3]. The association with pulmonary hypertension and with mortality tracks that extra time below 90%, not the event count.

## Ventilation strategy: key takeaways

- **The event count does not measure the damage.** The same index, 60.6 per hour, gave 47% of the night below 90% with apnoea alone and 98% with overlap.
- **The baseline saturation decides the depth of each dip.** Starting on the steep part of the curve is what makes overlap dangerous.
- **An index of zero does not rule out a bad night.** The COPD night scored 0.0 with 86% of the night below 90%.
- **Measure both problems.** Oximetry and CO₂ for the lung, event scoring for the airway.
- **Treat both.** Pressure for the airway, and oxygen or ventilation for the lung, as the companion examples show.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over three 8-hour recordings. Arousals shorten the measured sleep time but are not scored as a separate outcome; cardiac arrhythmia, nocturnal blood pressure and the long-term vascular consequences that make overlap important are not modeled.

## References

1. Radwan L, Maszczyk Z, Koziorowski A, et al. Control of breathing in obstructive sleep apnoea and in patients with the overlap syndrome. *Eur Respir J*. 1995;8(4):542–545. doi:10.1183/09031936.95.08040542
2. Chaouat A, Weitzenblum E, Krieger J, Ifoundza T, Oswald M, Kessler R. Association of chronic obstructive pulmonary disease and sleep apnea syndrome. *Am J Respir Crit Care Med*. 1995;151(1):82–86. doi:10.1164/ajrccm.151.1.7812577
3. Sanders MH, Newman AB, Haggerty CL, et al. Sleep and sleep-disordered breathing in adults with predominantly mild obstructive airway disease. *Am J Respir Crit Care Med*. 2003;167(1):7–14. doi:10.1164/rccm.2203046
