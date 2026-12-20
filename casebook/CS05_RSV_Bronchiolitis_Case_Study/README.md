# An Infant with RSV Bronchiolitis on NIV

### 6-week-old, 4.3 kg female


## The patient

The infant is 6 weeks old, born at term, and weighs 4.3 kg. After three days of coryza she is breathing at 44/min with subcostal and intercostal retractions, nasal flaring, grunting, and wheeze and crackles on both sides. Her RSV PCR is positive and her chest film shows hyperinflation. On FiO₂ 0.30 her SpO₂ is 96%, but her blood gas is pH 7.11, PaCO₂ 71 mmHg: hypercapnic failure behind a good saturation.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

The PICU team defers intubation and starts NIV, as in the series of Javouhey et al., where NIV as first-line support in infants with severe bronchiolitis used CPAP of 5 to 10 cmH₂O or bilevel with inspiratory pressures of 12 to 18 cmH₂O, and the NIV period had fewer intubations and no ventilator-associated pneumonia [1]. The case asks for PaCO₂ below 56 mmHg and SaO₂ above 92%.

## The disease

RSV is the main cause of bronchiolitis, the commonest reason for hospital admission in infancy. Most infants need only supportive care, but those under 3 months, those born preterm and those with heart or lung disease can develop respiratory failure.

The virus infects the bronchiolar epithelium. Necrotic cells, mucus, edema and inflammatory cells narrow the small airways, which in a young infant are already a few hundred micrometers wide. Expiratory flow is limited, the lung cannot empty before the next breath, and gas is trapped. Some airways close completely and the lung beyond them collapses, so obstruction and atelectasis coexist. Intrinsic PEEP is a threshold load: the infant must lower alveolar pressure by that amount before any air flows in.

*From Chapter 46 (RSV Bronchiolitis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

### Attempt A: start gently because she is small

The first instinct with a 4 kg infant is to start low: S/T at IPAP 8, EPAP 4, backup 20. The pressure support of 4 cmH₂O did little. Her tidal volume stayed at 28.5 mL (6.6 mL/kg), she kept breathing at 54/min, her effort was 41% of her maximum and the intrinsic PEEP was 6.5 cmH₂O, above the EPAP. PaCO₂ settled at 61.6 mmHg with pH 7.17, well above the target. Small patients need a proportionate pressure, not a token one.

### Attempt B: CPAP first

The unit's habit is CPAP for bronchiolitis, and Essouri et al. found that a CPAP of 7 cmH₂O, near the level of the intrinsic PEEP, unloaded the breathing muscles of infants with severe viral bronchiolitis best [2]. On CPAP 7, the intrinsic PEEP fell to 3.0 cmH₂O, but tidal volume and rate barely moved and PaCO₂ was 58.9 mmHg, above the target. CPAP offsets trapping; it does not add tidal volume.

### Attempt C: the published approach

The case's approach is S/T 14/6 (pressure support 8) with a short inspiratory time of 0.5 s and a backup rate of 30. Tidal volume rose to 31.0 mL (7.2 mL/kg), rate fell to 48/min, effort fell to 32% of maximum and intrinsic PEEP to 3.8 cmH₂O. PaCO₂ settled at 53.3 mmHg, pH 7.23, with SaO₂ 98.2%. Both goals were met.

### Attempt D: adult settings copied across

At handover, a nurse new to the PICU notices an inspiratory time of 0.5 s and a backup of 30 and resets them to the adult defaults she knows: Ti 1.0 s, backup 20. She was triggering every breath herself, so neither setting came into play: PaCO₂ was 53.3 mmHg, the same as attempt C. The mismatch is real only if she tires and stops triggering. Then a backup of 20 with a 1-second inspiration would give her fewer and longer breaths than she needs, and the run cannot show that.

### Attempt E: more EPAP for the hyperinflation

The registrar sees a hyperinflated chest film and raises EPAP to 10, leaving IPAP at 14. Intrinsic PEEP fell to 1.9 cmH₂O, but the pressure support fell to 4 cmH₂O. Tidal volume (30.7 mL) and PaCO₂ (54.0 mmHg) were slightly worse than attempt C. Raising EPAP without IPAP takes support away.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 8/4, FiO₂ 0.30, backup 20 and at Attempt C: S/T 14/6, FiO₂ 0.30, backup 30: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run. VT per kg uses 4.3 kg. Patient breaths were triggered with SyncTrak, a simplified volume trigger whose threshold is 1.2% of the recent tidal volume, about 0.4 mL here.

| Run | Setting | VT (mL) | VT (mL/kg) | RR (/min) | Effort (% max) | Intrinsic PEEP (cmH₂O) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|---|
| A | S/T 8/4, backup 20, Ti 0.5 | 28.5 | 6.6 | 54 | 41 | 6.5 | 61.6 | 7.17 | 97.3 |
| B | CPAP 7 | 29.0 | 6.7 | 53 | 38 | 3.0 | 58.9 | 7.19 | 97.6 |
| C | S/T 14/6, backup 30, Ti 0.5 | 31.0 | 7.2 | 48 | 32 | 3.8 | 53.3 | 7.23 | 98.2 |
| D | S/T 14/6, backup 20, Ti 1.0 | 32.0 | 7.4 | 44 | 32 | 3.2 | 53.3 | 7.23 | 98.2 |
| E | S/T 14/10, backup 30, Ti 0.5 | 30.7 | 7.1 | 49 | 33 | 1.9 | 54.0 | 7.23 | 98.1 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 8/4, FiO₂ 0.30, backup 20; B = CPAP 7, FiO₂ 0.30; C = S/T 14/6, FiO₂ 0.30, backup 30; D = S/T 14/6, FiO₂ 0.30, backup 20; E = S/T 14/10, FiO₂ 0.30, backup 30. VentiVerse simulation output.*

## How this compares with real patients

Javouhey et al. did not report blood gases for each NIV setting, so the comparison is with the pressures they used: CPAP 5 to 10 and bilevel inspiratory pressures of 12 to 18 cmH₂O [1]. In the simulation, the settings in that range (attempts B to E) all lowered PaCO₂, and only bilevel with a pressure support of at least 8 cmH₂O brought it below the target. Essouri et al. found the largest fall in inspiratory effort at a CPAP of 7, with no further gain at 10 [2]; in the simulation, CPAP 7 reduced effort only slightly, from 41% to 38% of maximum, because the preset's main load is its resistance, not its trapping. Chapter 46 calibrates the RSV preset.

## Ventilation strategy: key takeaways

- A normal saturation on oxygen can hide hypercapnic failure. Get a gas.
- CPAP offsets trapping; bilevel adds tidal volume. A hypercapnic infant usually needs both.
- Scale the pressures to the patient: a pressure support of 4 cmH₂O does little even in a 4 kg infant.
- Use infant timing: Ti about 0.5 s and a backup rate near 30.
- Raising EPAP without raising IPAP lowers the pressure support.

## Limitations

The results are VentiVerse simulation output from one deterministic infant over 2 hours per run. Secretions, nasal obstruction, mask leak, feeding and the course of the infection were not modeled. Her circulation is scaled to a 4.3 kg infant (cardiac output about 0.7 L/min).

## References

1. Javouhey E, Barats A, Richard N, Stamm D, Floret D. Non-invasive ventilation as primary ventilatory support for infants with severe bronchiolitis. *Intensive Care Medicine*. 2008;34(9):1608–1614. doi:10.1007/s00134-008-1150-4
2. Essouri S, Durand P, Chevret L, Balu L, Devictor D, Fauroux B. Optimal level of nasal continuous positive airway pressure in severe viral bronchiolitis. *Intensive Care Medicine*. 2011;37(12):2002–2007. doi:10.1007/s00134-011-2372-4
