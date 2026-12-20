# CPAP Recruits the Preterm Lung in Respiratory Distress Syndrome

### 28 weeks’ gestation, 1.0 kg infant

## The patient

An infant born at 28 weeks' gestation weighs 1.0 kg. Without surfactant, the alveoli collapse at the end of every breath and must be reopened on the next, so the infant grunts, recedes and breathes very fast with very small breaths. The static compliance of the respiratory system is 0.41 mL/cmH₂O per kg, about a third of a term infant's. This example asks what oxygen and CPAP each contribute before surfactant is given.

![Case vignette](fig_case_bw.png)

*Figure 1. The case as it opens in VentiVerse.*

## The disease

RDS is the commonest cause of respiratory failure in preterm infants. Type II pneumocytes of the immature lung produce too little surfactant, so the surface tension of the saccular lining stays high. By the Laplace relation, a small saccule with high surface tension needs a high pressure to stay open, and at end-expiration many saccules collapse. Protein-rich fluid leaks into the airspaces and forms hyaline membranes.

Compliance falls to about 0.3–0.4 mL/cmH₂O/kg, and blood flowing past unventilated units produces shunt. Lung volume is the variable that moves most: FRC rises with PEEP and after surfactant. Oxygen raises the saturation but does not reopen the lung.

*From Chapter 47 (Neonatal Respiratory Distress Syndrome).*

<div style="page-break-before:always"></div>

## The settings tried

![Settings](fig_settings.png)

*Figure 2. Every setting tried, in the order it was used. Each was run for 2 hours. Pressures are in cmH₂O.*

## What happened

### Room air

PaO₂ 63 mmHg and saturation 86.0%, with the whole run below 90%. PaCO₂ is 47.9 mmHg with a pH of 7.19, the low pH coming as much from the metabolic acidosis (bicarbonate 18 mEq/L) as from the CO₂. The infant is breathing at 72/min with a tidal volume of 5.6 mL, 5.6 mL/kg, and 69% of each breath is dead space.

### FiO₂ 0.30

The saturation rises to 91.3% and PaO₂ to 78 mmHg. The lung is unchanged, and as the hypoxic stimulus falls the rate drops from 72 to 65/min and PaCO₂ rises to 50.2 mmHg.

### Nasal CPAP 6 and 8

Holding the lung open at end-expiration reduces the work of reopening it with every breath. At CPAP 6 the effort falls from 29% to 24% of capacity, the tidal volume rises to 6.0 mL, the dead-space fraction falls to 64% and PaCO₂ falls to 45.5 mmHg. At CPAP 8 each of these moves a little further: effort 22%, dead-space fraction 62%, PaCO₂ 43.5 mmHg. Oxygenation improves less than the ventilation: PaO₂ is 76 and 75 mmHg on the same 30% oxygen. CPAP has made the lung cheaper to ventilate; it has not replaced the surfactant, and the shunt through the alveoli that remain collapsed is still there. That is the case for giving surfactant once an infant on CPAP needs more than about 30% oxygen.

<div style="page-break-before:always"></div>

## The VentiVerse model

![VentiVerse monitor](fig_monitor.png)

*Figure 3. VentiVerse monitor on room air and on nasal CPAP 8: patient, waveforms, PIP/VTE/RR, estimated blood gas and settings, about 40 seconds after each change. VentiVerse simulation output.*

**A note on the numbers.** The tidal volumes here, 5.6 to 6.1 mL, are correct for a 1 kg infant, 5.6–6.1 mL/kg. The pH of 7.19 reflects a starting bicarbonate of 18 mEq/L, a metabolic acidosis common in sick preterm infants, which no respiratory setting in this example changes. The modest gain in PaO₂ on CPAP is the expected result in surfactant deficiency, where collapse re-forms at end-expiration faster than a modest pressure can prevent it.

<div style="page-break-before:always"></div>

## Results

**Table 1. End-of-run values: means of the last 10 minutes of each run. VentiVerse simulation output.**

| Setting | SaO₂ (%) | PaO₂ (mmHg) | PaCO₂ (mmHg) | pH | RR (/min) | VT (mL) | Effort (% max) | Machine breaths (%) |
|---|---|---|---|---|---|---|---|---|
| Found: room air | 86.0 | 63 | 47.9 | 7.19 | 72 | 6 | 29 | 0 |
| A: FiO₂ 0.30 | 91.3 | 78 | 50.2 | 7.17 | 65 | 6 | 29 | 0 |
| B: nasal CPAP 6, FiO₂ 0.30 | 92.0 | 76 | 45.5 | 7.21 | 62 | 6 | 24 | 0 |
| Final: nasal CPAP 8, FiO₂ 0.30 | 92.3 | 75 | 43.5 | 7.23 | 60 | 6 | 22 | 0 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every breath after the first hour of each run. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The static compliance used here is the value Kelly and colleagues measured in preterm infants with respiratory distress syndrome [1]. Nasal CPAP started from birth is the standard of care for infants of this gestation: the SUPPORT and COIN trials found it a safe alternative to routine intubation and surfactant, with fewer infants ventilated and similar or better outcomes [2,3]. Both trials also found that a substantial proportion of infants on CPAP still needed surfactant, typically when the oxygen requirement exceeded 30–40%, which matches the finding here that CPAP improves ventilation and work but does not by itself correct the oxygenation of a surfactant-deficient lung.

## Ventilation strategy: key takeaways

- **Oxygen treats the saturation, not the collapse.** The rate fell and the CO₂ rose when the hypoxic drive was relieved.
- **CPAP lowers the cost of every breath.** Effort fell from 29% to 22% of capacity.
- **CPAP improves CO₂ more than oxygenation in surfactant deficiency.** PaCO₂ fell 6.7 mmHg; PaO₂ was unchanged.
- **Give surfactant when CPAP needs more than about 30% oxygen.** The next example in this series shows what it adds.
- **Judge volumes per kilogram.** Six millilitres is a normal breath for a 1 kg infant.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over 2-hour runs. Prong leak, mouth opening and the thermal and nutritional problems of extreme prematurity are not modeled, and recruitment is represented as a fraction of the shunt that pressure can reopen rather than as regional mechanics.

## References

1. Kelly E, Bryan H, Possmayer F, Frndova H, Bryan C. Compliance of the respiratory system in newborn infants pre- and postsurfactant replacement therapy. *Pediatr Pulmonol*. 1993;15(4):225–230. doi:10.1002/ppul.1950150407
2. SUPPORT Study Group of the Eunice Kennedy Shriver NICHD Neonatal Research Network. Early CPAP versus surfactant in extremely preterm infants. *N Engl J Med*. 2010;362(21):1970–1979. doi:10.1056/NEJMoa0911783
3. Morley CJ, Davis PG, Doyle LW, et al. Nasal CPAP or intubation at birth for very preterm infants. *N Engl J Med*. 2008;358(7):700–708. doi:10.1056/NEJMoa072788
