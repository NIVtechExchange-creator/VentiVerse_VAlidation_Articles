# End-stage IPF on the Ventilator

### 68-year-old, 65 kg male


## The patient

The patient is 68, weighs 65 kg and has end-stage idiopathic pulmonary fibrosis awaiting transplant assessment, with an FVC of about 14% predicted. He was intubated for hypercapnic respiratory failure and is breathing spontaneously on pressure support 10 cmH₂O, PEEP 5 and FiO₂ 0.40. He breathes 30 times a minute with tidal volumes of about 290 mL (4.4 mL/kg). His blood gas is pH 7.26, PaCO₂ 54 mmHg, PaO₂ 157 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Nava and Rubini measured the mechanics of patients like him: a static respiratory-system elastance of 51.9 cmH₂O/L, almost all of it from the lung, tidal volumes of 3.4 mL/kg at 35 breaths a minute, and negligible intrinsic PEEP [1]. His compliance is about 20 mL/cmH₂O, so every cmH₂O of pressure support buys about 20 mL of tidal volume, and the fibrotic lung cannot be recruited. The case asks for a PaCO₂ below 48 mmHg, without over-ventilation below 38 mmHg and without a peak pressure above about 25 cmH₂O.

## The disease

IPF is a chronic, progressive fibrosing interstitial pneumonia of unknown cause, limited to the lungs, occurring mainly in adults over 60. Fibrosis replaces distensible lung with stiff tissue and obliterates alveoli. Static lung compliance is low, airway resistance is normal or low for lung volume, and the chest wall is normal. FVC and TLC fall, and the FEV₁/FVC ratio is normal or high.

The lung loses alveolar–capillary surface, and DLCO is reduced in almost every patient. Resting hypoxemia is mostly a V/Q problem that oxygen corrects, while exertional desaturation adds a diffusion limit. The small, stiff lung is ventilated with a rapid, shallow pattern, and the physiological dead-space fraction is raised.

*From Chapter 35 (Idiopathic Pulmonary Fibrosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse with FiO₂ 0.40 and backup 12. In pressure support the peak airway pressure is PEEP plus PS.*

## What happened

On his admission settings, PS 10 over PEEP 5, the simulated patient settled at a PaCO₂ of 54.1 mmHg and pH 7.26, with a tidal volume of 282 mL at 30 breaths a minute.

### Attempt A: the night team opens the lung and rests him

The night team treats him like an ARDS patient: PEEP 10 to open the lung and PS 20 to rest the muscles. The gas looked excellent: PaCO₂ 39.0 mmHg, pH 7.40, tidal volume 364 mL (5.6 mL/kg) at 22 breaths a minute, with his effort down to 9% of maximum. The cost was a peak airway pressure of 30 cmH₂O. With a compliance of 20 mL/cmH₂O, that is a driving pressure of 20 cmH₂O applied to the few alveoli that are still open, and the oxygenation did not improve (PaO₂ 165 vs 157 mmHg).

### Attempt B: drop the support, keep the PEEP

The day team sees the peak pressure and brings PS back to 10 but keeps PEEP at 8 "for oxygenation". The run was indistinguishable from the admission setting: PaCO₂ 54.2 mmHg, VT 283 mL, rate 30.5, PaO₂ 157 mmHg. The extra 3 cmH₂O of PEEP raised the peak pressure from 15 to 18 cmH₂O and did nothing else, because there was no lung to open.

### Attempt C: PEEP back to 5, PS up by 2

PS 12 over PEEP 5 lowered PaCO₂ only to 50.5 mmHg. Two cmH₂O of pressure support add about 40 mL to a 20 mL/cmH₂O system; the simulated patient took 8 mL of it as tidal volume and the rest as a lower effort (18% vs 21%).

### Attempt D: PS 15 over PEEP 5

PS 15 over PEEP 5 met all three goals: PaCO₂ 45.6 mmHg, pH 7.33, peak airway pressure 20 cmH₂O. He still breathed fast (29/min) with small breaths (304 mL, 4.7 mL/kg), and that is the pattern to accept in this disease.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Admission: S/T 15/5, FiO₂ 0.40, backup 12 and at Attempt D: S/T 20/5, FiO₂ 0.40, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run, FiO₂ 0.40, backup 12.

| Run | PS / PEEP | Peak (cmH₂O) | VT (mL) | VT (mL/kg) | RR (/min) | Effort (% max) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) |
|---|---|---|---|---|---|---|---|---|---|
| Admission | 10 / 5 | 15 | 282 | 4.3 | 30.5 | 21 | 54.1 | 7.26 | 157 |
| A | 20 / 10 | 30 | 364 | 5.6 | 21.8 | 9 | 39.0 | 7.40 | 165 |
| B | 10 / 8 | 18 | 283 | 4.3 | 30.5 | 21 | 54.2 | 7.26 | 157 |
| C | 12 / 5 | 17 | 290 | 4.5 | 29.9 | 18 | 50.5 | 7.29 | 159 |
| D | 15 / 5 | 20 | 304 | 4.7 | 29.1 | 14 | 45.6 | 7.33 | 162 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Admission = S/T 15/5, FiO₂ 0.40, backup 12; A = S/T 30/10, FiO₂ 0.40, backup 12; B = S/T 18/8, FiO₂ 0.40, backup 12; C = S/T 17/5, FiO₂ 0.40, backup 12; D = S/T 20/5, FiO₂ 0.40, backup 12. VentiVerse simulation output.*

## How this compares with real patients

The simulated breathing pattern on PS 10 (4.3 mL/kg at 30/min) sits close to the pattern Nava and Rubini measured (3.4 mL/kg at 35/min), and like their patients the model had negligible intrinsic PEEP [1]. Their patients' PaCO₂ was higher than the model's, 63.3 ± 6.2 mmHg, so the simulated patient is somewhat less hypercapnic than the published group. Nava and Rubini also found that PEEP did not improve the mechanics of these lungs; in the simulation, PEEP 8 changed PaCO₂ by 0.1 mmHg and PaO₂ by 0 mmHg while adding 3 cmH₂O to the peak pressure. Chapter 35 describes the IPF calibration.

## Ventilation strategy: key takeaways

- In end-stage IPF, compliance is about 20 mL/cmH₂O: each cmH₂O of support buys about 20 mL.
- The fibrotic lung does not recruit. PEEP raises the peak pressure one for one and does little else.
- A normal blood gas bought with a peak pressure of 30 cmH₂O is not a success.
- Accept a fast, shallow pattern; titrate PS in small steps toward the gas target.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. Acute exacerbation, secretions, pulmonary hypertension and sedation were not modeled.

## References

1. Nava S, Rubini F. Lung and chest wall mechanics in ventilated patients with end stage idiopathic pulmonary fibrosis. *Thorax*. 1999;54(5):390–395. doi:10.1136/thx.54.5.390
