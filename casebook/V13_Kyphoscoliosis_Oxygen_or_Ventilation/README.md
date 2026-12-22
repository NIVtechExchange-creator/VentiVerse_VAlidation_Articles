# Kyphoscoliosis With Chronic Respiratory Failure: Oxygen or Ventilation?

### Two study-average patients (Buyse et al., 2003)

## The published patients

Buyse and colleagues reviewed every patient with kyphoscoliosis and chronic respiratory failure who started home treatment in Leuven between 1990 and 2002. Fifteen started long-term oxygen (LTO). Eighteen started oxygen plus nocturnal nasal ventilation (nNIPPV). The ventilated group was worse at the start: VC 32% against 40% predicted, PO₂ 44 against 50 mmHg and PCO₂ 60 against 55 mmHg. After treatment, the ventilated group breathing air had a PO₂ 54% higher, a PCO₂ 21% lower, VC 47% higher and MIP 33% higher. The oxygen group did not improve. One-year survival was 100% with ventilation and 66% with oxygen alone.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Kyphoscoliosis combines lateral curvature and rotation of the spine with excessive posterior curvature. Respiratory failure becomes likely when the thoracic Cobb angle exceeds about 100° or the vital capacity falls below about 1–1.5 L.

The deformed rib cage is stiff and the inspiratory muscles work at a mechanical disadvantage. Respiratory-system and chest-wall compliance fall as the angle increases, and late in the disease the lung is stiff too: compressed, atelectatic and growth-limited. Inspiratory muscle strength is reduced, and hypoventilation appears first in sleep before daytime hypercapnia develops.

*From Chapter 34 (Kyphoscoliosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

Each group was entered as one average patient on the adult kyphoscoliosis preset, using its FVC severity scale: 40% for the oxygen group and 32% for the ventilated group. The scale sets lung and chest-wall compliance and MIP 56 cmH₂O at these levels; the paper gives no baseline MIP. Age is the group mean; sex (male), height 170 cm and weight 65 kg were assumed. Bicarbonate was 29 and 31 mEq/L, the scale's values at these levels. The oxygen flow (2 L/min) and the bilevel settings (S/T 15/4, backup 14) were not published and were assumed.

![Settings](fig_settings.png)

*Figure 2. The nights simulated. Each lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

The oxygen-group patient (night A) has an awake PaCO₂ of 53.9 mmHg and PaO₂ 80 mmHg. On oxygen 2 L/min (night B), saturation is corrected but sleep PaCO₂ rises from 58.7 to 66.9 mmHg.

> **Note.** Oxygen removes the hypoxic part of the drive to breathe. The sleeping rate falls from 19 to 13/min with almost no change in tidal volume, so alveolar ventilation falls and CO₂ rises.

The ventilated-group patient (night C) is worse: awake PaCO₂ 57.4 mmHg, PaO₂ 75 mmHg, and saturation below 90% for 13% of sleep. On S/T 15/4 (night D), awake PaCO₂ is 40.0 and sleep PaCO₂ 35.8 mmHg, 38% below his unsupported awake value.

> **Note.** This is over-ventilation. With pressure support 11 cmH₂O the patient stops triggering (0% triggered breaths): every breath is a backup breath at 14/min with a tidal volume of 412 mL, against 253 mL unsupported. In the model, the response to support is steep once the patient stops triggering, so a small change in pressure moves PaCO₂ a lot.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at the start of each night: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Group | Value | Published | VentiVerse (awake, air) |
|---|---|---|---|
| LTO | PCO₂ (mmHg) | 55 ± 7 | 53.9 |
| LTO | PO₂ (mmHg) | 50 ± 7 | 80 |
| nNIPPV | PCO₂ (mmHg) | 60 ± 8 | 57.4 |
| nNIPPV | PO₂ (mmHg) | 44 ± 8 | 75 |
| nNIPPV | PCO₂ change on ventilation | −21% (after treatment, awake) | -38% (asleep on S/T vs awake unsupported) |

![Published versus VentiVerse, awake](fig_compare.png)

*Figure 4. Awake PaCO₂ and PaO₂ of the two group patients on air. VentiVerse simulation output.*

![Published versus VentiVerse, asleep](fig_compare2.png)

*Figure 5. Sleep PaCO₂ and saturation on oxygen (B), on air (C) and on bilevel (D). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | SaO₂ (%) | Time SaO₂ <90% (%) | RR (/min) | VT (mL) | Triggered (%) | FVC (% pred.) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 53.9 | 80 | 94.1 | 0 | 16 | 311 | 100 | 41 |
| A, asleep | 58.7 | 74 | 91.9 | 7 | 19 | 263 | 100 | 41 |
| B, awake | 57.3 | 120 | 98.0 | 0 | 14 | 330 | 100 | 41 |
| B, asleep | 66.9 | 115 | 97.0 | 0 | 13 | 290 | 100 | 41 |
| C, awake | 57.4 | 75 | 92.9 | 0 | 18 | 289 | 100 | 33 |
| C, asleep | 61.3 | 71 | 90.8 | 13 | 20 | 253 | 100 | 33 |
| D, awake | 40.0 | 92 | 97.7 | 0 | 14 | 428 | 0 | 33 |
| D, asleep | 35.8 | 96 | 98.3 | 0 | 14 | 412 | 0 | 33 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of nights A–D. VentiVerse simulation output.*

## What the validation shows

- **PaCO₂ agrees.** Both group patients fall inside the published PCO₂ spread, and the lower-VC patient is the more hypercapnic, as published.
- **PaO₂ does not.** The model's PaO₂ is 25–30 mmHg above the published values. The model has no basal atelectasis or V/Q mismatch from the deformed chest, which lower PaO₂ in these patients.
- **Oxygen corrects saturation but not CO₂.** On oxygen, sleep PaCO₂ rises, the reason the authors give for ventilation.
- **Ventilation lowers PaCO₂ more than published.** On the assumed S/T 15/4 the model falls 38% against Buyse's 21%. The two are not the same measurement: the model's fall is with the ventilator on, while Buyse's was measured off the ventilator after months, with VC and MIP improved. The model has no carry-over from night ventilation, and the published pressures are unknown.

## Limitations

The model patients are study averages. Sex, height, weight, baseline MIP, bicarbonate, oxygen flow and ventilator settings were assumed. The model has no carry-over effect of night ventilation on daytime gases, VC or muscle strength, and does not model survival. The values are VentiVerse simulation output from deterministic patients.

## References

1. Buyse B, Meersseman W, Demedts M. Treatment of chronic respiratory failure in kyphoscoliosis: oxygen or ventilation? *Eur Respir J*. 2003;22(3):525–8. PMID 14516146
