# Will CPAP Help His Oxygen after Laparotomy?

### 58-year-old, 82 kg male


## The patient

The patient is 58, weighs 82 kg and is on the first day after an upper abdominal laparotomy. He is on 40% oxygen by mask. His gas shows pH 7.30, PaCO₂ 48 mmHg, PaO₂ 111 mmHg and SaO₂ 97.7%. His surgeon has read about CPAP after abdominal surgery and asks whether it would help. The case asks for CPAP that reopens dependent lung, with FiO₂ no higher than 0.40 and SaO₂ of 98% or higher.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

In Chapter 38 his hypoxemia comes from collapsed lung at the bases. Collapsed lung is shunt, and shunt responds poorly to oxygen but can respond to pressure that reopens it. Pressure also raises the pressure around the heart, and that is the other half of this case.

## The disease

Atelectasis is the loss of aerated lung volume. During general anesthesia, loss of inspiratory muscle tone, the supine position and neuromuscular blockade let dependent lung collapse within minutes of induction. After surgery, incision pain, reflex inhibition of the diaphragm, residual anesthetic and opioid, and abdominal distension prevent the deep breaths and sighs that would reopen it. High inspired oxygen speeds absorption of gas trapped behind closed airways.

Collapsed but perfused units cause shunt, and partly ventilated units cause low V/Q; together they cause hypoxemia with a normal or slightly raised PaCO₂. Diaphragm dysfunction lasts about a week after upper abdominal surgery, and tidal volume falls with the rate rising to keep minute ventilation.

*From Chapter 38 (Postoperative Atelectasis after Upper Abdominal Surgery).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run for 2 hours in VentiVerse. CPAP is in cmH₂O.*

## What happened

On 40% oxygen alone the simulated patient had PaO₂ 111 mmHg, SaO₂ 97.7%, just short of the goal, and PaCO₂ 48.3 mmHg. His cardiac output was 5.0 L/min and his oxygen delivery 937 mL/min.

### Attempt A: more oxygen instead of a mask

The quickest answer to the surgeon was to turn the oxygen up to 60% and avoid a tight mask on a sore patient. PaO₂ rose to 164 mmHg and SaO₂ to 99.3%. It did nothing to the collapsed lung, and it went past the FiO₂ limit the case set. A patient at 99% on 60% oxygen also has no margin left that the oximeter can show.

### Attempt B: gentle CPAP

Back at 40%, CPAP 5 was chosen so that he would tolerate the mask. His PaO₂ was 108 mmHg, slightly lower than without it, and his SaO₂ 97.6%, still short of 98%. Five cmH₂O did not reopen enough lung to matter. His cardiac output fell from 5.0 to 4.4 L/min, so his oxygen delivery fell from 937 to 820 mL/min.

### Attempt C: open the lung with CPAP 15

If 5 was too little, the reasoning went, atelectasis needs real pressure. CPAP 15 gave the highest PaO₂, 134 mmHg, and SaO₂ 98.7%. In the model it also cut his cardiac output to 3.1 L/min. His oxygen delivery fell to 589 mL/min, 37% below oxygen alone. A better blood gas came with less oxygen reaching his tissues.

### Final: CPAP 10, FiO₂ 0.40

CPAP 10 met the case's goals: PaO₂ 122 mmHg and SaO₂ 98.3% on 40% oxygen. His PaCO₂ was 47.4 mmHg. His cardiac output was 3.7 L/min, and his oxygen delivery 706 mL/min, still below the 937 on oxygen alone. A check at FiO₂ 0.30 on CPAP 10 gave SaO₂ 96.9%, just under the target, so the oxygen could not yet come down.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Found: FiO₂ 0.40 and at Final: CPAP 10, FiO₂ 0.40: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output.** Mean of the second hour of each 2-hour run.

| Setting | PaO₂ (mmHg) | SaO₂ (%) | PaCO₂ (mmHg) | VT (mL) | Rate (/min) | CO (L/min) | DO₂ (mL/min) |
|---|---|---|---|---|---|---|---|
| Found: FiO₂ 0.40 | 111 | 97.7 | 48.3 | 392 | 20.0 | 5.0 | 937 |
| A: FiO₂ 0.60 | 164 | 99.3 | 48.2 | 393 | 20.0 | 4.9 | 944 |
| B: CPAP 5, FiO₂ 0.40 | 108 | 97.6 | 47.2 | 412 | 19.6 | 4.4 | 820 |
| C: CPAP 15, FiO₂ 0.40 | 134 | 98.7 | 47.4 | 412 | 19.6 | 3.1 | 589 |
| Final: CPAP 10, FiO₂ 0.40 | 122 | 98.3 | 47.4 | 410 | 19.8 | 3.7 | 706 |
| Check: CPAP 10, FiO₂ 0.30 | 99.5 | 96.9 | 47.3 | 410 | 19.7 | 3.8 | 699 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. Found = FiO₂ 0.40; A = FiO₂ 0.60; B = CPAP 5, FiO₂ 0.40; C = CPAP 15, FiO₂ 0.40; Final = CPAP 10, FiO₂ 0.40; Check = CPAP 10, FiO₂ 0.30. VentiVerse simulation output.*

## How this compares with real patients

Squadrone et al. randomized 209 patients who became hypoxemic after major abdominal surgery to oxygen alone or oxygen with CPAP 7.5 cmH₂O [1]. CPAP lowered intubation from 10% to 1% and pneumonia from 10% to 2%. Those patients had severe hypoxemia after elective surgery.

The PRISM trial asked the preventive question in 4806 patients after major abdominal surgery [2]. Routine postoperative CPAP did not reduce pneumonia, reintubation or death (8.1% vs 8.2%). The authors concluded that CPAP has a role in treating respiratory failure after surgery but should not be used routinely.

He sits between the two trials. He needs 40% oxygen, but on it his saturation is already 97.7%. In the model, CPAP raised his PaO₂ by 11 mmHg at 10 cmH₂O and lowered his oxygen delivery more than that gain.

## Ventilation strategy: key takeaways

- CPAP treats shunt from collapsed lung; more oxygen does not reopen it.
- Too little CPAP does nothing; too much can lower cardiac output.
- Judge CPAP by oxygen delivery and the patient, not by PaO₂ alone.
- CPAP for established post-operative hypoxemia is supported; routine CPAP for everyone is not.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2 hours per run. The size of the fall in cardiac output with CPAP in this preset has not been checked against measurements in post-operative patients, and it may be larger than in a well-filled patient. The model's collapsed lung reopens only modestly with pressure over 2 hours. Pain, opioids and mobilization were not modeled.


## References

1. Squadrone V, Coha M, Cerutti E, Schellino MM, Biolino P, Occella P, et al. Continuous positive airway pressure for treatment of postoperative hypoxemia: a randomized controlled trial. *JAMA*. 2005;293(5):589–595. doi:10.1001/jama.293.5.589
2. PRISM trial group. Postoperative continuous positive airway pressure to prevent pneumonia, re-intubation, and death after major abdominal surgery (PRISM): a multicentre, open-label, randomised, phase 3 trial. *The Lancet Respiratory Medicine*. 2021;9(11):1221–1230. doi:10.1016/S2213-2600(21)00089-8
