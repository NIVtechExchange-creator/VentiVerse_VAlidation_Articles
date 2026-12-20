# Post-operative Atelectasis: Oxygen or PEEP?

### 58-year-old, 82 kg male

## The patient

A 58-year-old man is one day past an upper midline laparotomy. He has no lung disease. A painful abdominal wound, a supine position and the residual effects of anaesthesia have left the dependent parts of both lungs collapsed, and his saturation is in the low 90s. Oxygen is at the bedside and CPAP is a phone call away. The two treatments act on different things.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Atelectasis is the loss of aerated lung volume. During general anesthesia, loss of inspiratory muscle tone, the supine position and neuromuscular blockade let dependent lung collapse within minutes of induction. After surgery, incision pain, reflex inhibition of the diaphragm, residual anesthetic and opioid, and abdominal distension prevent the deep breaths and sighs that would reopen it. High inspired oxygen speeds absorption of gas trapped behind closed airways.

Collapsed but perfused units cause shunt, and partly ventilated units cause low V/Q; together they cause hypoxemia with a normal or slightly raised PaCO₂. Diaphragm dysfunction lasts about a week after upper abdominal surgery, and tidal volume falls with the rate rising to keep minute ventilation.

*From Chapter 38 (Postoperative Atelectasis after Upper Abdominal Surgery).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours awake.*

## What happened

### Room air

PaO₂ 70 mmHg and saturation 92.7%, with PaCO₂ 43.3 mmHg. He is splinting: a rate of 23/min on a tidal volume of 391 mL, 28% of his capacity on every breath, with 53% of each breath wasted. The small breaths are the cause of the collapse as well as its consequence: without a periodic large breath the dependent alveoli stay shut.

### FiO₂ 0.40

Oxygen fixes the number on the monitor: saturation 97.6% and PaO₂ 108 mmHg. Nothing about the lung has changed. The collapsed regions are still collapsed, the dead-space fraction is still 52%, and the rate falls from 23 to 20/min as the hypoxic stimulus is relieved, so PaCO₂ rises to 46.7 mmHg. High inspired oxygen also promotes absorption atelectasis in poorly ventilated units, which this model does not reproduce but which makes the real trade worse than it appears here.

### CPAP 10 with FiO₂ 0.40

Applied pressure holds the dependent alveoli open through expiration, and the oxygenation improves beyond what the same oxygen achieved alone: PaO₂ rises from 108 to 122 mmHg and the saturation to 98.3%. PaCO₂ is 47.4 mmHg and the tidal volume 408 mL. In this patient the reopening is partial, because pain and splinting keep the breaths small; the full treatment is analgesia, upright positioning, deep breathing and mobilization, with CPAP as the physical means of keeping the lung open in between.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on CPAP 10 with FiO₂ 0.40: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The gain from adding CPAP to the same 40% oxygen, 14 mmHg of PaO₂, is modest because only part of this preset's collapse is recruitable at 10 cmH₂O, and the model holds the patient's pain and breathing pattern constant. Clinically the effect accumulates over hours, as reopened units stay open and the patient takes larger breaths once the lung is less stiff.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 92.7 | 70 | 43.3 | 7.35 | 23 | 391 | 28 | 0 |
| A: FiO₂ 0.40 | 97.6 | 108 | 46.7 | 7.32 | 20 | 405 | 29 | 0 |
| Final: CPAP 10 with FiO₂ 0.40 | 98.3 | 122 | 47.4 | 7.31 | 20 | 408 | 30 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Atelectasis appears in most patients within minutes of the induction of anaesthesia and persists for days after abdominal surgery, and it is the commonest cause of post-operative hypoxemia [1]. Trials of prophylactic and therapeutic CPAP after major abdominal surgery show improved oxygenation and fewer pulmonary complications, including a reduction in reintubation when CPAP is applied to patients who become hypoxemic [2,3]. Oxygen alone has no effect on the collapse itself, and high inspired concentrations promote absorption atelectasis in units with low ventilation–perfusion ratios. The practical sequence is the one this case implies: analgesia and position first, pressure to keep the lung open, and oxygen as the adjunct rather than the treatment.

## Ventilation strategy: key takeaways

- **Oxygen treats the number; pressure treats the lung.** Saturation reached 97.6% on oxygen alone with the collapse unchanged.
- **Watch the CO₂ when oxygen relieves the drive.** It rose by 3.4 mmHg as the rate fell.
- **Adding CPAP to the same oxygen improves oxygenation further.** PaO₂ rose a further 14 mmHg at 10 cmH₂O.
- **Treat the cause of the small breaths.** Analgesia, sitting up and mobilization are what let the patient reopen his own lung.
- **Avoid unnecessarily high FiO₂.** It encourages absorption atelectasis in exactly the units that are at risk.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Pain and the consequent breathing pattern are fixed within each run, so the model cannot show the improvement that analgesia produces, and absorption atelectasis at high inspired oxygen is not represented. Recruitment is modeled as a fraction of the collapse that pressure can reopen rather than as regional mechanics.

## References

1. Hedenstierna G, Edmark L. The effects of anesthesia and muscle paralysis on the respiratory system. *Intensive Care Med*. 2005;31(10):1327–1335. doi:10.1007/s00134-005-2761-7
2. Squadrone V, Coha M, Cerutti E, et al. Continuous positive airway pressure for treatment of postoperative hypoxemia: a randomized controlled trial. *JAMA*. 2005;293(5):589–595. doi:10.1001/jama.293.5.589
3. Ferreyra GP, Baussano I, Squadrone V, et al. Continuous positive airway pressure for treatment of respiratory complications after abdominal surgery: a systematic review and meta-analysis. *Ann Surg*. 2008;247(4):617–626. doi:10.1097/SLA.0b013e3181675829
