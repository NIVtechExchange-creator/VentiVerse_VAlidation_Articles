# The First Night After Abdominal Surgery

### 58-year-old, 82 kg male

## The patient

The same 58-year-old man, one day after an upper midline laparotomy, is stable on the evening round. The first post-operative night is when post-operative respiratory failure usually declares itself: sleep removes the wakefulness drive, opioids blunt the response to CO₂, the patient lies flat, and the basal collapse that was present during the day gets worse with nobody watching.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Atelectasis is the loss of aerated lung volume. During general anesthesia, loss of inspiratory muscle tone, the supine position and neuromuscular blockade let dependent lung collapse within minutes of induction. After surgery, incision pain, reflex inhibition of the diaphragm, residual anesthetic and opioid, and abdominal distension prevent the deep breaths and sighs that would reopen it. High inspired oxygen speeds absorption of gas trapped behind closed airways.

Collapsed but perfused units cause shunt, and partly ventilated units cause low V/Q; together they cause hypoxemia with a normal or slightly raised PaCO₂. Diaphragm dysfunction lasts about a week after upper abdominal surgery, and tidal volume falls with the rate rising to keep minute ventilation.

*From Chapter 38 (Postoperative Atelectasis after Upper Abdominal Surgery).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every state examined, in the order it was used. The awake run lasted 2 hours; the sleep runs lasted 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Awake on room air

PaO₂ 70 mmHg, saturation 92.8%, PaCO₂ 43.1 mmHg, a rate of 23/min on 392 mL, with 53% of each breath wasted and 28% of his capacity spent on every breath. Not well, but not alarming.

### Asleep, unsupported

Everything that was marginal gets worse. The tidal volume falls from 392 to 318 mL and the dead-space fraction rises from 53% to 66%, so although he breathes faster, at 27/min, his alveolar ventilation falls: PaCO₂ rises to 50.5 mmHg. Mean saturation is 90.4% and 18% of the night is spent below 90%. His effort rises to 34% of capacity: he is working harder for less result, which is the pattern that precedes post-operative respiratory failure.

### Asleep on S/T 16 over 8 with FiO₂ 0.40

The EPAP of 8 cmH₂O holds the dependent lung open and the 8 cmH₂O of support enlarges the breath: tidal volume 499 mL, rate down to 14/min, dead-space fraction 44%. PaCO₂ falls from 50.5 to 40.5 mmHg, PaO₂ rises to 138 mmHg with a saturation of 99.1%, no time is spent below 90%, and his effort falls from 34% to 9% of capacity. The backup supplies 38% of the breaths, taking over when the opioid-blunted drive does not.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor awake and asleep on nocturnal support: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** Asleep and unsupported, the respiratory rate rises to 27/min while PaCO₂ also rises. Those usually move in opposite directions. Here the dead-space fraction reaches 66%, so the faster, smaller breaths deliver less fresh gas to the alveoli despite a minute ventilation of 8.5 L/min. A rising rate with a rising CO₂ is a sign of a failing pattern, not of a patient compensating.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values. The awake row is the mean of the last 10 minutes; the sleep rows are means of the sleeping part of the night. Machine breaths are breaths the patient did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: awake on room air | 92.8 | 70 | 43.1 | 7.35 | 23 | 392 | 28 | 0 |
| A: asleep, unsupported | 90.4 | 69 | 50.5 | 7.29 | 27 | 318 | 34 | 0 |
| Final: asleep on S/T 16/8, FiO₂ 0.40 | 99.1 | 138 | 40.5 | 7.38 | 14 | 499 | 9 | 38 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Post-operative hypoxemia is worst on the first and second nights, and episodic desaturation after major abdominal surgery is both common and largely unobserved on a general ward [1]. Squadrone and colleagues randomized patients who became hypoxemic after abdominal surgery to oxygen alone or oxygen with CPAP, and found fewer intubations and fewer infections with CPAP [2]. Where hypercapnia accompanies the hypoxemia, as in this run, a pressure difference is needed in addition to the expiratory pressure: Jaber and colleagues showed that noninvasive ventilation reduced reintubation in patients with post-operative respiratory failure after abdominal surgery [3]. The implication for the ward is the one this example is built around: the patient who looks acceptable in the evening should be assessed at night, with continuous oximetry rather than four-hourly observations.

## Ventilation strategy: key takeaways

- **The first night is the dangerous one.** Saturation fell from 92.8% awake to 90.4% asleep with 18% of the night below 90%.
- **A rising rate with a rising CO₂ means the pattern is failing.** Dead-space fraction reached 66%.
- **Use EPAP and support together.** EPAP holds the collapse open; the pressure difference restores the breath that opioids and pain have taken away.
- **Expect the backup rate to be used.** It supplied 38% of the breaths in this run.
- **Measure overnight, not four-hourly.** Episodic desaturation on a ward is invisible to intermittent observations.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. The sleep runs cover 3 hours of N2 sleep without REM, opioid effect is represented only through the reduced drive of the sleep model, and there is no mask leak. Absorption atelectasis at high inspired oxygen is not modeled.

## References

1. Rosenberg J, Wildschiødtz G, Pedersen MH, von Jessen F, Kehlet H. Late postoperative nocturnal episodic hypoxaemia and associated sleep pattern. *Br J Anaesth*. 1994;72(2):145–150. doi:10.1093/bja/72.2.145
2. Squadrone V, Coha M, Cerutti E, et al. Continuous positive airway pressure for treatment of postoperative hypoxemia: a randomized controlled trial. *JAMA*. 2005;293(5):589–595. doi:10.1001/jama.293.5.589
3. Jaber S, Lescot T, Futier E, et al. Effect of noninvasive ventilation on tracheal reintubation among patients with hypoxemic respiratory failure following abdominal surgery: a randomized clinical trial. *JAMA*. 2016;315(13):1345–1353. doi:10.1001/jama.2016.2706
