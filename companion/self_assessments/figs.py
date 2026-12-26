# Black-and-white teaching figures for chart-based self-assessment questions.
# Waveforms come from a single-compartment equation of motion integrated with forward Euler:
#   Paw + Pmus = R*flow + Pel(V) + PEEP
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.size':9,'axes.linewidth':0.8,'lines.linewidth':1.4,
                     'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':300})
K='black'; G='0.55'
OUT='/home/ubuntu/repos/selfassess/figs/'
dt=0.002

def pmus_wave(t,starts,amp,tr=0.5,tf=0.4):
    p=np.zeros_like(t)
    for s in starts:
        a=(t>=s)&(t<s+tr); p[a]=np.maximum(p[a],amp*np.sin(np.pi/2*(t[a]-s)/tr))
        b=(t>=s+tr)&(t<s+tr+tf); p[b]=np.maximum(p[b],amp*np.cos(np.pi/2*(t[b]-s-tr)/tf))
    return p

def sim(mode,T,R=10,C=0.05,peep=5,rr=15,vt=0.5,Q=1.0,ti=1.0,pi=15,hold=0,ehold=None,
        pmus=None,trig=2.0,cyc=0.25,pel=None,starts=None,leak=0.0,vtrig_off=False):
    n=int(T/dt); t=np.arange(n)*dt
    pm=np.zeros(n) if pmus is None else pmus
    V=np.zeros(n); F=np.zeros(n); P=np.zeros(n)
    el=pel or (lambda v:v/C)
    v=0; phase='exp'; tb=0; pk=0; nextb=0 if starts is None else None; bl=list(starts or [])
    ref=0.0
    for i in range(n):
        ti_=t[i]
        if phase=='exp':
            if mode in('VC','PC') and starts is None and ti_>=nextb-1e-9: phase='insp'; tb=ti_; nextb+=60/rr; pk=0
            elif bl and ti_>=bl[0]-1e-9: phase='insp'; tb=ti_; bl.pop(0); pk=0
            elif mode=='PS' and not vtrig_off:
                f=(pm[i]-el(v))/R
                if f*60>trig and ti_-tb>0.6: phase='insp'; tb=ti_; pk=0
        if phase=='insp':
            if mode=='VC':
                if ti_-tb<vt/Q: f=Q; p=R*f+el(v)+peep-pm[i]
                elif ti_-tb<vt/Q+hold: f=0; p=el(v)+peep-pm[i]
                else: phase='exp'
            else:
                p=peep+pi+(0.7*(-pm[i]) if (mode=='PS' and pm[i]<0) else 0); f=(peep+pi+pm[i]-el(v)-peep)/R
                if mode=='PS' and ti_-tb>3.0: phase='exp'
                pk=max(pk,f)
                if mode=='PC' and ti_-tb>=ti: phase='exp'
                if mode=='PS' and ti_-tb>0.2 and f<cyc*pk: phase='exp'
        if phase=='exp':
            ep=peep
            if ehold and ehold[0]<=ti_<ehold[1]: f=0; p=el(v)+peep-pm[i]
            else: f=(pm[i]-el(v))/R; p=ep-0.6*max(0,pm[i])*(0.3)
        v+=f*dt; V[i]=v; F[i]=f; P[i]=p
    return t,P,F*60,V*1000

def scal(t,rows,fn,xl=None,h=None,marks=None):
    fig,ax=plt.subplots(len(rows),1,figsize=(5.6,h or 1.35*len(rows)+0.4),sharex=True)
    ax=np.atleast_1d(ax)
    for a,(y,lab) in zip(ax,rows):
        a.plot(t,y,color=K); a.set_ylabel(lab); a.axhline(0,color=G,lw=0.5)
    ax[-1].set_xlabel('Time (s)')
    if xl: ax[-1].set_xlim(*xl)
    if marks: marks(ax)
    fig.tight_layout(); fig.savefig(OUT+fn+'.pdf'); plt.close(fig)

def f_vc_hold():
    t,P,F,V=sim('VC',8,R=20,C=0.033,peep=5,rr=15,vt=0.5,Q=1.0,hold=0.5)
    def m(ax):
        ax[0].annotate('',xy=(0.5,P[int(0.499/dt)]),xytext=(0.5,P[int(0.499/dt)]+0.01))
        ax[0].set_yticks([0,5,10,15,20,25,30,35]); ax[0].grid(axis='y',color='0.85',lw=0.5)
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)')],'vc_hold',xl=(0,8),marks=m)
    return P.max(),P[int(0.95/dt)]

def f_autopeep():
    t,P,F,V=sim('VC',9,R=25,C=0.06,peep=5,rr=24,vt=0.55,Q=0.75)
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)'),(V,'Volume (mL)')],'autopeep',xl=(0,9))

def f_ehold():
    t,P,F,V=sim('VC',8,R=25,C=0.06,peep=5,rr=22,vt=0.55,Q=0.75,ehold=(5.45,7.4))
    # stop breathing during hold: rebuild with explicit breath list
    st=[0,60/22,2*60/22]
    t,P,F,V=sim('VC',10,R=25,C=0.06,peep=5,vt=0.55,Q=0.75,starts=st,ehold=(st[2]+60/22,10))
    def m(ax):
        ax[0].set_yticks(range(0,35,5)); ax[0].grid(axis='y',color='0.85',lw=0.5)
        ax[0].annotate('expiratory hold',xy=(9.0,P[-10]),xytext=(6.5,22),arrowprops=dict(arrowstyle='->',lw=0.7))
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)')],'ehold',xl=(0,10),marks=m)
    return P[-10]

def f_ineff():
    starts=[0.3,2.3,4.3,6.3,8.3]
    t=np.arange(int(10/dt))*dt; pm=pmus_wave(t,starts,4.0,0.5,0.4)
    t,P,F,V=sim('PS',10,R=25,C=0.06,peep=5,pi=16,pmus=pm,trig=3,cyc=0.25)
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)')],'ineffective')

def f_double():
    t=np.arange(int(8/dt))*dt
    st=[0.2,3.2,6.2]; pm=pmus_wave(t,st,12,1.2,0.5)
    sts=[0.2,0.85,3.2,3.85,6.2,6.85]
    t,P,F,V=sim('VC',8,R=10,C=0.05,peep=5,vt=0.35,Q=0.6,pmus=pm,starts=sts)
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)'),(V,'Volume (mL)')],'double')

def f_starve():
    t=np.arange(int(8/dt))*dt
    st=[0.0,4.0]; pm=pmus_wave(t,st,0.1,0.4,0.6)
    pm2=pmus_wave(t,[4.0],12,0.6,0.5)
    t1,P1,F1,V1=sim('VC',8,R=10,C=0.05,peep=5,vt=0.5,Q=0.5,starts=st,pmus=pm2)
    def m(ax):
        ax[0].text(0.5,P1.max()+1,'Breath 1',ha='center'); ax[0].text(4.5,P1.max()+1,'Breath 2',ha='center')
        ax[0].set_ylim(-5,P1.max()+5)
    scal(t1,[(P1,'Paw (cmH$_2$O)'),(F1,'Flow (L/min)')],'starve',marks=m)

def f_pc_vs_vc():
    t1,P1,F1,V1=sim('VC',4,R=12,C=0.05,peep=5,rr=15,vt=0.5,Q=0.8)
    t2,P2,F2,V2=sim('PC',4,R=12,C=0.05,peep=5,rr=15,pi=12,ti=1.0)
    fig,ax=plt.subplots(2,2,figsize=(5.8,3.0),sharex=True)
    for j,(P,F,tt) in enumerate(((P1,F1,'Breath X'),(P2,F2,'Breath Y'))):
        ax[0,j].plot(t1,P,color=K); ax[1,j].plot(t1,F,color=K); ax[0,j].set_title(tt)
        ax[1,j].axhline(0,color=G,lw=0.5); ax[1,j].set_xlabel('Time (s)')
    ax[0,0].set_ylabel('Paw (cmH$_2$O)'); ax[1,0].set_ylabel('Flow (L/min)')
    fig.tight_layout(); fig.savefig(OUT+'pc_vs_vc.pdf'); plt.close(fig)

def f_pc_comp():
    st=[0,4]; t=np.arange(int(8/dt))*dt
    C=np.where(t<3,0.05,0.025)
    # run two segments with different compliance and join
    a=sim('PC',4,R=10,C=0.05,peep=8,pi=15,ti=1.0,starts=[0])
    b=sim('PC',4,R=10,C=0.025,peep=8,pi=15,ti=1.0,starts=[0])
    tt=np.concatenate([a[0],b[0]+4]); P=np.concatenate([a[1],b[1]]); F=np.concatenate([a[2],b[2]]); V=np.concatenate([a[3],b[3]])
    def m(ax):
        ax[0].text(1,26,'Breath 1',ha='center'); ax[0].text(5,26,'Breath 2',ha='center'); ax[0].set_ylim(0,30)
    scal(tt,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)'),(V,'Volume (mL)')],'pc_comp',marks=m)

def f_ps_late():
    t=np.arange(int(8/dt))*dt
    st=[0.2,4.2]; pm=pmus_wave(t,st,6,0.4,0.25)
    # active expiration (negative Pmus) after short neural Ti
    pm2=pm-pmus_wave(t,[0.95,4.95],5,0.25,0.6)*1.0
    t,P,F,V=sim('PS',8,R=22,C=0.07,peep=5,pi=18,pmus=pm2,trig=2,cyc=0.25)
    scal(t,[(P,'Paw (cmH$_2$O)'),(F,'Flow (L/min)')],'ps_late')

def f_leak_vol():
    t,P,F,V=sim('PC',10,R=10,C=0.05,peep=5,rr=15,pi=12,ti=1.0)
    Vl=V.copy(); fl=0.12 # 12% of each breath lost
    Vl=np.zeros_like(V); acc=0
    for i in range(1,len(V)):
        d=V[i]-V[i-1]; acc+= d*(1.0 if d>0 else 0.7); Vl[i]=acc
    # reset at start of each breath as ventilators do
    per=4.0
    for k in range(1,3):
        i0=int(k*per/dt); Vl[i0:]-=Vl[i0]
    scal(t,[(F,'Flow (L/min)'),(Vl,'Volume (mL)')],'leak_vol')

def f_pv_beak():
    pel=lambda v:v/0.045+ (250*max(0,v-0.40)**2)
    t,P,F,V=sim('VC',4,R=8,peep=10,rr=15,vt=0.6,Q=0.8,pel=pel)
    i=int(4/dt)
    fig,ax=plt.subplots(figsize=(3.4,3.0)); ax.plot(P[:i],V[:i],color=K); ax.set_xlabel('Paw (cmH$_2$O)'); ax.set_ylabel('Volume (mL)')
    fig.tight_layout(); fig.savefig(OUT+'pv_beak.pdf'); plt.close(fig)

def f_pv_two():
    fig,ax=plt.subplots(figsize=(3.4,3.0))
    for C,ls,lab in((0.05,'-','Loop 1'),(0.025,'--','Loop 2')):
        t,P,F,V=sim('VC',4,R=8,C=C,peep=5,vt=0.5,Q=0.6)
        ax.plot(P,V,color=K,ls=ls,label=lab)
    ax.legend(frameon=False); ax.set_xlabel('Paw (cmH$_2$O)'); ax.set_ylabel('Volume (mL)')
    fig.tight_layout(); fig.savefig(OUT+'pv_two.pdf'); plt.close(fig)

def f_fv_saw():
    v=np.linspace(0,0.5,300); ins=-(np.sin(np.pi*v/0.5))*35
    ex=50*np.sin(np.pi*v/0.5)**0.6*(1+0.18*np.sin(2*np.pi*v/0.035))
    fig,ax=plt.subplots(figsize=(3.4,3.0)); ax.plot(v*1000,ex,color=K); ax.plot(v*1000,ins,color=K)
    ax.axhline(0,color=G,lw=0.5); ax.set_xlabel('Volume (mL)'); ax.set_ylabel('Flow (L/min)\n(expiration up)')
    fig.tight_layout(); fig.savefig(OUT+'fv_saw.pdf'); plt.close(fig)

def f_spiro():
    fig,ax=plt.subplots(1,4,figsize=(6.4,2.2),sharey=True,sharex=True)
    def loop(a,vc,pef,shape,pif,title,flat=None):
        v=np.linspace(0,vc,300)
        e=pef*np.where(v<0.12*vc,v/(0.12*vc),1)*(1-((v-0.12*vc).clip(0)/(0.88*vc)))**shape
        e[-1]=0
        i=-pif*np.sin(np.pi*v/vc)
        if flat: e=np.minimum(e,flat); i=np.maximum(i,-flat)
        a.plot(v,e,color=K); a.plot(v,i,color=K); a.axhline(0,color=G,lw=0.5); a.set_title(title); a.set_xlim(0,5); a.set_xlabel('Volume (L)')
    loop(ax[0],4.8,9,1.0,6,'Loop 1'); loop(ax[1],3.6,4.5,2.6,5,'Loop 2'); loop(ax[2],2.6,7,1.0,4.5,'Loop 3'); loop(ax[3],4.6,9,1.0,6,'Loop 4',flat=3.0)
    ax[0].set_ylabel('Flow (L/s)')
    fig.tight_layout(); fig.savefig(OUT+'spiro.pdf'); plt.close(fig)

def f_capno():
    fig,ax=plt.subplots(1,4,figsize=(6.4,1.9),sharey=True)
    tt=np.linspace(0,8,800)
    def norm(tt,base=0,slope=0.6,rise=0.08,plat=38,cleft=False,fin=False):
        y=np.zeros_like(tt)
        for s in (0,4):
            x=tt-s
            ex=(x>=1.5)&(x<3.8)
            if fin: y[ex]=plat*(1-np.exp(-(x[ex]-1.5)/0.6))
            else: y[ex]=np.minimum(plat-2+slope*(x[ex]-1.5),(x[ex]-1.5)/rise*plat)
            if cleft: y[(x>=2.7)&(x<2.95)]-=12
            insp=(x>=3.8)&(x<4.0); y[insp]=y[ex][-1]*(1-(x[insp]-3.8)/0.2) if ex.any() else 0
        return y+base
    data=[norm(tt),norm(tt,fin=True),norm(tt,cleft=True),norm(tt,base=8)]
    for a,y,l in zip(ax,data,['Trace 1','Trace 2','Trace 3','Trace 4']):
        a.plot(tt,y,color=K); a.set_title(l); a.set_xlabel('Time (s)'); a.set_ylim(-2,50)
    ax[0].set_ylabel('PCO$_2$ (mmHg)')
    fig.tight_layout(); fig.savefig(OUT+'capno.pdf'); plt.close(fig)

def f_odc():
    p=np.linspace(0,100,400); h=2.7
    s=lambda p50:100*p**h/(p**h+p50**h)
    fig,ax=plt.subplots(figsize=(3.6,2.8))
    ax.plot(p,s(26.8),color=K,label='Curve 1'); ax.plot(p,s(33),color=K,ls='--',label='Curve 2')
    ax.axhline(50,color=G,lw=0.5); ax.legend(frameon=False)
    ax.set_xlabel('PO$_2$ (mmHg)'); ax.set_ylabel('Hb saturation (%)')
    fig.tight_layout(); fig.savefig(OUT+'odc.pdf'); plt.close(fig)

def f_pvr():
    v=np.linspace(0.2,1,200)
    alv=0.2+2.2*(v-0.2)**2.2; ext=0.15+0.9*np.exp(-(v-0.2)/0.12)
    fig,ax=plt.subplots(figsize=(3.6,2.8))
    ax.plot(v,alv+ext,color=K,label='Total'); ax.plot(v,alv,color=K,ls='--',label='Curve P'); ax.plot(v,ext,color=K,ls=':',label='Curve Q')
    ax.set_xticks([0.2,0.45,1.0]); ax.set_xticklabels(['RV','FRC','TLC']); ax.set_yticks([])
    ax.set_xlabel('Lung volume'); ax.set_ylabel('Pulmonary vascular resistance'); ax.legend(frameon=False)
    fig.tight_layout(); fig.savefig(OUT+'pvr.pdf'); plt.close(fig)

def f_ppv():
    t=np.linspace(0,10,3000); hr=1.5; rr=0.25
    resp=np.sin(2*np.pi*rr*t)
    amp=40+14*resp; base=75
    beat=(t*hr)%1; wave=np.where(beat<0.3,np.sin(np.pi*beat/0.3*0.5),np.exp(-(beat-0.3)/0.35))
    y=base+amp*wave
    paw=5+15*np.clip(np.sin(2*np.pi*rr*t-0.2),0,None)
    fig,ax=plt.subplots(2,1,figsize=(5.6,2.8),sharex=True)
    ax[0].plot(t,paw,color=K); ax[0].set_ylabel('Paw'); ax[1].plot(t,y,color=K); ax[1].set_ylabel('Arterial BP\n(mmHg)'); ax[1].set_xlabel('Time (s)')
    fig.tight_layout(); fig.savefig(OUT+'ppv.pdf'); plt.close(fig)

def f_aprv():
    t=np.arange(0,16,dt); P=np.where((t%5.0)<4.4,28,5).astype(float)
    t2,Pq,F,V=t,P,None,None
    v=0;Vv=[];Fl=[]
    for p in P:
        f=(p-5-v/0.04)/10; v+=f*dt; Fl.append(f*60)
    scal(t,[(P,'Paw (cmH$_2$O)'),(np.array(Fl),'Flow (L/min)')],'aprv')

def f_spo2():
    h=np.linspace(0,8,4000)
    a=95-np.where(((h*60)%1.5)<0.5,6*np.sin(np.pi*((h*60)%1.5)/0.5),0)
    rem=np.zeros_like(h)
    for s in (1.6,3.3,5.0,6.6): rem+=np.where((h>s)&(h<s+0.45),1,0)
    b=94-9*np.convolve(rem,np.ones(150)/150,'same')
    fig,ax=plt.subplots(2,1,figsize=(5.8,2.8),sharex=True)
    ax[0].plot(h,a,color=K,lw=0.4); ax[0].set_ylabel('SpO$_2$ (%)'); ax[0].set_title('Patient 1',fontsize=9)
    ax[1].plot(h,b,color=K); ax[1].set_ylabel('SpO$_2$ (%)'); ax[1].set_title('Patient 2',fontsize=9); ax[1].set_xlabel('Hours of sleep')
    for x in ax: x.set_ylim(80,100)
    fig.tight_layout(); fig.savefig(OUT+'spo2.pdf'); plt.close(fig)

def f_ps_leak():
    t=np.arange(int(9/dt))*dt
    a=sim('PS',4.5,R=10,C=0.05,peep=5,pi=10,pmus=pmus_wave(t[:int(4.5/dt)],[0.2],6),trig=2,cyc=0.25)
    # leak: add constant 45 L/min to measured inspiratory flow; cycling threshold never reached -> max Ti 3 s
    tt=a[0]; P=a[1].copy(); F=a[2].copy()
    P2=np.where((tt>0.2)&(tt<3.2),15,5).astype(float)
    F2=np.where((tt>0.2)&(tt<3.2),45+np.maximum(0,(F)),F*0.3+45)
    T=np.concatenate([tt,tt+4.5]); PP=np.concatenate([P,P2]); FF=np.concatenate([F,F2])
    def m(ax):
        ax[0].text(1,17,'Breath 1',ha='center'); ax[0].text(6,17,'Breath 2',ha='center'); ax[0].set_ylim(0,19)
    scal(T,[(PP,'Paw (cmH$_2$O)'),(FF,'Total flow (L/min)')],'ps_leak',marks=m)

def readout(fn,title,rows):
    fig,ax=plt.subplots(figsize=(3.6,0.32*len(rows)+0.6)); ax.axis('off')
    ax.text(0.0,1.0,title,fontweight='bold',va='top',transform=ax.transAxes)
    for k,(a,b) in enumerate(rows):
        y=1-(k+1.3)/(len(rows)+1.4)
        ax.text(0.02,y,a,transform=ax.transAxes,va='center'); ax.text(0.98,y,b,transform=ax.transAxes,ha='right',va='center',family='monospace')
        ax.plot([0,1],[y-0.5/(len(rows)+1.4)]*2,color='0.8',lw=0.5,transform=ax.transAxes)
    ax.add_patch(plt.Rectangle((0,-0.02),1,1.04,fill=False,lw=1,transform=ax.transAxes,clip_on=False))
    fig.tight_layout(); fig.savefig(OUT+fn+'.pdf'); plt.close(fig)

def readouts():
    readout('ro_ards','Volume control  |  Female, 163 cm (PBW 55 kg)',[('Set VT','550 mL'),('Set rate / total rate','18 / 18 /min'),('PEEP','10 cmH2O'),('FiO2','0.60'),('Peak pressure','38 cmH2O'),('Plateau pressure','33 cmH2O')])
    readout('ro_peak','Volume control: 10:00 and 10:30',[('Time','10:00   10:30'),('Set VT','450     450 mL'),('Peak pressure','28      45 cmH2O'),('Plateau pressure','20      21 cmH2O'),('PEEP','5       5 cmH2O')])
    readout('ro_both','Volume control: 08:00 and 08:05',[('Time','08:00   08:05'),('Set VT','450     450 mL'),('Peak pressure','27      44 cmH2O'),('Plateau pressure','20      37 cmH2O'),('SpO2','96      84 %')])
    readout('ro_niv','Bilevel NIV (S/T), oronasal mask',[('IPAP / EPAP','18 / 6 cmH2O'),('Estimated VT','210 mL'),('Total rate','28 /min'),('Leak (unintentional)','62 L/min'),('SpO2','90 %')])
    readout('ro_sbt','Spontaneous breathing trial, PS 5 / PEEP 5',[('Total rate','34 /min'),('Exhaled VT','260 mL'),('Minute ventilation','8.8 L/min'),('SpO2','93 %'),('FiO2','0.35')])
    readout('ro_cuff','Volume control',[('Set VT','500 mL'),('Inspired VT','500 mL'),('Exhaled VT','310 mL'),('Peak pressure','18 cmH2O'),('Audible gurgle at mouth','yes')])

if __name__=='__main__':
    print(f_vc_hold()); f_autopeep(); print(f_ehold()); f_ineff(); f_double(); f_starve(); f_pc_vs_vc(); f_pc_comp()
    f_ps_late(); f_leak_vol(); f_pv_beak(); f_pv_two(); f_fv_saw(); f_spiro(); f_capno(); f_odc(); f_pvr(); f_ppv(); f_aprv(); f_spo2(); f_ps_leak(); readouts()
