# DMD: Extubation After LVAD Implantation

### 20-year-old male (Kim et al., 2021)

## The published patient

A 20-year-old man with Duchenne muscular dystrophy had end-stage heart failure and received a left ventricular assist device (LVAD). His vital capacity was 0.75 L, 26% of predicted. After respiratory training before surgery, he was extubated within 6 hours of the operation on nasal oxygen, without NIV. His blood gases were measured before and after extubation and on the next day [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

## From the paper to the model

The paper gives his height, weight and vital capacity, but not his respiratory muscle strength. The model used inspiratory and expiratory pressures of 20% of predicted (22 and 31 cmH₂O), and lung compliance was fitted so that the upright vital capacity was 0.75 L (63 mL/cmH₂O). Bicarbonate was set to 25.7 mmol/L. The runs are supine. The model has no heart failure, no LVAD, no anesthetic drugs and no surgery.

![Settings](fig_settings.png)

*Figure 2. The states simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep.*

## What happened

### B: pressure support before extubation

On PSV 9 cmH₂O, PEEP 5 and FiO₂ 0.50 the model breathed 355 mL at 9.3/min, with a PaCO₂ of 41.9 mmHg. Its saturation was 99.9% and its PaO₂ 280 mmHg; his SpO₂ was 94–96%.

### A: extubated on 2 L/min nasal oxygen

Awake, the model's PaCO₂ was 48.1 mmHg and pH 7.34, against his 52 and 7.31 just after extubation. In sleep it rose to 56.0 mmHg, pH 7.28, against the 54 and 7.33 he reached when he became somnolent. On oxygen the model's saturation stayed at 98.4% in sleep, so the oximeter would not have shown the rise in CO₂.

### C: extubated, room air

Without oxygen the model's awake PaCO₂ was 47.3 mmHg; the next day he had 43 mmHg, pH 7.36. In sleep the model's PaCO₂ was 53.5 mmHg.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs B, A and C about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on oxygenation.** The model's PaO₂ is 280 mmHg on FiO₂ 0.50 and 137 mmHg on 2 L/min, against his SpO₂ of 94–96% and PaO₂ of 90. Apart from a small shunt the model's lungs exchange gas normally. After sternotomy and bypass, with a large heart and a small chest, his lungs had collapsed regions that the model does not have.

## Published versus VentiVerse

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Run A, awake (hour 2), against his blood gas just after extubation (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | RR (/min) | VT (mL) | VE (L/min) | VD/VT (%) |
|---|---|---|---|---|---|---|---|---|
| B, awake | 41.9 | 280 | 7.40 | 99.9 | 9.3 | 355 | 3.3 | 26 |
| A, awake | 48.1 | 137 | 7.34 | 98.9 | 17.3 | 210 | 3.6 | 44 |
| A, asleep | 56.0 | 134 | 7.28 | 98.4 | 17.6 | 180 | 3.2 | 53 |
| A, REM | 62.0 | 143 | 7.24 | 98.3 | 16.1 | 134 | 2.2 | 73 |
| C, awake | 47.3 | 88 | 7.35 | 95.9 | 17.9 | 208 | 3.7 | 44 |
| C, asleep | 53.5 | 81 | 7.30 | 93.8 | 21.1 | 171 | 3.6 | 56 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs A, B and C. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **CO₂ after extubation matches.** Awake, the model is about 4 mmHg below his first gas, and in sleep within about 2 mmHg of the highest value he reached.
- **The model predicts the somnolent episode.** Without support, his CO₂ rises when he sleeps, and on oxygen his saturation hides it.
- **Oxygenation does not match.** The model's PaO₂ is much higher than his, because it has none of the lung collapse that follows cardiac surgery.

## Limitations

The values are VentiVerse simulation output from one deterministic patient. Respiratory muscle strength and bicarbonate were assumed. Heart failure, the LVAD, anesthetic drugs, surgery and his scoliosis are not in the model. His next-day gas does not state whether he was on oxygen.

## References

1. Kim HJ, Kim SY, Ju MH, Lee SY, Byeon GJ, Kim HY. Early extubation after left ventricular assist device implantation in a patient with Duchenne muscular dystrophy: a case report. *J Anesth*. 2021;35(3):455–458. doi:10.1007/s00540-021-02925-9
