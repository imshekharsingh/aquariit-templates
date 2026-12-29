NAME='sparrows';TT=14.6
import sys,subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=TT;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'snd/{k}.flac','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True).stdout,'<f4').astype(float);return a.reshape(-1,2)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
def ease(x):
    x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
def even(x,s=.25,p=.7):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(s*SR)))+1e-5;return x*((e/np.median(e))**-p)[:,None]
def reach(x,n):
    M=int(n*SR);X=int(.35*SR);y=x.copy()
    while len(y)<M:
        u=np.linspace(0,1,X)[:,None];y=np.concatenate([y[:-X],y[-X:]*np.sqrt(1-u)+x[:X]*np.sqrt(u),x[X:]])
    return y[:M]
def pitch(x,semi):
    r=2**(semi/12);q=np.arange(0,len(x)-1,r);return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)
def start(x):
    e=abs(x).max(1);return x[max(0,int(np.argmax(e>.25*e.max()))-int(.004*SR)):]

def warp(x,r):
    q=np.cumsum(r);q=q[q<len(x)-1];return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)


def cut(k,a,b,lo=120,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)
EV=[(.45,'R'),(4.55,'F'),(5.85,'C'),(6.85,'B'),(7.65,'A'),(8.35,'R')]; DL=.065; TG=9.9; TK=11.7; TB=12.65
BOW=nm(start(cut('394185',.05,.40,90,7000,.002,.15))); PAT=nm(start(cut('395357',0,.4,140,5000,.002,.08))[:int(.12*SR)]); FL=nm(cut('240469',0,.32,150,9000,.01,.06)); PG=nm(cut('414671',0,1.3,160,8000,.02,.2)); CL=load('14186')
CH={'R':('47609',0),'F':('47605',-5),'C':('47606',1),'B':('47607',-1),'A':('47603',-3)}
def chirp(k,x,d,p,semi=0,a=0,b=.5): i,s=CH[k]; put('chirp',nm(pitch(cut(i,a,min(b,len(load(i))/SR-.01),1200,12000,.01,.05),s+semi)),x,d,p)
def flaps(t0,t1,d,p0=0,p1=0,hz=6.,semi=0):
    n=int((t1-t0)*hz)
    for i in range(n): x=pitch(FL,semi+(i%3)-1)[:int(.17*SR)]; x=x*np.minimum(1,(len(x)-np.arange(len(x)))/(.05*SR))[:,None]; put('wings',x,t0+i/hz,d-(i%2)*2,p0+(p1-p0)*i/max(1,n-1))
def shove(te,d=0):
    put('line',nm(pitch(BOW,-9)),te-.01,-11+d,-.35)
    for i in range(4): put('shove',nm(pitch(PAT,-2+2*i)),te-.05+DL*(i+1),-14+d-.6*i,-.3+.25*i)
    s=int((.35+te%1.5)*SR); y=flt(CL[s:s+int(.7*SR)],250,7000); v=np.arange(len(y))/SR; put('cloth',nr(y)*(ss(0,.12,v)*(1-ss(.3,.7,v)))[:,None],te+.12,-37+d,0)
for te,k in EV: flaps(te-(.45 if te<1 else .62),te-.02,-17,-.5,-.35); shove(te); chirp(k,te+.10,-15,-.35)
# yellow falls, catches itself, and has something to say about it
chirp('F',.92,-13,.45,4); flaps(1.25,3.15,-14,.35,.15,6.); chirp('F',2.05,-9,.15,-2); chirp('F',2.62,-11,.15,-4,0,.3); flaps(3.15,3.8,-13,.1,-.4,8.)
for te,k,j in((4.55,'C',3),(5.85,'B',2),(6.85,'A',4),(7.65,'R',2),(8.35,'F',4)): chirp(k,te+.42,-16,.5,j); flaps(te+.45,te+.85,-21,.5,.6,8.,2)
# a peg gives way, then the next one
for x,g in((6.98,-13),(8.42,-13)): put('peg',nm(pitch(PAT,11)),x,g,-.2 if x<8 else .3)
y=flt(CL[int(3.1*SR):int(3.7*SR)],250,7000); v=np.arange(len(y))/SR; put('cloth',nr(y)*(ss(0,.06,v)*(1-ss(.25,.6,v)))[:,None],8.45,-32,.3); y=flt(CL[int(1.0*SR):int(1.7*SR)],250,7000); v=np.arange(len(y))/SR; put('cloth',nr(y)*(ss(0,.06,v)*(1-ss(.2,.7,v)))[:,None],7.02,-34,-.2)
chirp('A',3.72,-19,-.2,2); chirp('C',4.02,-20,.3,0); chirp('B',4.2,-21,.1,1)
# the big landing: everybody up
flaps(TG-.65,TG-.02,-13,-.6,-.35,8.); shove(TG,5); put('line',nm(pitch(BOW,-13)),TG,-7,-.2)
for i,k in enumerate('RABC'): chirp(k,TG+.06+.09*i,-14,-.3+.3*i,3+i); put('up',pitch(PG,i),TG+.02+.05*i,-17,-.3+.3*i)
for x in(TG+.86,TG+1.22): put('shove',nm(pitch(PAT,-4)),x,-15,0); put('line',nm(pitch(BOW,-7)),x,-24,0)
chirp('F',TG+1.42,-19,0,-7,0,.25)
# the smallest one
flaps(TK-.75,TK-.02,-20,-.6,-.2,8.,7); put('line',nm(pitch(BOW,0)),TK-.01,-24,-.2); put('tiny',nm(pitch(cut('47600',0,.4,1500,14000,.01,.05),5)),TK+.42,-15,-.2)
put('shove',nm(pitch(PAT,5)),TB,-9,-.1); chirp('F',TB+.12,-11,.1,2); flaps(TB+.08,TB+.75,-12,.1,.3,9.); chirp('F',TB+.72,-14,.35,-1); 
s=int(2.5*SR); y=flt(CL[s:s+int(.8*SR)],250,7000); v=np.arange(len(y))/SR; put('cloth',nr(y)*(ss(0,.1,v)*(1-ss(.35,.8,v)))[:,None],TB+.55,-31,.1)
put('shove',nm(pitch(PAT,7)),TB+1.24,-20,0); put('tiny',nm(pitch(cut('47612',0,.45,1500,14000,.01,.05),4)),TB+1.42,-12,0)
flaps(14.2,14.55,-20,-.6,-.5)
m=sum(lay.values());G=10**(0/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
