"""The sauce of ketchup.py, worked out once per shot and kept as one skin per picture (BL_KEEP folder).   python ketchup_flow.py flood|neck|shake|pour <folder>"""
import sys,json,os; from pathlib import Path; HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE))
import numpy as np
FLOWS={'flood':dict(slow=3.,secs=3.3,skip=6),'neck':dict(slow=2.6,secs=8.2,skip=0),'shake':dict(slow=1.25,secs=3.9,skip=0),'pour':dict(slow=1.9,secs=7.6,skip=2)}
MOUTH={'flood':((-4.0,-.6,10.4),(.66,.03,-.75)),'neck':((0,0,0),(.74,.0,-.673)),'shake':((0,0,19.5),(0,0,1))}      # where the bottle's opening is, and which way it points
GIVE=4.42      # seconds into the neck shot: it gives way
KNOCK=[.55,1.55,2.75]      # and before that: three pushes, each a little harder
def pour_at(t):
    "the neat pour: the mouth goes to and fro over the chips -> place, way it points, how open (0..1)"
    e=lambda a,b: (lambda x:x*x*(3-2*x))(min(1,max(0,(t-a)/(b-a)))); w=e(.2,3.9); x=-4.6+6.0*w; y=-1.6+1.9*np.sin(w*4.5*np.pi)*(.4+.6*e(.2,.9)); up=e(3.75,5.0); return np.array([x-1.5*up,y,8.7+3.2*up]),np.array([.80-.02*up,0,-.60+.85*up]),e(-.3,.35)*(1-e(3.55,3.85))
RI=1.12
CHIPS=np.array(json.load(open(HERE/'ketchup_chips.json')))
def quat(q): w,x,y,z=q; return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def chips(P):
    D=np.full(len(P),9.,'f')
    for c in CHIPS:
        q=np.abs((P-c[:3])@quat(c[3:7]))-c[7:10]/2+.12; D=np.minimum(D,np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-.12)
    return D
def heap(P):
    "what lies in the heart of the pile: the sauce rests on it and the upper chips still stick out"
    r=np.hypot(P[:,0]-.2,P[:,1]); return (P[:,2]-(2.75-.055*r*r))*.85
def plate(P):
    r=np.hypot(P[:,0],P[:,1]); z=np.interp(r,[0,6.6,8.9,9.1],[.5,.5,1.5,1.35]); return np.where(r<9.1,P[:,2]-z,np.maximum(P[:,2],.0))
def frame_(d): d=np.array(d,float); d/=np.linalg.norm(d); a=np.cross(d,(0,1,0)); a/=np.linalg.norm(a); return d,a,np.cross(d,a)
def pipe(m,d,back=3.5,out=1.7):
    m=np.array(m); d,_,_=frame_(d)
    def f(P): s=(P-m)@d; r=np.linalg.norm(P-m-s[:,None]*d,axis=1); return np.maximum(np.maximum(RI-r,r-out),np.maximum(s,-s-back))
    return f
def flow(name,out):
    from sauce import Sauce
    F=FLOWS[name]; rg=np.random.default_rng(4); m,d=MOUTH[name]; m=np.array(m); d,a,b=frame_(d)
    def disc(s0,s1,R=RI-.08):
        k=rg.poisson(np.pi*R*R*(s1-s0)/S.vol); t=rg.random(k)*6.2832; q=R*np.sqrt(rg.random(k)); return m+np.outer(s0+(s1-s0)*rg.random(k),d)+np.outer(q*np.cos(t),a)+np.outer(q*np.sin(t),b)
    if name=='flood':
        S=Sauce((-9.4,-9.,-.8),(9.,9.,16.),.2,sound=300.); S.eta[None]=45.; S.ys[None]=420.; S.g[None]=[0,0,-620.]; S.wall((plate,1.),(chips,.75),(heap,.75),(pipe(m,d),.0))
        S.fill(disc(-2.6,-.1),50*d); 
        def each(s,t,dt): v=62*(1+.3*np.sin(t*21)); s.fill(disc(-2.6,-2.6+v*dt),v*d) if t<.95 else None
        S.run((F['secs']/F['slow'])+F['skip']/24/F['slow'],24*F['slow'],out,each)
    if name=='neck':
        S=Sauce((-8.2,-3.,-12.),(8.6,3.,8.),.16,sound=260.,shear=1.4e4); S.drop[None]=1; S.hold[None]=.3; from ketchup_shape import INN,smoothprof
        IP=np.array(smoothprof(INN)); o_=np.argsort(IP[:,1]); rz=lambda z: np.interp(z,IP[o_,1],IP[o_,0])
        def neck(P): s=(P-m)@d; r=np.linalg.norm(P-m-s[:,None]*d,axis=1); R=rz(-s); return np.maximum(np.maximum((R-r)*.97,r-R-.62),np.maximum(s,-s-8.2))
        S.wall((neck,1.)); k=int(5*5*7.12/S.vol); X=np.c_[rg.uniform(-2.5,2.5,k),rg.uniform(-2.5,2.5,k),rg.uniform(-7.,.12,k)]; X=X[np.hypot(X[:,0],X[:,1])<rz(-X[:,2])-.07]; S.fill(m+np.outer(X[:,2],d)+np.outer(X[:,0],a)+np.outer(X[:,1],b)); G=np.array([0,0,-760.])
        def each(s,t,dt):
            u=t*F['slow']; go=min(1,max(0,(u-GIVE)/.5)); kick=sum(k*np.exp(-((u-q)/.09)**2) for k,q in zip((.7,1.,1.4),KNOCK)); s.g[None]=list(G*(1+kick)); s.ys[None]=1500.*(1-go)+130.*go; s.eta[None]=160.*(1-go)+9.*go; s.grip[None]=1.-.97*go
            X=each.v; each.k+=1
            if each.k%4==1: x=s.x.to_numpy()[:s.N[None]]; v=s.v.to_numpy()[:s.N[None]]; q=(x-m)@d; h=(q<-6.2)&(q>-7.6); each.v=max(0,float((v[h]@d).mean())) if h.any() else 60.; each.top=float(q.min()) if len(q) else 0
            if each.top>-7.2: s.fill(disc(-7.2,-7.2+each.v*dt,float(rz(7.2))-.1),each.v*d)
        each.v=0.; each.k=0; each.top=-7.; S.run(F['secs']/F['slow'],24*F['slow'],out,each)
    if name=='shake':      # worked out in the bottle's own room: when the bottle goes up, the sauce is pressed down
        from ketchup_shape import INN,smoothprof
        IP=np.array(smoothprof(INN)); H=19.; o_=np.argsort(IP[:,1]); rz=lambda z: np.interp(H-z,IP[o_,1],IP[o_,0])
        S=Sauce((-3.8,-3.8,-.6),(3.8,3.8,20.),.21,sound=300.); S.eta[None]=16.; S.ys[None]=200.
        def glass(P): r=np.hypot(P[:,0],P[:,1]); z=P[:,2]; return np.minimum(np.minimum((rz(z)-r)*.95,z-.4),H-.05-z)
        S.wall((glass,.25)); k=int(5.8*5.8*12.6/S.vol); X=np.c_[rg.uniform(-2.9,2.9,k),rg.uniform(-2.9,2.9,k),rg.uniform(.4,13.,k)]; S.fill(X[glass(X)>.08])
        def each(s,t,dt):
            h=.004; u=t*F['slow']; f=lambda q: np.array(shake_at(q)[0]); a=(f(u+h*2)-2*f(u)+f(u-h*2))/(2*h)**2*F['slow']**2; th=shake_at(u)[1]; c,q=np.cos(th),np.sin(th); w=np.array([0,0,-981.])-a; s.g[None]=[float(w[0]*c-w[2]*q),0.,float(w[0]*q+w[2]*c)]
        S.run(F['secs']/F['slow'],24*F['slow'],out,each)
    if name=='pour':
        S=Sauce((-9.4,-7.,-.8),(8.,7.,12.),.18,sound=280.); S.eta[None]=30.; S.ys[None]=520.; S.g[None]=[0,0,-700.]; S.wall((plate,1.),(chips,.8),(heap,.8))
        def each(s,t,dt):
            u=(t-F['skip']/24/F['slow'])*F['slow']; m,d,op=pour_at(u); d,a,b=frame_(d)
            if op<.03: return
            R=.60*(.35+.65*op); v=44.*(.6+.4*op); k=rg.poisson(np.pi*R*R*v*dt/s.vol); t_=rg.random(k)*6.2832; q=R*np.sqrt(rg.random(k)); vm=(pour_at(u+.02)[0]-pour_at(u-.02)[0])/.04*F['slow']; lip=m-np.array([0,0,.42]); s.fill(lip+np.outer(v*dt*rg.random(k),d)+np.outer(q*np.cos(t_),a)+np.outer(q*np.sin(t_),b),v*d+vm*.5)
        S.run(F['secs']/F['slow'],24*F['slow'],out,each)
def shake_at(t):
    "the shake: lid on, then up and down hard -> shift (cm), lean (radians)"
    e=lambda a,b: (lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,(t-a)/(b-a)))); w=e(1.75,2.15)*(1-e(3.45,3.9)); p=2*np.pi*3.3*(t-1.75); return (np.sin(p*.5)*.5*w,0.,(1.6*np.sin(p)+.3)*w),(.42*e(1.6,2.1)*(1-e(3.4,3.9))+.05*np.sin(p+.6)*w)
if __name__=='__main__': flow(sys.argv[1],sys.argv[2])
