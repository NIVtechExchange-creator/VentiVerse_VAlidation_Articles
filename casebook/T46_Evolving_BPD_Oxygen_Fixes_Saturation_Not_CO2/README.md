# Evolving Bronchopulmonary Dysplasia: Oxygen Fixes the Saturation, Not the CO₂

### 36 weeks’ postmenstrual age, 2.2 kg preterm infant

## The patient

An infant born very preterm is now at 36 weeks' postmenstrual age and weighs 2.2 kg. The lung is in the evolving phase of bronchopulmonary dysplasia: inflamed and oedematous small airways, uneven inflation and a chest wall too soft to stabilize it. The nurses record desaturations overnight, and the usual answer is to turn the oxygen up.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Bronchopulmonary dysplasia (BPD) is the chronic lung disease of preterm birth, defined by the need for respiratory support at 36 weeks postmenstrual age. Ventilation, oxygen, infection and inflammation interrupt alveolar and vascular development, so the "new" BPD is mainly a disease of arrested development: fewer and larger alveoli, fewer small vessels and variable small-airway disease.

Infants with BPD have low compliance, high resistance and a small FRC. Specific compliance and tidal volume per kilogram are normal, so the BPD lung is small rather than stiff. The unsupported infant is hypercapnic awake and worse in NREM and REM sleep.

*From Chapter 45 (Bronchopulmonary Dysplasia).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. The awake run lasted 2 hours; the nights lasted 4 hours, of which the last 3 were asleep.*

## What happened

### Awake on room air

PaCO₂ 54.8 mmHg, saturation 93.2%, a rate of 57/min with a tidal volume of 13.2 mL, which is 6.0 mL/kg, and a dead-space fraction of 70%. Mildly hypercapnic and stable.

### Asleep on room air

The tidal volume falls to 11.9 mL and the dead-space fraction rises to 78%, so PaCO₂ rises from 54.8 to 62.4 mmHg. The saturation falls to 88.5% and 68% of the night is spent below 90%. This is what the monitor alarms on.

### Asleep on 30% oxygen

The alarm stops: saturation 97.1%, PaO₂ 122 mmHg, no time below 90%. The CO₂ goes the other way, rising from 62.4 to 67.9 mmHg, because the hypoxic contribution to the infant's drive is removed: the rate falls from 60 to 48/min and minute ventilation from 0.7 to 0.6 L/min, with the tidal volume unchanged at 11.9 mL. The ward sees an infant who has settled. The blood gas describes one who is hypoventilating more than before.

A PaO₂ of 122 mmHg in a preterm infant is also higher than intended: hyperoxia in this population is associated with retinopathy of prematurity, and saturation targets of 90–95% exist for that reason.

### Asleep on CPAP 6 with the same oxygen

PaCO₂ 67.8 mmHg, tidal volume 12.3 mL, effort 22% of capacity: essentially unchanged from oxygen alone. Six cmH₂O of constant pressure neither enlarges this infant's breath nor, in this lung, recruits enough to matter. If the hypoventilation is to be treated, it needs a pressure difference, a backup rate, or both, as the companion example shows.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake on room air and asleep on CPAP 6 with 30% oxygen: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The tidal volumes, 11.9 to 12.3 mL, are correct for a 2.2 kg infant at about 5.4–5.6 mL/kg, and the minute ventilation of under 1 L/min follows from the size rather than from a failure to breathe. Read the dead-space fraction alongside: at 78% asleep, more than three quarters of each small breath is wasted, which is why so little ventilation is achieved for the work done.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the night rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake, room air | 93.2 | 79 | 54.8 | 7.29 | 57 | 13 | 18 | 0 |
| A: asleep, room air | 88.5 | 70 | 62.4 | 7.24 | 60 | 12 | 21 | 0 |
| B: asleep on FiO₂ 0.30 | 97.1 | 122 | 67.9 | 7.21 | 48 | 12 | 22 | 0 |
| Final: asleep on CPAP 6, FiO₂ 0.30 | 97.1 | 122 | 67.8 | 7.21 | 47 | 12 | 22 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Preterm infants with evolving bronchopulmonary dysplasia hypoventilate during sleep, with raised dead space and reduced compliance, and oxygen corrects the saturation without correcting the ventilation [1]. The oxygen target itself has been studied in large trials: the SUPPORT and BOOST II trials compared saturation targets of 85–89% with 91–95% and found more retinopathy at the higher target and more death at the lower, which is why current practice targets 90–95% and treats a PaO₂ above 100 mmHg as excessive [2,3]. The clinical rule illustrated here is to look at the CO₂, or a transcutaneous equivalent, when an infant's oxygen requirement is being increased overnight, rather than titrating to the oximeter alone.

## Ventilation strategy: key takeaways

- **Oxygen treats the alarm, not the ventilation.** PaCO₂ rose 5.5 mmHg as the saturation reached 97.1%.
- **Target 90–95%, not higher.** A PaO₂ of 122 mmHg carries a retinopathy risk and no benefit.
- **CPAP alone did not help this lung.** It changed PaCO₂ by 0.1 mmHg.
- **Check the CO₂ when the oxygen is being turned up at night.** Transcutaneous monitoring is enough.
- **Dead space, not effort, limits these infants.** 78% of each asleep breath was wasted.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The nights cover 3 hours of N2 sleep without REM. Apnoea of prematurity, periodic breathing, caffeine, airway malacia and retinopathy itself are not modeled, so the case shows the gas-exchange argument for limiting oxygen but not its ophthalmic consequence.

## References

1. Allen J, Zwerdling R, Ehrenkranz R, et al. Statement on the care of the child with chronic lung disease of infancy and childhood. *Am J Respir Crit Care Med*. 2003;168(3):356–396. doi:10.1164/rccm.168.3.356
2. SUPPORT Study Group of the Eunice Kennedy Shriver NICHD Neonatal Research Network. Target ranges of oxygen saturation in extremely preterm infants. *N Engl J Med*. 2010;362(21):1959–1969. doi:10.1056/NEJMoa0911781
3. BOOST II United Kingdom, Australia, and New Zealand Collaborative Groups. Oxygen saturation and outcomes in preterm infants. *N Engl J Med*. 2013;368(22):2094–2104. doi:10.1056/NEJMoa1302298
