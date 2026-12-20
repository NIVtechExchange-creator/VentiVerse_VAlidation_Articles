# Not Enough Pressure in Pediatric Asthma

### 9-year-old, 30 kg male

## The patient

The 9-year-old boy from Cases 64 and 65 is on CPAP 5 by oronasal mask after the four drugs. He is still breathing 36/min. The team must change his support so that his PaCO₂ falls below 37 mmHg and his rate comes down.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Acute severe asthma is usually reversible with medical therapy. Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle. Edema and mucus respond more slowly, to corticosteroids and to time, which is why early improvement after bronchodilators is often partial. A child's airways are narrower than an adult's, so the same bronchospasm, edema and mucus remove a larger share of the lumen.

Obstruction is patchy. When expiratory time is shorter than the slow units need, the trapped gas raises the end-expiratory lung volume, and the elastic recoil of that trapped volume is the intrinsic PEEP. In children, bilevel NIV is used much more often than intubation.

Chapter 39 models acute severe asthma as high, drug-responsive airway resistance. Expiration is slow, so gas is trapped and intrinsic PEEP builds up. Bronchodilators and steroids lower the resistance; pressure support unloads the muscles; EPAP offsets the intrinsic PEEP the muscles must overcome before each breath.

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run awake for 4 hours. Pressures are in cmH₂O.*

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

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on CPAP 5 and on S/T 18/6: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each 4-hour run. Effort is peak muscle pressure as a percentage of maximum; PEEPi is intrinsic PEEP. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | PIP (cmH₂O) | Effort (%) | PEEPi (cmH₂O) |
|---|---|---|---|---|---|---|---|---|---|
| Found | 98.8 | 135 | 44.3 | 7.31 | 36 | 188 | 5 | 28 | 1.7 |
| A | 98.8 | 134 | 44.4 | 7.31 | 36 | 188 | 8 | 28 | 1.7 |
| B | 99.0 | 138 | 39.5 | 7.36 | 34 | 203 | 11 | 20 | 1.9 |
| C | 98.8 | 133 | 43.0 | 7.33 | 35 | 193 | 12 | 25 | 1.8 |
| D | 99.1 | 138 | 37.8 | 7.38 | 33 | 210 | 15 | 16 | 2.0 |
| Final | 99.2 | 138 | 36.5 | 7.39 | 31 | 216 | 17 | 14 | 2.1 |

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath in the fourth hour of each 4-hour run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 5, A = CPAP 8, B = S/T 12/5, C = S/T 12/10, D = S/T 16/6, Final = S/T 18/6. VentiVerse simulation output.*

## How this compares with real patients

Akingbola and colleagues treated children in status asthmaticus with noninvasive ventilation, starting at IPAP 12 and EPAP 5 [1]. Their PaCO₂ was 54.6 mmHg before support and 36.4 mmHg at 3–4 hours, with a rate of 24/min. Beers and colleagues found that bilevel lowered the rate by 23.6% in 77% of 83 children [2]. The simulated rate fell by 12%, about half the fall Beers reported. Chapter 39 discusses this: in the model the drugs do most of the work, and the rate responds less to support than in children.

## Ventilation strategy: key takeaways

- **Drugs first.** Bronchodilators and steroids lower the resistance and do most of the work; support is added to them, not used instead of them.
- **Pressure support ventilates.** In bilevel, ventilation follows the pressure support (IPAP minus EPAP), not the EPAP. More CPAP did not lower PaCO₂.
- **EPAP offsets intrinsic PEEP.** Here the intrinsic PEEP was about 2 cmH₂O, so an EPAP of 5–6 was enough. Raising EPAP without raising IPAP takes support away.
- **Oxygenation is not the problem.** SaO₂ stayed near 99% on every setting; judge the support by PaCO₂, pH, rate and effort.
- **If the child is intubated,** Chapter 39 supports controlled hypoventilation with a low rate and short Ti; external PEEP raised the plateau pressure one-for-one.

## Limitations

The results are VentiVerse simulation output from one deterministic child. In the model the drugs reach full effect within minutes, so they do most of the work and the rate falls less on bilevel than published. The model has no mucus plugging, no change in drug effect over the hours and no mask leak.

## References

1. Akingbola OA, Simakajornboon N, Hadley EF, Hopkins RL. Noninvasive positive-pressure ventilation in pediatric status asthmaticus. *Pediatr Crit Care Med*. 2002;3(2):181–184. doi:10.1097/00130478-200204000-00017
2. Beers SL, Abramo TJ, Bracken A, Wiebe RA. Bilevel positive airway pressure in the treatment of status asthmaticus in pediatrics. *Am J Emerg Med*. 2007;25(1):6–9. doi:10.1016/j.ajem.2006.07.001
