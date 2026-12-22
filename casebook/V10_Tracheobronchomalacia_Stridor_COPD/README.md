# Tracheobronchomalacia: Stridor and Respiratory Failure

### A single published patient (de Mello et al., 2012)

## The published patient

De Mello and colleagues described an 81-year-old former smoker with COPD (FEV₁ 60%, Tiffeneau index 54%) and silicosis, admitted with cough, purulent sputum, stridor and respiratory failure. His arterial gas showed hypoxaemia with hypocapnia: pH 7.43, PaO₂ 56 mmHg, PaCO₂ 30.9 mmHg, HCO₃⁻ 20 mmol/L, SaO₂ 90.5%. CT showed marked collapse of the middle third of the trachea, and bronchoscopy confirmed tracheobronchomalacia. CPAP did not bring a good response; he improved after a Dumon Y stent [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

Tracheobronchomalacia (TBM) is softening of the supporting cartilage of the trachea and main bronchi, so that the airway narrows excessively when pressure outside it exceeds pressure inside it. During forced expiration and cough, the expiratory muscles raise pleural pressure far above atmospheric pressure, and beyond the equal pressure point a compliant central airway is compressed.

Collapse is therefore a property of the breathing maneuver as well as of the airway. In the model, collapse at quiet breathing did not change awake PaCO₂: the blood gases are set by the coexisting lung disease, not by tidal collapse.

*From Chapter 54 (Tracheobronchomalacia).*

<div style="page-break-before:always"></div>

## From the paper to the model

He was entered on the TBM-with-COPD preset, whose central airway can collapse by up to 90%, as an 81-year-old man of 170 cm and 70 kg (not published), with his published bicarbonate of 20 mmol/L. An active expiratory effort of 10 cmH₂O stands for a breathless patient pushing air out; it was not measured. Run B adds CPAP 8 by full-face mask; his CPAP pressure was not published. Run C removes the collapsible segment, the model's stand-in for a stent that holds the trachea open. All runs are on room air; the oxygen he was receiving at the time of his gas was not stated.

![Settings](fig_settings.png)

*Figure 2. The runs simulated. Each lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

Unsupported (run A), his trachea collapses by 87% at its narrowest in each breath and by 54% at end-expiration. Awake, PaCO₂ is 40.0 mmHg and PaO₂ 95 mmHg; he had 30.9 and 56.

CPAP 8 (run B) reduces end-expiratory collapse to 26%, but the gases do not change (PaCO₂ 40.2, PaO₂ 94 mmHg). Removing the collapse altogether (run C) gives PaCO₂ 40.6 and PaO₂ 94 mmHg.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at the start of each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on the pH.** The model's pH is 7.31, against his 7.43. His bicarbonate of 20 was the kidney's answer to a PaCO₂ near 31. The model breathes to a PaCO₂ near 40, so the same bicarbonate gives an acidosis.

## Published versus VentiVerse

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Awake values in hour 2 of each run against his published gas (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. Collapse is 0 in run C because the segment is removed. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Peak collapse (%) | End-exp. collapse (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 40.0 | 95 | 7.31 | 96.8 | 13 | 423 | 87 | 54 |
| A, asleep | 47.8 | 87 | 7.25 | 94.7 | 14 | 341 | 87 | 55 |
| B, awake | 40.2 | 94 | 7.31 | 96.7 | 13 | 426 | 74 | 26 |
| B, asleep | 48.0 | 86 | 7.25 | 94.5 | 14 | 347 | 75 | 26 |
| C, awake | 40.6 | 94 | 7.31 | 96.7 | 13 | 413 | 0 | 0 |
| C, asleep | 49.6 | 85 | 7.23 | 94.0 | 15 | 321 | 0 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs A–C. VentiVerse simulation output.*

## What the validation shows

- **The model reproduces the collapse and the splint.** The trachea collapses by more than half at end-expiration, and CPAP 8 halves that.
- **The model does not reproduce his blood gas.** It is neither hypoxaemic nor hypocapnic. Collapse, CPAP and its removal leave the gases unchanged, because in the model the airway narrows only in expiration and the lungs still empty.
- **His failure came from what the model leaves out.** Purulent secretions trapped behind a collapsing trachea, the infection with crackles, and the work and distress of stridor are not modelled. These are the likely causes of his hypoxaemia and hyperventilation, and the reason a stent, which also lets secretions clear, helped where CPAP did not.

## Limitations

Height, weight, the expiratory effort, the CPAP pressure and the inspired oxygen were assumed. The stent is represented by removing the collapsible segment. Secretions, infection and stridor work are not modelled. The values are VentiVerse simulation output from deterministic patients.

## References

1. de Mello RA, Magalhães A, Vilas-Boas AJ. Stridor and respiratory failure due to tracheobronchomalacia: case report and review of the literature. *Sao Paulo Med J*. 2012;130(1):61–64. PMID 22344362
