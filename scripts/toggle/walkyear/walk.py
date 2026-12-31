"""the walk: every foot has fixed places on the ground; times and places of all steps in one list"""
import math,numpy as np
from bisect import bisect_right
ST=1.05; YW=.195; DUR=14.; TL=3.75; LP=7*TL; NF=26; HOLD=1.0; HX=6*TL+1.95      # step, half gap, seconds, one ground, one round, steps a round, rest at home, where home is
BALL=.25; HEEL=-.44; SWG=.41
# one round: footfall 0 leaves home ... footfall 24 arrives, 25 closes beside it
_T=[HOLD+.5+.5*i for i in range(25)]; _X=[HX-LP+ST*(i+1) for i in range(25)]; _T.append(_T[-1]+.5); _X.append(_X[-1])
T=[];X=[]
for c in(-1,0,1,2): T+=[t+c*DUR for t in _T]; X+=[x+c*LP for x in _X]
T=np.array(T); X=np.array(X); assert abs(_T[-1]-DUR)<1e-6 and abs(_X[-1]-HX)<1e-6, (_T[-1],_X[-1],HX)
def sm(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def kx(x,K):
    xs=[k[0] for k in K]; i=min(len(K)-2,max(0,bisect_right(xs,x)-1)); a,b=K[i],K[i+1]; h=b[0]-a[0]; u=(x-a[0])/h
    def sl(j):
        if j in(0,len(K)-1): return 0.
        return (K[j+1][1]-K[j-1][1])/(K[j+1][0]-K[j-1][0]) if (K[j+1][1]-K[j][1])*(K[j][1]-K[j-1][1])>0 else 0.
    return (2*u**3-3*u*u+1)*a[1]+(u**3-2*u*u+u)*h*sl(i)+(-2*u**3+3*u*u)*b[1]+(u**3-u*u)*h*sl(i+1)
def foot(side,t):
    y=YW if side==0 else -YW; I=np.arange(side,len(T),2); n=I[max(0,np.searchsorted(T[I],t,'right')-1)]; m=n+2; x0,x1=X[n],X[m]; a1=min(1,max(.35,(x1-x0)/(2*ST))); a0=min(1,max(.35,(X[n]-X[n-2])/(2*ST))) if n>1 else 1
    lift=T[m]-SWG; TH=.92*(.55+.45*a1); LA=-.34*a1
    if t<lift:
        u=t-T[n]; la=-.34*a0
        if u<.10: th=la*(1-sm(u/.10)); return x0+HEEL-HEEL*math.cos(th),y,-HEEL*math.sin(-th),th,0.
        r=(t-(lift-.27))/.27; th=0. if r<=0 else kx(r,[(0,0),(.45,.24),(1.,1.)])*TH; return x0+BALL-BALL*math.cos(th),y,BALL*math.sin(th),th,th
    u=(t-lift)/SWG; ax=x0+BALL-BALL*math.cos(TH); az=BALL*math.sin(TH); bx=x1+HEEL-HEEL*math.cos(LA); bz=-HEEL*math.sin(-LA)
    th=kx(u,[(0,TH),(.16,TH*1.10),(.52,TH*.36),(.82,LA*.85),(1.,LA)]); fl=TH*(1-sm(u/.42)); q=sm(u)*.62+u*.38
    return ax+(bx-ax)*q,y+(.03 if side==0 else -.03)*math.sin(math.pi*u),az+(bz-az)*u+.080*math.sin(math.pi*u)*(1.25-.5*u),th,fl
_g=np.arange(-6,DUR+6,1/120.); _p=np.interp(_g,T,X); _k=np.exp(-.5*(np.arange(-90,91)/30.)**2); _k/=_k.sum(); _p=np.convolve(np.pad(_p,90,'edge'),_k,'valid')
def body(t): return float(np.interp(t,_g,_p))-ST*.02
