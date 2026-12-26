import numpy as np, matplotlib, os
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Ellipse, Polygon
from PIL import Image, ImageOps
plt.rcParams.update({'font.family':'serif','font.serif':['TeX Gyre Termes'],'pdf.fonttype':42})
D='timeline_img/'
CROP={'vesalius':(.22,.08,.82,.52),'pulmotor':(.28,.15,.78,.85),'drinker':(.1,0,.9,.52),'ironlung':(.05,.05,.95,.95),'bird':(.33,0,.62,.35),
'clark':(.12,.04,.88,.62),'ards':(.1,.05,.9,.95),'irds':(.1,.05,.9,.95),'cpap':(0,0,.8,.95),'niv':(.05,.08,.55,.75),'servo':(.12,0,.88,.55),'prone':(.12,0,.88,1),'hfnc':(.5,0,1,.6)}
def load(k,col,old):
    im=Image.open(D+k+'.jpg').convert('RGB'); w,h=im.size; l,t,r,b=CROP[k]; im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h)))
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((360,360))
    g=ImageOps.grayscale(im)
    if not col: return np.asarray(g)
    if old: return np.asarray(ImageOps.colorize(ImageOps.autocontrast(g),'#2b1d0e','#f3e6cc'))
    return np.asarray(im)
def wave(ax,kind,c):
    t=np.linspace(0,1,400)
    if kind=='imv': y=np.where((t%0.5)<0.18,0.8,0.0)+np.where(((t+0.25)%0.5)<0.1,0.35,0)
    elif kind=='aprv': y=np.where((t%0.5)<0.42,0.8,0.05)+0.06*np.sin(t*60)*((t%0.5)<0.42)
    elif kind=='pav': y=0.85*np.clip(np.sin(np.pi*(t%0.5)/0.32),0,None)*((t%0.5)<0.32)
    elif kind=='avaps': y=np.where((t%0.25)<0.1,1,0)*(0.3+0.6*t)
    ax.plot(np.linspace(-0.75,0.75,400),y*1.2-0.55,color=c,lw=1.6)
def icon(ax,kind,c,fc):
    if kind=='bellows':
        ax.add_patch(Polygon([(-0.7,0.35),(0.25,0.12),(0.25,-0.12),(-0.7,-0.35)],fc=fc,ec=c,lw=1.2))
        for x in (-0.45,-0.2,0.05): ax.plot([x,x],[-0.3+0.2*(x+0.7)*0.4,0.3-0.2*(x+0.7)*0.4],color=c,lw=0.8)
        ax.add_patch(Rectangle((0.25,-0.04),0.5,0.08,fc=c,ec=c))
        ax.plot([-0.7,-0.9],[0.35,0.55],color=c,lw=1.4); ax.plot([-0.7,-0.9],[-0.35,-0.55],color=c,lw=1.4)
    elif kind=='bag':
        ax.add_patch(Ellipse((-0.25,0),1.0,0.62,fc=fc,ec=c,lw=1.2)); ax.add_patch(Rectangle((0.23,-0.07),0.25,0.14,fc=c,ec=c))
        ax.plot([0.48,0.65,0.65],[0,0,-0.45],color=c,lw=2.2); ax.plot([-0.25,-0.25],[0.31,0.48],color=c,lw=1)
        ax.add_patch(Ellipse((-0.25,0.06),0.35,0.42,fc='none',ec=c,lw=0.7,ls=':'))
    elif kind=='electrode':
        ax.add_patch(Rectangle((-0.18,-0.65),0.36,1.15,fc=fc,ec=c,lw=1.2)); ax.add_patch(Rectangle((-0.24,-0.75),0.48,0.12,fc=c,ec=c))
        ax.plot([0,0],[0.5,0.8],color=c,lw=1.2); ax.text(0,-0.25,'CO$_2$',ha='center',va='center',fontsize=7,color=c,rotation=90)
    elif kind=='lung':
        for s in (-1,1): ax.add_patch(Ellipse((0.32*s,-0.1),0.5,0.95,fc=fc,ec=c,lw=1.2))
        ax.plot([0,0],[0.65,0.25],color=c,lw=1.6); ax.plot([0,-0.2],[0.25,0.1],color=c,lw=1.2); ax.plot([0,0.2],[0.25,0.1],color=c,lw=1.2)
    elif kind=='trial':
        for i,(m,lo,hi) in enumerate(((-.35,-.6,-.1),(-.2,-.5,.1),(-.4,-.65,-.2))):
            y=0.35-0.32*i; ax.plot([lo,hi],[y,y],color=c,lw=1.1); ax.add_patch(Rectangle((m-0.05,y-0.05),0.1,0.1,fc=c))
        ax.plot([0,0],[-0.5,0.55],color=c,lw=0.7,ls='--'); ax.add_patch(Polygon([(-0.45,-0.62),(-0.3,-0.55),(-0.15,-0.62),(-0.3,-0.69)],fc=c))
    elif kind=='badge': ax.text(0,0.02,'6\nmL/kg',ha='center',va='center',fontsize=9,fontweight='bold',color=c,linespacing=0.9)
    else: wave(ax,kind,c)
EV=[('1543','Andreas Vesalius','Ventilates an animal through a reed in its trachea (De humani corporis fabrica)','vesalius',1),
('1667','Robert Hooke','Keeps an open-chested dog alive with bellows before the Royal Society','bellows',1),
('1907','Heinrich Dräger','Pulmotor, a portable resuscitator (patent applied 1907, granted 1909)','pulmotor',1),
('1928','Philip Drinker and Louis Agassiz Shaw','The Drinker respirator, the first practical iron lung','drinker',1),
('1931','John Haven Emerson','A cheaper, quieter iron lung that became the standard','ironlung',1),
('1952','Bjørn Ibsen and H. C. A. Lassen','Copenhagen polio epidemic: tracheostomy and positive pressure by hand','bag',1),
('1950s','Forrest Bird','The Bird Mark 7, a compact pressure-cycled respirator','bird',1),
('1956','Leland Clark','The oxygen electrode','clark',0),
('1958','John Severinghaus and A. Freeman Bradley','The CO$_2$ electrode: the modern blood gas','electrode',0),
('1967','Ashbaugh, Bigelow, Petty and Levine','Describe ARDS; the Bennett MA-1 volume ventilator appears','ards',0),
('1971','George Gregory and colleagues','CPAP for neonatal respiratory distress syndrome','irds',0),
('1973','John Downs and colleagues','Intermittent mandatory ventilation','imv',0),
('1981','Colin Sullivan','Nasal CPAP for obstructive sleep apnoea','cpap',0),
('1987','Stock, Downs and Frolicher','Airway pressure release ventilation','aprv',0),
('1990','Laurent Brochard and colleagues','Face-mask pressure support reverses AECOPD','niv',0),
('1992','Magdy Younes','Proportional assist ventilation','pav',0),
('1995','Brochard and colleagues','Randomised trial: NIV lowers intubation and death in AECOPD','trial',0),
('1998','Marcelo Amato and colleagues','Protective ventilation lowers mortality in ARDS','lung',0),
('1999','Christer Sinderby and colleagues','Neurally adjusted ventilatory assist (NAVA)','servo',0),
('2000','ARDS Network','6 mL/kg predicted body weight saves lives','badge',0),
('2007','Respironics','AVAPS: volume-targeted pressure support','avaps',0),
('2013','Claude Guérin and colleagues','PROSEVA: prone positioning in severe ARDS','prone',0),
('2015','Amato; Frat and colleagues','Driving pressure predicts survival; FLORALI: high-flow nasal oxygen','hfnc',0)]
ERAS=[(0,1.5,'Origins','#d9c7a7'),(1.5,5.5,'Negative pressure','#c9b18b'),(5.5,10.5,'Positive pressure and the ICU','#9fb7d6'),(10.5,18.5,'Noninvasive and patient-led','#a9cfa6'),(18.5,22,'Lung protection','#e5b3a8')]
def build(col):
    W,H=11,8.5; fig=plt.figure(figsize=(W,H)); bg=fig.add_axes([0,0,1,1]); bg.axis('off'); bg.set_xlim(0,W); bg.set_ylim(0,H)
    ink='#1d2a44' if col else 'k'; acc='#8c2d19' if col else 'k'
    if col: bg.add_patch(Rectangle((0,0),W,H,fc='#fbf7ef',zorder=-5))
    bg.text(0.45,8.05,'Four Centuries of Mechanical Ventilation',fontsize=22,fontweight='bold',color=ink)
    bg.text(0.47,7.75,'From a reed in the trachea to the driving pressure: the people and machines that taught us to breathe for patients',fontsize=10.5,style='italic',color='0.3')
    x0,x1,yA=0.95,10.15,4.05; xs=np.linspace(x0,x1,len(EV)); dx=xs[1]-xs[0]
    for a,b,name,c in ERAS:
        xa,xb=x0+(a-0.5)*dx if a else x0-0.45,x0+(b-0.5)*dx if b<22 else x1+0.45
        bg.add_patch(Rectangle((xa,yA-0.2),xb-xa,0.4,fc=c if col else ['0.85','0.7','0.85','0.7','0.85'][ERAS.index((a,b,name,c))],ec='none'))
        bg.text((xa+xb)/2,yA+0.1,name.upper(),ha='center',va='center',fontsize=6.5,color='k',fontweight='bold')
    lanes=[(1,2.55),(-1,2.55),(1,1.0),(-1,1.0)]
    R=0.36
    for i,(yr,who,what,key,old) in enumerate(EV):
        s,d=lanes[i%4]; x=xs[i]; yc=yA+s*(d+0.25)
        bg.plot([x,x],[yA+s*0.2,yc-s*R],color='0.5',lw=0.6,zorder=1); bg.add_patch(Circle((x,yA-0.09),0.045,fc=ink,zorder=3))
        ax=fig.add_axes([(x-R)/W,(yc-R)/H,2*R/W,2*R/H]); ax.set_xlim(-1,1); ax.set_ylim(-1,1); ax.axis('off'); ax.set_aspect('equal')
        circ=Circle((0,0),0.98,transform=ax.transData)
        if key in CROP:
            im=load(key,col,old); h=ax.imshow(im,extent=(-1,1,-1,1),cmap=None if col else 'gray',vmin=0,vmax=255); h.set_clip_path(circ)
        else:
            ax.add_patch(Circle((0,0),0.98,fc=('#f3e6cc' if old else '#eef3f8') if col else '0.93',ec='none')); icon(ax,key,ink,('#e0c9a0' if old else '#c9d8ea') if col else '0.8')
        ax.add_patch(Circle((0,0),0.98,fc='none',ec=acc if col else 'k',lw=1.6))
        ty=yc+s*(R+0.07); va='bottom' if s>0 else 'top'
        txt=f'{who}\n'+'\n'.join(wrap(what,30))
        if s>0:
            bg.text(x,ty,txt,ha='center',va='bottom',fontsize=6.2,color='0.15',linespacing=1.05); bg.text(x,yc-R-0.04,yr,ha='center',va='top',fontsize=9,fontweight='bold',color=acc,bbox=dict(fc='white' if not col else '#fbf7ef',ec='none',pad=0.5))
        else:
            bg.text(x,yc+R+0.04,yr,ha='center',va='bottom',fontsize=9,fontweight='bold',color=acc,bbox=dict(fc='white' if not col else '#fbf7ef',ec='none',pad=0.5)); bg.text(x,ty,txt,ha='center',va='top',fontsize=6.2,color='0.15',linespacing=1.05)
    cr=('Images via Wikimedia Commons: Vesalius, Jan van Calcar (PD); Pulmotor, Bain News Service, Library of Congress (PD); Philip Drinker (PD); Emerson iron lung, CDC/Mary Hilpertshauser (PD); '
        'Forrest Bird, White House/Chris Greenberg (PD); Leland Clark, National Academy of Engineering (CC BY-SA 3.0); ARDS radiograph and NIV, James Heilman (CC BY-SA 4.0); '
        'neonatal RDS radiograph, Mikael Häggström (CC0); CPAP, PruebasBMA (CC BY-SA 3.0); Servo-i, BreathDriver (CC BY-SA 4.0); prone diagram, Jmarchn (CC BY-SA 3.0); high-flow diagram, Strangecow (CC0). '
        'Other icons drawn for this book. Events evenly spaced, not to scale. Dates follow the companion\'s date audit; the Bird Mark 7 is dated to the 1950s because sources give 1955 or 1957.')
    bg.text(0.45,0.12,'\n'.join(wrap(cr,250)),fontsize=5.4,color='0.35',va='bottom')
    return fig
def wrap(s,n):
    out=[];line=''
    for w in s.split():
        if len(line)+len(w)+1>n: out.append(line); line=w
        else: line=(line+' '+w).strip()
    return out+[line]
for var in ('bw','color'):
    f=build(var=='color'); f.savefig(f'{var}/history_timeline_illustrated.pdf'); f.savefig(f'{var}/history_timeline_illustrated.png',dpi=100); plt.close(f)
print('ok')
