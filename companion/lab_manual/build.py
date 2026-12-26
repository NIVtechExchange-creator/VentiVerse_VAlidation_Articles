import re,sys
sys.path.insert(0,'/home/ubuntu/repos/labman')
from data import LABS
from mcq import Q
import random
random.seed(20261226)
#LABS[0][8].append(('Waveforms: in run B, watch the flow--time trace. Does expiratory flow reach zero before the next breath? What does that mean?','No. Flow is still expiratory when the next breath starts: gas is trapped and intrinsic PEEP is present (3.9 cmH2O in run B).'))
#LABS[3][8].append(('Waveforms: compare the flow--time traces of runs C and D at end expiration.','In C expiratory flow nearly reaches zero; in D it is cut off well above zero by the next breath, the signature of dynamic hyperinflation.'))
def tx(s,esc=True):
    if esc: s=s.replace('%','\\%').replace('&','\\&')
    s=re.sub(r'\b(Pa|PA|Fi|Sp|Sa|V|)(CO|O)2\b',lambda m:m.group(1)+m.group(2)+'$_2$',s)
    return s.replace(' -- ',' -- ')
pre=r"""\documentclass[11pt,oneside,openany]{book}
\usepackage{fancyhdr}\usepackage[letterpaper,margin=0.85in]{geometry}\usepackage{fontspec,enumitem,array,booktabs,needspace,tabularx}
\setmainfont{TeX Gyre Termes}\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\newcommand{\blank}{\underline{\hspace{3.2em}}}
\pagestyle{plain}\begin{document}
\begin{titlepage}\centering\vspace*{2in}{\Huge\bfseries VentiVerse App Lab Manual}\par\bigskip{\Large Companion to \emph{Mathematical Modeling of Mechanical Ventilation}}\par\vfill{\large Twelve step-by-step simulator labs, with reference results and answers at the back}\end{titlepage}
\chapter*{Before you start}
\section*{Opening the app}
Open \texttt{https://ventiverse.netlify.app} in a desktop browser and sign in with the username and password you were given. The two buttons on the title bar used in this manual are \textbf{Skill Practice} and \textbf{Teaching Examples}.
\section*{How to run a lab exercise}
\begin{enumerate}[itemsep=1pt]
\item Click \textbf{Skill Practice} and choose the case named at the top of the exercise.
\item Read the clinical vignette and the admission blood gas (step 1, \emph{Clinical Case}), then click \textbf{Next: Prescribe Therapy}.
\item In step 2 (\emph{Prescribe Therapy}) choose the mode and enter the settings for the first run in the exercise table.
\item Click \textbf{Apply Settings \& Titrate Live} for a live run, or \textbf{Apply Settings \& Run a Night} for a night run. The exercise says which.
\item Use the speed selector to run faster (600$\times$ for a two-hour run, 3600$\times$ for a night). Let the run reach the time given in the exercise and read the values from the monitor over that window.
\item Record your values in the exercise table. Click \textbf{Assess My Settings} to compare your prescription with the published answer.
\item Click \textbf{End Case} and start the case again for each new run, so that every run starts from the same patient.
\end{enumerate}
\section*{About the reference values}
The reference values in the Answer Key are VentiVerse simulation output from the current code: blind runs of the same case, averaged over the stated window and run on the current version of the app. They are model values, not patient measurements. The questions are five-choice multiple choice with one correct answer, or true/false. Breath-to-breath variability is switched on, so your readings will move from breath to breath; a reading within about 3 mmHg of PaCO2 and 0.02 of pH of the reference is a match. If your values are far off, check the mode, EPAP/PEEP, backup rate and FiO2 first.
"""
L=[tx(pre,False)];K=[r"\chapter*{Answer Key}\addcontentsline{toc}{chapter}{Answer Key}"+"\n"]
for n,lab in enumerate(LABS,1):
    title,cid,ch,typ,win,obj,cols,rows,qs=lab
    btn='Apply Settings \\& Titrate Live' if typ=='live' else 'Apply Settings \\& Run a Night'
    L.append(r"\chapter*{Lab Exercise %d: %s}"%(n,tx(title)))
    L.append(tx(r"{\small Skill Practice case: \textbf{%s}}\par\medskip "%title+r"\textbf{Objective.} "+obj+r"\par \textbf{Run type.} ","")+(r"\textbf{%s}; %s.\par\medskip"%(btn,tx(win))))
    qb=r"\begin{enumerate}[itemsep=3pt]";ka=[]
    for m in Q[n]:
        if m[0] is True:
            qb+=r"\item "+tx(m[1])+r" \quad True\quad False";ka.append(m[2]);continue
        o=[m[1]]+m[2];random.shuffle(o);c=chr(65+o.index(m[1]))
        qb+=r"\item "+tx(m[0])+r"\begin{enumerate}[label=\Alph*.,itemsep=0pt]"+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}"
        ka.append(r"\textbf{%s}. "%c+m[3])
    qb+=r"\end{enumerate}"
    spec='@{}l>{\\raggedright\\arraybackslash}p{3.9cm}'+'c'*len(cols)+'@{}'
    t=r"{\footnotesize\begin{tabular}{%s}\toprule Run & Settings to enter & "%spec+" & ".join(tx(c) for c in cols)+r"\\\midrule "
    for r in rows: t+=tx(r[0])+" & "+tx(r[1])+" & "+" & ".join([r"\blank"]*len(cols))+r"\\[3pt] "
    L.append(t+r"\bottomrule\end{tabular}}\par\medskip\textbf{Questions}"+qb+"\n")
    k=r"\Needspace{12\baselineskip}\section*{Lab Exercise %d: %s}"%(n,tx(title))
    k+=r"{\footnotesize\begin{tabular}{@{}l"+"c"*len(cols)+r"@{}}\toprule Run & "+" & ".join(tx(c) for c in cols)+r"\\\midrule "
    for r in rows: k+=tx(r[0])+" & "+" & ".join(r[2])+r"\\ "
    k+=r"\bottomrule\end{tabular}}\par\smallskip\begin{enumerate}[itemsep=1pt]"+"".join(r"\item "+tx(a) for a in ka)+r"\end{enumerate}"+"\n"
    K.append(k)
open('Lab_Manual.tex','w').write("".join(L)+"".join(K)+r"\end{document}")
print('ok')
