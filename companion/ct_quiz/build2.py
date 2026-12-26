import random,re,os,subprocess
from PIL import Image
from items import ITEMS
toc=open('/home/ubuntu/VentiVerse_VAlidation_Articles/book/main.toc').read()
chap={}
for n,t in re.findall(r"\\contentsline \{chapter\}\{\\numberline \{(\d+)\}(.*?)\}\{\d+\}\{chapter",toc): chap[t]=n
def cnum(title):
    for t,n in chap.items():
        if t.startswith(title.split(':')[0][:25]): return n
    return '?'
it=[list(x) for x in ITEMS]
for x in it: x[3]=re.sub(r"\s*\([^()]*(arrow|label)[^()]*\)","",x[3])
random.seed(20261224)
order=it[:];random.shuffle(order)
letters=it[:];random.shuffle(letters)
L={x[0]:chr(65+i) for i,x in enumerate(letters)}
A=lambda k:os.path.abspath(f'ann/{k}.jpg')
S=lambda k:os.path.abspath(f'key/{k}.jpg')
n=len(it)
D={
'aecopd':['Status asthmaticus','Cystic fibrosis','Lobar pneumonia','Idiopathic pulmonary fibrosis'],
'asth':['COPD with emphysema','Cystic fibrosis','Tracheobronchomalacia','Spontaneous pneumothorax'],
'bos':['Status asthmaticus','Idiopathic pulmonary fibrosis','Chronic thromboembolic pulmonary hypertension','Hypersensitivity pneumonitis'],
'bx':['COPD with emphysema','Idiopathic pulmonary fibrosis','Lobar pneumonia','Sarcoidosis'],
'cb':['Tracheal stenosis','Bronchiectasis (non-CF)','Status asthmaticus','Idiopathic pulmonary fibrosis'],
'cf':['Idiopathic pulmonary fibrosis','COPD with emphysema','Bronchiolitis obliterans syndrome','Lobar pneumonia'],
'copd':['Cystic fibrosis','Lymphangioleiomyomatosis','Status asthmaticus','Bronchiectasis (non-CF)'],
'efl':['Tracheobronchomalacia','Tracheal stenosis','Normal adult','Idiopathic pulmonary fibrosis'],
'gbs':['Kyphoscoliosis','Idiopathic pulmonary fibrosis','Lobar pneumonia','COPD with emphysema'],
'ipf':['Bronchiectasis (non-CF)','Acute respiratory distress syndrome (diffuse)','Cystic fibrosis','COPD with emphysema'],
'ks':['Lobar pneumonia','Idiopathic pulmonary fibrosis','Obstructive sleep apnea','COPD with emphysema'],
'lp':['Acute respiratory distress syndrome (diffuse)','Postoperative atelectasis','Idiopathic pulmonary fibrosis','Bronchiectasis (non-CF)'],
'mg':['Kyphoscoliosis','Lobar pneumonia','Sarcoidosis','Idiopathic pulmonary fibrosis'],
'normal':['COPD with emphysema','Expiratory flow limitation','Idiopathic pulmonary fibrosis','Bronchiolitis obliterans syndrome'],
'ovl':['Obstructive sleep apnea','COPD with emphysema','Tracheal stenosis','Kyphoscoliosis'],
'osa':['Tracheobronchomalacia','Tracheal stenosis','Vocal cord dysfunction','Congenital central hypoventilation syndrome'],
'tbm':['Tracheal stenosis','Obstructive sleep apnea','Expiratory flow limitation','Status asthmaticus'],
'ts':['Tracheobronchomalacia','Obstructive sleep apnea','COPD with chronic bronchitis','Vocal cord paralysis'],
'ards_pheno':['Lobar pneumonia','Idiopathic pulmonary fibrosis','Bronchiolitis obliterans syndrome','COPD with emphysema'],
}
OPT={};CORR={}
for x in order:
    o=[x[1]]+D[x[0]];assert len(set(o))==5,x[0];random.shuffle(o)
    OPT[x[0]]=o;CORR[x[0]]=chr(65+o.index(x[1]))
d=r"""\documentclass[11pt]{article}
\usepackage[letterpaper,margin=0.8in]{geometry}\usepackage{graphicx,fontspec,enumitem,array}
\setmainfont{TeX Gyre Termes}\pagestyle{plain}\setlength{\parindent}{0pt}
\begin{document}
{\Large\bfseries Thoracic CT Quiz}\par\medskip
Images from the \emph{VentiVerse} CT plates. The labels point to the key findings; titles that name the disease have been removed.\par\medskip
\textbf{Instructions.} For each image (1--%d), choose the \emph{one} diagnosis that best fits the labelled findings. Each question has five choices and only one correct answer. Record your answers on the answer sheet at the end of the quiz. Answers and explanations are at the back.\par\bigskip
"""%n
for i,x in enumerate(order,1):
    d+=r"\begin{minipage}{\linewidth}\textbf{%d.}\ Which diagnosis best fits this image?\par\smallskip\centering\includegraphics[width=\linewidth,height=0.33\textheight,keepaspectratio]{%s}\par\smallskip\raggedright\begin{enumerate}[label=\Alph*.,itemsep=0pt,topsep=2pt,leftmargin=2.5em]"%(i,A(x[0]))+"".join(r"\item "+o for o in OPT[x[0]])+r"\end{enumerate}\end{minipage}\par\vspace{1.4em}"+"\n"
d+=r"\clearpage{\Large\bfseries Answer Sheet}\par\medskip Circle one letter for each image.\par\bigskip\renewcommand{\arraystretch}{1.6}\begin{tabular}{|c|c|c|c|c|c|}\hline\textbf{Image}&&&&&\\\hline"+"\n"
for i in range(1,n+1):d+="%d & A & B & C & D & E\\\\\\hline\n"%i
d+=r"\end{tabular}\renewcommand{\arraystretch}{1}\clearpage{\Large\bfseries Answer Key}\par\medskip Each answer shows the plate as printed in the book, with its title, and the findings that point to the diagnosis.\par\bigskip"
d+=r"\begin{tabular}{|c|c|l|c|}\hline\textbf{Image}&\textbf{Answer}&\textbf{Diagnosis}&\textbf{Book chapter}\\\hline"+"\n"
for i,x in enumerate(order,1):d+="%d & %s & %s & %s\\\\\\hline\n"%(i,CORR[x[0]],x[1],cnum(x[2]))
d+=r"\end{tabular}\clearpage"+"\n"
for i,x in enumerate(order,1):
    d+=r"\begin{minipage}{\linewidth}{\large\bfseries %d.\ %s.\ %s}\par\smallskip{\small Book chapter %s: %s}\par\smallskip\centering\includegraphics[width=\linewidth,height=0.34\textheight,keepaspectratio]{%s}\par\smallskip\raggedright %s\end{minipage}\par\vspace{1.5em}"%(i,CORR[x[0]],x[1],cnum(x[2]),x[2],S(x[0]),x[3])+"\n"
d+=r"\end{document}"
os.makedirs('v2/doc',exist_ok=True)
open('v2/doc/VentiVerse_CT_Quiz.tex','w').write(d)
print([(i,CORR[x[0]],x[0]) for i,x in enumerate(order,1)])
