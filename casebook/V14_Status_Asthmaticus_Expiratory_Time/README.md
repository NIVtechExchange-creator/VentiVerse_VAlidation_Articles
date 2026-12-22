# Status Asthmaticus on the Ventilator: Does Slowing the Rate Help?

### Study-average patient (Leatherman et al., 2004)

## The published patients

Twelve patients with severe asthma were sedated and ventilated in assist-control at a tidal volume of 613 ± 100 mL and an inspiratory flow of 79 ± 4 L/min. Leatherman and colleagues kept volume and flow fixed and lowered the rate from 18 to 12 and then to 6 breaths/min, adding 1.7 s and then 5 s of expiratory time. Plateau pressure, their measure of hyperinflation, fell by only about 2 cmH₂O at each step. Peak pressure did not change. End-expiratory flow was already low at a rate of 18 and fell further at slower rates. Their conclusion: once minute ventilation is 10 L/min or less, slowing the rate further gains little.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Acute severe asthma is usually reversible with medical therapy, and only a small group needs invasive ventilation. That group is at high risk: hypotension, barotrauma and arrhythmia occur in ventilated patients, and complications are predicted by the end-inspiratory lung volume above functional residual capacity. Darioli and Perret introduced controlled hypoventilation in 1984, ventilating with low minute ventilation and accepting hypercapnia.

Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle; edema and mucus respond more slowly. Rate, tidal volume, inspiratory flow, external PEEP and bronchodilators each change hyperinflation differently.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

<div style="page-break-before:always"></div>

## From the paper to the model

The study average was entered on the intubated status-asthmaticus preset: 28-year-old man, 62 kg, 7.0 mm tube, deeply sedated with no breathing effort, external PEEP 0 and FiO₂ 0.50. Its airway resistance and lung compliance (respiratory-system compliance 29.5 mL/cmH₂O) are the book's calibration. The 0.47 s inspiratory time gives the published flow (613 mL in 0.47 s ≈ 79 L/min). Age, weight, FiO₂ and the 30-minute run length are assumptions; the abstract gives no demographics or blood gases. Plateau pressure is computed from each breath as external PEEP + intrinsic PEEP + VT/Crs.

![Settings](fig_settings.png)

*Figure 2. The three rates, each run for 30 minutes on its own.*

## What happened

At a rate of 18 the model plateau pressure is 24.5 cmH₂O with 3.8 cmH₂O of intrinsic PEEP. At 12 it falls by 1.7 to 22.8 cmH₂O, and at 6 by another 1.2 to 21.6 cmH₂O. Peak pressure stays between 67 and 68 cmH₂O at all three rates.

> **Note.** Peak pressure is about 68 cmH₂O while plateau is about 23. The difference is the pressure needed to push 79 L/min through the narrowed airways and the tube; it depends on flow, not on rate, so slowing the rate does not change it.

Minute ventilation falls from 11.0 to 3.7 L/min, so PaCO₂ over minutes 20–30 is 45.3 mmHg at a rate of 18 and 59.7 mmHg at 6, with pH 7.18. PaCO₂ is still rising at the end of every run (Figure 5), so these are not steady values. The study did not report blood gases at each rate; they are model predictions only.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at each rate: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. The window is 20 s at rates 18 and 12 and 30 s at rate 6, so that complete breaths are shown. VentiVerse simulation output.*

## Published versus VentiVerse

| Rate (/min) | Plateau, published | Plateau, VentiVerse | Peak, published | Peak, VentiVerse |
|---|---|---|---|---|
| 18 | 25.4 ± 2.8 | 24.5 | 66.8 ± 8.7 | 68.2 |
| 12 | 23.3 ± 2.6 | 22.8 | 66.4 ± 9.5 | 67.3 |
| 6 | 21.3 ± 2.9 | 21.6 | 67.8 ± 11.1 | 67.1 |
| Change 18→12 | −2.1 | -1.7 | | |
| Change 12→6 | −2.0 | -1.2 | | |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Plateau and peak pressure at each rate. Gray squares: published means (± SD for plateau). Black circles: VentiVerse, mean of minutes 20–30. VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 20–30 of each run. VentiVerse simulation output.**

| Run | VE (L/min) | PIP (cmH₂O) | Intrinsic PEEP (cmH₂O) | Plateau (cmH₂O) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) |
|---|---|---|---|---|---|---|---|
| RR 18 | 11.0 | 68.2 | 3.8 | 24.5 | 45.3 | 7.30 | 195 |
| RR 12 | 7.3 | 67.3 | 2.1 | 22.8 | 50.9 | 7.25 | 189 |
| RR 6 | 3.7 | 67.1 | 0.9 | 21.6 | 59.7 | 7.18 | 178 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first minute of each run. VentiVerse simulation output.*

## What the validation shows

- **Plateau pressure agrees** at all three rates, within 1 cmH₂O of the published means.
- **The size of each step agrees less well.** The model's first step (-1.7 cmH₂O) is close to the published −2.1; its second (-1.2) is smaller than the published −2.0. In the model, intrinsic PEEP is already down to 2.1 cmH₂O at a rate of 12, so a longer expiration has less trapped gas left to release.
- **Peak pressure does not change with rate,** as published, because it is set by the flow.
- **Not tested:** the model does not report end-expiratory flow, so the published values (61, 39 and 23 mL/s) could not be compared. The calibrated compliance was chosen with these plateau pressures in view, so the absolute plateau values are partly calibration; the change with rate is the independent test.

## Limitations

This is a single average patient on the book's calibrated preset; the published patients ranged widely (VT SD 100 mL, peak pressure SD 9–11 cmH₂O). Demographics, tube size, FiO₂ and run length were assumed. Each run starts near PaCO₂ 41 mmHg and has not reached a steady PaCO₂ by 30 minutes. Blood gases are model predictions; the study did not report them. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Leatherman JW, McArthur C, Shapiro RS. Effect of prolongation of expiratory time on dynamic hyperinflation in mechanically ventilated patients with severe asthma. *Crit Care Med*. 2004;32(7):1542–5. PMID 15241099
