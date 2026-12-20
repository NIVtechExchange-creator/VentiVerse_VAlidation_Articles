# Low-Flow Oxygen in Chronic Bronchitis: What Rises and What Does Not

### 63-year-old, 78 kg male

## The patient

A 63-year-old man with chronic bronchitis has a chronically raised PaCO₂ with a bicarbonate of 32 mEq/L, and is cyanosed rather than breathless: the "blue bloater" pattern. His hypoxemia comes from lung units that are ventilated poorly relative to their blood flow, not from a shunt, so a small amount of oxygen should fix the saturation. The question is what it does to his CO₂.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting used in this case, in order. Each was run for 2 hours while awake.*

## What happened

### Room air

PaO₂ is 53 mmHg and SaO₂ 83.3%, with the whole run spent below 90%. He is not breathing fast: 19/min on a tidal volume of 344 mL, a minute ventilation of 6.6 L/min, using only 28% of his available inspiratory pressure. PaCO₂ is 57.7 mmHg with a pH of 7.36, which is compensated. Low ventilation-to-perfusion units, not a shunt, cause this hypoxemia, and the dead-space fraction of 56% explains the raised CO₂ at a normal minute ventilation.

### Nasal oxygen 1 L/min

A single litre corrects most of the problem: PaO₂ rises from 53 to 72 mmHg and SaO₂ from 83.3 to 91.8%, with no part of the run below 90%. That response is the signature of low ventilation–perfusion ratios rather than shunt: raising the inspired oxygen slightly raises the alveolar oxygen in the poorly ventilated units, and their blood leaves fully saturated. PaCO₂ rises slightly, from 57.7 to 59.2 mmHg.

### Nasal oxygen 2 L/min

The saturation climbs further, to 95.1% at a PaO₂ of 87 mmHg, and PaCO₂ rises to 60.0 mmHg, 2.3 mmHg above room air. His rate and tidal volume barely change (19/min, 336 mL), so the rise is not from him breathing less: it is the release of hypoxic vasoconstriction in the poorly ventilated units, which sends more blood to them and wastes more of each breath, plus the Haldane effect as saturated hemoglobin holds less CO₂. Saturation above 92% buys nothing and costs CO₂, which is why the target is 88–92%.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on 2 L/min: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The rise in PaCO₂ here is 2.3 mmHg, smaller than the 20–25 mmHg reported when patients in acute exacerbation are given high-concentration oxygen. Two things differ: the dose is 2 L/min rather than an unregulated mask, and this patient is stable rather than exacerbating, so his drive and his dead-space fraction are not those of acute failure. The mechanism shown is the same one, at a scale that corresponds to the dose.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 83.3 | 53 | 57.7 | 7.36 | 19 | 344 | 28 | 0 |
| A: nasal oxygen 1 L/min | 91.8 | 72 | 59.2 | 7.35 | 19 | 335 | 27 | 0 |
| Final: nasal oxygen 2 L/min | 95.1 | 87 | 60.0 | 7.34 | 19 | 336 | 27 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

That oxygen-induced hypercapnia is mostly a ventilation–perfusion effect rather than a loss of respiratory drive is a measured finding: Aubier and colleagues gave 100% oxygen to patients in acute exacerbation and found that minute ventilation fell only transiently while PaCO₂ continued to rise, with the increase explained by worsened dead space and the Haldane effect [1,2]. The clinical consequence was shown in a randomized trial of prehospital oxygen in exacerbations, where titrated oxygen aimed at 88–92% reduced mortality compared with high-flow oxygen [3]. The responsiveness of this patient's saturation to 1 L/min is itself diagnostic: hypoxemia from low ventilation–perfusion ratios corrects with small doses, whereas shunt does not.

## Ventilation strategy: key takeaways

- **Titrate to 88–92%, and stop there.** The first litre corrected the saturation; the second added 3.3 points of saturation and 0.8 mmHg of CO₂.
- **A large response to a small dose means low V/Q, not shunt.** It also means a mask is unnecessary.
- **The CO₂ rise is not the patient breathing less.** Rate and tidal volume were unchanged; the dead-space fraction and the Haldane effect did the work.
- **Oxygen does not treat hypercapnia.** If the CO₂ or the acidosis is the problem, the answer is ventilation, not a higher flow.
- **Record the bicarbonate before giving oxygen.** It identifies the chronic retainer in whom the target is 88–92% rather than 94–98%.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake and stable rather than exacerbating. Oxygen is modeled as a change in inspired fraction with release of hypoxic vasoconstriction and the Haldane effect; the model does not represent absorption atelectasis.

## References

1. Aubier M, Murciano D, Milic-Emili J, et al. Effects of the administration of O₂ on ventilation and blood gases in patients with chronic obstructive pulmonary disease during acute respiratory failure. *Am Rev Respir Dis*. 1980;122(5):747–754. doi:10.1164/arrd.1980.122.5.747
2. Robinson TD, Freiberg DB, Regnis JA, Young IH. The role of hypoventilation and ventilation–perfusion redistribution in oxygen-induced hypercapnia during acute exacerbations of chronic obstructive pulmonary disease. *Am J Respir Crit Care Med*. 2000;161(5):1524–1529. doi:10.1164/ajrccm.161.5.9904119
3. Austin MA, Wills KE, Blizzard L, Walters EH, Wood-Baker R. Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting: randomised controlled trial. *BMJ*. 2010;341:c5462. doi:10.1136/bmj.c5462
