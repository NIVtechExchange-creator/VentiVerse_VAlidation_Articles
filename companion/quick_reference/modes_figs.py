# Mini pressure/flow sketches for the modes matrix (single-compartment equation of motion; teaching illustrations)
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R,C=10.0,0.05; dt=0.002; K='black'
def pm(t,starts,amp=6,dur=1.0):
    p=np.zeros_like(t)
    for s in starts:
        m=(t>=s)&(t<s+dur); p[m]+=amp*np.sin(np.pi*(t[m]-s)/dur)
    return p
def run(T,ctrl,pmus=None,peep=5):
    t=np.arange(0,T,dt); V=0.0; P=np.zeros_like(t); F=np.zeros_like(t); st={'on':False,'t0':0,'pk':0,'n':0}
    pm_=pmus if pmus is not None else np.zeros_like(t)
    for i,ti in enumerate(t):
        mode,val=ctrl(ti,V,F[i-1] if i else 0,pm_[i],st)
        if mode=='flow': f=val; paw=peep+R*f+V/C-pm_[i]
        else: paw=val; f=(paw-peep-V/C+pm_[i])/R
        V=max(V+f*dt,-0.05); P[i]=paw; F[i]=f
    return t,P,F
def sq(T0,Ti,per):
    return lambda t:( (t%per)<Ti )
def vc(t,V,f,p,s): return ('flow',0.5) if (t%3)<1.0 else ('flow',None) 
def VC():
    def c(t,V,f,p,s):
        if (t%3)<1.0: return ('flow',0.5)
        return ('pres',5)
    return run(6,c)
def PC():
    return run(6,lambda t,V,f,p,s:('pres',20 if (t%3)<1.0 else 5))
def psv(ps,cyc=0.25,starts=(0.3,3.3),amp=6,base=5):
    def c(t,V,f,p,s):
        if not s['on'] and p>0.8 and t-s['t0']>0.5: s.update(on=True,t0=t,pk=0)
        if s['on']:
            s['pk']=max(s['pk'],f)
            if t-s['t0']>0.15 and f<cyc*s['pk']: s['on']=False
            return ('pres',base+ps)
        return ('pres',base)
    t=np.arange(0,6,dt); return run(6,c,pm(t,starts,amp),peep=base)
def SIMV():
    t=np.arange(0,6,dt); pmus=pm(t,[2.2],5)
    def c(t,V,f,p,s):
        if (t%4)<1.0: return ('flow',0.5)
        if not s['on'] and p>0.8 and t>1.5 and t<3.9: s.update(on=True,t0=t,pk=0)
        if s['on']:
            s['pk']=max(s['pk'],f)
            if t-s['t0']>0.15 and f<0.25*s['pk']: s['on']=False
            return ('pres',10)
        return ('pres',5)
    return run(6,c,pmus)
def PRVC():
    lv=[11,14,15]
    return run(7.5,lambda t,V,f,p,s:('pres',5+lv[min(2,int(t//2.5))] if (t%2.5)<1.0 else 5))
def CPAP():
    t=np.arange(0,6,dt); pmus=pm(t,[0.3,2.3,4.3],4,1.0)
    return run(6,lambda t,V,f,p,s:('pres',8-0.6*np.sin(np.pi*((t-0.3)%2)/1.0) if ((t-0.3)%2)<1.0 and t>0.3 else 8),pmus,peep=8)
def APRV():
    t=np.arange(0,8,dt); pmus=pm(t,[0.8,2.2],3,0.8)
    return run(8,lambda t,V,f,p,s:('pres',25 if (t%4)<3.5 else 5),pmus)
def NIVS(): return psv(10)
def NIVST():
    t=np.arange(0,7,dt); pmus=pm(t,[0.3],6)
    def c(t,V,f,p,s):
        if not s['on'] and p>0.8 and t<1: s.update(on=True,t0=t,pk=0,n=1)
        if s['on'] and s['n']==1:
            s['pk']=max(s['pk'],f)
            if t-s['t0']>0.15 and f<0.25*s['pk']: s['on']=False
            return ('pres',15)
        if 4.0<=t<5.2: return ('pres',15)
        return ('pres',5)
    return run(7,c,pmus)
def AVAPS():
    lv=[6,9,12]
    def c(t,V,f,p,s):
        k=min(2,int(t//2.5))
        return ('pres',5+lv[k] if (t%2.5)<1.0 else 5)
    return run(7.5,c)
def ASV(): return run(6,lambda t,V,f,p,s:('pres',17 if (t%2)<0.8 else 5))
def PAV():
    t=np.arange(0,6,dt); pmus=pm(t,[0.3,3.3],7,1.2)
    def c(t,V,f,p,s): return ('pres',5+0.6*(R*max(f,0)+max(V,0)/C)) if p>0.05 else ('pres',5)
    return run(6,c,pmus)
def NAVA():
    t=np.arange(0,6,dt); pmus=pm(t,[0.3,3.3],7,1.2); edi=pm(t,[0.25,3.25],1,1.2)
    st={'i':0}
    def c(ti,V,f,p,s):
        i=min(int(ti/dt),len(t)-1); e=edi[i]
        return ('pres',5+12*e) if e>0.05 and e>=0.7*0 else ('pres',5)
    return run(6,c,pmus)
def HFOV():
    t=np.arange(0,1.2,0.0005); P=20+15*np.sin(2*np.pi*5*t); F=0.6*np.cos(2*np.pi*5*t); return t,P,F
def HFNC():
    t=np.arange(0,6,dt); P=3+1.2*np.sin(2*np.pi*t/3+np.pi); F=np.full_like(t,50/60.); return t,P,F
M=dict(VC=VC,PC=PC,SIMV=SIMV,PRVC=PRVC,PSV=lambda:psv(10),CPAP=CPAP,APRV=APRV,NIVS=NIVS,NIVST=NIVST,AVAPS=AVAPS,ASV=ASV,PAV=PAV,NAVA=NAVA,HFOV=HFOV,HFNC=HFNC)
import os
for var,(cp,cf) in {'bw':('black','black'),'color':('#1f4e9a','#b22222')}.items():
    os.makedirs(f'figs_{var}',exist_ok=True)
    for k,fn in M.items():
        t,P,F=fn(); F=F*60
        fig,ax=plt.subplots(2,1,figsize=(1.25,0.95),sharex=True)
        ax[0].plot(t,P,color=cp,lw=0.8); ax[1].plot(t,F,color=cf,lw=0.8)
        ax[1].axhline(0,color='0.6',lw=0.4)
        ax[0].set_ylim(0,40 if k=='HFOV' else max(30,P.max()+2))
        m=max(abs(F).max(),1)*1.1; ax[1].set_ylim(-m,m)
        for a_,l in zip(ax,['P','F']):
            a_.set_xticks([]);a_.set_yticks([]);[q.set_linewidth(0.4) for q in a_.spines.values()]
            a_.text(-0.02,0.5,l,transform=a_.transAxes,ha='right',va='center',fontsize=6)
        fig.subplots_adjust(left=0.1,right=0.99,top=0.98,bottom=0.02,hspace=0.08)
        fig.savefig(f'figs_{var}/{k}.pdf'); plt.close(fig)
print('ok')
