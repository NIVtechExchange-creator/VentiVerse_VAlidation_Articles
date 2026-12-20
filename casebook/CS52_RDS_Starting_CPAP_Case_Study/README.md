# Starting CPAP at Birth for Respiratory Distress Syndrome

### Preterm newborn at 28 weeks, 1.0 kg male


## The patient

The infant was born at 28 weeks and weighs 1.0 kg. Within minutes he is grunting, with recession and a rate of 77/min on room air. His SpO₂ is 79%, and his gas shows pH 7.12 and PaCO₂ 58 mmHg. The team must start noninvasive support that brings his SaO₂ to at least 92% and his PaCO₂ below 45 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 47 models RDS as surfactant-deficient saccules that collapse at end-expiration. Blood that passes the collapsed units is not oxygenated (shunt), and the open units must do all the ventilating. Distending pressure reopens collapsed units; oxygen does not.

## The disease

RDS is the commonest cause of respiratory failure in preterm infants. Type II pneumocytes of the immature lung produce too little surfactant, so the surface tension of the saccular lining stays high. By the Laplace relation, a small saccule with high surface tension needs a high pressure to stay open, and at end-expiration many saccules collapse. Protein-rich fluid leaks into the airspaces and forms hyaline membranes.

Compliance falls to about 0.3–0.4 mL/cmH₂O/kg, and blood flowing past unventilated units produces shunt. Lung volume is the variable that moves most: FRC rises with PEEP and after surfactant. Oxygen raises the saturation but does not reopen the lung.

*From Chapter 47 (Neonatal Respiratory Distress Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 3 hours in VentiVerse. Pressures are in cmH₂O.*

## What happened

On room air the simulated infant settled at a rate of 77/min with 5.1 mL breaths. Over 3 hours his SaO₂ drifted down to 80% and his PaCO₂ rose to 57.6 mmHg.

### Attempt A: oxygen first

The first instinct was to fix the number on the oximeter. Oxygen at 40% by prongs, without pressure, raised his SaO₂ to 91.0%. His breathing slowed from 77 to 60/min, his breaths stayed at 5.3 mL, and his PaCO₂ rose to 63.4 mmHg (pH 7.08). The saturation looked almost acceptable while the infant ventilated less.

### Attempt B: gentle CPAP

Worried about overdistending a 1 kg lung, the team started CPAP at 4 cmH₂O with 30% oxygen. His breaths grew to 5.7 mL and his PaCO₂ fell to 48.3 mmHg. His SaO₂ was 91.7%, on less oxygen than in Attempt A. Both goals were still missed.

### Attempt C: CPAP 6

CPAP 6 is a common starting level. His PaCO₂ fell to 45.4 mmHg and his SaO₂ reached 92.0%. Both were at the edge of their goals, and his effort fell from 39% to 24% of maximum.

### Attempt D: weaning the oxygen too early

With the saturation at 92%, the oxygen was weaned to 25% to limit hyperoxia. His SaO₂ fell to 90.6%. On this CPAP level the oxygen was not yet the problem; the lung volume was.

### Attempt E: CPAP 7

The oxygen went back to 30% and CPAP rose by one step. His PaCO₂ was 44.4 mmHg and his SaO₂ 92.2%. That met both goals, with almost no margin.

### Final: CPAP 8, FiO₂ 0.30

CPAP 8, the level used at birth in the COIN trial, gave a PaCO₂ of 43.5 mmHg and an SaO₂ of 92.4%, at a rate of 60/min with 6.0 mL breaths. His effort fell to 22% of maximum. Each step of pressure from 4 to 8 cmH₂O lowered his PaCO₂, but the SaO₂ gained less than 1% over that range. In this preset most of the remaining shunt does not reopen at these pressures.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: CPAP 8, FiO₂ 0.30: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means from the third hour of each 3-hour run.

| Setting | PaCO₂ (mmHg) | pH | SaO₂ (%) | PaO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) |
|---|---|---|---|---|---|---|---|
| Found: room air | 57.6 | 7.12 | 79.8 | 59 | 77 | 5.1 | 39 |
| A: FiO₂ 0.40, no CPAP | 63.4 | 7.08 | 91.0 | 87 | 60 | 5.3 | 40 |
| B: CPAP 4, FiO₂ 0.30 | 48.3 | 7.19 | 91.7 | 77 | 63 | 5.7 | 27 |
| C: CPAP 6, FiO₂ 0.30 | 45.4 | 7.21 | 92.0 | 76 | 61 | 5.9 | 24 |
| D: CPAP 6, FiO₂ 0.25 | 44.9 | 7.22 | 90.6 | 71 | 63 | 5.9 | 24 |
| E: CPAP 7, FiO₂ 0.30 | 44.4 | 7.22 | 92.2 | 76 | 61 | 6.0 | 23 |
| Final: CPAP 8, FiO₂ 0.30 | 43.5 | 7.23 | 92.4 | 75 | 60 | 6.0 | 22 |
| CPAP 8, FiO₂ 0.35 | 43.9 | 7.23 | 93.2 | 79 | 59 | 6.1 | 22 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.40, no CPAP; B = CPAP 4, FiO₂ 0.30; C = CPAP 6, FiO₂ 0.30; D = CPAP 6, FiO₂ 0.25; E = CPAP 7, FiO₂ 0.30; Final = CPAP 8, FiO₂ 0.30; CPAP 8, FiO₂ 0.35 = CPAP 8, FiO₂ 0.35. VentiVerse simulation output.*

## How this compares with real patients

In the COIN trial, 610 infants born at 25–28 weeks were randomized at 5 minutes to nasal CPAP at 8 cmH₂O or to intubation [1]. Death or BPD was similar in the two groups; 46% of the CPAP group were intubated within 5 days, and pneumothorax was more frequent with CPAP (9% against 3%).

Dargaville and colleagues and Gulczyńska and colleagues found that an early FiO₂ of about 0.30 or more on CPAP predicts CPAP failure [2,3]. R. needed 30% oxygen on CPAP 8 to reach 92%, so in the clinic he would sit at that threshold and be watched closely for surfactant.

Elgellab and colleagues measured a 43% rise in tidal volume when nasal CPAP went from 0 to 8 cmH₂O in preterm infants [4]. In this case the rise from room air was 16% at CPAP 6 and 20% at CPAP 8, smaller than published. The direction matches; the size does not, and Chapter 47 discusses the recruitment model.

## Ventilation strategy: key takeaways

- In RDS, oxygen without distending pressure can raise the saturation while ventilation gets worse.
- CPAP lowered PaCO₂ and effort at every step from 4 to 8 cmH₂O.
- Weaning oxygen before the lung volume is restored drops the saturation again.
- An FiO₂ near 0.30 on CPAP is a published warning sign of CPAP failure.

## Limitations

The results are VentiVerse simulation output from one deterministic preterm infant. The model has no surfactant therapy, no airway leak through the mouth, no pneumothorax and no apnea of prematurity. It underestimates the rise in tidal volume on CPAP. Its circulation is scaled to a 1 kg infant (cardiac output 0.3 L/min, heart rate 130–160/min).


## References

1. Morley CJ, Davis PG, Doyle LW, Brion LP, Hascoet JM, Carlin JB. Nasal CPAP or intubation at birth for very preterm infants. *New England Journal of Medicine*. 2008;358(7):700–708. doi:10.1056/NEJMoa072788
2. Dargaville PA, Aiyappan A, De Paoli AG, Dalton RGB, Kuschel CA, Kamlin CO, et al. Continuous positive airway pressure failure in preterm infants: incidence, predictors and consequences. *Neonatology*. 2013;104(1):8–14. doi:10.1159/000346460
3. Gulczyńska E, Szczapa T, Hożejowski R, Borszewska-Kornacka MK, Rutkowska M. Fraction of inspired oxygen as a predictor of CPAP failure in preterm infants with respiratory distress syndrome: a prospective multicenter study. *Neonatology*. 2019;116(2):171–178. doi:10.1159/000499674
4. Elgellab A, Riou Y, Abbazine A, Truffert P, Matran R, Lequien P, et al. Effects of nasal continuous positive airway pressure (NCPAP) on breathing pattern in spontaneously breathing premature newborn infants. *Intensive Care Medicine*. 2001;27(11):1782–1787. doi:10.1007/s00134-001-1117-1
