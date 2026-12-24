"""Web reel: a popup is taller than the phone, so its X is off the top and you can't close it; with a max-height it rolls up at the bottom until the X is back. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-popupx'); NF=int(os.environ.get('PX_FRAMES','379'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours()
# --- when things happen (s), from the word times of the voice take
B=dict(taps=[1.2,1.75,2.5,3.2],up=5.75,back=7.35,code=8.95,fit=11.4,fitted=12.55,tap=14.0)
W,H=8.0,12.9; OVER,FIT=5.95,3.45; SHOWN=7.1; Z=.30        # the popup; its top edge before and after; how much of it shows once it fits
def fit(t): p=ease(t,B['fit'],B['fitted']); return p
def gone(t): return ease(t,B['tap']+.12,B['tap']+.95)
def top(t): return OVER+(FIT-OVER)*fit(t)
def pop(X,Y,t):
    s=H/2-Y; u=H-(H-4.6)*(1-ease(t,-.35,.95))-(H-SHOWN)*fit(t)-SHOWN*1.02*gone(t); a0=np.clip(s-u,0,None); R=.20+.045*math.sqrt(max(0,H-u)); a=a0/R; r=R*(1-.016*np.minimum(a,40))
    shake=sum(.10*math.exp(-9*(t-q))*math.sin(30*(t-q)) for q in B['taps'] if 0<=t-q<.8)
    return X+16*ease(t,B['tap']+.6,B['tap']+1.3),top(t)-np.minimum(s,u)-r*np.sin(a),Z+(R-r*np.cos(a))*(a0>0)+shake*np.exp(-(s-2.6)**2/6)+.5*gone(t)**3
bar=slab('bar',9.6,2.9,.7,.34,pic('bar',.35,.3),C['slate']); slab('page',9.6,14.8,.9,.36,pic('page'),C['slate'],(0,-.4,TABLE)); desk()
sheet('pop',W,H,.5,.12,pic('pop',.6,.05),C['butter'],C['butter'],pop,NF,30,240)
x=slab('x',1.5,1.5,.749,.30,pic('x',.35,.4),C['verm']); touch=finger(); cod=codecard(f'{UI}/code.png',10,3.8,B['code'],NF,C)
dark(-1); cam=camera(60)
SHOT=[(-3,-1.3,.6,28,38,17,8,.7),(4.0,-1.2,.6,28.3,37,16,7.5,.65),(7.8,-.7,.5,29.4,34,14,6,.6),(10.8,-.15,.1,34.5,26,8,3,.5),(18,-.1,.1,34.8,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=5.95,z=.95)
    x.location=(W/2-1.05,top(t)-1.1,Z+.10+5*gone(t)); x.scale=(1-.12*max(0,1-abs(t-B['tap'])/.12),)*3; k=ease(t,B['tap']+.1,B['tap']+.35); x.scale=(max(.001,x.scale[0]*(1-k)),)*3
    press=max(math.exp(-((t-q)/.07)**2) for q in [*B['taps'],B['tap']]); away=ease(t,B['taps'][-1]+.35,B['taps'][-1]+.9)*(1-ease(t,B['tap']-.6,B['tap']-.1)); away=max(away,ease(t,B['tap']+.25,B['tap']+.8),1-ease(t,.55,1.1))
    y=4.85 if t<B['fit'] else FIT-1.1; touch.location=(W/2-1.05+5*away,y-1.5*away,Z+(.85 if t<B['fit'] else .55)-.12*press+1.5*away); touch.scale=(.78*(1-away)+.001,)*3
    u=ease(t,B['up'],B['up']+.7)*(1-ease(t,B['back'],B['back']+.6)); bar.location=(0,5.35+1.3*u,Z+.18+1.5*u); bar.rotation_euler=(.8*u,0,0); key(bar,f,'location','rotation_euler')      # the bar swings up: the X was under it all along
    for o in(x,touch): key(o,f,'location','scale')
if __name__=='__main__': main(None,'popupx')
