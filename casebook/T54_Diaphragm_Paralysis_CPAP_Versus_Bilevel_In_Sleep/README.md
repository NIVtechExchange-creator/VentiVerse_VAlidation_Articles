# CPAP or Bilevel Support for a Paralyzed Hemidiaphragm?

### 8-year-old, 26 kg child

## The patient

The same 8-year-old with a paralyzed left hemidiaphragm, now being offered nocturnal support. The previous example established that his blood gas is nearly normal and that he pays for it with about a third of his inspiratory capacity on every breath. The question here is which device reduces that cost.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

The diaphragm is the main inspiratory muscle, and each hemidiaphragm is supplied by its own phrenic nerve. The nerve can be injured by stretch at birth, at cardiac surgery, by central lines and chest drains, and by tumors; in children cardiac surgery is the commonest cause.

A paralyzed hemidiaphragm is passive. During inspiration the falling pleural pressure pulls it up into the chest instead of pushing it down. The working hemidiaphragm, the intercostal and the accessory muscles must then produce the whole tidal volume, and part of their effort is wasted moving the paralyzed dome. Older children usually keep normal daytime gas exchange; the deficit appears in sleep, most in REM.

*From Chapter 49 (Diaphragm Paralysis in Children).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Both settings, in the order they were used. Each night lasted 4 hours, of which the last 3 were asleep. Pressures are in cmH₂O.*

## What happened

### Nasal CPAP 5 asleep

PaCO₂ 45.4 mmHg, saturation 94.7%, tidal volume 143 mL at a rate of 23/min, with 30% of capacity spent on each breath and a dead-space fraction of 49%. These are the same numbers the unsupported night produced. The airway was not closing, so the pressure that holds an airway open has nothing to do, and a constant pressure cannot take over the work of a muscle: inspiration and expiration are assisted equally, which is to say not at all.

### S/T 12 over 4 with a backup of 18 asleep

Eight cmH₂O of pressure difference raises the tidal volume from 143 to 167 mL, back to the awake value, and lowers the rate from 23 to 20/min. PaCO₂ falls to 42.1 mmHg and the dead-space fraction to 42%. The change that matters most is in the effort: from 30% to 11% of capacity, a reduction of about two thirds, with the backup rate supplying 48% of the breaths. Minute ventilation is the same in both runs, 3.3 and 3.3 L/min; the difference is who is doing the work and how the air is divided.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on CPAP and on S/T: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The blood gas improvement here is small, 3.2 mmHg of PaCO₂, because the gas was nearly normal before treatment. In muscle weakness the endpoint is the work of breathing, not the gas: the result worth reporting in this run is the fall in effort from 30% to 11% of capacity, which is what lets a child sleep through the night and conserve reserve for illness and growth.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the sleeping part of each night. Machine breaths are breaths the child did not trigger. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: asleep on nasal CPAP 5 | 94.7 | 80 | 45.4 | 7.34 | 23 | 143 | 30 | 0 |
| Final: asleep on S/T 12/4, backup 18 | 95.5 | 81 | 42.1 | 7.37 | 20 | 167 | 11 | 48 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The distinction demonstrated here, between a pressure that splints an airway and a pressure difference that replaces muscle work, is the basis of the recommendation that neuromuscular and diaphragmatic weakness be treated with bilevel support rather than CPAP, unless obstructive apnea coexists [1]. In children with diaphragm weakness, nocturnal noninvasive ventilation improves gas exchange and sleep quality, and a backup rate is advised because weak patients trigger unreliably in sleep [2]. Where a hemidiaphragm remains paralyzed in a child who cannot be weaned, plication is the surgical alternative, and the decision rests on the same functional measures used here rather than on imaging alone [3].

## Ventilation strategy: key takeaways

- **CPAP does not unload a weak muscle.** Effort was 30% of capacity on CPAP 5, unchanged from no device.
- **The pressure difference is the treatment.** Eight cmH₂O cut the effort to 11% and restored the awake tidal volume.
- **Judge success by the work, not the gas.** PaCO₂ moved 3.2 mmHg while the work fell by two thirds.
- **Set a backup rate.** It supplied 48% of the breaths; weak patients trigger unreliably asleep.
- **Keep EPAP low unless the airway obstructs.** Here 4 cmH₂O sufficed, leaving the pressure budget for support.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over nights of 3 sleeping hours in N2, without REM. The paralysis is modeled as reduced inspiratory capacity with a position effect rather than as paradoxical hemidiaphragm movement, and mask leak, arousals and sleep quality are not represented.

## References

1. Hull J, Aniapravan R, Chan E, et al. British Thoracic Society guideline for respiratory management of children with neuromuscular weakness. *Thorax*. 2012;67(Suppl 1):i1–i40. doi:10.1136/thoraxjnl-2012-201964
2. Mellies U, Ragette R, Dohna Schwake C, Boehm H, Voit T, Teschler H. Long-term noninvasive ventilation in children and adolescents with neuromuscular disorders. *Eur Respir J*. 2003;22(4):631–636. doi:10.1183/09031936.03.00044303a
3. Joho-Arreola AL, Bauersfeld U, Stauffer UG, Baenziger O, Bernet V. Incidence and treatment of diaphragmatic paralysis after cardiac surgery in children. *Eur J Cardiothorac Surg*. 2005;27(1):53–57. doi:10.1016/j.ejcts.2004.10.002
