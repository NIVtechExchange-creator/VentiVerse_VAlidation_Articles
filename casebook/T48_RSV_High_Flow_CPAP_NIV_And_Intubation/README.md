# RSV Bronchiolitis: High Flow, CPAP, Bilevel and Intubation

### 6-week-old, 4.3 kg infant

## The patient

A 6-week-old weighing 4.3 kg has respiratory syncytial virus bronchiolitis. On 30% oxygen the CO₂ is rising. Bronchiolitis obstructs the smallest airways with sloughed epithelium and mucus, and in an infant whose airways are narrow to begin with, that obstruction traps gas: the infant breathes fast, cannot empty, and ends each breath above functional residual capacity. Five levels of support are compared.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

RSV is the main cause of bronchiolitis, the commonest reason for hospital admission in infancy. Most infants need only supportive care, but those under 3 months, those born preterm and those with heart or lung disease can develop respiratory failure.

The virus infects the bronchiolar epithelium. Necrotic cells, mucus, edema and inflammatory cells narrow the small airways, which in a young infant are already a few hundred micrometers wide. Expiratory flow is limited, the lung cannot empty before the next breath, and gas is trapped. Some airways close completely and the lung beyond them collapses, so obstruction and atelectasis coexist. Intrinsic PEEP is a threshold load: the infant must lower alveolar pressure by that amount before any air flows in.

*From Chapter 46 (RSV Bronchiolitis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Oxygen 30% alone

PaCO₂ 73.5 mmHg at a pH of 7.10, with the saturation at 95.3% and PaO₂ 113 mmHg: the oxygen is doing its job and the ventilation is failing. The infant breathes 50 times a minute with a tidal volume of 27.4 mL, which is 6.4 mL/kg, and 71% of each breath is dead space. Trapped pressure is 9.0 cmH₂O, and that is the number that explains the rest: before any gas can enter, the infant must generate 9.0 cmH₂O simply to overcome what is left in his chest.

### High flow 10 L/min

PaCO₂ falls modestly, from 73.5 to 70.7 mmHg, and the trapped pressure from 9.0 to 8.5 cmH₂O, with the effort falling from 51% to 49% of capacity. Ten litres a minute in a 4.3 kg infant is about 2.3 L/kg/min, which generates a small pharyngeal pressure and washes out the nasopharyngeal dead space. It is a real effect and a small one.

### CPAP 7

The largest single improvement in the case: PaCO₂ falls from 70.7 to 58.5 mmHg, trapped pressure from 8.5 to 3.0 cmH₂O and the effort from 49% to 38% of capacity, with the saturation at 97.7%.

Seven cmH₂O applied at the nose splints the floppy small airways open during expiration, so the lung empties further between breaths, and it offsets the trapped pressure the infant was spending effort against. The tidal volume barely changes, 28.8 mL against 27.2: the gain is in emptying, not in filling.

### Bilevel 14 over 6 with a backup of 30

PaCO₂ 56.9 mmHg, barely different from CPAP alone, with the effort at 36% of capacity. Adding a pressure difference on top of an expiratory pressure that has already unloaded the trapping adds little in this infant, because his problem was expiratory, not inspiratory.

### Intubated, PC 14 above PEEP 5 on 40% oxygen

PaCO₂ 59.9 mmHg, worse than CPAP 7, with a tidal volume of 28.5 mL and trapped pressure of 10.0 cmH₂O at a rate of 53 a minute. Intubation does not in itself solve gas trapping: a narrow tube and a short expiratory time in a tachypneic infant can trap as much gas as the disease did. Where intubation helps is in apnoea, exhaustion and airway protection; where it does not help is in the CO₂ of a well-supported infant on CPAP.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on oxygen alone and after intubation: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The saturation is above 95% on every run while PaCO₂ ranges from 59 to 73 mmHg. Oxygenation and ventilation are separate problems here, and the oximeter reports only the first. A bronchiolitic infant with a normal saturation on oxygen can be in severe respiratory acidosis, which is why the decision to escalate rests on the work of breathing and the CO₂ rather than on the saturation.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: oxygen 30% | 95.3 | 113 | 73.5 | 7.10 | 50 | 27 | 51 | 0 |
| A: high flow 10 L/min | 95.9 | 115 | 70.7 | 7.12 | 52 | 27 | 49 | 0 |
| B: CPAP 7 | 97.7 | 126 | 58.5 | 7.20 | 53 | 29 | 38 | 0 |
| C: bilevel 14/6, backup 30 | 97.9 | 127 | 56.9 | 7.21 | 52 | 29 | 36 | 0 |
| Final: intubated, PC 14 above PEEP 5 | 99.2 | 180 | 59.9 | 7.19 | 53 | 28 | 39 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The trial evidence follows the same ordering. Franklin and colleagues showed that high-flow therapy reduced treatment failure compared with standard oxygen in infants on the ward, a modest benefit in the direction seen here [1]. Milési and colleagues then compared CPAP 7 with high flow as first-line support in intensive care and found CPAP superior, which is the step change this case reproduces [2]. Physiological studies explain it: Essouri and colleagues measured a fall in the pressure–time product and in intrinsic PEEP with nasal CPAP in bronchiolitis [3]. Intubation is reserved for apnoea, exhaustion and failure of noninvasive support.

## Ventilation strategy: key takeaways

- **The problem is expiratory.** Trapped pressure was 9.0 cmH₂O on oxygen alone.
- **CPAP is the single most effective step.** PaCO₂ fell 12.2 mmHg and the effort from 49% to 38%.
- **High flow helps a little.** About 2.3 L/kg/min lowered PaCO₂ by 2.8 mmHg.
- **Adding a pressure difference adds little.** Bilevel gave 56.9 against CPAP's 58.5 mmHg.
- **Intubate for apnoea and exhaustion, not for the CO₂.** The intubated run trapped 10.0 cmH₂O and ventilated worse than CPAP.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. Apnoea, which is the commonest reason a 6-week-old with this illness is intubated, is not modeled, nor are secretions, feeding, dehydration or the natural resolution of the illness over days. The intubated run uses one combination of tube size, rate and inspiratory time; a longer expiratory time would change its result.

## References

1. Franklin D, Babl FE, Schlapbach LJ, et al. A randomized trial of high-flow oxygen therapy in infants with bronchiolitis. *N Engl J Med*. 2018;378(12):1121–1131. doi:10.1056/NEJMoa1714855
2. Milési C, Essouri S, Pouyau R, et al. High flow nasal cannula (HFNC) versus nasal continuous positive airway pressure (nCPAP) for the initial respiratory management of acute viral bronchiolitis in young infants: a multicenter randomized controlled trial (TRAMONTANE study). *Intensive Care Med*. 2017;43(2):209–216. doi:10.1007/s00134-016-4617-8
3. Essouri S, Durand P, Chevret L, et al. Optimal level of nasal continuous positive airway pressure in severe viral bronchiolitis. *Intensive Care Med*. 2011;37(12):2002–2007. doi:10.1007/s00134-011-2372-4
