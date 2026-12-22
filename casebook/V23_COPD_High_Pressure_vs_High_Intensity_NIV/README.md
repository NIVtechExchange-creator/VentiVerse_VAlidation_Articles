# Stable Hypercapnic COPD: Does the Backup Rate Matter?

### Study-average patient (Murphy et al., 2012)

## The published patients

High-intensity NIV combines a high inspiratory pressure with a high backup rate. Murphy and colleagues separated the two: the same patients used the same high pressure for 6 weeks with a backup of 6/min, and for 6 weeks with a backup near their resting rate. The backup rate changed who started each breath, but not the blood gases.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

COPD is defined by persistent airflow limitation, a post-bronchodilator FEV₁/FVC below 0.70. In emphysema, the walls of alveoli and respiratory bronchioles are destroyed, so many small alveoli merge into fewer, larger airspaces.

Destruction of capillary beds leaves alveoli that are ventilated but poorly perfused: high-V/Q units, which waste ventilation and raise the physiological dead space. Low-V/Q units, which lower PaO₂, are more typical of airway disease. Some patients with severe COPD live with a chronically raised PaCO₂, and oxygen given to them can raise it further.

*From Chapter 40 (COPD with Emphysema).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the adult stable hypercapnic emphysema preset: 65-year-old man, 70 kg, bicarbonate 31 mEq/L (the published value on NIV was 30–31). Both arms use IPAP 29 and EPAP 5, the means of the completers' settings, with oxygen 1.5 L/min entrained. High pressure is S/T with a backup of 6/min; high intensity is pressure control with a backup of 16/min. Inspiratory time 1.0 s, the oronasal mask and a single-limb vented home circuit are assumptions. Each run is an 8-hour night: awake for 2 hours, then asleep.

![Settings](fig_settings.png)

*Figure 2. The three runs.*

## What happened

Unsupported (run A) the patient is hypercapnic and hypoxaemic awake (PaCO₂ 62.3, PaO₂ 56 mmHg) and worse asleep (PaCO₂ 70.3).

On high pressure (run B) he triggers 93% of breaths asleep, at 10.5/min with 723 mL breaths; sleep PaCO₂ is 53.6 mmHg. On high intensity (run C) the backup takes over: he triggers 21% and the rate is fixed at 16.3/min. Sleep PaCO₂ is 55.7 mmHg, no lower than on high pressure.

> **Note.** High intensity moves more air (9.3 vs 7.4 L/min) without lowering PaCO₂. At 16 breaths/min each breath is smaller (568 vs 723 mL) and the shorter expiration traps more air (intrinsic PEEP 5.5 vs 3.8 cmH₂O). A larger share of each breath is dead space (VD/VT 77% vs 68%), so the extra ventilation does not reach the alveoli.

> **Note.** Awake on high intensity the machine delivers every breath and PaCO₂ falls to 39.7 (pH 7.50). The model has no mouth leak, glottic closure or discomfort, which limit this in practice; NIV in the study was used at night.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake, early in each run (30-second window): patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Baseline PaCO₂ (mmHg) | 64.5 ± 12.8 | 62.3 (awake, unsupported) |
| Baseline PaO₂ (mmHg) | 54.8 ± 10.5 | 56 |
| Triggered breaths, high pressure (%) | 90 ± 9 | 93 |
| Triggered breaths, high intensity (%) | 25 ± 11 | 21 |
| Rate, high pressure (/min) | 14 ± 3 | 10.5 |
| Rate, high intensity (/min) | 16 ± 2 | 16.3 |
| Overnight CO₂, high pressure (mmHg) | 48.8 ± 9.0 (tcCO₂) | 53.6 (sleep PaCO₂) |
| Overnight CO₂, high intensity (mmHg) | 48.8 ± 9.8 (tcCO₂) | 55.7 (sleep PaCO₂) |
| Difference between arms | None | +2.1 mmHg |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Asleep on each arm: triggered breaths, breathing rate and CO₂. Published values are means of the 7 completers after 6 weeks; VentiVerse values are sleep means. VentiVerse simulation output.*

## Results

**Table 1. Means of the awake (hours 1–2), asleep (hours 2–8) and REM periods. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | Triggered (%) | VD/VT (%) | iPEEP (cmH₂O) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 385 | 24.5 | 100 | 76 | 3.6 | 62.3 | 7.32 | 82.8 |
| A, asleep | 336 | 20.4 | 100 | 81 | 3.4 | 70.3 | 7.27 | 72.7 |
| B, awake | 1023 | 6.7 | 42 | 57 | 1.1 | 49.8 | 7.41 | 94.7 |
| B, asleep | 723 | 10.5 | 93 | 68 | 3.8 | 53.6 | 7.38 | 94.2 |
| B, REM | 554 | 11.7 | 98 | 76 | 4.8 | 55.0 | 7.36 | 94.2 |
| C, awake | 791 | 16.0 | 0 | 69 | 4.0 | 39.7 | 7.50 | 97.4 |
| C, asleep | 568 | 16.3 | 21 | 77 | 5.5 | 55.7 | 7.36 | 93.9 |
| C, REM | 435 | 16.0 | 0 | 85 | 6.0 | 62.1 | 7.31 | 92.6 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath. VentiVerse simulation output.*

## What the validation shows

- **Baseline gases agree:** the preset is within 2.2 mmHg of the published PaCO₂ and 1 mmHg of the PaO₂.
- **Who starts the breath agrees:** 93% vs 90% triggered on high pressure, 21% vs 25% on high intensity.
- **The backup rate does not lower CO₂,** as published. In the model, the extra machine breaths are offset by smaller breaths, more trapping and more dead space.
- **The patient's own rate on high pressure is slower** than published (10.5 vs 14/min): with 700 mL breaths, the model's CO₂-only drive is satisfied at a slower rate.
- **Sleep CO₂ is about 5–7 mmHg above the published tcCO₂,** within one standard deviation; the published values come after 6 weeks of treatment.

## Limitations

One average patient represents 12. Settings are the study means; inspiratory time, mask and oxygen flow are assumptions. The model has no unintentional leak or patient–ventilator asynchrony, and holds bicarbonate fixed, so it shows one night, not the 6-week effect. The daytime PaCO₂ after treatment (54.0 vs 52.5 mmHg) is not simulated. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Murphy PB, Brignall K, Moxham J, Polkey MI, Davidson AC, Hart N. High pressure versus high intensity noninvasive ventilation in stable hypercapnic chronic obstructive pulmonary disease: a randomized crossover trial. *Int J Chron Obstruct Pulmon Dis*. 2012;7:811–8. PMID 23271905
