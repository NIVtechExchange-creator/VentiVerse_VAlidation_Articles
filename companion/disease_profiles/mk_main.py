import re,p1,p2,p3
from build_prof import tx
P=p1.P+p2.P+p3.P
rows=[]
for p in P:
    g=dict(p['glance']);v=g['Ventilation evidence'];m=re.match(r'Grade ([A-D/]+)',v)
    rows.append(r"%d & %s & %s & %s\\"%(p['ch'],tx(p['name']),m.group(1) if m else '--',tx(g['Survival'])))
pre=r"""\documentclass[11pt,oneside,openany]{book}
\usepackage[letterpaper,margin=0.85in]{geometry}\usepackage{fontspec,enumitem,graphicx,booktabs,tabularx,longtable,needspace}
\setmainfont{TeX Gyre Termes}\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}\pagestyle{plain}
\usepackage{titlesec}\titleformat{\chapter}[hang]{\Large\bfseries}{}{0pt}{}\titlespacing*{\chapter}{0pt}{0pt}{10pt}
\titleformat*{\section}{\normalsize\bfseries}\titlespacing*{\section}{0pt}{6pt}{2pt}
\begin{document}
\begin{titlepage}\centering\vspace*{2in}{\Huge\bfseries Disease Profiles}\par\bigskip{\Large How each disease affects people, and how ventilation changed the outcome}\par\bigskip{\large Companion to \emph{Mathematical Modeling of Mechanical Ventilation}}\vfill\end{titlepage}
\chapter*{How to read a disease profile}
Every disease chapter of the main book (Chapters 24--54) has a profile here, laid out the same way so diseases can be compared side by side.
\begin{description}[itemsep=1pt]
\item[At a glance] Prevalence, who is affected, how breathing fails, survival, and a one-line grade for the evidence that ventilation or respiratory support changes the outcome.
\item[History] From the first description to the milestones that changed treatment.
\item[Who it affects; How it affects breathing] Demographics and the mechanism of respiratory failure.
\item[Natural history and survival] What happens without and with modern care.
\item[Treatments] Treatments other than ventilation.
\item[How ventilation changed the outcome] The landmark studies, with a table of effect sizes and a forest plot.
\end{description}
\section*{The forest plot}
Every plot uses the same log-scale axis from 0.01 to 20, with a dashed line at 1 (no difference). A \textbf{filled square} is a treatment comparison: a ratio below 1 means the treatment (usually ventilation or respiratory support) lowered the risk of the outcome. An \textbf{open circle} is a natural-history comparison marked ``harm'': a ratio above 1 means the untreated disease raised risk. Horizontal lines are 95\% confidence intervals unless stated otherwise. Where a paper reported only percentages or counts, the risk ratio and its interval were computed from them and are marked with an asterisk. Odds ratios, risk ratios and hazard ratios are not identical, but all three read the same way on this axis.
\section*{Evidence grades}
\begin{description}[itemsep=1pt]
\item[Grade A] A randomised trial or meta-analysis shows that the support (or a treatment that prevents the need for it) lowers mortality or the need for intubation.
\item[Grade B] A randomised trial shows benefit on another hard outcome (escalation of care, hospital days), or a cohort shows a survival difference.
\item[Grade C] Historical or uncontrolled series only. Many of the most dramatic gains (polio, Duchenne, CCHS) are here, because a trial withholding ventilation would be unethical.
\item[Grade D] No evidence that ventilation changes the course; it is a bridge to recovery, transplantation or palliation.
\end{description}
Every number is cited to the source listed at the end of its profile. Where good data do not exist, the profile says so rather than estimating. Published figures are kept separate from VentiVerse simulations, which appear only in the main book and the casebook.
\section*{Summary}
{\footnotesize\begin{longtable}{@{}p{0.3in}>{\raggedright\arraybackslash}p{2.0in}p{0.45in}>{\raggedright\arraybackslash}p{3.5in}@{}}\toprule\textbf{Ch.}&\textbf{Condition}&\textbf{Grade}&\textbf{Survival}\\\midrule\endhead
"""+"\n".join(rows)+r"""
\bottomrule\end{longtable}}
\input{profiles_body}
\end{document}"""
open('Disease_Profiles.tex','w').write(pre)
