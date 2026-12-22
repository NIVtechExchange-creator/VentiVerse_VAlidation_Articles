# Central Hypoventilation in Sleep: Is REM or NREM Worse?

### Study-average patient (Huang et al., 2008)

## The published patients

Huang and colleagues studied nine children and young adults with congenital central hypoventilation syndrome, all ventilated every night. During sleep, the ventilator was briefly disconnected under controlled conditions to see how each subject breathed alone. Minute ventilation collapsed in both sleep states, but less in REM (a 65% fall) than in NREM (an 87% fall). Arousals and central apneas were common. Heart rate did not change despite large changes in gas exchange.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Congenital central hypoventilation syndrome (CCHS) is a disorder of the autonomic nervous system in which automatic (metabolic) control of breathing fails. Patients hypoventilate during sleep, and in the more severe forms also when awake, without primary lung, chest-wall, muscle or cardiac disease. More than 90% carry a polyalanine repeat expansion in PHOX2B; milder genotypes can present late, even in adulthood.

PHOX2B is required for the development of the retrotrapezoid nucleus, the main central CO₂ sensor. Rhythm generation is preserved, and so are the lungs, airways and respiratory muscles. What is missing is the response to CO₂: the ventilator must supply the breaths that the brainstem does not ask for.

*From Chapter 24 (Congenital Central Hypoventilation Syndrome).*

<div style="page-break-before:always"></div>

## From the paper to the model

The cohort was entered on the school-age CCHS preset: 8-year-old boy, 26 kg, normal lungs and muscles, with a very weak chemical drive that is weakest in NREM sleep. The cohort was older (13 ± 7 years); the preset age was kept. The usual-night setting (S/T 10/4, backup 16) is an assumption; the paper's abstract gives no settings. Each run lasted 4 hours, awake for the first 30 minutes and then asleep. VentiVerse cannot disconnect the ventilator in the middle of sleep, so run A is a whole night without support. Minute ventilation is averaged over all breaths in each state.

![Settings](fig_settings.png)

*Figure 2. The two runs.*

## What happened

Awake and unsupported (run A), the patient breathes 3.44 L/min with PaCO₂ 45.9 mmHg. In NREM sleep ventilation falls 38% and PaCO₂ rises to 60.0 mmHg; in REM sleep it falls only 15% and PaCO₂ is 54.3 mmHg. On S/T 10/4 (run B), sleep PaCO₂ is 50.9 mmHg in NREM and 44.5 in REM; NREM stays hypercapnic on this assumed setting.

> **Note.** The model's falls are much smaller than Huang's. Huang measured the first breaths after disconnection, before CO₂ had time to rise. The model averages hours of unsupported sleep, during which rising CO₂ partly restores breathing even with a weak drive. The model has no central apneas or arousals, so it cannot reproduce the near-silent breathing of the trials.

> **Note.** Heart rate changes little between wake and sleep in the model (99 awake, 103 in NREM), in line with Huang's observation, but the model has no autonomic disorder of its own: this is not an independent test.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse |
|---|---|---|
| Fall in VE, NREM sleep | 87 ± 16% | 38% |
| Fall in VE, REM sleep | 65 ± 23% | 15% |
| Which state is worse | NREM | NREM |
| Central apnea | 31–54% of trials | Not modelled |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Fall in minute ventilation from wakefulness, NREM and REM sleep. Published values are the first breaths off the ventilator; VentiVerse values are whole-state averages of run A. VentiVerse simulation output.*

## Results

**Table 1. Means by state (awake from minute 10). VentiVerse simulation output.**

| Run, state | VE (L/min) | VT (mL) | RR (/min) | Triggered (%) | PaCO₂ (mmHg) | SaO₂ (%) | Lowest SaO₂ (%) | HR (/min) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 3.44 | 207 | 17.1 | 100 | 45.9 | 95.3 | 80 | 99 |
| A, NREM | 2.12 | 123 | 17.6 | 100 | 60.0 | 89.1 | 78 | 103 |
| A, REM | 2.92 | 179 | 17.1 | 100 | 54.3 | 92.8 | 85 | 100 |
| B, awake | 3.13 | 191 | 16.4 | 25 | 39.5 | 97.1 | 94 | 84 |
| B, NREM | 2.66 | 161 | 16.6 | 39 | 50.9 | 94.1 | 90 | 84 |
| B, REM | 3.01 | 176 | 17.4 | 43 | 44.5 | 96.1 | 92 | 82 |

![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first 10 minutes. VentiVerse simulation output.*

## What the validation shows

- **The direction agrees.** NREM is worse than REM, the finding Huang reported against the expected pattern.
- **The size does not.** The model's falls are about half (NREM) and a quarter (REM) of the published ones, mainly because the model averages hours while Huang measured the first breaths.
- **Support helps but this setting is not enough in NREM.** S/T 10/4 lowers sleep PaCO₂ from 60.0 to 50.9 mmHg in NREM and from 54.3 to 44.5 in REM. In NREM the patient still triggers 39% of breaths, so a backup rate of 16 does not take over the small spontaneous breaths.

## Limitations

One average patient stands in for nine subjects aged 6 to 20 years or more. The settings were assumed. The model cannot disconnect the ventilator mid-sleep and has no central apnea, arousal or autonomic dysfunction. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Huang J, Colrain IM, Panitch HB, et al. Effect of sleep stage on breathing in children with central hypoventilation. *J Appl Physiol*. 2008;105(1):44–53. PMID 18499780
