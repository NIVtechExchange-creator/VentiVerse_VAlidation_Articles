# DMD: Chronic Respiratory Failure on Nasal NIV

### Male with Duchenne muscular dystrophy (Segall, 1988)

## The published patient

In one of the first reports of nasal mask ventilation in Duchenne muscular dystrophy, a patient in chronic respiratory failure had his transcutaneous CO₂ and O₂ recorded continuously. Without ventilation his mean transcutaneous PCO₂ was 72 mmHg and his PO₂ 38 mmHg. With nasal mask ventilation, and no added oxygen, they became 43 and 62 mmHg. Treatment in sleep kept him improved for more than 18 months [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published in the abstract [1].*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## From the paper to the model

The abstract gives only the two pairs of transcutaneous values. Everything else was assumed: an adult DMD patient aged 22, 160 cm and 45 kg; expiratory pressure 10% of predicted; and inspiratory pressure 15% or 10% of predicted, to bracket the weakness. A PCO₂ of 72 mmHg that has lasted for months implies a raised bicarbonate, set to 35 mmol/L. His ventilator settings were not given, so the model used S/T 10/4 with a backup rate of 12/min on a nasal mask. Run D repeats run C with bicarbonate back to 26 mmol/L, as it would be after months of treatment. The runs are supine.

![Settings](fig_settings.png)

*Figure 2. The patients and settings simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

### A and B: no support

With MIP 15%, the model's PaCO₂ was 59.0 mmHg awake and 63.4 mmHg asleep; with MIP 10% it was 58.9 and 66.6 mmHg. His mean was 72. The weaker patient slept 2.2 of the 6 hours, against 5.8 for run A, and his saturation was below 90% for 61% of that sleep.

### C: S/T 10/4, bicarbonate still 35

In sleep the model's PaCO₂ fell only to 59.1 mmHg, against his 43, although the time below 90% fell to 0%.

### D: S/T 10/4, bicarbonate 26

With the bicarbonate normalized, the same settings gave a sleep PaCO₂ of 45.8 mmHg and a PaO₂ of 89 mmHg.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs A, C and D about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on run C.** NIV raises his ventilation, but with bicarbonate held at 35 mmol/L the breathing controller still defends a high CO₂, so PaCO₂ falls by only a few mmHg in one night. His fall to 43 mmHg was recorded after treatment had begun, over a period in which the kidneys would have excreted the extra bicarbonate. Run D shows where the model goes once that has happened.

## Published versus VentiVerse

![Published versus VentiVerse, untreated](fig_compare.png)

*Figure 4. Runs A and B in sleep against his values without ventilation (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![Published versus VentiVerse, NIV](fig_compare2.png)

*Figure 5. Runs C and D in sleep against his values with nasal ventilation (dashed line). VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | Lowest SaO₂ (%) | RR (/min) | VT (mL) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 59.0 | 74 | 7.39 | 93.0 | 92 | 18.9 | 209 | 0 |
| A, asleep | 63.4 | 69 | 7.35 | 90.3 | 82 | 23.1 | 176 | 26 |
| B, awake | 58.9 | 74 | 7.39 | 93.0 | 92 | 25.5 | 182 | 0 |
| B, asleep | 66.6 | 65 | 7.33 | 87.4 | 70 | 33.7 | 148 | 61 |
| C, awake | 56.3 | 77 | 7.41 | 93.9 | 92 | 12.1 | 273 | 0 |
| C, asleep | 59.1 | 74 | 7.38 | 92.8 | 91 | 12.1 | 250 | 0 |
| D, awake | 42.9 | 92 | 7.39 | 96.9 | 96 | 12.7 | 319 | 0 |
| D, asleep | 45.8 | 89 | 7.37 | 96.3 | 94 | 12.6 | 286 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 6. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs A–D. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **Untreated, the model is less hypercapnic than he was.** Its sleep PaCO₂ is below his 72 mmHg even at MIP 10%, and its PO₂ is far higher than his 38.
- **On NIV with normalized bicarbonate the model matches.** Sleep PaCO₂ is close to his 43 mmHg.
- **Bicarbonate decides how fast PaCO₂ falls.** On the first night of NIV the model's PaCO₂ falls little; the full fall needs the bicarbonate to normalize.
- **Oxygenation does not match.** His very low PO₂ points to collapsed, poorly ventilated lung that the model does not have. Transcutaneous PO₂ also usually reads below arterial PO₂ in adults.

## Limitations

The published values come from the abstract; the full text was not available. Age, size, strength, bicarbonate and ventilator settings were all assumed, and the comparison is between transcutaneous values and the model's arterial values. The values are VentiVerse simulation output from one deterministic patient. Scoliosis, which is common at this stage of DMD, is not in the model.

## References

1. Segall D. Noninvasive nasal mask-assisted ventilation in respiratory failure of Duchenne muscular dystrophy. *Chest*. 1988;93(6):1298–1300. doi:10.1378/chest.93.6.1298
