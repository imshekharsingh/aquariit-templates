"""Web reel: a narrow screen tears a price in two, the number on one line and its sign on the next; white-space: nowrap keeps the price in one piece. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-pricetear'); NF=int(os.environ.get('PT_FRAMES','386'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours()
# --- when things happen (s), from the word times of the voice take
B=dict(tear=[.62,4.3],fall=[.68,6.95],mend=[1.7,10.3],push=[(0,.62),(2.45,4.3),(12.15,13.0)],free=[(1.6,2.1),(10.2,10.8)],drop=13.1,code=9.1)      # push: the neighbour slides in; free: it backs off
HT,Y1,Y2,Z=1.7,1.0,-.95,.06; XA,XN,XU=-4.2+2.3,.42+1.25,2.92+.75       # line one, line two; where the words, the number and the sign lie on line one
KP=spline([-1,*sum([[a,b] for a,b in sorted(B['push']+B['free'])],[]),40],[0,0,1,1,0,0,1,1,0,0,1,1])
def zig(Y): return .085*np.sin(Y*15)+.06*np.sin(Y*31+1)+.05*np.sin(Y*7+2)     # the torn edge, the same on both halves
def state(t):
    "how far the paper is strained before it tears, torn (0/1), fallen and mended (0..1), seconds since the tear"
    k=max([i for i,a in enumerate(B['tear']) if t>=a-1.],default=0); a,f,m=B['tear'][k],B['fall'][k],B['mend'][k]
    return ease(t,a-.6,a)*(t<a),float(t>=a),min(1,max(0,(t-f)/.8)),ease(t,m,m+.55),t-a
def number(X,Y,t):
    k=np.clip((X-.75)/.5,0,1); pre,torn,_,m,q=state(t); lift=.9*pre+torn*(1-m)*(.18+.5*math.exp(-3.2*q)*math.cos(15*q)); d=ease(t,B['drop'],B['drop']+.6)
    return X+XN+(-4.2+1.25-XN)*d+zig(Y)*k**2,Y+Y1+(Y2-Y1)*d,Z+lift*k**2*.6+1.1*math.sin(math.pi*d)
def sign(X,Y,t):
    k=np.clip((-X-.25)/.5,0,1); pre,torn,p,m,q=state(t); d=ease(t,B['drop'],B['drop']+.6); w=math.sin(math.pi*p); gap=.22*torn*(1-math.exp(-9*max(0,q)))
    x,y=XU+gap+(-4.2+.75-XU-gap)*smooth(p),Y1+(Y2-Y1)*smooth(p); a=.45*w*math.sin(5*p)-.10*torn*(1-p)*(1-m)*(1+.3*math.sin(5*q)); x+=(XU-x)*m; y+=(Y1-y)*m; x+=(-4.2+2.5+.75-x)*d; y+=(Y2-y)*d
    X2=X+zig(Y)*k**2; ca,sa=math.cos(a),math.sin(a); up=1.5*w+1.4*math.sin(math.pi*m)*(p>0)+1.1*math.sin(math.pi*d)+.42*torn*(1-p)*(1-m)
    return x+X2*ca-Y*sa,y+X2*sa+Y*ca,Z+up+.9*pre*k**2*.6+.5*w*np.sin(X*2+t*11)+torn*(1-m)*k**2*.16
page=slab('page',9.6,15.6,.9,.36,pic('page'),C['slate'],(0,-.3,TABLE)); desk()
slab('a',4.6,HT,.28,.13,pic('a',.5,.1),C['slate'],(XA,Y1,.0),.03)
sheet('n',2.5,HT,.02,.10,pic('n',.6,.05),C['white'],C['white'],number,NF,40,90); sheet('u',1.5,HT,.02,.10,pic('u',.6,.05),C['white'],C['white'],sign,NF,30,90)
wall=slab('wall',4.6,9.6,.6,.34,pic('next',.45,.15),C['slate'],(9,-.6,TABLE+.34)); cod=codecard(f'{UI}/code.png',9.8,2.4,B['code'],NF,C)
dark(); cam=camera(60)
SHOT=[(-3,-.9,.3,27.5,38,17,8,.65),(3.4,-.8,.3,27.8,37,16,7.5,.6),(7.2,-.6,.2,28.6,35,14,6.5,.6),(9.4,-.4,.2,30,33,12,5,.55),(11.4,-.1,.1,34.2,27,8,3,.5),(18,-.05,.1,34.5,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=6.2,z=.6)
    p=float(KP(t)); wall.location=(3.4+2.3+2.4*(1-p),-.6,TABLE+.34); key(wall,f,'location')
if __name__=='__main__': main(None,'pricetear')
