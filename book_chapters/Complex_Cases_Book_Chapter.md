# Complex Cases: When the Usual Settings Fail

<div class="kpbox" markdown="1">

**Key points**

- A complex case is a built-in preset whose mechanics or control of breathing are changed so that the usual ventilator settings do not reach the clinical goal. The user has to find the setting that works, and the simulator judges the result only by the physiology: PaCO₂, pH, oxygenation, pressures and event indices.
- Ten presets are in the Complex category: three Cheyne–Stokes presets (adult, child, preterm), treatment-emergent central apnea (TECSA), bronchopleural fistula (BPF), obese ARDS, severe metabolic acidosis, ARDS in pregnancy, infant abdominal compartment syndrome and early single-lung transplant for emphysema.
- Every case is built from ordinary ventilator settings. Therapies that need other equipment (added dead space, CO₂ gas, independent lung ventilation, ECMO, endobronchial valves, surgical decompression, native-lung volume reduction) are described but not simulated.
- Each case is compared with a published case or series. The simulator reaches the published conclusion in every case, and the numbers that do not match are reported, not tuned away.
- Both adaptive servo-ventilation (ASV) controllers are generic. They are built on assumptions from published descriptions and are not the ResMed or Philips algorithms.

</div>

## 1. What makes a case complex

Most presets in VentiVerse respond to settings in the expected way: more support lowers PaCO₂, more PEEP and FiO₂ raise PaO₂, and a lung-protective setting is also a safe one. A complex case adds one mechanism that breaks that expectation. In a heart-failure patient with Cheyne–Stokes respiration, CPAP and oxygen leave the oscillation running because the instability is in the controller, not the airway. In a patient with a bronchopleural fistula, more pressure delivers less ventilation because the extra gas leaves through the fistula. In severe metabolic acidosis, a "normal" minute ventilation after intubation removes the respiratory compensation that was keeping the patient alive.

The cases were chosen with three rules:

1. **A published case or series exists** with numbers that the simulator can be compared with.
2. **The solution uses ordinary ventilator settings**: mode, pressures, volumes, rate, timing, FiO₂, backup rate or chest-drain suction. Cases whose treatment needs other equipment are described in Section 8 and not built.
3. **Nothing is scripted.** The preset changes the patient, not the outcome. A correct setting works because the model's physiology responds to it, and a wrong one fails for the same reason.

Complex presets are not teaching or skill-practice cases. They have no pass criteria and no hints; they are patients.

## 2. How the cases are simulated

Each complex preset is an ordinary VentiVerse phenotype (mechanics, gas exchange, muscle capacity, control of breathing and metabolism) plus one or more of the engine extensions in Table 1. The extensions are switched on only by the preset fields named in the table, so every other preset runs exactly as before. This was checked with a seeded regression: 13 unrelated presets (adult, child, infant and preterm) run spontaneously and in volume control gave identical breath counts, ventilation, PaCO₂, PaO₂ and peak pressure before and after the extensions were added.

*Table 1. Engine extensions used by the complex cases.*

| Extension | What it does | Preset field | Cases |
|---|---|---|---|
| Chemoreflex override | Replaces the peripheral weight, delays and lags of the sensed PCO₂ (Chapter 8) | `chemFp, chemTp, chemTc, chemtc` | Cheyne–Stokes, TECSA |
| Upper-airway collapse | Sleep-dependent pharyngeal critical pressure (Pcrit) and upstream resistance | `uaPcrit, uaRus` | TECSA |
| ASV mode | Two generic servo controllers (Section 3.3) | mode setting | Cheyne–Stokes, TECSA |
| Fistula leak | Pressure-dependent leak from the alveolar compartment to the chest drain | `bpfK, bpfSuct` | BPF |
| Pleural-pressure offset | Raises pleural and esophageal pressure; moves the recruitment thresholds by the same amount; shows P<sub>L,ee</sub> and P<sub>L,ei</sub> | `pplOff` | Obese ARDS, infant ACS |
| Acid–base drive | Low bicarbonate, renal compensation off, higher pH gain | `hco3, phgain, renalOff` | Metabolic acidosis |
| Pregnancy physiology | Female, higher VO₂, HCO₃⁻ 20 mmol/L, stiff chest wall, lower FRC | `sex, vo2, hco3, Ccw, frcP` | Pregnancy ARDS |
| Two lungs | Slow compartment = native lung (compliance share above 50%), per-lung perfusion, graft compression by native trapped gas (assumption) | `sfMax, sltQn, sltKc` | Single-lung transplant |

### 2.1 Success is judged on physiology

The simulator does not check which mode the user chose. A case is solved when the physiological target is met: an apnea–hypopnea index (AHI) below 5/h in a sleep case, a pH and PaCO₂ in the target range, adequate oxygenation with acceptable transpulmonary pressure, or a smaller fistula leak. Two different settings that reach the same physiology are equally correct.

### 2.2 Simulation protocol

Sleep cases were run for 8 h (2 h awake, then 6 h of sleep). Events were scored from the simulated breaths and saturation with the same rules as the other sleep presets: an event is a fall in breath ventilation below 70% of the baseline for at least 10 s during sleep; it is an apnea if most of its breaths are below 20% of the baseline, and a hypopnea if it is followed by a desaturation of at least 3%. Ventilated ICU cases were run for 15 min in volume or pressure control with the patient sedated, and the last 5 min were averaged. All runs used the browser version of the simulator.

## 3. Cheyne–Stokes respiration in heart failure

### 3.1 The clinical problem

Cheyne–Stokes respiration (CSR) is a crescendo–decrescendo pattern of breathing alternating with central apnea. In heart failure it comes from a high loop gain: the ventilatory response to CO₂ is about twice normal (5.1 ± 3.1 against 2.1 ± 1.0 L/min/mmHg in Javaheri 1999, n = 20), PaCO₂ sits close to the apneic threshold, and the long lung-to-chemoreceptor circulation time delays the feedback [1,2]. The cycle is long: 59.0 ± 4.9 s in heart failure, with a lung-to-ear circulation time of 24.3 ± 2.0 s [3]. Because the instability is in the controller, treatments aimed at the airway help only partly. In Teschler 2001 (n = 14), AHI was 44.5/h untreated, 28.2/h on oxygen, 26.8/h on CPAP, 14.8/h on bilevel and 6.3/h on ASV [4]. ASV is contraindicated in heart failure with reduced ejection fraction (LVEF ≤ 45%) after SERVE-HF, where it controlled events (AHI 6.6/h at 12 months) but raised all-cause mortality (hazard ratio 1.28, 95% CI 1.06–1.55) [5].

![Plate 1](fig_cc/cc_csr_plate.png)

*Plate 1. Cheyne–Stokes respiration as a high-loop-gain oscillation: a high CO₂ sensitivity and a slow lung-to-chemoreceptor circulation make ventilation overshoot (A, B); ASV support opposes the patient's swings (C). Traces are schematic, not VentiVerse runs or clinical recordings. AI-generated educational schematic, not a clinical image.*

### 3.2 How the preset is built

The adult preset "Cheyne-Stokes (CHF / post-stroke)" has a CO₂ drive gain 2.5 times normal (d<sub>g</sub> = 10, against 4 in the Normal adult; Javaheri measured 2.4 times), a peripheral weight of 0.75, peripheral and central delays of 24 and 30 s with a 40-s central lag, and HCO₃⁻ 24 mmol/L. These give an awake PaCO₂ of 36.6 mmHg: the patient is hypocapnic and sleeps close to the apneic threshold, as in heart failure with central apnea [1,9]. The child (CNS tumor or AVM) and preterm (immature CNS) presets use the same mechanism with age-appropriate values; they have not been recalibrated against published cases.

### 3.3 The two generic ASV controllers

VentiVerse has two ASV controllers. Both are generic educational implementations built on assumptions from published descriptions; neither is the ResMed or Philips algorithm, which have not been published.

- **ResMed-style (minute-ventilation target).** The target is 90% of the average minute ventilation over the last 3 min. After each breath the 12-s average ventilation is compared with the target, and pressure support (PS) changes by 0.8 cmH₂O per L/min of error, by at most 3 cmH₂O per breath, between PSmin 3 and PSmax 10 cmH₂O. This follows the AutoSet CS description in Teschler 2001 [4].
- **Philips-style (in-breath peak-flow target).** The target is a fraction of the average peak inspiratory flow over the last 4 min. During each inspiration, if flow is still below target, pressure keeps rising within that breath up to PSmax; the backup rate is automatic. With a 90% target the controller hyperventilated the patient (awake PaCO₂ 29 mmHg) because each boosted breath raised the average it was tracking, so the default target is 70%. That value is a model assumption, not a manufacturer setting. The description follows Javaheri 2011, where the original and Advanced autoSV devices lowered AHI from 53 ± 23 untreated and 35 ± 20 on CPAP to 10 ± 10 and 6 ± 6/h [6].

### 3.4 What the simulator shows

*Table 2. Cheyne–Stokes (adult) in 8-h runs compared with Teschler 2001.*

| Treatment | Model AHI (/h) | Published AHI (/h) [4] |
|---|---|---|
| Untreated | 39.1 | 44.5 |
| Oxygen, FiO₂ 0.28 | 36.8 | 28.2 |
| CPAP 9 cmH₂O | 37.3 | 26.8 |
| Bilevel 8.5/3, no backup rate | 35.4 | 14.8 |
| ASV, ResMed-style | 0.0 | 6.3 |
| ASV, Philips-style, 70% target | 1.0 | — |
| Ventilator capture, S/T 10/5, backup 16 | 0.0 | — |

The untreated preset matches the published phenotype: cycle length 61 s (Hall: 59.0 ± 4.9 s), awake hypocapnia, central events and worse breathing in NREM than REM sleep. The simulator also reaches the clinical conclusion that ASV, or **ventilator capture** with a backup rate set just above the spontaneous rate, abolishes the oscillation while oxygen and CPAP alone do not. Capture works because timed breaths keep ventilation going through the period in which the controller would otherwise stop; Fietze 2008 found that S/T bilevel and ASV both reduced the CSR index (32.3 ± 16.2 to 13.6 ± 13.4/h, n = 30 at 6 weeks) [7].

**Where the model fails.** Oxygen, CPAP and bilevel without a backup rate barely help in the model, whereas they help partly in Teschler 2001 and substantially in Köhnlein 2002, where CPAP 8.5 and bilevel 8.5/3 lowered AHI from 26.7 ± 10.7 to 7.7 ± 5.6 and 6.5 ± 6.6/h over 14 days (n = 16) [8]. The published benefit of CPAP is thought to come partly from lower cardiac filling pressures, lung water and circulation time [9]. None of these heart–lung effects is in the model. ASV is also better in the model (AHI 0) than in the published studies (6.3/h), because the simulated patient has no leak, arousal-driven events or obstruction under ASV.

## 4. Treatment-emergent central sleep apnea

### 4.1 The clinical problem

Some patients with obstructive sleep apnea (OSA) develop central apnea when CPAP opens the airway. In Javaheri 2009, 84 of 1,286 patients (6.5%) had a central apnea index ≥ 5/h on CPAP; 42 returned for a second titration, and central apnea had resolved in 33 of them [10]. Persistent TECSA is treated with ASV or a backup rate [11].

### 4.2 How the preset is built

The preset combines the high-loop-gain controller of the Cheyne–Stokes preset (with a lower CO₂ gain, d<sub>g</sub> = 3) with a collapsible upper airway (Pcrit −5 cmH₂O, upstream resistance 12 cmH₂O/L/s). Untreated, obstruction limits ventilation and damps the oscillation. CPAP removes the obstruction and exposes the unstable controller.

### 4.3 What the simulator shows

*Table 3. TECSA, 8-h runs.*

| Treatment | AHI (/h) | Central apnea index (/h) | Sleep PaCO₂ (mmHg) |
|---|---|---|---|
| Unsupported | 32.9 | 8.7 | 46.3 |
| CPAP 10 | 12.8 | 10.1 | 45.2 |
| ASV, ResMed-style | 0 | 0 | 43.2 |
| S/T capture | 0 | 0 | 40.8 |

Untreated events are mostly obstructive, and on CPAP most remaining events are central with a central apnea index above 5/h, which meets the definition of TECSA. ASV and S/T capture both abolish the events. **Where the model fails:** the model has no adaptation over weeks, so it cannot show the spontaneous resolution that occurred in 33 of 42 patients in Javaheri 2009 [10]. The simulated patient represents the persistent minority.

## 5. Bronchopleural fistula

### 5.1 The clinical problem

A bronchopleural fistula (BPF) connects the airways to the pleural space. Gas that enters the fistula leaves through the chest drain, so part of each breath never takes part in gas exchange, and the leak grows with airway pressure and chest-drain suction. The concise review by Grotberg et al. (2021) found the same themes across case reports: lower peak inspiratory pressure, lower tidal volume, lower PEEP, shorter inspiratory time and lower rate, while limiting negative intrapleural pressure, reduce flow across the fistula. Lung isolation, independent lung ventilation (ILV), ECMO and endobronchial valves are reserved for refractory cases [12,13].

![Plate 2](fig_cc/cc_bpf_plate.png)

*Plate 2. Bronchopleural fistula: gas leaves the airway through the fistula into the pleural space and out through the chest drain, bubbling through the water seal of a three-chamber drainage unit with regulated suction. AI-generated educational schematic, not a clinical image.*

### 5.2 How the preset is built

The preset "Bronchopleural fistula (ARDS, chest drain)" is the moderate ARDS phenotype with a fistula on the alveolar compartment. Flow through the fistula is

\[ Q_f = K_f \sqrt{\max\left(0,\; P_{\mathrm{alv}} + P_{\mathrm{suct}}\right)} \]

where P<sub>alv</sub> is alveolar pressure above atmosphere (the pressure difference across the fistula, because the pleural side is held at drain pressure), P<sub>suct</sub> is the chest-drain suction (20 cmH₂O in the preset) and K<sub>f</sub> = 0.012 L/s/cmH₂O<sup>½</sup>. The leaked volume is removed from the lung during the whole cycle, so PEEP drives leak in expiration as well as inspiration. The preset loads as a sedated, intubated patient in volume control (VT 420 mL, RR 24, PEEP 14, Ti 1.0 s, FiO₂ 0.6). The volume-control servo measures inspired volume at the airway, as a ventilator does, so it delivers the set volume but cannot replace the gas lost through the fistula. The mechanics panel shows three volumes: VTi at the airway (the set volume), the volume reaching the lung, and the BPF leak (inspired minus expired volume, in mL and as a percentage of VTi). The chest drain is an adjunct therapy: suction can be set from 0 to 40 cmH₂O or switched to water seal (suction off).

### 5.3 What the simulator shows

*Table 4. BPF in volume control, intubated and sedated, FiO₂ 0.6, 3-h runs (values from the last 20 min).*

| Settings | Leak (mL/breath) | Volume reaching the lung (mL) | PaCO₂ (mmHg) | pH | SaO₂ (%) |
|---|---|---|---|---|---|
| Preset: VT 420, RR 24, PEEP 14, Ti 1.0 s, suction 20 | 176 | 324 | 111.7, still rising | 6.97 | 92.5 |
| Preset settings, water seal | 120 | 365 | 72.1 | 7.15 | 92.4 |
| VT 420, RR 24, PEEP 6, Ti 0.8 s, suction 20 | 156 | 332 | 78.1 | 7.12 | 93.7 |
| VT 420, RR 20, PEEP 6, Ti 0.8 s, water seal | 100 | 367 | 66.4 | 7.18 | 93.9 |
| VT 500, RR 24, PEEP 6, Ti 0.8 s, suction 20 | 158 | 416 | 42.1 | 7.37 | 94.2 |
| VT 520, RR 24, PEEP 6, Ti 0.8 s, suction 20 | 159 | 437 | 37.2 | 7.42 | 94.3 |
| VT 520, RR 24, PEEP 6, Ti 0.8 s, water seal | 93 | 481 | 30.0 | 7.52 | 94.4 |

With ARDS-style settings, 35% of each breath leaves through the fistula and PaCO₂ keeps rising for hours; the 15-minute values (about 60 mmHg) that an impatient user sees are far from steady state. Lower PEEP and a shorter inspiratory time reduce the leak by about 20 mL per breath, and water seal reduces it by a further 40–60 mL, but neither is enough on its own: the volume reaching the lung stays near 330–370 mL and PaCO₂ settles at 66–78 mmHg. The case is solved by combining the leak-reducing settings with a larger set volume. At PEEP 6 and Ti 0.8 s the leak hardly grows when VT is raised from 420 to 520 mL, so the extra volume reaches the lung and PaCO₂ falls to 37 mmHg; with water seal it falls to 30 mmHg, and VT can be lowered again. Oxygenation is kept at PEEP 6 (SaO₂ 94%). This matches the review's priorities — minimize the pressure across the fistula and the suction on the drain [12] — with one difference: the published advice is to lower tidal volume and accept hypercapnia, whereas in the model the volume lost to the fistula must be replaced to keep PaCO₂ under control. **Where the model fails:** gas leaving through the fistula carries CO₂, but that CO₂ elimination is not computed, so the model probably overstates the CO₂ cost of the leak and the need to raise VT. ILV is not built (Section 10).

## 6. Obese ARDS: PEEP set by esophageal pressure

### 6.1 The clinical problem

Obesity raises pleural pressure, so a PEEP that is adequate in a lean patient leaves the dependent lung collapsed. In Fumagalli 2019 (n = 14, obese ARDS), PEEP set by the ARDSNet table (13 ± 1 cmH₂O) left the end-expiratory transpulmonary pressure negative (−5 ± 5 cmH₂O); after a recruitment maneuver, PEEP titrated to the best compliance was 21 ± 4 cmH₂O and P/F rose from 194 ± 111 to 329 ± 82 [14]. De Santis Santiago 2021 (n = 21, BMI 57 ± 12 kg/m²) found the best PEEP after recruitment to be 8 cmH₂O (95% CI 7–10) above the ARDSNet table, with better oxygenation and no hemodynamic impairment [15]. A lung rescue team using this approach was associated with lower 28-day mortality (16% against 31%) [16]. In a published case, a 31-year-old man with refractory hypoxemia improved after recruitment and decremental PEEP and was extubated from a PEEP of 22 cmH₂O [17].

![Plate 3](fig_cc/cc_obese_plate.png)

*Plate 3. Esophageal pressure as a surrogate of pleural pressure in obese ARDS. The pressures drawn are those of the preset at PEEP 22 (Table 5): transpulmonary pressure +2.6 cmH₂O at end-expiration and +13.3 cmH₂O at end-inspiration. Time axis not to scale. AI-generated educational schematic, not a clinical image.*

### 6.2 How the preset is built

The preset "Obese ARDS (BMI 40 — P/F 120)" loads as a sedated, intubated patient in volume control (VT 420 mL, RR 24, PEEP 13, Ti 0.9 s) and carries a pleural-pressure offset of 11.5 cmH₂O. Anatomic dead space is set from predicted body weight (about 2.2 mL/kg PBW, 145 mL), not actual weight; an earlier version scaled it to 115 kg (253 mL), which made the patient impossible to ventilate at steady state. The offset is added to the simulated esophageal pressure, and the lower and upper recruitment thresholds are defined as transpulmonary pressures and shifted up by the same amount. The monitor shows two values from the simulated esophageal balloon (passive estimates):

\[ P_{L,ee} = \mathrm{PEEP_{tot}} - P_{es,ee}, \qquad P_{L,ei} = P_{\mathrm{plat}} - P_{es,ei} \]

\[ P_{es} = P_{\mathrm{rel}} + P_{\mathrm{off}} + k_L\,P_{\mathrm{aw}}, \qquad k_L = \frac{C_L}{C_L + C_{cw}} \]

where P<sub>rel</sub> is the postural esophageal baseline (3.3 cmH₂O supine), P<sub>off</sub> the obesity offset and k<sub>L</sub> the fraction of airway pressure transmitted to the pleura. With the offset the oxygenation at the old settings is unchanged; the offset only makes the pleural pressure, and the PEEP needed to overcome it, visible.

### 6.3 What the simulator shows

*Table 5. Obese ARDS, volume control 420 mL × 24, FiO₂ 0.70, sedated, compared with Fumagalli 2019. Oxygenation and pressures from 3-h runs.*

| PEEP (cmH₂O) | P/F | P<sub>plat</sub> | P<sub>L,ee</sub> | P<sub>L,ei</sub> | Cardiac output (L/min) |
|---|---|---|---|---|---|
| 8 | 97 | 23.0 | −7.9 | 2.7 | 3.32 |
| 13 (ARDSNet) | 96 | 28.6 | −3.7 | 7.0 | 2.78 |
| 18 | 107 | 33.4 | −0.1 | 10.5 | 2.64 |
| 22 | 112 | 37.0 | 2.6 | 13.3 | 2.62 |
| 26 | 114 | 40.8 | 5.5 | 16.2 | 2.66 |
| Recruitment (40 cmH₂O, 40 s), then 22 | 137 | 37.0 | 2.6 | 13.3 | 2.66 |

At ARDSNet PEEP the end-expiratory transpulmonary pressure is −3.7 cmH₂O, against −5 ± 5 in Fumagalli 2019. It becomes positive between PEEP 18 and 22, as in the published titration (21–22 ± 3–4). The case forces a decision that the usual rules get wrong: at PEEP 22 the plateau pressure is 36 cmH₂O, above the usual limit of 30, but the end-inspiratory transpulmonary pressure is only 13.3 cmH₂O because most of the airway pressure is spent on the chest wall. A plateau limit of 30 would therefore block the PEEP that works. The case also has a CO₂ problem that appears only after hours: at 420 mL × 24, PaCO₂ rises slowly to 68–70 mmHg by 6 h at both PEEP 13 and 22; at a rate of 30 it settles at 54–56 mmHg.

**Where the model fails.** The oxygenation gain is smaller than published: P/F rises by 17% from PEEP 13 to 22 (published +29% for the incremental trial) and by 43% after recruitment (published +70%). Cardiac output falls by 6% from PEEP 13 to 22, whereas De Santis Santiago found no hemodynamic impairment [15]; the model's venous-return effect of PEEP is not reduced by the high pleural pressure of obesity.

## 7. Severe metabolic acidosis at intubation

### 7.1 The clinical problem

A patient with severe metabolic acidosis keeps pH survivable with a very large minute ventilation. After intubation, a ventilator set to a "normal" tidal volume and rate removes that compensation and pH falls within minutes. In Stolbach 2008, 11 salicylate-poisoned patients were ventilated; all 7 with post-intubation blood gases had pH below 7.4, 5 of 6 had PCO₂ above 50 mmHg, 2 died within 3 h of intubation, and the three worst outcomes deteriorated within hours [18]. Capone 2020 described a 58-year-old man with pH 6.8, hypocapnia and hypotension on vasopressors, intubated after ketamine with spontaneous breathing preserved; the authors note that about 30% of critically ill patients have cardiovascular collapse after intubation [19].

### 7.2 How the preset is built

The preset "Severe metabolic acidosis (salicylate, intubation)" is the Normal adult with HCO₃⁻ 8 mmol/L, renal compensation switched off, a pH drive gain of 0.5 cmH₂O per 0.01 pH unit (twice the default) and VO₂ raised by 60% (372 mL/min) to represent salicylate uncoupling. The pH gain was set so that spontaneous PaCO₂ follows Winter's formula (expected PaCO₂ = 1.5 × HCO₃⁻ + 8 ± 2): at HCO₃⁻ 6, 8 and 12 mmol/L the model gave 20.3, 22.8 and 27.7 mmHg against 17, 20 and 26. At the default gain of 0.25 it gave 22.3, 24.5 and 29.0, too high.

### 7.3 What the simulator shows

*Table 6. Severe metabolic acidosis, intubated and sedated except where stated, 3-h runs.*

| Setting | Set minute ventilation (L/min) | PaCO₂ (mmHg) | pH |
|---|---|---|---|
| Spontaneous breathing on CPAP 5, not sedated | — | 21.6 | 7.18 |
| VC 450 mL × 14 ("normal") | 6.3 | 49.0 | 6.83 |
| VC 550 mL × 30 | 16.5 | 18.8 | 7.24 |
| VC 600 mL × 34 | 20.4 | 15.2 | 7.33 |

The simulator reaches the published conclusion: conventional settings make the patient profoundly acidemic (pH 6.83), with a PaCO₂ of 49 mmHg, close to the values above 50 mmHg in 5 of 6 Stolbach patients [18]. pH is restored only when the ventilator provides a minute ventilation of the order the patient generated before intubation; 16.5 L/min already gives a pH above the pre-intubation value, because a controlled tidal volume of 550 mL has a smaller dead-space fraction than the patient's own breathing. **Where the model fails:** the model has no salicylate kinetics, no lactate and no effect of pH on the circulation, so the hemodynamic collapse that Capone describes cannot occur.

## 8. ARDS in pregnancy

### 8.1 The clinical problem

Progesterone raises ventilatory drive in pregnancy, and the normal maternal PaCO₂ is 28–32 mmHg with renal compensation to a bicarbonate of about 18–21 mmol/L. A PaCO₂ of 40 mmHg, normal outside pregnancy, is therefore an acidosis in a pregnant patient, and it also narrows the maternal–fetal CO₂ gradient. Maternal oxygenation is usually kept higher than in other adults (commonly PaO₂ ≥ 70 mmHg or SpO₂ ≥ 95%) to protect the fetus, while the enlarged uterus stiffens the chest wall and lowers FRC [20]. Published cases range from recovery after 10 days of ventilation for COVID-19 ARDS at 23.5 weeks, with delivery of a healthy infant at 33.4 weeks [21], to ECMO for H1N1 ARDS at 20 weeks with fetal loss on day 7 [22].

### 8.2 How the preset is built

"Pregnancy ARDS (30 weeks)" is the moderate ARDS phenotype in a 30-year-old woman (80 kg, 165 cm) with HCO₃⁻ 20 mmol/L, VO₂ raised by 30%, chest-wall compliance 65% of normal and FRC 80% of normal. Anatomic dead space is set from body size before pregnancy (1.6 mL/kg, 128 mL) and alveolar dead space at 0.6 mL/kg, which gives a physiological dead space of about 200 mL at a tidal volume of 400 mL. The fetus is not modeled.

### 8.3 What the simulator shows

*Table 7. Pregnancy ARDS, volume control, intubated and sedated, 3-h runs.*

| Settings | PaCO₂ (mmHg) | pH | PaO₂ (mmHg) | SaO₂ (%) | P<sub>plat</sub> | P<sub>L,ei</sub> |
|---|---|---|---|---|---|---|
| VT 340 (6 mL/kg PBW) × 16, PEEP 10, FiO₂ 0.6 | 66.3 | 7.11 | 65.4 | 91.7 | 22.3 | 14.8 |
| VT 400 × 16, PEEP 10, FiO₂ 0.6 | 51.1 | 7.22 | 66.9 | 92.2 | 24.4 | 16.5 |
| VT 400 × 26, PEEP 10, FiO₂ 0.6 | 33.4 | 7.39 | 62.0 | 91.7 | 25.1 | 17.1 |
| VT 400 × 32, PEEP 10, FiO₂ 0.6 | 28.2 | 7.46 | 60.6 | 91.9 | 26.2 | 18.0 |
| VT 400 × 32, PEEP 16, FiO₂ 1.0 | 28.7 | 7.46 | 78.8 | 96.1 | 32.3 | 22.9 |
| VT 400 × 32, recruitment then PEEP 16, FiO₂ 0.8 | 28.8 | 7.45 | 85.8 | 95.9 | 32.3 | 22.9 |

The usual ARDS settings leave the patient with a PaCO₂ of 51–66 mmHg and a pH of 7.11–7.22, an acidosis that would be accepted in other adults but not here. The user has to raise the rate to 26–32/min to bring PaCO₂ into the pregnancy range of 28–33 mmHg, and then use recruitment and a PEEP of 16 cmH₂O to bring PaO₂ above 70 mmHg; the plateau pressure of 32 cmH₂O is partly due to the stiff chest wall, as the end-inspiratory transpulmonary pressure of 23 cmH₂O shows. **Where the model fails:** there is no fetal compartment, no aortocaval compression and no effect of position, so fetal oxygen delivery and the benefit of left lateral tilt or prone positioning cannot be shown.

## 9. Infant abdominal compartment syndrome

### 9.1 The clinical problem

Intra-abdominal hypertension pushes the diaphragm into the chest, stiffens the chest wall and raises pleural pressure. In the case reported by Fu and Luo (2024), an infant with abdominal compartment syndrome (ACS) could not be ventilated after induction and intubation, any ventilator management was ineffective, and ventilation resumed only after emergency abdominal decompression. The authors conclude that decompression is the primary treatment [23].

![Plate 4](fig_cc/cc_acs_plate.png)

*Plate 4. Infant abdominal compartment syndrome before (A) and after (B) decompressive laparotomy. The surgery is not simulated; the simulator represents decompression by restoring the chest-wall compliance to normal (Section 9.2). AI-generated educational schematic, not a clinical image.*

### 9.2 How the preset is built

"Abdominal compartment syndrome (infant)" (Infant category) is a 7-kg, 6-month-old infant with chest-wall compliance 12% of normal, a pleural-pressure offset of 5 cmH₂O, a shunt fraction of 0.30 and pressure-dependent recruitment. Decompression is represented by restoring the chest-wall compliance to normal.

### 9.3 What the simulator shows

*Table 8. Infant ACS, intubated (ETT 4.0) and sedated, RR 30, Ti 0.6 s, FiO₂ 0.6, 3-h runs.*

| Settings | VT (mL) | PaCO₂ (mmHg) | pH | P<sub>plat</sub> | P<sub>L,ei</sub> |
|---|---|---|---|---|---|
| PC 15 above PEEP 5 (PIP 20) | 40 | 80.1 | 7.11 | 19.8 | −3.1 |
| PC 20 above PEEP 10 (PIP 30) | 53 | 42.4 | 7.37 | 29.7 | −0.5 |
| PC 25 above PEEP 12 (PIP 37) | 66 | 29.5 | 7.52 | 36.4 | 1.2 |
| VC 56 mL (8 mL/kg), PEEP 10 | 56 | 39.0 | 7.40 | 30.8 | −0.3 |
| After decompression, PC 15 above PEEP 5 | 71 | 25.4 | 7.59 | 16.3 | 6.5 |

With a typical infant pressure limit the tidal volume is about 6 mL/kg and the infant becomes severely hypercapnic (PaCO₂ 80 mmHg). Adequate ventilation needs a peak pressure of about 30 cmH₂O, and the end-inspiratory transpulmonary pressure shows that this pressure is spent on the chest wall, not the lung. When the abdomen is decompressed the same low settings deliver 71 mL (10 mL/kg) and PaCO₂ falls to 25 mmHg, so pressure must be lowered at once. **Where the model fails:** the model never reaches the complete ventilation failure of the published case, oxygenation stays good (PaO₂ about 190–220 mmHg), recruitment is keyed to airway pressure so decompression lowers the recruited fraction, and the effect of intra-abdominal pressure on venous return is not modeled. The case shows why the pressures must be high and why they must come down after decompression; it does not show that decompression is the only treatment.

## 10. Early single-lung transplant for emphysema

### 10.1 The clinical problem

![Plate 5](fig_slt/slt_plate1.png)

*Plate 5. Single-lung transplant for emphysema: the early stable state (left) and progressive native-lung hyperinflation with graft compression and mediastinal shift (right). AI-generated educational schematic, not a clinical image.*

After single-lung transplantation for emphysema the two lungs share one airway and one ventilator but have opposite mechanics. The native lung is highly compliant and empties slowly; the graft is normal or stiff and receives most of the pulmonary blood flow, 83 ± 8% at rest in stable recipients [28]. Positive pressure goes preferentially to the native lung, which traps gas, shifts the mediastinum and compresses the graft. Acute native-lung hyperinflation was seen radiographically in 16 of 51 recipients, symptomatic in 8 and severe in 2; most were managed with reduced minute ventilation, early extubation and pressors [27]. A review puts the incidence at 15–30% and recommends a tidal volume of 4–6 mL/kg, a low rate, a long expiratory time and little or no external PEEP [29]. In 13 of 132 recipients who needed differential lung ventilation for severe hyperinflation, PaO₂ was 8.23 kPa (61.7 mmHg) before and 16.6 kPa (124.5 mmHg) one hour after; the estimated native-to-graft dynamic compliance ratio was 2.69 [26]. When the graft itself fails, independent lung ventilation with high PEEP on the graft and low PEEP on the native lung has been used [30, 31].

### 10.2 How the preset is built

![Plate 6](fig_slt/slt_plate2.png)

*Plate 6. Imaging appearance of native-lung hyperinflation: chest radiograph, coronal and axial CT. Synthetic images, not patient scans. AI-generated educational schematic, not a clinical image.*

"Single-lung transplant, emphysema (early post-op native hyperinflation)" (Adult, Complex cases) is a 58-year-old, 65-kg patient. Three preset-only fields turn the existing fast and slow lung compartments into two lungs:

- **`sfMax` 0.80, slow fraction 0.73:** the slow compartment is the native lung and holds 73% of respiratory compliance, the share implied by Mitchell's ratio of 2.69 [26]. Its time constant is 3 times the graft's. Other presets keep the usual 50% cap.
- **`sltQn` 0.20:** the native lung receives 20% of pulmonary blood flow. Each breath, the native lung's share of tidal ventilation is computed; the lung whose ventilation share is below its perfusion share becomes the low-V/Q unit, with a V/Q ratio set by that mismatch.
- **`sltKc` 4 (assumption):** gas trapped in the native lung compresses the graft. Added shunt is 4 × the native trapped volume in liters (4% per 100 mL, capped at 40%). No study gives this relationship; its size was fitted to Mitchell's PaO₂ of 62 mmHg at FiO₂ 0.50, an FiO₂ the paper does not report.

The tidal split between the lungs is uncertain: Mitchell's compliance ratio implies that the native lung takes about 73% of each breath, whereas branch values with a slowly filling native lung give it only 30–46%; the preset gives it 56%. Native auto-PEEP reaches the circulation only through the existing heart–lung coupling (mean airway pressure lowers cardiac output). The mediastinal shift itself is not modeled.

### 10.3 What the simulator shows

*Table 9. Early single-lung transplant, intubated and sedated, FiO₂ 0.50, 4-min runs.*

| Settings | Native trapped volume (mL) | PaCO₂ (mmHg) | PaO₂ (mmHg) | Cardiac output (L/min) |
|---|---|---|---|---|
| VC 520 mL (8 mL/kg), RR 16, PEEP 5 | 82 | 37 | 64 | 4.2 |
| VC 520 mL, RR 16, PEEP 10 | 82 | 37 | 60 | 3.6 |
| VC 330 mL (5 mL/kg), RR 16, PEEP 5 | 52 | 48 | 90 | 4.2 |
| VC 520 mL, RR 10, PEEP 5 | 18 | 43 | 128 | 4.2 |
| VC 330 mL, RR 10, PEEP 0 | 21 | 50 | 130 | 5.0 |
| PC 14 above PEEP 8, RR 16 (VT 737 mL) | 114 | 29 | 48 | 3.9 |

![Plate 7](fig_slt/slt_plate3.png)

*Plate 7. Differential mechanics: the graft fills and empties quickly; the native emphysematous lung has low recoil, expiratory flow limitation and air trapping. AI-generated educational schematic, not a clinical image.*

Standard settings reproduce the severe hypoxemia of Mitchell's patients (PaO₂ 64 against 62 mmHg; fitted). A lower rate with a longer expiratory time is the strongest lever: trapped volume falls from 82 to 18 mL and PaO₂ rises to 128 mmHg, close to the 124.5 mmHg Mitchell reported after differential ventilation (not fitted, and a different intervention). Raising PEEP to 10 lowers both PaO₂ and cardiac output, as the review warns [29]. The low-rate, low-volume strategy costs a PaCO₂ of about 50 mmHg, the permissive hypercapnia of Weill's series [27]. **Where the model fails:** the graft-compression term is an assumption fitted to one number; the mediastinal shift and the hemodynamic collapse of severe cases are not produced; with Ueno's pre-ILV settings (PC 14, PEEP 8) PaCO₂ is 29 mmHg against 70 mmHg in her patient, whose rejected graft is not modeled [30]; and independent lung ventilation, the rescue in the published cases, is not simulated.

## 11. Cases described but not built

These therapies need equipment or a second circuit that the simulator does not have.

![Plate 8](fig_slt/slt_plate4.png)

*Plate 8. Native-lung volume reduction for persistent hyperinflation: graft compression and mediastinal shift (A), resection or bronchoscopic exclusion of the most hyperinflated native lung (B) and re-expansion of the graft (C). Volume reduction is described but not simulated (Section 11). AI-generated educational schematic, not a clinical image.*

- **ECMO, when mechanical ventilation fails.** In EOLIA (n = 249, very severe ARDS), 60-day mortality was 35% with early venovenous ECMO and 46% with conventional management (relative risk 0.76, 95% CI 0.55–1.04); 28% of the control group crossed over to ECMO, and 57% of them died [24]. It is the escalation step for the obese ARDS and pregnancy ARDS presets when recruitment and PEEP fail. ECMO was also used in the H1N1 pregnancy case [22].
- **Independent lung ventilation** for BPF or strongly asymmetric lung disease, including the single-lung transplant case of Section 10, through a double-lumen tube and two ventilators [13, 26, 30, 31].
- **Endobronchial valves or occlusion devices** for a persistent fistula [12].
- **Added dead space, CO₂ gas or permissive rebreathing** for Cheyne–Stokes respiration and TECSA.
- **Surgical decompression** for abdominal compartment syndrome [23].
- **Renal replacement therapy and bicarbonate** for severe metabolic acidosis [19].
- **Native-lung volume reduction** (surgical or bronchoscopic) for persistent hyperinflation after single-lung transplantation; six of twelve patients with hyperinflation in one series needed surgery [32].

Status asthmaticus with dynamic hyperinflation and hypotension, where the solution is a low rate and a long expiratory time [25], already has its own preset in the obstructive group and is not repeated here.

## 12. Discussion

Every complex preset reaches the conclusion of its published case: ASV or ventilator capture stabilizes Cheyne–Stokes respiration where oxygen and CPAP do not; CPAP exposes central apnea in a high-loop-gain OSA patient; low pressure and no suction reduce a fistula leak; obese ARDS needs a PEEP set by transpulmonary pressure, not by the plateau limit; a ventilated patient with severe metabolic acidosis needs the minute ventilation he had before intubation; a pregnant patient needs a lower PaCO₂ target and higher oxygenation; an infant with ACS needs high pressures that must be reduced after decompression; and a single-lung transplant recipient with a hyperinflated native lung needs a low rate and a long expiratory time rather than more PEEP.

The quantitative fit is weaker. The model overstates ASV and understates CPAP in Cheyne–Stokes, lacks the weeks-scale resolution of TECSA, understates the oxygenation gain of recruitment in obesity, understates the hypercapnia of salicylate patients after intubation, does not produce complete ventilation failure in ACS, and reaches the single-lung transplant hypoxemia only through a fitted graft-compression assumption. Most of these mismatches come from mechanisms the model does not have: heart–lung interaction, cardiac filling pressure and circulation time, slow adaptation of the controller, drug kinetics, the circulation's response to pH and a fetal compartment. They are listed with the other limitations of the model in the chapter What the Model Leaves Out.

## References

1. Javaheri S. A mechanism of central sleep apnea in patients with heart failure. N Engl J Med. 1999;341(13):949-54. PMID 10498490.
2. Naughton MT. Cheyne-Stokes respiration: friend or foe? Thorax. 2012;67(4):357-60. PMID 22318163.
3. Hall MJ, Xie A, Rutherford R, et al. Cycle length of periodic breathing in patients with and without heart failure. Am J Respir Crit Care Med. 1996;154(2 Pt 1):376-81. PMID 8756809.
4. Teschler H, Dohring J, Wang YM, Berthon-Jones M. Adaptive pressure support servo-ventilation: a novel treatment for Cheyne-Stokes respiration in heart failure. Am J Respir Crit Care Med. 2001;164(4):614-9. PMID 11520725.
5. Cowie MR, Woehrle H, Wegscheider K, et al. Adaptive servo-ventilation for central sleep apnea in systolic heart failure. N Engl J Med. 2015;373(12):1095-105. PMID 26323938.
6. Javaheri S, Goetting MG, Khayat R, et al. The performance of two automatic servo-ventilation devices in the treatment of central sleep apnea. Sleep. 2011;34(12):1693-8. PMID 22131607.
7. Fietze I, Blau A, Glos M, et al. Bi-level positive pressure ventilation and adaptive servo ventilation in patients with heart failure and Cheyne-Stokes respiration. Sleep Med. 2008;9(6):652-9. PMID 18024166.
8. Köhnlein T, Welte T, Tan LB, Elliott MW. Assisted ventilation for heart failure patients with Cheyne-Stokes respiration. Eur Respir J. 2002;20(4):934-41. PMID 12412686.
9. Solin P, Bergin P, Richardson M, et al. Influence of pulmonary capillary wedge pressure on central apnea in heart failure. Circulation. 1999;99(12):1574-9. PMID 10096933.
10. Javaheri S, Smith J, Chung E. The prevalence and natural history of complex sleep apnea. J Clin Sleep Med. 2009;5(3):205-11. PMID 19960639.
11. Kwok CT, Wong KC, Kwok CL, et al. Treatment-emergent central sleep apnoea managed by CPAP with adjunctive therapy. Respirol Case Rep. 2022;10(4):e0916. PMID 35251664.
12. Grotberg JC, Hyzy RC, De Cardenas J, Co IN. Bronchopleural fistula in the mechanically ventilated patient: a concise review. Crit Care Med. 2021;49(2):292-301. PMID 33372747.
13. Minhas JS, Halligan K, Dargin JM. Independent lung ventilation in the management of ARDS and bronchopleural fistula. Heart Lung. 2016;45(3):258-60. PMID 27045902.
14. Fumagalli J, Santiago RRS, Teggia Droghi M, et al. Lung recruitment in obese patients with acute respiratory distress syndrome. Anesthesiology. 2019;130(5):791-803. PMID 30844949.
15. De Santis Santiago R, Teggia Droghi M, Fumagalli J, et al. High pleural pressure prevents alveolar overdistension and hemodynamic collapse in ARDS with class III obesity. Am J Respir Crit Care Med. 2021;203(5):575-584. PMID 32876469.
16. Florio G, Ferrari M, Bittner EA, et al. A lung rescue team improves survival in obesity with acute respiratory distress syndrome. Crit Care. 2020;24(1):4. PMID 31937345.
17. Zhang C, Pirrone M, Imber DAE, et al. Optimization of mechanical ventilation in a 31-year-old morbidly obese man with refractory hypoxemia. A A Case Rep. 2017;8(1):7-10. PMID 27782908.
18. Stolbach AI, Hoffman RS, Nelson LS. Mechanical ventilation was associated with acidemia in a case series of salicylate-poisoned patients. Acad Emerg Med. 2008;15(9):866-9. PMID 18821862.
19. Capone J, Gluncic V, Lukic A, et al. Physiologically difficult airway in the patient with severe hypotension and metabolic acidosis. Case Rep Anesthesiol. 2020;2020:8821827. PMID 32953182.
20. Feuer D, Shivakumar V, Abu-Rmaileh M, et al. Clinical approach to respiratory failure in the obstetric patient: a review. Proc (Bayl Univ Med Cent). 2025;38(5):695-702. PMID 40821480.
21. Federici L, Picone O, Dreyfuss D, Sibiude J. Successful continuation of pregnancy in a patient with COVID-19-related ARDS. BMJ Case Rep. 2020;13(8):e237511. PMID 32788159.
22. Bowkalow S, Brauer M, Gross W, et al. Severe H1N1-infection during pregnancy. Arch Gynecol Obstet. 2011;284(5):1133-5. PMID 21748316.
23. Fu Y, Luo Z. Ventilation failure after endotracheal intubation in an infant with abdominal compartment syndrome: a case report. Clin Case Rep. 2024;12(1):e8424. PMID 38197065.
24. Combes A, Hajage D, Capellier G, et al. Extracorporeal membrane oxygenation for severe acute respiratory distress syndrome. N Engl J Med. 2018;378(21):1965-1975. PMID 29791822.
25. Pepe PE, Marini JJ. Occult positive end-expiratory pressure in mechanically ventilated patients with airflow obstruction: the auto-PEEP effect. Am Rev Respir Dis. 1982;126(1):166-70. PMID 7046541.
26. Mitchell JB, Shaw AD, Donald S, et al. Differential lung ventilation after single-lung transplantation for emphysema. J Cardiothorac Vasc Anesth. 2002;16(4):459-62. PMID 12154426.
27. Weill D, Torres F, Hodges TN, et al. Acute native lung hyperinflation is not associated with poor outcomes after single lung transplant for emphysema. J Heart Lung Transplant. 1999;18(11):1080-7. PMID 10598731.
28. Starobin D, Shitrit D, Steinmetz A, et al. Quantitative lung perfusion following single lung transplantation. Thorac Cardiovasc Surg. 2007;55(1):48-52. PMID 17285474.
29. Shehata IM, Elhassan A, Urits I, et al. Postoperative Management of Hyperinflated Native Lung in Single-Lung Transplant Recipients with Chronic Obstructive Pulmonary Disease: A Review Article. Pulm Ther. 2021;7(1):37-46. PMID 33263926.
30. Ueno Y, Harada S, Sato K, et al. Independent lung ventilation for the management of acute allograft rejection after single-lung transplantation for end-stage emphysema. J Med Invest. 2022;69(3.4):323-327. PMID 36244790.
31. Gavazzeni V, Iapichino G, Mascheroni D, et al. Prolonged independent lung respiratory treatment after single lung transplantation in pulmonary emphysema. Chest. 1993;103(1):96-100. PMID 8417944.
32. Yonan NA, el-Gamel A, Egan J, et al. Single lung transplantation for emphysema: predictors for native lung hyperinflation. J Heart Lung Transplant. 1998;17(2):192-201. PMID 9513858.
