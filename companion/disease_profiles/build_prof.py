import re,math,os,sys
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
import p1,p2,p3,prose1,prose2,prose3
P=p1.P+p2.P+p3.P
X={**prose1.X,**prose2.X,**prose3.X}
for p in P: p.update(X[p['ch']])
import origins
for p in P:
    if p['ch'] in origins.O: p['lede']=p['lede'].rstrip()+' '+origins.O[p['ch']]
os.makedirs('figs',exist_ok=True)
plt.rcParams.update({'font.family':'serif','font.size':9})
def tx(s):
    s=s.replace('&','\\&')
    s=re.sub(r'(?<!\\)%','\\%',s)
    s=re.sub(r'\b(Pa|PA|Fi|Sp|Sa|PE|Ptc)(CO|O)2\b',lambda m:m.group(1)+m.group(2)+'$_2$',s)
    s=re.sub(r'\b(CO|O)2\b',lambda m:m.group(1)+'$_2$',s)
    s=re.sub(r'\[(\d+(?:,\d+)*)\]',r'\\textsuperscript{[\1]}',s)
    return s
def forest(p):
    r=[x for x in p['rows'] if x[6] is not None]
    if not r: return None
    fig,ax=plt.subplots(figsize=(6.2,0.42*len(r)+0.9))
    for i,x in enumerate(r):
        y=len(r)-1-i
        harm='harm' in x[4]
        ax.plot([x[6],x[7]],[y,y],color='black',lw=1.2)
        ax.plot(x[5],y,marker='o' if harm else 's',ms=7,mfc='white' if harm else 'black',mec='black')
        ax.text(1.02,y,'%.2f (%.2f--%.2f)'%(x[5],x[6],x[7]),transform=ax.get_yaxis_transform(),va='center',fontsize=8)
    ax.axvline(1,color='black',ls='--',lw=0.8)
    ax.set_xscale('log');ax.set_xlim(0.01,20)
    ax.set_xticks([0.01,0.1,0.5,1,2,10]);ax.set_xticklabels(['0.01','0.1','0.5','1','2','10']);ax.minorticks_off()
    ax.set_yticks(range(len(r)));ax.set_yticklabels([(x[0]+': '+x[3]).replace('\\"o','ö').replace("\\'e",'é').replace("\\'",'') for x in r][::-1],fontsize=8)
    ax.set_ylim(-0.7,len(r)-0.3)
    ax.set_xlabel('Ratio (log scale).  $\\leftarrow$ favours treatment   |   higher risk $\\rightarrow$',fontsize=8)
    for s in ('top','right'):ax.spines[s].set_visible(False)
    f='figs/forest_%d.pdf'%p['ch'];fig.tight_layout();fig.savefig(f);plt.close(fig);return f
L=[]
for p in P:
    f=forest(p)
    L.append(r"\chapter{%s}\markboth{%s}{}"%(tx(p['name']),tx(p['name'])))
    L.append(r"{\small\itshape Disease profile for Chapter %d of the main book.}\par\medskip"%p['ch'])
    L.append(tx(p['lede'])+r"\par\medskip")
    L.append(r"\noindent\fbox{\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{\textbf{At a glance}\par\smallskip\begin{tabular}{@{}>{\raggedright\arraybackslash}p{1.25in}>{\raggedright\arraybackslash}p{\dimexpr\linewidth-1.45in}@{}}"+r"\\[2pt]".join(r"\textbf{%s} & %s"%(k,tx(v)) for k,v in p['glance'])+r"\end{tabular}}}\par\medskip")
    L.append(r"\section*{History}\begin{description}[itemsep=1pt,leftmargin=1.1in,labelwidth=1in,font=\normalfont\bfseries]"+"".join(r"\item[%s] %s"%(y,tx(t)) for y,t in p['hist'])+r"\end{description}")
    for h,k in (('Who it affects','who'),('How it affects breathing','how'),('Natural history and survival','nat'),('Treatments','tx'),('How ventilation changed the outcome','mv')):
        L.append(r"\section*{%s}%s"%(h,tx(p[k])))
    if p['rows']:
        L.append(r"\par\smallskip{\footnotesize\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}p{1.15in}>{\raggedright\arraybackslash}p{0.9in}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{0.95in}>{\raggedright\arraybackslash}p{1.25in}@{}}\toprule\textbf{Study}&\textbf{Design}&\textbf{Comparison}&\textbf{Outcome}&\textbf{Effect (95\% CI)}\\\midrule ")
        for x in p['rows']:
            e='%s %.2f'%(x[4],x[5])+(' (%.2f--%.2f)'%(x[6],x[7]) if x[6] is not None else '')
            L.append(r"%s&%s&%s&%s&%s\\"%(x[0],tx(x[1]),tx(x[2]),tx(x[3]),tx(e)))
        L.append(r"\bottomrule\end{tabularx}}")
        notes=[x[8] for x in p['rows'] if x[8]]
        if notes: L.append(r"{\footnotesize\par Notes: "+'; '.join(tx(n) for n in sorted(set(notes)))+r".}")
        if f: L.append(r"\par\Needspace{12\baselineskip}\medskip{\centering\includegraphics[width=0.92\linewidth]{%s}\par}"%f)
    else:
        L.append(r"\par\smallskip{\footnotesize\itshape No randomised or comparative study with a ratio and confidence interval was found for this condition, so no forest plot is shown.}")
    L.append(r"\section*{Sources}{\footnotesize\sloppy\begin{enumerate}[label={[\arabic*]},itemsep=0pt]"+"".join(r"\item "+tx(s) for s in p['src'])+r"\end{enumerate}}")
open('profiles_body.tex','w').write("\n".join(L))
print(len(P),sum(1 for p in P if p['rows']))
