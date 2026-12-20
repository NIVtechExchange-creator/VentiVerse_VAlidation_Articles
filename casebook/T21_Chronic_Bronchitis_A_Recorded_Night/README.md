# Chronic Bronchitis: Four Recorded Nights

### 63-year-old, 78 kg male

## The patient

A 63-year-old man weighing 78 kg has the chronic-bronchitis form of chronic obstructive pulmonary disease: a productive cough, poorly ventilated lung units and chronic hypercapnia. Four nights are recorded: untreated, on 2 L/min of nasal oxygen, on bilevel ventilation with a backup rate, and on bilevel with oxygen added.

![Case vignette](fig_case_bw.png)

*Figure 1. The four recorded nights.*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The four nights, in the order they are read.*

## What happened

### Room air

Awake PaCO₂ is 58.5 mmHg and awake PaO₂ 53. Through sleep the mean saturation is 77.3%, the whole night lies below 90% and the nadir is 57%. Sleep PaCO₂ averages 63.4 mmHg and peaks at 78. The worst of it is in REM, when the accessory muscles that a bronchitic patient leans on lose tone and only the diaphragm is left.

### Nasal oxygen, 2 L/min

The saturation corrects: mean 92.2% through sleep, time below 90% down from 100% to 16%, nadir 80%. Ventilation does not: sleep PaCO₂ rises from 63.4 to 69.7 mmHg with a peak of 92, and awake PaCO₂ from 58.5 to 61.1. Oxygen does not add a single millilitre of ventilation; it removes part of the stimulus to breathe and unmasks poorly matched lung units that hypoxic vasoconstriction was keeping out of circuit.

### Bilevel S/T 16 over 4, backup 12, on room air

Twelve cmH₂O of pressure support with a minimum rate treats the ventilation: awake PaCO₂ falls to 46.2 mmHg and sleep PaCO₂ to 57.4, with a peak of 74. The delivered tidal volume through sleep is 423 mL at 13/min, with 26% of breaths given by the machine.

The oxygenation is barely better: mean sleep saturation 83.5%, with 99% of the night still below 90%. Pressure support moves air in and out; it does not fix the ventilation–perfusion mismatch of a bronchitic lung, and the patient remains hypoxemic on room air.

### Bilevel with 28% oxygen

Both problems are treated: mean sleep saturation 95.2%, time below 90% 3%, nadir 87%, sleep PaCO₂ 57.8 mmHg. Adding oxygen to a patient who is being ventilated costs almost nothing in CO₂, 0.4 mmHg here, because the backup rate prevents the hypoventilation that oxygen alone produced on the second night.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. Oxygen raises the saturation trace and the CO₂ trace together; bilevel lowers the CO₂ and leaves the saturation low; the last night corrects both. VentiVerse simulation output.*

**A note on the numbers.** The event index rises on the bilevel nights, 33.9 per hour on room air and 21.4 with oxygen, against 4.7 untreated. These are not obstructions: this patient's pharynx is normal. The scoring rule counts any breath that falls below 70% of the preceding two-minute median, and the breath-to-breath variation of pressure support in REM crosses that threshold. On a ventilated patient, read the CO₂ and the oximetry, not the index.

<div style="page-break-before:always"></div>

## Results

**Table 1. The four nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Room air | Nasal O₂ 2 L/min | S/T 16/4, backup 12 | S/T 16/4 + FiO₂ 28% |
|---|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 58 | 61 | 46 | 46 |
| **Awake PaO₂ (mmHg)** | 53 | 85 | 63 | 96 |
| **AHI (/h)** | 4.7 | 25.9 | 33.9 | 21.4 |
| **REM AHI (/h)** | 38 | 171 | 266 | 216 |
| **NREM AHI (/h)** | 0 | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 77.3 | 92.2 | 83.5 | 95.2 |
| **T90 (% of sleep)** | 100 | 16 | 99 | 3 |
| **Lowest SaO₂ (%)** | 57 | 80 | 66 | 87 |
| **Sleep PaCO₂ mean (mmHg)** | 63.4 | 69.7 | 57.4 | 57.8 |
| **Sleep PaCO₂ max (mmHg)** | 78 | 92 | 74 | 83 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

That nocturnal oxygen raises PaCO₂ in hypercapnic COPD, by reducing ventilation and worsening ventilation–perfusion matching, was shown directly by Robinson and colleagues using the multiple inert gas technique [1]. That ventilation rather than oxygen is what lowers the CO₂, and that the effect depends on using enough pressure to change tidal volume, is the finding of the high-intensity ventilation literature and of the trial by Köhnlein and colleagues, in which targeting a substantial fall in PaCO₂ improved survival [2,3]. Patients in those trials received oxygen as well; the two therapies answer different questions and the fourth night here is the usual home prescription.

## Ventilation strategy: key takeaways

- **Oxygen treats the saturation.** Time below 90% fell from 100% to 16%.
- **Oxygen alone raises the CO₂.** Sleep PaCO₂ rose 6.3 mmHg, peaking at 92.
- **Pressure support treats the CO₂ and not the lung.** Sleep PaCO₂ 57.4 mmHg with 99% of the night still below 90%.
- **Most hypercapnic bronchitic patients need both.** The last night gave 57.8 mmHg and 3% below 90%.
- **Oxygen is safe once ventilation is assured.** Adding it to bilevel cost 0.4 mmHg.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over four 8-hour recordings. Sputum retention and cough clearance, which drive exacerbations in this phenotype, are not modeled, nor are mask leak and adherence. Event scoring uses a tidal-volume and desaturation rule rather than full polysomnographic criteria.

## References

1. Robinson TD, Freiberg DB, Regnis JA, Young IH. The role of hypoventilation and ventilation-perfusion redistribution in oxygen-induced hypercapnia during acute exacerbations of chronic obstructive pulmonary disease. *Am J Respir Crit Care Med*. 2000;161(5):1524–1529. doi:10.1164/ajrccm.161.5.9904119
2. Windisch W, Kostić S, Dreher M, Virchow JC Jr, Sorichter S. Outcome of patients with stable COPD receiving controlled noninvasive positive pressure ventilation aimed at a maximal reduction of PaCO₂. *Chest*. 2005;128(2):657–662. doi:10.1378/chest.128.2.657
3. Köhnlein T, Windisch W, Köhler D, et al. Non-invasive positive pressure ventilation for the treatment of severe stable chronic obstructive pulmonary disease: a prospective, multicentre, randomised, controlled clinical trial. *Lancet Respir Med*. 2014;2(9):698–705. doi:10.1016/S2213-2600(14)70153-5
