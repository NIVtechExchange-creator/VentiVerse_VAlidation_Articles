# Acquired Central Hypoventilation After a Medullary Stroke

### A single published patient (Aref et al., 2021)

## The published patient

Aref and colleagues described a 57-year-old diabetic, hypertensive man with a left lateral medullary infarction. Within hours he became tachypnoeic, desaturated to 60% and became bradycardic; he was intubated, and 12 hours after extubation he arrested. On CPAP he had recurrent apnoeas at night and was returned to BiPAP. Polysomnography before discharge showed 27 central apnoeas, the longest 102.5 seconds, a baseline saturation of 88% and dips to 49%. He went home with a tracheostomy, a pacemaker and BiPAP during sleep, and was stable two years later [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

Breathing has two controllers. An automatic, metabolic controller in the pons and medulla adjusts ventilation to PaCO₂, pH and PaO₂ in wakefulness and sleep. A voluntary controller in the motor cortex drives the same phrenic motor neurons through the corticospinal tract. In acquired central hypoventilation, a lesion such as a lateral medullary infarction damages the automatic network. While awake the patient breathes, partly by the wakefulness drive and partly by will, and a reminder to breathe can end an apnea. In sleep, when only the automatic controller is left, ventilation falls and PaCO₂ rises.

The danger is unobserved sleep. Treatment is ventilation in sleep, usually bilevel NIV with a backup rate, and some patients need tracheostomy ventilation.

*From Chapter 25 (Acquired Central Hypoventilation).*

<div style="page-break-before:always"></div>

## From the paper to the model

He was entered on the acquired central hypoventilation preset, which has normal lungs and muscles and CO₂ and hypoxic drives at 15% of normal. Height and weight were not published and were set to 170 cm and 70 kg; bicarbonate was left at the preset's 31 mEq/L. Night A is unsupported. Night B uses CPAP 5, standing for the CPAP he was first given. Night C uses bilevel S/T 11/5 with a backup rate of 14, the setting the book's titration selected for this preset; his home BiPAP settings were not published.

![Settings](fig_settings.png)

*Figure 2. The nights simulated. Each lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

Unsupported (night A), he is hypercapnic awake (PaCO₂ 51.7 mmHg) and worse asleep (56.8 mmHg, 59.9 in REM). The mean sleep saturation is 93.1% and the lowest 88%.

CPAP 5 (night B) changes nothing: sleep PaCO₂ is 57.4 mmHg. CPAP holds the airway open but adds no breaths, and his problem is the missing drive.

On S/T 11/5 with a backup rate of 14 (night C), sleep PaCO₂ falls to 39.4 mmHg and the lowest saturation is 97%. The rate is 14 per minute, and 0% of breaths are triggered: every breath is a backup breath.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at the start of each night: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on night C awake.** The awake rows of night C show PaCO₂ 34.8 mmHg and pH 7.56. This is a sleep setting; he used his ventilator in sleep. Awake, the same backup rate and pressure over-ventilate him, and none of his own breaths trigger the device. Even asleep the pH is 7.50: his bicarbonate of 31 mEq/L was set by months of hypercapnia, so bringing PaCO₂ to 39.4 mmHg leaves an alkalosis until the kidney catches up.

## Published versus VentiVerse

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Sleep saturation, PaCO₂ and rate on each night; the dashed line is his published baseline sleep saturation of 88%. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | pH | SaO₂ (%) | Lowest SaO₂ (%) | RR (/min) | VT (mL) | Triggered (%) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 51.7 | 7.39 | 95.1 | 93 | 14 | 364 | 100 | 0 |
| A, asleep | 56.8 | 7.35 | 93.1 | 88 | 16 | 304 | 100 | 1 |
| A, REM | 59.9 | 7.33 | 91.6 | 88 | 19 | 243 | 100 | 4 |
| B, asleep | 57.4 | 7.35 | 92.8 | 89 | 17 | 299 | 100 | 3 |
| B, REM | 60.3 | 7.32 | 91.3 | 89 | 20 | 245 | 100 | 9 |
| C, awake | 34.8 | 7.56 | 98.4 | 98 | 14 | 496 | 0 | 0 |
| C, asleep | 39.4 | 7.50 | 97.8 | 97 | 14 | 392 | 0 | 0 |
| C, REM | 42.8 | 7.46 | 97.2 | 97 | 14 | 327 | 0 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of nights A–C. VentiVerse simulation output.*

## What the validation shows

- **Sleep is worse than wake, as published.** Unsupported, PaCO₂ rises 5.1 mmHg from wake to sleep, most in REM.
- **CPAP fails and bilevel with a backup rate works.** This matches his course: recurrent apnoeas on CPAP, stability on BiPAP.
- **The model does not reproduce his apnoeas.** It hypoventilates with shallow, regular breaths. It has no central apnoeas, so its lowest sleep saturation (88%) is far above his 49%, and its mean (93.1%) is above his baseline 88%.
- **On bilevel he depends on the backup rate.** No breath is triggered, so a backup rate set too low, or a leak that stops the backup, leaves him without ventilation.

- **A normal PaCO₂ is an alkalosis at first.** With a raised bicarbonate, fully correcting PaCO₂ in sleep gives pH 7.50.

## Limitations

Height, weight, bicarbonate and all ventilator settings were assumed. The model has no apnoea generator, no bradycardia and no tracheostomy pathway. The values are VentiVerse simulation output from deterministic patients.

## References

1. Aref H, Roushdy T, Zaki A, et al. Ondine's curse, a fatal infarction diagnosed by polysomnography and saved by ventilation: a case report. *Egypt J Neurol Psychiatr Neurosurg*. 2021;57(1):72. PMID 34149280
