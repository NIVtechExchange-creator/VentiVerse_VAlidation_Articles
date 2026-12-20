# Obesity Hypoventilation: CPAP, Bilevel S/T or Volume-Targeted Ventilation?

### 52-year-old, 127 kg male (BMI ≈ 44)

## The patient

The same 52-year-old man weighing 127 kg, now being set up on a device rather than on oxygen. Three mask therapies are available, and they do different things: CPAP holds the upper airway open, bilevel support enlarges the breath, and volume-targeted ventilation adjusts the pressure to reach a set volume. This example compares them on the same patient.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Obesity hypoventilation syndrome (OHS) is obesity (BMI ≥ 30 kg/m²) with daytime hypercapnia (awake PaCO₂ ≥ 45 mmHg) and sleep-disordered breathing, after excluding other causes of hypoventilation. Symptoms are sleepiness, morning headache and exertional dyspnea; signs include hypoxemia, edema and pulmonary hypertension. Many patients are first recognized during acute-on-chronic hypercapnic respiratory failure.

Most patients with OHS also have obstructive sleep apnea: about 90% have OSA and nearly 70% severe OSA, and the remaining 10% have sleep hypoventilation without obstruction. CPAP treats the obstruction; it does not by itself add ventilation.

*From Chapter 26 (Obesity Hypoventilation Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake. Pressures are in cmH₂O.*

## What happened

### Unsupported

PaCO₂ 61.3 mmHg, pH 7.33, saturation 85.2% with the whole run below 90%, a rate of 27/min on 396 mL and a dead-space fraction of 60%.

### CPAP 10

CPAP reduces the dead-space fraction from 60% to 49% by holding lung volume above the closing volume, and the rate falls from 27 to 23/min. PaCO₂ improves by 3.0 mmHg, to 58.4 mmHg, and the saturation does not improve at all: 85.5%, still below 90% for the whole run. Awake, this patient's problem is not a closing airway, and a pressure that is the same in inspiration and expiration cannot make his breath bigger. CPAP is the right treatment for the apneas he also has at night; it is not the treatment for his hypoventilation.

### S/T 18 over 7, backup 15

An 11 cmH₂O pressure difference does what CPAP cannot: the tidal volume rises from 396 to 631 mL, the dead-space fraction falls to 31%, PaCO₂ falls from 61.3 to 44.1 mmHg and the saturation rises to 91.1% on room air. His effort falls to 0% of capacity, with the machine delivering 100% of the breaths. That last number is the warning: the backup rate of 15 is above his supported spontaneous rate, so the device has taken over completely, which is acceptable asleep but is more than an awake patient needs.

### Volume-targeted ventilation with a target of 500 mL

A target of 500 mL sounds generous until it is compared with what the bilevel setting actually delivered. The device reaches the target, 502 mL, by lowering the pressure to 12 cmH₂O, which is less than the fixed setting was giving. PaCO₂ is therefore worse than on S/T, 54.6 against 44.1 mmHg, the saturation falls back to 88.0% and the whole run is spent below 90% again. The lesson is about the target, not about the mode: 500 mL is 7.1 mL per kg of this patient's predicted body weight of 70 kg, but his dead space is large, so a volume that is adequate for a lean patient underventilates him. Set the target from the volume that corrected the blood gas, which here was above 600 mL.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor unsupported and on AVAPS: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** On S/T the pH reaches 7.46, an alkalosis, because the acute fall in PaCO₂ is not matched by any change in the bicarbonate of 30 mEq/L: the kidney needs days to excrete it. The same thing happens clinically when a patient with chronic hypercapnia is ventilated effectively for the first time, which is why the initial target is a partial correction of the CO₂, not a normal value.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: unsupported | 85.2 | 59 | 61.3 | 7.33 | 27 | 396 | 21 | 0 |
| A: CPAP 10 | 85.5 | 58 | 58.4 | 7.34 | 23 | 392 | 19 | 0 |
| B: S/T 18/7, backup 15 | 91.1 | 60 | 44.1 | 7.46 | 15 | 631 | 0 | 100 |
| Check: AVAPS, target 500 mL | 88.0 | 60 | 54.6 | 7.37 | 16 | 502 | 12 | 22 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Two randomized trials frame the choice. Piper and colleagues compared CPAP with bilevel support in patients with obesity hypoventilation whose apneas were controlled by CPAP, and found similar improvements in daytime CO₂ in that selected group [1]. Masa and colleagues, in the larger Pickwick trial, found that noninvasive ventilation reduced PaCO₂ and bicarbonate more than CPAP, with the difference greatest in patients with more severe hypoventilation and less severe apnea [2]. Volume-targeted modes have been compared with fixed pressure support in this population without a clear advantage in blood gas or sleep quality, which matches the finding here that the result depends on the target chosen rather than on the mode [3]. The practical reading is the one this case shows: CPAP for the airway, a pressure difference for the hypoventilation, and a volume target set from a measured effective volume.

## Ventilation strategy: key takeaways

- **CPAP treats the airway, not the hypoventilation.** It changed PaCO₂ by 3.0 mmHg and left the saturation at 85.5%.
- **The pressure difference is what ventilates.** Eleven cmH₂O of support raised the tidal volume by 235 mL and corrected the saturation on room air.
- **Set EPAP for the airway, support for the CO₂.** In obesity both are needed, unlike pure chest-wall restriction where EPAP can stay low.
- **A volume target must fit the patient's dead space.** 500 mL, 7.1 mL/kg of predicted weight, left him hypoxemic; the effective volume was above 600 mL.
- **Watch the backup rate.** At 100% machine breaths the device was doing all the work; set the backup below the patient's own rate when awake.

## Limitations

The results are VentiVerse simulation output from one deterministic patient, awake, in 2-hour runs with no mask leak. Obstructive sleep apnea, the usual coexisting problem in this population, is not represented in these awake runs, so the value of CPAP is understated relative to a full night. No run is long enough for the bicarbonate to change.

## References

1. Piper AJ, Wang D, Yee BJ, Barnes DJ, Grunstein RR. Randomised trial of CPAP vs bilevel support in the treatment of obesity hypoventilation syndrome without severe nocturnal desaturation. *Thorax*. 2008;63(5):395–401. doi:10.1136/thx.2007.081315
2. Masa JF, Corral J, Alonso ML, et al. Efficacy of different treatment alternatives for obesity hypoventilation syndrome: Pickwick study. *Am J Respir Crit Care Med*. 2015;192(1):86–95. doi:10.1164/rccm.201410-1900OC
3. Murphy PB, Davidson C, Hind MD, et al. Volume targeted versus pressure support non-invasive ventilation in patients with super obesity and chronic respiratory failure: a randomised controlled trial. *Thorax*. 2012;67(8):727–734. doi:10.1136/thoraxjnl-2011-201081
