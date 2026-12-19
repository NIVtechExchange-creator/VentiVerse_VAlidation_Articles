# Case 66. T.: not enough pressure in pediatric asthma

*A VentiVerse skill-practice case study. Companion to Chapter 39 (Status Asthmaticus in Adults and Children) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

T., the 9-year-old from Cases 64 and 65, is on CPAP 5 by oronasal mask after the four drugs. He is still breathing 35/min. The team must change his support so that his PaCO₂ falls below 37 mmHg and his rate comes down.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 39 models acute severe asthma as high, drug-responsive airway resistance. Expiration is slow, so gas is trapped and intrinsic PEEP builds up. Bronchodilators and steroids lower the resistance; pressure support unloads the muscles; EPAP offsets the intrinsic PEEP the muscles must overcome before each breath.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 4 hours in VentiVerse at FiO₂ 0.30 unless shown. Pressures are in cmH₂O.*

## What happened

On CPAP 5 the simulated child's PaCO₂ was 44.2 mmHg, his rate 36/min and his effort 28% of maximum.

### Attempt A: more CPAP

CPAP 8 gave 44.3 mmHg at 36/min, no change.

### Attempt B: bilevel 12/5

S/T 12/5 with backup 12 lowered his PaCO₂ to 39.6 mmHg and his rate to 34/min.

### Attempt C: a higher EPAP

To offset more trapping, EPAP was raised to 10 with the IPAP left at 12. That left a pressure support of 2, and his PaCO₂ rose back to 42.9 mmHg.

### Attempt D: S/T 16/6

S/T 16/6 with backup 16 gave 37.7 mmHg at 33/min, still above the PaCO₂ goal.

### Final: S/T 18/6, backup 16

A pressure support of 12 lowered his PaCO₂ to 36.5 mmHg (pH 7.39) and his effort to 14% of maximum. His rate fell to 32/min, 12% below CPAP 5.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback on CPAP 5, on S/T 12/10 and on S/T 18/6. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means from the fourth hour of each 4-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Effort (% max) | Intrinsic PEEP (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: CPAP 5 | 44.2 | 7.31 | 98.8 | 36 | 188 | 28 | 1.7 | 0 |
| A: CPAP 8 | 44.3 | 7.31 | 98.8 | 36 | 189 | 28 | 1.7 | 0 |
| B: S/T 12/5, backup 12 | 39.6 | 7.36 | 99.0 | 34 | 203 | 20 | 1.9 | 0 |
| C: S/T 12/10, backup 16 | 42.9 | 7.33 | 98.8 | 35 | 193 | 25 | 1.8 | 0 |
| D: S/T 16/6, backup 16 | 37.7 | 7.38 | 99.1 | 33 | 210 | 16 | 2.1 | 0 |
| Final: S/T 18/6, backup 16 | 36.5 | 7.39 | 99.2 | 32 | 217 | 14 | 2.1 | 0 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, rate, inspiratory effort and intrinsic PEEP through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Akingbola and colleagues treated children in status asthmaticus with noninvasive ventilation, starting at IPAP 12 and EPAP 5 [1]. Their PaCO₂ was 54.6 mmHg before support and 36.4 mmHg at 3–4 hours, with a rate of 24/min. Beers and colleagues found that bilevel lowered the rate by 23.6% in 77% of 83 children [2]. The simulated rate fell by 12%, about half the fall Beers reported. Chapter 39 discusses this: in the model the drugs do most of the work, and the rate responds less to support than in children.

## Teaching points

- In bilevel, ventilation follows the pressure support, not the EPAP.
- Raising EPAP without raising IPAP takes support away.
- In this model, a PaCO₂ below 37 needed a pressure support of 12.

## Limitations

The results are VentiVerse simulation output from one deterministic child. In the model the drugs reach full effect within minutes, so they do most of the work and the rate falls less on bilevel than published. The model has no mucus plugging, no change in drug effect over the hours and no mask leak.


## References

1. Akingbola OA, Simakajornboon N, Hadley EF, Hopkins RL. Noninvasive positive-pressure ventilation in pediatric status asthmaticus. *Pediatr Crit Care Med*. 2002;3(2):181–184. doi:10.1097/00130478-200204000-00017
2. Beers SL, Abramo TJ, Bracken A, Wiebe RA. Bilevel positive airway pressure in the treatment of status asthmaticus in pediatrics. *Am J Emerg Med*. 2007;25(1):6–9. doi:10.1016/j.ajem.2006.07.001
