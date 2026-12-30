NAME='egg';TT=13.2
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


def cut(k,a,b,lo=130,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)

def soft(x):
    e=maximum_filter1d(abs(x).max(1),int(.004*SR)); q=uniform_filter1d(np.minimum(1,(np.percentile(e,85)*1.3)/np.maximum(e,1e-9)),int(.004*SR)); return nm(x*q[:,None])
peak=lambda x,g,semi=0: nm(start(pitch(x,semi)))

TP,TL,TC=5.50,7.12,8.55; TU=TC+1.25
from scipy.interpolate import PchipInterpolator
K=[(-1.2,-3.62),(-.40,-3.60),(0,-3.44),(.32,-2.98),(.62,-2.70),(1.2,-1.80),(1.7,-1.16),(2.02,-.93),(2.4,-.86),(2.85,-.62),(3.35,.42),(3.65,1.50),(3.95,2.28),(4.25,2.62),(4.6,2.44),(4.95,2.33),(5.4,2.35),(7.,2.35)]
X=PchipInterpolator(*zip(*K)); tt=np.where(t>12.2,t-13.2,np.minimum(t,5.45)); v=np.abs(np.gradient(X(tt),1/SR)); v[(t>5.4)&(t<12.25)]=0; v=uniform_filter1d(np.minimum(v,3.5),2400,mode='wrap')
# the egg on wood: the faster it rolls the louder
R=even(cut('235605',1.3,3.9,250,8000,.03,.05),.10,.75); R=reach(R,15.); R=nr(R); F_=np.linspace(0,1,SR//2)[:,None]; R[:SR//2]=R[:SR//2]*np.sqrt(F_)+R[N:N+SR//2]*np.sqrt(1-F_); R=R[:N]; add('roll',R*(db(-28)*(v/2.)**.8)[:,None],0)
D1=nm(start(cut('319610',0,.6,200,8000,.002,.2)))
for x,g,p in((.30,-13,-3),(.52,-19,1),(1.05,-16,-2),(3.66,-15,-5)): put('wood',pitch(D1,p),x,g,-.1)
CK=nm(cut('219499',0,.95,200,7000,.05,.2))
for x,g,p,l in((1.10,-20,3,.45),(1.55,-18,0,.5),(2.02,-14,-3,.9),(2.80,-17,4,.4)): n=int(l*SR); put('creak',pitch(CK,p)[:n]*np.minimum(1,np.linspace(6,0,n))[:,None],x,g)
CL=nm(start(cut('389432',.15,.9,300,11000,.002,.3)))
put('clink',pitch(CL,-5),3.73,-15); put('clink',pitch(CL,-4),3.96,-21)
# the lever, the spring, up it goes
TK=nm(start(cut('386206',0,.5,200,9000,.002,.1))); put('pop',pitch(TK,-3),TP-.03,-7); RL=nm(start(cut('82801',.75,1.7,160,9000,.002,.4))); put('pop',pitch(RL,5),TP,-6)
W=nm(cut('60007',0,.42,250,9000,.01,.2)); put('whoosh',pitch(W,-6),TP+.05,-13); put('whoosh',pitch(W,-9),6.65,-18,.2); put('whoosh',pitch(W,-12),12.22,-13,-.4)
put('wood',pitch(D1,-6),6.42,-20,-.5)
# into the cup
P1=nm(start(cut('325254',2.2,3.6,300,12000,.002,.7))); P2=nm(start(cut('325254',4.4,5.5,300,12000,.002,.6)))
put('cup',P1,TL,-7,.1)
for i,(x,g) in enumerate(((7.37,-15),(7.62,-18),(7.87,-22),(8.12,-26))): put('cup',pitch(P2,i),x,g,.1)
# three cracks
E=nm(cut('395423',0,.48,300,12000,.004,.08)); n=int(.20*SR); f=np.linspace(1,0,n)[:,None]**.5
put('crack',pitch(E,3)[:n]*f,TC,-12); put('crack',E[:int(1.3*n)]*np.linspace(1,0,int(1.3*n))[:,None]**.5,TC+.45,-9); put('crack',pitch(E,-1),TC+.90,-6); put('crack',pitch(E,2)[:n]*f,TU,-10)
# hello
C_=nm(cut('85408',0,.48,1200,12000,.01,.08))
for x,g,p in((TU+.64,-11,2),(TU+.94,-14,5),(TU+1.62,-11,3),(TU+1.86,-15,6)): put('peep',pitch(C_,p),x,g,.05)
for k,x in lay.items(): print(k,'peak',round(20*np.log10(abs(x).max()),1),'at',round(abs(x).max(1).argmax()/SR,2))
m=sum(lay.values());G=10**(3./20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print([round(float(np.abs(np.diff(x[:,0],append=x[0,0]))[-1]),3) for x in lay.values()],m[-4:,0],m[:4,0]);print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
