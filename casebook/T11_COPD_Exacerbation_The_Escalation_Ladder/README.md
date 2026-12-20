# The Escalation Ladder in a COPD Exacerbation

### 65-year-old, 70 kg male

## The patient

A 65-year-old man weighing 70 kg arrives with an exacerbation of chronic obstructive pulmonary disease. His bicarbonate of 33 mEq/L shows that the hypercapnia is not new; the acidosis is. The treatment of this presentation is a sequence, and this example runs each step in turn so that the contribution of each can be read separately.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

A COPD exacerbation is an acute worsening of dyspnea, cough and sputum, most often triggered by viral or bacterial infection. The physiological core is a sudden rise in airway resistance and expiratory flow limitation in a patient who already has little ventilatory reserve. The breathing pattern becomes rapid and shallow, expiration is cut short before the lung empties, and air is trapped. Trapped air raises end-expiratory lung volume, creates intrinsic PEEP and flattens the diaphragm, so each breath costs more effort while delivering less alveolar ventilation.

When the load exceeds the capacity of the respiratory muscles, PaCO₂ rises faster than the kidneys can buffer it and acute respiratory acidosis develops. Many patients with severe COPD live with a chronically raised PaCO₂ and a compensating bicarbonate. The clinical question is therefore whether the acute component is producing acidemia, and whether it is improving with treatment.

*From Chapter 41 (Acute Exacerbation of COPD).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every step, in the order it was taken. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Room air

PaO₂ 52 mmHg and saturation 79.4%, with the whole run below 90%: dangerous hypoxemia. PaCO₂ is 65.8 mmHg at a pH of 7.32. He breathes 32 times a minute with a tidal volume of only 269 mL, and 73% of each breath is dead space. Intrinsic PEEP has reached 7.4 cmH₂O, which he must generate before any gas can enter, and he is using 46% of his inspiratory capacity per breath.

### Step 1: controlled oxygen at 28%

The hypoxemia is corrected: PaO₂ 88 mmHg, saturation 94.0%, no time below 90%. PaCO₂ rises from 65.8 to 69.3 mmHg, because relieving the hypoxic drive and releasing hypoxic vasoconstriction worsens ventilation–perfusion matching. That rise is the price of the step and it is worth paying: hypoxemia kills in minutes, hypercapnia over hours, and the rise is modest because the oxygen was controlled. Uncontrolled oxygen in this patient would raise it much further.

### Step 2: salbutamol, ipratropium and corticosteroid

The drugs treat the mechanical cause. Intrinsic PEEP falls from 7.0 to 3.1 cmH₂O, the tidal volume rises from 266 to 318 mL, the rate falls from 31 to 23/min and the dead-space fraction from 75% to 65%. PaCO₂ falls to 58.5 mmHg and the effort nearly halves, from 45% to 27% of capacity. This is the largest single improvement in the case.

### Step 3: noninvasive ventilation, S/T 15 over 5

The EPAP of 5 cmH₂O offsets most of the remaining trapping and the 10 cmH₂O of support enlarges the breath: tidal volume 363 mL, PaCO₂ 52.3 mmHg, pH 7.41. His effort falls from 27% to 15% of capacity, which is the change that prevents intubation: patients in this situation are intubated because they tire, and the machine is now doing most of the work of each breath.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on arrival and on NIV: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The tidal volume on arrival, 269 mL at a rate of 32/min, is small for an adult of 70 kg, and the reason is in the two columns beside it: there is not enough expiratory time at this rate, so 7.4 cmH₂O of pressure is trapped in the chest and the dead-space fraction reaches 73%. Published tidal volumes in this situation are larger; this patient's pattern is at the severe end, which is why each rung of the ladder produces a visible change.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 79.4 | 52 | 65.8 | 7.32 | 32 | 269 | 46 | 0 |
| Step 1: controlled oxygen, FiO₂ 28% | 94.0 | 88 | 69.3 | 7.30 | 31 | 266 | 45 | 0 |
| Step 2: salbutamol, ipratropium and corticosteroid | 97.0 | 102 | 58.5 | 7.36 | 23 | 318 | 27 | 0 |
| Step 3: NIV S/T 15/5, FiO₂ 28% | 97.8 | 106 | 52.3 | 7.41 | 22 | 363 | 15 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Each rung has trial evidence behind it. Controlled oxygen targeted to 88–92% halves mortality compared with high-flow oxygen in prehospital exacerbations, precisely because it limits the CO₂ rise seen in step 1 [1]. Noninvasive ventilation in exacerbations with a pH below 7.35 reduces intubation and mortality, and Brochard's original trial used pressure support in the range applied here [2,3]. The order matters as much as the content: oxygen and drugs first, with ventilation added for the patient whose acidosis persists, which is what both the trials and the guidelines describe.

## Ventilation strategy: key takeaways

- **Correct the hypoxemia first, and control it.** Saturation 79.4% to 94.0%, at a cost of 3.5 mmHg of PaCO₂.
- **Expect that rise and do not withhold oxygen for it.** Target 88–92% rather than a normal saturation.
- **Drugs give the biggest single gain.** PaCO₂ fell 10.8 mmHg and the effort nearly halved.
- **Add NIV for a pH that stays below 7.35.** It took the effort from 27% to 15% of capacity.
- **Set EPAP against the trapping.** Here 7.4 cmH₂O on arrival, so an EPAP of 5 was appropriate.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. Drug effects are applied as step changes in resistance and inflammation rather than over their clinical time courses, so the individual contributions of salbutamol, ipratropium and corticosteroid cannot be separated. Mask leak, secretions and the sputum clearance that matters in exacerbations are not modeled.

## References

1. Austin MA, Wills KE, Blizzard L, Walters EH, Wood-Baker R. Effect of high flow oxygen on mortality in chronic obstructive pulmonary disease patients in prehospital setting: randomised controlled trial. *BMJ*. 2010;341:c5462. doi:10.1136/bmj.c5462
2. Brochard L, Isabey D, Piquet J, et al. Reversal of acute exacerbations of chronic obstructive lung disease by inspiratory assistance with a face mask. *N Engl J Med*. 1990;323(22):1523–1530. doi:10.1056/NEJM199011293232204
3. Plant PK, Owen JL, Elliott MW. Early use of non-invasive ventilation for acute exacerbations of chronic obstructive pulmonary disease on general respiratory wards: a multicentre randomised controlled trial. *Lancet*. 2000;355(9219):1931–1935. doi:10.1016/S0140-6736(00)02323-0
