# Acute Severe Asthma in a Child

### 9-year-old, 30 kg male


## The patient

The child is 9 years old and weighs 30 kg. He has brittle asthma and two previous PICU admissions. Tonight his inhaler gave no relief, and the paramedics' back-to-back salbutamol and intravenous methylprednisolone have helped only partly. He arrives exhausted, breathing 38 times a minute, speaking two or three words at a time, with a peak flow of 22% of predicted and a saturation of 90% on a non-rebreather mask. His abdomen moves inward as he breathes in.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The most important number is the PaCO₂. It was 48 mmHg an hour ago and is now 54. In acute asthma a normal or rising PaCO₂ means the child is tiring. The intensivist starts a trial of bilevel noninvasive ventilation (NIV) with a clear threshold for intubation. In children with acute lower-airway obstruction, NIV reduced respiratory rate, accessory-muscle use and dyspnea compared with standard therapy in a randomized crossover study [1], and early NIV was safe and well tolerated in a pediatric pilot trial [2]. In adults, bilevel NIV improved FEV₁ and reduced hospitalization against sham CPAP [3].

## The disease

Acute severe asthma is usually reversible with medical therapy. Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle. Edema and mucus respond more slowly, to corticosteroids and to time, which is why early improvement after bronchodilators is often partial. A child's airways are narrower than an adult's, so the same bronchospasm, edema and mucus remove a larger share of the lumen.

Obstruction is patchy. When expiratory time is shorter than the slow units need, the trapped gas raises the end-expiratory lung volume, and the elastic recoil of that trapped volume is the intrinsic PEEP. In children, bilevel NIV is used much more often than intubation.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried.*

## What happened

### Attempt A: no expiratory pressure for a hyperinflated chest

The registrar, Dr M., reasons that his chest is already overinflated and that any expiratory pressure would make it worse. She sets EPAP at 2 cmH₂O and puts the support into inspiration: IPAP 14, backup 20/min, inspiratory time 0.8 s, FiO₂ 0.50.

The concern about air trapping is correct; the conclusion is not. A child with severe bronchospasm has intrinsic PEEP, pressure that remains in the chest at the end of expiration, and must lower it before each breath can begin. After two hours in VentiVerse, intrinsic PEEP was 4.1 cmH₂O, higher than in any other run with drugs, and inspiratory effort was 29% of his maximum. PaCO₂ had fallen only to 49.7 mmHg.

### Attempt B: EPAP "to be sure"

The consultant on the phone reminds Dr M. that EPAP should counter intrinsic PEEP. She overcorrects to EPAP 10 and keeps a similar IPAP of 16. Pressure support falls to 6 cmH₂O.

EPAP that exceeds intrinsic PEEP no longer reduces the trigger load; it raises lung volume further. In the run, tidal volume fell from 205 to 177 mL, effort rose to 30% of maximum and peak muscle pressure to 20.2 cmH₂O. PaCO₂ was 50.5 mmHg, the highest of the runs with drugs.

### Attempt C: the right pressures without the drugs

He moves to the PICU. The NIV is reset to the published approach, EPAP 5 and IPAP 15 cmH₂O [3,1]. In the handover, though, the nebulized salbutamol and steroid orders do not carry over to the new chart.

Ventilation cannot open the airways. Without bronchodilator and steroid, PaCO₂ was 70.2 mmHg and pH 7.17 after two hours, effort rose to 53% of maximum and intrinsic PEEP to 4.8 cmH₂O. This was the only run that moved toward intubation.

### The final settings: the same pressures with the drugs

With salbutamol and methylprednisolone restored at EPAP 5/IPAP 15, PaCO₂ was 47.8 mmHg, effort 25% of maximum and peak muscle pressure 17.1 cmH₂O, the lowest of the runs. Respiratory rate stayed around 35/min and pH was 7.33; the bronchodilators were still working at two hours. SaO₂ was 99.5–99.8% on FiO₂ 0.50 in every run, so the oxygen should now be lowered.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 14/2, FiO₂ 0.50, backup 20 and at Final: S/T 15/5, FiO₂ 0.50, backup 20: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, mean of the last 30 minutes of each 2-hour blind run.** Effort is peak inspiratory muscle pressure as a percentage of the patient's maximum.

| Run | IPAP/EPAP, drugs | PaCO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | Intrinsic PEEP (cmH₂O) | Pmus (cmH₂O) | Effort (% max) | WOB (J/breath) |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 14/2, salbutamol + steroid | 49.7 | 7.32 | 99.8 | 36.4 | 205 | 4.1 | 19.3 | 29 | 0.31 |
| B | 16/10, salbutamol + steroid | 50.5 | 7.31 | 99.8 | 37.0 | 177 | 3.3 | 20.2 | 30 | 0.28 |
| C | 15/5, no drugs | 70.2 | 7.17 | 99.5 | 33.7 | 161 | 4.8 | 35.5 | 53 | 0.39 |
| Final | 15/5, salbutamol + steroid | 47.8 | 7.33 | 99.8 | 35.3 | 184 | 3.4 | 17.1 | 25 | 0.25 |

All runs used FiO₂ 0.50, backup 20/min and inspiratory time 0.8 s.


Against the case's success criteria (SaO₂ above 94%, pH above 7.35, PaCO₂ below 50 mmHg), every run with drugs passed on SaO₂ and PaCO₂, and none reached a pH of 7.35 within two hours. The longer runs in Chapter 39 continue to improve over four hours.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 14/2, FiO₂ 0.50, backup 20; B = S/T 16/10, FiO₂ 0.50, backup 20; C = S/T 15/5, FiO₂ 0.50, backup 20; Final = S/T 15/5, FiO₂ 0.50, backup 20. VentiVerse simulation output.*

## How this compares with real patients

The published pediatric studies report clinical scores rather than gases at fixed settings. In the Thill crossover study, two hours of NIV lowered respiratory rate and dyspnea scores in children aged about 8 years [1]; in the simulation, NIV with drugs lowered PaCO₂ from 54 to 46–49 mmHg but changed respiratory rate only from 38 to about 35/min. The settings range used in the case, IPAP 14–16 and EPAP 5–6 cmH₂O, matches the adult trial [3]. Chapter 39 compares the asthma presets with these studies.

The differences between the EPAP choices were small in the model, a few millimeters of mercury and a few percent of effort. The difference between ventilation with and without drugs was large. That ordering matches clinical teaching: in asthma, bronchodilators and steroids treat the disease, and NIV buys time for them to work.

## Ventilation strategy: key takeaways

- A rising PaCO₂ in acute asthma signals fatigue. Act early, with a planned threshold for intubation.
- Set EPAP to offset intrinsic PEEP, about 5 cmH₂O here, not to zero and not well above it.
- NIV does not replace bronchodilators and steroids. Check that the drug orders survive every handover.
- Leave time to breathe out: a short inspiratory time and a modest backup rate keep the expiratory time long.
- Lower the oxygen once the child is stable: SaO₂ of 99.8% means FiO₂ 0.50 is more than he needs.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Each run lasted two hours from the admission state with the drugs given at the start, so the effect of the drugs was still developing. Mask tolerance, anxiety, dynamic hyperinflation beyond the model's single compartment and the effects of magnesium and ipratropium were not studied. The VentiVerse case gives a DOI for the Thill et al. study that does not resolve; the correct DOI is cited here.

## References

1. Thill PJ, McGuire JK, Baden HP, Green TP, Checchia PA. Noninvasive positive-pressure ventilation in children with lower airway obstruction. *Pediatric Critical Care Medicine*. 2004;5(4):337–342. doi:10.1097/01.PCC.0000128670.36435.83
2. Basnet S, Mander G, Andoh J, Klaska H, Verhulst S, Koirala J. Safety, efficacy, and tolerability of early initiation of noninvasive positive pressure ventilation in pediatric patients admitted with status asthmaticus: a pilot study. *Pediatric Critical Care Medicine*. 2012;13(4):393–398. doi:10.1097/PCC.0b013e318238b07a
3. Soroksky A, Stav D, Shpirer I. A pilot prospective, randomised, placebo-controlled trial of bilevel positive airway pressure in acute asthmatic attack. Chest. 2003;123(4):1018–1025.
