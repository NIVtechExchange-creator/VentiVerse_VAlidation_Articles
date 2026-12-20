# An Exacerbation of COPD with Hypercapnic Respiratory Failure

### 65-year-old, 72 kg male


## The patient

The patient is a 65-year-old retired factory worker and ex-smoker (40 pack-years) with severe COPD (FEV₁ 28% predicted). He comes to the respiratory ward after three days of increasing breathlessness and green sputum, and he is now drowsy. He uses his accessory muscles, breathes through pursed lips and wheezes throughout. The chest radiograph shows hyperinflation and flat diaphragms without consolidation. He has been started on nebulized bronchodilators and intravenous hydrocortisone.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The raised bicarbonate shows that he retained CO₂ before this illness; the pH shows that this exacerbation has added more. Noninvasive ventilation (NIV) is the first-line ventilatory treatment: with face-mask pressure support, Brochard et al. reversed acute exacerbations and avoided intubation in 12 of 13 patients against 2 of 13 matched historical controls [1], and on general respiratory wards Plant et al. reduced treatment failure from 27% to 15% and in-hospital mortality from 20% to 10% [2]. Guidelines recommend bilevel NIV when pH is 7.35 or lower with a raised PaCO₂ [3]. The skill practice asks for a mode, EPAP, IPAP, FiO₂ and backup rate, plus the drug treatment.

## The disease

A COPD exacerbation is an acute worsening of dyspnea, cough and sputum, most often triggered by viral or bacterial infection. The physiological core is a sudden rise in airway resistance and expiratory flow limitation in a patient who already has little ventilatory reserve. The breathing pattern becomes rapid and shallow, expiration is cut short before the lung empties, and air is trapped. Trapped air raises end-expiratory lung volume, creates intrinsic PEEP and flattens the diaphragm, so each breath costs more effort while delivering less alveolar ventilation.

When the load exceeds the capacity of the respiratory muscles, PaCO₂ rises faster than the kidneys can buffer it and acute respiratory acidosis develops. Many patients with severe COPD live with a chronically raised PaCO₂ and a compensating bicarbonate. The clinical question is therefore whether the acute component is producing acidemia, and whether it is improving with treatment.

*From Chapter 41 (Acute Exacerbation of COPD).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried.*

## What happened

### Attempt A: oxygen first, support second

The night resident, Dr K., is called because the oximeter reads 81%. She starts bilevel NIV through a full-face mask, but cautiously: IPAP 8, EPAP 4 cmH₂O, backup rate 10/min. Her first concern is the saturation, so she sets FiO₂ to 0.60. Within minutes the oximeter reads 100% and the nurse is reassured.

This is a common pattern: the low saturation is the most visible number and is corrected first, while the hypercapnia that is making him drowsy is treated with a "start low" pressure support of only 4 cmH₂O. After two hours in VentiVerse, SaO₂ was 99.9% and PaO₂ 293 mmHg, but PaCO₂ was still 53.6 mmHg and peak inspiratory muscle pressure (Pmus) 14.5 cmH₂O. The monitor looked good; the patient was still working hard.

Free oxygen is not harmless here. Aubier et al. saw PaCO₂ rise by 23 mmHg on 100% oxygen [4], Robinson et al. attributed most of the rise to redistribution of ventilation and perfusion rather than to a fall in breathing [5], and in a prehospital randomized trial oxygen titrated to SpO₂ 88–92% reduced mortality compared with high-flow oxygen [6].

### Attempt B: more pressure, but less EPAP

At the two-hour review he is still drowsy. Dr K. raises IPAP to 14 cmH₂O and reduces FiO₂ to 0.35. She also reasons that, since the chest is hyperinflated, any expiratory pressure must make it worse, so she lowers EPAP to 3 cmH₂O. This is a frequent misunderstanding: EPAP is avoided as a cause of hyperinflation rather than used as a counterweight to intrinsic PEEP. Expiratory flow limitation leaves pressure in the chest at end-expiration that the patient must overcome before a breath can trigger, and external PEEP near that level reduces the load: in Appendini et al., PEEP of 5 cmH₂O reduced the diaphragm pressure–time product, and PEEP with pressure support reduced it most [7].

In VentiVerse the larger pressure support (11 cmH₂O) raised tidal volume to 447 mL and lowered PaCO₂ to 50.8 mmHg, but intrinsic PEEP rose to 4.9 cmH₂O.

### Attempt C and D: the published answer, and what EPAP was worth

The consultant resets the prescription to the case's published answer: S/T mode, IPAP 12, EPAP 6 cmH₂O, backup 14/min, FiO₂ 0.45. PaCO₂ fell to 51.9 mmHg and pH rose to 7.37.

To settle the argument about EPAP, the team repeated attempt B's IPAP of 14 with EPAP restored to 6 (attempt D). Intrinsic PEEP fell from 4.9 to 4.0 cmH₂O, Pmus from 11.0 to 10.4 cmH₂O and the work per breath from 0.41 to 0.34 J, with a *lower* pressure support of 8 instead of 11 cmH₂O. The same unloading was bought with less pressure.

### The final settings: titrating the oxygen down

One number in the answer key did not survive the run. On FiO₂ 0.45 the simulated SaO₂ was 99.6% and PaO₂ 199 mmHg, far above the 88–92% target for a CO₂ retainer [6]. The team lowered the oxygen at the same pressures: FiO₂ 0.28 gave SaO₂ 97.7%, and 0.24 gave 96.0%, with PaCO₂ 51.1–51.3 mmHg and pH 7.38. Even the lowest oxygen the ward could deliver left this simulated patient above the target range.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 8/4, FiO₂ 0.60, backup 10 and at Final: S/T 12/6, FiO₂ 0.28, backup 14: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, mean of the last 30 minutes of each 2-hour blind run.** Bronchodilator, corticosteroid and ipratropium in every run. Pmus is peak inspiratory muscle pressure; WOB is patient work per breath.

| Run | IPAP/EPAP, FiO₂, backup | PaCO₂ (mmHg) | pH | SaO₂ (%) | PaO₂ (mmHg) | RR (/min) | VT (mL) | Intrinsic PEEP (cmH₂O) | Pmus (cmH₂O) | WOB (J/breath) |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 8/4, 0.60, 10 | 53.6 | 7.36 | 99.9 | 293 | 22.6 | 390 | 3.9 | 14.5 | 0.48 |
| B | 14/3, 0.35, 14 | 50.8 | 7.38 | 99.0 | 142 | 22.2 | 447 | 4.9 | 11.0 | 0.41 |
| C | 12/6, 0.45, 14 | 51.9 | 7.37 | 99.6 | 199 | 22.5 | 388 | 3.9 | 12.4 | 0.41 |
| D | 14/6, 0.35, 14 | 50.2 | 7.39 | 99.0 | 142 | 22.1 | 387 | 4.0 | 10.4 | 0.34 |
| Final | 12/6, 0.28, 14 | 51.3 | 7.38 | 97.7 | 107 | 22.3 | 372 | 3.7 | 11.6 | 0.37 |
| Final, FiO₂ 0.24 | 12/6, 0.24, 14 | 51.1 | 7.38 | 96.0 | 87 | 23.5 | 361 | 4.0 | 11.6 | 0.36 |


All six runs passed the skill-practice success criteria (PaCO₂ below 72 mmHg, pH above 7.22, SaO₂ above 88%). The criteria test whether the patient improved, not whether he was over-oxygenated or still working too hard, so the two missteps were caught by reading the run, not by the score.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 8/4, FiO₂ 0.60, backup 10; B = S/T 14/3, FiO₂ 0.35, backup 14; C = S/T 12/6, FiO₂ 0.45, backup 14; D = S/T 14/6, FiO₂ 0.35, backup 14; Final = S/T 12/6, FiO₂ 0.28, backup 14; Final, FiO₂ 0.24 = S/T 12/6, FiO₂ 0.24, backup 14. VentiVerse simulation output.*

## How this compares with real patients

The simulated course matches the published response in direction and size: on NIV, PaCO₂ fell from 64 to about 51 mmHg, pH rose from 7.29 to 7.38 and respiratory rate fell from 31 to about 22/min within two hours. In Brochard et al. PaCO₂ fell and pH rose within the first hour of face-mask pressure support, with a fall in rate [1]; Chapter 41 compares the model with those values in detail. The pH and the early response also predict failure in patients [8].

Two effects are smaller in the model than in patients. EPAP reduced intrinsic PEEP but changed inspiratory effort only a little, whereas Appendini et al. measured a large fall in diaphragm work with PEEP [7]. High oxygen raised PaCO₂ by about 2 mmHg here, much less than the 23 mmHg of Aubier et al. [4]. Both mismatches are listed in Chapter 41. A real patient would show the harm of both missteps more clearly than VentiVerse does.

## Ventilation strategy: key takeaways

- Treat the CO₂, not the oximeter. A saturation of 100% on 60% oxygen hid a PaCO₂ of 54 mmHg and a patient still working hard.
- Titrate oxygen to SpO₂ 88–92% [6]. In this model even the published answer's FiO₂ of 0.45 over-oxygenated the patient.
- EPAP is not the cause of hyperinflation. It offsets intrinsic PEEP and lowers trigger work [7], and it let the same unloading be reached with less pressure support.
- Raise pressure support in steps and check the response: blood gas, respiratory rate, accessory-muscle use and mental state [8].
- Bronchodilators and corticosteroids are part of the prescription, not an afterthought [9].

## Limitations

The results are VentiVerse simulation output from a deterministic model of one patient, not patient data. Each run lasted two hours from the admission state, with the drug effects applied at the start. The model underestimates the effect of EPAP on effort and the effect of oxygen on PaCO₂ compared with published studies (Chapter 41). Mask leak, comfort, sputum clearance and conscious level were not modeled as outcomes.

## References

1. Brochard L, Isabey D, Piquet J, et al. Reversal of acute exacerbations of chronic obstructive lung disease by inspiratory assistance with a face mask. *New England Journal of Medicine*. 1990;323(22):1523–1530.
2. Plant PK, Owen JL, Elliott MW. Early use of non-invasive ventilation for acute exacerbations of chronic obstructive pulmonary disease on general respiratory wards: a multicentre randomised controlled trial. *Lancet*. 2000;355(9219):1931–1935. doi:10.1016/S0140-6736(00)02323-0
3. Rochwerg B, Brochard L, Elliott MW, et al. Official ERS/ATS clinical practice guidelines: noninvasive ventilation for acute respiratory failure. *European Respiratory Journal*. 2017;50:1602426.
4. Aubier M, Murciano D, Milic-Emili J, et al. Effects of the administration of O₂ on ventilation and blood gases in patients with chronic obstructive pulmonary disease during acute respiratory failure. *American Review of Respiratory Disease*. 1980;122(5):747–754. doi:10.1164/arrd.1980.122.5.747
5. Robinson TD, Freiberg DB, Regnis JA, Young IH. The role of hypoventilation and ventilation-perfusion redistribution in oxygen-induced hypercapnia during acute exacerbations of chronic obstructive pulmonary disease. *American Journal of Respiratory and Critical Care Medicine*. 2000;161:1524–1529.
6. Austin MA, Wills KE, Blizzard L, Walters EH, Wood-Baker R. Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting: randomised controlled trial. *BMJ*. 2010;341:c5462. doi:10.1136/bmj.c5462
7. Appendini L, Patessio A, Zanaboni S, et al. Physiologic effects of positive end-expiratory pressure and mask pressure support during exacerbations of chronic obstructive pulmonary disease. *American Journal of Respiratory and Critical Care Medicine*. 1994;149:1069–1076.
8. Confalonieri M, Garuti G, Cattaruzza MS, et al. A chart of failure risk for noninvasive ventilation in patients with COPD exacerbation. *European Respiratory Journal*. 2005;25(2):348–355. doi:10.1183/09031936.05.00085304
9. Dhand R, Jubran A, Tobin MJ. Bronchodilator delivery by metered-dose inhaler in ventilator-supported patients. *American Journal of Respiratory and Critical Care Medicine*. 1995;151:1827–1833.
