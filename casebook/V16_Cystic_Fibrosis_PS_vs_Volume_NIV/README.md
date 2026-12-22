# Children With Cystic Fibrosis: Pressure Support or Volume Ventilation?

### Study-average patient (Fauroux et al., 2001)

## The published patients

Fauroux and colleagues studied eight children with cystic fibrosis and chronic respiratory failure who had never used NIV. Awake and stable, each tried two home ventilators for 20 minutes: one in pressure support, the other in assist-control with a volume target (AC/VT). Esophageal and gastric pressures measured how hard the diaphragm worked. Both modes made the breaths bigger without changing the rate, and both cut the work of breathing by more than half. AC/VT unloaded the muscles more, mainly because three children stopped triggering and let the ventilator breathe for them.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Cystic fibrosis is an inherited disease of the CFTR anion channel. In the airways, loss of CFTR function dehydrates the surface liquid and impairs mucus clearance. Thick mucus plugs the small airways, chronic infection and neutrophilic inflammation follow, and the airway walls are progressively destroyed.

As FEV₁ falls the lungs become stiffer, and breathing becomes rapid and shallow. More of each breath is dead space, so alveolar ventilation falls even when minute ventilation is unchanged. Resting energy expenditure is also raised. Sleep, especially REM sleep, unmasks the failing balance first, and daytime hypercapnia follows.

*From Chapter 44 (Cystic Fibrosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the Pediatric cystic fibrosis preset: 12-year-old boy, 32 kg, airway resistance three times the pediatric baseline, bicarbonate 29 mEq/L. The pressures, volume target, backup rates and inspiratory times are assumptions; the abstract does not give them. Each run lasted 1 hour, awake on room air; minutes 10–30 are analysed to match the 20-minute trials. Work of breathing per litre is the model's inspiratory work per breath divided by tidal volume.

![Settings](fig_settings.png)

*Figure 2. The three runs.*

## What happened

Breathing on his own (run A) the model patient takes 166 mL breaths at 33/min, with PaCO₂ 54.7 mmHg and work of breathing 1.51 J/L.

On pressure support 10 over PEEP 4 (run B) VT rises to 219 mL and work falls to 0.92 J/L. On AC/VT 320 mL (run C) work falls further, to 0.31 J/L, and 26% of breaths are delivered by the ventilator without a trigger.

> **Note.** The baseline is more hypercapnic than the cohort (PaCO₂ 54.7 against 46.1 ± 2.5). The preset represents more advanced disease, with fast, shallow breathing (33/min) through narrowed airways.

> **Note.** The rate falls on both modes (24 and 13/min), whereas the children's rate did not change. In the model, a lower PaCO₂ reduces the drive and so the rate; the children's rate may also have been held by airway stretch receptors and the 20-minute duration, which the model does not include.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Baseline PaCO₂ (mmHg) | 46.1 ± 2.5 | 54.7 |
| Baseline PaO₂ (mmHg) | 57.5 ± 7.5 | 71 |
| WOB, spontaneous (J/L) | 1.83 ± 0.12 | 1.51 |
| WOB, pressure support (J/L) | 0.75 ± 0.30 | 0.92 |
| WOB, AC/VT (J/L) | 0.48 ± 0.32 | 0.31 |
| Tidal volume on NIV | Increased | Increased |
| Respiratory rate on NIV | Unchanged | Fell |
| Triggering on AC/VT | Stopped in 3 of 8 | 26% untriggered breaths |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Work of breathing per litre and respiratory rate, minutes 10–30. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 10–30 of each run. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | Triggered (%) | Effort (%) | WOB (J/L) | PaCO₂ (mmHg) | PaO₂ (mmHg) | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|
| A, spontaneous | 166 | 32.7 | 100 | 32 | 1.51 | 54.7 | 71 | 91.8 |
| B, PS 10/PEEP 4 | 219 | 24.1 | 100 | 20 | 0.92 | 48.7 | 74 | 93.7 |
| C, AC/VT 320 mL | 320 | 13.3 | 74 | 12 | 0.31 | 46.7 | 75 | 94.3 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first minute. VentiVerse simulation output.*

## What the validation shows

- **Work of breathing agrees in order and size.** Spontaneous > pressure support > AC/VT, and each model value is within about 1 SD of the published mean except spontaneous breathing, which is lower.
- **Tidal volume rises on both modes,** as published.
- **The rate does not.** The model's rate falls with PaCO₂; the children's did not.
- **The baseline is too sick:** the preset is about 9 mmHg more hypercapnic and better oxygenated than the cohort.

## Limitations

One average patient stands in for eight children. Ventilator settings were assumed. The model's work of breathing is its own calculation from simulated pressures, not an esophageal measurement, and it does not compute the pressure–time product. Secretions and airway clearance are not modelled. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Fauroux B, Louis B, Hart N, et al. In vivo physiologic comparison of two ventilators used for domiciliary ventilation in children with cystic fibrosis. *Crit Care Med*. 2001;29(11):2097–105. PMID 11700403
