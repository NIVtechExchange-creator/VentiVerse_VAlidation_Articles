# When to Start Nocturnal Ventilation in Duchenne Muscular Dystrophy

### 25-year-old, 45 kg male (160 cm)

## The patient

A 25-year-old man with Duchenne muscular dystrophy, wheelchair-dependent since the age of 11, reports morning headaches and daytime sleepiness. His vital capacity is low and his bicarbonate is 32 mEq/L, a chronic finding that says his CO₂ has been raised for some time. The question is not whether he needs ventilation but when, and for which part of the day.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined in this case, in the order it was used. The awake runs lasted 2 hours; the two sleep runs lasted 4 hours, of which the last 3 were asleep (N2 then REM). Pressures are in cmH₂O.*

## What happened

### Awake and unsupported

He is compensating, and the compensation is visible in the pattern rather than the gas: a rate of 19/min on a tidal volume of 215 mL, which is under 5 mL per kg, using 53% of the pressure his inspiratory muscles can still produce. PaCO₂ is 55.2 mmHg, and the pH is 7.38 because the kidney has already retained bicarbonate. Rapid shallow breathing keeps each breath inside his available strength at the cost of ventilating more dead space.

### Asleep, unsupported

Sleep removes the wakefulness drive and blunts the response to CO₂, and he has no reserve to put in its place. PaCO₂ rises to 59.6 mmHg, mean SaO₂ falls to 92.0% and 10% of the night is spent below 90%, almost all of it in REM, when the accessory muscles are inhibited and only the weakened diaphragm is left. The rate rises further to 23/min on 179 mL. This is the state that produces the morning headache, and it is invisible on any daytime test.

### Asleep on S/T 10 over 4, backup 12

The mask takes over the work: effort falls from 57% to 20% of capacity, tidal volume rises from 179 to 251 mL, the rate falls to 13/min and the backup supplies 42% of the breaths. Desaturation stops: no part of the night is spent below 90%, and SaO₂ averages 93.9%. PaCO₂ falls from 59.6 to 55.6 mmHg, which is better but not normal.

### Awake on the same settings

Applied to a patient who is awake and compensating, the same pressures capture him: machine breaths rise to 65%, his own effort falls to 14% of capacity and PaCO₂ settles at 52.1 mmHg. Nothing is harmed in 2 hours, but this is why the prescription at this stage of the disease is nocturnal: daytime use replaces work he can still do, and the muscle that is not used does not get stronger.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake, unsupported and on S/T 10 over 4: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The fall in PaCO₂ on nocturnal support, 60 to 56 mmHg, is smaller than the normalization reported in published series. Those series measure the daytime gas after weeks to months of nightly use, by which time the kidney has excreted the retained bicarbonate and the CO₂ setpoint has reset. This run is a single night: the bicarbonate is still 32 mEq/L, so the chemoreceptors still defend a high PaCO₂. What one night can show is the disappearance of nocturnal desaturation and the unloading of the muscles, and both are present.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake rows are means of the last 10 minutes; the two sleep rows are means of the sleeping part of the night. Effort is the pressure requested as a percentage of what the muscles can produce; machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake, unsupported | 94.2 | 78 | 55.2 | 7.38 | 19 | 215 | 53 | 0 |
| A: asleep, unsupported | 92.0 | 73 | 59.6 | 7.34 | 23 | 179 | 57 | 0 |
| B: asleep on S/T 10/4 | 93.9 | 78 | 55.6 | 7.37 | 13 | 251 | 20 | 42 |
| Check: awake on S/T 10/4 | 95.1 | 81 | 52.1 | 7.40 | 13 | 287 | 14 | 65 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The sequence in this case is the published natural history. Nocturnal hypoventilation in Duchenne muscular dystrophy appears in REM sleep first and precedes daytime hypercapnia, so sleep studies detect it before any daytime measurement does [1]. Ward and colleagues randomized patients with nocturnal hypoventilation but normal daytime CO₂ and found that untreated patients deteriorated, which established nocturnal ventilation as the treatment at this stage rather than later [2]. Long-term cohorts show survival into the fourth decade with nocturnal noninvasive ventilation extended to daytime use only when the daytime gas deteriorates [3]. The model's single-night PaCO₂ fall is smaller than the published daytime improvement for the reason given above: renal compensation has not yet had time to reverse.

## Ventilation strategy: key takeaways

- **Start with sleep, not with the daytime gas.** The awake PaCO₂ was 55 mmHg and the sleeping PaCO₂ 60 mmHg with 10% of the night below 90%.
- **A raised bicarbonate is the clue on a normal-looking gas.** It says the CO₂ has been high at night for weeks.
- **Judge the night by desaturation and effort, not only by PaCO₂.** One night of support abolished the desaturation and cut muscle effort by two-thirds while the PaCO₂ fell by only 4 mmHg.
- **Prescribe nocturnal use while the patient can compensate awake.** The same settings awake took over 65% of his breaths.
- **Low pressures are enough at the start.** S/T 10 over 4 with a backup of 12 was sufficient; the pressure is raised as compliance and strength fall, not at the outset.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Each run is a single night or a single 2-hour period, so no renal compensation or long-term resetting of the CO₂ setpoint occurs. There is no mask leak, no upper-airway obstruction and no scoliosis in this preset, all of which are common in this population.

## References

1. Barbé F, Quera-Salva MA, McCann C, et al. Sleep-related respiratory disturbances in patients with Duchenne muscular dystrophy. *Eur Respir J*. 1994;7(8):1403–1408. doi:10.1183/09031936.94.07081403
2. Ward S, Chatwin M, Heather S, Simonds AK. Randomised controlled trial of non-invasive ventilation for nocturnal hypoventilation in neuromuscular and chest wall disease patients with daytime normocapnia. *Thorax*. 2005;60(12):1019–1024. doi:10.1136/thx.2004.037424
3. Simonds AK, Muntoni F, Heather S, Fielding S. Impact of nasal ventilation on survival in hypercapnic Duchenne muscular dystrophy. *Thorax*. 1998;53(11):949–952. doi:10.1136/thx.53.11.949
