# Pneumonia With Hypoxemic Failure on NIV: How Big Are the Breaths?

### Study-average patient (Carteaux et al., 2016)

## The published patients

Carteaux and colleagues followed 62 consecutive ICU patients given NIV for new hypoxemic respiratory failure, most from pneumonia; 47 met ARDS criteria. The bedside algorithm aimed for an expired tidal volume of 6–8 mL/kg of predicted body weight. It rarely got there: the median was 9.8 mL/kg. Thirty-two patients failed NIV, and they had the larger breaths (10.6 against 8.5 mL/kg). When PaO₂/FiO₂ was 200 mmHg or less, a tidal volume above 9.5 mL/kg predicted failure.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Lobar pneumonia is a bacterial infection, classically pneumococcal, that spreads through the alveoli of one lobe until it reaches the fissure. Alveoli fill with edema, red cells and fibrin, then neutrophils, before macrophages clear the exudate. Unlike lobar atelectasis, the lobe keeps its volume.

Blood keeps flowing to the infected lobe because hypoxic pulmonary vasoconstriction is weak, so the hypoxemia is mainly true shunt and low-V/Q flow. Raising FiO₂ has a limited effect on shunt, and PEEP cannot recruit a lobe filled with exudate.

*From Chapter 37 (Lobar Pneumonia).*

<div style="page-break-before:always"></div>

## From the paper to the model

The study average was entered on the lobar pneumonia preset: 60-year-old man, 170 cm, 72 kg (predicted body weight 66 kg), 22% true shunt, bicarbonate 21 mEq/L. FiO₂ 0.50 and the two NIV settings are assumptions; the abstract gives no pressures. The low setting (PS 6 over PEEP 8) is the kind the algorithm would choose to keep volumes down; the higher one (PS 10 over PEEP 10) is a common starting point. Each run lasted 1 hour, awake.

![Settings](fig_settings.png)

*Figure 2. The three runs.*

## What happened

On oxygen alone (run A) the patient breathes 382 mL (5.8 mL/kg) at 23/min, with PaO₂/FiO₂ 182 mmHg.

On PS 6 over PEEP 8 (run B) the breaths grow to 629 mL, 9.5 mL/kg, against the published median of 9.8. On PS 10 over PEEP 10 (run C) they reach 757 mL, 11.5 mL/kg, inside the range of the patients who failed NIV.

> **Note.** In both NIV runs the rate falls (13 and 10/min) and PaCO₂ falls to about 31–32 mmHg. In run C only 27% of breaths are triggered; the rest are backup breaths at 10/min. The model's patient breathes only to control CO₂ and O₂, so once the ventilator lowers CO₂ the drive falls away. Patients with pneumonia also breathe in response to lung stretch receptors, fever and anxiety, which the model does not include.

> **Note.** PaO₂/FiO₂ is lower on NIV (153 and 145) than on oxygen alone. Positive pressure lowers cardiac output (5.1 to 3.8 L/min), so venous blood returns with less oxygen. The 22% shunt is fixed in the model, so PEEP cannot recruit the consolidated lobe to offset this.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Expired VT on NIV (mL/kg PBW) | 9.8 (IQR 8.1–11.1) | 9.5 (PS 6/PEEP 8); 11.5 (PS 10/PEEP 10) |
| Target VT 6–8 mL/kg reached | Rarely | Not at either setting |
| PaO₂/FiO₂ on NIV | ≤ 200 in the group where VT predicted failure | 153; 145 |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Tidal volume per kg of predicted body weight and PaO₂/FiO₂, minutes 20–60. Dashed lines: published median VT (9.8 mL/kg) and the PaO₂/FiO₂ threshold of 200 mmHg. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 20–60 of each run. VentiVerse simulation output.**

| Run | VT (mL) | VT (mL/kg PBW) | RR (/min) | Triggered (%) | Effort (%) | PaCO₂ (mmHg) | PaO₂/FiO₂ | SaO₂ (%) | CO (L/min) |
|---|---|---|---|---|---|---|---|---|---|
| A, oxygen | 382 | 5.8 | 23.1 | 100 | 12 | 37.9 | 182 | 96.7 | 5.1 |
| B, PS 6/PEEP 8 | 629 | 9.5 | 12.9 | 90 | 8 | 32.2 | 153 | 95.6 | 4.1 |
| C, PS 10/PEEP 10 | 757 | 11.5 | 10.5 | 27 | 2 | 31.1 | 145 | 95.2 | 3.8 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first minute. VentiVerse simulation output.*

## What the validation shows

- **Tidal volume agrees.** Even the low setting gives about 9.5 mL/kg, at the published median, and the higher setting gives a volume in the published failure range.
- **The breathing pattern does not.** The model's patient slows down and becomes hypocapnic on NIV, and at the higher setting most breaths are backup breaths. The abstract does not report rate or PaCO₂, so this cannot be compared directly, but hypoxemic patients are usually described as breathing fast on NIV. The model lacks the non-chemical drives behind that.
- **Oxygenation worsens with pressure** in the model because cardiac output falls and the shunt cannot be recruited.

## Limitations

One average patient stands in for a mixed cohort that included non-pneumonia causes. FiO₂, NIV pressures and run length were assumed. The model has no lung-stretch, fever or anxiety drive, and its shunt does not change with PEEP. It does not model the self-inflicted lung injury that may link large breaths to NIV failure. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Carteaux G, Millán-Guilarte T, De Prost N, et al. Failure of noninvasive ventilation for de novo acute hypoxemic respiratory failure: role of tidal volume. *Crit Care Med*. 2016;44(2):282–90. PMID 26584191
