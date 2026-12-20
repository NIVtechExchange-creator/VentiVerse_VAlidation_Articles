# Status Asthmaticus on the Ventilator

### 28-year-old, 62 kg female


## The patient

The patient is 28 and weighs 62 kg (predicted weight 55 kg). She was intubated in the emergency department for status asthmaticus after ketamine, magnesium and heliox failed. She is sedated on pressure control at 44 cmH₂O, rate 20, inspiratory time 0.8 s and FiO₂ 0.60. Her gas is pH 7.18, PaCO₂ 74 mmHg and PaO₂ 215 mmHg. Her heart rate is 135 and her blood pressure 108/64.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Her airway resistance is about 30 cmH₂O·L⁻¹·s⁻¹, so most of the set pressure is spent across the airways and the peak pressure says little about the pressure in the alveoli. Her expiratory flow is slow, so each breath needs a long time to empty. The danger in this patient is dynamic hyperinflation: gas trapped by too little expiratory time raises intrinsic PEEP, lowers venous return and can cause barotrauma [1]. The case asks for intrinsic PEEP below 5 cmH₂O, PaCO₂ below 80 mmHg and pH above 7.15, which is permissive hypercapnia.

## The disease

Acute severe asthma is usually reversible with medical therapy, and only a small group needs invasive ventilation. That group is at high risk: hypotension, barotrauma and arrhythmia occur in ventilated patients, and complications are predicted by the end-inspiratory lung volume above functional residual capacity. Darioli and Perret introduced controlled hypoventilation in 1984, ventilating with low minute ventilation and accepting hypercapnia.

Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle; edema and mucus respond more slowly. Rate, tidal volume, inspiratory flow, external PEEP and bronchodilators each change hyperinflation differently.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

### Attempt A: lower the pressure because the peak looks dangerous

The intensivist arriving from the ward sees a peak pressure in the high 40s and lowers the pressure control to 28 to protect the lung. With so much of the pressure lost across the airways, the tidal volume fell to 348 mL and the minute ventilation to 7.0 L/min. Almost all of it was dead space (88%). PaCO₂ climbed past 100 mmHg and was 109 mmHg at 2 hours, with pH 7.02. Peak pressure in this patient measures the airways, not the alveoli.

### Attempt B: raise the pressure to blow off the CO₂

The team goes the other way and sets pressure control at 48, keeping the rate at 20. Tidal volume rose to 597 mL and minute ventilation to 11.9 L/min, but intrinsic PEEP rose to 5.5 cmH₂O and the peak to 51 cmH₂O. PaCO₂ was 63.9 mmHg, pH 7.25, only a little better than her starting gas. The gas looked better than attempt A, but the gas was bought with trapped volume, and the trapping limit of the case was crossed.

### Attempt C: high pressure, slow rate, long expiration

The published approach keeps the pressure at 44 and lowers the rate to 14 with an inspiratory time of 1.0 s, which leaves more than 3 s to breathe out [2]. Tidal volume was 647 mL, minute ventilation only 9.1 L/min, and intrinsic PEEP 3.4 cmH₂O. PaCO₂ settled at 59.9 mmHg with pH 7.27. Every goal of the case was met with less ventilation than in attempt B.

### Attempt D: the night resident raises the rate

Overnight, the PaCO₂ of 60 worries the resident, who raises the rate to 24 with an inspiratory time of 0.8 s. Minute ventilation rose to 12.4 L/min, but the shorter expiration trapped gas: intrinsic PEEP rose to 7.1 cmH₂O, tidal volume fell to 518 mL, dead space rose to 85% of each breath, and PaCO₂ rose to 72.4 mmHg with pH 7.19. More ventilation produced a higher CO₂.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: PC 28/PEEP 0, FiO₂ 0.60, rate 20 and at Attempt C: PC 44/PEEP 0, FiO₂ 0.60, rate 14: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Run | Setting | VT (mL) | VE (L/min) | Intrinsic PEEP (cmH₂O) | Peak (cmH₂O) | VD/VT (%) | PaCO₂ (mmHg) | pH |
|---|---|---|---|---|---|---|---|---|
| A | PC 28, rate 20, Ti 0.8 | 348 | 7.0 | 3.2 | 31 | 88 | 102.7 | 7.04 |
| B | PC 48, rate 20, Ti 0.8 | 597 | 11.9 | 5.5 | 51 | 81 | 63.9 | 7.25 |
| C | PC 44, rate 14, Ti 1.0 | 647 | 9.1 | 3.4 | 47 | 73 | 59.9 | 7.27 |
| D | PC 44, rate 24, Ti 0.8 | 518 | 12.4 | 7.1 | 47 | 85 | 72.4 | 7.19 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = PC 28/PEEP 0, FiO₂ 0.60, rate 20; B = PC 48/PEEP 0, FiO₂ 0.60, rate 20; C = PC 44/PEEP 0, FiO₂ 0.60, rate 14; D = PC 44/PEEP 0, FiO₂ 0.60, rate 24. VentiVerse simulation output.*

## How this compares with real patients

Tuxen and Lane showed in ventilated patients with severe airflow obstruction that a higher minute ventilation and a shorter expiratory time increased the trapped volume and the airway pressures and lowered the blood pressure [1]. In attempts B and D the simulation did the same: the higher the minute ventilation, the higher the intrinsic PEEP. Tuxen et al. then used the trapped volume to set the ventilation of patients with acute severe asthma [3], and Leatherman et al. found that lengthening expiration reduced hyperinflation, though less than lowering the minute ventilation [2]. Chapter 39 calibrates the status asthmaticus preset against these studies.

## Ventilation strategy: key takeaways

- In severe asthma, peak pressure reflects the airways. Judge the lung by intrinsic PEEP and plateau pressure.
- Lower the rate and lengthen expiration before raising the pressure.
- Raising the rate can raise the PaCO₂: trapped gas lowers tidal volume and raises dead space.
- Accept the hypercapnia while the pH stays above about 7.15.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours. Bronchodilator response, sedation depth, plateau pressure measurement and barotrauma were not modeled. The status asthmaticus preset was recalibrated during this work, as described in Chapter 39.

## References

1. Tuxen DV, Lane S. The effects of ventilatory pattern on hyperinflation, airway pressures, and circulation in mechanical ventilation of patients with severe air-flow obstruction. Am Rev Respir Dis. 1987;136(4):872–879.
2. Leatherman JW, McArthur C, Shapiro RS. Effect of prolongation of expiratory time on dynamic hyperinflation in mechanically ventilated patients with severe asthma. Crit Care Med. 2004;32(7):1542–1545.
3. Tuxen DV, Williams TJ, Scheinkestel CD, Czarny D, Bowes G. Use of a measurement of pulmonary hyperinflation to control the level of mechanical ventilation in patients with acute severe asthma. *American Review of Respiratory Disease*. 1992;146(5 Pt 1):1136–1142. doi:10.1164/ajrccm/146.5_Pt_1.1136
