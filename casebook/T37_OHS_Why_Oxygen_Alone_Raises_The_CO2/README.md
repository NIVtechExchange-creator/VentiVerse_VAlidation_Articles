# Why Oxygen Alone Raises the CO₂ in Obesity Hypoventilation

### 52-year-old, 127 kg male (BMI ≈ 44)

## The patient

A 52-year-old man weighing 127 kg, with a body mass index of about 44 and a bicarbonate of 30 mEq/L, is admitted with breathlessness and a saturation in the mid-80s. The oximeter is the first thing anyone looks at, and oxygen is the first thing anyone does. This example runs that decision to its conclusion.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake.*

## What happened

### Room air

PaO₂ 61 mmHg, SaO₂ 86.3%, with the whole run below 90%. PaCO₂ is 59.2 mmHg and the pH 7.31, compensated by the retained bicarbonate. He is breathing fast and shallow, 27/min on 406 mL, because the loaded chest wall makes a large breath expensive, and 59% of each breath is dead space. Minute ventilation is 10.8 L/min, which is not low; the alveolar ventilation inside it is.

### FiO₂ 0.28

The oximeter is satisfied: saturation 92.6%, PaO₂ 86 mmHg, no time below 90%. Behind it, the hypoxic drive that was holding his rate at 27/min is removed. The rate falls to 16/min, minute ventilation from 10.8 to 7.5 L/min, and PaCO₂ rises from 59.2 to 72.3 mmHg with the pH falling to 7.23.

### FiO₂ 0.50

The same mechanism, further along. Saturation 97.5% and PaO₂ 143 mmHg look excellent. The rate has fallen to 10/min, minute ventilation to 5.0 L/min, and PaCO₂ has reached 86.1 mmHg at a pH of 7.16. Nothing on the monitor above the bed has deteriorated; the patient is on his way to narcosis. This is why a patient with obesity hypoventilation who is "improving on oxygen" needs an arterial gas, not another look at the oximeter, and why the treatment is ventilation with oxygen added to it rather than oxygen alone.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on FiO₂ 0.50: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The rise of 27 mmHg in PaCO₂ between room air and 50% oxygen is at the severe end of what is reported, and the model reaches it through one dominant route: the respiratory rate falls from 27 to 10/min, more than halving minute ventilation. In published studies the fall in ventilation is usually smaller and part of the CO₂ rise comes from worsened ventilation–perfusion matching and the Haldane effect, both of which are also present here. The direction and the mechanism are right; the magnitude depends on how strongly this preset's drive depends on hypoxemia.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 86.3 | 61 | 59.2 | 7.31 | 27 | 406 | 21 | 0 |
| A: FiO₂ 0.28 | 92.6 | 86 | 72.3 | 7.23 | 16 | 459 | 23 | 0 |
| Check: FiO₂ 0.50 | 97.5 | 143 | 86.1 | 7.16 | 10 | 517 | 25 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Wijesinghe and colleagues gave 100% oxygen to stable patients with obesity hypoventilation and measured a rise in transcutaneous CO₂ in most of them, with a fall in minute ventilation in some and a rise in dead-space fraction in others [1]. Hollier and colleagues then showed in a randomized crossover that moderate oxygen, targeting a saturation near 100%, raised PaCO₂ by about 5 mmHg with a measurable fall in minute ventilation, and that some patients developed respiratory acidosis within 20 minutes [2]. The clinical recommendation follows: target 88–92%, give oxygen through, not instead of, noninvasive ventilation, and check an arterial gas rather than trusting the oximeter [3].

## Ventilation strategy: key takeaways

- **The oximeter cannot detect this.** Saturation improved from 86.3% to 97.5% while the pH fell from 7.31 to 7.16.
- **Target 88–92%, not 98%.** The harm comes from the oxygen above what the patient needs.
- **Check the gas, and check it again after any change in oxygen.** The rise took less than 2 hours in this run.
- **The treatment is ventilation.** Obesity hypoventilation needs a pressure difference to enlarge the breath; oxygen treats the consequence, not the cause.
- **A raised bicarbonate identifies the patient at risk** before any oxygen is given.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake, in 2-hour runs. The model's hypoxic drive component is larger than most published measurements imply, so the CO₂ rise here is at the severe end. Obstructive sleep apnea, which coexists in most of these patients, is not part of these awake runs.

## References

1. Wijesinghe M, Williams M, Perrin K, Weatherall M, Beasley R. The effect of supplemental oxygen on hypercapnia in subjects with obesity-associated hypoventilation: a randomized, crossover, clinical study. *Chest*. 2011;139(5):1018–1024. doi:10.1378/chest.10-1280
2. Hollier CA, Harmer AR, Maxwell LJ, et al. Moderate concentrations of supplemental oxygen worsen hypercapnia in obesity hypoventilation syndrome: a randomised crossover study. *Thorax*. 2014;69(4):346–353. doi:10.1136/thoraxjnl-2013-204389
3. Mokhlesi B, Masa JF, Brozek JL, et al. Evaluation and management of obesity hypoventilation syndrome. An official American Thoracic Society clinical practice guideline. *Am J Respir Crit Care Med*. 2019;200(3):e6–e24. doi:10.1164/rccm.201905-1071ST
