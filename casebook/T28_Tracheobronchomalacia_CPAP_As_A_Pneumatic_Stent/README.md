# CPAP as a Pneumatic Stent in Tracheobronchomalacia

### 60-year-old, 80 kg male

## The patient

A 60-year-old man has severe tracheobronchomalacia with normal lungs. He describes a barking cough, breathlessness on exertion and the feeling that something closes in his chest when he breathes out hard. His blood gases are normal, and they stay normal throughout this case. The abnormality is mechanical, and it is only visible if the right variable is measured.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Tracheobronchomalacia (TBM) is softening of the supporting cartilage of the trachea and main bronchi, so that the airway narrows excessively when pressure outside it exceeds pressure inside it. During forced expiration and cough, the expiratory muscles raise pleural pressure far above atmospheric pressure, and beyond the equal pressure point a compliant central airway is compressed.

Collapse is therefore a property of the breathing maneuver as well as of the airway. In the model, collapse at quiet breathing did not change awake PaCO₂: the blood gases are set by the coexisting lung disease, not by tidal collapse.

*From Chapter 54 (Tracheobronchomalacia).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake.*

## What happened

### No device

The gases are normal: PaCO₂ 43.3 mmHg, SaO₂ 96.6%, a rate of 14/min and a tidal volume of 452 mL. The airway is not. On a normal expiratory effort of 10 cmH₂O the large airway narrows by 84% at its worst point in the breath and is still 53% closed at end-expiration, because the lowest transmural pressure reaches -1.9 cmH₂O: the pressure outside the airway exceeds the pressure inside it, and the wall folds in.

### CPAP 8, 12 and 14 cmH₂O

Applied pressure raises the pressure inside the airway throughout expiration, so the transmural pressure stops going negative, and the collapse falls step by step:

- **CPAP 8:** peak collapse 68%, end-expiratory collapse 24%, lowest transmural pressure 2.7 cmH₂O.
- **CPAP 12:** 54% and 14%, transmural pressure 4.9 cmH₂O.
- **CPAP 14:** 47% and 11%, transmural pressure 5.9 cmH₂O.

The blood gases do not move at any step, because they were never abnormal. What changes is the airway, and with it the cough, the exercise tolerance and the sensation the patient describes. This is why CPAP in tracheobronchomalacia is titrated to the airway, by bronchoscopy or dynamic CT, and not to a blood gas.

### A forced expiration on CPAP 14

Raising the expiratory effort from 10 to 20 cmH₂O, which is what a cough or an impatient breath out does, overwhelms the splint: peak collapse returns to 83%, although end-expiratory collapse stays low at 10% because the applied pressure still holds the airway open once the effort ends. A patient on CPAP who forces expiration undoes the treatment during the effort. The practical instruction is to breathe out slowly, through pursed lips, and to use assisted rather than forced coughing.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor with no device and on CPAP 14 during a forced expiration: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** Nothing in Figure 3 or in the first four columns of Table 1 looks abnormal, and that is the point of the example. The disease shows only in the collapse and transmural-pressure columns. A patient of this kind can have a normal blood gas, a normal saturation and a normal spirometric FEV₁ while a large airway closes to within a fifth of its area on every breath out.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Peak collapse is the greatest narrowing of the large airway during the breath; end-expiratory collapse is the narrowing remaining at the end of expiration; the lowest transmural pressure is the smallest pressure difference across the airway wall, negative values meaning the wall is being pushed inward. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaCO₂ (mmHg) | RR (/min) | VT (mL) | Peak collapse (%) | End-expiratory collapse (%) | Lowest transmural pressure (cmH₂O) | Work (J/breath) |
|---|---|---|---|---|---|---|---|---|
| Found: no device, expiratory effort 10 cmH₂O | 96.6 | 43.3 | 14 | 452 | 84 | 53 | -1.9 | 0.19 |
| A: CPAP 8 | 96.5 | 43.3 | 14 | 459 | 68 | 24 | 2.7 | 0.18 |
| B: CPAP 12 | 96.4 | 43.3 | 14 | 463 | 54 | 14 | 4.9 | 0.18 |
| C: CPAP 14 | 96.3 | 43.4 | 15 | 465 | 47 | 11 | 5.9 | 0.18 |
| Check: CPAP 14 with a forced expiration (20 cmH₂O) | 96.3 | 43.4 | 14 | 451 | 83 | 10 | -1.5 | 0.06 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run, which barely change in this case. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The mechanism here is the one described for expiratory central airway collapse: during forced expiration the pleural pressure exceeds the airway pressure downstream of the equal pressure point, and an abnormally compliant airway wall collapses [1]. Applied positive pressure acts as a pneumatic stent, and the published effective range in tracheobronchomalacia is 8–15 cmH₂O, with improvements in expiratory flow, secretion clearance and exercise tolerance rather than in resting blood gas [2,3]. The diagnosis depends on dynamic imaging or bronchoscopy during forced expiration, because a quiet-breathing study can look normal.

## Ventilation strategy: key takeaways

- **Normal gases do not exclude the disease.** PaCO₂ and saturation were unchanged across every setting while collapse fell from 84% to 47%.
- **Titrate to the airway, not to the oximeter.** Bronchoscopy or dynamic CT during expiration shows the endpoint; the blood gas does not.
- **Expect to need 8–15 cmH₂O.** Here 14 cmH₂O brought end-expiratory collapse to 11%.
- **Teach slow expiration.** A forced breath out at 20 cmH₂O restored 83% collapse despite CPAP 14.
- **Think of the cough as the main symptom to treat.** Collapse prevents secretion clearance, and that, not hypoventilation, is what causes repeated infection.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The collapse is modeled at a single representative large airway with a fixed wall compliance, so it cannot represent differing severity between the trachea and the main bronchi, nor the dynamic changes during a true cough. Comfort, mask tolerance and secretion clearance are not modeled.

## References

1. Murgu SD, Colt HG. Tracheobronchomalacia and excessive dynamic airway collapse. *Respirology*. 2006;11(4):388–406. doi:10.1111/j.1440-1843.2006.00862.x
2. Ferguson GT, Benoist J. Nasal continuous positive airway pressure in the treatment of tracheobronchomalacia. *Am Rev Respir Dis*. 1993;147(2):457–461. doi:10.1164/ajrccm/147.2.457
3. Adliff M, Ngato D, Keshavjee S, Brenaman S, Granton JT. Treatment of diffuse tracheomalacia secondary to relapsing polychondritis with continuous positive airway pressure. *Chest*. 1997;112(6):1701–1704. doi:10.1378/chest.112.6.1701
