# Bronchodilators in Chronic Bronchitis: Relief of Load, Not of CO₂

### 63-year-old, 78 kg male

## The patient

The same 63-year-old man with chronic bronchitis and chronic hypercapnia is given nebulized bronchodilators. He feels better afterwards, as patients usually do. This example asks what actually changed, and whether the blood gas is part of it.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The two states compared, each run for 2 hours awake on room air.*

## What happened

### Before the drugs

Airway resistance is 16.0 cmH₂O/L/s. He breathes at 19/min with a tidal volume of 342 mL, trapping 3.1 cmH₂O of intrinsic PEEP, and spends 27% of his available inspiratory pressure on each breath. PaCO₂ is 57.6 mmHg, SaO₂ 83.4%.

### After salbutamol and ipratropium

Resistance falls by about 30%, from 16.0 to 11.3 cmH₂O/L/s, and that shows up where it should:

- **Work falls.** Effort drops from 27% to 21% of capacity: a quarter less pressure for each breath. This is what the patient feels.
- **Trapping falls.** Intrinsic PEEP goes from 3.1 to 2.7 cmH₂O, because the lung empties faster through wider airways.
- **Oxygenation improves a little.** SaO₂ rises from 83.4% to 87.6% and PaO₂ from 53 to 59 mmHg, as previously underventilated units take a larger share of each breath.
- **PaCO₂ barely moves.** It falls from 57.6 to 55.1 mmHg, 2.5 mmHg, and the pH goes from 7.36 to 7.38.

The reason the CO₂ stays put is in the other two columns. With breathing easier he takes faster, slightly smaller breaths, 23/min at 321 mL, so his dead-space fraction rises from 56% to 60%: the extra minute ventilation of 0.9 L/min is spent largely on dead space. Bronchodilators relieve the load; they do not change the ventilation the alveoli receive, and they do not change the dead space that chronic bronchitis has created.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor before and after the nebulizer: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The rise in respiratory rate after bronchodilators, from 19 to 23/min, is the model's controller choosing a cheaper pattern once resistance falls, and it is also what salbutamol's adrenergic effect does clinically. It is the reason the CO₂ does not fall: without it, the same drop in resistance would produce a larger tidal volume and a lower PaCO₂.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: before bronchodilators | 83.4 | 53 | 57.6 | 7.36 | 19 | 342 | 27 | 0 |
| Final: nebulized salbutamol and ipratropium | 87.6 | 59 | 55.1 | 7.38 | 23 | 321 | 21 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Bronchodilator responses in COPD are reported as improvements in symptoms, in trapped gas volume and in exercise capacity rather than as changes in resting blood gas. Trials of tiotropium and of long-acting beta-agonists show reduced residual volume and increased inspiratory capacity, which is the same deflation seen here as the fall in intrinsic PEEP, with little change in resting PaCO₂ [1,2]. The disconnection matters at the bedside: a patient who reports relief after a nebulizer has not necessarily improved his ventilation, and in an exacerbation the acidosis must be followed separately from the symptom.

## Ventilation strategy: key takeaways

- **Expect load relief, not CO₂ relief.** Effort fell by a quarter and PaCO₂ by 2.5 mmHg.
- **Watch intrinsic PEEP as the measure of effect.** It fell from 3.1 to 2.7 cmH₂O; clinically this is the rise in inspiratory capacity.
- **Faster breathing can cancel the benefit.** The rate rose by 4/min, raising dead-space fraction to 60%.
- **Do not wait for a nebulizer to correct an acidosis.** If the pH is low, noninvasive ventilation is the treatment that changes it.
- **Judge the response by symptoms, trapping and exercise.** The resting blood gas is the wrong endpoint.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The drug effect is modeled as a step reduction in airway resistance with no effect on secretions, inflammation or ventilation–perfusion matching beyond what follows from the resistance change, and no systemic effects such as tremor or tachyarrhythmia.

## References

1. O'Donnell DE, Flüge T, Gerken F, et al. Effects of tiotropium on lung hyperinflation, dyspnoea and exercise tolerance in COPD. *Eur Respir J*. 2004;23(6):832–840. doi:10.1183/09031936.04.00116004
2. Tashkin DP, Celli B, Senn S, et al. A 4-year trial of tiotropium in chronic obstructive pulmonary disease. *N Engl J Med*. 2008;359(15):1543–1554. doi:10.1056/NEJMoa0805800
