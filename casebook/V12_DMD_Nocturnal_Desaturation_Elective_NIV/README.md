# Duchenne Muscular Dystrophy: Night Desaturation With Normal Daytime Gases

### A study-average patient (Fanfulla et al., 1998)

## The published patients

Fanfulla and colleagues treated ten young men with Duchenne muscular dystrophy who desaturated at night but had normal daytime blood gases. Their mean age was 18.3 years and mean vital capacity 752.5 mL. Daytime PaCO₂ was 44.3 mmHg and PaO₂ 78 mmHg. All were given bilevel ventilation at night in spontaneous mode. Night saturation normalised, and over two years the daytime gases did not change.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## From the paper to the model

The model patient is the study average: an 18-year-old man on the adult DMD preset. Height 150 cm and weight 40 kg were assumed (not published). MIP 30% and MEP 20% of predicted were assumed; lung compliance was fitted to the published VC of 0.75 L. Bicarbonate 26 mEq/L was assumed. The paper gives the mode but not the pressures. Night B uses spontaneous mode, as published, at an assumed 10/4 cmH₂O. Night C adds a backup rate of 10 at the same pressures, to show what a backup adds.

![Settings](fig_settings.png)

*Figure 2. The nights simulated. Each lasted 8 hours: 2 hours awake, then 6 hours of sleep, supine.*

## What happened

Awake and unsupported (night A), PaCO₂ is 49.7 mmHg and PaO₂ 85 mmHg. In sleep PaCO₂ rises to 54.6 mmHg, 58.0 in REM. Saturation falls to a lowest 87% and is below 90% for 2.5% of sleep.

In spontaneous mode (night B), sleep PaCO₂ is 48.2 mmHg and saturation is below 90% for 0.0% of sleep. With a backup rate (night C), sleep PaCO₂ is 49.0 mmHg; 100% of breaths are still his own.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at the start of each night: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

![Published versus VentiVerse, awake](fig_compare.png)

*Figure 4. Awake PaCO₂ and PaO₂ in hour 2 of each night (before sleep); the dashed lines are the published means. VentiVerse simulation output.*

![Published versus VentiVerse, asleep](fig_compare2.png)

*Figure 5. Sleep saturation and PaCO₂; the dashed line marks 90%. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | SaO₂ (%) | Lowest SaO₂ (%) | Time SaO₂ <90% (%) | RR (/min) | VT (mL) | Triggered (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 49.7 | 85 | 95.2 | 94 | 0.0 | 17 | 223 | 100 |
| A, asleep | 54.6 | 80 | 93.4 | 87 | 2.5 | 19 | 187 | 100 |
| A, REM | 58.0 | 76 | 91.7 | 87 | 11.8 | 21 | 146 | 100 |
| B, asleep | 48.2 | 87 | 95.7 | 93 | 0.0 | 12 | 256 | 100 |
| B, REM | 50.7 | 84 | 94.9 | 93 | 0.0 | 14 | 210 | 100 |
| C, asleep | 49.0 | 86 | 95.4 | 93 | 0.0 | 13 | 251 | 100 |
| C, REM | 51.0 | 83 | 94.7 | 93 | 0.0 | 14 | 213 | 99 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of nights A–C. VentiVerse simulation output.*

## What the validation shows

- **Daytime PaCO₂:** the model gives 49.7 mmHg against the published mean of 44.3 (range 36.3–48.5), above the top of the range. Muscle strength was not published; at the assumed MIP of 30% of predicted the model patient is weaker than these men, who were chosen for normal daytime gases.
- **Daytime PaO₂:** the model gives 85 mmHg against the published 78. The model has no basal atelectasis or scoliosis-related V/Q mismatch, which lower PaO₂ in these patients.
- **Night desaturation is a sleep event.** The model's desaturation is in REM, while daytime gases stay near normal, as published.
- **Spontaneous-mode bilevel corrects it,** as published: these patients still trigger their own breaths at night, so a backup rate adds little.

## Limitations

The model patient is a study average. Height, weight, muscle strength, bicarbonate and the bilevel pressures were assumed. The paper's night saturation data are summarised in the abstract only as "normalised". The values are VentiVerse simulation output from deterministic patients.

## References

1. Fanfulla F, Berardinelli A, Gualtieri G, et al. The efficacy of noninvasive mechanical ventilation on nocturnal hypoxaemia in Duchenne's muscular dystrophy. *Monaldi Arch Chest Dis*. 1998;53(1):9–13. PMID 9632901
