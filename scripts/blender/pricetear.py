"""Web reel: a narrow screen tears a price in two, the number on one line and its sign on the next; white-space: nowrap keeps the price in one piece. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-pricetear'); NF=int(os.environ.get('PT_FRAMES','400'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours()
# --- when things happen (s), from the word times of the voice take
B=dict(push=[.0,.9],tear=.75,join=11.0,drop=12.1,code=9.4)
HT,Y1,Y2,Z=1.7,1.0,-.95,.06; XA,XN,XU=-4.2+2.3,.42+1.25+.0,2.92+.75       # line one, line two; where the words, the number and the sign lie on line one
def zig(Y): return .085*np.sin(Y*15)+.06*np.sin(Y*31+1)+.05*np.sin(Y*7+2)     # the torn edge, the same on both halves
def flutter(t,a,d=.75): return min(1,max(0,(t-a)/d))
def number(X,Y,t):
    k=np.clip((X-.75)/.5,0,1); q=max(0,t-B['tear']); wob=.55*math.exp(-3.2*q)*math.cos(15*q)*(t>=B['tear'])+.9*ease(t,B['tear']-.45,B['tear'])*(t<B['tear']); wob+=.10*(t>=B['tear'])*(1-ease(t,B['join'],B['join']+.5))
    d=ease(t,B['drop'],B['drop']+.6); up=math.sin(math.pi*d)
    return X+XN+(-4.2+1.25-XN)*d+zig(Y)*k**2,Y+Y1+(Y2-Y1)*d,Z+wob*k**2*.6+1.1*up+.0*Y
def sign(X,Y,t):
    k=np.clip((-X-.25)/.5,0,1); p=flutter(t,B['tear']); j=ease(t,B['join'],B['join']+.6); d=ease(t,B['drop'],B['drop']+.6)
    pre=.9*ease(t,B['tear']-.45,B['tear'])*(t<B['tear']); w=math.sin(math.pi*p)
    x0,y0=XU+(-4.2+.75-XU)*smooth(p),Y1+(Y2-Y1)*smooth(p); a=.45*w*math.sin(5*p)+.0; ca,sa=math.cos(a),math.sin(a)
    x1,y1=XU,Y1; x=x0+(x1-x0)*j; y=y0+(y1-y0)*j; x+=(-4.2+2.5+.75-x)*d; y+=(Y2-y)*d; lift=1.5*w+1.4*math.sin(math.pi*j)+1.1*math.sin(math.pi*d)
    X2=X+zig(Y)*k**2; return x+X2*ca-Y*sa,y+X2*sa+Y*ca,Z+lift+pre*k**2*.6+.5*w*np.sin(X*2+t*11)+.12*(p>=1)*(1-j)*k**2
page=slab('page',9.6,15.6,.9,.36,pic('page'),C['slate'],(0,-.3,TABLE)); desk()
slab('a',4.6,HT,.28,.13,pic('a',.5,.1),C['slate'],(XA,Y1,.0),.03)
sheet('n',2.5,HT,.02,.10,pic('n',.6,.05),C['white'],C['white'],number,NF,40,90); sheet('u',1.5,HT,.02,.10,pic('u',.6,.05),C['white'],C['white'],sign,NF,30,90)
wall=slab('wall',3.0,9.6,.5,.62,mat('wallm',(.95,.13,.035),.4,coat=.2),C['verm'],(9,-.6,TABLE+.3)); cod=codecard(f'{UI}/code.png',9.8,2.4,B['code'],NF,C)
dark(); cam=camera(60)
SHOT=[(-3,-.9,.3,27.5,38,17,8,.65),(3.4,-.8,.3,27.8,37,16,7.5,.6),(7.2,-.6,.2,28.6,35,14,6.5,.6),(9.4,-.4,.2,30,33,12,5,.55),(11.4,-.1,.1,34.2,27,8,3,.5),(18,-.05,.1,34.5,23,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=6.2,z=.6)
    p=ease(t,*B['push']); wall.location=(3.45+1.5+2.4*(1-p),-.6,TABLE+.3); key(wall,f,'location')
if __name__=='__main__': main(None,'pricetear')
