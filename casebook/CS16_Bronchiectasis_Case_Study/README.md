# Bronchiectasis with Hypercapnia at Night

### 57-year-old, 52 kg female


## The patient

The patient is 57 and weighs 52 kg. She has extensive bronchiectasis with daily purulent sputum. Over the last winter she has started waking with headaches. On room air her PaCO₂ is 50 mmHg, PaO₂ 58 mmHg, bicarbonate 30 and SaO₂ 88%.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

She has two problems, and they need different treatments. Her lungs mismatch ventilation and perfusion, which lowers her oxygen. Her weakened breathing pattern lets the CO₂ rise during sleep. In hypercapnic cystic fibrosis, a related suppurative airway disease, a randomized placebo-controlled trial found that NIV improved nocturnal hypoventilation compared with oxygen alone [1]. The case asks for a home prescription that keeps sleep PaCO₂ below 52 mmHg and time below 90% saturation under 10% of sleep.

## The disease

Bronchiectasis is permanent dilatation of bronchi caused by a cycle of infection, neutrophilic inflammation, impaired mucociliary clearance and structural airway damage. Each part of the cycle feeds the next: retained mucus harbors bacteria, bacteria sustain inflammation, and inflammation destroys the airway wall and the cilia that clear the mucus.

Chronic respiratory failure develops when the load on the respiratory muscles (high resistance, stiff lungs, wasted ventilation) exceeds what they can sustain. Hypoxemia comes first, from low-V/Q units and shunt. Hypercapnia follows when the patient adopts a rapid, shallow breathing pattern: each breath has a large fraction of dead space, so alveolar ventilation falls even when minute ventilation is normal. The kidneys retain bicarbonate, so the daytime pH stays near normal.

*From Chapter 43 (Bronchiectasis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: oxygen for the low saturation

The clinic sees an SaO₂ of 86% and prescribes nasal oxygen at 1.5 L/min. Awake, SaO₂ rose to 95.9% and PaCO₂ was 51.6 mmHg, just inside the case's awake goal. Asleep, the saturation stayed good (mean 94.9%, no time below 90%), but PaCO₂ averaged 58.1 mmHg and peaked at 69.4 mmHg. Oxygen treated the number on the oximeter and left the cause of her headaches untouched.

### Attempt B: NIV alone, on room air

The respiratory physician recognizes the hypoventilation and starts S/T NIV at IPAP 13, EPAP 5 and backup 12, without oxygen, reasoning that better ventilation will also raise the oxygen. Sleep PaCO₂ fell to 52.2 mmHg and effort halved. The saturation did not follow: asleep it averaged 86.2%, with a nadir of 80.3% and 97% of sleep below 90%. Ventilation does not correct low ventilation–perfusion units; their blood leaves the lung poorly oxygenated however much air the machine moves.

### Attempt C: both treatments together

The published approach in the case uses IPAP 15, EPAP 5, backup 12 and FiO₂ 0.28. Sleep PaCO₂ averaged 51.5 mmHg, saturation averaged 95.7% with a nadir of 94.4%, and no time was spent below 90%. Effort fell to 9% of her maximum, and she still triggered 59% of her breaths. Both goals of the case were met.

### Attempt D: more EPAP for the secretions

A colleague suggests raising EPAP to 8 to splint the airways and help with sputum, keeping IPAP 15. Pressure support fell from 10 to 7 cmH₂O. Oxygenation was unchanged, but sleep PaCO₂ rose to 52.1 mmHg, just above the target, and effort nearly doubled to 14.8% of maximum. In this model, the extra EPAP cost pressure support without changing gas exchange.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: O₂ 1.5 L/min and at Attempt C: S/T 15/5, FiO₂ 0.28, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 6-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 5 hours.

| Run | Therapy | Awake PaCO₂ (mmHg) | Awake SaO₂ (%) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep effort (% max) | Triggered (%) |
|---|---|---|---|---|---|---|---|---|
| A | Nasal O₂ 1.5 L/min | 51.6 | 95.9 | 58.1 / 69.4 | 94.9 / 91.8 | 0.0 | 26.7 | 100 |
| B | S/T 13/5, backup 12, room air | 48.0 | 89.0 | 52.2 / 58.2 | 86.2 / 80.3 | 97.2 | 15.6 | 79 |
| C | S/T 15/5, backup 12, FiO₂ 0.28 | 47.2 | 96.5 | 51.5 / 57.4 | 95.7 / 94.4 | 0 | 8.5 | 59 |
| D | S/T 15/8, backup 12, FiO₂ 0.28 | 48.6 | 96.2 | 52.1 / 59.4 | 95.4 / 93.8 | 0 | 14.8 | 96 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = O₂ 1.5 L/min; B = S/T 13/5, backup 12; C = S/T 15/5, FiO₂ 0.28, backup 12; D = S/T 15/8, FiO₂ 0.28, backup 12. VentiVerse simulation output.*

## How this compares with real patients

Young et al. randomized hypercapnic adults with cystic fibrosis to NIV with oxygen or to oxygen alone and found better control of nocturnal hypoventilation with NIV [1]. The simulated night shows the same separation: oxygen alone left sleep PaCO₂ at 58.1 mmHg, and NIV with oxygen brought it to 51.5 mmHg. Bronchiectasis without cystic fibrosis has fewer trials, and Chapter 43 compares the bronchiectasis preset with the published nights that exist.

## Ventilation strategy: key takeaways

- Hypoxemia and hypercapnia in bronchiectasis have different mechanisms. Treat both.
- Oxygen alone can leave sleep PaCO₂ high while the oximeter looks normal.
- NIV alone does not correct low-V/Q hypoxemia; add oxygen to the NIV.
- EPAP above what the airway needs takes pressure support away. Raise IPAP with it if more EPAP is wanted.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Sputum load, airway clearance, infection and leak were not modeled, so the effect of EPAP on secretions could not be tested. The trial cited studied cystic fibrosis, not non-cystic-fibrosis bronchiectasis.

## References

1. Young AC, Wilson JW, Kotsimbos TC, Naughton MT. Randomised placebo controlled trial of non-invasive ventilation for hypercapnia in cystic fibrosis. *Thorax*. 2008;63(1):72–77. doi:10.1136/thx.2007.082602
