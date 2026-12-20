# Hypercapnic Overlap: When CPAP Fails

### 60-year-old, 100 kg male

## The patient

A 60-year-old man weighing 100 kg has overlap syndrome with an awake PaCO₂ near 57 mmHg: obstructive sleep apnoea on a lung that is already failing to clear CO₂ by day. Four nights are recorded: untreated, on CPAP 8 cmH₂O, on bilevel support with a backup rate, and on bilevel with oxygen.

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

### Untreated

An index of 72.8 per hour, a mean sleep saturation of 75.1%, the whole night below 90% and a nadir of 36%. Awake PaCO₂ is 57.0 mmHg and awake PaO₂ 58: this patient is in chronic respiratory failure before the night starts.

### CPAP 8 cmH₂O

In NREM the airway is held open: the NREM index falls from 57 to 0.3 per hour. In REM the score rises to 256 per hour. Opening the waveforms shows what those REM events are: shallow breaths through an open airway, not collapse. The pharynx is splinted and the patient is still not ventilating, because in REM his accessory muscles are silent and his diaphragm alone cannot move enough gas through an obstructed lung.

The consequence is in the CO₂ column: sleep PaCO₂ rises from 57.1 to 62.5 mmHg, peaking at 77, and the whole night is still below 90% saturation. This is CPAP failure, and it is the reason a hypercapnic patient should not simply be given the pressure that abolishes his apnoeas.

### Bilevel S/T 18 over 8, backup 14

Ten cmH₂O of pressure support and a minimum rate change the ventilation rather than the airway. Awake PaCO₂ falls from 57.0 to 43.3 mmHg and sleep PaCO₂ from 62.5 to 54.7. The delivered tidal volume through sleep is 501 mL at a rate of 15/min, with 30% of breaths delivered by the machine rather than triggered.

On room air the oxygenation is still poor: mean sleep saturation 87.4%, with 70% of the night below 90%. Ventilation and oxygenation are separate problems in this patient.

### Bilevel with 28% oxygen

Both are now treated: mean sleep saturation 96.1%, time below 90% 0%, nadir 90%, with awake PaCO₂ 43.4 and sleep PaCO₂ 55.8 mmHg. This is the setting a patient like this goes home on.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. On CPAP the NREM oscillations disappear and the REM blocks remain; on bilevel the CO₂ trace falls; only with oxygen does the saturation trace rise. VentiVerse simulation output.*

**A note on the numbers.** The event index stays high on bilevel, 11.6 per hour on the final night, and it should not be used to judge success here. The scoring rule counts any breath below 70% of the preceding two-minute median, and on pressure support in REM the device's own breath-to-breath variation crosses that threshold. The outcomes that matter on bilevel are the CO₂ and the oximetry: 55.8 mmHg and 0% of the night below 90%.

<div style="page-break-before:always"></div>

## Results

**Table 1. The four nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Room air | CPAP 8 | S/T 18/8, backup 14 | S/T 18/8 + FiO₂ 28% |
|---|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 57 | 56 | 43 | 43 |
| **Awake PaO₂ (mmHg)** | 58 | 59 | 70 | 101 |
| **AHI (/h)** | 72.8 | 36.2 | 14.1 | 11.6 |
| **REM AHI (/h)** | 135 | 256 | 113 | 127 |
| **NREM AHI (/h)** | 57 | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 75.1 | 79.9 | 87.4 | 96.1 |
| **T90 (% of sleep)** | 100 | 100 | 70 | 0 |
| **Lowest SaO₂ (%)** | 36 | 60 | 62 | 90 |
| **Sleep PaCO₂ mean (mmHg)** | 57.1 | 62.5 | 54.7 | 55.8 |
| **Sleep PaCO₂ max (mmHg)** | 71 | 77 | 76 | 80 |


**Table 2. Against published measurements.**

| | Room air | Published |
|---|---|---|
| **Awake PaCO₂ (mmHg)** | 57.0 | 58 (Mansfield 1999) |
| **Awake PaO₂ (mmHg)** | 58.0 | 55 (Mansfield 1999) |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Mansfield and Naughton described exactly this phenotype, obstructive apnoea with awake hypercapnia around 58 mmHg and hypoxemia around 55, and the requirement for ventilation rather than pressure alone [1]. Kuklisova and colleagues followed hypercapnic patients titrated onto CPAP and found that roughly a quarter failed to correct, with persistent nocturnal hypoventilation, and needed bilevel support [2]. The general principle, that continuous pressure treats collapse while a pressure difference treats hypoventilation, is the basis of the European recommendation to use bilevel ventilation when hypercapnia persists on CPAP [3].

## Ventilation strategy: key takeaways

- **CPAP can open the airway and still fail.** NREM index 0.3 per hour with sleep PaCO₂ rising to 62.5 mmHg.
- **REM events on CPAP may be hypoventilation, not collapse.** Look at the breaths, not the count.
- **A pressure difference and a backup rate treat the CO₂.** Sleep PaCO₂ fell 7.7 mmHg.
- **Add oxygen for the lung.** Time below 90% fell from 70% to 0%.
- **Judge bilevel by CO₂ and oximetry, not by the apnoea index.**

## Limitations

The results are VentiVerse simulation output from one deterministic patient over four 8-hour recordings. Event scoring uses a fixed tidal-volume and desaturation rule rather than full polysomnographic criteria, which is why the index remains high on pressure support. Mask leak, patient–ventilator asynchrony and adherence are not modeled.

## References

1. Mansfield D, Naughton MT. Effects of continuous positive airway pressure on lung function in patients with chronic obstructive pulmonary disease and sleep disordered breathing. *Respirology*. 1999;4(4):365–370. doi:10.1046/j.1440-1843.1999.00206.x
2. Kuklisova Z, Tkacova R, Joppa P, Wouters E, Sastry M. Severity of nocturnal hypoxia and daytime hypercapnia predicts CPAP failure in patients with COPD and obstructive sleep apnea overlap syndrome. *Sleep Med*. 2017;30:139–145. doi:10.1016/j.sleep.2016.02.012
3. Windisch W, Geiseler J, Simon K, Walterspacher S, Dreher M. German national guideline for treating chronic respiratory failure with invasive and non-invasive ventilation. *Respiration*. 2018;96(2):171–203. doi:10.1159/000488001
