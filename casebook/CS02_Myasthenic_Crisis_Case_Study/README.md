# Myasthenic Crisis on Noninvasive Ventilation

### 30-year-old, 65 kg male


## The patient

The patient is a 30-year-old man with generalized myasthenia gravis, treated with pyridostigmine and prednisolone and two years past a thymectomy that helped only partly. Over three days his limbs have weakened, he has begun to choke on liquids, and now he is short of breath. He is alert but distressed, with bilateral ptosis, a weak voice and facial weakness. He can count to only 10 in a single breath, and his abdomen moves inward as he breathes in. Secretions are not yet pooling in his mouth.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

His lungs are normal; his pump is failing. The bicarbonate of 26 mEq/L shows that the hypercapnia is new. Intubation is considered but deferred for a trial of noninvasive ventilation (NIV) while intravenous immunoglobulin is given. NIV can avoid intubation in myasthenic crisis [1]: in the Mayo Clinic series it did so in 14 of 24 episodes, and initial NIV was the only factor associated with a shorter duration of ventilation [2]. The same series and an earlier one found that hypercapnia when NIV starts predicts failure, at a PaCO₂ above 45 [2] or 50 mmHg [3]. He starts at 51.

## The disease

Myasthenia gravis is caused most often by antibodies against the postsynaptic acetylcholine receptor. The antibodies reduce the safety factor of neuromuscular transmission, so repeated activation produces progressively weaker contraction even when neural drive is unchanged. The lungs themselves are usually normal. Myasthenic crisis is weakness severe enough to require intubation or noninvasive ventilation.

In crisis the diaphragm, intercostal and accessory muscles cannot generate their usual pressure, so each breath is small. Breathing rate rises to protect minute ventilation, and dead space then takes a larger fraction of each breath. Alveolar ventilation falls, and PaCO₂ rises. Expiratory and bulbar weakness add an ineffective cough and an upper airway that cannot clear secretions or stay open.

*From Chapter 31 (Myasthenic Crisis).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried.*

## What happened

### Attempt A: the COPD order set

The emergency physician, Dr L., uses the order set she knows best, the one for exacerbations of COPD: S/T mode, EPAP 8, IPAP 13 cmH₂O, backup 12/min, FiO₂ 0.50. The high EPAP is meant to hold open any collapsing alveoli. The pressure support of 5 cmH₂O looks gentle and safe.

The reasoning fits the wrong disease. In COPD, EPAP offsets intrinsic PEEP and reduces the work of triggering. He has no flow limitation and no intrinsic PEEP, so EPAP does little for him; what he lacks is the muscle strength to take a full breath, and only the pressure *difference* helps with that. After two hours in VentiVerse, PaCO₂ was 48.4 mmHg and pH 7.34. He triggered 92% of his breaths, and his inspiratory effort was 34% of his maximum, a large share for a muscle that is failing.

### Attempt B: less pressure, more oxygen

At midnight he pulls at the mask and says, in his weak voice, that it is too much. The covering resident lowers the pressures to IPAP 10/EPAP 5. Because he is triggering every breath, she turns the backup rate off, and because he looks distressed she raises the oxygen to 100%.

Each decision is understandable; together they remove the safety margin. The oximeter reads 99.9%, which says nothing about ventilation. The run showed PaCO₂ 48.2 mmHg, pH 7.34, a PaO₂ of 325 mmHg and effort of 37% of maximum. A myasthenic patient can tire quickly; on 100% oxygen the saturation stays normal until late, and with no backup rate there is nothing to carry him if his own breathing slows.

### Attempt C: the neuromuscular approach

The intensivist resets the NIV for a weak pump rather than an obstructed lung: EPAP 6, IPAP 15 cmH₂O, backup 12/min, FiO₂ 0.60. The pressure support is now 9 cmH₂O.

The PaCO₂ hardly changed, 47.4 mmHg, and pH reached 7.35. The difference was in the muscles: effort fell from 33% to 8% of maximum, peak muscle pressure from 5.5 to 1.3 cmH₂O, and the ventilator now delivered about four of every five breaths on the backup rate, giving the muscles rest. Tidal volume rose from 395 to 446 mL with a slower rate of 12.5/min.

### Attempt D: more support

The pH was still at the edge of the 7.35 target, so the team raised IPAP to 18 cmH₂O (pressure support 12). PaCO₂ fell to 37.0 mmHg and pH rose to 7.45. Every breath was now delivered by the ventilator; he made no effort at all.

This is a full rest, and it overshoots: a pH of 7.45 and no triggering mean that the team can no longer see whether his own breathing is recovering. Attempt C, with the FiO₂ lowered to keep SpO₂ in the mid-90s, is the better place to stay while the immunoglobulin acts.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 13/8, FiO₂ 0.50, backup 12 and at Attempt C: S/T 15/6, FiO₂ 0.60, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, mean of the last 30 minutes of each 2-hour blind run.** Effort is peak inspiratory muscle pressure as a percentage of the patient's maximum; triggered is the percentage of breaths started by the patient.

| Run | IPAP/EPAP, FiO₂, backup | PaCO₂ (mmHg) | pH | SaO₂ (%) | PaO₂ (mmHg) | RR (/min) | VT (mL) | Effort (% max) | Triggered (%) | WOB (J/breath) |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 13/8, 0.50, 12 | 48.4 | 7.34 | 98.3 | 119 | 15.3 | 391 | 33 | 88 | 0.17 |
| B | 10/5, 1.00, off | 48.2 | 7.34 | 99.9 | 325 | 14.5 | 408 | 37 | 100 | 0.19 |
| C | 15/6, 0.60, 12 | 47.4 | 7.35 | 99.1 | 149 | 12.4 | 446 | 8.0 | 22 | 0.06 |
| D | 18/6, 0.60, 12 | 37.0 | 7.45 | 99.4 | 149 | 12.0 | 554 | 0 | 0 | 0.00 |


Against the case's success criteria (PaCO₂ below 50 mmHg, pH above 7.35, SaO₂ above 93%), attempts A and B failed on pH, attempt C reached the pH limit exactly, and attempt D passed. Only the effort column shows why A and B were wrong.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 13/8, FiO₂ 0.50, backup 12; B = S/T 10/5, FiO₂ 1.00; C = S/T 15/6, FiO₂ 0.60, backup 12; D = S/T 18/6, FiO₂ 0.60, backup 12. VentiVerse simulation output.*

## How this compares with real patients

The published series report outcomes, not breath-by-breath settings, so the comparison is with their direction. In both Mayo Clinic series NIV avoided intubation in a majority of episodes, and hypercapnia at the start predicted failure [3,2]. He began with a PaCO₂ of 49 mmHg, the range where real patients often fail, which is why his NIV must unload the muscles and not just correct the gases. In the Agarwal report, NIV carried a patient with myasthenic crisis and hypercapnia through to recovery [1]. Chapter 31 compares the VentiVerse myasthenia preset with these reports.

In the model, two hours of under-support raised effort but did not cause a crisis: fatigue in VentiVerse develops over hours, and the model does not include worsening bulbar weakness, aspiration or atelectasis, the complications that lengthened ventilation in the Mayo series [2]. A real patient on attempt B could deteriorate faster than the simulation shows.

## Ventilation strategy: key takeaways

- In neuromuscular failure the lungs are normal; give pressure *support*, the IPAP–EPAP difference, to carry the breath. EPAP above 5–6 cmH₂O adds little.
- Watch the effort and the triggering, not only the gases. Attempts A and C differed by 1.0 mmHg of PaCO₂ but by a factor of four in effort.
- Do not turn off the backup rate in a weak patient because he is triggering now.
- High oxygen keeps the saturation normal while ventilation fails; titrate it down.
- Full capture with a pH of 7.45 over-ventilates and hides recovery. Aim to rest the muscles while still seeing the patient's own breaths.
- Hypercapnia at the start of NIV predicts failure [3,2]: keep a low threshold for intubation, particularly if bulbar weakness worsens.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Each run lasted two hours from the admission state. Mask leak, bulbar function, secretions, aspiration and the response to immunoglobulin were not modeled. The case in VentiVerse currently names Gujjar et al. as its primary source, but the DOI it gives belongs to the Agarwal et al. report cited here.

## References

1. Agarwal R, Reddy C, Gupta D. Noninvasive ventilation in acute neuromuscular respiratory failure due to myasthenic crisis: case report and review of literature. *Emergency Medicine Journal*. 2006;23(1):e6. doi:10.1136/emj.2004.019190
2. Seneviratne J, Mandrekar J, Wijdicks EFM, Rabinstein AA. Noninvasive ventilation in myasthenic crisis. *Archives of Neurology*. 2008;65(1):54–58. doi:10.1001/archneurol.2007.1
3. Rabinstein A, Wijdicks EFM. BiPAP in acute respiratory failure due to myasthenic crisis may prevent intubation. *Neurology*. 2002;59(10):1647–1649. doi:10.1212/01.wnl.0000033797.79530.16
