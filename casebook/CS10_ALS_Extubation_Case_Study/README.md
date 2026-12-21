# Extubating a Patient with ALS to NIV

### 44-year-old, 84 kg male


## The patient

The patient is 44, 176 cm and 84 kg, with bulbar-onset ALS and a forced vital capacity of 1.50 L, 31% of predicted. He was intubated for aspiration pneumonia and is now being extubated to continuous NIV. His chest film shows collapse of most of the right lung. He has been hypercapnic for months, and his kidneys have compensated: his bicarbonate is 35. His gas on FiO₂ 0.30 is pH 7.35, PaCO₂ 65 mmHg and PaO₂ 75 mmHg.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Diaz-Abad et al. described this situation: a patient with ALS and chronic hypercapnia extubated directly to NIV with a volume target of 500 mL, a backup rate of 15 and EPAP 4 to 6 [1]. In the randomized trial of Bourke et al., NIV prolonged survival and improved quality of life in ALS patients without severe bulbar dysfunction [2]; he has bulbar disease, which makes a successful extubation harder. The case asks for a PaCO₂ between 50 and 66 mmHg, so that his compensated state is respected, with SaO₂ above 90%.

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse.*

## What happened

### Attempt A: normalize the CO₂

The night team sees a PaCO₂ of 65 and sets S/T at IPAP 17, EPAP 5 and backup 16 to bring it to normal. Tidal volume rose to 835 mL and PaCO₂ fell to 30.4 mmHg. With a bicarbonate of 35, the pH rose to 7.66. The ventilator delivered every breath; he made no effort at all, because his PaCO₂ was far below the level his brainstem defends. In a compensated patient, a "normal" PaCO₂ is a severe alkalosis, and a patient who stops breathing on NIV cannot protect himself if the mask comes off.

### Attempt B: open the collapsed lung with EPAP

The next team focuses on the oxygen: EPAP 10, IPAP 14 and FiO₂ 0.50, to recruit the right lung. PaO₂ rose to 96 mmHg. The pressure support had fallen to 4 cmH₂O, so the work moved to his muscles: effort rose to 55% of his maximum and he triggered every breath at 20/min. PaCO₂ was 63.1 mmHg. For a man whose ALS is advanced, that much effort is not sustainable after extubation.

### Attempt C: the published volume target

The published approach uses a volume target of 500 mL, a minimum pressure support of 5, EPAP 5, backup 15 and FiO₂ 0.35 [1]. PaCO₂ settled at 59.7 mmHg, pH 7.38, with SaO₂ 94.9%. His own breaths already exceeded the 500 mL target, so the device stayed at its minimum pressure support of 5 cmH₂O, and his effort was 45% of maximum and he triggered every breath. The gases met every goal of the case, though he was still working hard.

### Attempt D: fixed pressure support on a device without a volume target

On a ward ventilator without a volume target, a respiratory therapist sets IPAP 13, EPAP 5 and backup 15. PaCO₂ was 57.6 mmHg and pH 7.39, inside the target range, but the backup rate delivered most breaths: he triggered only 23% of them and his effort fell to 9% of maximum. With his bicarbonate at 35, a PaCO₂ of 58 is just below the level his brainstem defends, so the backup rate took over. The gas is good; the patient is largely captured.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 17/5, FiO₂ 0.35, backup 16 and at Attempt C: AVAPS 500 mL, PS 5–15, EPAP 5, FiO₂ 0.35, backup 15: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Run | Setting | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | SaO₂ (%) | VT (mL) | RR (/min) | Effort (% max) | Triggered (%) |
|---|---|---|---|---|---|---|---|---|---|
| A | S/T 17/5, backup 16, FiO₂ 0.35 | 30.4 | 7.66 | 64 | 96.0 | 835 | 16.0 | 0 | 0 |
| B | S/T 14/10, backup 12, FiO₂ 0.50 | 63.1 | 7.35 | 96 | 96.1 | 514 | 20.1 | 55 | 100 |
| C | VAPS 500 mL, PS 5–15, EPAP 5, backup 15, FiO₂ 0.35 | 59.7 | 7.38 | 84 | 94.9 | 535 | 17.3 | 45 | 100 |
| D | S/T 13/5, backup 15, FiO₂ 0.35 | 57.6 | 7.39 | 81 | 94.9 | 579 | 15.0 | 9 | 23 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 17/5, FiO₂ 0.35, backup 16; B = S/T 14/10, FiO₂ 0.50, backup 12; C = AVAPS 500 mL, PS 5–15, EPAP 5, FiO₂ 0.35, backup 15; D = S/T 13/5, FiO₂ 0.35, backup 15. VentiVerse simulation output.*

## How this compares with real patients

The patient reported by Diaz-Abad et al. reached a PaCO₂ of 61 mmHg on the volume-targeted setting, with 60% of breaths triggered and a minute ventilation of 9.5 L/min [1]. The simulated patient on the same setting reached 59.7 mmHg at 9.3 L/min, with more of his breaths triggered (100%). The simulation shows why the published team did not chase a normal PaCO₂: in a compensated patient, a lower PaCO₂ takes away his own breathing. Chapter 28 describes the ALS presets and their validation.

## Ventilation strategy: key takeaways

- Set the PaCO₂ target from the bicarbonate. With HCO₃⁻ 35, a PaCO₂ near 55 to 60 is his normal.
- Over-ventilation produces alkalosis and silences the patient's own breathing.
- Hypoxemia from lung collapse needs oxygen and recruitment, not more ventilation.
- Watch the triggering: good gases with 0% triggered breaths mean the ventilator has taken over.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours. Secretions, bulbar airway obstruction, aspiration, leak and cough were not modeled. The collapsed right lung was represented by shunt, not by a regional lung model.

## References

1. Diaz-Abad M, Chauhan C, Epps D, Russell JW, Kwan J. Use of non-invasive ventilation to facilitate extubation in a patient with amyotrophic lateral sclerosis with hypercapnic respiratory failure. *Neurology International*. 2019;11(2):8102. doi:10.4081/ni.2019.8102
2. Bourke SC, Tomlinson M, Williams TL, Bullock RE, Shaw PJ, Gibson GJ. Effects of non-invasive ventilation on survival and quality of life in patients with amyotrophic lateral sclerosis: a randomised controlled trial. *Lancet Neurology*. 2006;5(2):140–147. doi:10.1016/S1474-4422(05)70326-4
