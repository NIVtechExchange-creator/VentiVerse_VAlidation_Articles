# Duchenne Muscular Dystrophy: Age and the Night

### 45 kg male, recorded at 18, 25 and 30 years

## The patient

The same man with Duchenne muscular dystrophy, weighing 45 kg, is recorded at 18, 25 and 30 years of age without support, and then at 30 on bilevel ventilation at 12 over 4 with a backup rate of 10.

![Case vignette](fig_case_bw.png)

*Figure 1. The four recorded nights.*

## The disease

Duchenne muscular dystrophy is an X-linked disease caused by the absence of dystrophin, a protein that anchors the muscle fiber's internal skeleton to its membrane. Without it, skeletal and cardiac muscle fibers are damaged by contraction and progressively replaced by fat and fibrous tissue. Walking is lost in childhood or adolescence, and the respiratory muscles weaken steadily afterward.

Without ventilatory support, respiratory failure was the usual cause of death near the end of the second decade; with nocturnal and then continuous ventilation, survival into adulthood is now common. Adults with DMD are short and light, most have scoliosis, and cardiomyopathy increasingly determines prognosis.

*From Chapter 29 (Duchenne Muscular Dystrophy).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The four nights, in the order they are read.*

## What happened

### Age 18

Awake PaCO₂ is 47.2 mmHg, which many clinics would accept. Asleep, PaCO₂ rises to 54.2 mmHg with a peak of 68, the mean saturation falls to 93.6% and 9% of the night lies below 90%, with a nadir of 85%. Hypoventilation has already begun, and it has begun in REM. This is the stage at which annual sleep studies exist to find something.

### Age 25

Awake PaCO₂ 55.7 mmHg, sleep PaCO₂ 61.7 with a peak of 74, mean sleep saturation 91.1% and 19% of the night below 90%. Daytime hypercapnia is now established and the indication for nocturnal ventilation is unambiguous. Seven years have passed and nothing has been started.

### Age 30, still unsupported

Awake PaCO₂ 61.5 mmHg, awake PaO₂ 71, sleep PaCO₂ 69.0 and 95% of the night below 90% with a mean saturation of 86.2%. The scored sleep time has collapsed to 1.6 hours, from 5.9 hours on the ventilated night: he can no longer hold consolidated sleep. A patient in this state needs support during part of the day as well as at night, which is the usual history of patients who reach this age untreated.

### Age 30 on S/T 12 over 4 with a backup of 10

Eight cmH₂O of support with a minimum rate returns the night to normal: sleep PaCO₂ 53.8 mmHg with a peak of 60, mean saturation 95.1%, 0% of the night below 90%, nadir 92%. Awake PaCO₂ falls from 61.5 to 50.9 mmHg: treating the night lowers the daytime CO₂ by restoring chemoreceptor sensitivity that chronic nocturnal hypercapnia had blunted.

Note how the requirement grew. At 18 this patient would have been controlled on minimal support; at 30 he needs 8 cmH₂O of pressure support and a backup rate that delivers 100% of his sleeping breaths. A prescription written at one age is not a prescription for the next.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 3. Saturation and PaCO₂ through each night. The REM blocks deepen with age until the whole night is abnormal; the ventilated night is flat. VentiVerse simulation output.*

**A note on the numbers.** The event index is 0.0 per hour on every unsupported night even as the gas exchange deteriorates. Shallow REM breaths in a uniformly weak patient do not stand out against their own two-minute baseline, so they are not scored as hypopneas. In neuromuscular disease the useful measurements are oximetry and CO₂; an apnoea index is close to meaningless.

<div style="page-break-before:always"></div>

## Results

**Table 1. The four nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | Age 18, unsupported | Age 25, unsupported | Age 30, unsupported | Age 30, S/T 12/4 backup 10 |
|---|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 47 | 56 | 62 | 51 |
| **Awake PaO₂ (mmHg)** | 87 | 78 | 71 | 83 |
| **AHI (/h)** | 0.0 | 0.0 | 0.0 | 0.0 |
| **REM AHI (/h)** | 0 | 0 | 0 | 0 |
| **NREM AHI (/h)** | 0 | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 93.6 | 91.1 | 86.2 | 95.1 |
| **T90 (% of sleep)** | 9 | 19 | 95 | 0 |
| **Lowest SaO₂ (%)** | 85 | 81 | 72 | 92 |
| **Sleep PaCO₂ mean (mmHg)** | 54.2 | 61.7 | 69.0 | 53.8 |
| **Sleep PaCO₂ max (mmHg)** | 68 | 74 | 81 | 60 |


![Ventilation and oxygenation](fig_results.png)

*Figure 4. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The sequence from REM hypoventilation through nocturnal to daytime respiratory failure in Duchenne muscular dystrophy was described by Smith and colleagues and underlies the surveillance schedule in the international care considerations: annual sleep studies once the vital capacity falls, nocturnal ventilation for nocturnal hypoventilation, and daytime support when daytime hypercapnia appears [1,2]. Ward and colleagues' randomized trial showed that ventilation started for nocturnal hypercapnia in patients who were still normocapnic by day prevented the deterioration that the untreated arm experienced, which is the comparison the first three nights make [3]. Survival into the thirties and beyond is now expected with ventilation, and most of that gain is respiratory [4].

## Ventilation strategy: key takeaways

- **The night goes first, by years.** At 18, awake PaCO₂ 47.2 mmHg with 9% of the night below 90%.
- **Screen annually once the vital capacity falls.** A daytime gas will not find it.
- **Start for nocturnal hypoventilation, not for daytime failure.** By 25 the awake PaCO₂ was 55.7 mmHg.
- **The setting has to grow with the patient.** Eight cmH₂O of support and a backup rate delivering 100% of breaths at age 30.
- **Treating the night improves the day.** Awake PaCO₂ fell 10.6 mmHg on the final night.

## Limitations

The results are VentiVerse simulation output from one deterministic patient over four 8-hour recordings, with age applied through the model's progression track rather than as an individual history. Cardiomyopathy, scoliosis surgery, corticosteroid treatment and cough augmentation, all of which change this disease's respiratory course, are not modeled.

## References

1. Smith PEM, Calverley PMA, Edwards RHT. Hypoxemia during sleep in Duchenne muscular dystrophy. *Am Rev Respir Dis*. 1988;137(4):884–888. doi:10.1164/ajrccm/137.4.884
2. Birnkrant DJ, Bushby K, Bann CM, et al. Diagnosis and management of Duchenne muscular dystrophy, part 2: respiratory, cardiac, bone health, and orthopaedic management. *Lancet Neurol*. 2018;17(4):347–361. doi:10.1016/S1474-4422(18)30025-5
3. Ward S, Chatwin M, Heather S, Simonds AK. Randomised controlled trial of non-invasive ventilation (NIV) for nocturnal hypoventilation in neuromuscular and chest wall disease patients with daytime normocapnia. *Thorax*. 2005;60(12):1019–1024. doi:10.1136/thx.2004.037424
4. Eagle M, Baudouin SV, Chandler C, Giddings DR, Bullock R, Bushby K. Survival in Duchenne muscular dystrophy: improvements in life expectancy since 1967 and the impact of home nocturnal ventilation. *Neuromuscul Disord*. 2002;12(10):926–929. doi:10.1016/s0960-8966(02)00140-2
