# Lung-Protective Ventilation and Permissive Hypercapnia in ARDS

### 52-year-old, 75 kg male (predicted body weight 70.5 kg)

## The patient

A 52-year-old man is admitted with ARDS, sedated and paralyzed on pressure control. He is 175 cm tall, so his predicted body weight is 70.5 kg, and the ventilator has been set using the number on his chart rather than the number from his height. The blood gas looks reassuring. The lung is being injured anyway.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

The Berlin definition of ARDS requires onset within one week, bilateral opacities not explained by effusion, collapse or nodules, and respiratory failure not fully explained by heart failure or fluid overload. Severity is graded by PaO₂/FiO₂ on PEEP of at least 5 cmH₂O: mild 200–300, moderate 100–200 and severe 100 mmHg or less.

Injury to the epithelium and endothelium floods and collapses alveoli. Three consequences follow. The aerated lung is small: Gattinoni's "baby lung" has near-normal specific compliance, but its size, and therefore the respiratory-system compliance, is reduced. Blood flowing past flooded or collapsed units is shunted, so hypoxemia responds poorly to oxygen. And injured and over-distended units are ventilated but poorly perfused, so the dead-space fraction rises.

*From Chapter 36 (Acute Respiratory Distress Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours. ΔP is the driving pressure, the pressure applied above PEEP. Pressures are in cmH₂O.*

## What happened

### Found: pressure control 22 above PEEP 8, rate 20

The set pressure delivers 644 mL, which is 9.1 mL per kg of predicted body weight, with a driving pressure of 22 cmH₂O. The gas looks good and then goes past good: PaCO₂ falls to 20.4 mmHg with a pH of 7.58, and PaO₂ is 84 mmHg on FiO₂ 0.70, a P/F ratio of 120. Nothing on the monitor says "injury". The normal-looking CO₂ is the false reassurance: large tidal volumes clear CO₂ efficiently while stretching the aerated lung that is left.

### Attempt A: pressure control 14 above PEEP 14, rate 24

Setting the volume from predicted body weight gives 387 mL, 5.5 mL/kg, at a driving pressure of 14 cmH₂O. The rate is raised to 24/min to limit the fall in pH. PaCO₂ rises from 20 to 44.1 mmHg and the pH settles at 7.26: that is permissive hypercapnia, accepted deliberately in exchange for a smaller breath. The higher PEEP also improves oxygenation, with PaO₂ rising to 101 mmHg, a P/F of 145.

### Attempt B: prone

Prone positioning redistributes ventilation toward the dorsal lung, which keeps most of the blood flow. Oxygenation improves without any change in the ventilator: PaO₂ rises from 101 to 145 mmHg (P/F 208) and SaO₂ to 98.9%. PaCO₂ is unchanged at 44.5 mmHg, because the volume and rate are unchanged.

### Final: prone with FiO₂ 0.60

With the shunt improved, the oxygen can come down. PaO₂ is 122 mmHg on FiO₂ 0.60, a P/F of 203, with SaO₂ 98.1% and PaCO₂ 44.4 mmHg. The end point is a small breath, a low driving pressure, a tolerated PaCO₂ and a falling oxygen requirement.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on the admission settings and on the final settings: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers in Figure 3.** The admission pH of 7.58 is a severe respiratory alkalosis, which is more extreme than most patients ventilated at 9 mL/kg show. Two things drive it in the model: the rate of 20/min is fixed by the ventilator with no patient effort to oppose it, so minute ventilation is 12.9 L/min, and the dead-space fraction of this preset is 38%, lower than the 0.55–0.65 measured in moderate ARDS. The teaching point is unaffected: a comfortable or low PaCO₂ is not evidence that the lung is safe.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. The patient is paralyzed throughout, so every breath is a machine breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: PC 22/PEEP 8, rate 20 | 98.0 | 84 | 20.4 | 7.58 | 20 | 644 | 0 | 100 |
| A: PC 14/PEEP 14, rate 24 | 96.8 | 101 | 44.1 | 7.26 | 24 | 387 | 0 | 100 |
| B: prone | 98.9 | 145 | 44.5 | 7.26 | 24 | 387 | 0 | 100 |
| Final: prone, FiO₂ 0.60 | 98.1 | 122 | 44.4 | 7.26 | 24 | 387 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The ARDS Network trial compared 6 mL/kg with 12 mL/kg of predicted body weight and found mortality of 31% against 40%, with the lower volume group running a higher PaCO₂ [1]. Amato and colleagues later showed that the driving pressure is the variable most strongly associated with survival, so the fall from 22 to 14 cmH₂O here matters more than the absolute plateau pressure [2]. PROSEVA found a mortality benefit from at least 16 hours of proning in severe ARDS, with oxygenation improving as it does in this run [3]. Two differences from the published trials should be noted: the rate in this case is fixed rather than titrated to pH, and the model's dead-space fraction is lower than measured values, so its PaCO₂ at a given minute ventilation runs lower than a real patient's.

## Ventilation strategy: key takeaways

- **Set the volume from height, not from weight.** At 9.1 mL/kg predicted weight this patient had a normal-looking gas and a driving pressure of 22 cmH₂O.
- **Driving pressure is the number to watch.** Cutting ΔP from 22 to 14 cmH₂O was the protective step; the PaCO₂ rose by 24 mmHg as a consequence, not as a complication.
- **A normal PaCO₂ is not reassurance.** Efficient CO₂ clearance at a large tidal volume means the lung is being stretched to achieve it.
- **Proning treats oxygenation, not ventilation.** PaO₂ rose by 44 mmHg with no change in PaCO₂.
- **Wean the oxygen after the lung improves.** FiO₂ came down from 0.70 to 0.60 with a P/F of 203 maintained.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The patient is fully paralyzed, so there is no spontaneous effort, no asynchrony and no patient self-inflicted lung injury. The rate is held fixed in each run rather than titrated to the pH as in the ARDS Network protocol, and the model does not represent recruitment–derecruitment injury or barotrauma as outcomes.

## References

1. The Acute Respiratory Distress Syndrome Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. *N Engl J Med*. 2000;342(18):1301–1308. doi:10.1056/NEJM200005043421801
2. Amato MBP, Meade MO, Slutsky AS, et al. Driving pressure and survival in the acute respiratory distress syndrome. *N Engl J Med*. 2015;372(8):747–755. doi:10.1056/NEJMsa1410639
3. Guérin C, Reignier J, Richard JC, et al. Prone positioning in severe acute respiratory distress syndrome. *N Engl J Med*. 2013;368(23):2159–2168. doi:10.1056/NEJMoa1214103
