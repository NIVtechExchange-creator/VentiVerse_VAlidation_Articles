import numpy as np, matplotlib, os
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family':'serif','font.serif':['TeX Gyre Termes','DejaVu Serif'],'font.size':9,'axes.linewidth':0.6,'pdf.fonttype':42})
# VentiVerse adult presets (multipliers of Cl=200, Ccw=200 mL/cmH2O at 70 kg, R=5 cmH2O/L/s; no tube)
P={'Normal':(1,1,1,70,'N'),'ALS':(1,.95,.90,70,'M'),'Duchenne / NMD':(1,.70,.65,45,'M'),'Myasthenic crisis':(1,.45,.65,65,'M'),
'Guillain–Barré':(1,.55,.90,70,'M'),'SCI C3–C4':(1,.85,.62,70,'M'),'COPD, stable':(2.5,1.15,1,70,'O'),'AECOPD':(4.0,1.20,1,72,'O'),
'Status asthmaticus':(6.1,.20,1,62,'O'),'IPF':(1,.25,1,65,'L'),'Kyphoscoliosis':(1,.90,.40,65,'W'),'Pneumonia':(1.15,.75,1,72,'L'),
'ARDS, moderate':(1.10,.15,1,75,'L'),'ARDS, severe':(1.20,.10,1,78,'L'),'OHS':(1.60,.40,.40,127,'W'),'OHS + obstruction':(3.5,.35,.35,125,'O'),
'Post-op atelectasis':(1.10,1.0,.55,82,'W')}
def mech(R,Cl,Ccw,w):
    b=1.4286*w*2; C=1/(1/(Cl*b)+1/(Ccw*b)); return 5*R, C, 5*R*C/1000
CAT={'N':'Normal','O':'Obstructive','L':'Restrictive: lung','W':'Restrictive: chest wall / obesity','M':'Neuromuscular'}
def styles(col):
    if col: return {'N':('k','o'),'O':('#b22222','s'),'L':('#1f4e9a','^'),'W':('#2e7d32','D'),'M':('#7b3fa0','v')}
    return {'N':('k','o'),'O':('k','s'),'L':('k','^'),'W':('k','D'),'M':('k','v')}
def disease_map(col):
    st=styles(col); fig,ax=plt.subplots(figsize=(7.5,5.2))
    C=np.linspace(5,160,300)
    for tau in (0.1,0.25,0.5,1.0,2.0):
        ax.plot(C,tau*1000/C,ls=':',color='0.55',lw=0.7); 
        xl,yl=(152,tau*1000/152*1.05) if tau>=0.5 else (tau*1000/2.85,2.85); ax.text(xl,yl,f'τ = {tau:g} s',fontsize=7,color='0.4',ha='right' if tau>=0.5 else 'left')
    seen=set(); low=sorted([n for n,v in P.items() if v[0]==1],key=lambda n:mech(*P[n][:4])[1]); off={n:(-14-11*(i%3)) for i,n in enumerate(low)}
    for n,(R,Cl,Ccw,w,c) in P.items():
        r,Cr,t=mech(R,Cl,Ccw,w); colr,m=st[c]
        ax.scatter(Cr,r,marker=m,s=36,facecolor=colr if col or c in 'NO' else 'white',edgecolor=colr,lw=0.8,zorder=3,label=CAT[c] if c not in seen else None); seen.add(c)
        if n in off: ax.annotate(n,(Cr,r),xytext=(0,off[n]),textcoords='offset points',fontsize=6.8,ha='center',va='top',arrowprops=dict(arrowstyle='-',lw=0.4,color='0.5'))
        else: ax.annotate(n,(Cr,r),xytext=(4,3),textcoords='offset points',fontsize=7)
    ax.set_yscale('log'); ax.set_xlim(0,160); ax.set_ylim(2.6,40)
    ax.set_yticks([3,5,10,20,40]); ax.set_yticklabels(['3','5','10','20','40'])
    ax.set_xlabel('Respiratory-system compliance, Crs (mL/cmH$_2$O)'); ax.set_ylabel('Airway resistance, R (cmH$_2$O/L/s, log scale)')
    ax.set_title('Disease mechanics map: where each disease sits',loc='left',fontweight='bold')
    ax.legend(fontsize=7,loc='upper right',frameon=False)
    fig.text(0.01,0.005,'VentiVerse adult preset inputs, patient only (no endotracheal tube). Dotted lines: constant time constant τ = R × Crs. Model inputs, not measurements.',fontsize=6.5)
    return fig
def pressure_budget(col):
    cases=[('Normal lungs',5,0,0.45,50,10),('ARDS',10,0,0.40,25,12),('COPD',5,8,0.45,60,25)]  # PEEP,PEEPi,VT,C,R ; flow 1 L/s
    comp=['PEEP','Intrinsic PEEP','Elastic: VT/C','Resistive: R × flow']
    cl=['#9e9e9e','#e08a2c','#1f4e9a','#b22222'] if col else ['0.85','0.6','0.35','white']
    ht=[None,None,None,None] if col else [None,'....','','////']
    fig,ax=plt.subplots(figsize=(7.5,4.6)); x=0; ticks=[];lab=[]
    for n,pe,pi,vt,C,R in cases:
        for k,peak in ((0,True),(1,False)):
            vals=[pe,pi,vt*1000/C,R*1.0 if peak else 0]; b=0
            for v,c,h,cn in zip(vals,cl,ht,comp):
                if v>0: ax.bar(x,v,bottom=b,color=c,edgecolor='k',lw=0.6,hatch=h,width=0.7,label=cn if x==0 or (cn=='Intrinsic PEEP' and n=='COPD' and peak) else None); 
                if v>2.5: ax.text(x,b+v/2,f'{v:.0f}',ha='center',va='center',fontsize=7.5,color='white' if (col and c!='#9e9e9e') or c=='0.35' else 'k',bbox=dict(boxstyle='square,pad=0.15',fc='white',ec='none') if h else None)
                b+=v
            ax.text(x,b+0.8,f'{b:.0f}',ha='center',fontsize=8,fontweight='bold'); ticks.append(x); lab.append(('Peak\n' if peak else 'Plateau\n')+n); x+=0.9
        x+=0.6
    ax.set_xticks(ticks); ax.set_xticklabels(lab,fontsize=7.5); ax.set_ylabel('Airway pressure (cmH$_2$O)'); ax.set_ylim(0,52)
    ax.axhline(30,color='0.4',ls='--',lw=0.7); ax.text(ax.get_xlim()[1],30.6,'Plateau limit 30',ha='right',fontsize=7,color='0.3')
    h,l=ax.get_legend_handles_labels(); o=[l.index(c) for c in comp]; ax.legend([h[i] for i in o],comp,fontsize=7,frameon=False,loc='upper left',ncol=2)
    ax.set_title('Pressure budget: Paw = PEEP + PEEPi + VT/C + R × flow',loc='left',fontweight='bold')
    for s in ('top','right'): ax.spines[s].set_visible(False)
    fig.text(0.01,0.005,'Volume control, constant flow 1 L/s (60 L/min); illustrative values including the tube: normal C 50, R 10;\nARDS C 25, R 12, PEEP 10; COPD C 60, R 25, PEEPi 8. At plateau, flow is zero so the resistive term vanishes.',fontsize=6.5)
    fig.subplots_adjust(bottom=0.2); return fig
def time_constants(col):
    fig,ax=plt.subplots(1,2,figsize=(7.5,3.9),gridspec_kw={'width_ratios':[1,1.15]})
    c1,c2=('#1f4e9a','#b22222') if col else ('k','k')
    t=np.linspace(0,5,300); ax[0].plot(t,100*(1-np.exp(-t)),color=c1,lw=1.4,label='Filling (inspiration)'); ax[0].plot(t,100*np.exp(-t),color=c2,lw=1.4,ls='-' if col else '--',label='Emptying (expiration)')
    for k,p in ((1,63),(2,86),(3,95),(5,99)):
        ax[0].plot([k,k],[0,p],color='0.6',lw=0.6,ls=':'); ax[0].plot(k,p,'o',color=c1,ms=3.5); ax[0].text(k,p+3,f'{p}%',ha='center',fontsize=7.5)
    ax[0].set_xlabel('Time (multiples of τ = R × C)'); ax[0].set_ylabel('% of final volume change'); ax[0].set_ylim(0,110); ax[0].legend(fontsize=7,frameon=False,loc='center right')
    ax[0].set_title('After 1, 2, 3 and 5 τ',loc='left',fontweight='bold',fontsize=9)
    sel=['Normal','IPF','ARDS, moderate','Kyphoscoliosis','OHS','Pneumonia','COPD, stable','AECOPD','OHS + obstruction']
    taus=[]
    for n in sel:
        R,Cl,Ccw,w,c=P[n]; r,C,_=mech(R,Cl,Ccw,w); taus.append((n,(r+5)*C/1000))  # add 5 cmH2O/L/s for an ETT
    taus.sort(key=lambda z:z[1]); y=np.arange(len(taus))
    ax[1].barh(y,[3*z[1] for z in taus],color='0.85' if not col else '#f4c7c3',edgecolor='k',lw=0.5,label='3τ: expiratory time for 95% emptying')
    ax[1].barh(y,[z[1] for z in taus],color='0.35' if not col else c1,edgecolor='k',lw=0.5,label='τ')
    for i,(n,tt) in enumerate(taus): ax[1].text(3*tt+0.05,i,f'{tt:.2f} s → Te ≥ {3*tt:.1f} s',va='center',fontsize=7)
    ax[1].set_yticks(y); ax[1].set_yticklabels([z[0] for z in taus],fontsize=7.5); ax[1].set_xlabel('Seconds'); ax[1].set_xlim(0,max(3*z[1] for z in taus)*1.6)
    ax[1].legend(fontsize=6.5,frameon=False,loc='lower right'); ax[1].set_title('Time constant by disease',loc='left',fontweight='bold',fontsize=9)
    for a in ax:
        for s in ('top','right'): a.spines[s].set_visible(False)
    fig.text(0.01,0.005,'Right: VentiVerse adult preset R and Crs plus 5 cmH$_2$O/L/s for an endotracheal tube. If Te < 3τ the lung does not empty and intrinsic PEEP builds.',fontsize=6.5)
    fig.tight_layout(rect=(0,0.03,1,1)); return fig
def o2_cascade(col):
    fig,ax=plt.subplots(figsize=(7.5,4.8))
    st=['Dry air','Humidified\ninspired gas','Alveolar\ngas','Arterial\nblood','Mixed venous\nblood','Mitochondria']
    v=[159,149,100,95,40,5]; x=np.arange(len(v))
    c=('#1f4e9a' if col else 'k')
    for i in range(len(v)):
        ax.plot([i-0.4,i+0.4],[v[i]]*2,color=c,lw=2.5)
        if i: ax.plot([i-0.6,i-0.4],[v[i-1],v[i]],color=c,lw=1.2)
        ax.text(i,v[i]+4,f'{v[i]}' if i<5 else '1–10',ha='center',fontsize=8.5,fontweight='bold')
    ax.set_xticks(x); ax.set_xticklabels(st,fontsize=8); ax.set_ylabel('PO$_2$ (mmHg)'); ax.set_ylim(0,185)
    cc='#b22222' if col else 'k'
    notes=[(0.5,172,'(1) Low inspired PO$_2$\naltitude, FiO$_2$ < 0.21'),(2.45,124,'(2) Hypoventilation\nPAO$_2$ = FiO$_2$(P$_B$−47) − PaCO$_2$/R'),
           (3.7,150,'(3) V/Q mismatch  (4) Diffusion limit\n(5) Shunt\nwiden the A–a gradient (normal 5–15)'),(4.5,70,'Low cardiac output or high VO$_2$\nlowers mixed venous PO$_2$\nand worsens the effect of shunt')]
    for xx,yy,tx in notes: ax.text(xx,yy,tx,fontsize=7.3,ha='center',color=cc,bbox=dict(boxstyle='round,pad=0.25',fc='white',ec=cc,lw=0.6))
    ax.annotate('',xy=(2.55,99),xytext=(3.3,140),arrowprops=dict(arrowstyle='->',color=cc,lw=0.8)); ax.annotate('',xy=(1.75,118),xytext=(2.0,118),arrowprops=dict(arrowstyle='-',color=cc,lw=0))
    ax.set_title('The oxygen cascade, and where the five causes of hypoxaemia act',loc='left',fontweight='bold')
    for s in ('top','right'): ax.spines[s].set_visible(False)
    fig.text(0.01,0.005,'Typical values for a healthy adult breathing air at sea level (P$_B$ 760, water vapour 47 mmHg, PaCO$_2$ 40, R 0.8).',fontsize=6.5)
    return fig
def hypox_tree(col):
    fig,ax=plt.subplots(figsize=(7.5,5.4)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
    q=('#1f4e9a','#eaf1fb') if col else ('k','0.92'); r=('#b22222','#fbeaea') if col else ('k','white')
    def box(x,y,t,k,w=2.6,h=0.95):
        ec,fc=k; ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.05',ec=ec,fc=fc,lw=0.9)); ax.text(x,y,t,ha='center',va='center',fontsize=7.6)
    def arr(a,b,lab=''):
        ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=0.8,color='k'))
        if lab: ax.text((a[0]+b[0])/2+0.08,(a[1]+b[1])/2,lab,fontsize=7.5,fontweight='bold',ha='left')
    box(5,9.3,'Low PaO$_2$ (hypoxaemia)',q)
    box(5,7.7,'A–a gradient\nnormal for age?\n(≈ age/4 + 4 on air)',q,h=1.1); arr((5,8.85),(5,8.25))
    box(2.3,5.9,'PaCO$_2$ high?',q); arr((4.2,7.3),(2.6,6.4),'Normal')
    box(7.7,5.9,'Does PaO$_2$ rise well\non 100% oxygen?',q,h=1.05); arr((5.8,7.3),(7.4,6.45),'Wide')
    box(1.2,3.9,'Hypoventilation\ndrive, muscles, chest wall',r,w=2.25,h=1.05); arr((2.0,5.45),(1.4,4.45),'Yes')
    box(3.6,3.9,'Low inspired PO$_2$\naltitude, low FiO$_2$',r,w=2.25,h=1.05); arr((2.6,5.45),(3.3,4.45),'No')
    box(6.4,3.9,'V/Q mismatch\nor diffusion limit\n(diffusion: worse on exertion)',r,w=2.5,h=1.2); arr((7.2,5.37),(6.6,4.52),'Yes')
    box(9.0,3.9,'Shunt\n(true right-to-left)',r,w=1.9,h=1.05); arr((8.2,5.37),(8.9,4.45),'No')
    tr=['Treat: ventilate\n(NIV, backup rate)','Treat: oxygen','Treat: oxygen,\ntreat the cause','Treat: PEEP, recruit,\nprone; oxygen alone\nis not enough']
    for xx,t in zip((1.2,3.6,6.4,9.0),tr):
        ax.text(xx,2.2,t,ha='center',va='center',fontsize=7.2,style='italic'); ax.plot([xx,xx],[3.25,2.75],color='0.5',lw=0.6)
    ax.text(0.1,0.6,'A–a gradient = PAO$_2$ − PaO$_2$, with PAO$_2$ = FiO$_2$(P$_B$ − 47) − PaCO$_2$/0.8. Hypoventilation can coexist with a wide gradient (for example, AECOPD). Mixed causes are common.',fontsize=6.8,wrap=True)
    ax.set_title('Hypoxaemia decision tree',loc='left',fontweight='bold'); return fig
def paco2_va(col):
    fig,ax=plt.subplots(1,2,figsize=(7.5,3.9))
    c1,c2,c3=('#1f4e9a','#b22222','#2e7d32') if col else ('k','k','k')
    VA=np.linspace(1,12,300)
    for vco2,c,ls,l in ((200,c1,'-','VCO$_2$ 200 mL/min (rest)'),(300,c2,'--','VCO$_2$ 300 mL/min (fever, work)')):
        ax[0].plot(VA,0.863*vco2/VA,color=c,ls=ls,lw=1.3,label=l)
    f=lambda v:0.863*200/v
    for a,b in ((2,3),(6,7)):
        ax[0].annotate('',xy=(b,f(b)),xytext=(a,f(a)),arrowprops=dict(arrowstyle='->',lw=1,color='0.3'))
        ax[0].text(*((3.3,75) if a==2 else (7.3,31)),f'+1 L/min: −{f(a)-f(b):.0f} mmHg',fontsize=7)
    ax[0].plot(4.3,40,'o',color=c1,ms=4); ax[0].text(4.5,42,'Normal: VA 4.3 L/min, PaCO$_2$ 40',fontsize=7)
    ax[0].set_ylim(0,120); ax[0].set_xlabel('Alveolar ventilation, VA (L/min)'); ax[0].set_ylabel('PaCO$_2$ (mmHg)')
    ax[0].legend(fontsize=6.5,frameon=False); ax[0].set_title('PaCO$_2$ = 0.863 × VCO$_2$ / VA',loc='left',fontweight='bold',fontsize=9)
    VE=np.linspace(2,20,300)
    for vd,c,ls in ((0.3,c1,'-'),(0.5,c3,'-.'),(0.7,c2,'--')):
        ax[1].plot(VE,0.863*200/(VE*(1-vd)),color=c,ls=ls,lw=1.3,label=f'VD/VT {vd}')
    ax[1].axhline(40,color='0.6',lw=0.6,ls=':'); ax[1].set_ylim(0,120); ax[1].set_xlabel('Minute ventilation, VE (L/min)'); ax[1].legend(fontsize=7,frameon=False)
    ax[1].set_title('Dead space: VA = VE × (1 − VD/VT)',loc='left',fontweight='bold',fontsize=9)
    for a in ax:
        for s in ('top','right'): a.spines[s].set_visible(False)
    fig.text(0.01,0.005,'Left: the same 1 L/min change in VA moves PaCO$_2$ far more when ventilation is low. Right: VCO$_2$ 200 mL/min; with VD/VT 0.7, about 19 L/min is needed for a PaCO$_2$ of 30, and about 14 L/min for 40.',fontsize=6.3)
    fig.tight_layout(rect=(0,0.03,1,1)); return fig
EV=[(1543,'Vesalius ventilates an animal\nthrough a reed in the trachea'),(1667,'Hooke keeps a dog alive\nwith bellows (Royal Society)'),
(1907,'Dräger Pulmotor\n(patent applied 1907)'),(1928,'Drinker–Shaw iron lung'),(1931,'Emerson iron lung'),
(1952,'Copenhagen polio epidemic:\nIbsen, tracheostomy, hand-bagging'),(1956,'Clark oxygen electrode'),(1958,'Severinghaus–Bradley\nCO$_2$ electrode'),
(1967,'Ashbaugh describes ARDS;\nBennett MA-1'),(1971,'Gregory: CPAP for\nneonatal RDS'),(1973,'Downs: IMV'),(1981,'Sullivan: nasal CPAP\nfor sleep apnoea'),
(1987,'Stock and Downs: APRV'),(1990,'Brochard: face-mask\nsupport in AECOPD'),(1992,'Younes: proportional\nassist ventilation'),(1995,'Brochard: NIV trial\nin AECOPD (NEJM)'),
(1998,'Amato: protective\nventilation'),(1999,'Sinderby: NAVA'),(2000,'ARDS Network:\n6 mL/kg PBW'),(2007,'Respironics: AVAPS'),(2013,'PROSEVA: prone\npositioning'),(2015,'Amato: driving pressure;\nFLORALI: high-flow oxygen')]
def timeline(col):
    fig,ax=plt.subplots(figsize=(10.5,6.2)); ax.axis('off')
    c=('#1f4e9a' if col else 'k'); pos=lambda y:(0 if y<1900 else 1+ (y-1900)/120*12)
    ax.plot([-0.3,13.4],[0,0],color=c,lw=2.2); 
    xs=list(np.linspace(0,13.2,len(EV)))
    lv=[1.2,-1.2,2.4,-2.4,3.6,-3.6]
    for i,((y,t),x) in enumerate(zip(EV,xs)):
        h=lv[i%6]; ax.plot([x,x],[0,h*0.92],color='0.55',lw=0.6); ax.plot(x,0,'o',color=c,ms=4.5)
        ax.text(x,h,f'{y}',ha='center',va='bottom' if h>0 else 'top',fontsize=8.5,fontweight='bold',color=c)
        ax.text(x,h+(0.32 if h>0 else -0.32),t,ha='center',va='bottom' if h>0 else 'top',fontsize=7)
    ax.set_xlim(-0.8,14.2); ax.set_ylim(-5.2,5.4)
    ax.set_title('Four centuries of mechanical ventilation',loc='left',fontweight='bold',fontsize=12)
    fig.text(0.01,0.01,'Events are evenly spaced, not to scale. Dates follow the companion\'s date audit; the Pulmotor patent was granted in 1909, and Philips acquired Respironics in 2008.',fontsize=7)
    return fig
FIG=dict(disease_map=disease_map,pressure_budget=pressure_budget,time_constants=time_constants,o2_cascade=o2_cascade,hypoxaemia_tree=hypox_tree,paco2_va=paco2_va,history_timeline=timeline)
for var in ('bw','color'):
    os.makedirs(var,exist_ok=True)
    for k,fn in FIG.items():
        f=fn(var=='color'); f.savefig(f'{var}/{k}.pdf'); f.savefig(f'{var}/{k}.png',dpi=110); plt.close(f)
print('ok')
