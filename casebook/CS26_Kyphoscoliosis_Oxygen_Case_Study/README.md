# Kyphoscoliosis on Oxygen Alone

### 45-year-old, 65 kg male


## The patient

The patient is 45, weighs 65 kg and has severe kyphoscoliosis with an FVC of 30% predicted. After a hospital stay he was discharged on oxygen at about FiO₂ 0.40 to keep his saturation up. His SpO₂ is now 99%, but he is sleepy by day. His awake blood gas on oxygen shows pH 7.27 and PaCO₂ 68 mmHg with HCO₃⁻ 31, and a night of transcutaneous CO₂ on oxygen showed a sleep PaCO₂ of about 81 mmHg. The case asks for a night prescription with sleep PaCO₂ below 50 mmHg and a mean sleep SaO₂ above 90%.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Kyphoscoliosis combines lateral curvature and rotation of the spine with excessive posterior curvature. Respiratory failure becomes likely when the thoracic Cobb angle exceeds about 100° or the vital capacity falls below about 1–1.5 L.

The deformed rib cage is stiff and the inspiratory muscles work at a mechanical disadvantage. Respiratory-system and chest-wall compliance fall as the angle increases, and late in the disease the lung is stiff too: compressed, atelectatic and growth-limited. Inspiratory muscle strength is reduced, and hypoventilation appears first in sleep before daytime hypercapnia develops.

*From Chapter 34 (Kyphoscoliosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for one 8-hour night in VentiVerse: 2 hours awake, then 6 hours asleep.*

## What happened

On his discharge oxygen, FiO₂ 0.40 with no ventilatory support, the simulated patient's oximeter was reassuring all night: sleep SaO₂ 98.7%. His sleep PaCO₂ averaged 80.2 mmHg and peaked at 95.2, with pH 7.22. The model's sleep value is higher than the 74 mmHg in the vignette; the direction is the same.

### Attempt A: less oxygen

The first instinct is the familiar one for a CO₂ retainer: turn the oxygen down to FiO₂ 0.28. Sleep PaCO₂ fell by 3 mmHg, to 77.2, and sleep SaO₂ was still 94.6%. Less oxygen was the right direction, but his problem was never the oxygen alone. His chest wall limits each breath to about 320–350 mL, and nothing in this prescription helped him breathe.

### Attempt B: a mask at night

The next step is a mask, and the order set offers CPAP 8 with the oxygen bled in, as for sleep apnea. Sleep PaCO₂ was 72.5 mmHg. CPAP holds the airway open, but it adds no pressure during inspiration, and this patient's airway was not the problem: his tidal volume was 284 mL.

### Attempt C: bilevel, started gently

Bilevel S/T 10/4 with backup 14 is started low so he can get used to it, and the oxygen stays on at 0.28. Sleep PaCO₂ was 70.3 mmHg. Six cmH₂O of pressure support did lower his effort from 25% to 9% of maximum, but the tidal volume stayed at 291 mL; the device was doing the work his muscles had been doing, not adding ventilation. With the oxygen still on, the saturation (96.2%) hid how little had changed.

### Attempt D: oxygen off, PS 10

The oxygen comes off and pressure support goes to 10, S/T 14/4. Sleep PaCO₂ fell to 51.3 mmHg, and sleep SaO₂ on room air was 95.2%: once ventilation improved, the oxygen was no longer needed. He stopped triggering, and every breath was a backup breath of 352 mL. The goal was missed by 1.3 mmHg.

### Final: PS 11

S/T 15/4 on room air gave a sleep PaCO₂ of 43.9 mmHg (peak 47.4), pH 7.46, and sleep SaO₂ 97.0%. This is the same answer the bilevel titration in Case 25 reached for the same chest wall.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.40 alone and at Final: S/T 15/4, room air: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** One 8-hour night per run: 2 hours awake, 6 hours asleep. Backup 14 and Ti 1.2 s on S/T. Awake values are means over the first 2 hours; sleep values over the 6 hours of sleep.

| Setting | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep pH | Sleep SaO₂ (%) | VT (mL) | Triggered (%) | Effort (% max) |
|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.40 alone | 68.0 | 80.2 / 95.2 | 7.22 | 98.7 | 345 | 100 | 30 |
| A: FiO₂ 0.28 alone | 67.5 | 77.2 / 89.3 | 7.23 | 94.6 | 322 | 100 | 29 |
| B: CPAP 8, FiO₂ 0.28 | 64.1 | 72.5 / 85.0 | 7.26 | 95.7 | 284 | 100 | 25 |
| C: S/T 10/4, FiO₂ 0.28 | 61.6 | 70.3 / 80.2 | 7.27 | 96.2 | 291 | 41 | 9 |
| D: S/T 14/4, room air | 52.1 | 51.3 / 53.4 | 7.39 | 95.2 | 352 | 0 | 0 |
| Final: S/T 15/4, room air | 49.9 | 43.9 / 47.4 | 7.46 | 97.0 | 387 | 0 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.40 alone; A = FiO₂ 0.28 alone; B = CPAP 8, FiO₂ 0.28; C = S/T 10/4, FiO₂ 0.28; D = S/T 14/4, room air; Final = S/T 15/4, room air. VentiVerse simulation output.*

## How this compares with real patients

Buyse et al. compared kyphoscoliotic patients on long-term oxygen with patients on oxygen plus nocturnal ventilation; the ventilated group improved PaO₂ and PaCO₂ and had a 1-year survival of 100% against 66% [1]. Gustafson et al. found a hazard ratio of 0.30 for death on home ventilation compared with oxygen alone in 244 Swedish patients [2]. Both were observational comparisons.

The model's rise in CO₂ on oxygen is larger than has been measured in stable patients. Pilcher et al. gave 50% oxygen for 30 minutes to stable patients with neuromuscular disease or kyphoscoliosis, most of them normocapnic, and found that PtCO₂ rose by only 0.2 mmHg (95% CI −0.4 to 0.9) [3]. The simulated patient is hypercapnic and asleep, which their study did not test, but the size of the oxygen effect in this case should be read as a model prediction.

## Ventilation strategy: key takeaways

- A saturation of 99% on oxygen says nothing about ventilation.
- Turning oxygen down helps, but it does not treat a chest-wall pump failure.
- CPAP does not ventilate; it treats an airway that closes.
- Low pressure support with oxygen can unload the muscles without adding ventilation, and the oximeter will not show it.
- Once ventilation is adequate, the oxygen may not be needed at all.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, one night per setting. Sleep was modeled without upper-airway collapse, and HCO₃⁻ did not adapt over a single night.

## References

1. Buyse B, Meersseman W, Demedts M. Treatment of chronic respiratory failure in kyphoscoliosis: oxygen or ventilation?. *European Respiratory Journal*. 2003;22(3):525–528. doi:10.1183/09031936.03.00076103
2. Gustafson T, Franklin KA, Midgren B, Pehrsson K, Ranstam J, Ström K. Survival of patients with kyphoscoliosis receiving mechanical ventilation or oxygen at home. *Chest*. 2006;130(6):1828–1833. doi:10.1378/chest.130.6.1828
3. Pilcher J, Thayabaran D, Ebmeier S, Williams M, Back L, Collie J, et al. The effect of 50% oxygen on PtCO2 in patients with stable COPD, bronchiectasis, and neuromuscular disease or kyphoscoliosis: randomised cross-over trials. *BMC Pulmonary Medicine*. 2020;20(1):125. doi:10.1186/s12890-020-1132-z
