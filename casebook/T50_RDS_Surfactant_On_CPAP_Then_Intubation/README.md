# Surfactant on CPAP, Then Intubation: Respiratory Distress Syndrome

### 28 weeks’ gestation, 1.0 kg infant

## The patient

The same infant born at 28 weeks, weighing 1.0 kg, now stable on nasal CPAP 6 with 30% oxygen. The previous example showed that CPAP reduces the work of breathing without correcting the oxygenation of a surfactant-deficient lung. This example gives the missing substance and then compares the result with intubation and pressure-controlled ventilation.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

RDS is the commonest cause of respiratory failure in preterm infants. Type II pneumocytes of the immature lung produce too little surfactant, so the surface tension of the saccular lining stays high. By the Laplace relation, a small saccule with high surface tension needs a high pressure to stay open, and at end-expiration many saccules collapse. Protein-rich fluid leaks into the airspaces and forms hyaline membranes.

Compliance falls to about 0.3–0.4 mL/cmH₂O/kg, and blood flowing past unventilated units produces shunt. Lung volume is the variable that moves most: FRC rises with PEEP and after surfactant. Oxygen raises the saturation but does not reopen the lung.

*From Chapter 47 (Neonatal Respiratory Distress Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every step taken, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Nasal CPAP 6 with FiO₂ 0.30

PaCO₂ 45.7 mmHg, PaO₂ 76 mmHg, saturation 92.0%, a rate of 61/min and a tidal volume of 6.0 mL, which is 6.0 mL/kg. The infant uses 24% of its inspiratory capacity per breath and wastes 65% of each one.

### Surfactant, with the device unchanged

Nothing on the ventilator was touched. Surface tension falls, so the lung becomes more distensible and the alveoli stop collapsing at end-expiration. On the same CPAP 6 and the same 30% oxygen, the tidal volume rises from 6.0 to 6.4 mL, the rate falls from 61 to 55/min, the dead-space fraction falls from 65% to 60%, and the effort from 24% to 19% of capacity. PaCO₂ falls to 41.8 mmHg and PaO₂ rises from 76 to 85 mmHg. This is the response CPAP alone could not produce: the shunt through collapsed alveoli is what surfactant addresses.

### Intubated on pressure control 12 above PEEP 6

Intubation and a machine breath of 12 cmH₂O above PEEP, with 40% oxygen, give a PaO₂ of 94 mmHg and a saturation of 95.7%. The tidal volume is 6.1 mL, essentially the same volume the infant was achieving by itself after surfactant, and it is now produced by a peak pressure of 15.3 cmH₂O delivered to the airway. PaCO₂ is 44.9 mmHg, slightly higher than on CPAP after surfactant, and a small amount of trapping appears, 1.4 cmH₂O, because the inspiratory time of 0.35 s at a rate of 55/min leaves little time to breathe out.

The comparison is the point. Intubation improved the oxygenation, partly through the higher inspired oxygen, and bought no improvement in ventilation or in the size of the breath, while adding an endotracheal tube, positive pressure applied to an immature lung, and the sedation and ventilator-associated risks that come with them. That is the reasoning behind giving surfactant and returning the infant to CPAP, rather than ventilating it.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on CPAP before surfactant and after intubation: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The pH stays between 7.21 and 7.25 in every run because the starting bicarbonate is 18 mEq/L: this is a metabolic acidosis, common in sick preterm infants, and no respiratory setting corrects it. Judge the respiratory effect of each step by the PaCO₂, the tidal volume, the dead-space fraction and the effort, not by the pH.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: nasal CPAP 6, FiO₂ 0.30 | 92.0 | 76 | 45.7 | 7.21 | 61 | 6 | 24 | 0 |
| A: surfactant given | 94.8 | 85 | 41.8 | 7.25 | 55 | 6 | 19 | 0 |
| Final: intubated, pressure control 12 over PEEP 6 | 95.7 | 94 | 44.9 | 7.22 | 55 | 6 | 22 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

Kelly and colleagues measured respiratory system compliance before and after surfactant in preterm infants and found it roughly to double, which is the change this run reproduces as a larger tidal volume at the same pressure [1]. The clinical trials then established the consequence: early surfactant with rapid extubation to CPAP reduces the need for mechanical ventilation and air-leak syndromes compared with surfactant followed by continued ventilation, and the less invasive techniques of administration, through a thin catheter during spontaneous breathing, reduce bronchopulmonary dysplasia further [2,3]. Both findings rest on the observation made here: once the surfactant is given, the infant can generate an adequate breath by itself, so the ventilator adds pressure and risk without adding ventilation.

## Ventilation strategy: key takeaways

- **Surfactant treats the cause.** At unchanged pressure and oxygen, the breath grew 0.5 mL and PaO₂ rose 9 mmHg.
- **CPAP treats the collapse between breaths, not the deficiency.** That is why oxygenation improved only after surfactant.
- **Intubation added oxygen, not ventilation.** The same 6.1 mL breath, now produced by 15.3 cmH₂O of applied pressure.
- **Extubate to CPAP once the lung has surfactant.** The published benefit is fewer ventilated days and less air leak.
- **Watch expiratory time in a fast-breathing infant.** A Ti of 0.35 s at 55/min produced 1.4 cmH₂O of trapping.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. Surfactant is applied as an immediate step change in compliance and recruitable shunt rather than with its clinical time course, and the transient hypoxia and bradycardia of instillation are not modeled. Ventilator-associated lung injury, air leak and bronchopulmonary dysplasia are consequences this model does not represent, so the case understates the cost of intubation.

## References

1. Kelly E, Bryan H, Possmayer F, Frndova H, Bryan C. Compliance of the respiratory system in newborn infants pre- and postsurfactant replacement therapy. *Pediatr Pulmonol*. 1993;15(4):225–230. doi:10.1002/ppul.1950150407
2. Stevens TP, Harrington EW, Blennow M, Soll RF. Early surfactant administration with brief ventilation vs. selective surfactant and continued mechanical ventilation for preterm infants with or at risk for respiratory distress syndrome. *Cochrane Database Syst Rev*. 2007;(4):CD003063. doi:10.1002/14651858.CD003063.pub3
3. Göpel W, Kribs A, Ziegler A, et al. Avoidance of mechanical ventilation by surfactant treatment of spontaneously breathing preterm infants (AMV): an open-label, randomised, controlled trial. *Lancet*. 2011;378(9803):1627–1634. doi:10.1016/S0140-6736(11)60986-0
