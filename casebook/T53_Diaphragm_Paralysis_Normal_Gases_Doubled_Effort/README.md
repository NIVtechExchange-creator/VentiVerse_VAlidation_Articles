# Normal Gases, Doubled Effort: Hemidiaphragm Paralysis After Cardiac Surgery

### 8-year-old, 26 kg child

## The patient

An 8-year-old weighing 26 kg has a paralyzed left hemidiaphragm after cardiac surgery, from injury to the phrenic nerve. One half of the main respiratory muscle does not contract and is pushed upward on every inspiration by the pressure the other half generates. The lungs themselves are normal.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

The diaphragm is the main inspiratory muscle, and each hemidiaphragm is supplied by its own phrenic nerve. The nerve can be injured by stretch at birth, at cardiac surgery, by central lines and chest drains, and by tumors; in children cardiac surgery is the commonest cause.

A paralyzed hemidiaphragm is passive. During inspiration the falling pleural pressure pulls it up into the chest instead of pushing it down. The working hemidiaphragm, the intercostal and the accessory muscles must then produce the whole tidal volume, and part of their effort is wasted moving the paralyzed dome. Older children usually keep normal daytime gas exchange; the deficit appears in sleep, most in REM.

*From Chapter 49 (Diaphragm Paralysis in Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. The awake runs lasted 2 hours; the sleep run lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Awake on room air

Every value a clinic would record is normal: PaCO₂ 40.7 mmHg, pH 7.39, saturation 95.8%, PaO₂ 82 mmHg. The abnormality is in the effort column: 28% of his maximum inspiratory capacity is spent on every resting breath, two to three times what a healthy child of this size uses, with a rate of 23/min and a tidal volume of 167 mL. He is paying for his normal blood gas, and he will pay more during intercurrent illness or exercise.

### Asleep on room air

Supine sleep removes the accessory muscle contribution and lets the abdominal contents press on the paralyzed side. The tidal volume falls from 167 to 145 mL and the dead-space fraction rises from 40% to 48%, so PaCO₂ rises to 45.2 mmHg while the effort goes up again, to 30% of capacity. The saturation holds at 94.8% and no part of the night is spent below 90%, so overnight oximetry alone would call this night normal. Unilateral paralysis in a child with otherwise normal lungs is usually like this: compensated, at a cost, rather than frankly hypoventilating.

### Awake on FiO₂ 0.28

PaO₂ rises from 82 to 108 mmHg and the saturation to 98.1%. The tidal volume, the rate, the dead space and the effort are all unchanged, and PaCO₂ is 41.1 mmHg. There was never an oxygenation problem to treat; oxygen does nothing for a muscle that does not contract.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake on room air and on 28% oxygen: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** This case is deliberately one where the blood gas is nearly normal in every run, including asleep. The variable carrying the disease is the effort, 28% of capacity awake and 30% asleep. The clinical implication is that the assessment of a paralyzed hemidiaphragm is imaging and respiratory muscle testing, with overnight CO₂ rather than oximetry, and not a resting arterial gas.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. Awake rows are means of the last 10 minutes; the sleep row is the mean of the sleeping part of the night. Effort is the fraction of maximum inspiratory capacity used per breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake on room air | 95.8 | 82 | 40.7 | 7.39 | 23 | 167 | 28 | 0 |
| A: asleep on room air | 94.8 | 80 | 45.2 | 7.34 | 23 | 145 | 30 | 0 |
| Check: awake on FiO₂ 0.28 | 98.1 | 108 | 41.1 | 7.38 | 22 | 167 | 28 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Unilateral diaphragmatic paralysis after paediatric cardiac surgery occurs in roughly 1–2% of operations and is most consequential in infants, who depend heavily on the diaphragm and have a compliant chest wall; older children usually compensate while awake, as here [1,2]. The physiological measurements are consistent: vital capacity falls by about a quarter, more when supine, with a measurable increase in the work of breathing and nocturnal hypoventilation in the more severe cases [3]. Management follows the functional consequence rather than the imaging: observation when the child is growing and the night is adequate, nocturnal support when overnight CO₂ rises, and plication when a dependent infant cannot be weaned.

## Ventilation strategy: key takeaways

- **A normal gas can conceal doubled work.** 28% of capacity per breath awake, with a PaCO₂ of 41 mmHg.
- **Measure supine and asleep.** The tidal volume fell 22 mL and the CO₂ rose 4.5 mmHg.
- **Oximetry is the wrong test.** No time was spent below 90% in any run; the hypoventilation is CO₂, not saturation.
- **Oxygen has no role here.** It changed PaO₂ and nothing else.
- **Watch for decompensation during illness.** The reserve consumed at rest is the reserve not available for a pneumonia.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The paralysis is modeled as a reduction in inspiratory muscle capacity with a position effect rather than as paradoxical movement of one hemidiaphragm, so mediastinal shift and regional ventilation differences between the two lungs are not represented. The sleep run covers 3 hours of N2 sleep without REM, in which the loss of accessory muscle activity would be greater.

## References

1. Joho-Arreola AL, Bauersfeld U, Stauffer UG, Baenziger O, Bernet V. Incidence and treatment of diaphragmatic paralysis after cardiac surgery in children. *Eur J Cardiothorac Surg*. 2005;27(1):53–57. doi:10.1016/j.ejcts.2004.10.002
2. de Leeuw M, Williams JM, Freedom RM, Williams WG, Shemie SD, McCrindle BW. Impact of diaphragmatic paralysis after cardiothoracic surgery in children. *J Thorac Cardiovasc Surg*. 1999;118(3):510–517. doi:10.1016/S0022-5223(99)70190-X
3. Laroche CM, Carroll N, Moxham J, Green M. Clinical significance of severe isolated diaphragm weakness. *Am Rev Respir Dis*. 1988;138(4):862–866. doi:10.1164/ajrccm/138.4.862
