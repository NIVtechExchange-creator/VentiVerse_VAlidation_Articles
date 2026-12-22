# End-Stage Pulmonary Fibrosis on the Ventilator

### Study-average patient (Nava and Rubini, 1999)

## The published patients

Nava and Rubini measured the mechanics of seven patients with end-stage idiopathic pulmonary fibrosis who had been intubated for acute respiratory failure. The lungs were very stiff, the airways had raised resistance, and there was no intrinsic PEEP. The patients breathed fast and shallow, and were hypercapnic.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

IPF is a chronic, progressive fibrosing interstitial pneumonia of unknown cause, limited to the lungs, occurring mainly in adults over 60. Fibrosis replaces distensible lung with stiff tissue and obliterates alveoli. Static lung compliance is low, airway resistance is normal or low for lung volume, and the chest wall is normal. FVC and TLC fall, and the FEV₁/FVC ratio is normal or high.

The lung loses alveolar–capillary surface, and DLCO is reduced in almost every patient. Resting hypoxemia is mostly a V/Q problem that oxygen corrects, while exertional desaturation adds a diffusion limit. The small, stiff lung is ventilated with a rapid, shallow pattern, and the physiological dead-space fraction is raised.

*From Chapter 35 (Idiopathic Pulmonary Fibrosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the adult IPF preset at the end-stage point of its progression (FVC about 14% predicted): 68-year-old man, 65 kg. At that point the app gives lung compliance 21.7 mL/cmH₂O, chest-wall compliance 186 mL/cmH₂O and airway resistance 13.5 cmH₂O/L/s. The lung stiffness and resistance were calibrated to this paper, so they are not independent tests. The breathing pattern and blood gases are.

The pressure-support levels, PEEP, backup rate, inspiratory time, FiO₂ 40%, bicarbonate 24 mEq/L and an 8.0 mm tube are assumptions; the abstract gives no settings. Each run lasted 1 hour, awake.

![Settings](fig_settings.png)

*Figure 2. The three runs.*

## What happened

On pressure support 10 with PEEP 5 (run A) the patient takes 273 mL breaths (4.2 mL/kg) at 30/min, with PaCO₂ 50.1 mmHg and pH 7.29. Intrinsic PEEP is 0.6 cmH₂O.

> **Note.** The tidal volume is small and the rate is high, as published. With a respiratory-system elastance of 51 cmH₂O/L, each cmH₂O of pressure adds only about 19 mL. The short time constant of a stiff lung empties it quickly, so there is no air trapping despite the fast rate.

Raising pressure support to 15 (run B) adds 32 mL per breath and lowers PaCO₂ to 42.9 mmHg. Pressure support 20 with PEEP 10 (run C) lowers it to 38.8 mmHg and slows the rate to 20/min, but at a peak pressure of 30 cmH₂O.

> **Note.** Because almost all of the stiffness is in the lung, most of that 30 cmH₂O is transpulmonary pressure that stretches the fibrotic lung. PEEP 10 adds to the peak one for one. PaO₂ barely changes across the three runs (160–165 mmHg), because the model's hypoxaemia in IPF comes from V/Q mismatch, not from collapsed lung that PEEP could open.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Static Ers (cmH₂O/L) | 51.9 ± 8.0 | 51.4 (calibrated) |
| Static EL (cmH₂O/L) | 46.1 ± 8.1 | 46.0 (calibrated) |
| Resistance (cmH₂O/L/s) | 13.7 ± 3.5 | 13.5 (calibrated) |
| Intrinsic PEEP (cmH₂O) | Negligible | 0.6 |
| Respiratory rate (/min) | 35.1 ± 8.8 | 29.8 (run A) |
| Tidal volume (mL/kg) | 3.4 ± 0.2 | 4.2 (run A) |
| PaCO₂ (mmHg) | 63.3 ± 6.2 | 50.1 (run A) |
| pH | 7.28 ± 0.02 | 7.29 (run A) |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Mechanics and breathing pattern. Published values are means ± SD of seven patients; VentiVerse breathing pattern is run A, minutes 10–60. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 10–60 of each run. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | PIP (cmH₂O) | iPEEP (cmH₂O) | Effort (%) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) |
|---|---|---|---|---|---|---|---|---|
| A, PS 10/PEEP 5 | 273 | 29.8 | 15 | 0.6 | 18 | 50.1 | 7.29 | 160 |
| B, PS 15/PEEP 5 | 305 | 28.6 | 20 | 0.7 | 12 | 42.9 | 7.36 | 164 |
| C, PS 20/PEEP 10 | 382 | 19.9 | 30 | 0.1 | 9 | 38.8 | 7.40 | 165 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first 10 minutes. VentiVerse simulation output.*

## What the validation shows

- **Mechanics match by calibration,** including the small chest-wall share, and the model reproduces the published absence of intrinsic PEEP without being tuned for it.
- **The pattern agrees:** fast, shallow breathing at about 4 mL/kg.
- **The model is less hypercapnic** (50.1 against 63.3 mmHg) and breathes slightly slower and deeper. The settings, sedation and acute illness that led to intubation were not reported; a larger dead space or CO₂ production in the acute illness would also raise PaCO₂.
- **More pressure lowers PaCO₂ only at high peak pressure.** In a lung this stiff, the cost of normocapnia is a peak near 30 cmH₂O.

## Limitations

One average patient stands in for seven. Ventilator settings, FiO₂ and bicarbonate were assumed. The model has no acute exacerbation (new diffuse alveolar damage) on top of the fibrosis, and the mechanics were calibrated to this study. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Nava S, Rubini F. Lung and chest wall mechanics in ventilated patients with end stage idiopathic pulmonary fibrosis. *Thorax*. 1999;54(5):390–5. PMID 10212101
