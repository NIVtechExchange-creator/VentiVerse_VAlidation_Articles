# Case 65. T.: bilevel after bronchodilators in pediatric asthma

*A VentiVerse skill-practice case study. Companion to Chapter 39 (Status Asthmaticus in Adults and Children) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

T., the 9-year-old from Case 64, has had a short-acting beta-agonist, ipratropium, a systemic steroid and IV magnesium sulfate. His PaCO₂ is 42 mmHg and his rate 35/min, with his effort at about a quarter of his maximum. The team must start noninvasive support that brings his PaCO₂ below 40 mmHg while the drugs continue.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 39 models acute severe asthma as high, drug-responsive airway resistance. Expiration is slow, so gas is trapped and intrinsic PEEP builds up. Bronchodilators and steroids lower the resistance; pressure support unloads the muscles; EPAP offsets the intrinsic PEEP the muscles must overcome before each breath.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 4 hours in VentiVerse at FiO₂ 0.30 unless shown. Pressures are in cmH₂O.*

## What happened

On the four drugs without support the simulated child's PaCO₂ was 43.6 mmHg, his rate 36/min and his effort 26% of maximum.

### Attempt A: CPAP 5

CPAP 5 by oronasal mask gave a PaCO₂ of 44.2 mmHg and an effort of 28%. It offset some intrinsic PEEP but added no tidal volume.

### Attempt B: a low EPAP

Worried that EPAP would add to the trapping, the team chose S/T 12/2. His breaths grew to 231 mL and his PaCO₂ fell to 39.7 mmHg, just under the goal. His intrinsic PEEP was the highest of the supported runs, 2.3 cmH₂O.

### Attempt C: a fast backup

S/T 12/5 with a backup of 26 and a Ti of 1.0 s was meant to take over some of his breathing. His own rate stayed at 34/min, so the backup never fired, and his PaCO₂ was 39.6 mmHg. Had it fired, 1-second breaths at 26/min would have left little time to breathe out.

### Attempt D: Akingbola's starting setting

S/T 12/5 with backup 12 gave 39.5 mmHg, meeting the goal with almost no margin. His effort was 20% of maximum.

### Final: S/T 16/6, backup 16

More pressure support lowered his PaCO₂ to 37.7 mmHg (pH 7.38) and his effort to 16% of maximum. His rate fell only to 33/min.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback unsupported, on S/T 12/5 and on S/T 16/6. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means from the fourth hour of each 4-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Effort (% max) | Intrinsic PEEP (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: four drugs, no support | 43.6 | 7.32 | 98.9 | 36 | 182 | 26 | 1.6 | 0 |
| A: CPAP 5 | 44.2 | 7.31 | 98.8 | 36 | 188 | 28 | 1.7 | 0 |
| B: S/T 12/2, backup 12 | 39.7 | 7.35 | 99.0 | 34 | 231 | 20 | 2.3 | 0 |
| C: S/T 12/5, backup 26, Ti 1.0 | 39.6 | 7.36 | 99.0 | 34 | 203 | 20 | 1.9 | 0 |
| D: S/T 12/5, backup 12 | 39.5 | 7.36 | 99.0 | 34 | 203 | 20 | 1.9 | 0 |
| Final: S/T 16/6, backup 16 | 37.7 | 7.38 | 99.1 | 33 | 210 | 16 | 2.1 | 0 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, rate, inspiratory effort and intrinsic PEEP through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Akingbola and colleagues treated children in status asthmaticus with noninvasive ventilation, starting at IPAP 12 and EPAP 5 [1]. Their PaCO₂ was 54.6 mmHg before support and 36.4 mmHg at 3–4 hours, with a rate of 24/min. Beers and colleagues found that bilevel lowered the rate by 23.6% in 77% of 83 children [2]. On S/T 16/6 the simulated child reached 37.7 mmHg, close to Akingbola's 36.4, but his rate fell only to 33/min, against their 24.

## Teaching points

- In the model, the drugs did most of the work; support added the last few mmHg.
- CPAP alone added no tidal volume.
- A low EPAP left more intrinsic PEEP for the muscles to overcome.
- A fast backup with long breaths risks trapping in asthma.

## Limitations

The results are VentiVerse simulation output from one deterministic child. In the model the drugs reach full effect within minutes, so they do most of the work and the rate falls less on bilevel than published. The model has no mucus plugging, no change in drug effect over the hours and no mask leak.


## References

1. Akingbola OA, Simakajornboon N, Hadley EF, Hopkins RL. Noninvasive positive-pressure ventilation in pediatric status asthmaticus. *Pediatr Crit Care Med*. 2002;3(2):181–184. doi:10.1097/00130478-200204000-00017
2. Beers SL, Abramo TJ, Bracken A, Wiebe RA. Bilevel positive airway pressure in the treatment of status asthmaticus in pediatrics. *Am J Emerg Med*. 2007;25(1):6–9. doi:10.1016/j.ajem.2006.07.001
