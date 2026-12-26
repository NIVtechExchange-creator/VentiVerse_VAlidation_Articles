import math
def hco3(pH,pc): return 0.0307*pc*10**(pH-6.1)
def pao2A(fi,pc): return fi*713-pc/0.8
def classify(pH,pc,hc):
    if pc>45:
        ac=24+0.1*(pc-40); ch=24+0.35*(pc-40)
        if hc<ac-2: return 'respiratory acidosis with a coexisting metabolic acidosis',ac,ch
        if hc<=ac+1.5: return 'acute (uncompensated) respiratory acidosis' if pH<7.35 else 'respiratory acidosis',ac,ch
        if hc<ch-2: return 'acute-on-chronic respiratory acidosis (partly compensated)',ac,ch
        if hc<=ch+2.5: return ('chronic respiratory acidosis, compensated' if pH>=7.35 else 'respiratory acidosis with bicarbonate in the chronic range; the low pH suggests an acute rise on top, so compare with a baseline gas'),ac,ch
        return 'respiratory acidosis with a coexisting metabolic alkalosis',ac,ch
    if pc<35:
        ac=24-0.2*(40-pc); ch=24-0.5*(40-pc)
        if hc>ac+2: return 'respiratory alkalosis with a coexisting metabolic alkalosis',ac,ch
        if pH<7.40 and hc<22:
            w=1.5*hc+8
            if pc<w-2: return f'metabolic acidosis with a superimposed respiratory alkalosis (Winter expected PaCO2 {w:.0f} $\\pm$ 2; on a set ventilator rate this is imposed by the ventilator)',ac,ch
            return f'metabolic acidosis with appropriate respiratory compensation (Winter expected PaCO2 {w:.0f} $\\pm$ 2)',ac,ch
        return 'respiratory alkalosis' if pH>7.45 else 'compensated / mild respiratory alkalosis',ac,ch
    if pH<7.35: return 'metabolic acidosis',None,None
    if pH>7.45: return 'metabolic alkalosis',None,None
    return 'normal acid-base status',None,None
