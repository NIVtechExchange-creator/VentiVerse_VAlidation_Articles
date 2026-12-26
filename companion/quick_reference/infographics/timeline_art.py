import numpy as np, matplotlib, os
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Ellipse, Polygon
from PIL import Image, ImageOps
plt.rcParams.update({'font.family':'serif','font.serif':['TeX Gyre Termes'],'pdf.fonttype':42})
D='timeline_img/'
CROP={'draeger':(.25,.02,.8,.55),'harvey':(.3,.15,.7,.55),'priestley':(.28,.15,.75,.52),'hutchinson':(.3,.03,.72,.35),'macewen':(.25,.06,.7,.4),'sauerbruch':(.15,.05,.85,.5),'rhs':(.2,.1,.7,.9),'ecmo':(.25,0,.8,1),'covid':(.15,0,.75,1),'vesalius':(.22,.08,.82,.52),'pulmotor':(.28,.15,.78,.85),'drinker':(.1,0,.9,.52),'ironlung':(.05,.05,.95,.95),'bird':(.33,0,.62,.35),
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
    elif kind.startswith('txt:'): ax.text(0,0.02,kind[4:].replace('\\n','\n'),ha='center',va='center',fontsize=9,fontweight='bold',color=c,linespacing=0.9)
    elif kind=='waves':
        for y in (-0.15,-0.4,-0.65): ax.plot(np.linspace(-0.8,0.8,100),y+0.07*np.sin(np.linspace(0,6*np.pi,100)),color=c,lw=1.2)
        ax.add_patch(Circle((0,0.25),0.16,fc=fc,ec=c,lw=1.2)); ax.plot([-0.35,0,0.35],[0.55,0.05,0.55],color=c,lw=1.4)
    elif kind in('box','box2'):
        ax.add_patch(Rectangle((-0.55,-0.45),1.0,0.6,fc=fc,ec=c,lw=1.2)); ax.add_patch(Circle((0.62,-0.12),0.16,fc='none',ec=c,lw=1.2))
        if kind=='box': ax.add_patch(Polygon([(-0.4,0.15),(-0.1,0.15),(-0.15,0.45),(-0.35,0.45)],fc=c)); ax.plot([-0.25,-0.25],[0.45,0.65],color=c,lw=1.4)
        else: ax.plot([-0.6,-0.85],[-0.15,-0.15],color=c,lw=1.6); ax.add_patch(Rectangle((-0.95,-0.35),0.12,0.4,fc=c))
    elif kind=='spiro':
        ax.add_patch(Rectangle((-0.3,-0.6),0.6,1.0,fc=fc,ec=c,lw=1.2)); ax.plot([0,0],[0.4,0.75],color=c,lw=1.6); ax.plot([-0.25,0.25],[0.75,0.75],color=c,lw=2)
        ax.plot([-0.28,0.28],[0.1,0.1],color=c,lw=2); ax.add_patch(Circle((0,-0.25),0.13,fc='none',ec=c,lw=1))
    elif kind=='scope':
        ax.plot([-0.5,-0.5],[-0.6,0.25],color=c,lw=5,solid_capstyle='round'); ax.plot([-0.5,0.6],[0.25,0.45],color=c,lw=3); ax.plot([0.6,0.75],[0.45,0.3],color=c,lw=3)
        ax.add_patch(Circle((0.2,-0.3),0.18,fc=fc,ec=c,lw=1))
    elif kind=='valve':
        ax.add_patch(Polygon([(-0.8,0.05),(0.6,0.1),(0.8,0),(0.6,-0.1),(-0.8,-0.05)],fc=fc,ec=c)); ax.add_patch(Polygon([(-0.1,0.07),(0.15,0.65),(0.3,0.65),(0.2,0.07)],fc=c))
        ax.add_patch(Polygon([(-0.1,-0.07),(0.15,-0.65),(0.3,-0.65),(0.2,-0.07)],fc=c)); ax.add_patch(Polygon([(-0.8,0.05),(-0.7,0.35),(-0.6,0.05)],fc=c))
    elif kind=='ecmoicon':
        ax.add_patch(Rectangle((-0.25,-0.2),0.5,0.4,fc=fc,ec=c,lw=1.2)); ax.plot([-0.25,-0.7,-0.7,-0.25],[0,0,0.55,0.55],color=c,lw=1.6); ax.plot([0.25,0.7,0.7,0.25],[0,0,-0.55,-0.55],color=c,lw=1.6)
        for x in (-0.15,0,0.15): ax.plot([x,x],[-0.2,0.2],color=c,lw=0.6)
    elif kind in ('mask','house'):
        if kind=='house': ax.add_patch(Polygon([(-0.75,-0.1),(0,0.6),(0.75,-0.1)],fc='none',ec=c,lw=1.3)); ax.add_patch(Rectangle((-0.6,-0.7),1.2,0.6,fc='none',ec=c,lw=1.3))
        y=-0.3 if kind=='house' else 0.1; z=0.5 if kind=='house' else 1
        ax.add_patch(FancyBboxPatch((-0.28*z,y-0.32*z),0.56*z,0.7*z,boxstyle='round,pad=0,rounding_size=%s'%(0.25*z),fc=fc,ec=c,lw=1.3))
        if kind=='mask':
            ax.plot([-0.28,-0.75],[0.25,0.45],color=c,lw=1.2); ax.plot([0.28,0.75],[0.25,0.45],color=c,lw=1.2); ax.plot([-0.28,-0.75],[-0.05,-0.15],color=c,lw=1.2); ax.plot([0.28,0.75],[-0.05,-0.15],color=c,lw=1.2)
            ax.plot([0,0,0.35],[-0.22,-0.6,-0.75],color=c,lw=3)
    else: wave(ax,kind,c)
P1=[('1543','Andreas Vesalius','Ventilates an animal through a reed in its trachea (De humani corporis fabrica)','vesalius',1),
('1628','William Harvey','De motu cordis: the heart pumps blood in a circuit through the lungs','harvey',1),
('1667','Robert Hooke','Keeps an open-chested dog alive with bellows before the Royal Society','bellows',1),
('1767','Society for the Recovery of Drowned Persons','Founded in Amsterdam; teaches rescue breathing and bellows','waves',1),
('1774','Joseph Priestley','Isolates oxygen, his "dephlogisticated air"','priestley',1),
('1774','William Hawes and Thomas Cogan','Found the Royal Humane Society in London to revive the apparently drowned','rhs',1),
('1838','John Dalziel','Describes a bellows-driven negative-pressure box','box',1),
('1846','John Hutchinson','The spirometer; defines the vital capacity','hutchinson',1),
('1864','Alfred F. Jones','US patent for a body-enclosing negative-pressure ventilator','box2',1),
('1876','Eugène Woillez','The spirophore, a hand-pumped negative-pressure cylinder','spiro',1),
('1880','William Macewen','Passes a tube through the mouth into the trachea for anaesthesia','macewen',1),
('1895','Alfred Kirstein','Direct laryngoscopy: the first view of the larynx without a mirror','scope',1),
('1904','Ferdinand Sauerbruch','Negative-pressure chamber makes open-chest surgery possible','sauerbruch',1),
('1907','Heinrich and Bernhard Dräger','Pulmotor, a portable resuscitator (patent applied 1907, granted 1909)','draeger',1),
('1928','Philip Drinker and Louis Agassiz Shaw','The Drinker respirator, the first practical iron lung','drinker',1),
('1931','John Haven Emerson','A cheaper, quieter iron lung that became the standard','ironlung',1),
('1940s','V. Ray Bennett','Pressure-breathing valve for high-altitude pilots, later the Bennett respirators','valve',1)]
P2=[('1952','Bjørn Ibsen and H. C. A. Lassen','Copenhagen polio epidemic: tracheostomy and positive pressure by hand','bag',1),
('1950s','Forrest Bird','The Bird Mark 7, a compact pressure-cycled respirator','bird',1),
('1956','Leland Clark','The oxygen electrode','clark',0),
('1958','John Severinghaus and A. Freeman Bradley','The CO$_2$ electrode: the modern blood gas','electrode',0),
('1958','Peter Safar and colleagues','Show mouth-to-mouth ventilation outperforms manual chest methods','txt:mouth\nto\nmouth',0),
('1967','Ashbaugh, Bigelow, Petty and Levine','Describe ARDS; the Bennett MA-1 volume ventilator appears','ards',0),
('1971','George Gregory and colleagues','CPAP for neonatal respiratory distress syndrome','irds',0),
('1971','J. Donald Hill and colleagues','First adult survivor of prolonged ECMO (NEJM 1972)','ecmoicon',0),
('1973','John Downs and colleagues','Intermittent mandatory ventilation','imv',0),
('1981','Colin Sullivan','Nasal CPAP for obstructive sleep apnoea','cpap',0),
('1987','Stock, Downs and Frolicher','Airway pressure release ventilation','aprv',0),
('1990','Laurent Brochard and colleagues','Face-mask pressure support reverses AECOPD','niv',0),
('1995','Brochard and colleagues','Randomised trial: NIV lowers intubation and death in AECOPD','trial',0),
('1998','Marcelo Amato and colleagues','Protective ventilation lowers mortality in ARDS','lung',0),
('1999','Christer Sinderby and colleagues','Neurally adjusted ventilatory assist (NAVA)','servo',0),
('2000','ARDS Network','6 mL/kg predicted body weight saves lives','txt:6\nmL/kg',0),
('2006','Stephen Bourke and colleagues','Randomised trial: NIV prolongs survival in ALS','mask',0),
('2009','Giles Peek and colleagues','CESAR trial: referral for ECMO in severe respiratory failure','ecmo',0),
('2013','Claude Guérin and colleagues','PROSEVA: prone positioning in severe ARDS','prone',0),
('2014','Thomas Köhnlein and colleagues','Home NIV lowers mortality in hypercapnic COPD','house',0),
('2015','Amato; Frat and colleagues','Driving pressure predicts survival; FLORALI: high-flow nasal oxygen','hfnc',0),
('2017','Patrick Murphy and colleagues','HOT-HMV: home oxygen plus NIV delays readmission in COPD','trial',0),
('2020','The COVID-19 pandemic','Ventilator shortages; prone positioning, high flow and NIV at scale','covid',0)]
E1=[(0,3,'Anatomy and experiment','#d9c7a7','0.85'),(3,6,'Reviving the drowned','#c9b18b','0.7'),(6,10,'Measuring and boxing the chest','#d9c7a7','0.85'),(10,13,'Airway and operating room','#c9b18b','0.7'),(13,17,'Machines and the iron lung','#d9c7a7','0.85')]
E2=[(0,5,'Positive pressure and blood gases','#9fb7d6','0.85'),(5,9,'The ICU and new modes','#b7cbe4','0.7'),(9,13,'Noninvasive and patient-led','#a9cfa6','0.85'),(13,23,'Lung protection and the evidence era','#e5b3a8','0.7')]
SHORT={'vesalius':'Vesalius, Jan van Calcar','harvey':'Harvey, after Daniël Mijtens, NPG','priestley':'Priestley, James Sharples','rhs':'Royal Humane Society receiving-house, Wellcome Collection',
'hutchinson':'Hutchinson, unknown','macewen':'Macewen, unknown','sauerbruch':'Sauerbruch, Bundesarchiv Bild 183-R45871','draeger':'Heinrich Dräger, Von Lübecks Türmen 1914',
'drinker':'Philip Drinker, unknown','ironlung':'Emerson iron lung, CDC/Mary Hilpertshauser','bird':'Forrest Bird, White House/Chris Greenberg','clark':'Leland Clark, National Academy of Engineering',
'ards':'ARDS radiograph, James Heilman','irds':'neonatal RDS radiograph, Mikael Häggström','cpap':'CPAP, PruebasBMA','niv':'NIV, James Heilman','servo':'Servo-i, BreathDriver',
'ecmo':'ECMO, Edtdaja','prone':'prone diagram, Jmarchn','hfnc':'high-flow diagram, Strangecow','covid':'COVID-19 ICU, Gustavo Basso'}
import json; CR=json.load(open('timeline_img/credits.json'))
def build(col,EV,ERAS,sub,page,note):
    W,H=11,8.5; fig=plt.figure(figsize=(W,H)); bg=fig.add_axes([0,0,1,1]); bg.axis('off'); bg.set_xlim(0,W); bg.set_ylim(0,H)
    ink='#1d2a44' if col else 'k'; acc='#8c2d19' if col else 'k'
    if col: bg.add_patch(Rectangle((0,0),W,H,fc='#fbf7ef',zorder=-5))
    bg.text(0.45,8.05,'Four Centuries of Mechanical Ventilation',fontsize=22,fontweight='bold',color=ink)
    bg.text(0.47,7.75,sub,fontsize=10.5,style='italic',color='0.3')
    x0,x1,yA=0.95,10.15,4.05; xs=np.linspace(x0,x1,len(EV)); dx=xs[1]-xs[0]
    for a,b,name,c,g in ERAS:
        xa,xb=x0+(a-0.5)*dx if a else x0-0.45,x0+(b-0.5)*dx if b<len(EV) else x1+0.45
        bg.add_patch(Rectangle((xa,yA-0.2),xb-xa,0.4,fc=c if col else g,ec='none'))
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
    used=[k for *_,k,o in EV if k in CROP]
    cr='Images via Wikimedia Commons: '+'; '.join(f"{SHORT[k]} ({CR[k]['lic'].replace('Public domain','PD')})" for k in used)+'. Other icons drawn for this book. Events evenly spaced, not to scale. '+note
    bg.text(0.45,0.12,'\n'.join(wrap(cr,250)),fontsize=5.4,color='0.35',va='bottom')
    bg.text(W-0.45,8.05,f'{page} of 2',ha='right',fontsize=9,color='0.4')
    return fig
def wrap(s,n):
    out=[];line=''
    for w in s.split():
        if len(line)+len(w)+1>n: out.append(line); line=w
        else: line=(line+' '+w).strip()
    return out+[line]
from matplotlib.backends.backend_pdf import PdfPages
N1="Dates follow the companion's date audit; Dalziel 1838 and Jones 1864 follow the standard histories of negative-pressure ventilation."
N2="Dates follow the companion's date audit; the Bird Mark 7 is dated to the 1950s because sources give 1955 or 1957; the Pulmotor patent was granted in 1909."
for var in ('bw','color'):
    col=var=='color'
    with PdfPages(f'{var}/history_timeline_illustrated.pdf') as pdf:
        for i,(EV,ER,sub,n) in enumerate(((P1,E1,'Part 1, 1543–1949: anatomy, resuscitation and the first machines',N1),(P2,E2,'Part 2, 1952–2020: positive pressure, intensive care and the evidence for lung protection',N2)),1):
            f=build(col,EV,ER,sub,i,n); pdf.savefig(f); f.savefig(f'{var}/history_timeline_illustrated_{i}.png',dpi=100); plt.close(f)
print('ok')
