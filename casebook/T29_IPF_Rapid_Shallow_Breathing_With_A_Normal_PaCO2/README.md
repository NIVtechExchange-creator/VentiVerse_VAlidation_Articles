# Rapid Shallow Breathing with a Normal PaCO₂ in Pulmonary Fibrosis

### 68-year-old, 65 kg male

## The patient

A 68-year-old man with idiopathic pulmonary fibrosis is breathless on minimal exertion. His vital capacity has fallen from 71% to 23% of predicted over three years, and every arterial gas in his notes shows a normal PaCO₂. The chest wall is normal; the lungs are stiff. This example follows the same patient across three degrees of stiffness.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

IPF is a chronic, progressive fibrosing interstitial pneumonia of unknown cause, limited to the lungs, occurring mainly in adults over 60. Fibrosis replaces distensible lung with stiff tissue and obliterates alveoli. Static lung compliance is low, airway resistance is normal or low for lung volume, and the chest wall is normal. FVC and TLC fall, and the FEV₁/FVC ratio is normal or high.

The lung loses alveolar–capillary surface, and DLCO is reduced in almost every patient. Resting hypoxemia is mostly a V/Q problem that oxygen corrects, while exertional desaturation adds a diffusion limit. The small, stiff lung is ventilated with a rapid, shallow pattern, and the physiological dead-space fraction is raised.

*From Chapter 35 (Idiopathic Pulmonary Fibrosis).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The three degrees of fibrosis and the oxygen step, in the order they were used. Each was run for 2 hours awake.*

## What happened

### Mild fibrosis, lung compliance 144 mL/cmH₂O

A rate of 18/min and a tidal volume of 393 mL give a PaCO₂ of 40.0 mmHg and a saturation of 96.0%, at an effort of 13% of capacity. The dead-space fraction is already 50%.

### Severe fibrosis, compliance 83 mL/cmH₂O

Stiffer lungs make a large breath expensive, so the pattern changes rather than the gas. The rate rises to 22/min and the tidal volume falls to 347 mL, keeping minute ventilation at 7.7 L/min. PaCO₂ is 41.3 mmHg: no higher than before. The cost is a dead-space fraction of 56%.

### Advanced fibrosis, compliance 46 mL/cmH₂O

At a third of normal compliance the rate reaches 25/min on 319 mL. PaCO₂ is still only 45.2 mmHg, achieved by moving 8.0 L/min, of which 62% is wasted on dead space. The saturation has fallen to 94.7% because the fibrotic lung both thickens the diffusion barrier and shunts blood past unventilated units, and no breathing pattern can correct that. This is the paradox of fibrosis: the blood gas looks almost normal for CO₂ while the patient is working hard and desaturating.

### Oxygen, FiO₂ 0.28

A small dose corrects the oxygen problem: PaO₂ rises from 82 to 113 mmHg and SaO₂ from 94.7 to 97.7%. The rate falls from 25 to 22/min as the hypoxic stimulus is relieved, so minute ventilation falls and PaCO₂ rises from 45.2 to 47.4 mmHg. In fibrosis that trade is usually worth making: the patient is hypoxemic, not hypercapnic, and the rise is small.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor in mild fibrosis and in advanced fibrosis on 28% oxygen: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The resting saturation in advanced fibrosis, 94.7%, is higher than many patients at this vital capacity show, because these runs are at rest. The defining feature of fibrosis is exertional desaturation, which rest cannot reveal: at a vital capacity of 23% of predicted, a six-minute walk usually drops the saturation into the 80s. Read the resting numbers here as the baseline from which exertion departs.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: mild (FVC ≈ 71%) | 96.0 | 85 | 40.0 | 7.35 | 18 | 393 | 13 | 0 |
| A: severe (FVC ≈ 41%) | 95.7 | 84 | 41.3 | 7.34 | 22 | 347 | 14 | 0 |
| B: advanced (FVC ≈ 23%) | 94.7 | 82 | 45.2 | 7.30 | 25 | 319 | 18 | 0 |
| Final: advanced, FiO₂ 0.28 | 97.7 | 113 | 47.4 | 7.28 | 22 | 328 | 19 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The rapid shallow pattern with preserved CO₂ is the classical description of interstitial disease, and it has been measured: patients with fibrosis breathe at higher frequencies and smaller volumes than normal subjects at the same minute ventilation, with the pattern becoming more extreme as compliance falls [1,2]. PaCO₂ remains normal or low until very late in the disease, so hypercapnia in a patient with fibrosis should prompt a search for another cause, such as coexisting muscle weakness, obesity or an exacerbation. Oxygen, by contrast, is the treatment with an evidence base for symptoms and exercise tolerance, and a modest rise in PaCO₂ on low-flow oxygen is expected and acceptable [3].

## Ventilation strategy: key takeaways

- **A normal PaCO₂ does not mean the lung is normal.** Across a threefold fall in compliance it moved 5.2 mmHg.
- **Read the respiratory rate and the tidal volume.** They moved from 18/min and 393 mL to 25/min and 319 mL: the pattern is the sign of severity.
- **Dead-space fraction is the price of the pattern.** It rose from 50% to 62%, so minute ventilation rises while alveolar ventilation does not.
- **Treat the oxygen, accept a small CO₂ rise.** FiO₂ 0.28 raised PaO₂ by 31 mmHg at the cost of 2.2 mmHg of CO₂.
- **Test on exertion.** Rest understates the problem in fibrosis; the walk test is where the saturation falls.

## Limitations

The results are VentiVerse simulation output from one deterministic patient at rest. Disease severity is applied as a step change in lung compliance with a fixed shunt, so progression of the vascular component is not represented, and there is no exercise, cough or acute exacerbation in these runs.

## References

1. Gaensler EA, Carrington CB. Open biopsy for chronic diffuse infiltrative lung disease: clinical, roentgenographic, and physiological correlations in 502 patients. *Ann Thorac Surg*. 1980;30(5):411–426. doi:10.1016/s0003-4975(10)61291-x
2. Renzi G, Milic-Emili J, Grassino AE. The pattern of breathing in diffuse lung fibrosis. *Bull Eur Physiopathol Respir*. 1982;18(3):461–472.
3. Visca D, Mori L, Tsipouri V, et al. Effect of ambulatory oxygen on quality of life for patients with fibrotic lung disease (AmbOx): a prospective, open-label, mixed-method, crossover randomised controlled trial. *Lancet Respir Med*. 2018;6(10):759–770. doi:10.1016/S2213-2600(18)30289-3
