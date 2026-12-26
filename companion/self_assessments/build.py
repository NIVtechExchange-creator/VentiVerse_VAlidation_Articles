import re,random
import sa1,sa2,sa3,sa4,sa5,sa6,sa7,sa8,os,zlib
NEWONLY=os.environ.get('NEWONLY')=='1'
Q={};[Q.update(m.A) for m in (sa1,sa2,sa3,sa4)]
for m in (sa5,sa6):
    for k,v in m.A.items(): Q.setdefault(k,[]).extend(v)
NEW=set()
if NEWONLY: Q={}
for k,v in [kv for m in (sa7,sa8) for kv in m.A.items()]:
    Q.setdefault(k,[]).extend(v); NEW.update(id(q) for q in v)
toc=open('/home/ubuntu/VentiVerse_VAlidation_Articles/book/main.toc').read()
T={int(n):t for n,t in re.findall(r'\\contentsline \{chapter\}\{\\numberline \{(\d+)\}(.*?)\}\{\d+\}\{chapter',toc)}
T[41]='Acute Exacerbation of COPD'; T[48]='Bronchiolitis Obliterans'
PARTS=[(1,'Engineering View of the Respiratory System'),(3,'Mathematical Methods for High-Speed Computing'),(6,'Respiratory Physiology'),(12,'Modes of Mechanical Ventilation'),(17,'The Patient on the Ventilator in Practice'),(22,'Disease Models'),(58,'Synthesis and the Servo Lung')]
def tx(s):
    s=s.replace('_','\\_').replace('%','\\%').replace('&','\\&').replace('^','\\textasciicircum{}')
    s=re.sub(r'\b(Pa|PA|Fi|Sp|Sa|PE|PET|Sv|Ca|DO|V|P)(CO|O)2\b',lambda m:m.group(1)+m.group(2)+'$_2$',s)
    s=re.sub(r'\bbeta-2\b','beta-2',s)
    return s
random.seed(20261227)
pre=r"""\documentclass[11pt,oneside,openany]{book}
\usepackage[letterpaper,margin=0.85in]{geometry}\usepackage{fontspec,enumitem,needspace,multicol,graphicx}
\setmainfont{TeX Gyre Termes}\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}\pagestyle{plain}
\begin{document}
\begin{titlepage}\centering\vspace*{2in}{\Huge\bfseries Chapter Self-Assessments}\par\bigskip{\Large Companion to \emph{Mathematical Modeling of Mechanical Ventilation and Respiratory Physiology}}\par\vfill{\large %d questions, with answers and explanations at the back}\end{titlepage}
\chapter*{How to use these self-assessments}
There is one self-assessment for each chapter of the main book, headed with that chapter's number and title. The disease chapters (Chapters 23--57) have more questions. Many questions go beyond the chapter to related respiratory physiology, disease, waveforms, equations every respiratory therapist should know and the history of mechanical ventilation.

Chart questions show black-and-white ventilator scalars, loops, readouts, capnograms, oximetry or physiology curves; the waveforms come from a single-compartment equation-of-motion model and are teaching illustrations, not patient recordings. Multiple-choice and chart questions have five choices and one correct answer. True/false questions are marked T / F. Answers and short explanations are in the Answer Key at the back.
"""
nf=0;L=[];K=[r"\chapter*{Answer Key}"+"\n"];n=0;cnt={}
pi=0
for ch in sorted(Q):
    hd=None
    while pi<len(PARTS) and ch>=PARTS[pi][0]:
        hd=PARTS[pi][1];pi+=1
    if hd: L.append(r"\chapter*{%s}"%hd+"\n")
    L.append(r"\Needspace{10\baselineskip}\section*{Chapter %d: %s}\begin{enumerate}[itemsep=3pt]"%(ch,tx(T[ch])))
    K.append(r"\Needspace{4\baselineskip}\subsection*{Chapter %d: %s}\begin{enumerate}[itemsep=0pt,topsep=1pt]\small "%(ch,tx(T[ch])))
    for q in Q[ch]:
        n+=1
        if q[0]=='T':
            L.append(r"\item[] \makebox[2em][l]{%d.}"%len([1 for _ in range(0)]) if False else r"\item "+tx(q[1])+r"\par\hspace*{1.5em}True \quad/\quad False")
            K.append(r"\item \textbf{%s}. %s"%('True' if q[2] else 'False',tx(q[3])))
        elif q[0]=='F':
            nf+=1
            o=[q[3]]+q[4];assert len(set(o))==5,q[2];random.shuffle(o);c=chr(65+o.index(q[3]));cnt[c]=cnt.get(c,0)+1
            L.append(r"\item \textbf{Chart %d.} "%nf+tx(q[2])+r"\par\nopagebreak\smallskip{\centering\includegraphics[width=0.78\linewidth,height=2.3in,keepaspectratio]{figs/%s.pdf}\par}\begin{enumerate}[label=\Alph*.,itemsep=0pt,topsep=1pt]"%q[1]+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}")
            K.append(r"\item \textbf{%s. %s.} %s"%(c,tx(q[3]),tx(q[5])))
        else:
            o=[q[2]]+q[3];assert len(set(o))==5,q[1];(random.Random(zlib.crc32(q[1].encode())).shuffle(o) if id(q) in NEW else random.shuffle(o));c=chr(65+o.index(q[2]));cnt[c]=cnt.get(c,0)+1
            L.append(r"\item "+tx(q[1])+r"\begin{enumerate}[label=\Alph*.,itemsep=0pt,topsep=1pt]"+"".join(r"\item "+tx(x) for x in o)+r"\end{enumerate}")
            K.append(r"\item \textbf{%s. %s.} %s"%(c,tx(q[2]),tx(q[4])))
    L.append(r"\end{enumerate}"+"\n");K.append(r"\end{enumerate}"+"\n")
open('New_Equation_Questions.tex' if NEWONLY else 'Self_Assessments.tex','w').write(pre%n+"".join(L)+"".join(K)+r"\end{document}")
print(n,nf,cnt,sorted(set(range(1,60))-set(Q)))
