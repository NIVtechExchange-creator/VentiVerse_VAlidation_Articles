# COPD Exacerbation: Does PEEP Add to Pressure Support?

### Study-average patient (Appendini et al., 1994)

## The published patients

Appendini and colleagues studied seven patients with an acute exacerbation of COPD, breathing through a face mask. Each was measured four ways: breathing alone, on CPAP, on pressure support of 10 cmH₂O, and on pressure support plus PEEP. CPAP and PEEP were set at 80–90% of the patient's own dynamic intrinsic PEEP. Pressure support raised ventilation and lowered diaphragm effort. Adding PEEP lowered the effort further, by 37%, because it offset the intrinsic PEEP the patient otherwise had to overcome before each breath could start.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

A COPD exacerbation is an acute worsening of dyspnea, cough and sputum, most often triggered by viral or bacterial infection. The physiological core is a sudden rise in airway resistance and expiratory flow limitation in a patient who already has little ventilatory reserve. The breathing pattern becomes rapid and shallow, expiration is cut short before the lung empties, and air is trapped. Trapped air raises end-expiratory lung volume, creates intrinsic PEEP and flattens the diaphragm, so each breath costs more effort while delivering less alveolar ventilation.

When the load exceeds the capacity of the respiratory muscles, PaCO₂ rises faster than the kidneys can buffer it and acute respiratory acidosis develops. Many patients with severe COPD live with a chronically raised PaCO₂ and a compensating bicarbonate. The clinical question is therefore whether the acute component is producing acidemia, and whether it is improving with treatment.

*From Chapter 41 (Acute Exacerbation of COPD).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the AECOPD preset: 65-year-old man, 72 kg, airway resistance four times normal with expiratory flow limitation, bicarbonate 33 mEq/L, FiO₂ 0.28. The study used an ICU-type ventilator, so the dual-limb circuit was selected, which has no CO₂ rebreathing. A 1994 face mask was oronasal (+100 mL dead space). FiO₂, backup rate and inspiratory time are assumptions. Each run lasted 1 hour, awake; minutes 20–60 are analysed.

**The choke point.** In flow-limited COPD the small airways collapse during expiration at a critical pressure, the choke point. External PEEP below that pressure replaces intrinsic PEEP without adding lung volume; PEEP above it inflates the lung further. Ranieri and colleagues found the threshold at about 85% of intrinsic PEEP [2]. The AECOPD preset has a choke point of 4 cmH₂O, chosen from that relation and from the intrinsic PEEP Brochard measured in mask-ventilated exacerbations (5.2 ± 3.7 cmH₂O) [3], not from Appendini's result. Figure 2 shows the check on controlled ventilation: total PEEP stays between 5.8 and 6.8 cmH₂O up to an external PEEP of 3, then rises to 7.8 at 5 and 9.8 at 7.

![Choke point check](fig_ladder.png)

*Figure 2. Controlled ventilation (VT 550 mL, 12/min) with external PEEP 0–7 cmH₂O. VentiVerse simulation output.*

Breathing alone, the model's intrinsic PEEP is 7.4 cmH₂O, so CPAP and PEEP were set at 6 cmH₂O, 81% of it, inside the published 80–90%.

![Settings](fig_settings.png)

*Figure 3. The four runs.*

## What happened

Breathing alone (run A) the patient takes 248 mL breaths at 30/min with PaCO₂ 67.4 mmHg; effort is 43% of maximum. Pressure support alone (run C) raises VT to 345 mL and lowers effort to 32% and PaCO₂ to 60.7. Adding PEEP 6 (run D) lowers intrinsic PEEP from 7.6 to 4.2 cmH₂O, effort to 24% and PaCO₂ to 57.1 mmHg.

> **Note.** Breathing alone, VT is low (248 mL), the rate is high (30/min) and air is trapped, with an intrinsic PEEP of 7.4 cmH₂O. Each breath must first lower alveolar pressure by that amount before any air flows in, so much of the effort is spent before inspiration starts.

> **Note.** Pressure support alone leaves intrinsic PEEP where it was (7.4 to 7.6 cmH₂O). The larger breaths empty through the same narrowed airways, so the trigger load remains. External PEEP 6 sits behind the choke point and replaces most of it.

> **Note.** CPAP 6 alone (run B) lowers intrinsic PEEP to 4.1 cmH₂O but effort only to 41% (from 43%), whereas Appendini found CPAP lowered it. The patient uses the lighter trigger load to take larger breaths (314 against 248 mL) rather than to work less: the model's breathing drive is set by PaCO₂ (66.1 mmHg) and oxygen only, and has no dyspnoea that falls with the load.

> **Note.** The same PSV 10 run on a single-limb vented circuit with EPAP 0 is very different: exhaled gas stays in the tubing and is re-breathed, VD/VT is 96% and PaCO₂ climbs to 82 mmHg. Ferguson and Gilmartin showed that this rebreathing in vented bilevel circuits depends on EPAP [4]; the app therefore does not allow EPAP below 3 cmH₂O on its usual settings.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 4. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. In C and D the volume trace has not returned to zero when the next breath starts: the patient begins to inhale while still exhaling against intrinsic PEEP, and the trace resets at each breath. D uses a 20-second window. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Intrinsic PEEP, PSV alone (cmH₂O) | 5.4 ± 4.0 | 7.6 |
| Intrinsic PEEP, PSV + PEEP (cmH₂O) | 3.1 ± 2.3 | 4.2 |
| Change in intrinsic PEEP | −43% | -45% |
| Change in diaphragm effort, PSV + PEEP vs PSV | −37% (PTPdi) | -24% (effort, % of max) |
| PSV vs spontaneous | More ventilation, better gas, less effort | Same direction, smaller |
| CPAP vs spontaneous | Less effort | Lower intrinsic PEEP, effort -4% |

![Published versus VentiVerse](fig_compare.png)

*Figure 5. Change from PSV alone to PSV plus PEEP. Published: dynamic intrinsic PEEP and diaphragm pressure–time product. VentiVerse: intrinsic PEEP and effort as % of maximum, minutes 20–60. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 20–60 of each run. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | Effort (%) | WOB (J/min) | iPEEP (cmH₂O) | VD/VT (%) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) |
|---|---|---|---|---|---|---|---|---|---|
| A, spontaneous | 248 | 29.7 | 43 | 14.2 | 7.4 | 81 | 67.4 | 7.30 | 89 |
| B, CPAP 6 | 314 | 28.9 | 41 | 16.1 | 4.1 | 82 | 66.1 | 7.31 | 90 |
| C, PSV 10 | 345 | 24.8 | 32 | 12.2 | 7.6 | 76 | 60.7 | 7.35 | 94 |
| D, PSV 10 + PEEP 6 | 393 | 22.8 | 24 | 9.4 | 4.2 | 74 | 57.1 | 7.38 | 97 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first minute. VentiVerse simulation output.*

## What the validation shows

- **Adding PEEP to pressure support agrees.** Intrinsic PEEP falls 45% (published 43%) and effort 24% (published 37%).
- **The intrinsic PEEP is higher than published** on PSV alone (7.6 against 5.4 ± 4.0 cmH₂O), within the published spread.
- **CPAP alone lowers intrinsic PEEP but barely lowers effort,** unlike the study, because the model's drive has no load-sensing component.

## Limitations

Seven patients are represented by one average patient. The model's effort is its own measure of inspiratory muscle pressure as a percentage of maximum, not the measured pressure–time product, and its intrinsic PEEP is static rather than the dynamic value measured from esophageal pressure. FiO₂ and timing were assumed. The choke point is a single value for the preset; in the study PEEP was set for each patient's own intrinsic PEEP. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Appendini L, Patessio A, Zanaboni S, et al. Physiologic effects of positive end-expiratory pressure and mask pressure support during exacerbations of chronic obstructive pulmonary disease. *Am J Respir Crit Care Med*. 1994;149(5):1069–76. PMID 8173743
2. Ranieri VM, Giuliani R, Cinnella G, et al. Physiologic effects of positive end-expiratory pressure in patients with chronic obstructive pulmonary disease during acute ventilatory failure and controlled mechanical ventilation. *Am Rev Respir Dis*. 1993;147(1):5–13. PMID 8420430
3. Brochard L, Isabey D, Piquet J, et al. Reversal of acute exacerbations of chronic obstructive lung disease by inspiratory assistance with a face mask. *N Engl J Med*. 1990;323(22):1523–30. PMID 2122253
4. Ferguson GT, Gilmartin M. CO₂ rebreathing during BiPAP ventilatory assistance. *Am J Respir Crit Care Med*. 1995;151(4):1126–35. PMID 7697242
