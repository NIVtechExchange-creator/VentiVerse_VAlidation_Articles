# Children on Home Mask Ventilation: Does NIV Reverse Hypercapnia?

### Study-average patients (Simonds et al., 2000)

## The published patients

Simonds and colleagues started home mask ventilation in 40 children aged 9 months to 16 years with congenital neuromuscular or skeletal disease. At the time, many believed young children would not tolerate a mask. Thirty-eight did, long term, and the daytime blood gases improved: PaCO₂ fell from 52.5 to 44.3 mmHg and PaO₂ rose from 63.8 to 81.8 mmHg.

![Published case](fig_case_bw.png)

*Figure 1. The patients as published [1].*

## The diseases

The group was mixed. In Duchenne muscular dystrophy and spinal muscular atrophy, weak inspiratory muscles take small breaths, and sleep removes the accessory-muscle help first. In scoliosis, the muscles are near normal but the deformed chest wall is stiff. Both lead to nocturnal hypoventilation first, then daytime hypercapnia.

*From Chapter 29 (Duchenne Muscular Dystrophy), Chapter 30 (Spinal Muscular Atrophy Types 0–4) and Chapter 34 (Kyphoscoliosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The paper reports group means, not individual children, so the group was entered as three Pediatric presets that span its diagnoses: a 10-year-old, 30 kg boy with DMD; a 7-year-old, 20 kg child with SMA type 2; and a 10-year-old, 30 kg child with restrictive scoliosis. Bicarbonate 28 mEq/L (renal compensation for chronic hypercapnia), S/T 14/4 with a backup rate of 16/min, an inspiratory time of 1.0 s and a nasal mask are assumptions; the abstract gives no settings or bicarbonate. Each run lasted 3 hours: awake values are means of minutes 10–60, sleep values of the sleeping part of hours 1–3.

The published "on NIV" values were measured in the daytime off the ventilator, after weeks of nightly use. The model cannot run weeks; its run B is a daytime run on the ventilator. The comparison therefore asks whether the ventilator can bring PaCO₂ down by the published amount, not whether nightly use resets the daytime drive.

![Settings](fig_settings.png)

*Figure 2. The two runs, applied to each of the three patients.*

## What happened

Unsupported and awake (run A), daytime PaCO₂ is 50.3 mmHg in the DMD child, 47.2 in the SMA child and 48.6 in the scoliosis child. Asleep it rises to 59.3, 52.3 and 53.9 mmHg.

On S/T 14/4 (run B), daytime PaCO₂ falls by 4.7, 2.9 and 3.2 mmHg, against the published 8.2 mmHg. Asleep it falls by 11.5, 5.4 and 5.6 mmHg.

> **Note.** On S/T the children breathe close to the backup rate (17, 16 and 17/min awake) and trigger only 47%, 14% and 32% of breaths. The larger supported breath lowers PaCO₂, the chemical drive falls with it, and the backup rate delivers most breaths. PaCO₂ settles near 45 mmHg, the published value on NIV.

> **Note.** Asleep and unsupported, the DMD child breathes 41/min with 112 mL breaths. With a dead space near 60 mL, much of each breath does not reach the alveoli, so PaCO₂ rises to 59.3 mmHg and SaO₂ is below 90% for 18% of sleep. This rapid, shallow pattern is why the night responds most to S/T: the backup breaths are larger, and sleep PaCO₂ falls by 11.5 mmHg.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor, awake: the DMD child unsupported and on S/T 14/4, and the SMA type 2 and scoliosis children on S/T 14/4. VentiVerse simulation output.*

## Published versus VentiVerse

| Value | Published | DMD child | SMA type 2 child | Scoliosis child |
|---|---|---|---|---|
| Daytime PaCO₂ before NIV / unsupported (mmHg) | 52.5 ± 12.0 | 50.3 | 47.2 | 48.6 |
| Daytime PaCO₂ on NIV / S/T (mmHg) | 44.3 ± 6.0 | 45.6 | 44.3 | 45.4 |
| Daytime PaO₂ before NIV / unsupported (mmHg) | 63.8 ± 13.5 | 83 | 87 | 84 |
| Daytime PaO₂ on NIV / S/T (mmHg) | 81.8 ± 12.8 | 87 | 89 | 86 |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Daytime PaCO₂ and PaO₂ before and on NIV. Published values are means ± SD of 40 children; VentiVerse values are awake means of minutes 10–60. VentiVerse simulation output.*

## Results

**Table 1. Awake (minutes 10–60) and asleep (hours 1–3) means. VentiVerse simulation output.**

| Patient, run, state | VT (mL) | RR (/min) | Triggered (%) | PaCO₂ (mmHg) | PaO₂ (mmHg) | SaO₂ (%) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|
| DMD child, unsupported, awake | 141 | 31 | 100 | 50.3 | 83 | 95.1 | 0 |
| DMD child, unsupported, asleep | 112 | 41 | 100 | 59.3 | 73 | 90.5 | 18 |
| DMD child, S/T 14/4, awake | 205 | 17 | 47 | 45.6 | 87 | 96.3 | 0 |
| DMD child, S/T 14/4, asleep | 188 | 18 | 80 | 47.9 | 85 | 95.8 | 0 |
| SMA type 2 child, unsupported, awake | 118 | 23 | 100 | 47.2 | 87 | 96.1 | 0 |
| SMA type 2 child, unsupported, asleep | 97 | 24 | 100 | 52.3 | 81 | 94.4 | 0 |
| SMA type 2 child, S/T 14/4, awake | 145 | 16 | 14 | 44.3 | 89 | 96.6 | 0 |
| SMA type 2 child, S/T 14/4, asleep | 136 | 16 | 9 | 46.9 | 86 | 96.1 | 0 |
| Scoliosis child, unsupported, awake | 173 | 22 | 100 | 48.6 | 84 | 95.6 | 0 |
| Scoliosis child, unsupported, asleep | 143 | 24 | 100 | 53.9 | 79 | 93.7 | 2 |
| Scoliosis child, S/T 14/4, awake | 204 | 17 | 32 | 45.4 | 86 | 96.3 | 0 |
| Scoliosis child, S/T 14/4, asleep | 191 | 18 | 61 | 48.3 | 84 | 95.6 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) in the DMD child for every breath after the first 10 minutes. VentiVerse simulation output.*

## What the validation shows

- **Starting points fall inside the published spread,** but below its mean: unsupported daytime PaCO₂ is 50.3, 47.2 and 48.6 mmHg against 52.5 ± 12.0.
- **The value on NIV agrees.** S/T brings daytime PaCO₂ to 45.6, 44.3 and 45.4 mmHg against 44.3 ± 6.0, and PaO₂ rises in every child.
- **The size of the daytime fall does not.** The model's fall is 3–5 mmHg against 8.2, mostly because it starts lower. Simonds also measured off the ventilator after weeks of use; the model measures on the ventilator in one session.
- **The night is where NIV works hardest** in the model, as it did in the 21 children with overnight studies.
- **PaO₂ is higher than published** before NIV (83–87 against 63.8 mmHg). The presets have no atelectasis or V/Q mismatch from chest infections or scoliosis.

## Limitations

Three presets stand in for 40 children with different diseases, aged 9 months to 16 years. Settings and bicarbonate were assumed. The model has no long-term adaptation of the chemical drive, and no sleep-related upper-airway obstruction, secretions or chest infections. The values are VentiVerse simulation output from deterministic patients.

## References

1. Simonds AK, Ward S, Heather S, Bush A, Muntoni F. Outcome of paediatric domiciliary mask ventilation in neuromuscular and skeletal disease. *Eur Respir J*. 2000;16(3):476–81. PMID 11028663
