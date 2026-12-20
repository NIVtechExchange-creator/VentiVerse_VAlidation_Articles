# Why the Night Matters in Chronic Bronchitis

### 63-year-old, 78 kg male

## The patient

The same 63-year-old man with chronic bronchitis has a daytime PaCO₂ in the high 50s, which his clinic has watched for two years. He sleeps badly and wakes with a headache. Nothing in his daytime measurements explains either complaint. This example runs the same patient through a night.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

In chronic bronchitis, defined clinically as a productive cough on most days for at least three months in each of two consecutive years, the airways themselves are diseased: mucous glands enlarge, goblet cells multiply, airway walls thicken with inflammation and fibrosis, and mucus partly fills the lumen of the small airways.

Low-V/Q units are the reason the patient with chronic bronchitis is more hypoxemic than the patient with emphysema at the same FEV₁. Hypoxemia, in turn, drives pulmonary vasoconstriction, polycythemia and, over years, pulmonary hypertension and right heart failure (cor pulmonale).

*From Chapter 42 (COPD with Chronic Bronchitis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The three states examined, in order. The awake run lasted 2 hours; the two sleep runs lasted 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Awake on room air

PaCO₂ 57.6 mmHg, pH 7.36, SaO₂ 83.4%, rate 19/min, tidal volume 342 mL. Compensated chronic hypercapnia, and a saturation that already sits below 90% during the day.

### Asleep, unsupported

Three things happen at once in NREM sleep. The wakefulness drive is withdrawn, the response to CO₂ is blunted, and the upper airway narrows. His minute ventilation falls from 6.5 to 4.6 L/min, with a rate of 14/min and a tidal volume of 317 mL. PaCO₂ rises to 64.0 mmHg and the pH falls to 7.32. The oxygen consequence is the one that matters: mean SaO₂ falls to 76.7% with a PaO₂ of 49 mmHg, and the entire night is spent below 90%. He starts the night on the steep part of the oxyhemoglobin dissociation curve, so a small fall in PaO₂ produces a large fall in saturation.

### Asleep on S/T 16 over 4 with FiO₂ 0.28

A pressure difference of 12 cmH₂O enlarges the breath, from 317 to 351 mL, and takes over the work: effort falls from 34% to 15% of capacity, with the backup rate supplying 24% of the breaths. PaCO₂ falls from 64.0 to 60.7 mmHg. The oxygenation result is the striking one: mean SaO₂ rises from 76.7% to 94.5% and the time below 90% falls from 100% of the night to 5%.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake and asleep on nocturnal support: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The supported night leaves PaCO₂ at 60.7 mmHg, higher than the daytime value and well above normal. Two reasons. His bicarbonate is 32 mEq/L, so the chemoreceptors still defend a raised CO₂, and a single night cannot change that; the renal correction takes weeks of nightly use. And a share of each breath is still dead space, which no pressure removes. What one night does show is the abolition of nocturnal desaturation and a two-thirds fall in muscle effort.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the two sleep rows are means of the sleeping part of the night. Machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake on room air | 83.4 | 53 | 57.6 | 7.36 | 19 | 342 | 27 | 0 |
| A: asleep, unsupported | 76.7 | 49 | 64.0 | 7.32 | 14 | 317 | 34 | 0 |
| Final: asleep on S/T 16/4, FiO₂ 0.28 | 94.5 | 86 | 60.7 | 7.34 | 14 | 351 | 15 | 24 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Nocturnal desaturation in COPD is well described, is worst in REM sleep and is not predicted by the daytime gas alone, though a low daytime PaO₂ and a raised PaCO₂ make it more likely [1]. The therapeutic consequence took longer to establish. Trials of nocturnal noninvasive ventilation using low inspiratory pressures showed little benefit, but Köhnlein and colleagues, using pressures targeted at a substantial reduction in PaCO₂, found a reduction in one-year mortality from 33% to 12% in stable hypercapnic COPD [2]. The distinction matters for the setting used here: the effect comes from a pressure difference large enough to change the CO₂, not from a mask alone. Oxygen alone, by contrast, corrects the saturation while leaving the hypoventilation untreated, which is the comparison made in the other chronic bronchitis examples in this group.

## Ventilation strategy: key takeaways

- **The daytime gas does not describe the night.** PaCO₂ rose by 6.4 mmHg and the saturation fell by 6.8 points in sleep.
- **Ask about morning headache and sleep quality.** They are the symptoms of nocturnal hypoventilation, and they come before any daytime change.
- **Use a pressure difference, not a pressure.** The 12 cmH₂O of support raised the tidal volume by 34 mL; CPAP at the same EPAP does not.
- **Judge the night by time below 90% and by effort.** These fell from 100% to 5% and from 34% to 15% in one night, before any change in bicarbonate.
- **Expect the CO₂ to fall over weeks, not in one night.** The bicarbonate has to be excreted before the setpoint moves.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The sleep runs cover 3 hours of N2 sleep rather than a full night with REM cycles, there is no mask leak or upper-airway obstruction, and no run is long enough for renal compensation to change the bicarbonate.

## References

1. Fletcher EC, Miller J, Divine GW, Fletcher JG, Miller T. Nocturnal oxyhemoglobin desaturation in COPD patients with arterial oxygen tensions above 60 mm Hg. *Chest*. 1987;92(4):604–608. doi:10.1378/chest.92.4.604
2. Köhnlein T, Windisch W, Köhler D, et al. Non-invasive positive pressure ventilation for the treatment of severe stable chronic obstructive pulmonary disease: a prospective, multicentre, randomised, controlled clinical trial. *Lancet Respir Med*. 2014;2(9):698–705. doi:10.1016/S2213-2600(14)70153-5
