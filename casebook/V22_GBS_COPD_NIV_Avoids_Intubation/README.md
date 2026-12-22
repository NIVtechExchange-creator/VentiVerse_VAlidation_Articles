# GBS with COPD: NIV Instead of Intubation

### Single published patient (Pearse et al., 2003)

## The published patient

Pearse and colleagues treated a 72-year-old man with Guillain–Barré syndrome and COPD. By day 3 his vital capacity was 0.7 L and he met the criteria for intubation. Because his bulbar muscles were spared, he was given bilevel NIV instead, and he recovered without intubation.

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

Guillain–Barré syndrome (GBS) is an acute, immune-mediated polyradiculoneuropathy. It usually follows an infection by days to weeks, produces rapidly progressive, roughly symmetric weakness with reduced or absent reflexes, and is usually monophasic: weakness reaches its worst point (the nadir) and then plateaus and recovers. In the International GBS Outcome Study, 19% of patients needed mechanical ventilation.

The phrenic, intercostal and abdominal nerves are peripheral nerves, so GBS can weaken the diaphragm and the expiratory muscles as it weakens the limbs. Small breaths lead to microatelectasis, lower lung compliance and shunt, so the work of each breath rises as strength falls. Blood gases are a late warning: patients keep PaCO₂ normal, or even low, by breathing faster while vital capacity, MIP and MEP are falling, so monitoring relies on serial VC, MIP and MEP rather than on oximetry or blood gases.

*From Chapter 32 (Guillain–Barré Syndrome).*

<div style="page-break-before:always"></div>

## From the paper to the model

He was entered on the adult GBS preset as a 72-year-old man, 175 cm and 75 kg (height and weight not published). MIP and MEP were not published; both were set at 20 cmH₂O. Lung compliance was then fitted to his vital capacity: the fit gives 77 mL/cmH₂O and a model VC of 616 mL, about 12% below the published 0.7 L. Bicarbonate is 23 mEq/L; his published pH and PaCO₂ imply about 22.

His COPD was entered as extra airway resistance. The GBS preset has normal resistance (5 cmH₂O/L/s); run B doubles it to 10, an assumption for his FEV₁ of 1.4 L. Run C uses the published bilevel 15/5. The backup rate of 12, inspiratory time of 1.0 s and oronasal mask are assumed. Each run lasted 1 hour, awake; minutes 20–60 are analysed.

![Settings](fig_settings.png)

*Figure 2. The three runs.*

## What happened

With weakness alone (run A) the model breathes at 28.6/min, as he did, with 290 mL breaths. PaCO₂ is 43.0 mmHg and PaO₂ 79 mmHg.

Adding his COPD (run B) pushes the model into failure: tidal volume falls to 222 mL at 36.6/min, effort reaches 97% of maximum, and PaCO₂ is still rising at the end of the hour (62 mmHg).

> **Note.** In run B the tidal volume is low and the rate high because the weak muscles cannot overcome both the stiff chest and the doubled airway resistance. 80% of each breath is dead space, so faster breathing removes little CO₂.

On bilevel 15/5 (run C), tidal volume rises to 482 mL, the rate slows to 14/min and effort falls to 30%. PaCO₂ is 36.8 mmHg and PaO₂ 78 mmHg. He triggers 88% of breaths himself.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in each run: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | VentiVerse A (weakness only) | VentiVerse B (weakness + COPD) |
|---|---|---|---|
| Vital capacity (L) | 0.7 | 0.62 | 0.58 |
| Respiratory rate (/min) | 28 | 28.6 | 36.6 |
| PaCO₂ (mmHg) | 31 | 43.0 | 55.4 |
| pH | 7.47 | 7.34 | 7.23 |
| PaO₂ (mmHg) | 68 | 79 | 71 |
| On bilevel 15/5 | Supported for 2 weeks, never intubated | Run C: PaCO₂ 36.8, effort 30% | |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Unsupported breathing: published values against runs A and B (means of minutes 20–60). VentiVerse simulation output.*

## Results

**Table 1. Means of minutes 20–60 of each run. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | VD/VT (%) | Effort (%) | Triggered (%) | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|---|
| A, weakness only | 290 | 28.6 | 61 | 52 | 100 | 43.0 | 7.34 | 79 | 94.6 |
| B, weakness + COPD | 222 | 36.6 | 80 | 97 | 100 | 55.4 | 7.23 | 71 | 89.7 |
| C, bilevel 15/5 | 482 | 14.0 | 38 | 30 | 88 | 36.8 | 7.40 | 78 | 95.7 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first 20 minutes. VentiVerse simulation output.*

## What the validation shows

- **The breathing rate agrees** when weakness alone is modelled (28.6 vs 28/min).
- **Bilevel 15/5 supports him,** as it did in the paper: normal PaCO₂ with a third of the effort.
- **The model does not hyperventilate.** He was hypocapnic (PaCO₂ 31); the model stays at 43 with normal airways and fails with doubled resistance. Its breathing drive responds only to CO₂ and oxygen; the extra drive in a frightened, breathless patient is not modelled.
- **Oxygenation is too good** without COPD resistance (PaO₂ 79 vs 68), because the model has no microatelectasis from small breaths in weak patients.
- **His COPD must have added less load than run B assumes,** or his drive was higher; the paper gives no resistance or MIP to decide between them.

## Limitations

MIP, MEP, height, weight, airway resistance, backup rate and mask are assumptions. The model has no bulbar function, so it cannot show the reason NIV was safe: he could protect his airway and clear secretions. The two weeks of recovery are not simulated. The values are VentiVerse simulation output from a deterministic patient.

## References

1. Pearse RM, Draper A, Grounds RM. Non-invasive ventilation to avoid tracheal intubation in a patient with Guillain-Barré syndrome. *Br J Anaesth*. 2003;91(6):913–6. PMID 14633766
