# Overlap Syndrome: The CPAP Ladder

### 60-year-old, 100 kg male

## The patient

The same 60-year-old man with overlap syndrome is titrated on four nights: continuous positive pressure at 5, 7 and 10 cmH₂O, and then 7 cmH₂O with 28% oxygen.

![Case vignette](fig_case_bw.png)

*Figure 1. The four recorded nights.*

## The disease

The overlap syndrome is the combination of COPD and obstructive sleep apnea. COPD is a disease of the lungs: small-airway narrowing, mucus and emphysema raise airway resistance and create poorly ventilated lung units, so the patient is hypoxemic and, in more severe disease, hypercapnic while awake. OSA is a disease of the pharynx: during sleep the muscles that hold the pharynx open lose tone, and the airway narrows or closes until an arousal reopens it.

In COPD, ventilation falls during sleep, most in REM. Because the patient starts on the steep part of the oxyhemoglobin dissociation curve, the same fall in ventilation produces a much larger fall in SaO₂; these REM desaturations are hypoventilation, not apneas. Patients with both conditions have more sleep disruption and more desaturation than patients with either alone.

*From Chapter 27 (COPD–Obstructive Sleep Apnea Overlap).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The four nights, in the order they are read.*

## What happened

### CPAP 5 cmH₂O

The index falls to 4.7 per hour overall, and the two columns beneath it tell the real story: 0 per hour in NREM against 29 in REM. Five cmH₂O holds the pharynx open while tone is preserved and loses it when tone falls. Judged on the whole-night index alone this pressure looks adequate, and it is not.

### CPAP 7 cmH₂O

The REM index falls to 2.1 per hour and the whole-night index to 0.4: the airway is now open in every stage. The saturation is unchanged: mean 86.7% through sleep, 86% of the night below 90%, against 86.8% and 81% at 5 cmH₂O. The pharynx was never the cause of this patient's hypoxemia; his lung is.

### CPAP 10 cmH₂O

Nothing is gained. The index is 0.0, the mean saturation 87.7% and the time below 90% 71%. Sleep PaCO₂ is 55.3 mmHg, essentially unchanged from 56.4 at 7 cmH₂O. Pressure above the closing pressure of the airway buys nothing and costs comfort, leak and adherence, which is the usual reason titrated pressures are too high rather than too low.

### CPAP 7 with 28% oxygen

The airway stays open, at an index of 3.2, and the hypoxemia is corrected: mean sleep saturation 95.5%, time below 90% 1%, nadir 84%. Sleep PaCO₂ rises to 59.4 mmHg from 56.4 on pressure alone, the familiar cost of oxygen in a hypercapnic patient, and a modest one here because the airway is being splinted at the same time.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The oscillations disappear between the first and second night; the low baseline persists until oxygen is added. VentiVerse simulation output.*

**A note on the numbers.** The whole-night index hides the problem at 5 cmH₂O: 4.7 per hour overall, built from 29 per hour in REM, which occupies only about a fifth of the night. Any titration judged on a single summary number will under-pressurize the patient. Read the REM column.

<div style="page-break-before:always"></div>

## Results

**Table 1. The four nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | CPAP 5 | CPAP 7 | CPAP 10 | CPAP 7 + FiO₂ 28% |
|---|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 47 | 47 | 47 | 49 |
| **Awake PaO₂ (mmHg)** | 72 | 72 | 72 | 104 |
| **AHI (/h)** | 4.7 | 0.4 | 0.0 | 3.2 |
| **REM AHI (/h)** | 29 | 2 | 0 | 16 |
| **NREM AHI (/h)** | 0 | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 86.8 | 86.7 | 87.7 | 95.5 |
| **T90 (% of sleep)** | 81 | 86 | 71 | 1 |
| **Lowest SaO₂ (%)** | 65 | 67 | 68 | 84 |
| **Sleep PaCO₂ mean (mmHg)** | 55.8 | 56.4 | 55.3 | 59.4 |
| **Sleep PaCO₂ max (mmHg)** | 74 | 76 | 74 | 78 |


**Table 2. Against published measurements.**

| | CPAP 7 | Published |
|---|---|---|
| **AHI (/h)** | 0.4 | effective pressure 7.3 cmH₂O (de Miguel 2002) |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

De Miguel and colleagues titrated patients with overlap to a mean effective pressure of 7.3 cmH₂O, close to the 7 cmH₂O that cleared REM here, and found that six months of treatment improved daytime gas exchange [1]. The requirement to titrate against REM rather than against a whole-night average is standard in titration guidance, because pharyngeal critical pressure rises when REM atonia removes dilator tone [2]. That CPAP does not correct COPD hypoxemia, and that supplemental oxygen is added to it when hypoxemia persists, is the position taken in the overlap literature and in the long-term oxygen trials [3].

## Ventilation strategy: key takeaways

- **Titrate against REM.** At 5 cmH₂O the REM index was 29 per hour while the whole night read 4.7.
- **Stop at the pressure that clears it.** Seven cmH₂O cleared REM; 10 added nothing and costs adherence.
- **Pressure does not oxygenate this lung.** Time below 90% was 86% at 7 cmH₂O and 71% at 10.
- **Add oxygen to the open airway.** Time below 90% fell to 1% at 28%.
- **Watch the CO₂ when you add it.** Sleep PaCO₂ rose 3.0 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over four 8-hour recordings. Pressure is held constant through each night, as in a manual titration; auto-titrating algorithms, mask leak, mouth breathing and the adherence that decides real outcomes are not modeled.

## References

1. de Miguel J, Cabello J, Sánchez-Alarcos JM, Alvarez-Sala R, Espinós D, Alvarez-Sala JL. Long-term effects of treatment with nasal continuous positive airway pressure on lung function in patients with overlap syndrome. *Sleep Breath*. 2002;6(1):3–10. doi:10.1055/s-2002-23151
2. Kushida CA, Chediak A, Berry RB, et al. Clinical guidelines for the manual titration of positive airway pressure in patients with obstructive sleep apnea. *J Clin Sleep Med*. 2008;4(2):157–171.
3. Marin JM, Soriano JB, Carrizo SJ, Boldova A, Celli BR. Outcomes in patients with chronic obstructive pulmonary disease and obstructive sleep apnea: the overlap syndrome. *Am J Respir Crit Care Med*. 2010;182(3):325–331. doi:10.1164/rccm.200912-1869OC
