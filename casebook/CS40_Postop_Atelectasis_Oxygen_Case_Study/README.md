# Choosing the Oxygen After Laparotomy

### 58-year-old, 82 kg male


## The patient

The patient is 58 and weighs 82 kg. Yesterday he had an upper midline laparotomy. He is awake, supine and breathing fast and shallow because deep breaths hurt. On room air his gas shows pH 7.34, PaCO₂ 44 mmHg, PaO₂ 71 mmHg and SaO₂ 93%. The case asks for oxygen, without added pressure, that brings his SaO₂ above 94% and keeps his PaCO₂ below 50 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 38 models postoperative atelectasis as collapsed dependent lung, a smaller resting lung volume and splinted, shallow breathing. The collapsed lung is a shunt, but a small one; most of his hypoxemia responds to modest oxygen.

## The disease

Atelectasis is the loss of aerated lung volume. During general anesthesia, loss of inspiratory muscle tone, the supine position and neuromuscular blockade let dependent lung collapse within minutes of induction. After surgery, incision pain, reflex inhibition of the diaphragm, residual anesthetic and opioid, and abdominal distension prevent the deep breaths and sighs that would reopen it. High inspired oxygen speeds absorption of gas trapped behind closed airways.

Collapsed but perfused units cause shunt, and partly ventilated units cause low V/Q; together they cause hypoxemia with a normal or slightly raised PaCO₂. Diaphragm dysfunction lasts about a week after upper abdominal surgery, and tidal volume falls with the rate rising to keep minute ventilation.

*From Chapter 38 (Postoperative Atelectasis after Upper Abdominal Surgery).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. CPAP is in cmH₂O.*

## What happened

On room air the simulated patient breathed 377 mL at 24/min. His PaO₂ was 70.7 mmHg, SaO₂ 92.7% and PaCO₂ 44.4 mmHg.

### Attempt A: a 60% mask "to be safe"

The recovery-unit habit is a high-concentration mask after major surgery. On FiO₂ 0.60 his PaO₂ rose to 164 mmHg and SaO₂ to 99.3%. His rate fell from 24 to 20/min and his PaCO₂ rose to 48.1 mmHg, still under the limit. Nothing went wrong, but the oxygen was more than double what he needed, and a saturation of 99% would hide any later deterioration for hours.

### Attempt B: CPAP for the atelectasis

The chest film shows basal atelectasis, so the registrar added CPAP 5 to 28% oxygen. The SaO₂ was 95.8% and the PaCO₂ 45.6 mmHg, almost identical to the same oxygen without CPAP. In this model, 5 cmH₂O over 2 hours did not reopen his collapsed lung, so the pressure added a mask and nothing else. The case asked for oxygen without pressure.

### Final: FiO₂ 0.28

Low-flow oxygen at 28% gave PaO₂ 89 mmHg and SaO₂ 95.9%, meeting the target. His PaCO₂ rose from 44.4 to 47.1 mmHg as his hypoxic drive fell, still below 50. A check at 35% gave SaO₂ 97.1% for another 1 mmHg of PaCO₂.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: FiO₂ 0.28: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Setting | VT (mL) | Rate (/min) | PaO₂ (mmHg) | SaO₂ (%) | PaCO₂ (mmHg) | pH | Effort (% max) |
|---|---|---|---|---|---|---|---|
| Found: room air | 377 | 23.8 | 70.7 | 92.7 | 44.4 | 7.34 | 30 |
| A: FiO₂ 0.60 | 392 | 20.0 | 164 | 99.3 | 48.1 | 7.31 | 32 |
| B: CPAP 5, FiO₂ 0.28 | 398 | 20.8 | 87.6 | 95.8 | 45.6 | 7.33 | 29 |
| Final: FiO₂ 0.28 | 383 | 21.4 | 89.3 | 95.9 | 47.1 | 7.32 | 31 |
| Check: FiO₂ 0.35 | 391 | 20.0 | 102 | 97.1 | 48.2 | 7.31 | 32 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = FiO₂ 0.60; B = CPAP 5, FiO₂ 0.28; Final = FiO₂ 0.28; Check = FiO₂ 0.35. VentiVerse simulation output.*

## How this compares with real patients

Lindberg et al. followed 13 patients with normal hearts and lungs through lower abdominal surgery with CT and blood gases [1]. Two hours after surgery, 11 of 13 had atelectasis on CT, and PaO₂ had fallen by 2.1 kPa to 9.8 kPa (73.5 mmHg). On the first postoperative day it averaged 9.4 kPa (70.5 mmHg), with FVC and FEV₁ at two-thirds of their preoperative values. The model's room-air PaO₂ of 70.7 mmHg matches the first-day value. None of the atelectasis was visible on a standard chest film.

## Ventilation strategy: key takeaways

- Postoperative atelectasis causes a mild hypoxemia that responds to low-flow oxygen.
- Give the oxygen the patient needs, not the most available; 99% hides deterioration.
- Even in a patient with normal lungs, oxygen lowers the drive slightly and raises the PaCO₂.
- Pain control and deep breathing treat the cause; oxygen treats the number.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The model's atelectasis does not reopen with 5 cmH₂O of CPAP in that time, so this case does not test CPAP as a treatment. Pain, opioids, mobilization and incentive spirometry were not modeled.

## References

1. Lindberg P, Gunnarsson L, Tokics L, Secher E, Lundquist H, Brismar B. Atelectasis and lung function in the postoperative period. *Acta Anaesthesiologica Scandinavica*. 1992;36(6):546–553. doi:10.1111/j.1399-6576.1992.tb03516.x
