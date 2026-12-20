# Chronic Bronchitis and the First Home NIV Prescription

### 63-year-old, 78 kg male


## The patient

The patient is 63 and weighs 78 kg. He has chronic bronchitis with a daily productive cough, an FEV₁ of about 35% of predicted and ankle edema. He is stable, between exacerbations. On room air his PaCO₂ is 58 mmHg, bicarbonate 32, pH 7.36 and SaO₂ 83%. He is starting home bilevel NIV.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The physiological studies of NIV in stable hypercapnic COPD give a target for the first prescription. Navalesi et al. lowered PaCO₂ by about 10 mmHg with pressure support in chronic hypercapnic respiratory failure [1], Díaz et al. found a similar fall with reduced hyperinflation after three weeks of NIV [2], and Vitacca et al. showed that settings titrated to the patient's own physiology unloaded the muscles better than settings chosen clinically [3]. The case asks for a fall in PaCO₂ toward 8–10 mmHg without over-ventilating him.

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried.*

## What happened

### Attempt A: start low to get him used to the mask

The home-ventilation nurse starts gently, IPAP 12, EPAP 4, backup 10, so that he will accept the mask. After two hours PaCO₂ was 52.9 mmHg, a fall of about 5 mmHg, and SaO₂ 87%.

On the gas alone the low setting looks almost as good as anything that followed. The difference was in the work: he triggered 97% of his breaths and his inspiratory effort was 16.7% of his maximum, seven times that on the next working setting. At 8 cmH₂O of pressure support the machine helped him breathe but did not take the load off.

### Attempt B: high intensity from the start

The registrar has read the high-intensity NIV trials and sets IPAP 20, EPAP 5, backup 14 from the first night. The ventilator took over every breath: no breaths were triggered by the patient, PaCO₂ fell to 39.6 mmHg and pH rose to 7.52. With a bicarbonate of 32 held by his kidneys, the drop was too far and too fast. High-intensity NIV is reached by titration over days, not prescribed on the first night.

### Attempt C: the published approach

IPAP 16, EPAP 4 and backup 12 gave PaCO₂ 52.1 mmHg and pH 7.41 at two hours. Effort fell to 2.3% of his maximum and only 14% of breaths were triggered by the patient, so the backup rate was doing much of the breathing.

### Attempt D: the same support with a lower backup

At IPAP 16 and EPAP 4 with the backup lowered to 8, PaCO₂ was 51.8 mmHg. He triggered 49% of his breaths, breathed more slowly (9.6/min) and more deeply (539 mL), and his effort was 7.8% of maximum. For about the same PaCO₂ he kept control of half his breathing.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 12/4, backup 10 and at Attempt C: S/T 16/4, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, mean of the last 30 minutes of each 2-hour blind run.** "Triggered" is the percentage of breaths started by the patient.

| Run | IPAP/EPAP, backup | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Minute ventilation (L/min) | Triggered (%) | Effort (% max) | Intrinsic PEEP (cmH₂O) |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 12/4, 10 | 52.9 | 7.40 | 87.0 | 13.5 | 430 | 5.8 | 97 | 16.7 | 2.4 |
| B | 20/5, 14 | 39.6 | 7.52 | 94.5 | 14.0 | 524 | 7.3 | 0 | 0 | 3.5 |
| C | 16/4, 12 | 52.1 | 7.41 | 87.6 | 12.1 | 460 | 5.6 | 14 | 2.3 | 2.4 |
| D | 16/4, 8 | 51.8 | 7.41 | 87.8 | 9.6 | 539 | 5.3 | 49 | 7.8 | 1.9 |

All runs used room air and an inspiratory time of 1.2 s.


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 12/4, backup 10; B = S/T 20/5, backup 14; C = S/T 16/4, backup 12; D = S/T 16/4, backup 8. VentiVerse simulation output.*

## How this compares with real patients

The published falls in PaCO₂ with NIV in stable hypercapnic COPD were about 8–10 mmHg [1,2]. In these two-hour runs the simulated fall was about 6 mmHg at IPAP 16 (attempts C and D) and reached its plateau within the first 10 minutes. That is smaller than the published falls, which were measured after longer use. The case's own notes report a larger fall at backup 12 than this run produced, so the case notes and the current code disagree; the numbers here are from the current code.

The pattern of unloading agrees with Vitacca et al.: higher pressure support lowered the patient's effort much more than it lowered his PaCO₂ [3]. Chapter 42 compares the chronic bronchitis preset with these studies.

## Ventilation strategy: key takeaways

- Judge a NIV setting on the patient's effort as well as the PaCO₂. Low pressure can give a similar gas with several times the work.
- In a patient whose bicarbonate is adapted to hypercapnia, a large backup rate and high IPAP can over-ventilate within hours.
- A backup rate at or above the patient's own rate turns assisted breathing into controlled breathing. Lower it if the goal is for him to keep triggering.
- Reach high-intensity settings by titration over several nights, not on the first night.
- His SaO₂ stayed at 87–88% on room air in most runs; the oxygen prescription is the next case.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over two hours per run, awake. Changes over weeks of NIV, such as reduced hyperinflation and a reset of the respiratory controller, were not modeled, so the comparison with studies of several weeks is approximate.

## References

1. Navalesi P, Fanfulla F, Frigerio P, Gregoretti C, Nava S. Physiologic evaluation of noninvasive mechanical ventilation delivered with three types of masks in patients with chronic hypercapnic respiratory failure. *Critical Care Medicine*. 2000;28(6):1785–1790. doi:10.1097/00003246-200006000-00015
2. D\'iaz O, Bégin P, Torrealba B, Jover E, Lisboa C. Effects of noninvasive ventilation on lung hyperinflation in stable hypercapnic COPD. *European Respiratory Journal*. 2002;20(6):1490–1498. doi:10.1183/09031936.02.00034402
3. Vitacca M, Nava S, Confalonieri M, Bianchi L, Porta R, Clini E, Ambrosino N. The appropriate setting of noninvasive pressure support ventilation in stable COPD patients. *Chest*. 2000;118(5):1286–1293. doi:10.1378/chest.118.5.1286
