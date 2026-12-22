# ALS Presenting as Respiratory Failure: Bilateral Phrenic Nerve Palsy

### 72-year-old male (Tateno et al., 2014)

## The published patient

A 72-year-old man had 13 months of exertional dyspnea before the diagnosis was made. He was treated first for heart failure and then for an exacerbation of mild COPD, without benefit. When he reached neurology he had lost 10 kg; the vital capacity was 41.3% of predicted while the FEV₁ was 81.3%, and a room-air blood gas showed PaCO₂ 54.4 mmHg with PaO₂ 75.8 mmHg. The chest radiograph showed almost no diaphragmatic movement between deep inspiration and expiration, and electromyography confirmed ALS [1].

![Published case](fig_case_bw.png)

*Figure 1. The patient as published [1]. Weight, height, pH, bicarbonate and inspiratory pressure were not reported.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

<div style="page-break-before:always"></div>

## From the paper to the model

The paper gives a vital capacity but no inspiratory pressure, and a vital capacity can be low for two reasons: weak muscles, or a stiffer lung and chest wall that the remaining muscle force cannot expand. In weakness the two occur together [2,3]. VentiVerse therefore ran the same patient three ways, each fitted to give the published vital capacity of 41.3% when upright (Figure 2): A, weakness alone, which required a MIP of 5 cmH₂O (4% of predicted) with normal lungs; B, a MIP of 30% of predicted with lung compliance fitted to 62%; and C, a MIP of 20% with compliance fitted to 71%.

What the paper does not report was set as follows: height 165 cm and weight 60 kg; expiratory pressure 60% of predicted (69 cmH₂O); bicarbonate 29 mmol/L, the chronic renal compensation for a PaCO₂ of 54. Run D puts patient C on the treatment he was discharged with, noninvasive ventilation, at a common starting setting.

![Settings](fig_settings.png)

*Figure 2. The interpretations and settings simulated. Each run lasted 8 hours: 2 hours awake and upright, then 6 hours of sleep.*

## What happened

### A: weakness alone

This patient could not have lived 13 months. With a MIP of 5 cmH₂O the model breathes at 37/min with a tidal volume of 152 mL in the first 10 minutes, so 93% of each breath is dead space. PaCO₂ is 64.3 mmHg in those minutes and passes 100 mmHg at 34 minutes, as the muscle fatigues.

### B and C: weakness with stiffer lungs

Both settle within the first hour. Awake, B has a PaCO₂ of 51.2 ± 0.9 mmHg and C 50.7 ± 0.8 mmHg, with PaO₂ 82 and 83 mmHg. They differ in the breathing pattern: the weaker C breathes faster (18 vs 15/min) and shallower (302 vs 331 mL). Asleep, PaCO₂ rises to 56.9 (B) and 57.3 mmHg (C), and to 60.8 and 62.4 mmHg in REM sleep. C spends 14% of the sleeping time below a saturation of 90%, B 7%.

### D: patient C on S/T 8/4

Bilevel support at an IPAP of 8 and an EPAP of 4 cmH₂O lowers PaCO₂ to 47.9 mmHg awake and 51.7 mmHg asleep (54.9 in REM), and no sleeping time is spent below 90%. The sleeping tidal volume rises from 236 to 335 mL and the rate falls from 24 to 14/min.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor for A, C and D about 45 seconds after each run starts: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings. VentiVerse simulation output.*

**A note on run A.** By the end of run A the model shows a PaCO₂ of 120 mmHg and a saturation near zero. These are the model's limits, not a prediction of the values before death. The demand placed on the inspiratory muscles in A is many times what they can deliver; the muscle pressure actually generated is capped at their capacity.

## Published versus VentiVerse

**Table 1. Published values and the awake upright VentiVerse values for each interpretation (mean of hour 2; A: the first 10 minutes, then its final value). VentiVerse simulation output except the published column.**

| | Published [1] | A: weakness alone | B: MIP 30% | C: MIP 20% |
|---|---|---|---|---|
| Vital capacity (% pred) | 41.3 | 40.2 | 41.0 | 41.0 |
| PaCO₂ (mmHg) | 54.4 | 64.3 → 120 | 51.2 | 50.7 |
| PaO₂ (mmHg) | 75.8 | 67 → 1 | 82 | 83 |
| Course | Stable 13 months | Fails within 1 h | Stable awake | Stable awake |

![Published versus VentiVerse](fig_compare.png)

*Figure 4. Awake, upright blood gas in interpretations B and C (hour 2) against the published room-air gas (dashed line). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles. VentiVerse simulation output.*

**Why the model sits 3–4 mmHg low on PaCO₂ and 6–7 mmHg high on PaO₂.** The patient had mild COPD, which VentiVerse did not include here: the ALS phenotype has normal airways and normal ventilation–perfusion matching. Mismatching from COPD would lower the PaO₂ and raise the PaCO₂, in the direction of both gaps. The gas was also a single sample, taken while the patient was progressing toward the decompensation three days later.

<div style="page-break-before:always"></div>

## Results

**Table 2. Run values. Awake rows are means of hour 2 (A: the first 10 minutes); sleep rows are means of the sleeping part of the night. VentiVerse simulation output.**

| Run | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | VD/VT (%) | Time SaO₂ <90% (%) |
|---|---|---|---|---|---|---|---|---|
| A, awake, first 10 min | 87.4 | 67 | 64.3 | 7.27 | 37 | 152 | 93 | 81 |
| B, awake | 95.0 | 82 | 51.2 | 7.37 | 15 | 331 | 43 | 0 |
| B, asleep | 92.7 | 76 | 56.9 | 7.32 | 19 | 263 | 56 | 7 |
| C, awake | 95.2 | 83 | 50.7 | 7.37 | 18 | 302 | 47 | 0 |
| C, asleep | 92.4 | 76 | 57.3 | 7.32 | 24 | 236 | 62 | 14 |
| D, awake | 96.0 | 85 | 47.9 | 7.39 | 13 | 390 | 40 | 0 |
| D, asleep | 94.8 | 82 | 51.7 | 7.36 | 14 | 335 | 46 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of runs B, C and D (1 hour awake, then 6 hours of sleep). Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## What the validation shows

- **Weakness alone does not reproduce this patient.** Explaining a vital capacity of 41% with muscle weakness alone requires a MIP so low that the model fails within an hour, while the patient lived with it for 13 months.
- **Weakness with stiffer lungs does.** B and C both reproduce the published vital capacity and come within 4 mmHg of the published PaCO₂, consistent with the reduced lung and chest-wall compliance measured in weak patients [2,3].
- **The gas cannot separate B from C.** Their awake PaCO₂ differ by 0.5 mmHg. A measured MIP or sniff nasal pressure would, and inspiratory pressure often falls before vital capacity in ALS [4].
- **The night is where the difference shows.** C, the weaker interpretation, spends more of the night below 90% and reaches a higher PaCO₂ in REM sleep, which is where decompensation in ALS usually begins.

## Limitations

The values are VentiVerse simulation output from one deterministic patient. The patient's height, weight, bicarbonate, expiratory pressure and inspiratory pressure were not reported and were assumed. COPD was not represented. The published decompensation 3 days after admission has no reported trigger and was not simulated; B and C remain stable awake over 2 hours.

## References

1. Tateno F, Sakakibara R, Kawashima K, et al. Amyotrophic lateral sclerosis presenting respiratory failure as the sole initial manifestation. *Case Rep Neurol*. 2014;6(2):213–216. doi:10.1159/000366191
2. Gibson GJ, Pride NB, Newsom Davis J, Loh LC. Pulmonary mechanics in patients with respiratory muscle weakness. *Am Rev Respir Dis*. 1977;115(3):389–395. doi:10.1164/arrd.1977.115.3.389
3. De Troyer A, Borenstein S, Cordier R. Analysis of lung volume restriction in patients with respiratory muscle weakness. *Thorax*. 1980;35(8):603–610. doi:10.1136/thx.35.8.603
4. Lyall RA, Donaldson N, Polkey MI, Leigh PN, Moxham J. Respiratory muscle strength and ventilatory failure in amyotrophic lateral sclerosis. *Brain*. 2001;124(Pt 10):2000–2013. doi:10.1093/brain/124.10.2000
