# How CPAP Unloads a Trapped Infant Lung in RSV Bronchiolitis

### 6-week-old, 4.3 kg infant

## The patient

A 6-week-old infant weighing 4.3 kg has severe RSV bronchiolitis. The small airways are plugged with sloughed epithelium and mucus, the chest wall is floppy, and the infant is breathing at over 60 breaths a minute with head bobbing and subcostal recession. The problem is not stiff lungs; it is that there is not enough time to breathe out.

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

### Room air

PaCO₂ 75.7 mmHg, pH 7.09, saturation 68.1% with the entire run below 90%. The rate is 62/min, the tidal volume 26 mL, which is 6 mL per kg, and 76% of it is dead space, so the alveoli receive very little of a minute ventilation of 1.6 L/min. Intrinsic PEEP has reached 10.6 cmH₂O: at this rate each expiration is cut short, air stacks up, and the infant must generate that entire pressure with its own diaphragm before any gas enters. That is why the effort is 59% of capacity. An infant cannot sustain this for long, and exhaustion, not hypoxemia, is what intubates these babies.

### FiO₂ 0.30

Oxygen corrects the saturation, to 95.2% with a PaO₂ of 112 mmHg and no time below 90%, and does almost nothing else. PaCO₂ is 74.0 mmHg, intrinsic PEEP 8.9 cmH₂O and the effort 51% of capacity. The baby still looks terrible, which is correct: the mechanical problem is untouched.

### Nasal CPAP 4 and 7

Applied pressure at the airway opening replaces part of the pressure the infant was generating itself. Intrinsic PEEP falls from 8.9 to 6.4 cmH₂O at CPAP 4, and to 3.0 cmH₂O at CPAP 7. The effort falls from 51% to 45% and then 38% of capacity, and because the dead-space fraction falls with it, from 72% to 68%, PaCO₂ falls from 74.0 to 58.3 mmHg with no increase in the tidal volume worth noting. The treatment did not make the breath bigger; it made the breath cheaper and less wasteful, which in this disease is the whole point. The clinical signs follow the effort column, not the saturation column.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on nasal CPAP 7: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** An intrinsic PEEP of 10.6 cmH₂O on room air, with a tidal volume of 26 mL and a rate of 62/min, is a severe presentation: trapping of this degree, with 76% dead space and a pH of 7.09, describes an infant who would be in a high-dependency bed and under consideration for intubation. It is deliberately severe so that the mechanical effect of CPAP is visible. The rate is set by the model's drive rather than titrated by a clinician, so it stays high on CPAP; in a real infant the rate usually falls as the work comes down.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Intrinsic PEEP is the trapped pressure the infant must overcome before gas can enter; effort is the fraction of its maximum inspiratory capacity used on each breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air, no device | 68.1 | 52 | 75.7 | 7.09 | 62 | 26 | 59 | 0 |
| A: FiO₂ 0.30 | 95.2 | 112 | 74.0 | 7.10 | 50 | 27 | 51 | 0 |
| B: nasal CPAP 4 | 96.7 | 119 | 66.1 | 7.15 | 54 | 28 | 45 | 0 |
| Final: nasal CPAP 7 | 97.7 | 126 | 58.3 | 7.20 | 53 | 29 | 38 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The mechanical measurements in bronchiolitis support each step here. Essouri and colleagues measured oesophageal pressure in infants with severe bronchiolitis and found intrinsic PEEP of about 6 cmH₂O, which nasal CPAP at 7 cmH₂O largely abolished, with a fall of roughly half in the pressure–time product, the standard index of inspiratory work [1]. Cambonie and colleagues found the same unloading, with a fall in PaCO₂ and in clinical severity scores within 2 hours of starting nasal CPAP [2]. Randomized data are more modest: CPAP reduces the work of breathing and the CO₂ reliably, and its effect on intubation rate is less certain, in part because intubation rates are low [3]. The clinical rule that follows is to watch the work of breathing rather than the oximeter, because oxygen fixes the oximeter and nothing else.

## Ventilation strategy: key takeaways

- **The problem is expiratory time, not stiff lungs.** Intrinsic PEEP was 10.6 cmH₂O before any device.
- **Oxygen corrects the saturation and not the infant.** PaCO₂ fell 1.7 mmHg and the effort barely changed.
- **CPAP replaces the pressure the baby was generating.** Effort fell from 59% to 38% of capacity at CPAP 7.
- **Expect 5–7 cmH₂O.** That is the published effective range, and it matches where trapping fell here.
- **Watch recession, rate and the CO₂.** Exhaustion, not hypoxemia, is what leads to intubation in bronchiolitis.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. Secretion plugging, suctioning and the lobar variation of bronchiolitis are not modeled, the respiratory rate is generated by the model's drive rather than observed clinically, and nasal prong leak and feeding are not represented.

## References

1. Essouri S, Durand P, Chevret L, et al. Optimal level of nasal continuous positive airway pressure in severe viral bronchiolitis. *Intensive Care Med*. 2011;37(12):2002–2007. doi:10.1007/s00134-011-2372-4
2. Cambonie G, Milési C, Jaber S, et al. Nasal continuous positive airway pressure decreases respiratory muscles overload in young infants with severe acute viral bronchiolitis. *Intensive Care Med*. 2008;34(10):1865–1872. doi:10.1007/s00134-008-1201-x
3. Milési C, Matecki S, Jaber S, et al. 6 cmH2O continuous positive airway pressure versus conventional oxygen therapy in severe viral bronchiolitis: a randomized trial. *Pediatr Pulmonol*. 2013;48(1):45–51. doi:10.1002/ppul.22533
