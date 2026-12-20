# Severe ARDS: Shunt, Dead Space and the Pressure Ceiling

### 58-year-old, 78 kg male (predicted body weight 70.6 kg)

## The patient

A 58-year-old man with sepsis-related ARDS is sedated, paralyzed and on 100% oxygen. His predicted body weight is 70.6 kg. Both problems of severe ARDS are present at once: blood passing through lung that is not ventilated at all, and ventilation delivered to lung that no longer has blood flow matched to it. This example shows what each setting can and cannot reach.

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

### Tidal volume 438 mL, rate 30, PEEP 13, FiO₂ 1.0

On pure oxygen the PaO₂ is 72 mmHg and the saturation 94.3%. A healthy lung on 100% oxygen reaches a PaO₂ above 500 mmHg; this one reaches 72, because the shunted blood never meets alveolar gas and no inspired concentration can oxygenate it. At the same time 58% of each breath is dead space, so a minute ventilation of 13.1 L/min at a rate of 30/min is needed to hold PaCO₂ at 31.9 mmHg. Peak pressure is 35 cmH₂O.

### PEEP 18

Raising PEEP by 5 cmH₂O adds 6.7 mmHg of PaO₂, from 72 to 79 mmHg, and 1.2 points of saturation. It also raises the peak pressure from 35 to 40 cmH₂O. PaCO₂ and dead-space fraction do not change. Part of the shunt is recruitable and part is not, and in this patient the recruitable part is small: this is the point at which proning, rather than more pressure, is the next step.

### Tidal volume 833 mL for comparison

Returning to a large breath shows the ceiling plainly. The peak pressure rises to 47 cmH₂O, and oxygenation gets **worse**, not better: PaO₂ 65 mmHg against 72 on the protective setting. The large breath overdistends the aerated lung and diverts blood toward the unventilated regions, worsening the shunt, while the low dead-space fraction of 30% drives PaCO₂ down to 19.1 mmHg and the pH up to 7.58. Every incentive on the ventilator screen points the wrong way: the CO₂ looks better and the lung is being destroyed.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on the protective setting and on the large-volume comparison: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** PaCO₂ of 31.9 mmHg at a rate of 30/min is lower than severe ARDS usually permits, and the pH of 7.58 on the large breath is an extreme alkalosis. The patient is paralyzed at a fixed rate in each run, with no titration to pH, and the model's dead-space fraction at large tidal volumes, 30%, is lower than the 0.6–0.7 measured in severe ARDS. The two findings the case rests on are unaffected by this: pure oxygen cannot overcome a large shunt, and a large breath raises the pressure while making oxygenation worse.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. The patient is paralyzed, so every breath is a machine breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: VT 438 mL, rate 30, PEEP 13, FiO₂ 1.0 | 94.3 | 72 | 31.9 | 7.36 | 30 | 438 | 0 | 100 |
| A: PEEP 18 | 95.5 | 79 | 32.0 | 7.36 | 30 | 438 | 0 | 100 |
| Check: VT 833 mL, rate 16, PEEP 13 | 95.9 | 65 | 19.1 | 7.58 | 16 | 833 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Two measured facts frame this case. Shunt fractions of 30–50% are usual in severe ARDS, and a shunt of that size caps the PaO₂ achievable on 100% oxygen in the way seen here [1]. Dead-space fraction is the other half: Nuckton and colleagues measured 0.58 ± 0.09 in moderate and about 0.63 in patients who died, and found it to be an independent predictor of mortality, which is why the minute ventilation required to hold a tolerable PaCO₂ is itself a marker of severity [2]. When oxygenation cannot be achieved within safe pressures, proning is the intervention with a mortality benefit in severe ARDS, improving oxygenation by redistributing ventilation toward the dorsal lung [3].

## Ventilation strategy: key takeaways

- **A ceiling on 100% oxygen means shunt.** PaO₂ reached 72 mmHg on pure oxygen; no inspired concentration fixes blood that bypasses ventilated alveoli.
- **Dead space sets the minute ventilation you need.** At 58% dead space, 13.1 L/min was required for a PaCO₂ of 32 mmHg.
- **PEEP has a small return in severe ARDS, at a pressure cost.** 5 cmH₂O of PEEP bought 6.7 mmHg of PaO₂ and 4.8 cmH₂O of peak pressure.
- **A larger breath can worsen oxygenation.** PaO₂ fell to 65 mmHg at a peak pressure of 47 cmH₂O.
- **When pressure runs out, change the position.** Proning, not more pressure, is the next step.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, fully paralyzed, with the rate fixed rather than titrated to pH. The model's dead-space fraction at large tidal volumes is lower than published measurements, recruitment is represented as a fraction of the shunt that pressure can reopen rather than as regional mechanics, and ventilator-induced injury is not modeled as an outcome.

## References

1. Dantzker DR, Brook CJ, Dehart P, Lynch JP, Weg JG. Ventilation–perfusion distributions in the adult respiratory distress syndrome. *Am Rev Respir Dis*. 1979;120(5):1039–1052. doi:10.1164/arrd.1979.120.5.1039
2. Nuckton TJ, Alonso JA, Kallet RH, et al. Pulmonary dead-space fraction as a risk factor for death in the acute respiratory distress syndrome. *N Engl J Med*. 2002;346(17):1281–1286. doi:10.1056/NEJMoa012835
3. Guérin C, Reignier J, Richard JC, et al. Prone positioning in severe acute respiratory distress syndrome. *N Engl J Med*. 2013;368(23):2159–2168. doi:10.1056/NEJMoa1214103
