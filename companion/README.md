# VentiVerse Companion

Companion book to *Mathematical Modeling of Mechanical Ventilation*. Black and white; answer keys at the back of each part.

**Full book:** [VentiVerse_Companion.pdf](VentiVerse_Companion.pdf) (introduction + five parts)

| Part | PDF | Source |
|---|---|---|
| I. Chapter Self-Assessments (602 questions, 32 chart questions) | [Self_Assessments.pdf](self_assessments/Self_Assessments.pdf) | `self_assessments/` — `sa1.py`–`sa6.py` questions, `figs.py` charts, `build.py` |
| II. CT Quiz (19 images, five choices each) | [VentiVerse_CT_Quiz_v2.pdf](ct_quiz/VentiVerse_CT_Quiz_v2.pdf) | `ct_quiz/` — `items.py`, `build2.py`, `ann/`, `key/` |
| III. Blood-Gas Workbook | [ABG_Workbook.pdf](blood_gas/ABG_Workbook.pdf) | `blood_gas/` — `data.py`, `mcq2.py`, `build2.py` |
| IV. VentiVerse Lab Manual (Lab Exercises 1–12) | [Lab_Manual.pdf](lab_manual/Lab_Manual.pdf) | `lab_manual/` — `data.py`, `mcq.py`, `build.py` |
| V. Disease Profiles (Chapters 24–54) | [Disease_Profiles.pdf](disease_profiles/Disease_Profiles.pdf) | `disease_profiles/` — `p1.py`–`p3.py` data, `prose1.py`–`prose3.py` text, `build_prof.py`, `mk_main.py` |

## Building
Python 3 with matplotlib and numpy, and XeLaTeX (TeX Gyre Termes). In each folder run the build script, then `xelatex` the `.tex` file twice. `Companion.tex` in this folder assembles the five PDFs with the introduction.

The self-assessment builder reads chapter titles from `book/main.toc` (absolute path in `build.py`).

## Data rules
- Disease-profile numbers are published data, each cited at the end of its profile. Ratios marked * were computed from reported counts or percentages.
- Lab-manual reference values are VentiVerse output from the current code, not patient data.
- Chart waveforms come from a single-compartment equation-of-motion model and are teaching illustrations.
