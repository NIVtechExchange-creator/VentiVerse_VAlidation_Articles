# Four Clinic Visits in ALS: From Falling Strength to Volume-Assured NIV

### 66-year-old, 57 kg female

## The patient

A 66-year-old woman presents with bulbar symptoms followed by foot drop, and is followed in clinic as her strength falls: maximal inspiratory pressure −28, −25, −19 and −15 cmH₂O over four visits, with vital capacity falling from 79% to 36% of predicted. The published patient was eventually established on volume-assured noninvasive ventilation. This example walks through the same four visits, then her sleep, then the two settings her device was given.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The four clinic visits and the two device settings, in the order they were used. The awake runs lasted 2 hours and the sleep runs 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Visit 1: inspiratory pressure 28 cmH₂O, vital capacity 79%

Awake she compensates easily: a rate of 15/min, a tidal volume of 349 mL, a PaCO₂ of 45.0 mmHg and an effort of 36% of her remaining capacity. The point of this visit is what it does not show: strength is already about 40% of predicted while the vital capacity still looks nearly normal. In ALS, inspiratory pressure falls before vital capacity.

### Visit 3: inspiratory pressure 19 cmH₂O, vital capacity 38%

The breathing pattern changes before the blood gas does. The rate rises to 21/min, the tidal volume falls to 279 mL and effort doubles to 56% of capacity, while PaCO₂ moves only from 45.0 to 46.7 mmHg. Rapid shallow breathing keeps each breath inside the available pressure, at the cost of a rising dead-space fraction.

### Visit 4: inspiratory pressure 15 cmH₂O

The rate is now 25/min on 253 mL, close to the 19–25 breaths/min and 259–354 mL recorded on her own device, and she is using 70% of her capacity on every breath while awake. PaCO₂ is still only 47.3 mmHg. A daytime gas at this stage is reassuring and misleading.

### The same patient asleep

Sleep removes the wakefulness drive and lowers CO₂ sensitivity, and she has no reserve to replace it. Over the night PaCO₂ averages 55.0 mmHg with a pH of 7.26, mean SaO₂ 92.4%, and 13% of the time below 90%. The rate rises to 30/min on a tidal volume of 203 mL. This is why ventilation in neuromuscular disease is started at night first.

### Volume-assured ventilation at 266 mL

Starting the device at the volume it actually delivered gives a sleeping PaCO₂ of 47.3 mmHg, SaO₂ 95.5% and no time below 90%. She still triggers every breath: machine breaths are 0%, and her effort falls from 84% to 60% of capacity.

### Volume-assured ventilation at 337 mL with a backup rate of 18

The larger target with the higher backup drops PaCO₂ to 37.3 mmHg and raises the pH to 7.42. In this patient, without leak, that is below the threshold at which her own drive stops: machine breaths rise to 100% and her muscle effort falls to 0%. The device is now breathing for her. The published patient stayed hypercapnic and triggered about half her breaths on these settings, which a mask leak would explain. The signal to watch is the combination of a falling PaCO₂ and a falling percentage of triggered breaths.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at visit 1 and on the final device settings: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake rows are means of the last 10 minutes; the three sleep rows are means of the sleeping part of the night. Effort is the pressure requested as a percentage of what the muscles can produce; machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Visit 1: MIP 28, unsupported | 96.1 | 89 | 45.0 | 7.34 | 15 | 349 | 36 | 0 |
| Visit 3: MIP 19 | 95.7 | 87 | 46.7 | 7.33 | 21 | 279 | 56 | 0 |
| Visit 4: MIP 15 | 95.5 | 87 | 47.3 | 7.32 | 25 | 253 | 70 | 0 |
| Visit 4 asleep, unsupported | 92.4 | 79 | 55.0 | 7.26 | 30 | 203 | 84 | 0 |
| AVAPS 266 mL asleep | 95.5 | 87 | 47.3 | 7.32 | 21 | 266 | 60 | 0 |
| AVAPS 337 mL, backup 18, asleep | 97.7 | 96 | 37.3 | 7.42 | 18 | 337 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The order in which measurements fail in this case follows the published literature: inspiratory pressure falls before vital capacity, so an isolated vital capacity underestimates early weakness [1]. Sleep-related hypoventilation, worst in REM, precedes daytime hypercapnia in neuromuscular disease and is the accepted trigger for starting noninvasive ventilation [2]. The patient's own downloads, 259–354 mL at 19–25 breaths/min with 43–82% of breaths triggered, bracket what the model produces at visit 4 and on the 266 mL target. The one clear divergence is at the 337 mL target, where the simulated patient is captured completely while the published patient was not; the likely reason is leak, which this model does not include.

## Ventilation strategy: key takeaways

- **Measure inspiratory pressure, not only vital capacity.** At visit 1 strength was 40% of predicted while the vital capacity was 79%.
- **Read the breathing pattern before the gas.** Between visits 1 and 4 the rate rose by 11/min and the tidal volume fell by 97 mL while PaCO₂ moved by only 2.3 mmHg.
- **Test the patient asleep.** The same mechanics gave a daytime PaCO₂ of 47 and a nocturnal 55 mmHg.
- **Start the target at the volume the patient is actually getting.** A target of 266 mL corrected the night while leaving her in control of the rate.
- **Watch triggering when you raise the target.** Going to 337 mL with a backup of 18 produced 100% machine breaths: full capture, not better ventilation.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. There is no mask leak, which is the most likely reason the published patient was not captured on the final settings. Progression is applied as a step change at each visit, and the sleep runs cover 3 hours of sleep rather than a full night.

## References

1. Lyall RA, Donaldson N, Polkey MI, Leigh PN, Moxham J. Respiratory muscle strength and ventilatory failure in amyotrophic lateral sclerosis. *Brain*. 2001;124(Pt 10):2000–2013. doi:10.1093/brain/124.10.2000
2. Ferguson KA, Strong MJ, Ahmad D, George CFP. Sleep-disordered breathing in amyotrophic lateral sclerosis. *Chest*. 1996;110(3):664–669. doi:10.1378/chest.110.3.664
3. Bourke SC, Tomlinson M, Williams TL, Bullock RE, Shaw PJ, Gibson GJ. Effects of non-invasive ventilation on survival and quality of life in patients with amyotrophic lateral sclerosis. *Lancet Neurol*. 2006;5(2):140–147. doi:10.1016/S1474-4422(05)70326-4
