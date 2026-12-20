# CPAP in Chronic Bronchitis: Offsetting Intrinsic PEEP Without Ventilating

### 63-year-old, 78 kg male

## The patient

The same 63-year-old man with chronic bronchitis traps 3.1 cmH₂O of pressure at the end of every expiration. Before any air can enter, his inspiratory muscles must first generate that much pressure simply to bring the alveolar pressure down to atmospheric. CPAP is the way to hand that threshold load to the machine. What it does not do is ventilate.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting used in this case, in order. Each was run for 2 hours awake on room air.*

## What happened

### No device

Intrinsic PEEP is 3.1 cmH₂O, effort 28% of capacity, rate 19/min, tidal volume 344 mL, PaCO₂ 57.8 mmHg and SaO₂ 83.3%.

### CPAP 5

At 5 cmH₂O, just above the trapped pressure, the picture barely changes: effort 28%, tidal volume 347 mL, PaCO₂ 57.6 mmHg, SaO₂ 82.8%. The threshold load is offset, but at a rate of 19/min this patient's threshold load was a modest part of his total work, and CPAP adds no inspiratory assistance: the pressure is the same throughout the breath, so nothing pushes gas in.

### CPAP 8

At 8 cmH₂O the effect on trapping is clear: intrinsic PEEP falls from 3.1 to 2.1 cmH₂O, effort falls from 28% to 26% of capacity and the tidal volume rises slightly to 352 mL. PaCO₂ falls by about a mmHg, to 56.6 mmHg, and the saturation is unchanged at 83.5%. Oxygenation does not improve because this patient's hypoxemia comes from low ventilation–perfusion ratios in bronchitic airways, not from collapsed alveoli that pressure could reopen.

### What CPAP is and is not

CPAP in obstructive disease treats the threshold load. If a patient is tiring because of trapping, that unloading is worth having, and it is the reason EPAP is set at or just above the measured intrinsic PEEP in bilevel ventilation. But if the problem is the CO₂, the breath has to be made bigger, which needs a difference between inspiratory and expiratory pressure. The next example in this group, nocturnal bilevel support, is what does that.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor with no device and on CPAP 8: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: no device | 83.3 | 53 | 57.8 | 7.36 | 19 | 344 | 28 | 0 |
| A: CPAP 5 | 82.8 | 53 | 57.6 | 7.36 | 19 | 347 | 28 | 0 |
| Final: CPAP 8 | 83.5 | 53 | 56.6 | 7.37 | 19 | 352 | 26 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The mechanism is the one Smith and Marini measured: applied PEEP up to about 85% of intrinsic PEEP reduces the inspiratory threshold load without raising lung volume, while higher levels begin to add to it [1]. Petrof and colleagues showed the same unloading during spontaneous breathing in COPD, with reduced diaphragmatic work [2]. The limit of CPAP alone is also documented: in hypercapnic exacerbations, bilevel ventilation reduces intubation and mortality where CPAP alone does not reliably correct the acidosis [3]. The modest effect of CPAP 5 in this run is consistent with a stable patient whose trapping is 3 cmH₂O, not with a tiring patient in exacerbation, where the threshold load is a far larger share of the work.

## Ventilation strategy: key takeaways

- **Set EPAP from the measured intrinsic PEEP.** Here 8 cmH₂O against a trapped 3.1 cmH₂O cut effort from 28% to 26% of capacity.
- **CPAP does not ventilate.** PaCO₂ moved 1.2 mmHg across a 3 cmH₂O rise in pressure.
- **CPAP does not fix bronchitic hypoxemia.** There is no recruitable collapse to open; saturation stayed at 83.5%.
- **Benefit tracks the size of the threshold load.** In a stable patient trapping 3 cmH₂O there is little to gain; in a tachypneic exacerbation there is a great deal.
- **If the CO₂ is the problem, use a pressure difference.** Pressure support, not CPAP, makes the breath bigger.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake and stable. Mask leak and comfort are not modeled, and the runs last 2 hours, so they cannot show the fatigue that makes unloading valuable over a longer period.

## References

1. Smith TC, Marini JJ. Impact of PEEP on lung mechanics and work of breathing in severe airflow obstruction. *J Appl Physiol*. 1988;65(4):1488–1499. doi:10.1152/jappl.1988.65.4.1488
2. Petrof BJ, Legaré M, Goldberg P, Milic-Emili J, Gottfried SB. Continuous positive airway pressure reduces work of breathing and dyspnea during weaning from mechanical ventilation in severe chronic obstructive pulmonary disease. *Am Rev Respir Dis*. 1990;141(2):281–289. doi:10.1164/ajrccm/141.2.281
3. Brochard L, Mancebo J, Wysocki M, et al. Noninvasive ventilation for acute exacerbations of chronic obstructive pulmonary disease. *N Engl J Med*. 1995;333(13):817–822. doi:10.1056/NEJM199509283331301
