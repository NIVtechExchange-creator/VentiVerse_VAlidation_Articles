# Titrating Nocturnal Bilevel in Kyphoscoliosis

### 45-year-old, 65 kg male


## The patient

The patient is 45, weighs 65 kg and is 170 cm tall. He has had thoracic scoliosis since adolescence. His FVC is 30% predicted with a normal FEV₁/FVC ratio, and his MIP is 56 cmH₂O. He has morning headaches and ankle swelling. His awake room-air blood gas shows PaCO₂ 58 mmHg with HCO₃⁻ 31, and overnight oximetry shows SpO₂ below 90% for more than a third of the night, worst in REM. A colleague started him on S/T 10/4 (PS 6) with a backup rate of 14 so that he could get used to the mask.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

His problem is the chest wall, not the lung. The respiratory-system compliance of the model is about 37 mL/cmH₂O at this FVC, the airways are normal and there is no intrinsic PEEP. Chapter 34 describes the calibration. The case asks for a sleep PaCO₂ below 50 mmHg without over-ventilating him below 35 mmHg.

## The disease

Kyphoscoliosis combines lateral curvature and rotation of the spine with excessive posterior curvature. Respiratory failure becomes likely when the thoracic Cobb angle exceeds about 100° or the vital capacity falls below about 1–1.5 L.

The deformed rib cage is stiff and the inspiratory muscles work at a mechanical disadvantage. Respiratory-system and chest-wall compliance fall as the angle increases, and late in the disease the lung is stiff too: compressed, atelectatic and growth-limited. Inspiratory muscle strength is reduced, and hypoventilation appears first in sleep before daytime hypercapnia develops.

*From Chapter 34 (Kyphoscoliosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for one 8-hour night in VentiVerse: 2 hours awake, then 6 hours asleep.*

## What happened

On the starter setting, S/T 10/4, the simulated patient's sleep PaCO₂ averaged 57.4 mmHg and peaked at 62.8. He triggered 82% of his breaths at about 15/min, with tidal volumes of 316 mL. Six cmH₂O of pressure support had barely changed his night.

### Attempt A: more pressure, the wrong pressure

The first change raises EPAP from 4 to 10 and IPAP from 10 to 16, "because his lungs are stiff and need more pressure". Pressure support stayed at 6. Sleep PaCO₂ was 57.3 mmHg, the same as before, and the peak airway pressure rose from 10 to 16 cmH₂O. In a stiff chest wall with normal airways there is no intrinsic PEEP for EPAP to offset and no upper-airway collapse in this patient to splint, so the extra 6 cmH₂O bought nothing. Ventilation depends on IPAP − EPAP.

### Attempt B: oxygen for the REM dips

Back on 10/4, the overnight oximetry is the next worry, and oxygen at FiO₂ 0.35 is bled into the circuit. The oximeter looked excellent: sleep SaO₂ 98.6%. The CO₂ did not: sleep PaCO₂ averaged 69.1 mmHg and peaked at 88.2, and the pH fell to 7.28. With the hypoxic stimulus gone, he triggered only 31% of his breaths and his own effort halved. Buyse et al. compared kyphoscoliotic patients on long-term oxygen with patients on oxygen plus nocturnal ventilation: the ventilated group improved PaO₂ and PaCO₂ and had 1-year survival of 100% against 66% [1]. Gustafson et al. found the same survival difference in 244 Swedish patients, with a hazard ratio of 0.30 for home ventilation against oxygen alone [2].

### Attempt C: PS 10

The oxygen comes off and pressure support goes up to 10, S/T 14/4. Sleep PaCO₂ fell to 51.1 mmHg: better, but not below 50, and still 50.5 in the last hour of the night. At this pressure he stopped triggering: every breath was a backup breath at 14/min with a tidal volume of 352 mL.

### Attempt D: PS 14

To be sure of the goal by morning, pressure support is raised to 14, S/T 18/4. The tidal volume rose to 496 mL (7.6 mL/kg) and sleep PaCO₂ fell to 30.0 mmHg with pH 7.62. That is over-ventilation in a patient whose kidneys have been holding HCO₃⁻ at 31.

### Final: PS 11

The answer lay between C and D: S/T 15/4, PS 11, backup 14. Sleep PaCO₂ averaged 43.9 mmHg with a peak of 46.8, pH 7.46, and sleep SaO₂ 97.0% on room air. The response to pressure support was steep here because the backup rate had taken over: once he stopped triggering, each extra cmH₂O added about 35–40 mL to every one of 14 breaths a minute. PS 12 gave 37.9.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Start: S/T 10/4 and at Final: S/T 15/4: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** One 8-hour night per run: 2 hours awake, 6 hours asleep. Sleep values are means over the 6 hours of sleep; EPAP 4 unless stated, backup 14, Ti 1.2 s, room air unless stated.

| Setting | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep pH | Sleep SaO₂ (%) | VT (mL) | Triggered (%) | Peak pressure (cmH₂O) |
|---|---|---|---|---|---|---|---|
| Start: S/T 10/4 | 54.1 | 57.4 / 62.8 | 7.35 | 92.8 | 316 | 82 | 10 |
| A: S/T 16/10 | 53.9 | 57.3 / 62.4 | 7.35 | 92.7 | 319 | 83 | 16 |
| B: S/T 10/4, FiO₂ 0.35 | 61.4 | 69.1 / 88.2 | 7.28 | 98.6 | 299 | 31 | 10 |
| C: S/T 14/4 | 51.9 | 51.1 / 53.7 | 7.39 | 95.3 | 352 | 0 | 14 |
| D: S/T 18/4 | 38.6 | 30.0 / 33.7 | 7.62 | 98.8 | 496 | 0 | 18 |
| Final: S/T 15/4 | 49.0 | 43.9 / 46.8 | 7.46 | 97.0 | 387 | 0 | 15 |
| Not tried: S/T 16/4 | 45.1 | 37.9 / 41.4 | 7.52 | 98.0 | 424 | 0 | 16 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Start = S/T 10/4; A = S/T 16/10; B = S/T 10/4, FiO₂ 0.35; C = S/T 14/4; D = S/T 18/4; Final = S/T 15/4; Not tried = S/T 16/4. VentiVerse simulation output.*

## How this compares with real patients

The published series report the direction and size of the change rather than a titration curve. Buyse et al. found that nocturnal ventilation, not oxygen alone, corrected the blood gases [1]. Piesiak et al. treated 12 patients with severe kyphoscoliosis and baseline PaCO₂ 9.5 kPa (71 mmHg) with volume-targeted NIV and found daytime PaCO₂ 1.8 kPa (14 mmHg) lower after 5 days and 2.7 kPa (20 mmHg) lower after a year, with mean sleep SaO₂ rising from 83.2% to 89.4% [3]. The simulated final setting lowered the awake PaCO₂ from 58 to 49 mmHg within the first night. The model's steep response near PS 10–12, where the patient stops triggering and the backup rate takes over, is a model prediction that the published series did not test.

## Ventilation strategy: key takeaways

- In a stiff chest wall, ventilation follows IPAP − EPAP. EPAP alone only raises the peak pressure.
- Oxygen on inadequate support fixes the oximeter and worsens the CO₂.
- Near the point where the backup rate takes over, 1 cmH₂O of PS can move sleep PaCO₂ by 6–7 mmHg.
- Titrate in 1–2 cmH₂O steps and watch for over-ventilation; his HCO₃⁻ is 31.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, one night per setting. Sleep was modeled without upper-airway collapse, and the HCO₃⁻ did not adapt over the single night, so the over-ventilated runs show a larger pH rise than days of treatment would.

## References

1. Buyse B, Meersseman W, Demedts M. Treatment of chronic respiratory failure in kyphoscoliosis: oxygen or ventilation?. *European Respiratory Journal*. 2003;22(3):525–528. doi:10.1183/09031936.03.00076103
2. Gustafson T, Franklin KA, Midgren B, Pehrsson K, Ranstam J, Ström K. Survival of patients with kyphoscoliosis receiving mechanical ventilation or oxygen at home. *Chest*. 2006;130(6):1828–1833. doi:10.1378/chest.130.6.1828
3. Piesiak P, Brzecka A, Kosacka M, Jankowska R. Efficacy of noninvasive volume targeted ventilation in patients with chronic respiratory failure due to kyphoscoliosis. *Advances in Experimental Medicine and Biology*. 2015;838:53–58. doi:10.1007/5584_2014_68
