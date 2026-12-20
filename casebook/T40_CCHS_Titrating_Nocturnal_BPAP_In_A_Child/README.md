# Titrating Nocturnal Bilevel Support in a Child with Central Hypoventilation

### 8-year-old, 26 kg male

## The patient

An 8-year-old boy weighing 26 kg has congenital central hypoventilation syndrome and uses a mask ventilator at night. His lungs are normal. This example titrates his pressure support from a conservative starting point and shows both the setting that corrects the night and the setting that goes past it.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Congenital central hypoventilation syndrome (CCHS) is a disorder of the autonomic nervous system in which automatic (metabolic) control of breathing fails. Patients hypoventilate during sleep, and in the more severe forms also when awake, without primary lung, chest-wall, muscle or cardiac disease. More than 90% carry a polyalanine repeat expansion in PHOX2B; milder genotypes can present late, even in adulthood.

PHOX2B is required for the development of the retrotrapezoid nucleus, the main central CO₂ sensor. Rhythm generation is preserved, and so are the lungs, airways and respiratory muscles. What is missing is the response to CO₂: the ventilator must supply the breaths that the brainstem does not ask for.

*From Chapter 24 (Congenital Central Hypoventilation Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. The awake run lasted 2 hours; the sleep runs lasted 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Awake, unsupported

PaCO₂ 42.8 mmHg, saturation 96.6%, a rate of 16/min and a tidal volume of 200 mL, which is 7.7 mL per kg. Normal in every respect.

### Asleep, unsupported

The tidal volume falls from 200 to 131 mL, about 5 mL/kg, and the dead-space fraction rises from 35% to 54%. PaCO₂ rises to 61.3 mmHg and 70% of the night is spent below 90%. As in the adult form, the rate does not rise to compensate.

### S/T 10 over 4, backup 18

Six cmH₂O of support takes most of the work, with effort falling to 4% of capacity and the backup delivering 74% of breaths, but the volume reaches only 144 mL. PaCO₂ is 57.1 mmHg and 35% of the night is still below 90%. A child can be comfortable, synchronous and still underventilated: comfort is not the endpoint.

### S/T 12 over 4

Eight cmH₂O of support gives 163 mL, about 6.3 mL/kg. PaCO₂ falls to 47.2 mmHg, the saturation rises to 95.4% and no part of the night is spent below 90%. This is the setting the case is looking for.

### S/T 14 over 4

Ten cmH₂O gives 199 mL and drives PaCO₂ down to 35.0 mmHg with a pH of 7.45. The saturation is 97.9% and every breath is a machine breath. In a growing child this is the setting to avoid: sustained hypocapnia lowers cerebral blood flow, and a tidal volume above what the lung needs risks the same stretch injury as in any other patient. The titration should stop at the first setting that corrects the night.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake unsupported and asleep on S/T 14 over 4: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The tidal volumes here, 131 to 199 mL, look small beside adult figures but are the right size for a 26 kg child: 5 to 7.7 mL/kg. Judge paediatric settings per kilogram, and judge the pressures against the child's compliance rather than against adult habits.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the sleep rows are means of the sleeping part of the night. Machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake, unsupported | 96.6 | 90 | 42.8 | 7.36 | 16 | 200 | 17 | 0 |
| A: asleep, unsupported | 88.1 | 71 | 61.3 | 7.21 | 18 | 131 | 14 | 0 |
| B: S/T 10/4, backup 18 | 91.0 | 76 | 57.1 | 7.24 | 18 | 144 | 4 | 74 |
| C: S/T 12/4 | 95.4 | 86 | 47.2 | 7.32 | 18 | 163 | 1 | 97 |
| Final: S/T 14/4 | 97.9 | 97 | 35.0 | 7.45 | 18 | 199 | 0 | 100 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Mask ventilation with a backup rate is established as an alternative to tracheostomy in older children with this syndrome, with published series reporting adequate gas exchange on nocturnal bilevel support and a transition away from tracheostomy in school age [1,2]. The titration target in the ATS statement is normocapnia with a saturation above 95% throughout sleep, assessed with continuous CO₂ monitoring rather than a single morning gas, because the hypoventilation is stage-dependent [3]. Both features of this run are consistent with that guidance: the effective pressure was found by adding support until the CO₂ and the desaturation corrected, and the next step up produced hypocapnia, which the same statement advises against.

## Ventilation strategy: key takeaways

- **Titrate to the night, not to comfort.** The first setting was comfortable, synchronous and left 35% of the night below 90%.
- **Stop at the first setting that corrects it.** S/T 12 over 4 gave 47 mmHg and no desaturation; the next step gave 35 mmHg.
- **Avoid hypocapnia in a growing child.** It reduces cerebral blood flow and over-distends normal lung.
- **Judge volumes per kilogram.** 6.3 mL/kg was the effective volume in this 26 kg child.
- **Monitor CO₂ continuously through the night.** Hypoventilation is stage-dependent, so a morning gas can miss it.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The sleep runs cover 3 hours of N2 sleep and do not include REM, in which hypoventilation is usually worse. Mask leak, mask fit in a growing face and the effect of mask pressure on midface development are not modeled.

## References

1. Tibballs J, Henning RD. Noninvasive ventilatory strategies in the management of a newborn infant and three children with congenital central hypoventilation syndrome. *Pediatr Pulmonol*. 2003;36(6):544–548. doi:10.1002/ppul.10392
2. Villa MP, Dotta A, Castello D, et al. Bi-level positive airway pressure (BiPAP) ventilation in an infant with central hypoventilation syndrome. *Pediatr Pulmonol*. 1997;24(1):66–69. doi:10.1002/(sici)1099-0496(199707)24:1<66::aid-ppul11>3.0.co;2-6
3. Weese-Mayer DE, Berry-Kravis EM, Ceccherini I, et al. An official ATS clinical policy statement: congenital central hypoventilation syndrome. *Am J Respir Crit Care Med*. 2010;181(6):626–644. doi:10.1164/rccm.200807-1069ST
