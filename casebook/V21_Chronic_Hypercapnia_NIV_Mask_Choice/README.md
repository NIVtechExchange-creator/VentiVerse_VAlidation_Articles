# Chronic Hypercapnia: Does the Mask Matter?

### Study-average patient (Navalesi et al., 2000)

## The published patients

Navalesi and colleagues tried three interfaces in 26 stable hypercapnic patients who had never used NIV: a full-face mask, a nasal mask and nasal plugs. Each run lasted 30 minutes. NIV lowered PaCO₂ with every interface, but less with the nasal mask.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the adult stable hypercapnic COPD/chronic bronchitis preset: 63-year-old man, 78 kg, bicarbonate 32 mEq/L, room air. The cohort also included restrictive thoracic disease, which this preset does not represent. Pressure-assisted ventilation at S/T 16/4 with a backup rate of 12 and an inspiratory time of 1.0 s is assumed; the abstract gives no settings. A dual-limb circuit was used, so leak-port rebreathing plays no part.

In VentiVerse the three interfaces differ only in dead space: full-face (oronasal) mask +100 mL, nasal mask +50 mL, nasal plugs about 0 mL. With a dual-limb circuit the mask has no leak port, so EPAP does not flush its volume and all of it counts as dead space. The model has no mouth leak with a nasal interface.

![Settings](fig_settings.png)

*Figure 2. The four runs.*

## What happened

Breathing spontaneously (run A) the patient takes 319 mL breaths at 19/min, with PaCO₂ 56.9 mmHg.

On S/T 16/4, PaCO₂ falls to 52.3 mmHg with the full-face mask, 52.0 with the nasal mask and 52.0 with nasal plugs. Tidal volume is 480, 462 and 448 mL.

> **Note.** The full-face mask adds the most dead space: VD/VT is 54% against 43% with plugs. PaCO₂ still ends up the same, because the patient's CO₂ drive makes up the difference: with the full-face mask he triggers 39% of breaths instead of 12%, and takes larger breaths. In the patients the nasal mask did worse because air escapes through the open mouth, which reduces the delivered tidal volume. VentiVerse does not model mouth leak in S/T mode, so it cannot reproduce that effect.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| PaCO₂, spontaneous (mmHg) | 59.2 ± 10.9 | 56.9 |
| pH, spontaneous | 7.38 ± 0.04 | 7.37 |
| PaCO₂, full-face mask (mmHg) | 49.5 ± 9.4 | 52.3 |
| PaCO₂, nasal plugs (mmHg) | 49.7 ± 8 | 52.0 |
| PaCO₂, nasal mask (mmHg) | 52.4 ± 11 | 52.0 |
| Best interface for CO₂ | Full-face mask or plugs | No difference (within 0.3 mmHg) |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. PaCO₂ spontaneous and with each interface. Published values are means ± SD of 26 patients; VentiVerse values are means of minutes 10–30. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 10–30 of each run. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | VE (L/min) | VD/VT (%) | Triggered (%) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) |
|---|---|---|---|---|---|---|---|---|
| A, spontaneous | 319 | 19.1 | 6.1 | 60 | 100 | 56.9 | 7.37 | 54 |
| B, full-face mask | 480 | 13.0 | 6.3 | 54 | 39 | 52.3 | 7.40 | 57 |
| C, nasal mask | 462 | 12.4 | 5.8 | 48 | 23 | 52.0 | 7.41 | 57 |
| D, nasal plugs | 448 | 12.1 | 5.4 | 43 | 12 | 52.0 | 7.41 | 57 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first 10 minutes. VentiVerse simulation output.*

## What the validation shows

- **The baseline agrees:** the preset's spontaneous PaCO₂ is within the published spread.
- **NIV lowers PaCO₂ with every interface,** as published.
- **The ranking of interfaces does not agree.** In the model the interfaces differ only in dead space, and the patient's drive cancels that. The patients' ranking reflects mouth leak with the nasal mask, which the model lacks in S/T mode.

## Limitations

One average COPD patient stands in for 26 patients with obstructive or restrictive disease. Settings were assumed. Interfaces differ only in dead space; mouth and mask leak, comfort and tolerance are not modelled. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Navalesi P, Fanfulla F, Frigerio P, Gregoretti C, Nava S. Physiologic evaluation of noninvasive mechanical ventilation delivered with three types of masks in patients with chronic hypercapnic respiratory failure. *Crit Care Med*. 2000;28(6):1785–90. PMID 10890620
