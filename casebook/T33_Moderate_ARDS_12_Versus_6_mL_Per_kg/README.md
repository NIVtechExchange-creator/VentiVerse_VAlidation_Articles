# Twelve Versus Six Millilitres per Kilogram in Moderate ARDS, and What PEEP Does

### 55-year-old, 75 kg male (predicted body weight 70.6 kg)

## The patient

A 55-year-old man with pneumonia-related ARDS is sedated, paralyzed and ventilated in a volume-controlled mode. He is 175 cm tall, so his predicted body weight is 70.6 kg. The ventilator has been set to a tidal volume of 833 mL, which is 11.8 mL per kilogram of that weight: the volume that was normal practice until the ARDS Network trial. This example compares it with 6 mL/kg and then asks what PEEP adds.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

The Berlin definition of ARDS requires onset within one week, bilateral opacities not explained by effusion, collapse or nodules, and respiratory failure not fully explained by heart failure or fluid overload. Severity is graded by PaO₂/FiO₂ on PEEP of at least 5 cmH₂O: mild 200–300, moderate 100–200 and severe 100 mmHg or less.

Injury to the epithelium and endothelium floods and collapses alveoli. Three consequences follow. The aerated lung is small: Gattinoni's "baby lung" has near-normal specific compliance, but its size, and therefore the respiratory-system compliance, is reduced. Blood flowing past flooded or collapsed units is shunted, so hypoxemia responds poorly to oxygen. And injured and over-distended units are ventilated but poorly perfused, so the dead-space fraction rises.

*From Chapter 36 (Acute Respiratory Distress Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Tidal volume 833 mL, rate 16, PEEP 9

The large breath ventilates very efficiently: dead-space fraction is only 29%, so a minute ventilation of 13.3 L/min drives PaCO₂ down to 17.1 mmHg and the pH up to 7.66. Peak airway pressure is 40 cmH₂O. Oxygenation looks acceptable, with a PaO₂ of 74 mmHg on FiO₂ 0.60. Every number a bedside chart records looks satisfactory, and the lung is being stretched to produce them.

### Tidal volume 438 mL, rate 26

At 6.2 mL/kg the peak pressure falls from 40 to 29 cmH₂O, 11 cmH₂O less distension on every breath. The CO₂ cost is the expected one: PaCO₂ rises from 17.1 to 31.2 mmHg and the pH comes back from 7.66 to 7.40, even though the rate was raised to 26/min. The reason the smaller breath needs so much more rate is in the dead-space column: the fraction rises from 29% to 56%, so each small breath delivers proportionally less fresh gas to the alveoli. Oxygenation improves slightly, to 83 mmHg.

### PEEP 13 and PEEP 5

With the volume fixed at 438 mL, PEEP changes oxygenation and almost nothing else. At 13 cmH₂O the PaO₂ is 86 mmHg; at 5 cmH₂O it is 85 mmHg, a difference of only 1.2 mmHg, while the peak pressure rises from 30 to 32 cmH₂O. PaCO₂ is unchanged. In moderate ARDS, where the collapse that PEEP can reopen is a small part of the problem, that is the expected result, and it is what the large randomized trials of higher PEEP found: better oxygenation, no mortality benefit.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at 11.8 mL/kg and at 6 mL/kg with PEEP 5: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The pH of 7.66 at 833 mL is a more severe alkalosis than most patients ventilated at 12 mL/kg develop. Two features of the run produce it. The patient is fully paralyzed at a fixed rate of 16/min, so nothing opposes the set minute ventilation of 13.3 L/min, and the model's dead-space fraction at this large volume, 29%, is lower than the 0.55–0.65 measured in moderate ARDS. Read the direction rather than the exact value: the large breath clears CO₂ easily, which is precisely why the hazard of over-distension is invisible on the blood gas.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. The patient is paralyzed, so every breath is a machine breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: VT 833 mL (11.8 mL/kg), rate 16, PEEP 9 | 97.8 | 74 | 17.1 | 7.66 | 16 | 833 | 0 | 100 |
| A: VT 438 mL (6.2 mL/kg), rate 26 | 96.5 | 83 | 31.2 | 7.40 | 26 | 438 | 0 | 100 |
| B: PEEP 13 | 96.8 | 86 | 31.3 | 7.40 | 26 | 438 | 0 | 100 |
| Check: PEEP 5 | 96.7 | 85 | 30.9 | 7.40 | 26 | 438 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The ARDS Network trial compared exactly these two volumes, 6 against 12 mL/kg of predicted body weight, and found mortality of 31% against 40%, with the low-volume group showing a higher PaCO₂ and a lower pH, as here [1]. Three subsequent trials of higher versus lower PEEP, with the tidal volume held at 6 mL/kg, improved oxygenation without improving survival, and a meta-analysis found benefit only in the subgroup with severe ARDS [2,3]. The practical lesson of this case is the ordering: the tidal volume and the pressure it generates are the variables that change outcome, and PEEP is titrated afterwards for oxygenation.

## Ventilation strategy: key takeaways

- **Set the volume from height, every time.** At 11.8 mL/kg the peak pressure was 40 cmH₂O; at 6.2 it was 29.
- **Expect the PaCO₂ to rise, and raise the rate, not the volume.** The pH fell from 7.66 to 7.40 with the rate already at 26/min.
- **Dead-space fraction rises as the breath shrinks.** It went from 29% to 56%, which is why minute ventilation has to rise to achieve less.
- **PEEP buys oxygenation, not ventilation.** From 5 to 13 cmH₂O, PaO₂ rose 1.2 mmHg and PaCO₂ did not move.
- **A normal-looking gas is not a safe lung.** The best-looking blood gas in this case came from the setting that injures.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, fully paralyzed, so there is no spontaneous effort or asynchrony. The rate is fixed in each run rather than titrated to pH as in the ARDS Network protocol, the model's dead-space fraction at large tidal volumes is lower than published measurements, and ventilator-induced injury is not represented as an outcome.

## References

1. The Acute Respiratory Distress Syndrome Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. *N Engl J Med*. 2000;342(18):1301–1308. doi:10.1056/NEJM200005043421801
2. Brower RG, Lanken PN, MacIntyre N, et al. Higher versus lower positive end-expiratory pressures in patients with the acute respiratory distress syndrome. *N Engl J Med*. 2004;351(4):327–336. doi:10.1056/NEJMoa032193
3. Briel M, Meade M, Mercat A, et al. Higher vs lower positive end-expiratory pressure in patients with acute lung injury and acute respiratory distress syndrome: systematic review and meta-analysis. *JAMA*. 2010;303(9):865–873. doi:10.1001/jama.2010.218
