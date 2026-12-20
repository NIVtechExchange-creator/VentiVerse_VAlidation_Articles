# Acute Severe Asthma in a Child: Drugs First, Then Bilevel Support

### 9-year-old, 30 kg child

## The patient

A 9-year-old weighing 30 kg arrives with acute severe asthma. He has been given 30% oxygen and nothing else. The order in which the next steps are taken matters more than the choice of any one of them.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Acute severe asthma is usually reversible with medical therapy. Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle. Edema and mucus respond more slowly, to corticosteroids and to time, which is why early improvement after bronchodilators is often partial. A child's airways are narrower than an adult's, so the same bronchospasm, edema and mucus remove a larger share of the lumen.

Obstruction is patchy. When expiratory time is shorter than the slow units need, the trapped gas raises the end-expiratory lung volume, and the elastic recoil of that trapped volume is the intrinsic PEEP. In children, bilevel NIV is used much more often than intubation.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every step taken, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### On arrival, 30% oxygen, untreated

PaCO₂ 79.0 mmHg with a pH of 7.07: a severe respiratory acidosis. He is breathing 34 times a minute with a tidal volume of 148 mL, 4.9 mL/kg, intrinsic PEEP of 3.8 cmH₂O and a dead-space fraction of 68%, so only a third of a minute ventilation of 5.0 L/min reaches the alveoli. He is using 63% of his inspiratory capacity on every breath, which no child sustains for long.

His saturation is 93.5% and his PaO₂ 105 mmHg. A child in this state, with a pH of 7.07, can look acceptable on the pulse oximeter because he is receiving 30% oxygen.

### After salbutamol, ipratropium, corticosteroid and magnesium

The drugs treat the obstruction that causes everything else. Airway resistance falls, so intrinsic PEEP falls from 3.8 to 1.6 cmH₂O, the tidal volume rises from 148 to 184 mL and the dead-space fraction falls from 68% to 56%. PaCO₂ falls from 79.0 to 43.7 mmHg and the pH recovers to 7.32. The effort more than halves, from 63% to 27% of capacity. This is the single largest change in the case, and it comes from drugs, not from a machine.

### S/T 12 over 5 with a backup of 12

Adding support on top of the drugs raises the tidal volume further, to 203 mL, lowers PaCO₂ to 39.8 mmHg and reduces the effort from 27% to 20% of capacity. The EPAP of 5 cmH₂O is set against the residual intrinsic PEEP of about 1.9 cmH₂O, so the child no longer has to generate that pressure before gas enters. The gains are real and smaller than the drugs': noninvasive ventilation in asthma buys time and reduces work while the drugs act, and is not a substitute for them.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on arrival and on S/T 12 over 5 after the drugs: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The arrival state pairs a PaCO₂ of 79 mmHg with a saturation of 93.5%, which is the combination that misleads. The oxygen is adequate because he is receiving 30% while the ventilation is failing, and the reason the ventilation is failing is visible in three columns together: a tidal volume of only 148 mL, a rate of 34/min that leaves too little expiratory time, and 3.8 cmH₂O of trapped pressure that must be overcome before each breath. In a child with asthma, a normal or rising CO₂ is an emergency however the saturation looks.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Intrinsic PEEP is the trapped pressure the child must overcome before gas can enter. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.30, no treatment | 93.5 | 105 | 79.0 | 7.07 | 34 | 148 | 63 | 0 |
| A: salbutamol, ipratropium, corticosteroid and magnesium | 98.9 | 137 | 43.7 | 7.32 | 36 | 184 | 27 | 0 |
| Final: S/T 12/5, backup 12 | 99.0 | 138 | 39.8 | 7.35 | 34 | 203 | 20 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Akingbola and colleagues treated children with status asthmaticus and respiratory acidosis with noninvasive ventilation after standard drug therapy, and reported a fall in PaCO₂ from about 54.6 mmHg and improvement in clinical score without intubation, with pressures close to those used here [1]. Randomized paediatric data show that bilevel ventilation added to standard treatment reduces the respiratory rate and the clinical asthma score and shortens the need for supplemental oxygen [2]. The published emphasis is consistent with the order demonstrated here: inhaled bronchodilators, systemic corticosteroid and magnesium first, with noninvasive support for the child who remains hypercapnic or exhausted, and EPAP set against the measured trapping [3].

## Ventilation strategy: key takeaways

- **A reassuring saturation can hide a pH of 7.07.** Measure the gas in a child with asthma who is tiring.
- **Drugs do most of the work.** They took PaCO₂ from 79 to 44 mmHg and halved the effort.
- **Trapping is the mechanism.** Intrinsic PEEP fell from 3.8 to 1.6 cmH₂O with bronchodilation.
- **Set EPAP against the trapping, not higher.** Five cmH₂O matched the residual 1.9 cmH₂O without adding to it.
- **Support buys time; it does not treat asthma.** Use it for the exhausted or hypercapnic child while the drugs act.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. The drug effects are applied as step changes in resistance and inflammation rather than with their clinical time courses, and each drug's contribution cannot be separated in this run. Mask tolerance, agitation and the sedation needed to deliver noninvasive ventilation to a frightened child are not modeled.

## References

1. Akingbola OA, Simakajornboon N, Hadley EF, Hopkins RL. Noninvasive positive-pressure ventilation in pediatric status asthmaticus. *Pediatr Crit Care Med*. 2002;3(2):181–184. doi:10.1097/00130478-200204000-00017
2. Basnet S, Mander G, Andoh J, Klaska H, Verhulst S, Koirala J. Safety, efficacy, and tolerability of early initiation of noninvasive positive pressure ventilation in pediatric patients admitted with status asthmaticus: a pilot study. *Pediatr Crit Care Med*. 2012;13(4):393–398. doi:10.1097/PCC.0b013e318238b07a
3. Global Initiative for Asthma. Global strategy for asthma management and prevention. 2023. https://ginasthma.org
