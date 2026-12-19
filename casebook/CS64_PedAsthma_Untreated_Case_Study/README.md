# Case 64. T.: an untreated hypercapnic asthma attack

*A VentiVerse skill-practice case study. Companion to Chapter 39 (Status Asthmaticus in Adults and Children) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

T. is 9 years old and weighs 30 kg. He arrives with severe wheeze and has had no treatment. On FiO₂ 0.30 his SaO₂ is 98%, but his PaCO₂ is 53 mmHg and rising. The team must give the treatment that brings his PaCO₂ below 45 mmHg.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 39 models acute severe asthma as high, drug-responsive airway resistance. Expiration is slow, so gas is trapped and intrinsic PEEP builds up. Bronchodilators and steroids lower the resistance; pressure support unloads the muscles; EPAP offsets the intrinsic PEEP the muscles must overcome before each breath.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 4 hours in VentiVerse at FiO₂ 0.30 unless shown. Pressures are in cmH₂O.*

## What happened

Without treatment the simulated child's PaCO₂ kept rising: 70.0, 75.9, 78.0 and 78.9 mmHg in the four hours, with a pH of 7.09 in the fourth. His effort was 62% of his maximum and his intrinsic PEEP 3.7 cmH₂O. His SaO₂ stayed at 93.7%.

### Attempt A: more oxygen for the distress

FiO₂ 0.50 raised his SaO₂ to 99.1% and his PaCO₂ rose to 81.7 mmHg. The oximeter was never the problem.

### Attempt B: bilevel before the drugs

S/T 12/5 with backup 12, without drugs, lowered his fourth-hour PaCO₂ to 71.5 mmHg (pH 7.13). His intrinsic PEEP was 4.5 cmH₂O. The machine could not ventilate through untreated bronchospasm.

### Attempt C: a bronchodilator

A short-acting beta-agonist alone, without support, lowered his PaCO₂ to 53.2 mmHg and his effort to 40%.

### Attempt D: add a steroid

A bronchodilator with a systemic steroid gave 50.3 mmHg, still above the goal.

### Final: all four drugs

Adding ipratropium and IV magnesium sulfate lowered his PaCO₂ to 43.6 mmHg (pH 7.32) and his intrinsic PEEP to 1.6 cmH₂O. His effort fell to 26% of maximum, and his rate was still 36/min, which is where Case 65 begins.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and playback without drugs, on S/T 12/5 without drugs and on the four drugs. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output.** Means from the fourth hour of each 4-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Effort (% max) | Intrinsic PEEP (cmH₂O) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: no drugs, FiO₂ 0.30 | 78.9 | 7.09 | 93.7 | 34 | 147 | 62 | 3.7 | 0 |
| A: no drugs, FiO₂ 0.50 | 81.7 | 7.07 | 99.1 | 34 | 147 | 63 | 3.8 | 0 |
| B: S/T 12/5, no drugs | 71.5 | 7.13 | 95.5 | 34 | 159 | 57 | 4.5 | 0 |
| C: SABA | 53.2 | 7.24 | 98.1 | 41 | 159 | 40 | 3.5 | 0 |
| D: SABA + steroid | 50.3 | 7.26 | 98.4 | 40 | 164 | 37 | 3.1 | 0 |
| Final: four drugs | 43.6 | 7.32 | 98.9 | 36 | 182 | 26 | 1.6 | 0 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, rate, inspiratory effort and intrinsic PEEP through four of the runs, as 15-breath moving averages. VentiVerse simulation output.*

## How this compares with real patients

Akingbola and colleagues treated children in status asthmaticus with noninvasive ventilation, starting at IPAP 12 and EPAP 5 [1]. Their PaCO₂ was 54.6 mmHg before support and 36.4 mmHg at 3–4 hours, with a rate of 24/min. Beers and colleagues found that bilevel lowered the rate by 23.6% in 77% of 83 children [2]. The simulated child started near Akingbola's value, at 53 mmHg, and without drugs rose to 78.9 mmHg by the fourth hour.

## Teaching points

- Hypercapnia in acute asthma comes from obstruction; treat the obstruction first.
- Oxygen raises the saturation and does not lower the CO₂.
- Bilevel without bronchodilators did not reverse the rise.

## Limitations

The results are VentiVerse simulation output from one deterministic child. In the model the drugs reach full effect within minutes, so they do most of the work and the rate falls less on bilevel than published. The model has no mucus plugging, no change in drug effect over the hours and no mask leak.


## References

1. Akingbola OA, Simakajornboon N, Hadley EF, Hopkins RL. Noninvasive positive-pressure ventilation in pediatric status asthmaticus. *Pediatr Crit Care Med*. 2002;3(2):181–184. doi:10.1097/00130478-200204000-00017
2. Beers SL, Abramo TJ, Bracken A, Wiebe RA. Bilevel positive airway pressure in the treatment of status asthmaticus in pediatrics. *Am J Emerg Med*. 2007;25(1):6–9. doi:10.1016/j.ajem.2006.07.001
