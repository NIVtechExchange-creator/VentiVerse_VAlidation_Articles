# When the Old Prescription Stops Working in Duchenne Muscular Dystrophy

### 30-year-old, 45 kg male


## The patient

He is the patient of Case 11, now 30 years old and 45 kg. He has used S/T NIV at IPAP 10, EPAP 4 and a backup of 10/min every night since he was 25, and it worked. Over the past few months the morning headaches have come back and he falls asleep during the day. Awake his PaCO₂ is 58 mmHg with a bicarbonate of 36.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

Nothing is wrong with the ventilator. The disease has moved on: five more years of weakness mean that the same pressure delivers less volume, and his diaphragm can no longer carry the REM sleep that it managed at 25. Ward et al. showed in neuromuscular and chest-wall disease that nocturnal hypoventilation progresses and that NIV corrects it, with deterioration when it is withheld [1]; Smith et al. described the REM-linked desaturation of Duchenne patients as strength falls [2]. The case asks for a re-prescription that keeps sleep PaCO₂ between 38 and 50 mmHg with less than 5% of sleep below 90%.

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting entered in this case, in the order it was tried. Each was run as a 6-hour night in VentiVerse, awake for the first hour and asleep for the rest.*

## What happened

### Attempt A: document the current prescription

The team first repeats a night on what he is using. Sleep PaCO₂ averaged 61.1 mmHg, peaking at 66.1; saturation averaged 92.0% with 4.3% of sleep below 90%; his effort was 61% of his maximum and he triggered 96% of breaths. The oximetry would pass many home screening rules while his CO₂ was 61. This is why a CO₂ measurement belongs in the follow-up of a neuromuscular patient.

### Attempt B: he is weaker, so give much more

The registrar raises IPAP to 14 and the backup to 14 together. Sleep PaCO₂ fell to 34.5 mmHg, below the case's lower limit of 38, and no breath was triggered by the patient. In a man whose bicarbonate is 36, driving the PaCO₂ into the 30s produces an alkalosis, poorer sleep and a loss of the drive he still has.

### Attempt C: one step up in both

IPAP 12 and backup 12 gave a sleep PaCO₂ of 54.6 mmHg, with no time below 90% and a mean saturation of 94.9%. That is better than the old prescription but above the case's target of 50, and his own triggering disappeared at this backup rate.

### Attempt D: the new support with the old backup rate

Keeping IPAP 12 and returning the backup to 10 gave a sleep PaCO₂ of 59.9 mmHg and returned 44% of breaths to the patient, at the cost of 26.5% effort. Comparing C with D separates the two changes: in this patient the backup rate did more for the sleeping CO₂ than the extra pressure support, because what fails at 30 is the drive to breathe during REM sleep, not only the strength of each breath.


## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at Attempt A: S/T 10/4, backup 10 and at Attempt C: S/T 12/4, backup 12: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 30 seconds after each setting was applied. VentiVerse simulation output.*

## Results

**Table 1. VentiVerse simulation output, 6-hour nights.** Awake values are the mean of the first hour; sleep values cover the remaining 5 hours.

| Run | IPAP/EPAP, backup | Awake PaCO₂ (mmHg) | Sleep PaCO₂ mean / peak (mmHg) | Sleep SaO₂ mean / nadir (%) | Time below 90% (%) | Triggered (%) | Sleep effort (% max) | Sleep VT (mL) |
|---|---|---|---|---|---|---|---|---|
| A | 10/4, 10 (current) | 58.2 | 61.1 / 66.1 | 92.0 / 88.8 | 4.3 | 96 | 61.2 | 223 |
| B | 14/4, 14 | 47.1 | 34.5 / 41.9 | 98.6 / 97.8 | 0 | 0 | 0 | 336 |
| C | 12/4, 12 | 57.7 | 54.6 / 58.3 | 94.9 / 93.4 | 0 | 0 | 0 | 270 |
| D | 12/4, 10 | 57.3 | 59.9 / 63.9 | 92.5 / 90.4 | 0 | 44 | 26.5 | 272 |


Against the case's criteria (sleep PaCO₂ between 38 and 50 mmHg, time below 90% under 5%), none of these four runs passed: attempt B was too low and the others too high. The case's own notes report that IPAP 12 with backup 12 gave a sleep PaCO₂ of 44.7, lower than the 54.6 of the current code. The settings between C and B, for example IPAP 13 with backup 12 or 13, are where the current model places the answer.

![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath from the second hour to the end of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. A = S/T 10/4, backup 10; B = S/T 14/4, backup 14; C = S/T 12/4, backup 12; D = S/T 12/4, backup 10. VentiVerse simulation output.*

## How this compares with real patients

In the randomized trial by Ward et al., patients with neuromuscular and chest-wall disease and nocturnal hypoventilation who were left untreated developed daytime hypercapnia, while those on NIV did not [1]. The simulated patient follows the same course across Cases 11 and 18: controlled at 25 on IPAP 10, hypercapnic at 30 on the same setting. The deepest desaturations remain tied to REM sleep, as Smith et al. observed [2].

## Ventilation strategy: key takeaways

- A prescription that worked is not a prescription that works. Reassess the night as the disease progresses.
- Normal overnight oximetry does not exclude hypoventilation. Measure CO₂.
- Change support and backup rate one at a time so that you can tell which one helped.
- In an adapted hypercapnic patient, a sleep PaCO₂ in the 30s is over-ventilation, not success.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over a single night at the simulated age of 30. Leak, mask tolerance, scoliosis, cardiomyopathy and cough efficiency were not modeled. The case's recorded answer and the current code differ, as noted above; the numbers here are from the current code.

## References

1. Ward S, Chatwin M, Heather S, Simonds AK. Randomised controlled trial of non-invasive ventilation (NIV) for nocturnal hypoventilation in neuromuscular and chest wall disease patients with daytime normocapnia. *Thorax*. 2005;60(12):1019–1024. doi:10.1136/thx.2004.037424
2. Smith PEM, Calverley PMA, Edwards RHT. Hypoxemia during sleep in Duchenne muscular dystrophy. *American Review of Respiratory Disease*. 1988;137(4):884–888.
