# Oxygen on the Ward in Obesity Hypoventilation

### 52-year-old, 127 kg male


## The patient

The patient is 52, 170 cm tall and 127 kg (BMI 44). His bicarbonate was 30 mmol/L before this admission, though nobody had asked why. He came in with cellulitis of the leg. Overnight his SpO₂ was 86%, and the night team gave him 50% oxygen by Venturi mask. By morning he is drowsy, SpO₂ 98%, breathing 10 times a minute. His gas on FiO₂ 0.50 shows pH 7.18, PaCO₂ 85 mmHg and PaO₂ 146 mmHg. The case asks for an SpO₂ of 88–92% and a falling PaCO₂.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 26 models obesity hypoventilation as a low resting lung volume, a heavy chest wall and a blunted response to CO₂. Such a patient leans on his hypoxic drive, and high oxygen takes it away.

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. EPAP and IPAP are in cmH₂O.*

## What happened

Left on the night's 50% oxygen, the simulated patient kept drifting. In the second hour his rate was 9.6/min, PaCO₂ 84.5 mmHg and pH 7.18, with an SaO₂ of 97.8% that reassured no one who looked at the gas.

### Attempt A: turn the oxygen down

The day team saw the high saturation, blamed the oxygen and turned it down to 28%. That was the right direction. His rate rose to 15.7/min and PaCO₂ fell to 71.0 mmHg (pH 7.25), with SaO₂ 93.3%. But a pH of 7.25 is still an acidosis, and he was breathing on his own against a heavy chest.

### Attempt B: no oxygen at all

If oxygen raises the CO₂, the next thought is to take it all away. On room air his rate rose to 23/min and PaCO₂ fell to 58.8 mmHg, pH 7.33. His SaO₂ fell to 87.2% (PaO₂ 62 mmHg), below the target. Removing oxygen restored his drive, but it did not ventilate him; it only made him breathe faster.

### Attempt C: CPAP for the airway

He is obese and he snores, so the on-call team put him on CPAP 10 with 28% oxygen. PaCO₂ was 69.5 mmHg (pH 7.26), little different from the same oxygen without CPAP. CPAP holds the airway open. It does not add tidal volume, and he had no obstruction to treat while awake.

### Final: bilevel S/T with controlled oxygen

Bilevel S/T at 18/8 with a backup rate of 15 and 28% oxygen added what he lacked. His tidal volume rose from 424 to 574 mL, and in the second hour every breath was a backup breath. PaCO₂ fell to 54.4 mmHg, pH 7.36, with SaO₂ 94.7%. That is above the 88–92% target, so the team tried room air on the same settings: SaO₂ 88.7% and PaCO₂ 50.9 mmHg, pH 7.39. Once ventilation is supported, his oxygen need is small.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.50 and at Final: S/T 18/8, backup 15, FiO₂ 0.28: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Setting | VT (mL) | Rate (/min) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | SaO₂ (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.50 | 485 | 9.6 | 84.5 | 7.18 | 146 | 97.8 | 24.0 |
| A: FiO₂ 0.28 | 424 | 15.7 | 71.0 | 7.25 | 88 | 93.3 | 20.9 |
| B: room air | 386 | 23.3 | 58.8 | 7.33 | 62 | 87.2 | 19.1 |
| C: CPAP 10, FiO₂ 0.28 | 426 | 17.1 | 69.5 | 7.26 | 83 | 92.4 | 20.9 |
| Final: S/T 18/8, backup 15, FiO₂ 0.28 | 574 | 15.0 | 54.4 | 7.36 | 82 | 94.7 | 0.0 |
| Check: S/T 18/8, room air | 578 | 15.0 | 50.9 | 7.39 | 60 | 88.7 | 0.3 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.50; A = FiO₂ 0.28; B = room air; C = CPAP 10, FiO₂ 0.28; Final = S/T 18/8, backup 15, FiO₂ 0.28; Check = S/T 18/8, room air. VentiVerse simulation output.*

## How this compares with real patients

Hollier et al. gave stable OHS patients FiO₂ 0.28 and 0.50 for 20 minutes in a randomized crossover study. Both kept SpO₂ at 98–100%. PaCO₂ rose by 0.3 kPa (about 2.3 mmHg) on 0.28 and 0.5 kPa (about 3.8 mmHg) on 0.50, and 0.50 caused acidemia [1]. Minute ventilation fell within 5 minutes, and the size of that fall predicted the rise in CO₂. The direction in the model is the same, but the size is not. Over 2 hours, the model's PaCO₂ rose about 26 mmHg more on 0.50 than on room air, far more than the trial's 20-minute changes. The model's drive falls with oxygen faster and further than these patients' did.

The ATS guideline suggests that patients hospitalized with respiratory failure and suspected OHS be discharged on noninvasive ventilation until they have outpatient testing and a sleep-laboratory titration, ideally within 2–3 months [2].

## Ventilation strategy: key takeaways

- In a CO₂ retainer, a high SpO₂ on oxygen hides hypoventilation. Get a gas.
- Taking the oxygen away restores drive but does not ventilate the patient.
- CPAP treats the airway, not hypoventilation.
- Once ventilation is supported, titrate oxygen to 88–92%.
- An unexplained high bicarbonate in an obese patient is a clue to OHS.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The model's fall in drive with oxygen is larger than measured in stable OHS. The cellulitis, its fever and any sedation were not modeled, and the patient was awake throughout.

## References

1. Hollier CA, Harmer AR, Maxwell LJ, Menadue C, Willson GN, Unger G, et al. Moderate concentrations of supplemental oxygen worsen hypercapnia in obesity hypoventilation syndrome: a randomised crossover study. *Thorax*. 2014;69(4):346–353. doi:10.1136/thoraxjnl-2013-204389
2. Mokhlesi B, Masa JF, Brozek JL, Gurubhagavatula I, Murphy PB, Piper AJ, et al. Evaluation and management of obesity hypoventilation syndrome. An official American Thoracic Society clinical practice guideline. *American Journal of Respiratory and Critical Care Medicine*. 2019;200(3):e6–e24. doi:10.1164/rccm.201905-1071ST
