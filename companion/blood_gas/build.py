import random,re
from calc import *
from data import S,P,PUB
random.seed(20261224)
def tx(s,esc=True):
    if esc: s=s.replace('%','\\%').replace('&','\\&')
    s=re.sub(r'\b(Pa|PA|Fi|Sp|Sa|V|)(CO|O)2\b',lambda m:m.group(1)+m.group(2)+'$_2$',s)
    s=re.sub(r'\bHCO3\b','HCO$_3^-$',s); s=s.replace('FEV1','FEV$_1$').replace(' x ',' $\\times$ ')
    s=re.sub(r'\bFi O','FiO',s)
    return s
def mcq(m):
    o=[m[1]]+m[2]; random.shuffle(o); return o,chr(65+o.index(m[1]))
L=[];K=[]
pre=r"""\documentclass[11pt,oneside,openany]{book}
\usepackage[letterpaper,margin=0.85in]{geometry}\usepackage{fontspec,enumitem,array,booktabs,amsmath,needspace}
\setmainfont{TeX Gyre Termes}\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\newcommand{\blank}{\underline{\hspace{6em}}}
\newcommand{\gasbox}[1]{\par\smallskip\fbox{\parbox{0.96\linewidth}{#1}}\par\smallskip}
\begin{document}
\begin{titlepage}\centering\vspace*{2in}{\Huge\bfseries VentiVerse Blood-Gas Workbook}\par\bigskip{\Large Companion to \emph{Mathematical Modeling of Mechanical Ventilation}}\par\vfill
{\large Arterial blood gases from VentiVerse simulations and published case studies, with worked answers at the back}\end{titlepage}
\chapter*{How to use this workbook}
Each case gives an arterial blood gas and a short clinical setting. Work out the bicarbonate, name the acid--base disorder and its compensation, assess oxygenation, and answer the multiple-choice question (one correct answer). Worked answers are collected in the Answer Key at the back.

\textbf{Where the numbers come from.} Parts 2 and 3 use VentiVerse simulation output: each value is the end-of-run mean of the named casebook run (case number shown in brackets, e.g.\ [T09]). These are model values, not patient measurements. Part 4 uses blood gases \emph{published} in the cited papers and places them beside the VentiVerse result for the same patient; published values are always labelled as such. Every case gives the book chapter that discusses the disease.

\textbf{Conventions.} Barometric pressure 760 mmHg, water vapour 47 mmHg, respiratory quotient 0.8: the same constants VentiVerse uses. Bicarbonate is calculated from pH and PaCO2, so answers are approximate ($\pm$1 mmol/L).
\chapter{The toolkit}
\section*{Normal arterial values (adult, sea level, room air)}
\begin{tabular}{ll}\toprule pH & 7.35--7.45\\ PaCO2 & 35--45 mmHg\\ HCO3 & 22--26 mmol/L\\ PaO2 & 80--100 mmHg (falls with age)\\ SaO2 & 95--99\%\\ A--a gradient on air & about age/4 + 4 mmHg\\ P/F ratio & above 400\\\bottomrule\end{tabular}
\section*{Equations every RT should know}
\begin{description}[leftmargin=1em,style=nextline]
\item[Henderson--Hasselbalch] $\mathrm{pH}=6.1+\log_{10}\dfrac{[\mathrm{HCO_3^-}]}{0.0307\times P_{a\mathrm{CO_2}}}$, \quad so \quad $[\mathrm{HCO_3^-}]=0.0307\,P_{a\mathrm{CO_2}}\,10^{(\mathrm{pH}-6.1)}$
\item[Alveolar ventilation] $P_{a\mathrm{CO_2}}=\dfrac{0.863\,\dot V_{\mathrm{CO_2}}}{\dot V_A}$, \quad $\dot V_A=f\,(V_T-V_D)$
\item[Alveolar gas] $P_{A\mathrm{O_2}}=F_{I\mathrm{O_2}}(P_B-47)-\dfrac{P_{a\mathrm{CO_2}}}{0.8}$ \quad (on air at sea level: $149.7-P_{a\mathrm{CO_2}}/0.8$)
\item[A--a gradient and P/F] $P_{A\mathrm{O_2}}-P_{a\mathrm{O_2}}$; \quad $P/F=P_{a\mathrm{O_2}}/F_{I\mathrm{O_2}}$
\item[Bohr--Enghoff dead space] $V_D/V_T=(P_{a\mathrm{CO_2}}-P_{\bar E\mathrm{CO_2}})/P_{a\mathrm{CO_2}}$
\item[Oxygen content] $C_{a\mathrm{O_2}}=1.34\,\mathrm{Hb}\,S_{a\mathrm{O_2}}+0.003\,P_{a\mathrm{O_2}}$ (mL/dL)
\item[Expected compensation] Respiratory acidosis: HCO3 rises 1 (acute) or 3.5 (chronic) mmol/L per 10 mmHg PaCO2 above 40. Respiratory alkalosis: HCO3 falls 2 (acute) or 5 (chronic) per 10 mmHg below 40. Metabolic acidosis (Winter): expected PaCO2 $=1.5\,\mathrm{HCO_3^-}+8\pm2$.
\end{description}
\section*{A six-step method}
\begin{enumerate}[itemsep=0pt]\item Is the pH acidaemic, alkalaemic or normal? \item Is the PaCO2 the cause (respiratory) or the response (metabolic)? \item Calculate HCO3 and compare with the expected compensation: acute, chronic, or a second disorder? \item Calculate PAO2, the A--a gradient and P/F. \item Is the hypoxaemia from hypoventilation (normal gradient), V/Q mismatch (corrects with oxygen) or shunt (does not)? \item Fit the gas to the patient and the ventilator settings before changing anything.\end{enumerate}
"""
L.append(tx(pre,False))
L.append(r"\chapter{Single gases}"+"\n")
K.append(r"\chapter*{Answer Key}\addcontentsline{toc}{chapter}{Answer Key}\section*{Part 2: Single gases}"+"\n")
for i,c in enumerate(S,1):
    cid,ch,pt,st,pH,pc,po,sa,fi,age,m=c
    hc=hco3(pH,pc); cl,ac,chx=classify(pH,pc,hc)
    o,cor=mcq(m)
    vals=f"pH {pH:.2f} \\quad PaCO2 {pc} mmHg"+(f" \\quad PaO2 {po} mmHg" if po else "")+(f" \\quad SaO2 {sa}%" if sa else "")+(f" \\quad FiO2 {fi:.2f}" if fi else "")
    q=[r"Calculate HCO3: \blank\ mmol/L.","Name the acid--base disorder and its compensation."]
    if po and fi: q.append("Calculate PAO2, the A--a gradient and the P/F ratio.")
    L.append(tx(r"\Needspace{14\baselineskip}\section*{Case %d \normalfont\small [%s; book chapter %s]}%s.\gasbox{\textbf{Setting:} %s\\ %s}"%(i,cid,ch,pt,st,vals)))
    L.append(r"\begin{enumerate}[label=\alph*),itemsep=1pt]"+"".join(r"\item "+tx(x) for x in q)+r"\item "+tx(m[0])+r"\begin{enumerate}[label=\Alph*.,itemsep=0pt]"+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}\end{enumerate}"+"\n")
    a=[f"HCO3 = 0.0307 x {pc} x $10^{{({pH:.2f}-6.1)}}$ = {hc:.1f} mmol/L."]
    if ac is not None:
        a.append(f"Expected HCO3 if acute: {ac:.1f}; if chronic: {chx:.1f}. Interpretation: {cl}.")
    else: a.append(f"Interpretation: {cl}.")
    if po and fi:
        pA=pao2A(fi,pc); a.append(f"PAO2 = {fi:.2f} x 713 - {pc}/0.8 = {pA:.0f} mmHg; A--a gradient = {pA-po:.0f} mmHg"+(f" (expected about {age/4+4:.0f} for age)" if fi==0.21 and age>=18 else "")+f"; P/F = {po/fi:.0f}.")
    a.append(f"MCQ: \\textbf{{{cor}}}. {m[3]}")
    K.append(tx(r"\textbf{Case %d.} "%i+" ".join(a))+"\n\n")
L.append(r"\chapter{Paired gases: what changed and why?}"+"\nEach table shows the same patient after one change. All values are VentiVerse simulation output.\n")
K.append(r"\section*{Part 3: Paired gases}"+"\n")
for j,p in enumerate(P,1):
    cid,ch,title,pt,rows,qs=p
    L.append(tx(r"\Needspace{16\baselineskip}\section*{Set %d: %s \normalfont\small [%s; book chapter %s]}%s\par\smallskip"%(j,title,cid,ch,pt)))
    t=r"{\small\begin{tabular}{@{}lrrrrrr@{}}\toprule Setting & pH & PaCO2 & PaO2 & SaO2 & RR & VT (mL)\\\midrule ";t=tx(t,False)
    for r in rows: t+=" & ".join(tx(z) for z in [r[0],f"{r[1]:.2f}",str(r[2]),str(r[3] or '--'),str(r[4] or '--'),str(r[5]),str(r[6])])+r"\\"
    L.append(t+r"\bottomrule\end{tabular}}"+"\n"+r"\begin{enumerate}[label=\alph*),itemsep=1pt]"+"".join(r"\item "+tx(x[0]) for x in qs)+r"\end{enumerate}"+"\n")
    K.append(tx(r"\textbf{Set %d.} "%j+" ".join(f"({chr(97+k)}) {x[1]}" for k,x in enumerate(qs)))+"\n\n")
L.append(r"\chapter{Published gases beside the model}"+"\nEach case gives a blood gas \\emph{published} in the cited paper and the VentiVerse value for the same patient. Interpret the published gas first, then judge the agreement. Where the model disagrees, the casebook article states why.\n")
K.append(r"\section*{Part 4: Published gases}"+"\n")
for k,u in enumerate(PUB,1):
    cid,ch,cit,pt,pv,vv,m=u
    o,cor=mcq(m)
    pub=", ".join(x for x in [f"pH {pv[0]:.2f}" if pv[0] else "",f"PaCO2 {pv[1]} mmHg",f"PaO2 {pv[2]} mmHg" if pv[2] else ""] if x)
    L.append(tx(r"\Needspace{12\baselineskip}\section*{Case P%d \normalfont\small [%s; book chapter %s]}%s.\gasbox{\textbf{Published (%s):} %s\\ \textbf{%s:}%s}"%(k,cid,ch,pt,cit,pub,vv.split(':',1)[0],vv.split(':',1)[1])))
    L.append(r"\begin{enumerate}[label=\alph*),itemsep=1pt]\item "+tx("Interpret the published gas.")+r"\item "+tx(m[0])+r"\begin{enumerate}[label=\Alph*.,itemsep=0pt]"+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}\end{enumerate}"+"\n")
    if pv[0]:
        hc=hco3(pv[0],pv[1]); cl=classify(pv[0],pv[1],hc)[0]; a=f"(a) HCO3 about {hc:.1f} mmol/L: {cl}."
    else: a="(a) No pH was published, so the acid--base state cannot be fully classified; PaCO2 shows hypoventilation"+(" and PaO2 hypoxaemia." if pv[2] else ".")
    K.append(tx(r"\textbf{Case P%d.} "%k+a+f" (b) \\textbf{{{cor}}}. "+m[3])+"\n\n")
open('ABG_Workbook.tex','w').write("".join(L)+"".join(K)+r"\end{document}")
print('ok')
