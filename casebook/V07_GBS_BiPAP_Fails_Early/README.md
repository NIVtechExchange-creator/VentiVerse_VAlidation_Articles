# GBS: BiPAP in Early Respiratory Weakness

### Two consecutive patients (Wijdicks and Roy, 2006)

## The published patients

Wijdicks and Roy described the first two patients with progressing Guillain–Barré syndrome they had treated with BiPAP. Both had normal oropharyngeal strength and marginal pulmonary function. Both improved at first and kept normal blood gases, then deteriorated suddenly with hypoxemia and needed emergency intubation: the 52-year-old man after 5 hours on BiPAP 14/8 with 5 L/min of oxygen, the 79-year-old woman after 10 hours on BiPAP 8/4 on room air. After intubation their inspiratory pressures had fallen from −62 to −10 cmH₂O and from −24 to −5 cmH₂O. The authors warned against BiPAP in deteriorating GBS [1].

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The disease

Guillain–Barré syndrome (GBS) is an acute, immune-mediated polyradiculoneuropathy. It usually follows an infection by days to weeks, produces rapidly progressive, roughly symmetric weakness with reduced or absent reflexes, and is usually monophasic: weakness reaches its worst point (the nadir) and then plateaus and recovers. In the International GBS Outcome Study, 19% of patients needed mechanical ventilation.

The phrenic, intercostal and abdominal nerves are peripheral nerves, so GBS can weaken the diaphragm and the expiratory muscles as it weakens the limbs. Small breaths lead to microatelectasis, lower lung compliance and shunt, so the work of each breath rises as strength falls. Blood gases are a late warning: patients keep PaCO₂ normal, or even low, by breathing faster while vital capacity, MIP and MEP are falling, so monitoring relies on serial VC, MIP and MEP rather than on oximetry or blood gases.

*From Chapter 32 (Guillain–Barré Syndrome).*

<div style="page-break-before:always"></div>

## From the paper to the model

Each patient was entered from the published MIP, MEP and vital capacity, and the app fitted lung compliance so that the upright vital capacity matched (1.0 L for case 1, taking the middle of 800–1200 mL). Height and weight were not given: case 1 was modelled at 175 cm and 75 kg, case 2 at 160 cm and 65 kg. Case 1's bicarbonate was the published 27 mEq/L; case 2's was set to a normal 24. Case 2's MEP was not given before intubation and was set to 30 cmH₂O. Runs C and F keep each patient on the same BiPAP but with the strength and vital capacity measured after intubation, to ask what the device would have shown as the weakness progressed.

![Settings](fig_settings.png)

*Figure 2. The patients and settings simulated. Each run lasted 8 hours: 2 hours awake, then 6 hours of sleep. The fitted compliance was 55 mL/cmH₂O for A and B, 73 for C, 105 for D and E and 199 for F.*

## What happened

### Case 1

Unsupported (run A), the model breathes at 26/min with a PaCO₂ of 50.5 mmHg and a PaO₂ of 73 mmHg; he had 22/min, 45 and 91 mmHg. On BiPAP 14/8 with oxygen (run B), PaCO₂ is 44.2 mmHg and PaO₂ 111 mmHg at a tidal volume of 380 mL; he had 37 and 108 mmHg at about 700 mL. With his post-intubation weakness on the same settings (run C), PaCO₂ is 43.1 mmHg and the saturation 97.9%.

### Case 2

Unsupported (run D), the model breathes at 23/min with a PaCO₂ of 42.1 mmHg. On BiPAP 8/4 (run E), PaCO₂ is 38.5 mmHg and PaO₂ 81 mmHg; she had 30 and 86 mmHg. With MIP 5 cmH₂O on the same settings (run F), awake PaCO₂ is 38.1 mmHg and 50.0 mmHg asleep, with a saturation of 92.8% asleep.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for runs A, B, C, E and F about 40 seconds after each starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on runs C and F.** Losing most of the inspiratory strength barely changes the awake blood gas on BiPAP, because the machine's pressure and backup rate now do the work. This is the paper's warning in the model: on BiPAP, normal blood gases do not show how weak the patient has become. Run F's fitted compliance of 199 mL/cmH₂O is unrealistically high; it is what the app needs to produce a 0.7 L vital capacity from a 5 cmH₂O muscle, and it makes run F easier to ventilate than she was.

## Published versus VentiVerse

![Published versus VentiVerse, case 1 before BiPAP](fig_compare.png)

*Figure 4. Case 1 before BiPAP. Run A in hour 2 against his published values (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

![Published versus VentiVerse, case 1 on BiPAP](fig_compare2.png)

*Figure 5. Case 1 on BiPAP 14/8. Runs B and C in hour 2 against his values on BiPAP (dashed line). VentiVerse simulation output.*

![Published versus VentiVerse, case 2 on BiPAP](fig_compare3.png)

*Figure 6. Case 2 on BiPAP 8/4. Runs E and F in hour 2 against her values on BiPAP (dashed line). VentiVerse simulation output.*

## Results

**Table 1. Run values. Awake rows are means of hour 2; sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | PaCO₂ (mmHg) | PaO₂ (mmHg) | pH | SaO₂ (%) | Lowest SaO₂ (%) | RR (/min) | VT (mL) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 50.5 | 73 | 7.34 | 92.6 | 92 | 26 | 300 | 0 |
| A, asleep | 57.3 | 69 | 7.29 | 89.6 | 83 | 31 | 259 | 41 |
| B, awake | 44.2 | 111 | 7.39 | 98.2 | 98 | 19 | 380 | 0 |
| B, asleep | 50.1 | 120 | 7.34 | 98.2 | 98 | 18 | 339 | 0 |
| C, awake | 43.1 | 105 | 7.40 | 97.9 | 98 | 17 | 412 | 0 |
| C, asleep | 47.1 | 118 | 7.37 | 98.3 | 97 | 23 | 320 | 0 |
| D, awake | 42.1 | 81 | 7.36 | 95.4 | 95 | 23 | 280 | 0 |
| D, asleep | 47.7 | 79 | 7.32 | 94.0 | 89 | 25 | 244 | 0 |
| E, awake | 38.5 | 81 | 7.40 | 96.0 | 95 | 13 | 403 | 0 |
| E, asleep | 41.7 | 81 | 7.37 | 95.5 | 93 | 17 | 312 | 0 |
| F, awake | 38.1 | 81 | 7.41 | 96.0 | 96 | 17 | 351 | 0 |
| F, asleep | 50.0 | 76 | 7.30 | 92.8 | 87 | 31 | 172 | 8 |


![Ventilation and oxygenation](fig_results.png)

*Figure 7. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs A–F. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

## What the validation shows

- **The direction of each change matches.** BiPAP lowers PaCO₂ and slows the rate in both patients, as published.
- **The model is less responsive than they were.** On BiPAP its PaCO₂ stays several mmHg above their 37 and 30 mmHg, and in case 1 its tidal volume is about half of his 700 mL. He may have been less stiff than the fitted compliance implies; his VC varied between 800 and 1200 mL.
- **The model does not reproduce the sudden failure.** Both patients collapsed with hypoxemia. In the model, weaker patients on the same BiPAP keep near-normal gases. The authors' most likely cause, microatelectasis with V/Q mismatch, develops over hours as compliance falls and shunt rises; the model's lung does not collapse with time on a fixed setting.
- **That gap is the teaching point.** The model shows what the clinicians saw: normal blood gases on BiPAP while strength was falling. Serial VC and MIP, not gases, are the warning.

## Limitations

Height, weight, case 2's bicarbonate and MEP, and the vital capacity used for case 1 were assumed. Strength at the moment of collapse is not known; runs C and F use values measured after intubation. Secretions and progressive atelectasis are not in the model. The values are VentiVerse simulation output from deterministic patients.

## References

1. Wijdicks EFM, Roy TK. BiPAP in early Guillain–Barré syndrome may fail. *Can J Neurol Sci*. 2006;33(1):105–106. doi:10.1017/S0317167100004790
