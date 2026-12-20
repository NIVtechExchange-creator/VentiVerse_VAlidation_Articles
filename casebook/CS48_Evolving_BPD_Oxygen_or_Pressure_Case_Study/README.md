# Oxygen or Pressure in Evolving BPD

### Former preterm infant at 36 weeks postmenstrual age, 2.2 kg male


## The patient

He was born at 26 weeks. He is now 36 weeks postmenstrual age, weighs 2.2 kg and came off positive pressure a week ago. Awake on room air his SpO₂ is 93% and his PaCO₂ 54 mmHg. In sleep the nurses see his saturation drift into the high 80s. The team wants the least support that keeps his SaO₂ at 92% or higher, without letting his PaCO₂ pass 75 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 45 models evolving BPD at this age as a small, stiff lung with high airway resistance and an immature CO₂ response. In sleep, and above all in REM, his breaths get smaller and both his PaCO₂ and his saturation drift.

## The disease

Bronchopulmonary dysplasia (BPD) is the chronic lung disease of preterm birth, defined by the need for respiratory support at 36 weeks postmenstrual age. Ventilation, oxygen, infection and inflammation interrupt alveolar and vascular development, so the "new" BPD is mainly a disease of arrested development: fewer and larger alveoli, fewer small vessels and variable small-airway disease.

Infants with BPD have low compliance, high resistance and a small FRC. Specific compliance and tidal volume per kilogram are normal, so the BPD lung is small rather than stiff. The unsupported infant is hypercapnic awake and worse in NREM and REM sleep.

*From Chapter 45 (Bronchopulmonary Dysplasia).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run overnight in VentiVerse, with the first hour awake. Pressures are in cmH₂O.*

## What happened

On room air the simulated night reproduced what the nurses saw. Awake his PaCO₂ was 54.6 mmHg and his SaO₂ 93.3%. In NREM sleep his PaCO₂ rose to 62–65 mmHg, and in REM to 69.3 with an SaO₂ of 82.0%. He spent 86% of his sleep below 90%.

### Attempt A: back on CPAP

He had come off CPAP only a week earlier, so the first thought was to put it back. CPAP 6 on room air changed almost nothing. His REM PaCO₂ was 70.0 mmHg and his REM SaO₂ 81.3%, and he spent 89% of his sleep below 90%, slightly more than on room air. His tidal volume in REM stayed at 10.5 mL. CPAP held his airways open but did not make his breaths larger.

### Attempt B: enough oxygen that he never drops

The night nurse asked for an order that would stop the alarms, so FiO₂ 0.40 was set. His REM SaO₂ was 99.0%. His N2 PaCO₂ rose to 65.9 mmHg, 4 mmHg higher than on room air, and his REM PaCO₂ stayed at 68.2. The oximeter could no longer show the sleep hypoventilation.

### Attempt C: oxygen and CPAP together

To cover both the saturation and the breathing, CPAP 6 was combined with FiO₂ 0.30. The result was no better than oxygen alone: N2 PaCO₂ 66.6 mmHg, REM PaCO₂ 75.1 and REM SaO₂ 95.8%. Adding CPAP did not lower his PaCO₂.

### Attempt D: oxygen alone at 0.30

FiO₂ 0.30 without CPAP gave a REM SaO₂ of 96.7%, an N2 PaCO₂ of 66.2 and a REM PaCO₂ of 69.5 mmHg. That met both goals, but with more oxygen than he needed.

### Final: FiO₂ 0.25

The least oxygen that met the goal was FiO₂ 0.25. His mean sleep SaO₂ was 94.3%, his REM SaO₂ 90.6%, and 1% of his sleep was below 90%. His N2 PaCO₂ was 64.9 mmHg, about 1 mmHg lower than on 0.30 or 0.40, and his REM PaCO₂ 74.2, just under the limit of 75.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: room air and at Final: FiO₂ 0.25: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Means by sleep stage, from the second hour to the end of the night.

| Setting | Awake PaCO₂ (mmHg) | NREM (N2) PaCO₂ | REM PaCO₂ | REM SaO₂ (%) | Time < 90% (%) | REM VT (mL) |
|---|---|---|---|---|---|---|
| Found: room air | 54.6 | 62.0 | 69.3 | 82.0 | 86 | 10.4 |
| A: CPAP 6, room air | 54.5 | 62.3 | 70.0 | 81.3 | 89 | 10.5 |
| B: FiO₂ 0.40 | 56.2 | 65.9 | 68.2 | 99.0 | 0 | 8.1 |
| C: CPAP 6, FiO₂ 0.30 | 56.3 | 66.6 | 75.1 | 95.8 | 0 | 10.1 |
| D: FiO₂ 0.30 | 56.0 | 66.2 | 69.5 | 96.7 | 0 | 8.6 |
| Final: FiO₂ 0.25 | 55.8 | 64.9 | 74.2 | 90.6 | 1 | 9.8 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = room air; A = CPAP 6, room air; B = FiO₂ 0.40; C = CPAP 6, FiO₂ 0.30; D = FiO₂ 0.30; Final = FiO₂ 0.25. VentiVerse simulation output.*

## How this compares with real patients

McEvoy and colleagues measured lung function at 34–36 weeks postmenstrual age in 20 extremely low birth weight infants with BPD and 20 healthy infants born at the same age [1]. The infants with BPD had a lower functional residual capacity (18.9 against 26.2 mL/kg) and a lower respiratory compliance (0.80 against 1.29 mL/cmH₂O/kg), and a higher resistance. The evolving BPD preset is calibrated to these values. Small lungs with little reserve are why his breaths in REM are so small.

No published series reports blood gases for oxygen against CPAP during sleep in infants with evolving BPD. The comparison in this case is a model prediction, set out in Chapter 45.

## Ventilation strategy: key takeaways

- In evolving BPD, the REM desaturation comes from small breaths and V/Q mismatch.
- CPAP does not make the breaths larger in this model.
- Oxygen fixes the saturation and lets PaCO₂ rise; more oxygen raised it further.
- Use the least oxygen that meets the target, and watch the CO₂, not only the SpO₂.

## Limitations

The results are VentiVerse simulation output from one deterministic infant. The model has no airway malacia, no feeding or crying, and no pulmonary hypertension response to hypoxemia, all of which matter in real infants with BPD. The rise in PaCO₂ with oxygen depends on the model's CO₂ response at this age and has not been measured in a matching published series.


## References

1. McEvoy CT, Schilling D, Go MD, Mehess S, Durand M. Pulmonary function in extremely low birth weight infants with bronchopulmonary dysplasia before hospital discharge. *Journal of Perinatology*. 2021;41(1):77–83. doi:10.1038/s41372-020-00856-z
