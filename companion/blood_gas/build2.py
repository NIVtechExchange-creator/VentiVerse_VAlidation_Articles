import random,re
from calc import hco3,pao2A
from data import S,P
from mcq2 import *
from build import tx
random.seed(20261225)
def mk(m):
    o=[m[1]]+m[2]; random.shuffle(o); return o,chr(65+o.index(m[1]))
def ab_mcq(k):
    pool=[c for c in CAT if c!=k and c not in NOEX.get(k,[])]
    pref={'cra':['ara','norm','mix','malk'],'aoc':['ara','cra','mix','mac'],'ara':['cra','aoc','mix','mac'],'mix':['ara','cra','mac','aoc'],'norm':['cra','ralk','mac','malk'],'rmalk':['ralk','malk','mac','norm']}[k]
    return ('Which interpretation fits this gas best?',CAT[k],[CAT[x] for x in pref],WHY[k])
def ox_mcq(k):
    return ('What is the main cause of the low PaO2?',OXO[k],[OXO[x] for x in OXO if x!=k],OXWHY[k])
src=open('build.py').read(); pre=src[src.index('pre=r"""')+8:src.index('"""\nL.append(tx(pre')]
pre=pre.replace("Each case gives an arterial blood gas and a short clinical setting. Work out the bicarbonate, name the acid--base disorder and its compensation, assess oxygenation, and answer the multiple-choice question (one correct answer). Worked answers are collected in the Answer Key at the back.","Each case gives an arterial blood gas and a short clinical setting, followed by multiple-choice questions with five choices and one correct answer. Answers and explanations are in the Answer Key at the back.")
pre=re.sub(r"\\textbf\{Where the numbers come from\.\}.*?\n","\\\\textbf{Where the numbers come from.} The blood gases are VentiVerse simulation output: model patients run on the simulator, not measurements from real patients.\n",pre,flags=re.S)
pre=pre.replace(" Bicarbonate is calculated from pH and PaCO2, so answers are approximate ($\\pm$1 mmol/L).","")
pre=re.sub(r"\\item\[Henderson--Hasselbalch\].*?\n","",pre)
pre=pre.replace("\\item Calculate HCO3 and compare with the expected compensation: acute, chronic, or a second disorder?","\\item Compare the HCO3 with the expected compensation: acute, chronic, or a second disorder?")
pre=pre.replace(r"\chapter{The toolkit}",r"\chapter*{Part 1: The toolkit}").replace(r"\begin{document}",r"\pagestyle{plain}\begin{document}")
L=[tx(pre,False),r"\chapter*{Part 2: Single gases}"+"\n"];K=[r"\chapter*{Answer Key}\addcontentsline{toc}{chapter}{Answer Key}\section*{Part 2: Single gases}"+"\n"]
def qblock(ms):
    out=r"\begin{enumerate}[label=\alph*),itemsep=2pt]";keys=[]
    for m in ms:
        o,c=mk(m); keys.append((c,m[3]))
        out+=r"\item "+tx(m[0])+r"\begin{enumerate}[label=\Alph*.,itemsep=0pt]"+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}"
    return out+r"\end{enumerate}"+"\n",keys
for i,c in enumerate(S,1):
    cid,ch,pt,st,pH,pc,po,sa,fi,age,m=c
    vals=f"pH {pH:.2f} \\quad PaCO2 {pc} mmHg \\quad HCO3 {hco3(pH,pc):.0f} mmol/L"+(f" \\quad PaO2 {po} mmHg" if po else "")+(f" \\quad SaO2 {sa}%" if sa else "")+(f" \\quad FiO2 {fi:.2f}" if fi else "")
    ms=([ab_mcq(AB[i])] if i in AB else [])+([ox_mcq(OXY[i])] if i in OXY else [])+[m]
    b,keys=qblock(ms)
    L.append(tx(r"\Needspace{14\baselineskip}\section*{Case %d}%s.\gasbox{\textbf{Setting:} %s\\ %s}"%(i,pt,st,vals))+b)
    K.append(tx(r"\textbf{Case %d.} "%i+" ".join(f"({chr(97+j)}) \\textbf{{{k}}}. {w}" for j,(k,w) in enumerate(keys)))+"\n\n")
L.append(r"\chapter*{Part 3: Paired gases: what changed and why?}"+"\nEach table shows the same patient after one change.\n")
K.append(r"\section*{Part 3: Paired gases}"+"\n")
for j,p in enumerate(P,1):
    cid,ch,title,pt,rows,qs=p
    t=tx(r"{\small\begin{tabular}{@{}lrrrrrr@{}}\toprule Setting & pH & PaCO2 & PaO2 & SaO2 & RR & VT (mL)\\\midrule ",False)
    for r in rows: t+=" & ".join(tx(z) for z in [r[0],f"{r[1]:.2f}",str(r[2]),str(r[3] or '--'),str(r[4] or '--'),str(r[5]),str(r[6])])+r"\\"
    b,keys=qblock(PM[cid])
    L.append(tx(r"\Needspace{18\baselineskip}\section*{Set %d: %s}%s\par\smallskip"%(j,title,pt))+t+r"\bottomrule\end{tabular}}"+"\n"+b)
    K.append(tx(r"\textbf{Set %d.} "%j+" ".join(f"({chr(97+n)}) \\textbf{{{k}}}. {w}" for n,(k,w) in enumerate(keys)))+"\n\n")
doc="".join(L)+"".join(K)+r"\end{document}"
doc=doc.replace("Arterial blood gases from VentiVerse simulations and published case studies, with worked answers at the back","Arterial blood gases from VentiVerse simulations, with answers at the back")
open('ABG_Workbook.tex','w').write(doc);print('ok')
