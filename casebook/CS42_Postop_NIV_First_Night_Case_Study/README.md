# The First Night after Laparotomy

### 58-year-old, 82 kg male


## The patient

It is the first night after his laparotomy. He is 58 and weighs 82 kg. At 02:00 he is drowsy, breathing at 28/min with small breaths, and his SpO₂ is 85–89% on room air. His gas shows pH 7.27, PaCO₂ 53 mmHg and PaO₂ 68 mmHg. He is not vomiting and can protect his airway. The case asks for noninvasive ventilation that brings his PaCO₂ below 45 mmHg and his SaO₂ above 94% while he sleeps.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 38 models his lungs as partly collapsed at the bases, with a smaller resting volume and painful, splinted breathing. Sleep removes the extra drive that kept him breathing adequately during the day. His muscles are not diseased, but the load is high and the drive has fallen.

## The disease

Atelectasis is the loss of aerated lung volume. During general anesthesia, loss of inspiratory muscle tone, the supine position and neuromuscular blockade let dependent lung collapse within minutes of induction. After surgery, incision pain, reflex inhibition of the diaphragm, residual anesthetic and opioid, and abdominal distension prevent the deep breaths and sighs that would reopen it. High inspired oxygen speeds absorption of gas trapped behind closed airways.

Collapsed but perfused units cause shunt, and partly ventilated units cause low V/Q; together they cause hypoxemia with a normal or slightly raised PaCO₂. Diaphragm dysfunction lasts about a week after upper abdominal surgery, and tidal volume falls with the rate rising to keep minute ventilation.

*From Chapter 38 (Postoperative Atelectasis after Upper Abdominal Surgery).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

Left on room air, the simulated night confirmed the nurse's worry. Asleep he averaged PaCO₂ 53.4 mmHg, with peaks of 65.7, and SaO₂ 89.2%. He spent 42% of the night below 90%, and his rate stayed near 28/min with 313 mL breaths.

### Attempt A: oxygen for the saturation

The night nurse's first call is about the saturation, so the first order is oxygen at 40%. The oximeter recovered: sleep SaO₂ was 97.3% and never fell below 96%. His sleep PaCO₂ rose from 53.4 to 59.0 mmHg, with peaks of 73.7 and pH 7.23. Nothing on the bedside monitor showed it. The oxygen took away the hypoxic drive that was holding his rate up: the rate fell from 28 to 20/min.

### Attempt B: CPAP 8 for the atelectasis

The chest film shows basal collapse, so the next order is CPAP 8 with the same oxygen. CPAP recruited enough lung to keep the saturation at 97.5%, but it gave no help with each breath. His sleep PaCO₂ was 58.7 mmHg, almost the same as oxygen alone, and his pH 7.24. His problem at night is ventilation, and CPAP does not ventilate.

### Attempt C: pressure support without a backup rate

The registrar added 5 cmH₂O of pressure support over the PEEP of 8 and left the backup rate off so he could set his own rate. His breaths grew to 423 mL and his sleep PaCO₂ fell to 46.6 mmHg, close but still above 45. During the deepest sleep his PaCO₂ still peaked at 58.6, because nothing made him breathe when his drive dipped.

### Attempt D: full support overnight

To "rest him completely" the next setting was S/T 20/5 with a backup of 16. The ventilator took every breath. His breaths were 824 mL and his sleep PaCO₂ fell to 17.1 mmHg, with pH 7.76. That alkalosis is a hazard in its own right.

### Final: S/T 16/8, backup 12, FiO₂ 0.40

Keeping the PEEP of 8 for the lung, a pressure support of 8 and a backup rate of 12 met both goals. His sleep PaCO₂ was 40.6 mmHg, with peaks to 47.2, his SaO₂ 99.1% and his pH 7.38. He triggered 65% of his breaths, and the backup covered the rest.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: S/T 16/8, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means over the sleep period of each night. Rate, VT and pH are means from the second hour to the end.

| Setting | Sleep PaCO₂ (mmHg) | Peak PaCO₂ | Sleep SaO₂ (%) | Time < 90% (%) | VT (mL) | Rate (/min) | pH |
|---|---|---|---|---|---|---|---|
| Found: room air | 53.4 | 65.7 | 89.2 | 42 | 313 | 28.2 | 7.27 |
| A: FiO₂ 0.40 | 59.0 | 73.7 | 97.3 | 0 | 341 | 19.9 | 7.23 |
| B: CPAP 8, FiO₂ 0.40 | 58.7 | 73.1 | 97.5 | 0 | 349 | 19.7 | 7.24 |
| C: PSV 13/8, no backup | 46.6 | 58.6 | 98.8 | 0 | 423 | 16.8 | 7.32 |
| D: S/T 20/5, backup 16 | 17.1 | 20.5 | 99.7 | 0 | 824 | 16.0 | 7.76 |
| Final: S/T 16/8, backup 12 | 40.6 | 47.2 | 99.1 | 0 | 509 | 13.7 | 7.38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.40; B = CPAP 8, FiO₂ 0.40; C = PSV 13/8, no backup; D = S/T 20/5, backup 16; Final = S/T 16/8, backup 12. VentiVerse simulation output.*

## How this compares with real patients

Jaber et al. randomized 293 patients with hypoxemic respiratory failure within 7 days of abdominal surgery to NIV or standard oxygen [1]. NIV used pressure support of 5–15 cmH₂O and PEEP of 5–10 cmH₂O. Reintubation within 7 days fell from 45.5% to 33.1%, and healthcare-associated infections from 49.2% to 31.4%. Gas exchange did not differ significantly between the groups. The final setting here, PEEP 8 and PS 8, sits in the middle of the trial's range. The trial excluded patients who could not protect their airway, as does this case.

Squadrone et al. showed that CPAP with oxygen lowered intubation from 10% to 1% in patients hypoxemic after abdominal surgery [2]. Those patients were hypoxemic but not hypercapnic. The model agrees that CPAP helps the oxygen; this case shows that it does not help a patient whose problem at night is ventilation.

## Ventilation strategy: key takeaways

- A drowsy post-operative patient with a falling saturation may be hypoventilating; check the CO₂.
- Oxygen corrects the oximeter and can let the PaCO₂ climb unseen.
- CPAP treats atelectasis; it does not ventilate.
- Pressure support without a backup rate leaves the deepest sleep unprotected.
- Full support overnight over-ventilates; aim for the target, not for zero effort.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Pain, opioids, abdominal distension and secretions were not modeled, though they drive most post-operative respiratory failure. The model's sleep reduces drive in the same way each night. Jaber's patients were selected for hypoxemia, not hypercapnia, so the trial supports NIV after abdominal surgery but does not test this patient's gases.


## References

1. Jaber S, Lescot T, Futier E, Paugam-Burtz C, Seguin P, Ferrandiere M, et al. Effect of noninvasive ventilation on tracheal reintubation among patients with hypoxemic respiratory failure following abdominal surgery: a randomized clinical trial. *JAMA*. 2016;315(13):1345–1353. doi:10.1001/jama.2016.2706
2. Squadrone V, Coha M, Cerutti E, Schellino MM, Biolino P, Occella P, et al. Continuous positive airway pressure for treatment of postoperative hypoxemia: a randomized controlled trial. *JAMA*. 2005;293(5):589–595. doi:10.1001/jama.293.5.589
