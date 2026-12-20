# Tracheobronchomalacia with COPD, Collapse Against CO₂

### 65-year-old, 70 kg male


## The patient

The patient is 65 and weighs 70 kg. He has COPD and severe tracheobronchomalacia: dynamic bronchoscopy shows 90% expiratory collapse of the central airway. When he is breathless he breathes out actively, which makes the collapse worse. On room air his PaCO₂ is 52 mmHg with a bicarbonate of 28 and an SaO₂ of 94%. He is starting NIV by full-face mask.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Two different problems share one patient. The collapse is a mechanical problem of the airway wall, which positive expiratory pressure splints open; this is the principle behind pneumatic stenting with titrated positive pressure [1,2]. The hypercapnia comes from his COPD, and only added ventilation changes it. The case asks for a PaCO₂ below 50 mmHg without over-ventilating him below 38 mmHg, while keeping end-expiratory collapse below about 30%.

## The disease

Tracheobronchomalacia (TBM) is softening of the supporting cartilage of the trachea and main bronchi, so that the airway narrows excessively when pressure outside it exceeds pressure inside it. During forced expiration and cough, the expiratory muscles raise pleural pressure far above atmospheric pressure, and beyond the equal pressure point a compliant central airway is compressed.

Collapse is therefore a property of the breathing maneuver as well as of the airway. In the model, collapse at quiet breathing did not change awake PaCO₂: the blood gases are set by the coexisting lung disease, not by tidal collapse.

*From Chapter 54 (Tracheobronchomalacia).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse with an active expiratory effort of 10 cmH₂O.*

## What happened

Without support, and with his usual active expiration, the airway collapsed 85% at peak expiration and 45% at end-expiration, and his PaCO₂ was 54.2 mmHg.

### Attempt A: stent the airway with CPAP

The bronchoscopist's advice is to splint the airway, so the team starts CPAP 8. It worked on the airway: end-expiratory collapse fell from 45% to 26%. It did nothing for the gas: PaCO₂ was 52.5 mmHg, effort 20% of maximum, tidal volume 399 mL. CPAP holds the airway open but adds no tidal volume, and his CO₂ comes from the COPD, not from the collapse.

### Attempt B: a large pressure support with a low EPAP

The next clinician reasons that the patient has COPD and should not be hyperinflated, so he keeps EPAP at 4 and uses a large pressure support: S/T 16/4 with backup 12. The PaCO₂ was the best so far, 49.3 mmHg, but the airway paid for it: the peak expiratory collapse rose to 85%, as high as it was with no support at all, and end-expiratory collapse was 24%. The large inspiratory pressure drives a larger expiratory flow against an airway that is no longer splinted.

### Attempt C: EPAP 8 for the airway, pressure support 8 for the CO₂

S/T 16/8 with backup 12 is the setting that splits the two jobs. End-expiratory collapse fell to 7%, the lowest of any run, and peak collapse to 78%. The PaCO₂, however, was 52.0 mmHg, barely better than CPAP alone, with effort 19% of maximum and 100% of breaths triggered. The pressure support unloaded his muscles rather than increasing his ventilation: with his drive intact and a bicarbonate of 28, he simply breathed less hard for the same PaCO₂.

### Attempt D: raise IPAP by 2

S/T 18/8 with backup 12 gave the same result, PaCO₂ 52.0 mmHg, with end-expiratory collapse 5%. Adding 2 cmH₂O of pressure support to a patient who is still setting his own rate moves the work, not the gas.

### Attempt E: more pressure and a backup rate that takes over

S/T 20/8 with backup 14 was the first setting to reach the target: PaCO₂ 47.4 mmHg. The reason is visible in the run: only 12% of breaths were triggered by him, his effort fell to about 1% of maximum, and the tidal volume rose to 477 mL. The ventilator was now setting his ventilation. End-expiratory collapse rose to 27% because the machine's larger breaths are followed by larger expiratory flows.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at None: room air and at Attempt C: S/T 16/8, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run, with an active expiratory effort of 10 cmH₂O.

| Run | Setting | VT (mL) | RR (/min) | Effort (% max) | Triggered (%) | Peak collapse (%) | End-expiratory collapse (%) | PaCO₂ (mmHg) | pH |
|---|---|---|---|---|---|---|---|---|---|
| None | No support | 455 | 17.5 | 23 | 100 | 85 | 45 | 54.2 | 7.33 |
| A | CPAP 8 | 399 | 15.8 | 20 | 100 | 74 | 26 | 52.5 | 7.34 |
| B | S/T 16/4, backup 12 | 408 | 13.7 | 13 | 95 | 85 | 24 | 49.3 | 7.37 |
| C | S/T 16/8, backup 12 | 415 | 15.5 | 19 | 100 | 78 | 7 | 52.0 | 7.34 |
| D | S/T 18/8, backup 12 | 410 | 15.7 | 19 | 100 | 79 | 5 | 52.0 | 7.34 |
| E | S/T 20/8, backup 14 | 477 | 14.1 | 1 | 12 | 38 | 27 | 47.4 | 7.38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. None = room air; A = CPAP 8; B = S/T 16/4, backup 12; C = S/T 16/8, backup 12; D = S/T 18/8, backup 12; E = S/T 20/8, backup 14. VentiVerse simulation output.*

## How this compares with real patients

Positive expiratory pressure titrated against the bronchoscopic appearance is used clinically to splint a collapsing central airway, and the pressure needed is in the range used here [1]. Murgu and Colt describe the same separation of problems: the collapse is a structural lesion of the airway wall, while the gas exchange reflects the underlying lung disease [2]. Kandaswamy et al. described severe tracheomalacia found in critically ill patients and the difficulty of separating its contribution from that of the underlying obstructive disease [3]. The simulation reproduces that separation sharply: EPAP changed the collapse by a factor of six and the PaCO₂ by 2 mmHg.

The behavior of attempts C and D is worth stating plainly, because it is the part a trainee finds counterintuitive. In a patient whose own drive is intact and who is already compensated, adding pressure support lowers the effort rather than the PaCO₂. The CO₂ does not fall until the support and the backup rate together take over the breathing pattern, as in attempt E. Chapter 14 discusses this unloading-versus-ventilating distinction, and Chapter 54 describes the collapse model.

## Ventilation strategy: key takeaways

- EPAP treats the collapse; pressure support treats the CO₂. Set them for different targets.
- A large pressure support over a low EPAP makes the collapse worse, not better.
- In a spontaneously breathing patient with intact drive, more pressure support often buys less effort rather than less CO₂.
- Watch the percentage of triggered breaths: a falling PaCO₂ with 12% triggered breaths means the ventilator, not the patient, is setting the ventilation.
- Judge the airway on the end-expiratory collapse, not the peak.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run with a fixed active expiratory effort. Cough, secretion clearance, mask leak and sleep were not modeled, and the collapse is represented by a single central-airway segment rather than the whole tracheobronchial tree.

## References

1. Funes-Ferrada R, Yu Lee-Mateus A, Barrios-Ruiz A, Chadha RM, et al. Expiratory central airway collapse and pneumatic stenting with continuous positive pressure titration: a technique description. *Mayo Clinic Proceedings*. 2024;99(12):1913–1920. doi:10.1016/j.mayocp.2024.07.022
2. Murgu SD, Colt HG. Tracheobronchomalacia and excessive dynamic airway collapse. *Respirology*. 2006;11(4):388–406.
3. Kandaswamy C, Bird G, Gill N, Math E, Vempilly JJ. Severe tracheomalacia in the ICU: identification of diagnostic criteria and risk factor analysis from a case control study. *Respiratory Care*. 2013;58(2):340–347. doi:10.4187/respcare.01866
