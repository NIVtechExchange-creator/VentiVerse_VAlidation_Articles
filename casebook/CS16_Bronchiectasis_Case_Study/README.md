# Case 16. Mrs B.: bronchiectasis with hypercapnia at night

*A VentiVerse skill-practice case study. Companion to Chapter 43 (Bronchiectasis) and Chapter 14 (Noninvasive ventilation) of* Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology.

## The patient

Mrs B. is 57 and weighs 52 kg. She has extensive bronchiectasis with daily purulent sputum. Over the last winter she has started waking with headaches. On room air her PaCO₂ is 52 mmHg, PaO₂ 52 mmHg, bicarbonate 30 and SaO₂ 86%.

![Case vignette](fig_case.png)

*Figure 1. The case as it opens in VentiVerse.*

She has two problems, and they need different treatments. Her lungs mismatch ventilation and perfusion, which lowers her oxygen. Her weakened breathing pattern lets the CO₂ rise during sleep. In hypercapnic cystic fibrosis, a related suppurative airway disease, a randomized placebo-controlled trial found that NIV improved nocturnal hypoventilation compared with oxygen alone [1]. The case asks for a home prescription that keeps sleep PaCO₂ below 52 mmHg and time below 90% saturation under 10% of sleep.

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: oxygen for the low saturation

The clinic sees an SaO₂ of 86% and prescribes nasal oxygen at 1.5 L/min. Awake, SaO₂ rose to 94.8% and PaCO₂ to 53.3 mmHg. Asleep, the saturation stayed reasonable (mean 93.0%, 2.3% of sleep below 90%), but PaCO₂ averaged 61.6 mmHg and peaked at 76.8 mmHg. Oxygen treated the number on the oximeter and left the cause of her headaches untouched.

### Attempt B: NIV alone, on room air

The respiratory physician recognizes the hypoventilation and starts S/T NIV at IPAP 13, EPAP 5 and backup 12, without oxygen, reasoning that better ventilation will also raise the oxygen. Sleep PaCO₂ fell to 52.6 mmHg and effort halved. The saturation did not follow: asleep it averaged 85.7%, with a nadir of 79.8% and 97% of sleep below 90%. Ventilation does not correct low ventilation–perfusion units; their blood leaves the lung poorly oxygenated however much air the machine moves.

### Attempt C: both treatments together

The published approach in the case uses IPAP 15, EPAP 5, backup 12 and FiO₂ 0.28. Sleep PaCO₂ averaged 51.2 mmHg, saturation averaged 95.8% with a nadir of 93.2%, and no time was spent below 90%. Effort fell to 8% of her maximum, and she still triggered 56% of her breaths. Both goals of the case were met.

### Attempt D: more EPAP for the secretions

A colleague suggests raising EPAP to 8 to splint the airways and help with sputum, keeping IPAP 15. Pressure support fell from 10 to 7 cmH₂O. Oxygenation was unchanged, but sleep PaCO₂ rose to 52.6 mmHg, just above the target, and effort nearly doubled to 15.6% of maximum. In this model, the extra EPAP cost pressure support without changing gas exchange.

![Monitor and playback](fig_screens.png)

*Figure 3. VentiVerse monitor and night playback. VentiVerse simulation output.*

## The blind runs

**Table 1. VentiVerse simulation output, 6-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 5 hours.

| Run | Therapy | Awake PaCO₂ (mmHg) | Awake SaO₂ (%) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Sleep effort (% max) | Triggered (%) |
|---|---|---|---|---|---|---|---|---|
| A | Nasal O₂ 1.5 L/min | 53.3 | 94.8 | 61.6 / 76.8 | 93.0 / 86.9 | 2.3 | 33.2 | 100 |
| B | S/T 13/5, backup 12, room air | 48.0 | 88.8 | 52.6 / 58.8 | 85.7 / 79.8 | 96.9 | 16.8 | 84 |
| C | S/T 15/5, backup 12, FiO₂ 0.28 | 47.8 | 96.4 | 51.2 / 61.1 | 95.8 / 93.2 | 0 | 7.9 | 56 |
| D | S/T 15/8, backup 12, FiO₂ 0.28 | 48.7 | 96.2 | 52.6 / 61.4 | 95.4 / 93.2 | 0 | 15.6 | 98 |

![Trends](fig_trend.png)

*Figure 4. PaCO₂, SaO₂, tidal volume and inspiratory effort through the night, as 15-breath moving averages. The shaded area is sleep. VentiVerse simulation output.*

## How this compares with real patients

Young et al. randomized hypercapnic adults with cystic fibrosis to NIV with oxygen or to oxygen alone and found better control of nocturnal hypoventilation with NIV [1]. The simulated night shows the same separation: oxygen alone left sleep PaCO₂ at 61.6 mmHg, and NIV with oxygen brought it to 51.2 mmHg. Bronchiectasis without cystic fibrosis has fewer trials, and Chapter 43 compares the bronchiectasis preset with the published nights that exist.

## Teaching points

- Hypoxemia and hypercapnia in bronchiectasis have different mechanisms. Treat both.
- Oxygen alone can raise sleep PaCO₂ while the oximeter looks acceptable.
- NIV alone does not correct low-V/Q hypoxemia; add oxygen to the NIV.
- EPAP above what the airway needs takes pressure support away. Raise IPAP with it if more EPAP is wanted.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night. Sputum load, airway clearance, infection and leak were not modeled, so the effect of EPAP on secretions could not be tested. The trial cited studied cystic fibrosis, not non-cystic-fibrosis bronchiectasis.

## References

1. Young AC, Wilson JW, Kotsimbos TC, Naughton MT. Randomised placebo controlled trial of non-invasive ventilation for hypercapnia in cystic fibrosis. *Thorax*. 2008;63(1):72–77. doi:10.1136/thx.2007.082602
