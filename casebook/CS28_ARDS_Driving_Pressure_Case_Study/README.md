# A Driving Pressure of 22 Behind a Normal-Looking Gas

### 55-year-old, 75 kg male


## The patient

The patient is 55 and 175 cm tall, with a predicted body weight (PBW) of 70.6 kg. He was intubated an hour ago for moderate ARDS from pneumonia. The admitting team chose pressure control 22 cmH₂O over PEEP 8, rate 20, Ti 0.9 s, FiO₂ 0.70. The peak pressure is under 30 and the PaCO₂ is low, so the settings look safe. The case asks for lung-protective settings: a tidal volume near 6 mL/kg PBW, a driving pressure of 15 cmH₂O or less, and pH at least 7.15.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

He is sedated and not triggering, so every breath is a ventilator breath. In pressure control the pressure at the end of inspiration is a close stand-in for the plateau pressure, and the driving pressure is that pressure minus PEEP.

## The disease

The Berlin definition of ARDS requires onset within one week, bilateral opacities not explained by effusion, collapse or nodules, and respiratory failure not fully explained by heart failure or fluid overload. Severity is graded by PaO₂/FiO₂ on PEEP of at least 5 cmH₂O: mild 200–300, moderate 100–200 and severe 100 mmHg or less.

Injury to the epithelium and endothelium floods and collapses alveoli. Three consequences follow. The aerated lung is small: Gattinoni's "baby lung" has near-normal specific compliance, but its size, and therefore the respiratory-system compliance, is reduced. Blood flowing past flooded or collapsed units is shunted, so hypoxemia responds poorly to oxygen. And injured and over-distended units are ventilated but poorly perfused, so the dead-space fraction rises.

*From Chapter 36 (Acute Respiratory Distress Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. PEEP and peak pressure are in cmH₂O.*

## What happened

On the admitting settings the simulated patient took breaths of 638 mL, 9.0 mL/kg PBW, at an end-inspiratory pressure of 29.8 cmH₂O, a driving pressure near 22. PaCO₂ was 19.9 mmHg and pH 7.71, and P/F was 111. The blood gas looked like a patient who was being ventilated generously, which he was.

### Attempt A: the PEEP the table asks for

The first change follows the ARDS Network PEEP/FiO₂ table: at FiO₂ 0.70, PEEP 14. The pressure control is left at 22. The peak pressure rose to 35.8 cmH₂O, the tidal volume to 655 mL (9.3 mL/kg), and PaCO₂ stayed near 19 mmHg. P/F rose only from 111 to 119, and cardiac output fell from 4.32 to 4.13 L/min. Raising PEEP without lowering the pressure above it only stacked the breath higher on the pressure–volume curve.

### Attempt B: the driving pressure, but not the PEEP

The next change attacks the right number: PC cut to 14. PEEP is left at 8. The tidal volume fell to 375 mL (5.3 mL/kg), PaCO₂ rose to 46.7 mmHg and pH to 7.34, all inside the goals. P/F rose to 132. The model has little recruitable lung in this preset, so the low PEEP cost little here; in a patient with more recruitable lung, PEEP 8 at FiO₂ 0.70 would leave lung closed that PEEP 14 could open.

### Attempt C: both together

PC 14 over PEEP 14 at rate 20 gave 391 mL (5.5 mL/kg), a driving pressure of 13.8, PaCO₂ 43.7 mmHg, pH 7.37 and P/F 136. The team had expected to need a rate of 24 to 28 to hold the pH; at 24 and 28 the PaCO₂ was 39.7 and 37.3 mmHg, with no gain in oxygenation, so rate 20 was kept.

### Final: wean the oxygen

On FiO₂ 0.70 his SaO₂ was 97%, more than the 88–95% the ARDS Network trial aimed for [1]. At FiO₂ 0.50 on the same settings, SaO₂ was 95.1% and PaO₂ 79 mmHg, P/F 159, with PaCO₂ 43.4 mmHg and pH 7.38.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: PC 22 / PEEP 8, RR 20 and at Final: PC 14 / PEEP 14, FiO₂ 0.50: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run, FiO₂ 0.70 unless stated. Driving pressure is the end-inspiratory pressure minus PEEP. VT per kg uses PBW 70.6 kg.

| Setting | VT (mL) | VT (mL/kg PBW) | End-inspiratory pressure (cmH₂O) | Driving pressure (cmH₂O) | PaCO₂ (mmHg) | pH | P/F | SaO₂ (%) | CO (L/min) |
|---|---|---|---|---|---|---|---|---|---|
| Found: PC 22 / PEEP 8, RR 20 | 638 | 9.0 | 30 | 22 | 19.9 | 7.71 | 111 | 98.2 | 4.32 |
| A: PC 22 / PEEP 14, RR 20 | 655 | 9.3 | 36 | 22 | 19.2 | 7.73 | 119 | 98.6 | 4.13 |
| B: PC 14 / PEEP 8, RR 20 | 375 | 5.3 | 22 | 14 | 46.7 | 7.34 | 132 | 96.4 | 4.42 |
| C: PC 14 / PEEP 14, RR 20 | 391 | 5.5 | 28 | 14 | 43.7 | 7.37 | 136 | 97.0 | 4.21 |
| Rate check: RR 24 | 387 | 5.5 | 28 | 14 | 39.7 | 7.41 | 132 | 97.2 | 4.18 |
| Rate check: RR 28 | 378 | 5.4 | 28 | 14 | 37.3 | 7.44 | 129 | 97.3 | 4.16 |
| Final: PC 14 / PEEP 14, FiO₂ 0.50 | 391 | 5.5 | 28 | 14 | 43.4 | 7.38 | 159 | 95.1 | 4.30 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = PC 22 / PEEP 8, RR 20; A = PC 22 / PEEP 14, RR 20; B = PC 14 / PEEP 8, RR 20; C = PC 14 / PEEP 14, RR 20; Rate check = RR 24; Rate check 2 = RR 28; Final = PC 14 / PEEP 14, FiO₂ 0.50. VentiVerse simulation output.*

## How this compares with real patients

The ARDS Network trial compared tidal volumes of 6 and 12 mL/kg PBW with plateau limits of 30 and 50 cmH₂O, and found lower mortality with the smaller breaths [1]. Amato et al. reanalyzed 3562 patients from nine trials and found that driving pressure was the ventilation variable most strongly associated with survival: each increase of about 7 cmH₂O carried a relative risk of death of 1.41, even when plateau pressure and tidal volume were already "protective" [2]. The current guideline recommends tidal volumes of 4–8 mL/kg PBW and plateau pressures below 30 cmH₂O [3]. The admitting settings met the plateau limit and failed the other two.

## Ventilation strategy: key takeaways

- A plateau under 30 is not enough. Check the tidal volume per kg PBW and the driving pressure.
- A low PaCO₂ in a sedated ARDS patient is a sign of a large breath, not a safe one.
- When PEEP rises, lower the pressure above it.
- Wean FiO₂ to the target; SaO₂ 97% on 0.70 is more oxygen than he needs.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. In pressure control the end-inspiratory pressure was used as the plateau. The moderate ARDS preset has little recruitable lung, so the oxygenation benefit of PEEP is smaller than in many patients; the model does not include ventilator-induced lung injury, so the harm of the admitting settings appears only as a number, not as an outcome.

## References

1. Acute Respiratory Distress Syndrome Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. *New England Journal of Medicine*. 2000;342(18):1301–1308. doi:10.1056/NEJM200005043421801
2. Amato MBP, Meade MO, Slutsky AS, Brochard L, Costa ELV, Schoenfeld DA, et al. Driving pressure and survival in the acute respiratory distress syndrome. *New England Journal of Medicine*. 2015;372(8):747–755. doi:10.1056/NEJMsa1410639
3. Fan E, Del Sorbo L, Goligher EC, Hodgson CL, Munshi L, Walkey AJ, et al. An official American Thoracic Society/European Society of Intensive Care Medicine/Society of Critical Care Medicine clinical practice guideline: mechanical ventilation in adult patients with acute respiratory distress syndrome. *American Journal of Respiratory and Critical Care Medicine*. 2017;195(9):1253–1263. doi:10.1164/rccm.201703-0548ST
