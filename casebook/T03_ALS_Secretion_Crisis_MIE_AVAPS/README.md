# Two Failures at Once in ALS: Stiffening Chest Wall and Retained Secretions

### 62-year-old, 72 kg male

## The patient

A 62-year-old man with limb-onset ALS has been on home noninvasive ventilation for six months, using it about seven hours a night. He returns with morning headaches, daytime sleepiness and a cough that no longer clears anything. His device download shows that the volume it delivers has drifted from 420 to 340 mL on unchanged settings. Two problems are moving at once, and raising the pressure treats only one of them.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

Amyotrophic lateral sclerosis (ALS) is a progressive neurodegenerative disease of the upper and lower motor neurons. Loss of lower motor neurons denervates the diaphragm, intercostal, accessory, abdominal and bulbar muscles. Respiratory failure is the usual cause of death, and noninvasive ventilation is the principal intervention that prolongs survival and improves quality of life. It is a pump failure: the gas-exchanging lung is initially normal, but the muscles that move it lose force.

The patient first compensates with a rapid, shallow breathing pattern that keeps the effort of each breath within the reduced capacity, which increases the dead-space fraction of each breath. The compensation fails first during sleep, particularly REM sleep, when accessory muscles are inhibited and the diaphragm must work alone. Renal retention of bicarbonate then resets the chemoreflex so that daytime hypercapnia is tolerated at near-normal pH.

*From Chapter 28 (Amyotrophic Lateral Sclerosis).*

Two mechanisms matter here. Chest-wall compliance falls as weakened intercostal and accessory muscles let the rib cage stiffen, and lung compliance falls as months of shallow breathing without sighs cause microatelectasis. Airway resistance rises separately, as a weak cough leaves secretions in the airways.

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. The settings at each clinic visit, in the order they were used. Each was run for 2 hours. Pressures are in cmH₂O, compliances in mL/cmH₂O and resistance in cmH₂O/L/s.*

## What happened

### Month 0: pressure support 10 over EPAP 6

With a chest wall of 45 and lungs of 90 mL/cmH₂O the respiratory system compliance is about 30 mL/cmH₂O, and airway resistance is 18 cmH₂O/L/s from retained secretions. The fixed support delivers 285 mL, under 5 mL per kg of predicted body weight. He compensates with a rate of 28/min, so PaCO₂ sits at 57.7 mmHg (pH 7.24) and SaO₂ at 90.8%. His muscles are working at 44% of what they can still produce.

### Month +3: support raised to 14

Three months later the chest wall has stiffened to 36, the lungs to 75 and resistance has risen to 24 cmH₂O/L/s. The clinic raises pressure support from 10 to 14 cmH₂O, which is the usual reaction, and the model shows why it does not work: the delivered volume falls to 136 mL, the rate rises to 35/min, PaCO₂ reaches 74.6 mmHg and SaO₂ falls to 71.1%. The extra pressure cannot reach the alveoli through narrowed airways in the short time a rate of 35 allows, and intrinsic PEEP of 4.4 cmH₂O now has to be overcome before each breath begins.

### Month +6: support raised to 18

Compliance has fallen again and resistance is 28 cmH₂O/L/s, with right lower lobe consolidation. The last practical increase in fixed pressure support changes little: volume 140 mL, rate 37/min, PaCO₂ 69.5 mmHg, SaO₂ 79.6%, intrinsic PEEP 6.6 cmH₂O. Pressure support has run out of room because the problem is no longer only the pressure.

### Month +9: cough assist, then volume-assured ventilation

Mechanical insufflation–exsufflation four times a day clears the secretions, and airway resistance falls from 28 to 10 cmH₂O/L/s. With the airways open, volume-assured pressure support at a target of 360 mL reaches that volume (360 mL) at a peak pressure of 28 cmH₂O. The rate falls to 23/min, intrinsic PEEP disappears, PaCO₂ falls to 42.7 mmHg (pH 7.36) and SaO₂ rises to 96.3%, with none of the night spent below 90%.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor at month 0 and at month +9: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers in Figure 3 and Table 1.** At months +3 and +6 the effort column exceeds 100%. That is not a tidal volume being produced beyond capacity: the column reports the pressure the respiratory controller asks for as a percentage of the pressure the weakened muscles can still generate, so a value of 655% means the demand is several times what is available. The model limits the pressure actually produced to capacity, which is why the tidal volume collapses to 136 mL instead of rising. Clinically this is a patient in extremis who would not be left on these settings for hours, and the simulated blood gas at those two visits should be read as the direction the patient is heading rather than a steady state.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. Effort is the pressure the controller requests as a percentage of what the muscles can produce. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Month 0: PS 10/EPAP 6 | 90.8 | 74 | 57.7 | 7.24 | 28 | 285 | 44 | 0 |
| Month +3: PS 14 | 71.1 | 54 | 74.6 | 7.13 | 35 | 136 | 655 | 0 |
| Month +6: PS 18 | 79.6 | 60 | 69.5 | 7.16 | 37 | 140 | 715 | 0 |
| Month +9: cough assist + AVAPS 360 mL | 96.3 | 88 | 42.7 | 7.36 | 23 | 360 | 69 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Both components of the restriction are measured phenomena. Gibson and colleagues found increased static lung recoil in neuromuscular disease, and De Troyer and colleagues showed that both lung and chest-wall compliance fall [1,2]. Cough effectiveness depends on peak cough flow; Bach and Saporito found that values below about 160 L/min predict failed extubation and decannulation, and that mechanical insufflation–exsufflation can raise flows above that threshold even in very weak patients [3]. Volume-assured pressure support raises support automatically as compliance falls, which is the difference between the month +6 and month +9 runs here. The model's month +3 and +6 states are more severe than most published clinic cohorts, where patients are not left on failing settings for three months at a time.

## Ventilation strategy: key takeaways

- **Falling delivered volume on fixed settings has two causes, not one.** Stiffening lungs and chest wall need more pressure; retained secretions need clearance. Pressure cannot fix secretions.
- **Raising pressure support can make things worse.** Between month 0 and month +3 the support rose by 4 cmH₂O and the delivered volume fell by 149 mL, because resistance and rate rose at the same time.
- **Measure cough, not just vital capacity.** Peak cough flow below about 160 L/min is the trigger for mechanical insufflation–exsufflation, before the first consolidation.
- **Clear the airway first, then set the volume.** After cough assist, the same patient reached a 360 mL target at a peak pressure of 28 cmH₂O and a PaCO₂ of 43 mmHg.
- **Volume-assured modes follow a falling compliance; fixed pressure support does not.** In progressive disease the target volume is the thing to prescribe.

## Limitations

The results are VentiVerse simulation output from one deterministic patient. Disease progression is applied as a step change at each visit rather than continuously, and the effect of cough assist is modeled as a fall in airway resistance. There is no mask leak and no infection beyond its effect on resistance and compliance.

## References

1. Gibson GJ, Pride NB, Newsom Davis J, Loh LC. Pulmonary mechanics in patients with respiratory muscle weakness. *Am Rev Respir Dis*. 1977;115(3):389–395. doi:10.1164/arrd.1977.115.3.389
2. De Troyer A, Borenstein S, Cordier R. Analysis of lung volume restriction in patients with respiratory muscle weakness. *Thorax*. 1980;35(8):603–610. doi:10.1136/thx.35.8.603
3. Bach JR, Saporito LR. Criteria for extubation and tracheostomy tube removal for patients with ventilatory failure. *Chest*. 1996;110(6):1566–1571. doi:10.1378/chest.110.6.1566
