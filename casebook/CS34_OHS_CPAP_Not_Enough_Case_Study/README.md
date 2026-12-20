# When CPAP Is Not Enough in Obesity Hypoventilation

### 52-year-old, 127 kg male


## The patient

The patient is 52, 170 cm tall and 127 kg (BMI 44), with a bicarbonate of 30 mmol/L. He was started on CPAP 10 for presumed sleep apnea. He uses it all night, every night. Three months later his awake PaCO₂ is still 57 mmHg (pH 7.33, PaO₂ 63 mmHg), and his overnight SpO₂ is below 90% for most of the night. The case asks for a change that improves his ventilation overnight.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Chapter 26 separates the obstruction of the upper airway from the hypoventilation of obesity. CPAP treats the first. It adds no tidal volume.

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as an 8-hour night in VentiVerse, asleep from the second hour. Pressures are in cmH₂O.*

## What happened

On his CPAP 10 the simulated night showed no obstruction (AHI 0.5/h). His breaths were 325 mL at 28/min. Awake PaCO₂ was 56.2 mmHg; asleep it averaged 65.9 and peaked at 74 mmHg, with a mean sleep SaO₂ of 80% and a nadir of 70%. CPAP was doing its job; the job was the wrong one.

### Attempt A: more CPAP

The poor oximetry was read as an under-titrated airway, and the pressure went up to 14. Nothing changed: AHI 0.2/h, awake PaCO₂ 55.5 mmHg, sleep mean 65.7 and sleep SaO₂ 79%. There was no obstruction left to treat.

### Attempt B: oxygen into the CPAP

The complaint was the saturation, so 28% oxygen was bled into the CPAP. The mean sleep SaO₂ rose to 89%, but his awake PaCO₂ rose to 67.4 mmHg and his sleep PaCO₂ to 82.1, peaking at 92 mmHg, with pH 7.21. The oximeter looked better while the patient got worse.

### Attempt C: bilevel at 14/10

The next idea was right: switch to bilevel. But EPAP was kept at 10 "for the airway", and with IPAP 14 that left a pressure support of 4 cmH₂O and a backup of 10. Awake PaCO₂ was 52.1 mmHg and sleep 59.9, with a sleep SaO₂ of 84%. Bilevel with almost no pressure support is CPAP with extra steps.

### Attempt D: AVAPS

AVAPS with a 500 mL target, EPAP 7 and a backup of 15 delivered about 509 mL asleep, with pressure support near 11 cmH₂O, the top of its 5–11 range. Awake PaCO₂ was 50.9 mmHg, meeting the case's goal of under 52, and the sleep PaCO₂ averaged 52.3 with the lowest peak of any run, 55.7 mmHg. Sleep SaO₂ was 88.7%.

### Final: S/T 18/7

Bilevel S/T at 18/7 with a backup of 15, the pressures near the trial means, gave the lowest awake PaCO₂, 44.5 mmHg, and a sleep mean of 51.4. Both it and AVAPS meet the case's goals. His sleep SaO₂ was 89%, below 90% for 80% of the sleep time; as in Case 32, the next step once ventilation is fixed would be a little oxygen.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: CPAP 10 and at Final: S/T 18/7, backup 15: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** 8-hour nights, asleep from the second hour, room air unless stated. Awake values are from the first hour; sleep values are over the sleep time.

| Setting | AHI (/h) | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean (%) | SaO₂ nadir (%) | Time below 90% (%) |
|---|---|---|---|---|---|---|
| Found: CPAP 10 | 0.5 | 56.2 | 65.9 / 74.3 | 79.7 | 69.9 | 100 |
| A: CPAP 14 | 0.2 | 55.5 | 65.7 / 73.5 | 78.9 | 70.2 | 100 |
| B: CPAP 10, FiO₂ 0.28 | 0.2 | 67.4 | 82.1 / 92.3 | 88.5 | 82.6 | 74 |
| C: S/T 14/10, backup 10 | 0.0 | 52.1 | 59.9 / 67.8 | 84.4 | 77.9 | 100 |
| D: AVAPS 500 mL, EPAP 7, backup 15 | 0.0 | 50.9 | 52.3 / 55.7 | 88.7 | 86.9 | 99 |
| Final: S/T 18/7, backup 15 | 0.0 | 44.5 | 51.4 / 56.5 | 89.1 | 86.6 | 81 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = CPAP 10; A = CPAP 14; B = CPAP 10, FiO₂ 0.28; C = S/T 14/10, backup 10; D = AVAPS 500 mL, EPAP 7, backup 15; Final = S/T 18/7, backup 15. VentiVerse simulation output.*

## How this compares with real patients

Howard et al. randomized 60 patients with newly diagnosed severe OHS to CPAP or bilevel. At 3 months, treatment failure (14.8% vs 13.3%) and awake PaCO₂ (44.2 vs 45.9 mmHg) were similar, and the baseline PaCO₂ was the only predictor of persistent ventilatory failure [1]. Most OHS patients do well on CPAP; he is one of those who did not. Storre et al. found that AVAPS added to bilevel S/T lowered sleep PCO₂ further than bilevel S/T alone in OHS [2], and in the simulation AVAPS gave the steadiest sleep PaCO₂.

## Ventilation strategy: key takeaways

- CPAP treats obstruction; if the airway is open and the CO₂ is still high, more CPAP will not help.
- Oxygen added to CPAP raises the saturation and the CO₂.
- When switching to bilevel, lower EPAP so the pressure support is large enough to matter.
- A volume target or a fixed pressure support of about 11 cmH₂O with a backup rate both met the goal here.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over single 8-hour nights. The model has no mask leak, no change of body position and no slow recovery of CO₂ sensitivity.

## References

1. Howard ME, Piper AJ, Stevens B, Holland AE, Yee BJ, Dabscheck E, et al. A randomised controlled trial of CPAP versus non-invasive ventilation for initial treatment of obesity hypoventilation syndrome. *Thorax*. 2017;72(5):437–444. doi:10.1136/thoraxjnl-2016-208559
2. Storre JH, Seuthe B, Fiechter R, Milioglou S, Dreher M, Sorichter S, et al. Average volume-assured pressure support in obesity hypoventilation: a randomized crossover trial. *Chest*. 2006;130(3):815–821. doi:10.1378/chest.130.3.815
