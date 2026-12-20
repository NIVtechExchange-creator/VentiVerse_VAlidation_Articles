# The FEV₁ Clock: Four Points on the Course of Emphysema

### 70 kg male, aged 34 to 65 on a hypercapnic track

## The patient

One man on the hypercapnic track of emphysema is recorded at four points on the published average decline of forced expiratory volume: at FEV₁ 80, 50, 37 and 32% of predicted, which the model places at ages 34, 53, 62 and 65. Every night is on room air with no support.

![Case vignette](fig_case_bw.png)

*Figure 1. The four recorded nights.*

## The disease

COPD is defined by persistent airflow limitation, a post-bronchodilator FEV₁/FVC below 0.70. In emphysema, the walls of alveoli and respiratory bronchioles are destroyed, so many small alveoli merge into fewer, larger airspaces.

Destruction of capillary beds leaves alveoli that are ventilated but poorly perfused: high-V/Q units, which waste ventilation and raise the physiological dead space. Low-V/Q units, which lower PaO₂, are more typical of airway disease. Some patients with severe COPD live with a chronically raised PaCO₂, and oxygen given to them can raise it further.

*From Chapter 40 (COPD with Emphysema).*

<div style="page-break-before:always"></div>

## The nights recorded

![The recorded nights](fig_settings.png)

*Figure 2. The four nights, in the order they are read.*

## What happened

### FEV₁ 80% predicted

Awake PaCO₂ 41.4 mmHg and awake PaO₂ 92: normal. Asleep, PaCO₂ averages 48.6 mmHg, the mean saturation is 95.1% and 0% of the night lies below 90%. The rise of about 7 mmHg in sleep is what every healthy person does. Nothing here is disease.

### FEV₁ 50% predicted

The spirometry is halved and the daytime gas is still nearly normal: awake PaCO₂ 44.0 mmHg. The night has changed: sleep PaCO₂ 53.8 mmHg with a peak of 74, mean saturation 92.3%, and 19% of the night below 90% with a nadir of 77%. A clinic visit at this stage records moderate obstruction and a normal blood gas. Overnight oximetry records a fifth of the night spent desaturated.

### FEV₁ 37% predicted

Now the day is abnormal too: awake PaCO₂ 53.9 mmHg, awake PaO₂ 70. Sleep PaCO₂ is 61.7 mmHg and 97% of the night is below 90%, with a mean saturation of 85.4%. Between 50% and 37% of predicted, the patient has crossed from nocturnal to continuous respiratory failure.

### FEV₁ 32% predicted

Awake PaCO₂ 62.7 mmHg, awake PaO₂ 56, mean sleep saturation 74.6% with the whole night below 90% and sleep PaCO₂ 69.6 mmHg. This is the patient who is enrolled in home-ventilation trials, and the published entry characteristics are close to it.

The shape of the four nights is the point. The fall in FEV₁ is roughly linear in time, but the CO₂ is not: awake PaCO₂ rises 3 mmHg while FEV₁ falls from 80% to 50%, and 19 mmHg while it falls from 50% to 32%. Hypercapnia appears when the load imposed by airway resistance and hyperinflation finally exceeds what the inspiratory muscles can sustain, and because the load is rising while strength is falling, the crossing is abrupt rather than gradual.

<div style="page-break-before:always"></div>

## The nights, hour by hour

![Night trends](fig_trends.png)

*Figure 4. Saturation and PaCO₂ through each night. The first night is flat and normal; by the last the entire night sits below 90% saturation. VentiVerse simulation output.*

**A note on the numbers.** The measured sleep time falls across the four nights, from 5.9 to 2.5 hours, because the recording scores only consolidated sleep and the hypercapnic patient fragments it. That is itself a finding, and it means the later nights' means are taken over less sleep; the comparison is still valid because each night is scored the same way.

<div style="page-break-before:always"></div>

## Results

**Table 1. The four nights, scored over the sleeping part of each recording. VentiVerse simulation output.**

| | FEV₁ 80% (month 0) | FEV₁ 50% (month 235) | FEV₁ 37% (month 340) | FEV₁ 32% (month 376) |
|---|---|---|---|---|
| **Awake PaCO₂ (mmHg)** | 41 | 44 | 54 | 63 |
| **Awake PaO₂ (mmHg)** | 92 | 88 | 70 | 56 |
| **AHI (/h)** | 0.0 | 0.0 | 0.3 | 0.0 |
| **REM AHI (/h)** | 0 | 0 | 2 | 0 |
| **NREM AHI (/h)** | 0 | 0 | 0 | 0 |
| **Sleep SaO₂ mean (%)** | 95.1 | 92.3 | 85.4 | 74.6 |
| **T90 (% of sleep)** | 0 | 19 | 97 | 100 |
| **Lowest SaO₂ (%)** | 90 | 77 | 62 | 62 |
| **Sleep PaCO₂ mean (mmHg)** | 48.6 | 53.8 | 61.7 | 69.6 |
| **Sleep PaCO₂ max (mmHg)** | 61 | 74 | 79 | 79 |


**Table 2. The final night against published trial entry values.**

| | FEV₁ 32% (month 376) | Published |
|---|---|---|
| **Awake PaCO₂ (mmHg)** | 62.7 | 59 (HOT-HMV, Murphy 2017) |


![Ventilation and oxygenation](fig_results.png)

*Figure 5. Ventilation (PaCO₂, pH) and oxygenation (SaO₂, PaO₂) for every sleeping breath of each night. Boxes show the median and interquartile range; whiskers, the 5th–95th percentiles; the median is printed above each box. VentiVerse simulation output.*

## How this compares with real patients

The decline used here follows the Fletcher and Peto description of accelerated FEV₁ loss in susceptible smokers, around 45–60 mL per year [1]. That nocturnal desaturation appears in patients whose daytime gases are still acceptable, and that it is worst in REM, has been documented repeatedly since Douglas and colleagues' recordings [2]. The late and abrupt appearance of hypercapnia reflects the relationship Bégin and Grassino measured between inspiratory load, muscle strength and PaCO₂ in COPD: hypercapnia appears when the load-to-capacity ratio crosses a threshold, not in proportion to FEV₁ [3]. Patients recruited to the HOT-HMV trial of home ventilation had a mean FEV₁ of 23% predicted and PaCO₂ of 59 mmHg, close to the final night [4].

## Ventilation strategy: key takeaways

- **The night fails first.** At FEV₁ 50% the awake PaCO₂ was 44.0 mmHg with 19% of the night below 90%.
- **A normal clinic gas does not exclude nocturnal desaturation.** Only oximetry or capnography does.
- **Hypercapnia appears late and then quickly.** Awake PaCO₂ went from 44.0 to 62.7 mmHg across the last two nights.
- **FEV₁ is a poor predictor of gas exchange.** Half the spirometry is lost before any CO₂ moves.
- **Measure the load and the strength, not only the flow.** They decide when the patient crosses over.

## Limitations

The results are VentiVerse simulation output from one deterministic patient on the model's hypercapnic track, with progression applied as the published average decline rather than any individual's course. Exacerbations, which cause much of the real decline and most of the mortality, are not modeled, and the scored sleep time differs between nights, so sleeping means are not taken over equal durations.

## References

1. Fletcher C, Peto R. The natural history of chronic airflow obstruction. *BMJ*. 1977;1(6077):1645–1648. doi:10.1136/bmj.1.6077.1645
2. Douglas NJ, Calverley PMA, Leggett RJE, Brash HM, Flenley DC, Brezinova V. Transient hypoxaemia during sleep in chronic bronchitis and emphysema. *Lancet*. 1979;1(8106):1–4. doi:10.1016/s0140-6736(79)90455-1
3. Bégin P, Grassino A. Inspiratory muscle dysfunction and chronic hypercapnia in chronic obstructive pulmonary disease. *Am Rev Respir Dis*. 1991;143(5 Pt 1):905–912. doi:10.1164/ajrccm/143.5_Pt_1.905
4. Murphy PB, Rehal S, Arbane G, et al. Effect of home noninvasive ventilation with oxygen therapy vs oxygen therapy alone on hospital readmission or death after an acute COPD exacerbation: a randomized clinical trial. *JAMA*. 2017;317(21):2177–2186. doi:10.1001/jama.2017.4451
