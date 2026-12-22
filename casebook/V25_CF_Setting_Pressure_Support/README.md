# Cystic Fibrosis: Setting Noninvasive Pressure Support

### Study-average patient (Fauroux et al., 2004)

## The published patients

How much pressure support does a child with cystic fibrosis need? Fauroux and colleagues set it twice in each of 10 young patients: once at the bedside, from breathing rate, saturation and comfort, and once from oesophageal and gastric pressures. Both settings unloaded the diaphragm by more than two-thirds.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Cystic fibrosis causes thick airway secretions, bronchiectasis and progressive airflow obstruction. In advanced disease the respiratory muscles carry a heavy load, and noninvasive pressure support is used to unload them, during sleep, exacerbations and airway clearance.

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the pediatric moderate CF preset: 12-year-old boy, 32 kg, bicarbonate 29 mEq/L, room air (the same patient as V16). The abstract does not give the pressures used, so pressure support was stepped from 6 to 18 cmH₂O over EPAP 4, with a backup rate of 10, inspiratory time 0.9 s and a nasal mask (all assumed). Each run is 2 hours awake.

![Settings](fig_settings.png)

*Figure 2. The five runs.*

## What happened

Breathing spontaneously the child takes 168 mL breaths at 35.0/min, with PaCO₂ 55.8 mmHg and SaO₂ 91.2%.

Each step of pressure support makes the breaths larger and slower, and effort falls: by 25% at PS 6, 42% at PS 10, 51% at PS 14 and 61% at PS 18. SaO₂ rises to 94.4%.

> **Note.** Spontaneously the child breathes fast and shallow (35/min, VD/VT 62%): most of each small breath stays in the airways. Pressure support enlarges the breath, so less of it is dead space (VD/VT 35% at PS 18) and the same CO₂ is cleared with fewer breaths.

A clinician setting the pressure by breathing rate would stop near PS 14, where the rate is 17.6/min; effort there is 51% lower than spontaneous.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake, early in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Effort reduction, clinical setting | 71% (PTPdi 450 → 129) | 51% at PS 14 (rate-based choice) |
| Effort reduction, invasive setting | 77% (PTPdi 450 → 104) | 61% at PS 18 (highest tested) |
| Breathing pattern | Changed | Rate 35 → 13/min, VT 168 → 331 mL |
| Oxygen saturation | Improved | 91.2 → 94.4% |

![Effort, rate and saturation](fig_compare.png)

*Figure 4. Left: fall in effort with each pressure-support level, against the published fall in diaphragm pressure-time product. Right: breathing rate and SaO₂. VentiVerse simulation output.*

## Results

**Table 1. Means of hour 2 (awake). VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | Triggered (%) | Effort (%) | VD/VT (%) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|
| A, spontaneous | 168 | 35.0 | 100 | 34 | 62 | 55.8 | 7.33 | 91.2 |
| B, PS 6 | 201 | 27.5 | 100 | 26 | 56 | 51.4 | 7.36 | 92.8 |
| C, PS 10 | 219 | 24.3 | 100 | 20 | 52 | 48.9 | 7.38 | 93.7 |
| D, PS 14 | 266 | 17.6 | 100 | 17 | 43 | 47.2 | 7.40 | 94.2 |
| E, PS 18 | 331 | 12.6 | 86 | 13 | 35 | 46.5 | 7.40 | 94.4 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath. VentiVerse simulation output.*

## What the validation shows

- **The direction agrees:** pressure support unloads the muscles, slows and deepens breathing and raises saturation.
- **The size is smaller:** the model reaches 61% unloading at PS 18, against 71–77% in the children.
- **Why:** the model's effort falls only as far as CO₂ falls. Its breathing drive responds only to CO₂ and oxygen, so once PaCO₂ is near 46 mmHg the child keeps contributing. Dyspnoea, stretch receptors and the cortical drive that the ventilator also relieves are not modelled.

## Limitations

The model effort is the patient's inspiratory pressure as a percentage of maximum, not the diaphragm pressure-time product, so the reductions are compared, not the absolute values. The pressures, trigger and cycling settings used in the study are not in the abstract; those in the model are assumed. VentiVerse does not model asynchrony or comfort, which were the main differences between the two published methods.

## References

1. Fauroux B, Nicot F, Essouri S, Hart N, Clément A, Polkey MI, Lofaso F. Setting of noninvasive pressure support in young patients with cystic fibrosis. *Eur Respir J*. 2004;24(4):624–30. PMID 15459142
