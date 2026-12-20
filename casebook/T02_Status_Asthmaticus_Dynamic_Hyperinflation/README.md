# The Dynamic Hyperinflation Trap in Status Asthmaticus

### 28-year-old, 62 kg female

## The patient

A 28-year-old teacher with severe persistent asthma is intubated after 48 hours of worsening bronchospasm that did not respond to repeated salbutamol, oral prednisolone, intravenous magnesium and heliox. She arrives in the intensive care unit sedated, on pressure control, with the settings entered at intubation. They look reasonable. Over the next few hours they nearly kill her, and the ventilator display that matters is not the one most people watch.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Acute severe asthma is usually reversible with medical therapy, and only a small group needs invasive ventilation. That group is at high risk: hypotension, barotrauma and arrhythmia occur in ventilated patients, and complications are predicted by the end-inspiratory lung volume above functional residual capacity. Darioli and Perret introduced controlled hypoventilation in 1984, ventilating with low minute ventilation and accepting hypercapnia.

Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle; edema and mucus respond more slowly. Rate, tidal volume, inspiratory flow, external PEEP and bronchodilators each change hyperinflation differently.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Found: pressure control 44 above PEEP 0, rate 20, Ti 0.8 s

At a rate of 20/min with an inspiratory time of 0.8 s, expiration lasts 2.2 s. Measured airway resistance is 30 cmH₂O/L/s, which with this patient's compliance gives a time constant close to 1 s, so the lung needs about 3 s to empty and does not get it. Trapped gas raises end-expiratory alveolar pressure to 5.0 cmH₂O, and because each breath now starts from that higher pressure the set pressure delivers only 547 mL. Dead space takes 85% of every breath, so 10.9 L/min of ventilation produces only 1.6 L/min of alveolar ventilation and PaCO₂ settles at 78.6 mmHg with a pH of 7.07. Cardiac output falls to 4.0 L/min as the trapped volume compresses the circulation.

The instinct at this point is to raise the rate. That shortens expiration further and traps more gas.

### Attempt A: rate 16, Ti 1.0 s

Expiration now lasts 2.75 s. Trapped pressure falls to 4.3 cmH₂O, the same set pressure delivers 639 mL instead of 547 mL, and the dead-space fraction falls to 75%. Minute ventilation is slightly lower than before, at 10.2 L/min, yet PaCO₂ falls from 79 to 58.8 mmHg and the pH rises to 7.19. Fewer, larger breaths clear more CO₂ than more, smaller ones.

### Attempt B: the drugs

Nebulized salbutamol and ipratropium with intravenous magnesium. Airway resistance falls from 30 to 13 cmH₂O/L/s. The unchanged pressure of 44 cmH₂O now delivers 845 mL, which is 15 mL per kg of predicted body weight, and PaCO₂ falls to 28.7 mmHg with a pH of 7.49. The patient has gone from dangerous hypercapnia to dangerous alkalosis without anyone touching the ventilator. In pressure control the tidal volume follows the mechanics, so as the bronchospasm resolves the pressure must come down.

### Final: pressure control 34, FiO₂ 0.50

The volume returns to 653 mL, trapped pressure falls to 2.6 cmH₂O, peak pressure falls from 47 to 37 cmH₂O and PaCO₂ settles at 52.1 mmHg with a pH of 7.24. That is the maintenance setting: a tolerated hypercapnia with a lung that empties.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on the settings as found and on the maintenance settings: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers in Figure 3.** Two values stand out. The peak pressure of 47 cmH₂O is alarming in isolation, but in severe asthma most of it is spent driving gas through the airways; the pressure that reaches the alveoli is far lower, which is why the peak is the wrong number to judge the lung by. The PaO₂ of 206 mmHg on FiO₂ 0.60 is high because asthma is a ventilation problem rather than a shunt: oxygenation is usually easy, and the FiO₂ can be reduced early. The number that signals danger is the one on the auto-PEEP display, 5.0 cmH₂O, together with an expiratory flow that never returns to zero.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. The patient is sedated throughout, so every breath is a machine breath. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: PC 44/0, rate 20, Ti 0.8 s | 99.1 | 206 | 78.6 | 7.07 | 20 | 547 | 0 | 100 |
| A: rate 16, Ti 1.0 s | 99.6 | 233 | 58.8 | 7.19 | 16 | 639 | 0 | 100 |
| B: bronchodilators given | 99.9 | 291 | 28.7 | 7.49 | 16 | 845 | 0 | 100 |
| Final: PC 34, FiO₂ 0.50 | 99.5 | 203 | 52.1 | 7.24 | 16 | 653 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = pressure control 44 at a rate of 20, A = rate 16 with Ti 1.0 s, B = bronchodilators added, Final = pressure control 34 with FiO₂ 0.50. VentiVerse simulation output.*

## How this compares with real patients

Tuxen and Lane measured the determinants of hyperinflation directly in ventilated asthma: trapped volume depends on minute ventilation and expiratory time, and reducing the rate reduces it [1]. In their patients dead-space fraction reached 0.8, close to the 85% the model gives on the settings as found. Leatherman and colleagues reported that hyperinflation can be lowered without raising PaCO₂ to harmful levels when the rate is cut and hypercapnia is accepted [2]; this run shows the same direction, with PaCO₂ falling as the rate falls. Permissive hypercapnia in severe asthma, first reported by Darioli and Perret, carries a far lower mortality than the barotrauma caused by trying to normalize the PaCO₂ [3].

## Ventilation strategy: key takeaways

- **The rate is the lever, not the pressure.** Cutting the rate from 20 to 16 lengthened expiration by 0.55 s, and PaCO₂ fell by 20 mmHg on less minute ventilation.
- **Never raise the rate for hypercapnia in severe asthma.** More breaths means less time to empty and more trapped gas.
- **Judge the lung by auto-PEEP and plateau pressure, not by the peak.** Here the peak was 47 cmH₂O while the problem was 5.0 cmH₂O of trapped pressure.
- **Treat the airways, then come back to the ventilator.** Bronchodilators cut resistance by more than half, after which the unchanged pressure delivered 15 mL/kg and the pH rose to 7.49.
- **Accept the CO₂.** A PaCO₂ near 52 mmHg with a pH of 7.24 is a safer end point than a normal gas bought with hyperinflation.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The drugs reach full effect within minutes in the model, whereas clinically the response takes longer and is often incomplete. Sedation is complete throughout, so patient triggering, breath stacking and the effect of agitation are not represented, and there is no circuit leak or mucus plugging.

## References

1. Tuxen DV, Lane S. The effects of ventilatory pattern on hyperinflation, airway pressures, and circulation in mechanical ventilation of patients with severe air-flow obstruction. *Am Rev Respir Dis*. 1987;136(4):872–879. doi:10.1164/ajrccm/136.4.872
2. Leatherman JW, McArthur C, Shapiro RS. Effect of prolongation of expiratory time on dynamic hyperinflation in mechanically ventilated patients with severe asthma. *Crit Care Med*. 2004;32(7):1542–1545. doi:10.1097/01.ccm.0000130993.43076.20
3. Darioli R, Perret C. Mechanical controlled hypoventilation in status asthmaticus. *Am Rev Respir Dis*. 1984;129(3):385–387. doi:10.1164/arrd.1984.129.3.385
