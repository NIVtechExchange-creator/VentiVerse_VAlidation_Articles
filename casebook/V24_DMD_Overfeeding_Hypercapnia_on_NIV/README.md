# DMD on NIV: Hypercapnia from Overfeeding

### Single published patient (Matsumura et al., 1998)

## The published patient

A man with Duchenne muscular dystrophy was stable on NIV until he was started on total parenteral nutrition. He then became severely hypercapnic, and his PaCO₂ rose and fell with his caloric intake. The authors attributed this to excess carbohydrate, which raises CO₂ production, and to an NIV setting that was not raised to meet the extra CO₂.

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1].*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## From the paper to the model

The abstract gives no blood gases, intake or settings, so the patient and settings are those of the book's DMD chapter: 25-year-old man, 160 cm, 45 kg, MIP 15% and MEP 10% of predicted, bicarbonate 30 mEq/L, nasal mask, S/T 10/4 with a backup rate of 12 and inspiratory time 1.2 s, room air.

Feeding is represented by the respiratory quotient (RQ), the CO₂ made per unit of oxygen used. Run A is a usual mixed diet (RQ 0.80). Run B is a carbohydrate-rich diet (RQ 1.00). Run C is overfeeding: RQ 1.05, the highest the app allows, plus a 15% rise in energy expenditure from the extra calories (assumed). Run D keeps the overfeeding and raises the pressure support to 10 cmH₂O, the change the authors suggest.

![Settings](fig_settings.png)

*Figure 2. The four runs.*

## What happened

Raising the RQ from 0.80 to 1.00 raises PaCO₂ only from 48.7 to 49.5 mmHg awake and from 51.4 to 52.6 asleep. He compensates by triggering more breaths (28% to 56% awake) and taking larger ones.

With overfeeding (run C) he triggers nearly every breath (100%) and his effort rises from 12% to 42% of maximum. PaCO₂ is +1.4 mmHg higher awake, but +5.5 mmHg higher in REM (58.9 mmHg), when his effort can no longer keep up.

> **Note.** The extra CO₂ is cleared by the patient, not the ventilator. Every pressure-supported breath he triggers adds volume, so a patient who can still trigger hides the CO₂ load as extra work. When the load exceeds what weak muscles can sustain, or in REM, PaCO₂ rises.

Raising pressure support to 10 cmH₂O (run D) lowers PaCO₂ to 48.7 awake and 46.8 asleep, below run A, and his effort falls to 0%.

> **Note.** In run D he stops triggering (0%). The backup rate of 12 delivers 410 mL breaths asleep, enough to clear the extra CO₂ without his help.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake, early in each run (30-second window): patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

## Published versus VentiVerse

| Finding | Published | VentiVerse |
|---|---|---|
| PaCO₂ rises with feeding | Yes, correlated with intake | Yes: 51.4 → 52.6 → 54.7 mmHg asleep |
| Size of the rise | Severe hypercapnia | Modest: +1.4 awake, +5.5 in REM |
| Ventilator setting matters | Suggested by the authors | Yes: PS 10 brings PaCO₂ to 46.8 asleep |
| Leak and aerophagia | Contributed | Not modelled in S/T |

![PaCO2 by run](fig_compare.png)

*Figure 4. PaCO₂ awake, asleep and in REM in each run. VentiVerse simulation output.*

## Results

**Table 1. Means of the awake (hours 1–2), asleep (hours 2–8) and REM periods. VentiVerse simulation output.**

| Run | VT (mL) | RR (/min) | Triggered (%) | Effort (%) | VD/VT (%) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake | 291 | 12.5 | 28 | 12 | 38 | 48.7 | 7.40 | 95.9 |
| A, asleep | 267 | 12.5 | 41 | 16 | 41 | 51.4 | 7.38 | 95.2 |
| A, REM | 242 | 13.4 | 60 | 17 | 45 | 53.4 | 7.36 | 94.5 |
| B, awake | 321 | 12.8 | 56 | 23 | 35 | 49.5 | 7.39 | 97.0 |
| B, asleep | 287 | 12.8 | 74 | 28 | 39 | 52.6 | 7.37 | 96.5 |
| B, REM | 246 | 13.6 | 65 | 22 | 45 | 55.8 | 7.34 | 95.8 |
| C, awake | 373 | 14.3 | 100 | 42 | 29 | 50.0 | 7.39 | 97.0 |
| C, asleep | 312 | 15.3 | 100 | 46 | 35 | 54.7 | 7.35 | 96.2 |
| C, REM | 258 | 16.1 | 98 | 41 | 43 | 58.9 | 7.32 | 95.3 |
| D, awake | 430 | 12.0 | 0 | 0 | 26 | 48.7 | 7.40 | 97.2 |
| D, asleep | 410 | 12.0 | 0 | 0 | 27 | 46.8 | 7.42 | 97.5 |
| D, REM | 389 | 12.0 | 0 | 0 | 28 | 48.1 | 7.40 | 97.3 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath. VentiVerse simulation output.*

## What the validation shows

- **The direction agrees:** more carbohydrate and more calories raise PaCO₂ on NIV.
- **The size does not:** the model's rise is a few mmHg, not severe hypercapnia. The model patient compensates by triggering more, effort rising to 46% asleep.
- **The setting matters, as the authors suggest:** pressure support 10 lowers PaCO₂ below baseline despite overfeeding.

## Limitations

The abstract gives no numbers, so this is a check of direction only. The app caps RQ at 1.05; carbohydrate overfeeding with fat synthesis can raise it further. The energy-expenditure rise of 15% is assumed. VentiVerse has no mouth leak or aerophagia in S/T mode, which the authors cite as part of the cause, and the model patient's muscles do not tire, so he can sustain the extra effort indefinitely. Both make the modelled rise smaller than the patient's.

## References

1. Matsumura T, Saito T, Miyai I, Nozaki S, Kang J. Excess caloric intake induced severe hypercapnia in a patient with Duchenne muscular dystrophy on noninvasive positive pressure ventilation. *Rinsho Shinkeigaku*. 1998;38(9):822–5 (in Japanese; English abstract). PMID 10078034
