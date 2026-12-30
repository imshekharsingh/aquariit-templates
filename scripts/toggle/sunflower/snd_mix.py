NAME='sunflower';TT=13.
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
# petals and leaves: every bigger move of the head
RU=[soft(cut('411070',a,a+l,350,9000,.05,.30)) for a,l in((.35,.85),(1.65,.8),(3.55,.7),(4.85,1.0),(6.7,.9),(7.3,.9))]
for x,i,g,p,s in((-.05,3,-14,-.3,-2),(.32,1,-17,-.3,1),(3.44,2,-15,-.1,2),(.62,5,-20,.1,3),(4.60,0,-17,-.1,0),(5.05,3,-15,0,-1),(7.92,4,-11,.1,-1),(8.12,5,-11,.1,1),(8.95,0,-18,.3,-3),(9.9,1,-17,.3,-4),(10.75,3,-15,.2,-4),(11.65,5,-17,0,-5),(12.45,2,-16,-.2,-4)): put('leaf',pitch(RU[i],s),x%T,g,p)
# one bird at first light, another call before noon, one late
BD=[nr(cut('431746',a,b,1200,10000,.04,.2)) for a,b in((.30,1.65),(5.0,6.7),(8.9,10.0))]
for x,i,g,p in((.45,0,-24,.4),(1.30,1,-27,-.4),(3.78,2,-30,.5),(8.75,0,-32,-.5)): put('bird',BD[i],x,g,p)
# the bee: comes from the right, sits down and is quiet, leaves to the left
B=even(cut('103047',.05,2.65,140,7000,.03,.03),.12,.6); B=nr(reach(B,5.2)); v=np.arange(int(4.3*SR))/SR; te=1.40+v
g=np.interp(te,[1.40,1.95,2.95,3.25,3.42,3.52,4.42,4.55,4.85,5.2,5.70],[0,.30,.95,.80,1.,0,0,.9,.9,.45,0]); pn=np.interp(te,[2.1,2.9,3.4,4.6,5.6],[.8,.1,-.15,-.2,-.9]); r=np.interp(te,[2.1,2.9,3.35,3.5,4.4,4.6,5.7],[1.10,1.16,1.02,.90,1.1,1.22,1.12]); b=warp(B,r)[:len(v)]
add('bee',b*(g*db(-23))[:,None]*np.stack([1-pn*.8,1+pn*.8],1),1.40)
# rain on leaves, then what the flower shakes off
R=even(cut('79866',1.,3.4,250,10000,.05,.05),.2,.6); R=nr(reach(R,2.2)); w=np.arange(len(R))/SR; add('rain',R*(db(-27)*ss(0,.45,w)*(1-ss(1.45,2.1,w)))[:,None],6.25)
DP=[nm(start(cut('389518',a,a+.35,250,9000,.002,.2))) for a in(.55,3.3,5.75,7.9,10.75)]
rg=np.random.default_rng(3)
for i in range(16): put('drop',pitch(DP[i%5],rg.uniform(-3,5)),6.45+1.35*i/16+rg.uniform(-.03,.03),-15+rg.uniform(-4,2),rg.uniform(-.6,.6))
for i in range(13): put('drop',pitch(DP[(i*2)%5],rg.uniform(1,8)),8.02+.62*(i/13)**1.2,-14-i*.5+rg.uniform(-2,2),rg.uniform(-.8,.8))
# night: a cricket now and then, one owl far away
C=nm(cut('400663',0,1.2,1500,14000,.01,.1))
for x,g,p in((.0,-26,.5),(9.75,-25,.4),(10.75,-21,-.4),(11.55,-20,.5),(12.2,-21,-.3)): put('cricket',pitch(C,-2 if p>0 else 0)[:int((1.2 if x>0 else .45)*SR)]*(np.linspace(1,0,int(.45*SR))[:,None] if x==0 else 1),x,g,p)
O=cut('203520',4.2,5.35,300,5000,.05,.2); put('owl',nr(O),11.15,-30,.4)
for k,x in lay.items(): print(k,'peak',round(20*np.log10(abs(x).max()),1),'at',round(abs(x).max(1).argmax()/SR,2))
m=sum(lay.values());G=10**(2.5/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print([round(float(np.abs(np.diff(x[:,0],append=x[0,0]))[-1]),3) for x in lay.values()],m[-4:,0],m[:4,0]);print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
