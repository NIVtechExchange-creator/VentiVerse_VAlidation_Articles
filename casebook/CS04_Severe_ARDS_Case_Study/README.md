# Severe ARDS and Refractory Hypoxemia

### 58-year-old, 78 kg male


## The patient

The patient is 58, a farmer, 183 cm tall with a predicted body weight of 77.8 kg. Five days after Gram-negative sepsis from a diverticular abscess he has severe ARDS. He is deeply sedated and paralyzed, as in the trial of Papazian et al. [1]. The ventilator is on pressure control with PEEP 10, an inspiratory pressure of 20 cmH₂O above PEEP, rate 28, inspiratory time 0.9 s and FiO₂ 1.0. His respiratory-system compliance is about 26 mL/cmH₂O and roughly 60% of each breath is dead space.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

On these settings the tidal volume is 428 mL (5.5 mL/kg), the PaCO₂ 34 mmHg and the P/F ratio 68. The volume is protective, but the driving pressure is 20 cmH₂O, higher than the range associated with survival [2], and the oxygenation puts him in the group PROSEVA studied: a P/F ratio below 150 on FiO₂ at or above 0.6, where prone positioning for at least 16 hours a day lowered 28-day mortality from 32.8% to 16.0% [3]. The case asks for SaO₂ above 88%, pH above 7.15 and PaCO₂ below 80 mmHg.

## The disease

The Berlin definition of ARDS requires onset within one week, bilateral opacities not explained by effusion, collapse or nodules, and respiratory failure not fully explained by heart failure or fluid overload. Severity is graded by PaO₂/FiO₂ on PEEP of at least 5 cmH₂O: mild 200–300, moderate 100–200 and severe 100 mmHg or less.

Injury to the epithelium and endothelium floods and collapses alveoli. Three consequences follow. The aerated lung is small: Gattinoni's "baby lung" has near-normal specific compliance, but its size, and therefore the respiratory-system compliance, is reduced. Blood flowing past flooded or collapsed units is shunted, so hypoxemia responds poorly to oxygen. And injured and over-distended units are ventilated but poorly perfused, so the dead-space fraction rises.

*From Chapter 36 (Acute Respiratory Distress Syndrome).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. "PC" is the inspiratory pressure above PEEP.*

## What happened

### Attempt A: a bigger breath for the stiff lung

The resident reasons that a compliance of 26 mL/cmH₂O means the lung needs more pressure, and raises the inspiratory pressure from 20 to 26 cmH₂O above PEEP. The tidal volume rose to 605 mL, 7.8 mL/kg, and the driving pressure to 26 cmH₂O. The PaCO₂ fell to 18.1 mmHg and the pH rose to 7.60.

Oxygenation did not improve: the P/F ratio was 61, worse than at the start, because the alkalosis moved the dissociation curve and the extra pressure did not recruit lung. The one change that matters most for survival, the driving pressure, went the wrong way [2]. Stiffness is the reason to accept a small breath, not to force a large one.

### Attempt B: lower the driving pressure, raise PEEP and the rate

The consultant sets PEEP 16 with an inspiratory pressure of 16 above it, keeping the total pressure near 32, and raises the rate to 30. The tidal volume fell to 376 mL (4.8 mL/kg) and the driving pressure to 16 cmH₂O. PaCO₂ rose to 42.6 mmHg with pH 7.24, which the strategy accepts. The P/F ratio rose from 68 to 78: better, and still refractory.

### Attempt C: prone

At the same settings, he is turned prone. The P/F ratio rose from 78 to 121 and the SaO₂ from 93.1% to 98.0%. Ventilation was almost unchanged: PaCO₂ 43.8 mmHg, tidal volume 376 mL, dead space 69% of each breath. Prone positioning redistributed perfusion and ventilation rather than changing the amount of gas moved, which is why it improves oxygenation without improving CO₂ clearance.

### Attempt D: weaning both pressures because the oxygen looks better

The night team sees a P/F ratio of 121 and weans PEEP from 16 to 14, the inspiratory pressure from 16 to 14, and FiO₂ from 1.0 to 0.90, all at once. The tidal volume fell to 313 mL (4.0 mL/kg), the dead-space fraction rose to 83% of each breath, and the PaCO₂ rose to 67.9 mmHg with a pH of 7.06. The P/F ratio did not improve (120).

This is the most instructive run in the case. Each individual change was small; together they cut alveolar ventilation enough to breach the pH criterion. A tidal volume that is too small is not safer, because the dead space is fixed and the alveolar share of each breath falls faster than the breath itself.

### Attempt E: more rate instead of more pressure

The team restores PEEP 16 and the inspiratory pressure of 16, keeps him prone, and raises the rate to 35 with an inspiratory time of 0.8 s. PaCO₂ was 47.6 mmHg and pH 7.20, with a P/F ratio of 123. The shorter breath lowered the tidal volume to 348 mL and raised the dead-space fraction to 75%, so most of the extra rate was spent on dead space. The pH ended at the lower edge of the target.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at As found: PC 20/PEEP 10, FiO₂ 1.00, rate 28 and at Attempt E: PC 16/PEEP 16, FiO₂ 1.00, rate 35, prone: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run. VT/PBW uses a predicted body weight of 77.8 kg.

| Run | Setting | Position | VT (mL) | VT/PBW (mL/kg) | PaCO₂ (mmHg) | pH | P/F | SaO₂ (%) | Dead space (% of VT) |
|---|---|---|---|---|---|---|---|---|---|
| As found | PEEP 10 / PC 20, rate 28, FiO₂ 1.0 | Supine | 428 | 5.5 | 34.2 | 7.33 | 68 | 92.4 | 59 |
| A | PEEP 10 / PC 26, rate 28, FiO₂ 1.0 | Supine | 605 | 7.8 | 18.1 | 7.60 | 61 | 95.4 | 42 |
| B | PEEP 16 / PC 16, rate 30, FiO₂ 1.0 | Supine | 376 | 4.8 | 42.6 | 7.24 | 78 | 93.1 | 68 |
| C | PEEP 16 / PC 16, rate 30, FiO₂ 1.0 | Prone | 376 | 4.8 | 43.8 | 7.23 | 121 | 98.0 | 69 |
| D | PEEP 14 / PC 14, rate 30, FiO₂ 0.90 | Prone | 313 | 4.0 | 67.9 | 7.06 | 120 | 94.5 | 83 |
| E | PEEP 16 / PC 16, rate 35, FiO₂ 1.0 | Prone | 348 | 4.5 | 47.6 | 7.20 | 123 | 97.8 | 75 |


Attempt D failed the case's pH criterion; every other run passed. Attempt A passed every criterion while delivering 7.8 mL/kg at a driving pressure of 26 cmH₂O, which is the harm the criteria cannot see.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. As found = PC 20/PEEP 10, FiO₂ 1.00, rate 28; A = PC 26/PEEP 10, FiO₂ 1.00, rate 28; B = PC 16/PEEP 16, FiO₂ 1.00, rate 30; C = PC 16/PEEP 16, FiO₂ 1.00, rate 30, prone; D = PC 14/PEEP 14, FiO₂ 0.90, rate 30, prone; E = PC 16/PEEP 16, FiO₂ 1.00, rate 35, prone. VentiVerse simulation output.*

## How this compares with real patients

The size of the prone response in this patient, a P/F ratio rising from 78 to 121, is in the range reported in PROSEVA, where the PaO₂/FiO₂ ratio rose substantially within hours of proning while PaCO₂ changed little [3]. The dead-space fraction of 0.6 to 0.8 across the runs is the range Nuckton et al. measured in early ARDS, where a higher dead-space fraction predicted death [4]. The low-tidal-volume behavior follows the ARDS Network trial: a protective volume costs CO₂ clearance, and the pH is allowed to fall to about 7.15 [5]. Chapter 36 gives the full calibration of the severe ARDS preset.

## Ventilation strategy: key takeaways

- A stiff lung is a reason for a small breath, not a large one. Watch the driving pressure [2].
- Prone positioning changes oxygenation, not ventilation. Expect the PaCO₂ to stay where it was [3].
- Do not wean PEEP, pressure and oxygen together. Change one and look.
- Below about 4.5 mL/kg the dead-space fraction rises steeply and the pH falls fast.
- Rate buys little CO₂ clearance when 70% of each breath is dead space.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. Ventilator-induced lung injury, recruitment over hours, the course of the sepsis, and the complications of proning are not modeled, so the reason to reject attempt A comes from the published trials rather than from the run.

## References

1. Papazian L, Forel J, Gacouin A, et al. Neuromuscular blockers in early acute respiratory distress syndrome. *New England Journal of Medicine*. 2010;363(12):1107–1116. doi:10.1056/NEJMoa1005372
2. Amato MBP, Meade MO, Slutsky AS, et al. Driving pressure and survival in the acute respiratory distress syndrome. N Engl J Med. 2015;372(8):747–755.
3. Guérin C, Reignier J, Richard J, et al. Prone positioning in severe acute respiratory distress syndrome. N Engl J Med. 2013;368(23):2159–2168.
4. Nuckton TJ, Alonso JA, Kallet RH, et al. Pulmonary dead-space fraction as a risk factor for death in the acute respiratory distress syndrome. N Engl J Med. 2002;346(17):1281–1286.
5. ARDS Network. Ventilation with lower tidal volumes as compared with traditional tidal volumes for acute lung injury and the acute respiratory distress syndrome. N Engl J Med. 2000;342(18):1301–1308.
