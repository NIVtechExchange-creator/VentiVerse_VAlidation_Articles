# Why the Child with Asthma Is Worse at Night

### 8-year-old, 28 kg child

## The patient

An 8-year-old weighing 28 kg is recovering from an asthma exacerbation. In the daytime he is comfortable and his examination is close to normal. His parents report that he coughs and wheezes in the early hours and that his reliever inhaler is used mostly at night. This example runs the same child awake and asleep, with no change in treatment.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Acute severe asthma is usually reversible with medical therapy. Three processes raise airway resistance: smooth-muscle contraction, inflammatory wall thickening and intraluminal mucus. Bronchodilators act mainly on the smooth muscle. Edema and mucus respond more slowly, to corticosteroids and to time, which is why early improvement after bronchodilators is often partial. A child's airways are narrower than an adult's, so the same bronchospasm, edema and mucus remove a larger share of the lumen.

Obstruction is patchy. When expiratory time is shorter than the slow units need, the trapped gas raises the end-expiratory lung volume, and the elastic recoil of that trapped volume is the intrinsic PEEP. In children, bilevel NIV is used much more often than intubation.

*From Chapter 39 (Status Asthmaticus in Adults and Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Both states, in the order they were examined. The awake run lasted 2 hours; the sleep run lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Awake on room air

PaCO₂ 41.9 mmHg, pH 7.35, saturation 96.1%, a rate of 23/min on a tidal volume of 197 mL, which is 7 mL/kg. Intrinsic PEEP is 0.5 cmH₂O and the dead-space fraction 45%. He is using 23% of his inspiratory capacity per breath: more than a healthy child, which is the residue of the exacerbation. A clinic visit at this point finds very little.

### Asleep on room air

Nothing in the treatment changed and the measurements all moved the wrong way. Lung volume falls on lying down and in sleep, so the airways narrow further: intrinsic PEEP rises from 0.5 to 1.3 cmH₂O. The tidal volume falls from 197 to 162 mL, the rate rises from 23 to 26/min, and because smaller breaths waste proportionally more, the dead-space fraction rises from 45% to 55%. PaCO₂ rises to 48.4 mmHg and the pH falls to 7.29. Saturation falls to 94.0% with 1% of the night below 90%, and his effort rises from 23% to 27% of capacity.

Three things act together in the early hours: the fall in functional residual capacity when supine and asleep, the circadian trough in airway calibre and in cortisol between 2 and 4 a.m., and the increased vagal tone of sleep. The child is not imagining it, and the daytime examination is not wrong; they are measurements of two different states.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake and asleep: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** This is a moderate exacerbation, not a severe one, so the sleep run produces only 1% of time below 90% and a PaCO₂ of 48 mmHg. The point is the direction and the mechanism rather than the magnitude: the same child, without any change in treatment, is measurably worse asleep, and the cheap clinical signals of that are nocturnal symptoms and reliever use rather than any daytime measurement.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the sleep row is the mean of the sleeping part of the night. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake on room air | 96.1 | 86 | 41.9 | 7.35 | 23 | 197 | 23 | 0 |
| Final: asleep on room air | 94.0 | 81 | 48.4 | 7.29 | 26 | 162 | 27 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Nocturnal worsening is a defining feature of asthma. Peak expiratory flow follows a circadian rhythm with its trough around 4 a.m., the amplitude of which is greater in poorly controlled asthma, and death from asthma is more frequent at night [1]. The contributing mechanisms measured in patients are the fall in functional residual capacity when supine and asleep, increased vagal tone, and circadian falls in endogenous cortisol and circulating catecholamines, together with increased airway inflammation demonstrated on nocturnal lavage [2,3]. Clinically this is why nocturnal symptoms and night-time reliever use are among the questions used to assess asthma control, and why they prompt a step up in controller treatment rather than more reliever.

## Ventilation strategy: key takeaways

- **Ask about the night, not just the clinic.** The daytime gas was normal; the night was not.
- **The mechanism is lost lung volume plus the circadian trough.** Intrinsic PEEP rose from 0.5 to 1.3 cmH₂O without any change in treatment.
- **Small breaths waste more.** Dead-space fraction rose from 45% to 55% and PaCO₂ with it.
- **Nocturnal symptoms mean the controller is inadequate.** The answer is anti-inflammatory treatment, not more reliever.
- **A quiet daytime examination does not mean control.** His resting effort was already 23% of capacity awake.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The sleep run covers 3 hours of N2 sleep without REM, and the model's sleep effect is a change in drive, lung volume and airway calibre rather than a reproduction of the circadian rhythm, so the timing of the 4 a.m. trough is not represented. Inhaled treatment is not given during the night in this run.

## References

1. Turner-Warwick M. Epidemiology of nocturnal asthma. *Am J Med*. 1988;85(1B):6–8. doi:10.1016/0002-9343(88)90231-8
2. Ballard RD, Irvin CG, Martin RJ, Pak J, Pandey R, White DP. Influence of sleep on lung volume in asthmatic patients and normal subjects. *J Appl Physiol*. 1990;68(5):2034–2041. doi:10.1152/jappl.1990.68.5.2034
3. Martin RJ, Cicutto LC, Smith HR, Ballard RD, Szefler SJ. Airways inflammation in nocturnal asthma. *Am Rev Respir Dis*. 1991;143(2):351–357. doi:10.1164/ajrccm/143.2.351
